"""The film's light: a small HDR renderer that adds up glowing points and lines, then blooms them.

Cairo draws a glow as stacked strokes. This module adds light instead, the way a camera does: every
emitter adds energy to a floating-point picture, bright places spill over into their surroundings
(bloom), and a film-like curve turns energy into colour. Overlapping strands get brighter, hot places
go white, and nothing has a hard edge.

* ``Space(scene, …)``   a camera (a projected ``Stage``) plus a full-frame picture of light; labels and
  arrows can be pinned to the same camera with ``space.tag``;
* ``Strand``            glowing polylines (a corkscrew, its ribs, its shadows, a hill of wire);
* ``Motes``             thousands of points (orbitals, dust, stars, landed dots);
* ``Sparks``            a few round soft lights (electrons, flashes);
* ``Orb``               a shaded ball that covers what is behind it (protons);
* ``Plate``             any computed picture (the Sun, the Alps).

The picture is computed only when a frame is really drawn, so timing and layout audits stay fast.
Energies are given for a 1920-pixel-wide frame and are converted for other sizes, so a preview looks
like a scaled-down final frame.
"""

from __future__ import annotations

from collections.abc import Callable
from functools import lru_cache

import numpy as np
from manim import Camera, ImageMobject, ManimColor, VGroup
from PIL import Image
from scipy.ndimage import gaussian_filter

import config as cfg
from manim_scenes.stage3d import Param, Stage, Tag, Vector, _value

FULL = 1920.0
FRAME_W = cfg.FRAME_WIDTH * cfg.VIEW_SCALE
FRAME_H = cfg.FRAME_HEIGHT * cfg.VIEW_SCALE


def rgb(colour) -> np.ndarray:
    """A hex colour as light (roughly linear, so mixtures of light stay clean)."""
    if isinstance(colour, str):
        return np.array(ManimColor(colour).to_rgb(), dtype=np.float32) ** 1.6
    return np.asarray(colour, dtype=np.float32)


INK = np.array(ManimColor(cfg.BG).to_rgb(), dtype=np.float32)
BACKDROP_LEVEL = 0.9        # the channel backdrop under glowing pictures: a little dimmer than on the title card


@lru_cache(maxsize=4)
def backdrop_picture(h: int, w: int) -> np.ndarray:
    """The PsiField backdrop (strands, grid, gold nodes) as a still picture, (h, w, 3) in 0..1, dimmed toward ink."""
    camera = Camera(pixel_height=h, pixel_width=w, frame_height=FRAME_H, frame_width=FRAME_W, background_color=cfg.BG)
    camera.capture_mobjects([cfg.psifield_backdrop()])
    picture = camera.pixel_array[..., :3].astype(np.float32) / 255
    picture = INK + (picture - INK) * np.float32(BACKDROP_LEVEL)
    picture.flags.writeable = False
    return picture


class View:
    """Projection of one frame: world points to pixels."""

    def __init__(self, stage: Stage, w: int, h: int) -> None:
        self.R = stage.rotation()
        self.zoom, self.distance = stage.zoom, stage.distance
        self.anchor = stage.anchor.get_center()
        self.w, self.h = w, h
        self.unit = w / FRAME_W                 # pixels per screen unit

    def __call__(self, pts: np.ndarray):
        """(x px, y px, size factor, depth toward the viewer, in front of the camera?)"""
        v = np.asarray(pts, dtype=float).reshape(-1, 3) @ self.R.T
        room = self.distance - v[:, 2]
        ok = room > 0.35
        size = self.zoom * self.distance / np.where(ok, room, 0.35)
        x = (v[:, 0] * size + self.anchor[0] + FRAME_W / 2) * self.unit
        y = (FRAME_H / 2 - v[:, 1] * size - self.anchor[1]) * self.unit
        return x, y, size, v[:, 2], ok


