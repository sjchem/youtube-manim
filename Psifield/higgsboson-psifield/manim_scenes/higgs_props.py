"""3D props of the Higgs film, all drawn on the projected ``Stage``.

* ``Ocean``         — the hero: the Higgs field drawn as a violet ocean running to the
  horizon. ``level``, ``strike`` and ``launch`` are live; height stands for strength;
* ``Sheet``         — a compact patch of any field, resting at zero or floating above it;
* ``Hat``           — the energy landscape (bowl or Mexican hat) with a ball on it;
* ``Person``        — a figure made of glowing dust, whose electrons can stream away;
* ``toggle``        — the switch in empty space;
* ``Atom``, ``Proton``, ``Tracks``, ``Onion`` — matter, crashes and a layered detector;
* ``lhc_ring``      — the ring with its counter-rotating beams;
* ``MassHistogram`` — the simulated two-photon spectrum filling up.

Every picture of a field is a drawing: height stands for the field's value.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from types import SimpleNamespace

import numpy as np
from manim import (DOWN, LEFT, ORIGIN, PI, RIGHT, UP, Circle, RoundedRectangle, VGroup, VMobject, rate_functions,
                   smooth)

import config as cfg
from manim_scenes.collider_geometry import ColliderBunches, ColliderDetector, ColliderTube
from manim_scenes.common import (Knob, _LiveMixin, decorative, drive, eq, halo, plot_axes, txt)
from manim_scenes.depth_occlusion import MeshFrontLayer
from manim_scenes.stage3d import (_LIGHT, Ball, Block, Body, Curve, Disc, Drum, Face, GlowDots, Grid, Halo, Mesh, Param, Stage, Tag, Tube,
                                  _polys_as_points, _segments_as_points, _value, _vec)
from utils import math_utils as mu
from utils import physics_models as pm


# ----------------------------------------------------------------------------
# The hero: the Higgs field as an ocean
# ----------------------------------------------------------------------------


def _circle_points(centres: np.ndarray, radii: np.ndarray, template: np.ndarray) -> np.ndarray:
    if len(centres) == 0:
        return np.zeros((0, 3))
    pts = template[None, :, :] * radii[:, None, None] + centres[:, None, :]
    pts[:, :, 2] = 0
    return pts.reshape(-1, 3)


_TEMPLATE = Circle(radius=1, num_components=6).points.copy()


class Ocean(Body):
    """The Higgs field as an ocean that runs to the horizon.

    Rows of the grid are spaced wider with distance and fade into the dark, so
    the sheet has no visible edge. ``level`` (1 = today's value, 0 = off) sets the
    height; ``ripples`` are functions (X, Z, clock) -> height added on top. Crests
    glow toward white and carry small glints."""

    FOGS, HEATS = 5, 6

    def __init__(self, stage: Stage, *, level: float = 1.0, rise: float = 1.2, near: float = 9.3, far: float = -32.0,
                 rows: int = 74, cols: int = 104, spread: float = 5.2, swell: float = 0.10, color: str = cfg.HIGGS,
                 opacity: float = 0.95, seed: int = 0) -> None:
        super().__init__()
        self.stage, self.rise, self.opacity, self.tint = stage, rise, opacity, color
        self.level, self.clock, self.swell, self.gleam = Knob(level), Knob(0.0), Knob(swell), Knob(1.0)
        self.ripples: list[Callable] = []
        s = np.linspace(0, 1, rows)
        z = near + (far - near) * (0.40 * s + 0.60 * s * s)
        u = np.linspace(-1, 1, cols)
        self.Z = np.repeat(z[:, None], cols, axis=1)
        self.X = u[None, :] * (spread + 0.62 * (near - self.Z))
        self.fog = np.exp(-((near - self.Z) / 26.0) ** 2) * (1 - 0.6 * np.abs(u)[None, :] ** 4)
        rng = np.random.default_rng(cfg.SEED + 50 + seed)
        self.twinkle = rng.uniform(0, 2 * np.pi, self.X.shape)
        self.lines = []
        for h in range(self.HEATS):
            # Deep violet through violet to white, in small steps, so calm swells never show a hard patch.
            hue = mu.mix(mu.mix(cfg.HIGGS_DEEP, color, 0.42), color, h / 2) if h <= 2 else mu.mix(color, cfg.WHITE, 0.28 * (h - 2))
            for _ in range(self.FOGS):
                self.lines.append(VMobject(stroke_color=hue, stroke_width=1.7 + 0.42 * h, fill_opacity=0))
        self.glow = VMobject(stroke_color=color, stroke_width=11, fill_opacity=0)
        self.glints = VMobject(stroke_width=0, fill_color=mu.mix(color, cfg.WHITE, 0.75), fill_opacity=0.9)
        # A soft violet haze where the ocean meets the dark.
        self.haze = [VMobject(stroke_width=0, fill_color=color, fill_opacity=0) for _ in range(9)]
        self.mob = VGroup(*self.haze, self.glow, *self.lines, self.glints)
        self.bias = -500.0
        self.template = Circle(radius=1, num_components=6).points.copy()
        stage.add_body(self)
        drive(stage, self.clock, 1.0)

    def height(self, X, Z) -> np.ndarray:
        t, a = self.clock.value, self.swell.value
        h = a * (np.sin(0.62 * X + 0.9 * t) * np.cos(0.5 * Z - 0.7 * t) + 0.55 * np.sin(0.35 * X - 0.85 * Z + 1.3 * t)
                 + 0.35 * np.sin(1.25 * X + 0.6 * Z - 1.7 * t))
        return h

    def waves(self, X, Z) -> np.ndarray:
        out = np.zeros(np.broadcast(X, Z).shape)
        for ripple in self.ripples:
            out = out + ripple(X, Z, self.clock.value)
        return out

    def height_at(self, x: float, z: float = 0.0) -> float:
        X, Z = np.array([[float(x)]]), np.array([[float(z)]])
        return float(self.rise * self.level.value + (self.height(X, Z) + self.waves(X, Z))[0, 0])

    def strike(self, x: float = 0.0, z: float = 0.0, delay: float = 0.0, **kwargs) -> None:
        self.ripples.append(ring_ripple(x, z, self.clock.value + delay, **kwargs))

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        calm_part, wave = self.height(self.X, self.Z), self.waves(self.X, self.Z)
        Y = self.rise * self.level.value + calm_part + wave
        rows, cols = Y.shape
        horizon = stage.project(np.array([[0.0, self.rise * self.level.value, self.Z[-1, 0]]]), R)[0][0]
        for k, puff in enumerate(self.haze):
            grow = (k + 1) / len(self.haze)
            puff.points = self.template * [9.6 * grow ** 0.6, 1.9 * grow, 0] + [0.0, horizon[1] - 0.05, 0]
            puff.set_fill(opacity=0.030 * visibility * min(self.gleam.value, 1.6) * (0.35 + 0.65 * self.level.value))
        pts = np.stack([self.X, Y, self.Z], axis=-1).reshape(-1, 3)
        screen, size, _ = stage.project(pts, R)
        self.depth_key = -1e4
        screen, size = screen.reshape(rows, cols, 3), size.reshape(rows, cols)
        crest = np.clip(calm_part / max(2.6 * self.swell.value, 1e-6), 0, 1) * 0.36
        heat = np.clip(crest + np.abs(wave) / 0.42, 0, 1) * min(self.gleam.value, 1.0)
        a = np.concatenate([screen[:, :-1].reshape(-1, 3), screen[:-1].reshape(-1, 3)])
        b = np.concatenate([screen[:, 1:].reshape(-1, 3), screen[1:].reshape(-1, 3)])

        def pair(v):
            return np.concatenate([((v[:, :-1] + v[:, 1:]) / 2).ravel(), ((v[:-1] + v[1:]) / 2).ravel()])

        hs, fs = pair(heat), pair(self.fog)
        # Skip what is far outside the picture or behind the eye.
        keep = (np.abs(a[:, 0]) < 11) & (np.abs(b[:, 0]) < 11) & (np.abs(a[:, 1]) < 7.5) & (np.abs(b[:, 1]) < 7.5)
        hb = np.clip((hs * self.HEATS).astype(int), 0, self.HEATS - 1)
        fb = np.clip((fs * self.FOGS).astype(int), 0, self.FOGS - 1)
        for h in range(self.HEATS):
            for f in range(self.FOGS):
                line, mask = self.lines[h * self.FOGS + f], keep & (hb == h) & (fb == f)
                line.points = self._segments(a[mask], b[mask])
                line.set_stroke(opacity=self.opacity * visibility * ((f + 0.6) / self.FOGS) ** 1.15 * (0.55 + 0.09 * h))
        hot = keep & (hb >= 3) & (fb >= 1)
        self.glow.points = self._segments(a[hot], b[hot])
        self.glow.set_stroke(opacity=0.10 * visibility)
        shine = np.clip((heat - 0.20) * 2.0, 0, 1) * (0.5 + 0.5 * np.sin(2.6 * self.clock.value + self.twinkle)) * self.fog
        chosen = (shine > 0.12) & (np.abs(screen[..., 0]) < 10) & (np.abs(screen[..., 1]) < 6)
        self.glints.points = _circle_points(screen[chosen], 0.045 * size[chosen] * np.sqrt(shine[chosen]) + 0.008, self.template)
        self.glints.set_fill(opacity=0.9 * visibility)

    @staticmethod
    def _segments(a: np.ndarray, b: np.ndarray) -> np.ndarray:
        if len(a) == 0:
            return np.zeros((0, 3))
        pairs = np.empty((2 * len(a), 3))
        pairs[0::2], pairs[1::2] = a, b
        return _segments_as_points(pairs)


def ocean_stage(at=(0.0, -2.2, 0.0), *, zoom: float = 1.0, yaw: float = 0.0, pitch: float = 0.26, sway: float = 0.02,
                distance: float = 15.0, **kwargs) -> tuple[Stage, Ocean]:
    stage = Stage(at, zoom=zoom, yaw=yaw, pitch=pitch, sway=sway, distance=distance)
    return stage, Ocean(stage, **kwargs)


def field_threads(ocean: Ocean, where: Callable[[], np.ndarray], radius: float, *, strands: int = 7, width: float = 2.6,
                  color: str = cfg.HIGGS) -> "Needles":
    """Glowing threads from a particle down to the ocean: how strongly it feels the field (a drawing)."""
    golden = np.pi * (3 - np.sqrt(5))
    k = np.arange(strands)
    fan = np.sqrt((k + 0.5) / strands)
    offsets = np.column_stack([fan * np.cos(golden * k), fan * np.sin(golden * k)])
    steps = 9

    def ends():
        p = np.asarray(where(), dtype=float)
        t = ocean.clock.value
        s = np.linspace(0, 1, steps)
        out = []
        for i, (dx, dz) in enumerate(offsets):
            top = p + [0.55 * radius * dx, -0.8 * radius, 0.55 * radius * dz]
            x, z = p[0] + 1.7 * radius * dx, p[2] + 1.7 * radius * dz
            foot = np.array([x, ocean.height_at(x, z), z])
            line = top + np.outer(s, foot - top)
            line[:, 0] += 0.07 * np.sin(np.pi * s) * np.sin(3.1 * t + 1.9 * i + 5 * s)
            pair = np.empty((2 * (steps - 1), 3))
            pair[0::2], pair[1::2] = line[:-1], line[1:]
            out.append(pair)
        return np.concatenate(out)

    threads = Needles(ends, mu.mix(color, cfg.WHITE, 0.3), width=width, opacity=0.9)
    threads.bias = 0.5
    return threads


def ring_ripple(cx: float, cz: float, t0: float, *, amp: float = 1.1, speed: float = 2.4, width: float = 0.85,
                k: float = 2.8, decay: float = 0.16, core: float = 1.0) -> Callable:
    """A splash at (cx, cz): a wobble in place that sends a ring outward and dies away."""
    def ripple(X: np.ndarray, Z: np.ndarray, clock: float) -> np.ndarray:
        age = clock - t0
        if age <= 0:
            return np.zeros(np.broadcast(X, Z).shape)
        r = np.sqrt((X - cx) ** 2 + (Z - cz) ** 2)
        s = speed * age
        ring = np.exp(-((r - s) ** 2) / (2 * width ** 2)) / np.sqrt(1 + 0.55 * s) * np.cos(k * (r - s))
        middle = core * np.exp(-(r ** 2) / 1.1 - 0.55 * age) * np.cos(4.2 * age)
        return amp * np.exp(-decay * age) * (0.75 * ring + middle) * min(age / 0.18, 1.0)
    return ripple


# ----------------------------------------------------------------------------
# Compact field sheets and their ripples
# ----------------------------------------------------------------------------


def packet(X, Z, x0: float, amp: float, *, z0: float = 0.0, k: float = 3.0, width: float = 0.75,
           phase: float = 0.0) -> np.ndarray:
    """One localized ripple: a smooth envelope times a carrier wave."""
    d, e = X - x0, Z - z0
    return amp * np.exp(-(d * d + e * e) / (2 * width ** 2)) * np.cos(k * d - phase)


def calm(X, Z, t: float, amp: float = 0.045) -> np.ndarray:
    """A faint slow swell, so no sheet is ever frozen."""
    return amp * np.sin(1.3 * X + 1.7 * t) * np.cos(1.1 * Z - 1.1 * t)


def ring_wave(X, Z, t: float, *, at=(0.0, 0.0), amp: float = 0.35, k: float = 3.4, speed: float = 1.6,
              soft: float = 0.5) -> np.ndarray:
    """A circular wave running out from ``at``; it has reached radius speed × t."""
    r = np.hypot(X - at[0], Z - at[1])
    front = 1 / (1 + np.exp(np.clip((r - speed * max(t, 0.0)) / 0.28, -40, 40)))
    return amp * front * np.cos(k * r - k * speed * t) / np.sqrt(1 + r / soft) * (0.0 if t <= 0 else 1.0)


def field_sheet(stage: Stage, height: Callable, color: str, *, y0=0.0, span_x: float = 6.4, span_z: float = 2.6,
                nx: int = 60, nz: int = 17, heat_scale: float = 0.45, width: float = 1.9, opacity: float = 0.75,
                presence: float = 1.0, heat: Callable | None = None, centre=(0.0, 0.0), hot: str = cfg.WHITE) -> Mesh:
    """A live wireframe sheet at height ``y0 + height(X, Z)``; displaced parts glow toward white.
    ``y0`` may be a number or a zero-argument function."""
    X, Z = np.meshgrid(np.linspace(-span_x, span_x, nx) + centre[0], np.linspace(-span_z, span_z, nz) + centre[1])
    cache = {}

    def grid() -> np.ndarray:
        cache["h"] = np.asarray(height(X, Z), dtype=float) * np.ones_like(X)
        return np.stack([X, _value(y0) + cache["h"], Z], axis=-1)

    mesh = Mesh(grid, color, heat=(lambda: heat(X, Z)) if heat else (lambda: np.abs(cache["h"]) / heat_scale),
                hot=hot, width=width, opacity=opacity)
    mesh.presence = presence
    stage.add_body(mesh)
    return mesh


class Needles(Body):
    """Many short separate strokes from live endpoint pairs: iron filings, wave stems, streaks."""

    def __init__(self, ends, color: str, *, width: float = 2.4, opacity: float = 0.85, bias: float = 0.0) -> None:
        super().__init__()
        self.ends, self.opacity, self.bias = ends, opacity, bias
        self.line = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
        self.mob = VGroup(self.line)

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        screen, _, depth = stage.project(np.asarray(_value(self.ends), dtype=float), R)
        self.depth_key = float(depth.mean())
        self.line.points = _segments_as_points(screen)
        self.line.set_stroke(opacity=self.opacity * visibility)


# ----------------------------------------------------------------------------
# The energy landscape
# ----------------------------------------------------------------------------


def cooling_height(r, temperature: float, r_max: float = 1.5) -> np.ndarray:
    """The warm potential, shifted so its lowest point is 0 and rescaled so its rim is 1 (schematic)."""
    grid = np.linspace(0, r_max, 200)
    v = pm.warm_hat(grid, temperature)
    low, rim = float(v.min()), float(pm.warm_hat(r_max, temperature))
    return (pm.warm_hat(np.asarray(r, dtype=float), temperature) - low) / max(rim - low, 1e-6)


class Hat:
    """An energy landscape as a polar wireframe with a gold ball resting on it.

    ``shape(r)`` gives the height at field strength r (in units of today's value)
    and may read live knobs. ``out`` and ``around`` place the ball. The lowest
    ground glows, so the valley is always visible."""

    def __init__(self, stage: Stage, shape: Callable[[np.ndarray], np.ndarray], *, r_max: float = 1.5, wide: float = 2.3,
                 tall: float = 2.4, rings: int = 20, spokes: int = 56, out: float = 0.0, around: float = 1.1,
                 ball: float = 0.21, color: str = cfg.HIGGS, opacity: float = 0.85) -> None:
        self.stage, self.shape, self.wide, self.tall = stage, shape, wide, tall
        self.out, self.around = Knob(out), Knob(around)
        r, a = np.meshgrid(np.linspace(0.0, r_max, rings), np.linspace(0, 2 * np.pi, spokes + 1))
        cache = {}

        def grid() -> np.ndarray:
            cache["h"] = np.asarray(shape(r), dtype=float)
            return np.stack([wide * r * np.cos(a), tall * cache["h"], wide * r * np.sin(a)], axis=-1)

        def heat() -> np.ndarray:
            h = cache["h"]
            return np.clip(1 - (h - h.min()) / 0.22, 0, 1) * 0.8

        self.mesh = Mesh(grid, color, heat=heat, width=1.9, opacity=opacity)
        self.mesh.shape, self.mesh.scale_xz, self.mesh.scale_y = shape, wide, tall
        self.ball = Ball(on_hat(self.mesh, self.out, self.around, lift=ball), ball, cfg.GOLD, layers=22)
        self.shine = Halo(self.ball, cfg.GOLD, reach=2.9, peak=0.34)
        self.front = MeshFrontLayer(self.mesh, (self.ball,))
        self.ball.bias, self.shine.bias = 5, 4.9
        self.mesh.keep_in_frame = False
        stage.add_body(self.mesh, self.shine, self.ball, self.front)

    def bodies(self) -> list[Body]:
        return [self.mesh, self.front, self.shine, self.ball]


def on_hat(mesh: Mesh, r: Callable[[], float], theta: Callable[[], float], lift: float = 0.26) -> Callable[[], np.ndarray]:
    """A live world point on the hat's surface at polar (r, theta), offset along its normal by a ball's radius."""
    def where() -> np.ndarray:
        rr, tt = float(r()), float(theta())
        y = mesh.scale_y * float(np.asarray(mesh.shape(np.array([abs(rr)])))[0])
        # Offset along the surface normal, so the ball touches a sloping wall.
        eps = 1e-4
        slope = mesh.scale_y * float((mesh.shape(np.array([abs(rr) + eps]))
                                     - mesh.shape(np.array([max(0., abs(rr) - eps)])))[0]) / (2 * eps * mesh.scale_xz)
        slope *= np.sign(rr)
        normal = np.array([-slope * np.cos(tt), 1.0, -slope * np.sin(tt)])
        normal /= np.linalg.norm(normal)
        point = np.array([mesh.scale_xz * rr * np.cos(tt), y, mesh.scale_xz * rr * np.sin(tt)])
        return point + lift * normal
    return where


def pencil_body(stage: Stage, tilt: Callable[[], float], azimuth: Callable[[], float], *, length: float = 2.6,
                color: str = cfg.GOLD) -> SimpleNamespace:
    """A pencil standing on its tip at the origin of a stage, tilted by ``tilt`` toward ``azimuth``."""
    def axis() -> np.ndarray:
        t, a = float(tilt()), float(azimuth())
        return np.array([np.sin(t) * np.cos(a), np.cos(t), np.sin(t) * np.sin(a)])

    def lift() -> np.ndarray:
        return np.array([0.0, 0.08 * np.sin(float(tilt())), 0.0])

    shaft = Tube(lambda: np.array([lift() + axis() * length * 0.18, lift() + axis() * length]), color, width=20)
    tip = Tube(lambda: np.array([lift(), lift() + axis() * length * 0.18]), "#D8B48A", width=11)
    lead = Ball(lambda: lift(), 0.06, "#333A44")
    eraser = Ball(lambda: lift() + axis() * length * 1.02, 0.13, cfg.ROSE)
    shadow = Curve(lambda: np.array([[0, 0.002, 0], [axis()[0] * length, 0.002, axis()[2] * length]]),
                   cfg.BG, width=10, glow=False, opacity=0.6)
    stage.add_body(shadow, shaft, tip, lead, eraser)
    for b in (shaft, tip, lead, eraser):
        b.keep_in_frame = True
    return SimpleNamespace(shaft=shaft, tip=tip, lead=lead, eraser=eraser, shadow=shadow,
                           items=(shadow, shaft, tip, lead, eraser), axis=axis)


# ----------------------------------------------------------------------------
# Everyday things in 3D
# ----------------------------------------------------------------------------


class LitSurface(Body):
    """A shaded surface from an (R, C, 3) grid of points (array or function).

    Quads facing away from the eye are skipped; the rest are gathered into
    brightness bands under the stage light, one path per band, so a smooth
    ball costs a dozen paths instead of a thousand."""

    def __init__(self, grid, color: str, *, bands: int = 16, opacity: float = 1.0, gloss: float = 0.55,
                 bias: float = 0.0, ambient: float = 0.16) -> None:
        super().__init__()
        self.grid, self.opacity, self.bias, self.bands, self.ambient = grid, opacity, bias, bands, ambient
        tints = []
        for k in range(bands):
            b = k / (bands - 1)
            base = mu.shade(color, 0.16 + 0.95 * min(b / 0.82, 1.0))
            tints.append(mu.mix(base, cfg.WHITE, gloss * max(0.0, (b - 0.8) / 0.2) ** 2))
        self.parts = [VMobject(stroke_color=c, stroke_width=1.1, fill_color=c, fill_opacity=opacity) for c in tints]
        self.mob = VGroup(*self.parts)

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        pts = np.asarray(_value(self.grid), dtype=float)
        rows, cols = pts.shape[:2]
        screen, _, depth = stage.project(pts.reshape(-1, 3), R)
        self.depth_key = float(depth.mean())
        view = (pts.reshape(-1, 3) @ R.T).reshape(rows, cols, 3)
        screen = screen.reshape(rows, cols, 3)
        a, b, c, d = view[:-1, :-1], view[:-1, 1:], view[1:, 1:], view[1:, :-1]
        normal = np.cross(c - a, d - b)
        length = np.linalg.norm(normal, axis=-1, keepdims=True)
        normal = normal / np.maximum(length, 1e-12)
        middle = (a + b + c + d) / 4
        outward = middle - view.reshape(-1, 3).mean(axis=0)
        if float(np.sum(normal * outward)) < 0:      # one consistent orientation for the whole surface
            normal = -normal
        eye = np.array([0.0, 0.0, stage.distance])
        facing = np.sum(normal * (eye - middle), axis=-1) > 0
        light = self.ambient + (1 - self.ambient) * np.clip(normal @ _LIGHT, 0, 1)
        band = np.clip((light * self.bands).astype(int), 0, self.bands - 1)
        quads = np.stack([screen[:-1, :-1], screen[:-1, 1:], screen[1:, 1:], screen[1:, :-1]], axis=2)
        for k, part in enumerate(self.parts):
            chosen = quads[facing & (band == k)]
            if len(chosen):
                p, q = chosen, np.roll(chosen, -1, axis=1)
                part.points = np.stack([p, p + (q - p) / 3, p + 2 * (q - p) / 3, q], axis=2).reshape(-1, 3)
            else:
                part.points = np.zeros((0, 3))
            part.set_fill(opacity=self.opacity * visibility)
            part.set_stroke(opacity=self.opacity * visibility if visibility > 0.98 and self.opacity > 0.98 else 0)


def sphere_grid(centre=(0.0, 0.0, 0.0), radius: float = 1.0, rows: int = 18, cols: int = 36) -> np.ndarray:
    th = np.linspace(0, np.pi, rows + 1)[:, None]
    ph = np.linspace(0, 2 * np.pi, cols + 1)[None, :]
    return np.asarray(centre) + radius * np.stack([np.sin(th) * np.cos(ph), np.cos(th) * np.ones_like(ph),
                                                   np.sin(th) * np.sin(ph)], axis=-1)


def revolve(profile: Sequence[tuple[float, float]], *, cols: int = 40, smooth_to: int = 40) -> np.ndarray:
    """A surface of revolution about y from (radius, height) knots, resampled along its length."""
    p = np.asarray(profile, dtype=float)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    at = np.linspace(0, s[-1], smooth_to)
    r, y = np.interp(at, s, p[:, 0]), np.interp(at, s, p[:, 1])
    a = np.linspace(0, 2 * np.pi, cols + 1)
    return np.stack([r[:, None] * np.cos(a), y[:, None] * np.ones_like(a), r[:, None] * np.sin(a)], axis=-1)


def posed(grid: np.ndarray, at, turn: Callable[[], np.ndarray] | None = None, size: float | Knob = 1.0) -> Callable:
    """A live, moved, turned and scaled copy of a fixed (R, C, 3) or (n, 3) array of points."""
    def points():
        k = size.value if isinstance(size, Knob) else size
        R = turn() if turn else np.eye(3)
        return (k * grid.reshape(-1, 3) @ R.T + _vec(at)).reshape(grid.shape)
    return points


def heap_points(count: int, radius: float) -> np.ndarray:
    """Centres of ``count`` equal balls piled into a tidy cone-shaped heap on y = 0."""
    out, layer, n = [], 0, count
    reach = 1
    while sum(3 * k * (k + 1) + 1 for k in range(reach + 1)) < count:
        reach += 1
    while n > 0:
        hexes = [(q, r) for q in range(-reach, reach + 1) for r in range(-reach, reach + 1) if abs(q + r) <= reach]
        spots = sorted(([2 * radius * (q + r / 2), 2 * radius * r * np.sqrt(3) / 2] for q, r in hexes), key=lambda p: np.hypot(*p))
        for x, z in spots[: n]:
            out.append([x + (layer % 2) * radius, radius * (1 + 1.633 * layer), z + (layer % 2) * radius / np.sqrt(3)])
        n -= len(spots[: n])
        layer, reach = layer + 1, max(reach - 1, 0)
    return np.array(out)


def bowling_ball(stage: Stage, at, radius: float, turn: Callable[[], np.ndarray]) -> list[Body]:
    """A glossy ball with three finger holes that turn with it."""
    skin = LitSurface(posed(sphere_grid(rows=30, cols=60), at, turn, radius), cfg.BOWLING, bands=34, gloss=0.8)
    holes = []
    for a, b in ((0.10, 0.16), (-0.16, 0.18), (-0.02, -0.16)):
        d = mu.unit(np.array([a, 0.30 + b, 1.0]))
        ring = np.linspace(0, 2 * np.pi, 20)
        f = mu.frame_from_axis(d)
        rim = d * 0.992 + 0.085 * (np.outer(np.cos(ring), f[:, 0]) + np.outer(np.sin(ring), f[:, 1]))
        hole = Face(posed(rim, at, turn, radius), "#070A12", opacity=0.95, edge_opacity=0.3)
        hole.bias, hole.normal = 3.0, d
        holes.append(hole)
    stage.add_body(skin, *holes)
    return [skin, *holes]


def bottle(stage: Stage, at, turn: Callable[[], np.ndarray], size: float = 1.0) -> list[Body]:
    """A champagne bottle: green glass, gold foil, a pale label band."""
    glass = [(0.0, -1.5), (0.44, -1.5), (0.5, -1.42), (0.5, -0.1), (0.46, 0.2), (0.3, 0.62), (0.2, 0.95)]
    foil = [(0.2, 0.93), (0.205, 1.3), (0.24, 1.36), (0.235, 1.52), (0.16, 1.62), (0.0, 1.64)]
    label = [(0.512, -1.05), (0.512, -0.35)]
    parts = [LitSurface(posed(revolve(glass), at, turn, size), "#2F8F5B", bands=30, gloss=0.8),
             LitSurface(posed(revolve(foil, smooth_to=24), at, turn, size), cfg.GOLD, bands=24, gloss=0.7),
             LitSurface(posed(revolve(label, smooth_to=6), at, turn, size), "#EFE6CC", bands=20, gloss=0.1)]
    for k, part in enumerate(parts):
        part.bias = k + 1.0
    stage.add_body(*parts)
    return parts


def bell(stage: Stage, at, swing: Callable[[], float], size: float = 1.0) -> list[Body]:
    """A bronze bell hanging from ``at``, swinging about its top."""
    shape = [(0.0, 0.0), (0.22, -0.02), (0.42, -0.16), (0.52, -0.5), (0.58, -0.95), (0.74, -1.35), (0.98, -1.62), (1.0, -1.72)]
    turn = lambda: mu.rotation_z(swing())  # noqa: E731
    skin = LitSurface(posed(revolve(shape, cols=54), at, turn, size), "#C98A3C", bands=34, gloss=0.8)
    a = np.linspace(0, 2 * np.pi, 60)
    lip = Curve(posed(np.column_stack([np.cos(a), np.full(60, -1.72), np.sin(a)]), at, turn, size), "#F2C878", width=4, glow=False)
    clapper = Ball(lambda: _vec(at) + size * (mu.rotation_z(1.7 * swing()) @ np.array([0, -1.82, 0])), 0.16 * size, "#8A5A22", layers=12)
    lip.bias, clapper.bias = 1.0, -1.0
    stage.add_body(clapper, skin, lip)
    return [skin, lip, clapper]


def car(stage: Stage, at, heading: Callable[[], float] | float = 0.0, size: float = 1.0, color: str = "#C8D4E6") -> list[Body]:
    """A small family car: an extruded side profile with a glass cabin and four wheels."""
    turn = lambda: mu.rotation_y(_value(heading))  # noqa: E731
    lower = np.array([[-1.55, 0.0], [1.55, 0.0], [1.6, 0.32], [1.05, 0.46], [-1.25, 0.5], [-1.6, 0.4]])
    cabin = np.array([[-1.12, 0.48], [0.82, 0.46], [0.3, 0.95], [-0.72, 0.97]])
    parts = []

    def slab(outline, half, tint, bias, opacity=1.0):
        n = len(outline)
        rgb_order = [(k, (k + 1) % n) for k in range(n)]
        quads = [np.array([[*outline[i], -half], [*outline[j], -half], [*outline[j], half], [*outline[i], half]]) for i, j in rgb_order]
        quads += [np.array([[*p, s * half] for p in outline]) for s in (-1, 1)]
        faces = PrismFaces(quads, tint, at, turn, size, opacity)
        faces.bias = bias
        return faces

    parts.append(slab(lower, 0.68, color, 1.0))
    parts.append(slab(cabin, 0.56, "#6FA8D8", 1.4, 0.92))
    for x in (-0.95, 0.95):
        for z in (-0.62, 0.62):
            wheel = Drum(lambda x=x, z=z: _vec(at) + size * (turn() @ np.array([x, 0.0, z])), 0.30 * size, 0.10 * size, "#2A3140",
                         axis=(0, 0, 1), sectors=2, stripe="#3A4458", pose=turn)
            wheel.bias = 1.8 if z > 0 else 0.0
            parts.append(wheel)
    stage.add_body(*parts)
    return parts


class PrismFaces(Body):
    """Flat faces of a closed solid, each lit by its normal and drawn far to near."""

    def __init__(self, quads, color: str, at, turn, size: float, opacity: float = 1.0) -> None:
        super().__init__()
        self.quads, self.tint, self.at, self.turn_by, self.size, self.opacity = quads, color, at, turn, size, opacity
        self.centre = np.mean([q.mean(axis=0) for q in quads], axis=0)
        self.faces = [VMobject(stroke_width=1.0, fill_opacity=opacity) for _ in quads]
        self.mob = VGroup(*self.faces)
        self.keep_in_frame = True

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        T, order = self.turn_by(), []
        for k, (quad, face) in enumerate(zip(self.quads, self.faces)):
            screen, _, depth = stage.project(self.size * quad @ T.T + _vec(self.at), R)
            normal = np.cross(quad[1] - quad[0], quad[2] - quad[1])
            if np.dot(normal, quad.mean(axis=0) - self.centre) < 0:
                normal = -normal
            lit = 0.34 + 0.66 * max(0.0, float(np.dot(mu.unit(R @ T @ normal), _LIGHT)))
            tone = mu.shade(self.tint, min(1.15 * lit, 1.0))
            face.set_points_as_corners([*screen, screen[0]])
            face.set_fill(tone, opacity=self.opacity * visibility).set_stroke(mu.mix(tone, cfg.WHITE, 0.25), opacity=0.6 * visibility)
            order.append((float(depth.mean()), k))
        self.depth_key = float(np.mean([d for d, _ in order]))
        self.mob.submobjects = [self.faces[k] for _, k in sorted(order)]


def fish(stage: Stage, clock: Knob, at, size: float = 1.0, color: str = "#FF9F6B") -> list[Body]:
    """A little fish facing +x: a tapered lit body, a beating tail, a fin and an eye."""
    along = np.linspace(-1, 1, 26)
    girth = 0.42 * np.sqrt(np.clip(1 - along ** 2, 0, 1)) * (1 - 0.32 * (along < 0) * np.abs(along)) + 0.015
    a = np.linspace(0, 2 * np.pi, 29)
    skin = np.stack([along[:, None] * np.ones_like(a), girth[:, None] * np.sin(a), 0.55 * girth[:, None] * np.cos(a)], axis=-1)
    beat = lambda: 0.45 * np.sin(6.0 * clock.value)  # noqa: E731
    parts = [LitSurface(posed(skin, at, None, size), color, bands=30, gloss=0.5)]

    def tail():
        b = beat()
        p = np.array([[-0.88, 0, 0], [-1.5, 0.42, 0], [-1.34, 0, 0], [-1.5, -0.42, 0]])
        p[1:, 2] = b * np.array([0.6, 0.5, 0.6])
        return list(size * p + _vec(at))

    parts.append(Face(tail, color, opacity=0.95, edge_opacity=0.9))
    parts.append(Face(lambda: list(size * np.array([[-0.25, 0.36, 0], [0.3, 0.38, 0], [-0.3, 0.72, 0]]) + _vec(at)), color, opacity=0.9))
    parts.append(Ball(lambda: _vec(at) + size * np.array([0.62, 0.09, 0.2]), 0.075 * size, "#0D111C", layers=8))
    parts[1].bias, parts[2].bias, parts[3].bias = -0.5, -0.4, 2.0
    stage.add_body(*parts)
    return parts


class Magnet:
    """A bar magnet along x with its computed field lines copied round the axis."""

    def __init__(self, stage: Stage, *, at=(0.0, 0.0, 0.0), half: float = 1.3, thick: float = 0.62,
                 angles: Sequence[float] = (0.35, 0.8, 1.3, 1.85), wraps: int = 8, unit: float = 1.3,
                 opacity: float = 0.75, flip: bool = False) -> None:
        self.stage, self.at = stage, at
        sign = -1 if flip else 1
        self.north = Block(lambda: _vec(self.at) + [sign * half / 2, 0, 0], (half, thick, thick), "#E4574F")
        self.south = Block(lambda: _vec(self.at) - [sign * half / 2, 0, 0], (half, thick, thick), "#4E86E0")
        self.lines, self.slice = [], []
        self.reach = Knob(1.0)
        for w in range(wraps):
            turn = mu.rotation_x(2 * np.pi * w / wraps)
            family = []
            for angle in angles:
                line = pm.field_line(angle)
                family.append(line)
                if np.hypot(line[-1][0] + 1, line[-1][1]) > 0.2:   # leaves the picture: its twin arrives at S
                    family.append(line * [-1, 1])
            for line in family:
                line = line[::4] * unit
                pts = np.column_stack([sign * line, np.zeros(len(line))]) @ turn.T

                def grown(pts=pts):
                    n = max(2, int(len(pts) * self.reach.value))
                    return _vec(self.at) + pts[:n]
                curve = Curve(grown, cfg.TEAL, width=2.2, glow=False, opacity=opacity)
                curve.presence = 0.0
                (self.slice if w in (0, wraps // 2) else self.lines).append(curve)
        stage.add_body(self.north, self.south, *self.slice, *self.lines)

    def show_slice(self, value: float, **kw) -> list[Param]:
        return [self.stage.fade(c, value, **kw) for c in self.slice]

    def show_lines(self, value: float, **kw) -> list[Param]:
        return [self.stage.fade(c, value, **kw) for c in self.lines]


# ----------------------------------------------------------------------------
# People, the switch, matter
# ----------------------------------------------------------------------------


def person_points(n: int, rng) -> np.ndarray:
    """Dust filling a simple standing figure (head tipped back, one arm holding something up); height about 4."""
    def capsule(a, b, ra, rb, count):
        a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
        s = rng.random(count)
        frame = mu.frame_from_axis(b - a)
        ang, rad = rng.uniform(0, 2 * np.pi, count), np.sqrt(rng.random(count)) * (ra + (rb - ra) * s)
        return a + np.outer(s, b - a) + np.outer(rad * np.cos(ang), frame[:, 0]) + np.outer(rad * np.sin(ang), frame[:, 1])

    head = rng.normal(size=(int(0.17 * n), 3))
    head = head / np.linalg.norm(head, axis=1, keepdims=True) * 0.34 * rng.random((len(head), 1)) ** (1 / 3)
    parts = [head * [0.92, 1.12, 1.0] + [0.05, 3.62, 0.0],
             capsule([0, 3.1, 0], [0, 3.3, 0], 0.13, 0.13, int(0.03 * n)),
             capsule([0, 1.75, 0], [0, 3.0, 0], 0.33, 0.46, int(0.34 * n)),
             capsule([-0.18, 0, 0], [-0.17, 1.8, 0], 0.13, 0.22, int(0.13 * n)),
             capsule([0.18, 0, 0], [0.17, 1.8, 0], 0.13, 0.22, int(0.13 * n)),
             capsule([-0.52, 2.85, 0], [-0.66, 1.65, 0.05], 0.14, 0.09, int(0.09 * n)),
             capsule([0.48, 2.85, 0], [0.95, 2.2, 0.15], 0.14, 0.10, int(0.05 * n)),
             capsule([0.95, 2.2, 0.15], [1.45, 2.75, 0.3], 0.10, 0.08, int(0.05 * n))]
    return np.vstack(parts)


class Pawn:
    """A simple standing guest: a body and a round head, with a glow at its feet."""

    def __init__(self, stage: Stage, where: Callable[[], np.ndarray], color: str, *, tall: float = 1.0) -> None:
        self.stage = stage
        self.trunk = Tube(lambda: np.array([where() + [0, 0.05, 0], where() + [0, 0.62 * tall, 0]]), color, width=26 * tall)
        self.head = Ball(lambda: where() + np.array([0, 0.88 * tall, 0]), 0.21 * tall, color, layers=20)
        self.glow = Halo(self.head, color, reach=3.0, peak=0.3)
        self.trunk.bias, self.head.bias, self.glow.bias = 0.4, 0.5, 0.3
        for b in self.bodies():
            b.keep_in_frame = False
        stage.add_body(self.glow, self.trunk, self.head)

    def bodies(self) -> list[Body]:
        return [self.trunk, self.head, self.glow]

    def fade_in_place(self, value: float) -> None:
        for b in self.bodies():
            b.presence = value

    def show(self, value: float, **kwargs) -> list[Param]:
        return [self.stage.fade(b, value, **kwargs) for b in self.bodies()]


class Crowd:
    """Violet guests spread over a floor. With ``pull`` = 1 those near ``focus()`` (x, z) crowd in on it.

    Positions are a smooth function of the focus, so the crowd follows a moving star:
    a guest at distance d < reach is drawn in to ``reach * (tight + (1 - tight) (d / reach)^p)``."""

    def __init__(self, stage: Stage, clock: Knob, *, rows: int = 6, cols: int = 11, step: float = 1.1, seed: int = 0,
                 reach: float = 3.4, tight: float = 0.28) -> None:
        rng = np.random.default_rng(cfg.SEED + 70 + seed)
        gx, gz = np.meshgrid((np.arange(cols) - (cols - 1) / 2) * step, (np.arange(rows) - (rows - 1) / 2) * step)
        # A clear aisle lets the viewer follow the two arrivals.
        gz += 0.48 * np.sign(gz)
        self.home = np.column_stack([gx.ravel(), gz.ravel()]) + rng.normal(0, 0.13, (rows * cols, 2))
        self.phase, self.clock, self.pull = rng.uniform(0, 2 * np.pi, len(self.home)), clock, Knob(0.0)
        self.focus = lambda: np.array([0.0, 0.0])
        self.reach, self.tight = reach, tight
        order = np.argsort(self.home[:, 1])
        self.home, self.phase = self.home[order], self.phase[order]
        # Depth bands let guests pass in front of or behind the visitor.
        self.bodies: list[Body] = []
        for part in np.array_split(np.arange(len(self.home)), 5):
            trunks = Needles(lambda part=part: self._pairs(part), mu.mix(cfg.HIGGS_DEEP, cfg.HIGGS, 0.55), width=12, opacity=0.95)
            heads = GlowDots(lambda part=part: self.spots()[part] + [0, 0.62, 0], cfg.HIGGS, radius=0.135, reach=1.9)
            heads.bias = 0.05
            for b in (trunks, heads):
                b.keep_in_frame = False
            self.bodies += [trunks, heads]
            stage.add_body(trunks, heads)

    def spots(self) -> np.ndarray:
        p = self.home + 0.05 * np.column_stack([np.sin(1.4 * self.clock.value + self.phase), np.cos(1.1 * self.clock.value + 2 * self.phase)])
        f = np.asarray(self.focus())
        d = np.linalg.norm(p - f, axis=1)
        s = np.clip(d / self.reach, 1e-6, 1)
        near = self.reach * (self.tight + (1 - self.tight) * s ** 4.0)
        k = np.where(d < self.reach, near / np.maximum(d, 1e-6), 1.0)
        k = 1 + self.pull.value * (np.minimum(k, 6.0) - 1)
        p = f + (p - f) * k[:, None]
        return np.column_stack([p[:, 0], np.zeros(len(p)), p[:, 1]])

    def _pairs(self, part) -> np.ndarray:
        q = self.spots()[part]
        out = np.empty((2 * len(q), 3))
        out[0::2], out[1::2] = q + [0, 0.04, 0], q + [0, 0.46, 0]
        return out


class Person:
    """A standing figure of glowing dust. ``electrons`` is the part that can ``leave`` (0 = in place, 1 = gone);
    ``body`` is the heavy rest. ``at`` is where the feet are."""

    def __init__(self, stage: Stage, clock: Knob, *, at=(0.0, 0.0, 0.0), size: float = 0.9, dots: int = 1500,
                 share: float = 0.6, seed: int = 0, reach: float = 26.0) -> None:
        rng = np.random.default_rng(cfg.SEED + 60 + seed)
        points = rng.permutation(person_points(dots, rng))
        cut = int(len(points) * share)
        self.stage, self.at, self.size = stage, at, Knob(size)
        self.leave, self.crumble = Knob(0.0), Knob(0.0)
        light, heavy = points[:cut], points[cut:]
        fly = rng.normal(size=light.shape) * [1.0, 0.8, 0.7]
        fly /= np.linalg.norm(fly, axis=1, keepdims=True)
        wait = 0.55 * (1 - (light[:, 1] / 4.0)) + 0.12 * rng.random(len(light))
        phase = rng.uniform(0, 2 * np.pi, len(light))
        drift = rng.normal(size=heavy.shape) * 0.45
        hue = rng.uniform(0, 2 * np.pi, len(heavy))

        def base(local, seedling):
            jitter = 0.022 * np.sin(4.4 * clock.value + 7 * local[:, ::-1] + seedling[:, None])
            return _vec(self.at) + self.size.value * (local + jitter)

        def flying():
            s = np.clip(self.leave.value * 1.7 - wait, 0, None)[:, None]
            return base(light, phase) + fly * reach * s ** 1.6

        def staying():
            c = self.crumble.value
            pts = base(heavy, hue) + self.size.value * drift * c * 1.6
            pts[:, 1] -= 0.55 * self.size.value * heavy[:, 1] * c * c
            return pts

        self.electrons = GlowDots(flying, cfg.ELECTRON, radius=0.034, reach=3.0,
                                  alpha=lambda: 0.55 + 0.45 * np.sin(2.1 * clock.value + phase))
        self.body = GlowDots(staying, cfg.PERSON, radius=0.032, reach=2.6)
        for part, bias in ((self.body, 40.0), (self.electrons, 41.0)):
            part.bias, part.keep_in_frame = bias, False
        stage.add_body(self.body, self.electrons)

    def show(self, value: float, **kwargs) -> list[Param]:
        return [self.stage.fade(self.body, value, **kwargs), self.stage.fade(self.electrons, value, **kwargs)]


def toggle(on: Knob, *, width: float = 1.9, label: str | None = None) -> VGroup:
    """The switch: a glowing pill whose knob slides with ``on`` (1 = on, 0 = off)."""
    h = 0.46 * width
    pill = RoundedRectangle(width=width, height=h, corner_radius=h / 2 - 0.001, stroke_width=3.5, fill_opacity=1)
    knob = Circle(radius=0.38 * h, stroke_width=0, fill_opacity=1)
    glow = halo(0.62 * width, cfg.HIGGS, layers=10, peak_opacity=0.22)
    alphas = [m.get_fill_opacity() for m in glow]
    group = VGroup(glow, pill, knob)

    def follow(_m=None):
        v = float(np.clip(on.value, 0, 1))
        pill.set_fill(mu.mix(cfg.PANEL_2, cfg.HIGGS, 0.8 * v)).set_stroke(mu.mix(cfg.MUTED, cfg.HIGGS, v))
        knob.set_fill(mu.mix(cfg.MUTED, cfg.WHITE, v))
        knob.move_to(pill.get_center() + RIGHT * (v - 0.5) * (width - h))
        glow.move_to(pill)
        for layer, alpha in zip(glow, alphas):
            layer.set_fill(opacity=alpha * (0.12 + 0.88 * v))

    follow()
    group.follow, group.pill, group.knob, group.glow, group.alphas = follow, pill, knob, glow, alphas
    if label:
        group.add(txt(label, cfg.FONT["small"], cfg.MUTED).next_to(pill, DOWN, buff=0.22))
    return group


class Atom:
    """A small nucleus (p rose, n grey) inside a shimmering electron cloud. ``size`` and ``at`` are live."""

    def __init__(self, stage: Stage, clock: Knob, *, at=(0.0, 0.0, 0.0), size: float = 1.0, dots: int = 260,
                 protons: int = 6, neutrons: int = 6, seed: int = 0, dot_radius: float = 0.035,
                 color: str = cfg.ELECTRON) -> None:
        self.stage, self.clock, self.size = stage, clock, Knob(size)
        self.at = at
        rng = np.random.default_rng(cfg.SEED + 700 + seed)
        # Radii from the hydrogen-like 1s distribution r^2 e^{-2r} (a gamma law), clipped to the drawn size.
        radii = np.clip(rng.gamma(3.0, 0.5, dots) / 1.9, 0.12, 1.75)
        u = rng.normal(size=(dots, 3))
        self._cloud = u / np.linalg.norm(u, axis=1, keepdims=True) * radii[:, None]
        self._phase = rng.uniform(0, 2 * np.pi, dots)
        self.cloud = GlowDots(lambda: self.centre() + self.size.value * self._cloud @ mu.rotation_y(0.5 * clock.value).T,
                              color, radius=dot_radius, reach=3.4,
                              alpha=lambda: 0.35 + 0.65 * np.clip(np.sin(1.9 * clock.value + self._phase), 0, 1))
        self.balls = []
        n = protons + neutrons
        golden = np.pi * (3 - np.sqrt(5))
        kinds = ([cfg.QUARK] * protons + [cfg.NEUTRON] * neutrons)
        rng.shuffle(kinds)
        for i in range(n):
            y = 1 - 2 * (i + 0.5) / n
            d = np.array([np.sqrt(1 - y * y) * np.cos(golden * i), y, np.sqrt(1 - y * y) * np.sin(golden * i)])
            spread = 0.0 if n == 1 else 0.105 * (n / 12) ** (1 / 3)
            self.balls.append(Ball(lambda d=d, s=spread: self.centre() + self.size.value * s
                                   * (mu.rotation_y(0.5 * clock.value) @ d), 0.085 * size, kinds[i], layers=10))
        stage.add_body(self.cloud, *self.balls)

    def centre(self) -> np.ndarray:
        return _vec(self.at)

    def bodies(self) -> list[Body]:
        return [self.cloud, *self.balls]

    def show(self, value: float, **kwargs) -> list[Param]:
        return [self.stage.fade(b, value, **kwargs) for b in self.bodies()]


def helix(a, b, *, radius: float = 0.12, turns: float = 6.0, samples: int = 110, phase: float = 0.0) -> np.ndarray:
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    frame = mu.frame_from_axis(b - a)
    s = np.linspace(0, 1, samples)
    angle = 2 * np.pi * turns * s + phase
    return a + np.outer(s, b - a) + radius * (np.outer(np.cos(angle), frame[:, 0]) + np.outer(np.sin(angle), frame[:, 1]))


class Proton:
    """Three quarks tied by curling gluon strings in a churning gluon sea. ``sea``/``strings`` fade on their own."""

    def __init__(self, stage: Stage, clock: Knob, *, at=(0.0, 0.0, 0.0), size: float = 1.0, names=("u", "u", "d"),
                 seed: int = 0, sea_dots: int = 170) -> None:
        self.stage, self.at = stage, at
        rng = np.random.default_rng(cfg.SEED + 900 + seed)
        self.quarks = []
        for k, name in enumerate(names):
            a = np.pi / 2 + 2 * np.pi * k / 3
            base = np.array([1.0 * np.cos(a), 1.0 * np.sin(a), 0.45 * np.sin(2 * a)])

            def where(base=base, k=k):
                t = clock.value
                wobble = 0.16 * np.array([np.sin(2.9 * t + k), np.sin(3.7 * t + 2 * k), np.cos(3.1 * t + k)])
                return _vec(self.at) + size * (mu.rotation_y(0.7 * t) @ (base + wobble))
            self.quarks.append(Ball(where, 0.36 * size, cfg.QUARK, name, layers=20))
            self.quarks[-1].bias = 0.9     # letters stay readable in front of the gluon strings
        self.strings = [Tube(lambda i=i, j=j: helix(self.quarks[i].where(), self.quarks[j].where(), radius=0.12 * size,
                                                    phase=5 * clock.value + i), cfg.GLUON, width=5 * size, opacity=0.9)
                        for i, j in ((0, 1), (1, 2), (2, 0))]
        base = rng.normal(size=(sea_dots, 3))
        base = base / np.linalg.norm(base, axis=1, keepdims=True) * rng.uniform(0, 1, (sea_dots, 1)) ** 0.45 * 1.75
        phase = rng.uniform(0, 2 * np.pi, sea_dots)
        self.sea = GlowDots(lambda: _vec(self.at) + size * (base * (1 + 0.09 * np.sin(3 * clock.value + phase))[:, None])
                            @ mu.rotation_y(0.7 * clock.value).T, cfg.GLUON, radius=0.035, reach=3.2,
                            alpha=lambda: 0.25 + 0.75 * np.clip(np.sin(2.3 * clock.value + phase), 0, 1))
        stage.add_body(*self.strings, *self.quarks, self.sea)

    def show(self, quarks: float | None = None, glue: float | None = None, **kwargs) -> list[Param]:
        moves = []
        if quarks is not None:
            moves += [self.stage.fade(q, quarks, **kwargs) for q in self.quarks]
        if glue is not None:
            moves += [self.stage.fade(b, glue, **kwargs) for b in (*self.strings, self.sea)]
        return moves


# ----------------------------------------------------------------------------
# The sky and the early universe
# ----------------------------------------------------------------------------


def sky(stage: Stage, *, count: int = 260, span=(17.0, 10.0, 22.0), depth: float = -9.0, seed: int = 0,
        color: str = "#CFE3FF", pull: Knob | None = None) -> GlowDots:
    """Stars at many depths behind the action; ``pull`` (0..1) draws them into one point."""
    rng = np.random.default_rng(cfg.SEED + 80 + seed)
    pts = rng.uniform(-0.5, 0.5, (count, 3)) * span + [0, 0, depth]
    dots = GlowDots((lambda: pts * (1 - pull.value)) if pull else pts, color, radius=0.028, reach=2.6)
    dots.bias, dots.keep_in_frame = -900.0, False
    stage.add_body(dots)
    return dots


class Soup:
    """The hot early universe: coloured particles flying in straight lines through a 3D box, wrapped at its walls.

    ``speed`` is live: 1 = light speed for everything (no masses), below 1 = slower."""

    def __init__(self, stage: Stage, *, each: int = 60, box=(15.0, 8.6, 9.0), seed: int = 0,
                 kinds: Sequence[tuple[str, bool]] = ((cfg.ELECTRON, True), (cfg.QUARK, True), (cfg.PHOTON, False),
                                                      (cfg.WEAK, True))) -> None:
        self.stage, self.groups, self.speed = stage, [], Knob(1.0)
        rng = np.random.default_rng(cfg.SEED + 90 + seed)
        box = np.asarray(box)
        self.travel, self.light = Knob(0.0), Knob(0.0)
        for color, massive in kinds:
            home = rng.uniform(0, 1, (each, 3)) * box
            way = rng.normal(size=(each, 3))
            way /= np.linalg.norm(way, axis=1, keepdims=True)
            clock = self.travel if massive else self.light

            def spots(home=home, way=way, clock=clock):
                return (home + 4.6 * clock.value * way) % box - box / 2

            def tails(spots=spots, way=way, massive=massive):
                p = spots(home, way, clock)
                out = np.empty((2 * len(p), 3))
                out[0::2], out[1::2] = p, p - way * (0.62 * (self.speed.value if massive else 1.0))
                return out

            dots = GlowDots(spots, color, radius=0.057, reach=2.5)
            streaks = Needles(tails, color, width=2.3, opacity=0.42)
            for b in (dots, streaks):
                b.keep_in_frame = False
            self.groups.append((dots, streaks, massive))
            stage.add_body(streaks, dots)
        drive(stage, self.travel, lambda: self.speed.value)
        drive(stage, self.light, 1.0)

    def bodies(self) -> list[Body]:
        return [b for dots, streaks, _ in self.groups for b in (dots, streaks)]


# ----------------------------------------------------------------------------
# The collider, the detector and the data
# ----------------------------------------------------------------------------


# Interaction points as angles round the ring, seen from above: ATLAS is point 1, ALICE 2, CMS 5, LHCb 8.
IP_ANGLES = {"ATLAS": -PI / 2, "ALICE": -PI / 2 - PI / 4, "CMS": PI / 2, "LHCb": -PI / 2 + PI / 4}


def lhc_ring(stage: Stage, clock: Knob, *, radius: float = 3.2, depth: float = 0.0, bunches: int = 14,
             beam_speed: float = 0.9, ground: bool = True) -> SimpleNamespace:
    """Beam pipes through hollow detectors, with local occlusion as the camera turns."""
    th = np.linspace(0, 2 * np.pi, 160, endpoint=False)
    circle = np.column_stack([radius * np.cos(th), np.full_like(th, depth), radius * np.sin(th)])
    barrels = []
    tube = ColliderTube(circle, cfg.STEEL, width=13, closed=True, detectors=barrels)
    stage.add_body(tube)
    surface = None
    if ground:
        surface = Grid((0, depth + 1.3, 0), (1, 0, 0), (0, 0, 1), (-radius * 1.5, radius * 1.5),
                       (-radius * 1.5, radius * 1.5), step=radius / 3, major=3, color=cfg.GREEN, opacity=0.22)
        surface.bias = -1000.  # The transparent ground reference stays behind the apparatus.
        stage.add_body(surface)
    offsets = np.linspace(0, 2 * np.pi, bunches, endpoint=False)

    def beam(direction: int, dr: float):
        def points() -> np.ndarray:
            a = offsets + direction * beam_speed * clock.value
            return np.column_stack([(radius + dr) * np.cos(a), np.full(bunches, depth), (radius + dr) * np.sin(a)])
        return points

    beam_a = ColliderBunches(beam(+1, 0.06), cfg.QUARK, radius=0.07, reach=2.4, detectors=barrels)
    beam_b = ColliderBunches(beam(-1, -0.06), cfg.CYAN, radius=0.07, reach=2.4, detectors=barrels)
    stage.add_body(beam_a, beam_b)
    detectors, tags = {}, {}
    for name, angle in IP_ANGLES.items():
        big = name in ("ATLAS", "CMS")
        where = np.array([radius * np.cos(angle), depth, radius * np.sin(angle)])
        det = ColliderDetector(where, 0.42 if big else 0.28, 0.32 if big else 0.22, cfg.MEASURE if big else cfg.GRAY,
                               axis=(-np.sin(angle), 0.0, np.cos(angle)), bore_radius=0.20 if big else 0.16)
        barrels.append(det)
        stage.add_body(det)
        detectors[name] = det
        tag = Tag(txt(name, cfg.FONT["label"] if big else cfg.FONT["tiny"], cfg.MEASURE if big else cfg.MUTED),
                  where + np.array([0, 0.7 if big else 0.55, 0]))
        stage.add_overlay(tag)
        tags[name] = tag
    return SimpleNamespace(tube=tube, ground=surface, beams=(beam_a, beam_b), detectors=detectors, tags=tags,
                           radius=radius, depth=depth)


class Tracks:
    """Curved tracks spraying out of a collision at the origin; ``grow`` runs 0 → 1."""

    def __init__(self, stage: Stage, *, count: int = 34, reach: float = 4.6, seed: int = 0) -> None:
        self.grow = Knob(0.0)
        rng = np.random.default_rng(cfg.SEED + 1200 + seed)
        colors = (cfg.ELECTRON, cfg.PHOTON, cfg.QUARK, cfg.GLUON, cfg.HIGGS)
        self.curves = []
        for i in range(count):
            eta, phi = rng.normal(0, 0.9), rng.uniform(0, 2 * np.pi)
            bend = 0.0 if i % 5 == 1 else rng.choice([-1, 1]) * rng.uniform(0.08, 0.7)
            length = reach * rng.uniform(0.55, 1.0)
            s = np.linspace(0, 1, 36) * length
            angle = phi + bend * s
            pts = np.column_stack([np.tanh(eta) * s, np.cumsum(np.cos(angle)) * s[1], np.cumsum(np.sin(angle)) * s[1]])
            pts[:, 1:] /= np.cosh(eta)
            pts -= pts[0]
            curve = Curve(lambda pts=pts: pts[:max(2, int(len(pts) * self.grow.value))], colors[i % 5], width=2.6,
                          opacity=0.9)
            curve.presence = 0.0
            self.curves.append(curve)
        stage.add_body(*self.curves)


DETECTOR_LAYERS = (("charged-particle tracks", 0.62, cfg.CYAN, 0.30), ("photons and electrons", 0.95, cfg.PHOTON, 0.26),
                   ("hadrons, such as protons", 1.45, cfg.QUARK, 0.24),
                   ("muons", 2.25, cfg.MEASURE, 0.22))


class Onion:
    """A cylindrical detector along the beam, cut open toward the viewer: nested glowing shells.

    ``unfold`` slides the shells out from the beam line. Radii are schematic."""

    def __init__(self, stage: Stage, *, half: float = 2.5, gap: tuple[float, float] = (0.15, 1.75)) -> None:
        self.stage, self.unfold, self.shells = stage, [Knob(0.0) for _ in DETECTOR_LAYERS], []
        angles = np.linspace(gap[1], 2 * np.pi + gap[0], 25)
        xs = np.linspace(-1, 1, 13)
        T, S = np.meshgrid(angles, xs)
        for k, (_, radius, color, opacity) in enumerate(DETECTOR_LAYERS):
            length = half * (0.62 + 0.38 * radius / DETECTOR_LAYERS[-1][1])

            def grid(k=k, radius=radius, length=length):
                r = radius * max(self.unfold[k].value, 1e-3)
                return np.stack([length * S, r * np.sin(T), r * np.cos(T)], axis=-1)

            shell = Mesh(grid, color, width=1.8, opacity=0.22 + 0.5 * opacity, bins=2, glow=False)
            rims = [Curve(lambda s=s, k=k, radius=radius, length=length: np.column_stack(
                [np.full(len(angles), s * length), radius * max(self.unfold[k].value, 1e-3) * np.sin(angles),
                 radius * max(self.unfold[k].value, 1e-3) * np.cos(angles)]), color, width=4.0) for s in (-1, 1)]
            shell.presence = 0.0
            for rim in rims:
                rim.presence = 0.0
            shell.bias = -60 + 2 * (len(DETECTOR_LAYERS) - k) if k else -40
            self.shells.append((shell, *rims))
            stage.add_body(shell, *rims)
        self.half = half

    def open(self, k: int, **kwargs) -> list[Param]:
        return [self.unfold[k].to(self.stage, 1.0, **kwargs), *[self.stage.fade(b, 1.0, **kwargs) for b in self.shells[k]]]

    def fade(self, k: int, value: float, **kwargs) -> list[Param]:
        return [self.stage.fade(b, value, **kwargs) for b in self.shells[k]]


def flash_path(direction, reach: float, *, waves: float = 7.0, amp: float = 0.12) -> np.ndarray:
    """A wavy photon line from the origin along ``direction``, ``reach`` long."""
    d = mu.unit(np.asarray(direction, dtype=float))
    side = mu.frame_from_axis(d)[:, 0]
    s = np.linspace(0, 1, 120)
    return np.outer(s * reach, d) + np.outer(amp * np.sin(2 * np.pi * waves * s) * np.clip(6 * np.minimum(s, 1 - s), 0, 1), side)


class DataBars:
    """The two-flash masses as a row of 3D bars from 100 to 160 GeV.

    Simulated with ``pm.histogram_events`` (illustrative shapes, not experiment
    data). ``fraction`` fills the bars as crashes are collected, ``lift`` colours
    whatever stands above the smooth slope near 125 GeV, and ``strip`` takes the
    slope away and magnifies what is left."""

    WINDOW = (120.0, 130.0)

    def __init__(self, stage: Stage, *, seed: int = 11, at=(0.0, 0.0, 0.0), width: float = 11.0, tall: float = 3.8,
                 deep: float = 0.7, magnify: float = 4.6, ticks=(110, 125, 140, 155), drop: float = 0.38) -> None:
        self.stage, self.tall, self.magnify = stage, tall, magnify
        self.fraction, self.strip = Knob(0.0), Knob(0.0)
        bkg, sig = pm.histogram_events(cfg.SEED + seed, 1.0)
        lo, hi = pm.HIST_RANGE
        edges = np.arange(lo, hi + pm.HIST_BIN / 2, pm.HIST_BIN)
        self.centres = (edges[:-1] + edges[1:]) / 2
        top = np.histogram(np.concatenate([bkg, sig]), edges)[0].max()
        at = np.asarray(at, dtype=float)
        step = width / len(self.centres)
        self.x = lambda m: at[0] + ((m - lo) / (hi - lo) - 0.5) * width
        peak = (self.centres > self.WINDOW[0]) & (self.centres < self.WINDOW[1])
        smooth_full = pm.background_curve(self.centres, 1.0)
        cache: dict = {}

        def levels():
            key = (self.fraction.value, self.strip.value)
            if cache.get("key") != key:
                f = float(np.clip(key[0], 0, 1))
                data = np.concatenate([bkg[: int(len(bkg) * f)], sig[: int(len(sig) * f)]])
                extra = np.histogram(data, edges)[0] - f * smooth_full
                gain = tall / top * (1 + (magnify - 1) * key[1] ** 3)    # late, so nothing shoots up on the way
                base = f * smooth_full * (1 - key[1]) + np.where(peak, np.minimum(extra, 0), extra)
                over = np.where(peak, np.maximum(extra, 0), 0)
                cache.update(key=key, base=base * gain, over=over * gain, slope=f * smooth_full * (1 - key[1]) * gain)
            return cache

        self.base, self.over = [], []
        for i, m in enumerate(self.centres):
            def low(i=i, m=m):
                h = levels()["base"][i]
                self.base[i].half[1] = max(abs(h) / 2, 0.004)
                return at + [self.x(m) - at[0], h / 2, 0]

            self.base.append(Block(low, (0.84 * step, 0.01, deep), cfg.MEASURE))
            stage.add_body(self.base[-1])
            if peak[i]:
                k = len(self.over)

                def high(i=i, m=m, k=k):
                    v = levels()
                    self.over[k].half[1] = max(v["over"][i] / 2, 0.004)
                    return at + [self.x(m) - at[0], max(v["base"][i], 0) + v["over"][i] / 2, 0]

                self.over.append(Block(high, (0.84 * step, 0.01, deep), cfg.HIGGS))
                self.over[-1].bias = 0.02
                stage.add_body(self.over[-1])
        self.floor = Curve(np.array([at + [-width / 2 - 0.2, 0, deep / 2 + 0.05], at + [width / 2 + 0.2, 0, deep / 2 + 0.05]]), cfg.MUTED,
                           width=3, glow=False)
        self.slope = Curve(lambda: np.column_stack([at[0] + (self.centres - lo) / (hi - lo) * width - width / 2,
                                                    at[1] + levels()["slope"], np.full(len(self.centres), at[2] + deep / 2 + 0.06)]),
                           cfg.WHITE, width=4.5)
        self.slope.bias, self.slope.presence = 3.0, 0.0
        stage.add_body(self.floor, self.slope)
        def tick_position(m):
            bottom = min(0.0, levels()["base"].min())
            return at + [self.x(m) - at[0], bottom, deep / 2 + 0.05]

        self.tags = [Tag(txt(str(m), cfg.FONT["tiny"], cfg.MUTED), lambda m=m: tick_position(m), offset=DOWN * drop)
                     for m in ticks]
        for tag in self.tags:
            stage.add_overlay(tag)

    def bodies(self) -> list[Body]:
        return [*self.base, *self.over, self.floor, self.slope]


# ----------------------------------------------------------------------------
# Moving between stages
# ----------------------------------------------------------------------------


def dive(scene, old: Stage, new: Stage, *others, run_time: float = 1.5, out: float = 2.6) -> None:
    """Fall from one scale into the next: the old stage rushes past while the new one opens up."""
    target = new.zoom
    new.zoom, new.presence = 0.3 * target, 0.0
    new.refresh()
    scene.add(new)
    scene.play(old.zoom_to(old.zoom * out, rate_func=rate_functions.ease_in_quad),
               old.fade(old, 0.0, rate_func=lambda a: smooth(min(a / 0.7, 1.0))),
               new.zoom_to(target, rate_func=rate_functions.ease_out_cubic),
               new.fade(new, 1.0, rate_func=lambda a: smooth(max((a - 0.35) / 0.65, 0.0))), *others, run_time=run_time)
    for member in old.get_family():
        member.clear_updaters()
    scene.remove(old)


def retire_stage(scene, stage: Stage) -> None:
    """Remove a stage that has already been faded to nothing."""
    for member in stage.get_family():
        member.clear_updaters()
    scene.remove(stage)


__all__ = [name for name in dir() if not name.startswith("_")]
