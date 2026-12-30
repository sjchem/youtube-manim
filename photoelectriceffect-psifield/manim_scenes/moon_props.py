"""The Moon props: a landscape the camera can fly over, dust that floats in it,
one tumbling grain, and a Surveyor lander.

``MoonShot`` and ``Grain`` are pictures computed by ``utils.moon_render`` for every
frame in which something changed. Both are plain image mobjects: put them in a
``Group``, and fade them with their own ``presence`` (``shot.fade_to``).
"""

from __future__ import annotations

import os

from manim import RESAMPLING_ALGORITHMS
from manim import config as manim_config

from manim_scenes.photo_props import *
from utils import moon_render as mr

# Timing and layout audits measure clocks and boxes, never pixels: they set this to
# a thumbnail width so that they do not spend their time computing pictures.
THUMBNAIL = int(os.environ.get("PSIFIELD_PICTURE_WIDTH", "0"))

FULL = cfg.FRAME_WIDTH * cfg.VIEW_SCALE          # the picture covers the whole camera frame


class _Picture:
    """An image that is recomputed when its state changes, with a fade of its own."""

    def __init__(self, scene: Scene, presence: float) -> None:
        self.presence, self._drawn = float(presence), None
        self.image = ImageMobject(self._pixels())
        self.image.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bicubic"])
        self.motor = VMobject()
        self.image.add_updater(lambda m: self._refresh(m))
        scene.add(self.image, self.motor)

    def _refresh(self, m) -> None:
        state = (*self.state(), self.presence)
        if state != self._drawn:
            m.pixel_array = self._pixels()
            self._drawn = state

    def tween(self, obj, name: str, value: float, **kwargs) -> Param:
        return Param(self.motor, lambda: getattr(obj, name), lambda v: setattr(obj, name, v), value, **kwargs)

    def fade_to(self, value: float, **kwargs) -> Param:
        return self.tween(self, "presence", value, **kwargs)


class MoonShot(_Picture):
    """The landscape. ``move(z=…, above=…, glow=…)`` tweens the camera and the light."""

    def __init__(self, scene: Scene, presence: float = 1.0, **camera) -> None:
        self.cam = mr.MoonCamera(**camera)
        self.w = THUMBNAIL or int(np.clip(manim_config.pixel_width * 0.75, 420, 1440)) // 2 * 2
        self.h = int(round(self.w * 9 / 16))
        super().__init__(scene, presence)
        self.image.set_width(FULL).move_to(ORIGIN)

    def state(self) -> tuple:
        c = self.cam
        return c.x, c.z, c.above, c.yaw, c.lift, c.focal, c.day, c.glow, c.dusk

    def _pixels(self) -> np.ndarray:
        rgb = getattr(self, "_rgb", None)
        if rgb is None or self.state() != self._seen:
            rgb = self._rgb = (self.cam.render(self.w, self.h) * 255).astype(np.uint8)
            self._seen = self.state()
        return np.dstack([rgb, np.full(rgb.shape[:2], round(255 * min(max(self.presence, 0), 1)), dtype=np.uint8)])

    def move(self, **targets) -> list[Param]:
        rate = {k: targets.pop(k) for k in ("rate_func", "run_time") if k in targets}
        return [self.tween(self.cam, name, value, **rate) for name, value in targets.items()]

    def screen(self, points) -> tuple[np.ndarray, np.ndarray]:
        """Screen positions (n, 3) and depths of world points."""
        p, depth = self.cam.project(points)
        return np.column_stack([p * FULL / 2, np.zeros(len(p))]), depth

    def dust(self, clock, *, count: int = 260, near: float = 2.0, far: float = 26.0, spread: float = 0.55, rise: float = 0.42,
             amount: Callable[[], float] = lambda: 1.0, seed: int = 3, size: float = 0.030) -> Callable[[], VGroup]:
        """Builder of grains hovering over the ground ahead: heights and drift are illustrative."""
        rng = np.random.default_rng(cfg.SEED + seed)
        d = near * (far / near) ** rng.uniform(0, 1, count) + self.cam.z
        x = self.cam.x + (d - self.cam.z) * rng.uniform(-spread, spread, count) * 2
        ground = mr.moon().ground(x, d)
        top = rise * rng.uniform(0.15, 1.0, count) ** 1.3
        phase, big = rng.uniform(0, 2 * np.pi, count), rng.uniform(0.55, 1.25, count)
        order = rng.permutation(count) / count

        def build() -> VGroup:
            t, share = clock(), amount()
            on = np.clip((share - order * 0.75) / 0.25, 0, 1)
            y = ground + on * top * (1 + 0.12 * np.sin(0.8 * t + phase)) + 0.004
            pts, depth = self.screen(np.column_stack([x + 0.05 * np.sin(0.45 * t + phase), y, d]))
            ok = np.isfinite(pts[:, 0]) & (np.abs(pts[:, 0]) < 8.5) & (np.abs(pts[:, 1]) < 4.8) & (on > 0.02) & (depth > 0.5)
            pts, r = pts[ok], (size * big[ok] * np.clip(7 / depth[ok], 0.45, 2.1))
            out = VGroup()
            for lo, hi, solid in ((0, 0.022, 0.95), (0.022, 0.036, 0.75), (0.036, 9, 0.50)):      # nearer: softer
                part = (r >= lo) & (r < hi)
                if part.any():
                    mean = float(r[part].mean())
                    out.add(dots(pts[part], cfg.DUST, mean * 1.9, 0.10), dots(pts[part], cfg.DUST, mean * 1.4, 0.16), dots(pts[part], mu.mix(cfg.DUST, cfg.WHITE, 0.25), mean, solid))
            return out
        return build