class Canvas:
    """Floating-point light. ``fine`` takes single points, ``soft`` (half size) takes lines."""

    def __init__(self, w: int, h: int) -> None:
        self.w, self.h = w, h
        self.scale = (w / FULL) ** 2            # energy per point at this size
        self.px = FULL / w                      # one pixel here, in full-size pixels
        self.light = np.zeros((h, w, 3), dtype=np.float32)
        self._fine: list[tuple] = []
        self._soft: list[tuple] = []

    def put(self, x, y, energy, soft: bool = False) -> None:
        """Queue points: ``energy`` is (n, 3)."""
        (self._soft if soft else self._fine).append((x, y, energy))

    @staticmethod
    def _splat(queue, w: int, h: int, shrink: float) -> np.ndarray:
        x = np.concatenate([q[0] for q in queue]) * shrink - 0.5
        y = np.concatenate([q[1] for q in queue]) * shrink - 0.5
        e = np.concatenate([q[2] for q in queue]).astype(np.float32)
        keep = (x > 0) & (x < w - 1) & (y > 0) & (y < h - 1)
        x, y, e = x[keep], y[keep], e[keep]
        ix, iy = x.astype(np.int32), y.astype(np.int32)
        fx, fy = (x - ix).astype(np.float32), (y - iy).astype(np.float32)
        base = iy * w + ix
        where = np.concatenate([base, base + 1, base + w, base + w + 1])
        share = np.concatenate([(1 - fx) * (1 - fy), fx * (1 - fy), (1 - fx) * fy, fx * fy])
        out = np.empty((h * w, 3), dtype=np.float32)
        for c in range(3):
            out[:, c] = np.bincount(where, share * np.tile(e[:, c], 4), minlength=h * w)
        return out.reshape(h, w, 3)

    def flush(self) -> None:
        if self._fine:
            self.light += self._splat(self._fine, self.w, self.h, 1.0) * self.scale
        if self._soft:
            w, h = (self.w + 1) // 2, (self.h + 1) // 2
            half = self._splat(self._soft, w, h, 0.5) * (self.scale / 4)
            self.light += resized(half, self.w, self.h)
        self._fine, self._soft = [], []

    def stamp(self, x: float, y: float, sigma: float, energy: np.ndarray) -> None:
        """One round soft light of peak brightness ``energy``; ``sigma`` in pixels of this canvas."""
        sigma = max(sigma, 0.45)
        r = int(3.2 * sigma) + 1
        x0, x1 = max(int(x) - r, 0), min(int(x) + r + 1, self.w)
        y0, y1 = max(int(y) - r, 0), min(int(y) + r + 1, self.h)
        if x1 <= x0 or y1 <= y0:
            return
        gx = np.exp(-0.5 * ((np.arange(x0, x1) + 0.5 - x) / sigma) ** 2).astype(np.float32)
        gy = np.exp(-0.5 * ((np.arange(y0, y1) + 0.5 - y) / sigma) ** 2).astype(np.float32)
        self.light[y0:y1, x0:x1] += (gy[:, None] * gx[None, :])[..., None] * energy

    def develop(self, bloom: float) -> np.ndarray:
        """Bloom, then the film curve: (h, w, 3) in 0..1."""
        self.flush()
        out = self.light
        if bloom:
            small = resized(out, max(self.w // 4, 8), max(self.h // 4, 5), Image.Resampling.BOX)
            k = self.w / FULL
            spill = 0.55 * np.stack([gaussian_filter(small[..., c], 1.6 * k + 0.2) for c in range(3)], -1)
            tiny = resized(small, max(self.w // 12, 8), max(self.h // 12, 5), Image.Resampling.BOX)
            wide = 0.40 * np.stack([gaussian_filter(tiny[..., c], 2.0 * k + 0.2) for c in range(3)], -1)
            wide += 0.30 * np.stack([gaussian_filter(tiny[..., c], 6.0 * k + 0.2) for c in range(3)], -1)
            spill += resized(wide, small.shape[1], small.shape[0])
            out = out + bloom * resized(spill, self.w, self.h)
        return out


# --- the film curve, as a table ------------------------------------------------------------------------

STEPS, TOP = 8192, 9.0                          # the table covers energies 0..TOP, finer near zero
_ENERGY = (np.arange(STEPS) / (STEPS - 1)) ** 2 * TOP
_CURVE = ((1 - np.exp(-_ENERGY)) ** (1 / 1.6)).astype(np.float32)
_GRAIN = np.random.default_rng(1).integers(0, 256, (64, 64, 1), dtype=np.uint16)     # dither: hides banding in dark glows


def _index(energy: np.ndarray) -> np.ndarray:
    a = np.clip(energy, 0, TOP * 0.9999)
    np.sqrt(a, out=a)
    a *= (STEPS - 1) / np.float32(TOP ** 0.5)
    return a.astype(np.uint16)


def film(energy: np.ndarray) -> np.ndarray:
    """Energy to screen brightness, 0..1: bright light saturates softly toward white."""
    return _CURVE[_index(energy)]


def _grain(h: int, w: int) -> np.ndarray:
    return np.tile(_GRAIN, (h // 64 + 1, w // 64 + 1, 1))[:h, :w]


def resized(a: np.ndarray, w: int, h: int, how=Image.Resampling.BILINEAR) -> np.ndarray:
    return np.stack([np.asarray(Image.fromarray(a[..., c]).resize((w, h), how)) for c in range(a.shape[2])], -1)


# ---------------------------------------------------------------------------
# Emitters
# ---------------------------------------------------------------------------


class Item:
    """Something that adds light. ``presence`` (0..1) is tweened with ``space.fade``."""

    presence = 1.0

    def paint(self, canvas: Canvas, view: View, level: float) -> None:  # pragma: no cover - abstract
        raise NotImplementedError


class Strand(Item):
    """Glowing polylines. ``points`` is (n, 3) or (m, n, 3), or a function returning one. ``color`` is a hex
    colour, or a function returning one light per vertex; ``power`` may be a number, an array or a function.
    An optional ``transmission(points, view)`` provides a visibility factor for each vertex."""

    def __init__(self, points, color, power=1.0, *, soft: bool = True, fade_depth: float = 0.0) -> None:
        self.points, self.color, self.power, self.soft, self.fade_depth = points, color, power, soft, fade_depth
        self.transmission = None

    def paint(self, canvas, view, level) -> None:
        pts = np.asarray(_value(self.points), dtype=float)
        if pts.ndim == 2:
            pts = pts[None]
        m, n = pts.shape[:2]
        if m == 0 or n < 2:
            return
        x, y, size, depth, ok = view(pts)
        colour = rgb(_value(self.color))
        light = np.broadcast_to(colour, (m * n, 3)) if colour.ndim == 1 else colour.reshape(-1, 3)
        power = np.broadcast_to(np.asarray(_value(self.power), dtype=np.float32), (m, n)).reshape(-1) if np.ndim(_value(self.power)) != 1 \
            else np.tile(np.asarray(_value(self.power), dtype=np.float32), m)
        light = light * power[:, None]
        if self.transmission is not None:
            light *= self.transmission(pts.reshape(-1, 3), view)[:, None]
        if self.fade_depth:
            light = light * np.clip(np.exp(depth * self.fade_depth), 0, 3)[:, None]
        index = np.arange(m * n).reshape(m, n)
        a, b = index[:, :-1].reshape(-1), index[:, 1:].reshape(-1)
        margin = 40
        seen = ok[a] & ok[b] & (np.maximum(x[a], x[b]) > -margin) & (np.minimum(x[a], x[b]) < view.w + margin) \
            & (np.maximum(y[a], y[b]) > -margin) & (np.minimum(y[a], y[b]) < view.h + margin) & (light[a].max(1) + light[b].max(1) > 1e-4)
        a, b = a[seen], b[seen]
        if len(a) == 0:
            return
        length = np.hypot(x[b] - x[a], y[b] - y[a])
        step = 1.3 if self.soft else 0.7
        k = np.clip(np.ceil(length / step), 1, 2500).astype(np.int64)
        which = np.repeat(np.arange(len(a)), k)
        first = np.cumsum(k) - k
        f = ((np.arange(len(which)) - first[which] + 0.5) / k[which]).astype(np.float32)
        xs = x[a][which] * (1 - f) + x[b][which] * f
        ys = y[a][which] * (1 - f) + y[b][which] * f
        e = light[a][which] * (1 - f[:, None]) + light[b][which] * f[:, None]
        e = e * (level * (length / k)[which] * canvas.px)[:, None] * (11.0 if self.soft else 1.7)
        canvas.put(xs, ys, e, soft=self.soft)


class Motes(Item):
    """Thousands of single points of light."""

    def __init__(self, points, color, power=1.0, *, near: float = 2.0) -> None:
        self.points, self.color, self.power, self.near = points, color, power, near

    def paint(self, canvas, view, level) -> None:
        pts = np.asarray(_value(self.points), dtype=float).reshape(-1, 3)
        if len(pts) == 0:
            return
        x, y, size, _, ok = view(pts)
        colour, power = rgb(_value(self.color)), np.asarray(_value(self.power), dtype=np.float32)
        light = np.broadcast_to(colour, (len(pts), 3)) if colour.ndim == 1 else colour
        boost = np.clip(size / view.zoom, 0.05, 6) ** self.near
        e = light * (power * boost * level).astype(np.float32)[:, None]
        canvas.put(x[ok], y[ok], e[ok])


class Sparks(Item):
    """A few round soft lights: ``radius`` in world units; a white-hot core inside a coloured glow."""

    def __init__(self, points, color, radius=0.08, power=1.0) -> None:
        self.points, self.color, self.radius, self.power = points, color, radius, power

    def paint(self, canvas, view, level) -> None:
        pts = np.asarray(_value(self.points), dtype=float).reshape(-1, 3)
        if len(pts) == 0:
            return
        canvas.flush()
        x, y, size, _, ok = view(pts)
        colour = rgb(_value(self.color))
        colours = np.broadcast_to(colour, (len(pts), 3)) if colour.ndim == 1 else colour
        power = np.broadcast_to(np.asarray(_value(self.power), dtype=float), len(pts))
        radius = np.broadcast_to(np.asarray(_value(self.radius), dtype=float), len(pts))
        for i in np.nonzero(ok & (power > 0.003))[0]:
            s = radius[i] * size[i] * view.unit
            if s > view.w:
                continue
            e = power[i] * level
            canvas.stamp(x[i], y[i], 0.5 * s, colours[i] * 3.2 * e + 1.6 * e)
            canvas.stamp(x[i], y[i], 1.7 * s, colours[i] * 0.55 * e)


class Orb(Item):
    """Shaded, glowing balls that cover what is behind them, painted from far to near. ``heat`` adds inner light."""

    def __init__(self, points, color, radius=0.4, *, heat=0.35, power=1.0, gloss=1.0, halo=1.0) -> None:
        self.gloss, self.halo = gloss, halo
        self.points, self.color, self.radius, self.heat, self.power = points, color, radius, heat, power

    def paint(self, canvas, view, level) -> None:
        pts = np.asarray(_value(self.points), dtype=float).reshape(-1, 3)
        if len(pts) == 0:
            return
        canvas.flush()
        x, y, size, depth, ok = view(pts)
        colour = rgb(_value(self.color))
        colours = np.broadcast_to(colour, (len(pts), 3)) if colour.ndim == 1 else colour
        radius = np.broadcast_to(np.asarray(_value(self.radius), dtype=float), len(pts))
        power = np.broadcast_to(np.asarray(_value(self.power), dtype=float), len(pts))
        heat = float(_value(self.heat))
        for i in np.argsort(depth):
            if not ok[i] or power[i] * level < 0.004:
                continue
            r = radius[i] * size[i] * view.unit
            if r < 0.4 or r > 1.5 * view.w:
                continue
            pad = r + 1.5
            x0, x1 = max(int(x[i] - pad), 0), min(int(x[i] + pad) + 1, canvas.w)
            y0, y1 = max(int(y[i] - pad), 0), min(int(y[i] + pad) + 1, canvas.h)
            if x1 <= x0 or y1 <= y0:
                continue
            u = ((np.arange(x0, x1) + 0.5 - x[i]) / r).astype(np.float32)[None, :]
            v = (-(np.arange(y0, y1) + 0.5 - y[i]) / r).astype(np.float32)[:, None]
            d2 = u * u + v * v
            edge = np.clip((1 - np.sqrt(d2)) * r + 0.5, 0, 1)
            z = np.sqrt(np.clip(1 - d2, 0, 1))
            lit = np.clip(-0.45 * u + 0.62 * v + 0.64 * z, 0, 1)
            rim = (1 - z) ** 2.2
            a = (edge * min(power[i], 1.0) * min(level, 1.0))[..., None]
            shade = (0.05 + 0.85 * lit ** 1.3 + 1.1 * rim + heat * (0.25 + 1.5 * z ** 3))[..., None] * colours[i] \
                + (0.55 * self.gloss * lit ** 26)[..., None]
            patch = canvas.light[y0:y1, x0:x1]
            patch *= 1 - a
            patch += a * shade
            glow = (0.20 + 0.5 * heat) * power[i] * level
            canvas.stamp(x[i], y[i], 1.15 * r, colours[i] * 0.45 * glow * self.halo)


class Plate(Item):
    """A computed picture: ``draw(canvas, view, level)`` works on ``canvas.light`` directly."""

    def __init__(self, draw: Callable) -> None:
        self.draw = draw

    def paint(self, canvas, view, level) -> None:
        canvas.flush()
        self.draw(canvas, view, level)


# ---------------------------------------------------------------------------
# The full-frame picture
# ---------------------------------------------------------------------------


class Picture(ImageMobject):
    """All the light of a ``Space``, computed when the camera asks for it."""

    def __init__(self, stage: Stage, *, ground: float = 0.0, bloom: float = 1.0, backdrop: bool = False) -> None:
        super().__init__(np.zeros((2, 2, 4), dtype=np.uint8))
        self.height = FRAME_H
        self.stretch_to_fit_width(FRAME_W)
        self.stage, self.items = stage, []
        self.ground, self.bloom, self.level = ground, bloom, 1.0
        self.backdrop = backdrop
        self._live_draw_order = True
        self._is_light = True

    def __deepcopy__(self, memo):
        twin = self.copy_light()
        memo[id(self)] = twin
        return twin

    def copy_light(self) -> "Picture":
        twin = Picture.__new__(Picture)
        twin.__dict__.update(self.__dict__)
        twin.points = self.points.copy()
        twin.submobjects, twin.updaters = [], []
        twin.pixel_array = self.pixel_array.copy()
        return twin

    # FadeOut works on copies: only the level changes.
    def fade(self, darkness: float = 0.5, family: bool = True):
        self.level *= 1 - darkness
        return self

    def interpolate_color(self, a, b, alpha: float) -> None:
        self.level = a.level * (1 - alpha) + b.level * alpha

    def render(self, w: int, h: int) -> np.ndarray:
        """Energy of this frame, (h, w, 3)."""
        canvas, view = Canvas(w, h), View(self.stage, w, h)
        for item in self.items:
            strength = float(item.presence)
            if strength > 0.004:
                item.paint(canvas, view, strength)
        return canvas.develop(self.bloom)

    def paint_on(self, pixels: np.ndarray) -> None:
        """Add this light to the camera's picture (uint8, RGBA)."""
        if self.level <= 0.004:
            return
        h, w = pixels.shape[:2]
        energy, grain = self.render(w, h), _grain(h, w)
        floor = backdrop_picture(h, w) if self.backdrop else INK
        if self.ground >= 1 and self.level >= 0.999 and not self.backdrop:
            # plain ink below: the whole step is one table per colour
            index = _index(energy)
            for c in range(3):
                table = (np.clip(_CURVE + INK[c] * (1 - _CURVE), 0, 1) * 65280).astype(np.uint16)
                pixels[..., c] = (table[index[..., c]] + grain[..., 0]) >> 8
        else:
            light = film(energy) * np.float32(self.level)
            below = pixels[..., :3].astype(np.float32) / 255
            if self.ground:
                below += (floor - below) * np.float32(self.ground * self.level)
            # light screens over the ground: it only brightens, and never clips
            out = light + below * (1 - light)
            pixels[..., :3] = ((np.clip(out, 0, 1) * 65280).astype(np.uint16) + grain) >> 8
        pixels[..., 3] = 255


if not getattr(Camera.display_image_mobject, "_knows_light", False):
    _display = Camera.display_image_mobject

    def _display_or_light(self, image_mobject, pixel_array):
        if getattr(image_mobject, "_is_light", False):
            image_mobject.paint_on(pixel_array)
        else:
            _display(self, image_mobject, pixel_array)

    _display_or_light._knows_light = True
    Camera.display_image_mobject = _display_or_light


class Space:
    """A camera and its light. ``ground`` = 1 covers what is below: with plain ink (deep space), or, with
    ``backdrop``, with a slightly dimmed copy of the channel backdrop."""

    def __init__(self, scene, at=(0, 0, 0), *, zoom: float = 1.0, yaw: float = 0.0, pitch: float = 0.0, distance: float = 16.0,
                 sway: float = 0.05, ground: float = 0.0, bloom: float = 1.0, level: float = 0.0,
                 backdrop: bool = False) -> None:
        self.scene = scene
        self.stage = Stage(at, zoom=zoom, yaw=yaw, pitch=pitch, distance=distance, sway=sway)
        self.picture = Picture(self.stage, ground=ground, bloom=bloom, backdrop=backdrop)
        self.picture.level = level
        self.picture.add_updater(lambda m: None)       # always redrawn
        scene.add(self.picture, self.stage)

    def add(self, *items: Item, presence: float | None = None):
        for item in items:
            if presence is not None:
                item.presence = presence
            self.picture.items.append(item)
        return items[0] if len(items) == 1 else items

    def under(self, item: Item, presence: float | None = None) -> Item:
        """Add behind everything else."""
        if presence is not None:
            item.presence = presence
        self.picture.items.insert(0, item)
        return item

    def drop(self, *items: Item) -> None:
        self.picture.items = [i for i in self.picture.items if i not in items]

    # --- tweens (all held by the stage, a live object that is never copied) ---
    def fade(self, item, value: float, **kw) -> Param:
        return Param(self.stage, lambda: item.presence, lambda v: setattr(item, "presence", max(v, 0.0)), value, **kw)

    def light(self, value: float = 1.0, **kw) -> list[Param]:
        """The whole picture, and the labels pinned to it."""
        return [Param(self.stage, lambda: self.picture.level, lambda v: setattr(self.picture, "level", v), value, **kw)]

    def set(self, obj, name: str, value: float, **kw) -> Param:
        return Param(self.stage, lambda: getattr(obj, name), lambda v: setattr(obj, name, v), value, **kw)

    def turn(self, yaw=None, pitch=None, **kw) -> list[Param]:
        return self.stage.turn(yaw=yaw, pitch=pitch, **kw)

    def zoom(self, value: float, **kw) -> Param:
        return self.stage.zoom_to(value, **kw)

    def glide(self, point, **kw) -> Param:
        return self.stage.glide(point, **kw)

    def tag(self, mob, point, offset=(0, 0, 0), presence: float = 0.0) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = presence
        self.stage.add_overlay(tag)
        return tag

    def arrow(self, a, b, color: str, presence: float = 0.0, **kw) -> Vector:
        v = Vector(a, b, color, **kw)
        v.presence, v.keep_in_frame = presence, False
        self.stage.add_overlay(v)
        return v

    def at(self, point) -> np.ndarray:
        return self.stage.screen_point(point)

    def close(self) -> None:
        """Remove a space that has faded to black."""
        self.picture.clear_updaters()
        self.stage.clear_updaters()
        self.scene.remove(self.picture, self.stage)


__all__ = ["Space", "Strand", "Motes", "Sparks", "Orb", "Plate", "Item", "Canvas", "View", "Picture", "rgb", "resized", "FRAME_W", "FRAME_H", "VGroup"]
