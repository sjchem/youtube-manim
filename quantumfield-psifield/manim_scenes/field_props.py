"""3D props of the quantum-field film, all drawn on the projected ``Stage``.

* ``LitSurface``   — any closed or open surface as smooth shaded quads;
* ``Apple``        — the hero: a lit apple whose surface can turn into dust and
  settle onto a field sheet as ripples (``dust``: 0 = apple, 1 = sheet);
* ``field_sheet``  — a live wireframe sheet (a picture of a field, never a fabric);
* ``Atom``, ``Proton`` — an electron cloud round a nucleus; three quarks in a
  churning gluon field;
* ``Magnet``       — a bar magnet with computed field lines wrapped round it;
* ``Tracks``, ``Crystal``, ``StringLoop``, ``LinkWeb`` — collision tracks, a
  crystal carrying a lattice wave, a vibrating string, a net of quantum links.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np
from manim import VGroup, VMobject, rate_functions, smooth

import config as cfg
from manim_scenes.common import Knob, drive
from manim_scenes.stage3d import (_LIGHT, Ball, Block, Body, Curve, Dots, Face, GlowDots, Mesh, Param, Stage, Tube,
                                  _segments_as_points, _value, _vec)
from utils import math_utils as mu
from utils import physics_models as pm


# ----------------------------------------------------------------------------
# Surfaces
# ----------------------------------------------------------------------------


class LitSurface(Body):
    """A shaded surface from an (R, C, 3) grid of points (array or function).

    Quads facing away from the eye are skipped; the rest are gathered into
    brightness bands under the stage light, one path per band, so a smooth
    apple costs a dozen paths instead of a thousand."""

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


# ----------------------------------------------------------------------------
# The hero apple
# ----------------------------------------------------------------------------


def apple_point(theta: np.ndarray, phi: np.ndarray, fill: np.ndarray | float = 1.0) -> np.ndarray:
    """Points of a unit apple with a recessed crown, dimpled base, and wide shoulders."""
    rho = 1 - 0.23 * np.exp(-(theta / 0.42) ** 2) - 0.16 * np.exp(-((np.pi - theta) / 0.38) ** 2)
    rho = rho * (1 + 0.018 * np.cos(5 * phi) * np.sin(theta / 2) ** 6) * fill
    wide = 1.06 + 0.09 * np.cos(theta)
    return np.stack([rho * np.sin(theta) * np.cos(phi) * wide, 0.96 * rho * np.cos(theta),
                     rho * np.sin(theta) * np.sin(phi) * wide], axis=-1)


class Apple:
    """The apple on a stage. Everything reads live knobs:

    ``turn``   its own spin; ``size``; ``at`` (a 3-vector you may change by ``move``);
    ``dust``   0 = particles sit on the apple, 1 = they lie on a sheet at ``sheet_y``."""

    def __init__(self, stage: Stage, *, at=(0.0, 0.0, 0.0), size: float = 1.6, dots: int = 520, seed: int = 0,
                 color: str = cfg.APPLE, dust_color: str | None = None,
                 sheet_y: float = -1.6, span: tuple[float, float] = (6.0, 2.6),
                 ripple: Callable[[np.ndarray, np.ndarray], np.ndarray] | None = None) -> None:
        self.stage = stage
        self.at = np.asarray(at, dtype=float)
        self.size, self.turn, self.dust = Knob(size), Knob(0.0), Knob(0.0)
        self.sheet_y, self.ripple = sheet_y, ripple
        th, ph = np.meshgrid(np.linspace(0.0, np.pi, 64), np.linspace(0, 2 * np.pi, 97), indexing="ij")
        self._skin = apple_point(th, ph)
        rng = np.random.default_rng(cfg.SEED + 400 + seed)
        theta, phi = np.arccos(rng.uniform(-1, 1, dots)), rng.uniform(0, 2 * np.pi, dots)
        self._cloud = apple_point(theta, phi, rng.uniform(0.35, 1.0, dots) ** (1 / 3))
        self._sheet = np.column_stack([rng.uniform(-span[0], span[0], dots), np.zeros(dots),
                                       rng.uniform(-span[1], span[1], dots)])
        self._delay = 0.55 * (self._cloud[:, 1] + 1) / 2 + 0.15 * rng.random(dots)
        self.skin = LitSurface(lambda: self.place(self._skin), color, bands=34)
        # The crown pole is the dimple's floor. Use the same point for the
        # skin and the stem, and attach the leaf to the stem before rotating.
        crown = self._skin[0, 0]
        along = np.linspace(0, 1, 25)
        stem = crown + np.column_stack([0.11 * along**2, 0.50 * along, 0.04 * np.sin(np.pi * along)])
        self.stem = Tube(lambda: self.place(stem), cfg.STEM, width=11)
        self.stem.bias = 0.6
        leaf_root = stem[18]
        u = np.linspace(0, np.pi, 12)
        blade = 0.62 * (1 - np.cos(u)) / 2
        lobe = 0.17 * np.sin(u)
        lift = 0.10 * np.sin(u) + 0.12 * blade
        upper = leaf_root + np.column_stack([blade, lift, lobe])
        lower = leaf_root + np.column_stack([blade, lift, -lobe])
        outline = np.vstack([upper, lower[::-1]])
        self.leaf = Face(lambda: list(self.place(outline)), cfg.LEAF, opacity=0.95, edge_opacity=0.9)
        self.leaf.bias = 1.0
        self.cloud = GlowDots(self.cloud_points, dust_color or mu.mix(color, cfg.WHITE, 0.25), radius=0.035, reach=3.0)
        self.cloud.bias = 0.3
        self.solid = [self.skin, self.stem, self.leaf]
        self.cloud.presence = 0.0
        stage.add_body(*self.solid, self.cloud)

    def place(self, local: np.ndarray) -> np.ndarray:
        shape = local.shape
        return (local.reshape(-1, 3) * self.size.value @ mu.rotation_y(self.turn.value).T + self.at).reshape(shape)

    def cloud_points(self) -> np.ndarray:
        here = self.place(self._cloud)
        s = np.clip((self.dust.value * 1.7 - self._delay) / 1.0, 0, 1)
        s = (s * s * (3 - 2 * s))[:, None]
        there = self._sheet.copy()
        there[:, 1] = self.sheet_y + (self.ripple(there[:, 0], there[:, 2]) if self.ripple else 0.0)
        swirl = np.sin(np.pi * s) * 0.5 * np.column_stack([np.sin(9 * self._delay), 0 * self._delay,
                                                           np.cos(9 * self._delay)])
        return here * (1 - s) + there * s + swirl

    def show_solid(self, value: float, **kwargs) -> list[Param]:
        return [self.stage.fade(b, value, **kwargs) for b in self.solid]

    def show_cloud(self, value: float, **kwargs) -> Param:
        return self.stage.fade(self.cloud, value, **kwargs)

    def move(self, target, **kwargs) -> Param:
        return Param(self.stage, lambda: self.at, lambda v: setattr(self, "at", np.asarray(v)), target, mode="vector",
                     **kwargs)

    def spin(self, rate: float = 0.35) -> None:
        drive(self.stage, self.turn, rate)


# ----------------------------------------------------------------------------
# Field sheets and their ripples (always a picture of a field, never a fabric)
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


# ----------------------------------------------------------------------------
# Atoms and protons
# ----------------------------------------------------------------------------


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
# Magnet
# ----------------------------------------------------------------------------


class Magnet:
    """A bar magnet along x with its computed field lines copied round the axis."""

    def __init__(self, stage: Stage, *, at=(0.0, 0.0, 0.0), half: float = 1.3, thick: float = 0.62,
                 angles: Sequence[float] = (0.35, 0.8, 1.3, 1.85), wraps: int = 8, unit: float = 1.3,
                 opacity: float = 0.75, flip: bool = False) -> None:
        self.stage, self.at = stage, at
        sign = -1 if flip else 1
        self.north = Block(lambda: _vec(self.at) + [sign * half / 2, 0, 0], (half, thick, thick), cfg.MAGNET_N)
        self.south = Block(lambda: _vec(self.at) - [sign * half / 2, 0, 0], (half, thick, thick), cfg.MAGNET_S)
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
                curve = Curve(grown, cfg.B_FIELD, width=2.2, glow=False, opacity=opacity)
                curve.presence = 0.0
                (self.slice if w in (0, wraps // 2) else self.lines).append(curve)
        stage.add_body(self.north, self.south, *self.slice, *self.lines)

    def show_slice(self, value: float, **kw) -> list[Param]:
        return [self.stage.fade(c, value, **kw) for c in self.slice]

    def show_lines(self, value: float, **kw) -> list[Param]:
        return [self.stage.fade(c, value, **kw) for c in self.lines]


# ----------------------------------------------------------------------------
# Collision tracks, crystal, strings, links
# ----------------------------------------------------------------------------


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


class Crystal:
    """A slab of atoms joined by springs, carrying one travelling lattice wave."""

    def __init__(self, stage: Stage, clock: Knob, *, nx: int = 25, nz: int = 9, layers: int = 3, spacing: float = 0.55,
                 radius: float = 0.12) -> None:
        xs = (np.arange(nx) - (nx - 1) / 2) * spacing
        zs = (np.arange(nz) - (nz - 1) / 2) * spacing
        ys = -np.arange(layers) * spacing
        self.X, self.Z = np.meshgrid(xs, zs)
        self.clock, self.spacing = clock, spacing

        def layer(y):
            return np.stack([self.X, y + pm.chain_displacement(self.X, clock.value, spacing=spacing), self.Z], axis=-1)

        self.atoms = [Dots(lambda y=y: layer(y).reshape(-1, 3), cfg.CYAN if i == 0 else mu.shade(cfg.CYAN, 0.6),
                           radius=radius) for i, y in enumerate(ys)]
        self.bonds = [Mesh(lambda y=y: layer(y), cfg.GRAY, width=1.6, opacity=0.55, glow=False, bins=1) for y in ys]
        for i, (d, m) in enumerate(zip(self.atoms, self.bonds)):
            d.bias, m.bias = 50 - 10 * i, 49 - 10 * i
        stage.add_body(*self.bonds, *self.atoms)

    def smooth_height(self, X, Z) -> np.ndarray:
        return pm.chain_displacement(X, self.clock.value, spacing=self.spacing)


def string_loop(clock: Knob, *, at=(0.0, 0.0, 0.0), radius: float = 1.4, modes=((3, 0.22), (5, 0.10)), tilt: float = 0.5,
                phase: float = 0.0) -> Callable[[], np.ndarray]:
    """A closed vibrating string: a circle with standing waves in and out of its plane."""
    s = np.linspace(0, 2 * np.pi, 150)
    turn = mu.rotation_x(tilt)

    def points() -> np.ndarray:
        t = clock.value + phase
        r = radius + sum(a * radius * np.cos(n * s) * np.cos(1.1 * n * t) for n, a in modes)
        out = sum(1.2 * a * radius * np.sin(n * s + 1) * np.cos(0.9 * n * t + 0.7) for n, a in modes)
        return _vec(at) + np.column_stack([r * np.cos(s), r * np.sin(s), out]) @ turn.T

    return points


class LinkWeb:
    """A net of nodes and links that is loose noise at ``order`` 0 and a smooth sheet at ``order`` 1."""

    def __init__(self, stage: Stage, clock: Knob, *, nx: int = 17, nz: int = 8, span=(5.6, 2.4), seed: int = 0) -> None:
        rng = np.random.default_rng(cfg.SEED + 1500 + seed)
        X, Z = np.meshgrid(np.linspace(-span[0], span[0], nx), np.linspace(-span[1], span[1], nz))
        loose = rng.normal(size=(nz, nx, 3)) * [0.55, 1.0, 0.55]
        self.order = Knob(0.0)

        def grid():
            k = self.order.value
            y = 0.32 * np.sin(1.1 * X - 1.6 * clock.value) * k
            wander = 0.14 * np.sin(1.3 * clock.value + 5 * loose)
            return np.stack([X, y, Z], axis=-1) + (loose + wander) * (1 - k)

        self.links = Mesh(grid, cfg.HIGGS, width=1.6, opacity=0.7, bins=2, heat=lambda: np.full(X.shape, 0.3))
        self.nodes = GlowDots(lambda: grid().reshape(-1, 3), cfg.HIGGS, radius=0.06, reach=3.0)
        self.nodes.bias = 1.0
        stage.add_body(self.links, self.nodes)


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


def molecules(stage: Stage, clock: Knob, *, count: int = 26, span=(5.4, 2.7, 3.0), seed: int = 0) -> None:
    """Drifting water molecules (most of an apple is water): one big, two small balls each, at 104.5 degrees."""
    rng = np.random.default_rng(cfg.SEED + 1800 + seed)
    half = np.radians(104.5) / 2
    arms = 0.40 * np.array([[np.sin(half), -np.cos(half), 0.0], [-np.sin(half), -np.cos(half), 0.0]])
    slots = np.array([[i, j, k] for i in range(-3, 4) for j in (-1, 0, 1) for k in (-1, 1)], dtype=float)
    for home in rng.permutation(slots)[:count]:
        home = home / [3, 1, 1] * span * [1, 0.8, 0.6] + rng.normal(size=3) * 0.22
        axis, rate, phase = mu.unit(rng.normal(size=3)), rng.uniform(0.4, 1.0), rng.uniform(0, 6)

        def centre(home=home, phase=phase):
            t = clock.value
            return home + 0.14 * np.array([np.sin(1.1 * t + phase), np.cos(0.9 * t + 2 * phase), np.sin(0.7 * t + phase)])

        def arm(i, centre=centre, axis=axis, rate=rate, phase=phase):
            return centre() + mu.rotation_about(axis, rate * clock.value + phase) @ arms[i]
        stage.add_body(Ball(centre, 0.30, cfg.CORAL, layers=14),
                       *[Ball(lambda i=i, arm=arm: arm(i), 0.19, "#E8EEF5", layers=10) for i in (0, 1)])
    for body in stage.bodies:
        body.keep_in_frame = False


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


def retire_stage(scene, stage: Stage) -> None:
    """Remove a stage that has already been faded to nothing."""
    for member in stage.get_family():
        member.clear_updaters()
    scene.remove(stage)


def interferometer(stage: Stage, clock: Knob, table: Knob) -> None:
    """The Michelson-Morley set-up on its turning slab: a source, a half-mirror, two mirrors, a detector,
    and light running out and back along the two arms (schematic)."""
    def spot(x, y, z):
        return lambda: mu.rotation_y(table.value) @ np.array([x, y, z])

    def pose():
        return mu.rotation_y(table.value)

    slab = Block((0, -0.45, 0), (5.6, 0.4, 5.6), cfg.PANEL_2, edge=cfg.GRID, pose=pose)
    slab.bias = -100
    turn45 = mu.rotation_y(np.pi / 4)
    parts = [Block(spot(2.2, 0.05, 0), (0.12, 0.6, 0.8), cfg.STEEL, pose=pose),
             Block(spot(0, 0.05, -2.2), (0.8, 0.6, 0.12), cfg.STEEL, pose=pose),
             Block(spot(0, 0.05, 0), (0.08, 0.6, 1.0), cfg.COLD, opacity=0.5, pose=lambda: pose() @ turn45),
             Block(spot(-2.35, 0.05, 0), (0.6, 0.4, 0.4), cfg.GRAY, pose=pose),
             Block(spot(0, 0.05, 2.35), (0.5, 0.4, 0.4), cfg.GRAY, pose=pose)]
    paths = [np.array([[-2.05, 0.05, 0], [0, 0.05, 0], [2.14, 0.05, 0], [0, 0.05, 0], [0, 0.05, 2.1]]),
             np.array([[-2.05, 0.05, 0], [0, 0.05, 0], [0, 0.05, -2.14], [0, 0.05, 0], [0, 0.05, 2.1]])]
    beams = [Curve(lambda p=p: p @ pose().T, cfg.PHOTON, width=3.0, opacity=0.8) for p in paths]

    def along(path, s):
        legs = np.linalg.norm(np.diff(path, axis=0), axis=1)
        marks = np.concatenate([[0], np.cumsum(legs)])
        s = (s % 1.0) * marks[-1]
        return np.column_stack([np.interp(s, marks, path[:, i]) for i in range(3)])

    pulses = GlowDots(lambda: np.vstack([along(p, np.arange(5) / 5 + 0.22 * clock.value) for p in paths]) @ pose().T,
                      cfg.PHOTON, radius=0.075, reach=3.0)
    for b in beams:
        b.bias = 20
    pulses.bias = 30
    stage.add_body(slab, *parts, *beams, pulses)


def ripple_patch(stage: Stage, where: Callable[[], tuple[float, float]], height: Callable, color: str, *, y0=0.0,
                 reach: float = 1.5, n: int = 24, presence: float = 1.0, heat_scale: float = 0.35) -> Mesh:
    """A fine coloured patch that rides along with one ripple of a sheet (same ``height`` function)."""
    u, v = np.meshgrid(np.linspace(-reach, reach, n), np.linspace(-reach, reach, n))
    inside = np.clip(1.15 - np.hypot(u, v) / reach, 0, 1)
    cache = {}

    def grid() -> np.ndarray:
        x, z = where()
        cache["h"] = height(x + u, z + v)
        return np.stack([x + u, _value(y0) + cache["h"] + 0.01, z + v], axis=-1)

    mesh = Mesh(grid, color, heat=lambda: np.abs(cache["h"]) * inside / heat_scale, hot=color, width=2.6, opacity=0.9)
    # Only the lifted part is coloured: the flat bins stay invisible.
    mesh.alphas = [0.0, 0.55, 0.9, 1.0]
    mesh.presence, mesh.bias = presence, 5.0
    stage.add_body(mesh)
    return mesh


def beam(a, b, ra: float, rb: float, color: str, n: int = 5) -> list[Face]:
    """A soft cone of light from a to b, as nested translucent slabs."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    side = mu.unit(np.cross(b - a, [0.0, 0.0, 1.0]))
    return [Face([a + side * ra * k / n, b + side * rb * k / n, b - side * rb * k / n, a - side * ra * k / n], color,
                 opacity=0.10, edge_opacity=0.0) for k in range(1, n + 1)]


__all__ = ["ripple_patch", "beam", "Needles", "retire_stage", "interferometer", "dive", "molecules", "LitSurface", "sphere_grid", "apple_point", "Apple", "packet", "calm", "ring_wave", "field_sheet", "Atom",
           "helix", "Proton", "Magnet", "Tracks", "Crystal", "string_loop", "LinkWeb"]