class Grain(_Picture):
    """One grain of dust, tumbling. ``size`` is its diameter on screen (tweenable)."""

    def __init__(self, scene: Scene, clock, *, at=ORIGIN, size: float = 5.4, presence: float = 1.0, key=(-1.0, 0.9, 0.55),
                 colour=cfg.UV, rate: float = 0.10, power: float = 0.8) -> None:
        self.clock, self.at, self.size, self.key, self.colour = clock, np.asarray(at, dtype=float), float(size), key, _hex(colour)
        self.rate, self.power = rate, float(power)
        self.px = THUMBNAIL or int(np.clip(manim_config.pixel_width * 0.36, 170, 690))
        super().__init__(scene, presence)
        self.image.set_width(size * 1.25).move_to(self.at)
        self.image.add_updater(lambda m: m.set_width(self.size * 1.25).move_to(self.at))

    def turn(self) -> np.ndarray:
        # quantised, so a slow tumble is not recomputed for invisible steps
        a = round(self.clock() * self.rate * 240) / 240
        return mu.rotation_about(mu.unit([0.25, 1.0, 0.1]), a)

    def state(self) -> tuple:
        return self.turn().tobytes(), self.power

    def _pixels(self) -> np.ndarray:
        if getattr(self, "_seen", None) != self.state():
            self._rgba = mr.grain_picture(self.px, self.turn(), self.key, self.colour, power=self.power)
            self._seen = self.state()
        out = self._rgba.copy()
        out[..., 3] *= min(max(self.presence, 0), 1)
        return (out * 255).astype(np.uint8)

    def edge(self, direction) -> np.ndarray:
        """A screen point on the outline, in a direction (x, y)."""
        d = mu.unit([direction[0], direction[1], 0])
        r = float(mr.grain_radius((d @ self.turn())[None, :])[0])
        return self.at + d * r * self.size * 1.25 / 2


class Cloth(_Picture):
    """White suit cloth filling the frame, moving gently, with grey dust landing on it. ``dust`` and ``zoom`` are tweenable."""

    def __init__(self, scene: Scene, clock, *, presence: float = 1.0) -> None:
        self.clock, self.dust, self.zoom = clock, 0.0, 1.0
        self.w = THUMBNAIL or int(np.clip(manim_config.pixel_width * 0.75, 420, 1440)) // 2 * 2
        super().__init__(scene, presence)
        self.image.set_width(FULL).move_to(ORIGIN)

    def state(self) -> tuple:
        return round(self.clock() * 30), self.dust, self.zoom

    def _pixels(self) -> np.ndarray:
        rgb = (mr.cloth_picture(self.w, round(self.w * 9 / 16), self.clock(), self.dust, zoom=self.zoom) * 255).astype(np.uint8)
        return np.dstack([rgb, np.full(rgb.shape[:2], round(255 * min(max(self.presence, 0), 1)), dtype=np.uint8)])


def _hex(colour: str) -> tuple:
    return tuple(mu._hex_to_rgb(colour))


def lander(at, zoom: float = 1.0, yaw: float = 0.5) -> Stage:
    """Surveyor, simplified: three legs with foot pads, a triangular frame, a mast with two flat panels, the camera."""
    s = Stage(at=at, zoom=zoom, yaw=yaw, pitch=0.12, distance=18)
    metal, dark = "#8C96A3", "#4A5563"
    for k in range(3):
        a = np.pi / 2 + k * 2 * np.pi / 3 + 0.3
        out = np.array([np.cos(a), 0, np.sin(a)])
        hip, foot = 0.62 * out + UP * 0.95, 1.55 * out + UP * 0.08
        s.add_body(Tube(np.array([hip, foot]), metal, width=9))
        s.add_body(Tube(np.array([0.5 * out + UP * 0.42, foot]), dark, width=6))
        s.add_body(Drum(foot - UP * 0.03, 0.26, 0.05, metal, axis=UP, stripe=metal))
        b = a + 2 * np.pi / 3
        nxt = 0.62 * np.array([np.cos(b), 0, np.sin(b)]) + UP * 0.95
        s.add_body(Tube(np.array([hip, nxt]), metal, width=8))
    s.add_body(Drum((0, 0.62, 0), 0.34, 0.24, "#6C7683", axis=UP, stripe="#7C8794"))
    s.add_body(Block((-0.55, 0.80, 0.25), (0.46, 0.40, 0.36), "#7D8896", 0.5))
    s.add_body(Block((0.42, 0.78, 0.42), (0.36, 0.36, 0.32), "#6E7987", -0.4))
    s.add_body(Tube(np.array([[0, 0.9, 0], [0, 2.75, 0]]), metal, width=9))
    tilt = mu.rotation_z(0.42) @ mu.rotation_x(0.25)
    s.add_body(Block((0.42, 2.86, 0), (1.15, 0.05, 1.05), "#2E5C93", pose=lambda: tilt, edge="#6FA3DA"))
    back = mu.rotation_z(-0.55) @ mu.rotation_x(-0.15)
    s.add_body(Block((-0.62, 2.62, 0), (0.95, 0.06, 0.95), "#9AA6B4", pose=lambda: back, edge="#C4CEDA"))
    s.add_body(Drum((0.55, 1.42, 0.35), 0.13, 0.34, "#D5DCE4", axis=(0.15, 1, 0.1), stripe="#D5DCE4"))
    s.add_body(Drum((0.60, 1.80, 0.38), 0.17, 0.09, "#38434F", axis=(0.15, 1, 0.1), stripe="#38434F"))
    for body in s.bodies:
        body.keep_in_frame = False
    return s


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace"]
