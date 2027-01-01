"""The film's props, all drawn with light (``manim_scenes.light``) from ``utils.physics_models``.

* ``Corkscrew``   a complex wave as a rope in 3D: along x, real part up, imaginary part toward the viewer;
* ``chance_bar``  its squared size as a golden glow along the axis;
* ``wall_sheet``  a red translucent wall or slab;
* ``SunBall``     a computed Sun: boiling cells, darker edge, corona; ``heat`` dims it to embers;
* ``core_sea``    protons flying in the Sun's core;
* ``Hills``       the push between two protons as a hill of wire;
* ``orbital``     hydrogen as tens of thousands of points, coloured by phase;
* ``Alps``        a flight over computed moonlit mountains;
* ``starfield``   stars.
"""

from __future__ import annotations

import math
from functools import lru_cache

from scipy.ndimage import gaussian_filter, map_coordinates

from manim_scenes.common import *
from manim_scenes.light import *
from manim_scenes.stage3d import Param, _LiveMixin, _value

rng_of = lambda k: np.random.default_rng(cfg.SEED + k)   # noqa: E731

C_WAVE, C_SIDE, C_CHANCE, C_WALL, C_PROTON, C_WHITE = (rgb(c) for c in (cfg.WAVE, cfg.SIDE, cfg.CHANCE, cfg.WALL, cfg.PROTON, "#FFFFFF"))


def early(fraction: float = 0.25):
    return lambda a: smooth(min(a / fraction, 1.0))


def late(fraction: float = 0.25):
    return lambda a: smooth(max((a - 1 + fraction) / fraction, 0.0))


class Clock:
    """Scene time at ``rate``: ``clock()`` in seconds. Keep ``clock.motor`` when clearing a scene."""

    def __init__(self, scene: Scene, rate: float = 1.0) -> None:
        self.t, self.rate = 0.0, rate
        self.motor = VMobject()
        self.motor.add_updater(self._step)
        scene.add(self.motor)

    def _step(self, mob, dt):
        self.t += self.rate * dt

    def __call__(self) -> float:
        return self.t

    def to(self, rate: float, **kwargs) -> Param:
        return Param(self.motor, lambda: self.rate, lambda v: setattr(self, "rate", v), rate, **kwargs)


def note(text: str, at=None, size: int | None = None) -> Text:
    """A muted honesty label: 'analogy', 'slowed down', 'not to scale'."""
    label = txt(text, size or cfg.FONT["tiny"], cfg.MUTED)
    return label.move_to(at) if at is not None else label


# ---------------------------------------------------------------------------
# The corkscrew
# ---------------------------------------------------------------------------


def phase_light(psi: np.ndarray) -> np.ndarray:
    """Cyan where the wave points up or down, violet where it points sideways."""
    size = np.abs(psi) + 1e-9
    side = (psi.imag / size) ** 2
    return C_WAVE * (1 - side[..., None]) + C_SIDE * side[..., None]


class Corkscrew:
    """A complex wave in space. ``psi(x)`` is any function of position (world units along x); ``height`` is
    the drawn radius of |ψ| = 1. ``lift`` (0..1) scales the sideways part: 0 is the flat, ordinary wave."""

    def __init__(self, space: Space, psi, x0: float, x1: float, *, height: float = 1.3, samples: int = 900, ribs: int = 120,
                 power: float = 1.0, centre=(0.0, 0.0, 0.0), lift: float = 1.0) -> None:
        self.space, self.psi, self.height, self.lift, self.power = space, psi, height, lift, power
        self.x = np.linspace(x0, x1, samples)
        self.rib_x = np.linspace(x0, x1, ribs)
        self.centre = np.asarray(centre, dtype=float)
        self.mask = lambda x: np.ones(len(x))          # where the rope exists at all
        self.rope = space.add(Strand(lambda: self.place(self.x), lambda: self.hue(self.x), lambda: self.glow(self.x)))
        self.inner = space.add(Strand(lambda: np.stack([self.place(self.x, k) for k in (0.86, 0.7, 0.5)]),
                                      lambda: np.concatenate([self.hue(self.x)] * 3),
                                      lambda: np.concatenate([self.glow(self.x) * k for k in (0.16, 0.10, 0.06)]).reshape(3, -1), soft=False))
        self.ribs = space.add(Strand(self._ribs, lambda: np.repeat(self.hue(self.rib_x), 2, axis=0),
                                     lambda: (self.glow(self.rib_x)[:, None] * np.array([[0.10, 0.45]])), soft=False))
        self.axis = space.add(Strand(np.array([[x0, 0, 0], [x1, 0, 0]]) + self.centre, cfg.MUTED, 0.10))
        self.parts = [self.rope, self.inner, self.ribs, self.axis]

    def value(self, x) -> np.ndarray:
        return np.asarray(self.psi(x), dtype=complex)

    def place(self, x, scale: float = 1.0) -> np.ndarray:
        p = self.value(x) * self.height * scale
        return np.column_stack([x, p.real, p.imag * self.lift]) + self.centre

    def hue(self, x) -> np.ndarray:
        p = self.value(x)
        return phase_light(p.real + 1j * p.imag * self.lift)

    def glow(self, x) -> np.ndarray:
        p = self.value(x)
        size = np.abs(p.real + 1j * p.imag * self.lift) if self.lift < 1 else np.abs(p)
        base = 0.25 + 0.75 * np.clip(np.abs(p), 0, 1) ** 0.6 if self.lift < 1 else np.clip(size * 6, 0, 1) * (0.25 + 0.75 * np.clip(size, 0, 1) ** 0.5)
        return base * self.power * self.mask(np.asarray(x))

    def _ribs(self) -> np.ndarray:
        tip = self.place(self.rib_x)
        root = np.column_stack([self.rib_x, 0 * self.rib_x, 0 * self.rib_x]) + self.centre
        return np.stack([root, tip], axis=1)

    def shadows(self, wall: float, floor: float, presence: float = 0.0) -> tuple[Strand, Strand]:
        """The up-and-down shadow on a wall behind (z = ``wall``), the sideways shadow on the floor (y = ``floor``)."""
        def back():
            p = self.place(self.x)
            p[:, 2] = wall
            return p

        def down():
            p = self.place(self.x)
            p[:, 1] = floor
            return p
        a = self.space.add(Strand(back, cfg.WAVE, lambda: 0.55 * self.mask(self.x)), presence=presence)
        b = self.space.add(Strand(down, cfg.SIDE, lambda: 0.55 * self.mask(self.x)), presence=presence)
        return a, b

    def fade(self, value: float, **kw) -> list[Param]:
        return [self.space.fade(p, value, **kw) for p in self.parts]

    def hidden(self) -> "Corkscrew":
        for p in self.parts:
            p.presence = 0.0
        return self


def chance_bar(space: Space, chance, x0: float, x1: float, *, height: float = 1.3, count: int = 5200, seed: int = 1, power: float = 1.0,
               centre=(0.0, 0.0, 0.0), width: float = 0.34, presence: float = 0.0) -> Motes:
    """Chance along a line as a golden mist: ``chance(x)`` between 0 and 1 sets how bright it is."""
    rng = rng_of(seed)
    x = rng.uniform(x0, x1, count)
    v = rng.normal(0, width * height, (count, 2))
    pts = np.column_stack([x, v]) + np.asarray(centre, dtype=float)
    return space.add(Motes(pts, cfg.CHANCE, lambda: 26 * power * np.clip(chance(x), 0, 1.2) * (5200 / count)), presence=presence)


def chance_rope(space: Space, chance, x0: float, x1: float, *, height: float = 1.6, centre=(0, 0, 0), presence: float = 0.0, power: float = 1.0) -> list:
    """Chance as a golden hill standing on the axis: outline and fill."""
    x = np.linspace(x0, x1, 500)
    c = np.asarray(centre, dtype=float)
    top = lambda: np.column_stack([x, height * chance(x), 0 * x]) + c                     # noqa: E731
    xs = np.linspace(x0, x1, 260)

    def fill():
        t = np.column_stack([xs, height * chance(xs), 0 * xs]) + c
        b = np.column_stack([xs, 0 * xs, 0 * xs]) + c
        return np.stack([b, t], axis=1)
    return [space.add(Strand(top, cfg.CHANCE, lambda: power * np.clip(chance(x) * 12, 0, 1)), presence=presence),
            space.add(Strand(fill, cfg.CHANCE, lambda: power * np.tile([0.45, 0.25], (len(xs), 1)) * np.clip(chance(xs) * 12, 0, 1)[:, None], soft=False), presence=presence)]


def wall_sheet(space: Space, x0: float, x1: float, *, tall: float = 2.0, deep: float = 2.0, color: str = cfg.WALL, lines: int = 15,
               power: float = 1.0, presence: float = 1.0, centre=(0, 0, 0)) -> list:
    """A glass-like slab between x0 and x1: bright edges, a faint grid on both faces."""
    y, z = np.linspace(-tall, tall, lines), np.linspace(-deep, deep, lines)
    grid, edge = [], []
    for x in (x0, x1):
        grid += [[[x, v, -deep], [x, v, deep]] for v in y[1:-1]] + [[[x, -tall, v], [x, tall, v]] for v in z[1:-1]]
        edge += [[[x, -tall, -deep], [x, -tall, deep]], [[x, tall, -deep], [x, tall, deep]], [[x, -tall, -deep], [x, tall, -deep]],
                 [[x, -tall, deep], [x, tall, deep]]]
    edge += [[[x0, a, b], [x1, a, b]] for a in (-tall, tall) for b in (-deep, deep)]
    c = np.asarray(centre, dtype=float)
    rng = rng_of(91)
    dust = np.column_stack([rng.uniform(x0, x1, 9000), rng.uniform(-tall, tall, 9000), rng.uniform(-deep, deep, 9000)]) + c
    return [space.add(Strand(np.array(grid, dtype=float) + c, color, 0.30 * power, soft=False), presence=presence),
            space.add(Strand(np.array(edge, dtype=float) + c, color, 0.55 * power), presence=presence),
            space.add(Motes(dust, color, 5.0 * power), presence=presence)]


def wall_transmission(x0: float, x1: float, *, tall: float, deep: float):
    """Dim each visible strand sample according to the length of wall along its camera ray."""
    low, high = np.array([x0, -tall, -deep]), np.array([x1, tall, deep])

    def transmission(points: np.ndarray, view: View) -> np.ndarray:
        camera = view.distance * view.R[2]
        rays = points - camera
        parallel = np.abs(rays) < 1e-8
        direction = np.where(parallel, 1.0, rays)
        near, far = (low - camera) / direction, (high - camera) / direction
        enter = np.where(parallel, -np.inf, np.minimum(near, far)).max(axis=1)
        leave = np.where(parallel, np.inf, np.maximum(near, far)).min(axis=1)
        miss = (parallel & ((camera < low) | (camera > high))).any(axis=1)
        length = np.maximum(0.0, np.minimum(leave, 1.0) - np.maximum(enter, 0.0))
        length[miss] = 0.0
        return np.exp(-2.0 * length * np.linalg.norm(rays, axis=1))

    return transmission


# ---------------------------------------------------------------------------
# Stars, and the Sun
# ---------------------------------------------------------------------------


def starfield(space: Space, count: int = 900, *, seed: int = 3, power: float = 1.0, presence: float = 1.0, drift=None) -> Plate:
    """Stars fixed to the sky: they move only a little when the camera turns."""
    rng = rng_of(seed)
    x, y = rng.uniform(-0.6, 0.6, count), rng.uniform(-0.6, 0.6, count)
    size = rng.pareto(2.2, count) * 7 + 2.0
    tint = np.array([[0.75, 0.85, 1.0], [1.0, 0.95, 0.85], [1.0, 0.8, 0.6]])[rng.integers(0, 3, count)]
    phase = rng.uniform(0, 6.28, count)

    def draw(canvas, view, level):
        st = space.stage
        u = (x + 0.10 * st.yaw + 0.6) % 1.2 - 0.6
        v = (y + 0.10 * st.pitch + 0.6) % 1.2 - 0.6
        twinkle = 0.85 + 0.15 * np.sin(2.2 * st.clock + phase)
        e = tint * (np.clip(size, 0, 60) * twinkle * power * level)[:, None]
        canvas.put((u + 0.5) * canvas.w, (v + 0.5) * canvas.h, e)
    return space.under(Plate(draw), presence)


@lru_cache(maxsize=1)
def _boil() -> np.ndarray:
    """(2, 512, 1024): two seamless latitude–longitude maps of cells, values about 0..1."""
    rng = rng_of(11)
    lat = (np.arange(512) + 0.5) / 512 * np.pi - np.pi / 2
    lon = np.arange(1024) / 1024 * 2 * np.pi
    n = np.stack([np.cos(lat)[:, None] * np.cos(lon), np.repeat(np.sin(lat)[:, None], 1024, 1), np.cos(lat)[:, None] * np.sin(lon)])
    out = []
    for _ in range(2):
        total = np.zeros((512, 1024))
        for freq, weight, ridged in ((3, 0.55, False), (8, 0.55, True), (18, 0.55, True), (40, 0.34, True)):
            grid = rng.normal(size=(48, 48, 48))
            at = (n * freq * 0.5 + 24) % 48
            v = map_coordinates(grid, at.reshape(3, -1), order=3, mode="grid-wrap").reshape(512, 1024)
            total += weight * ((0.55 - np.abs(v)) * 1.3 if ridged else v)
        total = (total - total.mean()) / total.std()
        out.append(0.5 + 0.22 * total)
    return np.array(out, dtype=np.float32)


class SunBall:
    """The Sun as a picture: cells that boil, a darker edge, a corona with streamers. ``heat`` 1 shines, 0 is a dead ember."""

    def __init__(self, space: Space, clock, *, centre=(0, 0, 0), radius: float = 2.6, heat: float = 1.0, corona: float = 1.0, presence: float = 1.0,
                 spin: float = 0.05) -> None:
        self.space, self.clock, self.centre, self.radius, self.heat, self.corona, self.spin = space, clock, np.asarray(centre, dtype=float), radius, heat, corona, spin
        rng = rng_of(21)
        self.rays = gaussian_filter(rng.normal(size=720), 7, mode="wrap")
        self.rays /= self.rays.std()
        self.fine = gaussian_filter(rng.normal(size=720), 2, mode="wrap")
        self.fine /= self.fine.std()
        self.item = space.add(Plate(self.draw), presence=presence)

    def draw(self, canvas, view, level) -> None:
        x, y, size, _, _ = view(self.centre[None, :])
        cx, cy, r = float(x[0]), float(y[0]), float(self.radius * size[0] * view.unit)
        heat, t = float(np.clip(self.heat, 0, 1.6)), self.clock()
        if self.corona > 0.01:
            s = 6
            w, h = canvas.w // s, canvas.h // s
            px, py = np.meshgrid((np.arange(w) + 0.5) * s - cx, (np.arange(h) + 0.5) * s - cy)
            d = np.hypot(px, py) / r
            angle = (np.arctan2(py, px) / (2 * np.pi) * 720) % 720
            streams = np.interp(angle + 6 * np.sin(0.13 * t), np.arange(721), np.append(self.rays, self.rays[0]), period=720)
            streams2 = np.interp(angle - 9 * np.sin(0.09 * t + 1), np.arange(721), np.append(self.fine, self.fine[0]), period=720)
            out = np.clip(d - 0.985, 0, None)
            glow = np.exp(-out * 9.0) * 0.95 + np.exp(-out * 2.6) * 0.30 + np.exp(-out * (1.9 - 0.45 * np.clip(streams, -1.5, 1.5))) * 0.10 * np.clip(1 + 0.25 * streams2 + 0.55 * streams, 0.1, 3)
            glow = np.where(d < 0.95, 0, glow) * np.clip((d - 0.95) / 0.05, 0, 1)
            light = glow[..., None] * np.array([1.0, 0.42, 0.10]) * (heat ** 1.5 * self.corona * level)
            canvas.light += resized(light.astype(np.float32), canvas.w, canvas.h)
        s = max(1, int(np.ceil(r / 430)))
        x0, x1 = max(int(cx - r) - 2, 0), min(int(cx + r) + 3, canvas.w)
        y0, y1 = max(int(cy - r) - 2, 0), min(int(cy + r) + 3, canvas.h)
        if x1 - x0 < 2 or y1 - y0 < 2:
            return
        w, h = max((x1 - x0) // s, 2), max((y1 - y0) // s, 2)
        u = ((x0 + (np.arange(w) + 0.5) * (x1 - x0) / w) - cx) / r
        v = -((y0 + (np.arange(h) + 0.5) * (y1 - y0) / h) - cy) / r
        U, V = np.meshgrid(u, v)
        d2 = U * U + V * V
        Z = np.sqrt(np.clip(1 - d2, 0, 1))
        normal = np.stack([U, V, Z]).reshape(3, -1).T @ view.R
        lat = (np.arcsin(np.clip(normal[:, 1], -1, 1)) / np.pi + 0.5) * 511
        lon = np.arctan2(normal[:, 2], normal[:, 0]) / (2 * np.pi) * 1024
        maps = _boil()
        turn = self.spin * t / (2 * np.pi) * 1024
        a = map_coordinates(maps[0], [lat, (lon + turn) % 1024], order=1, mode="grid-wrap")
        b = map_coordinates(maps[1], [lat, (lon + turn + 5 * np.sin(0.21 * t) + 1.7 * t) % 1024], order=1, mode="grid-wrap")
        cells = np.clip(0.5 + 1.25 * (0.5 * a + 0.5 * b - 0.5), 0, 1.3).reshape(h, w)
        edge = 0.30 + 0.70 * Z ** 0.55
        warm = np.clip(cells, 0, 1.2)[..., None]
        colour = (np.array([0.62, 0.055, 0.002]) * (1 - warm) + np.array([2.3, 0.80, 0.10]) * warm) * (0.22 + 1.5 * warm ** 2.0)
        colour = colour * edge[..., None] + np.array([1.2, 0.26, 0.02]) * ((1 - Z) ** 2.4)[..., None]
        embers = np.array([0.50, 0.045, 0.01]) * (np.clip(cells - 0.74, 0, 1) ** 1.5)[..., None] * 1.3 * edge[..., None] + np.array([0.012, 0.016, 0.028]) * (0.4 + Z)[..., None]
        k = heat ** 1.4
        picture = (colour * k + embers * (1 - min(k, 1))).astype(np.float32)
        cover = np.clip((1 - np.sqrt(d2)) * r / s + 0.5, 0, 1).astype(np.float32)[..., None] * min(level, 1.0)
        if s > 1 or (w, h) != (x1 - x0, y1 - y0):
            picture, cover = resized(picture, x1 - x0, y1 - y0), resized(cover, x1 - x0, y1 - y0)
        patch = canvas.light[y0:y1, x0:x1]
        patch *= 1 - cover
        patch += picture * cover


def core_sea(space: Space, clock, count: int = 150, *, half=(11.0, 6.0, 9.0), seed: int = 5, speed: float = 2.2, presence: float = 0.0, radius: float = 0.26) -> Orb:
    """Protons flying straight and fast through hot gas, folded back at the far walls of the picture."""
    rng = rng_of(seed)
    half = np.asarray(half, dtype=float)
    start = rng.uniform(-1, 1, (count, 3)) * half
    v = rng.normal(size=(count, 3)) * speed * 0.6

    def where():
        u = (start + v * clock() + half) % (4 * half)
        return np.where(u > 2 * half, 4 * half - u, u) - half
    return space.add(Orb(where, cfg.PROTON, radius, heat=0.30), presence=presence)


def hot_fog(space: Space, clock, *, half=(13.0, 7.0, 10.0), count: int = 26000, seed: int = 8, presence: float = 0.0, power: float = 1.0) -> Motes:
    rng = rng_of(seed)
    half = np.asarray(half, dtype=float)
    start = rng.uniform(-1, 1, (count, 3)) * half
    v = rng.normal(size=(count, 3)) * 0.5
    tint = rgb("#FF8A3C") * (0.5 + 0.8 * rng.random((count, 1))) + rgb("#FFD27A") * 0.35 * rng.random((count, 1))

    def where():
        return (start + v * clock() + half) % (2 * half) - half
    return space.add(Motes(where, tint, 4.2 * power), presence=presence)


# ---------------------------------------------------------------------------
# The hill between two protons
# ---------------------------------------------------------------------------


class Hills:
    """The push of a proton at the centre as a hill of wire: height ∝ 1/distance, cut off at the top."""

    def __init__(self, space: Space, *, reach: float = 7.0, top: float = 4.4, scale: float = 1.15, rings: int = 26, spokes: int = 40, base: float = -1.9,
                 presence: float = 1.0, power: float = 1.0) -> None:
        self.top, self.scale, self.base = top, scale, base
        r = np.geomspace(scale / top, reach, rings)
        a = np.linspace(0, 2 * np.pi, 121)
        loops = np.stack([np.column_stack([q * np.cos(a), np.full(121, self.height(q)), q * np.sin(a)]) for q in r])
        rr = np.geomspace(scale / top, reach, 70)
        b = np.linspace(0, 2 * np.pi, spokes, endpoint=False)
        ribs = np.stack([np.column_stack([rr * np.cos(q), self.height(rr), rr * np.sin(q)]) for q in b])
        far = np.clip(1.15 - r / reach, 0.05, 1)
        self.items = [space.add(Strand(loops, cfg.WALL, np.repeat(0.75 * far[:, None], 121, 1) * power, soft=False, fade_depth=0.07), presence=presence),
                      space.add(Strand(ribs, cfg.WALL, np.tile(0.55 * np.clip(1.1 - rr / reach, 0, 1), (spokes, 1)) * power, soft=False, fade_depth=0.07), presence=presence)]

    def height(self, r):
        return self.base + np.minimum(self.scale / np.maximum(np.asarray(r, dtype=float), 1e-3), self.top)

    def on(self, r, angle: float = np.pi, above: float = 0.0) -> np.ndarray:
        return np.array([r * np.cos(angle), float(self.height(r)) + above, r * np.sin(angle)])


# ---------------------------------------------------------------------------
# Hydrogen
# ---------------------------------------------------------------------------


def orbital(space: Space, name: str, clock, *, size: float = 2.6, count: int = 60000, power: float = 1.0, turn: float = 0.35, presence: float = 0.0, centre=(0, 0, 0)) -> Motes:
    """Hydrogen's wave as points drawn from |ψ|². Colour = direction of the wave there, turning at ``turn`` turns a second."""
    pts, phase = pm.cloud(name, count)
    reach = {"1s": 4.4, "2s": 11.5, "2p1": 11.0, "3d1": 19.0, "3d2": 20.0, "4f2": 33.0}[name]
    place = pts / reach * size + np.asarray(centre, dtype=float)

    def colour():
        side = np.sin(phase - 2 * np.pi * turn * clock())[:, None] ** 2
        return C_WAVE * (1 - side) + C_SIDE * side
    return space.add(Motes(place, colour, 2.3 * power * 60000 / count, near=1.5), presence=presence)


# ---------------------------------------------------------------------------
# The Alps
# ---------------------------------------------------------------------------


PEAK = 95.0       # height of the highest summit, in map cells


@lru_cache(maxsize=1)
def _terrain(n: int = 1024) -> tuple[np.ndarray, np.ndarray]:
    """(height 0..1, moonlight 0..1) of a seamless range of mountains."""
    rng = rng_of(31)
    k = np.fft.fftfreq(n) * n
    q = np.hypot(*np.meshgrid(k, k))
    q[0, 0] = 1

    def field(slope, low):
        spectrum = np.fft.fft2(rng.normal(size=(n, n))) * np.where(q > low, q ** -slope, 0)
        f = np.fft.ifft2(spectrum).real
        return f / f.std()
    ridges = np.clip(1 - np.abs(field(2.6, 2)) / 1.25, 0, 1) ** 1.5
    spurs = np.clip(1 - np.abs(field(2.1, 7)) / 1.25, 0, 1) ** 1.3
    h = 0.66 * ridges + 0.26 * spurs * (0.35 + ridges) + 0.10 * field(2.4, 1) + 0.016 * field(1.5, 24)
    h = gaussian_filter((h - h.min()) / (h.max() - h.min()), 1.5, mode="wrap")
    gy, gx = np.gradient(h * PEAK)
    nrm = np.sqrt(gx ** 2 + gy ** 2 + 1)
    light = np.clip((gx * 0.80 - gy * 0.10 + 0.42) / nrm, 0, 1)
    steep = np.clip((np.hypot(gx, gy) - 1.25) * 1.5, 0, 1)
    snow = light * (1 - 0.55 * steep) + 0.03
    return h.astype(np.float32), snow.astype(np.float32)


class Alps:
    """A camera flying over the range at night (one ray per column, front to back). ``way`` is the distance flown."""

    def __init__(self, space: Space, *, presence: float = 1.0) -> None:
        self.way, self.height, self.tilt, self.side = 0.0, 1.02, -0.04, 0.0
        rng = rng_of(41)
        self.stars = (rng.uniform(0, 1, 700), rng.uniform(0, 0.62, 700), rng.pareto(2.0, 700) * 6 + 2)
        self.item = space.add(Plate(self.draw), presence=presence)

    def draw(self, canvas, view, level) -> None:
        h, snow = _terrain()
        n = h.shape[0]
        W, H = max(canvas.w // 2, 16), max(canvas.h // 2, 9)
        depth = np.geomspace(5, 640, 760)
        across = (np.arange(W) + 0.5) / W * 2 - 1
        px = (self.side + across[None, :] * depth[:, None] * 0.72) % n
        py = (self.way + depth)[:, None] % n
        coords = [np.broadcast_to(py, px.shape), px]
        tall = map_coordinates(h, coords, order=1, mode="grid-wrap") * PEAK
        eye = self.height * PEAK
        horizon = H * (0.40 + self.tilt)
        row = horizon - (tall - eye) / depth[:, None] * (W * 0.70)          # screen row of each sample
        best = np.minimum.accumulate(row, axis=0)
        prev = np.vstack([np.full((1, W), float(H)), best[:-1]])
        new = best < prev - 1e-6
        d, c = np.nonzero(new)
        top = np.clip(np.ceil(best[d, c]), 0, H).astype(int)
        index = np.full((H + 1, W), -1, dtype=np.int32)
        order = np.argsort(-d)                     # nearer samples are written last and win a shared row
        index[top[order], c[order]] = d[order]
        which = self._nearest(index[:H])
        land = which >= 0
        lit = map_coordinates(snow, coords, order=1, mode="grid-wrap")
        cols = np.broadcast_to(np.arange(W), which.shape)
        shade = np.where(land, lit[np.maximum(which, 0), cols], 0)
        far = np.where(land, depth[np.maximum(which, 0)], 620)
        haze = (1 - np.exp(-(far / 420) ** 1.5))[..., None]
        ground = np.array([0.26, 0.40, 0.66]) * (0.022 + 1.5 * shade[..., None] ** 1.9)
        ys = (np.arange(H) / H)[:, None, None]
        sky = np.array([0.003, 0.008, 0.022]) + np.array([0.014, 0.040, 0.085]) * np.clip(ys / 0.38, 0, 1) ** 2.6
        sky = np.broadcast_to(sky, (H, W, 3))
        light = np.where(land[..., None], ground * (1 - haze) + np.array([0.016, 0.044, 0.095]) * haze, sky).astype(np.float32)
        full = resized(light, canvas.w, canvas.h)
        canvas.light *= 1 - level
        canvas.light += full * level
        sx, sy, e = self.stars
        ix, iy = (sx * (W - 1)).astype(int), (sy * (H - 1)).astype(int)
        free = ~land[iy, ix]
        canvas.put(sx[free] * canvas.w, sy[free] * canvas.h, (np.clip(e[free], 0, 50) * level)[:, None] * np.array([0.8, 0.9, 1.0]))

    @staticmethod
    def _nearest(index: np.ndarray) -> np.ndarray:
        """Fill every column downward with the last sample met."""
        H, W = index.shape
        rows = np.where(index >= 0, np.arange(H)[:, None], -1)
        last = np.maximum.accumulate(rows, axis=0)
        return np.where(last >= 0, np.take_along_axis(index, np.maximum(last, 0), axis=0), -1)


# ---------------------------------------------------------------------------
# Shots that several scenes share
# ---------------------------------------------------------------------------


def dissolve(scene: Scene, new: Space, *old: Space, run_time: float = 1.0, others: Sequence[Animation] = ()) -> None:
    """Fade a new space in over the old ones (its ground covers them), then remove them."""
    scene.play(*new.light(1.0), *others, run_time=run_time)
    for space in old:
        space.close()


def deep(scene: Scene, **kw) -> Space:
    """Real space (the Sun, the Earth, a night sky): plain ink with stars; starts black. Everything else: ``psi_space``."""
    stars = kw.pop("stars", 0.5)
    space = Space(scene, ground=1.0, **kw)
    if stars:
        space.stars = starfield(space, power=stars)
    return space


def psi_space(scene: Scene, **kw) -> Space:
    """A space over the PsiField backdrop (strands, grid, gold nodes), no stars: portraits, equations, atoms, walls."""
    return Space(scene, ground=1.0, backdrop=True, **kw)


class Flash:
    """A burst of light at a point: ``flash.go(space)`` is an animation."""

    def __init__(self, space: Space, at=(0, 0, 0), color: str = cfg.CHANCE, size: float = 0.5) -> None:
        self.space, self.at, self.u, self.size = space, at, 0.0, size
        spot = lambda: np.asarray(_value(self.at), dtype=float).reshape(1, 3)      # noqa: E731
        self.glow = space.add(Sparks(spot, color, lambda: self.size * (0.25 + 1.6 * self.u), lambda: 4.0 * np.sin(np.pi * min(self.u, 1)) ** 0.6 * (1 - self.u) ** 1.2))
        a = np.linspace(0, 2 * np.pi, 90)
        ring = np.column_stack([np.cos(a), np.sin(a), 0 * a])

        def wave():
            return spot() + ring @ space.stage.rotation() * self.size * 7 * self.u ** 0.6
        self.ring = space.add(Strand(wave, color, lambda: 0.9 * (1 - self.u) ** 2 * (self.u > 0.002)))

    def go(self, **kw) -> Param:
        self.u = 0.0
        kw.setdefault("rate_func", linear)
        return self.space.set(self, "u", 1.0, **kw)


class WallShot:
    """The film's hero shot: a corkscrew meets a red wall. ``u`` (0..1) is the time of the computed film."""

    UNIT = 1.9          # nanometres of the model per world unit

    def __init__(self, space: Space, *, u: float = 0.0, model: pm.Wall = pm.WALL, height: float = 1.9, gold: float = 0.0, half: float = 9.0, slab: bool = True) -> None:
        self.space, self.u, self.model = space, u, model
        self.rope = Corkscrew(space, self.psi, -half, half, height=height, samples=1300, ribs=170)
        self.wall = wall_sheet(space, 0.0, model.thick / self.UNIT, tall=2.3, deep=2.3) if slab else []
        self.gold = chance_bar(space, lambda x: np.abs(self.psi(x)) ** 2, -half, half, height=height * 0.8, presence=gold)

    def psi(self, x):
        return self.model.at(self.u, np.asarray(x) * self.UNIT)

    def run(self, u: float, **kw) -> Param:
        kw.setdefault("rate_func", linear)
        return self.space.set(self, "u", u, **kw)


def equation(size: int | None = None) -> MathTex:
    """The film's one line. Parts: 0 i · 1 ħ∂/∂t · 2 ψ · 3 = · 4 bend · 5 ψ · 6 + · 7 V · 8 ψ."""
    line = eq(["i", r"\hbar\,\frac{\partial}{\partial t}", r"\psi", "=", r"-\frac{\hbar^2}{2m}\,\frac{\partial^2}{\partial x^2}", r"\psi", "+", "V", r"\psi"],
              size or cfg.FONT["section"])
    return paint(line, {0: cfg.SIDE, 2: cfg.WAVE, 4: cfg.TEAL, 5: cfg.WAVE, 7: cfg.WALL, 8: cfg.WAVE})


def meeting(t: float, period: float, near: float, far: float) -> float:
    """Distance of two protons that fly in, slow down and turn back, once every ``period`` seconds."""
    s = (t / period) % 1 * 2 - 1
    w = math.sqrt(max(far ** 2 - near ** 2, 0))
    return math.hypot(near, w * s)


class Ripples:
    """A complex wave on a flat sheet, drawn as tens of thousands of lit points: height = its up-and-down part.
    ``psi`` is the (nx, nz) wave at time zero; it turns at ``rate``. ``front`` hides everything beyond that x."""

    def __init__(self, space: Space, clock, xs, zs, psi: np.ndarray, *, height: float = 0.34, rate: float = 4.0, power: float = 1.0, base: float = 0.0,
                 presence: float = 1.0, front: float = 99.0, color=None) -> None:
        self.front, self.height = front, height
        X, Z = np.meshgrid(xs, zs, indexing="ij")
        self.x, flat = X.reshape(-1), np.asarray(psi, dtype=complex).reshape(-1)
        size = np.abs(flat)
        now = lambda: flat * np.exp(-1j * rate * clock())                                # noqa: E731
        self.item = space.add(Motes(
            lambda: np.column_stack([self.x, base + self.height * now().real, Z.reshape(-1)]),
            (lambda: phase_light(now()) * (0.55 + 0.45 * np.cos(np.angle(now())))[:, None]) if color is None else color,
            lambda: 15 * power * np.clip(size, 0, 1.4) ** 1.3 * np.clip((self.front - self.x) / 0.5, 0, 1) * (36000 / len(flat)), near=1.5), presence=presence)


class Dice:
    """Wire dice with glowing pips that tumble. ``where`` gives each centre, ``spin`` each turning rate."""

    PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (-1, 1), (1, -1), (1, 1)],
            5: [(-1, -1), (-1, 1), (1, -1), (1, 1), (0, 0)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}
    FACES = {1: (0, 1), 6: (0, -1), 2: (1, 1), 5: (1, -1), 3: (2, 1), 4: (2, -1)}         # opposite faces add up to seven

    def __init__(self, space: Space, clock, where, spin, half: float = 0.95) -> None:
        corner = np.array([[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], dtype=float) * half
        pairs = [(i, j) for i in range(8) for j in range(i + 1, 8) if abs(np.abs(corner[i] - corner[j]).sum() - 2 * half) < 1e-9]
        edges = np.array([[corner[i], corner[j]] for i, j in pairs])
        pips = []
        for n, (axis, sign) in self.FACES.items():
            for a, b in self.PIPS[n]:
                p = np.zeros(3)
                p[axis], p[(axis + 1) % 3], p[(axis + 2) % 3] = sign * half, 0.48 * half * a, 0.48 * half * b
                pips.append(p)
        pips = np.array(pips)
        for centre, (u, v) in zip(where, spin):
            turn = lambda u=u, v=v: (mu.rotation_x(u * clock()) @ mu.rotation_y(v * clock())).T    # noqa: E731
            c = np.asarray(centre, dtype=float)
            space.add(Strand(lambda turn=turn, c=c: edges @ turn() + c, cfg.WHITE, 0.55, fade_depth=0.25))
            space.add(Sparks(lambda turn=turn, c=c: pips @ turn() + c, cfg.CHANCE, 0.075, 0.8))


def globe(space: Space, radius: float, *, centre=(0, 0, 0), presence: float = 1.0) -> list:
    """The Earth as a dark ball with lines of latitude and longitude on its near side."""
    c = np.asarray(centre, dtype=float)
    a = np.linspace(0, 2 * np.pi, 145)
    lines = [np.column_stack([np.cos(q) * np.cos(a), np.full(145, np.sin(q)), np.cos(q) * np.sin(a)]) for q in np.radians(np.arange(-75, 76, 15))]
    lines += [np.column_stack([np.cos(a) * np.cos(q), np.sin(a), np.cos(a) * np.sin(q)]) for q in np.radians(np.arange(0, 180, 15))]
    unit = np.stack(lines)

    def near():
        depth = (unit @ space.stage.rotation().T)[..., 2]
        return 0.55 * np.clip((depth - 0.08) * 3, 0, 1)
    return [space.add(Orb(c[None], "#1B4C86", radius, heat=0.0, gloss=0.0, halo=0.35), presence=presence),
            space.add(Strand(unit * radius * 1.002 + c, "#7CC4FF", near, soft=False), presence=presence)]


class LeakingWave:
    """A proton's wave at the other proton's hill: it curls outside the turning distance, stops curling inside and
    fades (sizes from ``pm.HILL``; the curl rate falls with the speed a ball would have there)."""

    TURN = 1.7

    def __init__(self, space: Space, clock, hill: Hills) -> None:
        r = np.linspace(0.02, 9, 3000)
        step = r[1] - r[0]
        k = gaussian_filter(3.2 * np.sqrt(np.clip(1 - self.TURN / r, 0, 1)), 0.10 / step, mode="nearest")
        self.r, self.phase = r, np.cumsum(k) * step
        self.size = gaussian_filter(pm.HILL.wave(r / self.TURN), 0.16 / step, mode="nearest") * np.clip((8 - r) / 2.5, 0, 1)
        self.clock = clock
        self.rope = Corkscrew(space, self.psi, -8.0, -0.05, height=0.85, centre=(0, float(hill.height(self.TURN)), 0), samples=900, ribs=110)

    def psi(self, x):
        r = np.abs(x)
        return np.interp(r, self.r, self.size) * np.exp(1j * (np.interp(r, self.r, self.phase) + 2.6 * self.clock()))


def atom_block(n: int = 5, gap: float = 2.3) -> np.ndarray:
    """Centres of a block of atoms."""
    g = (np.arange(n) - (n - 1) / 2) * gap
    return np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)


def sparkle(space: Space, clock, count: int = 70, *, half=(8.0, 4.0, 5.0), life: float = 0.7, every: float = 9.0, seed: int = 15, radius: float = 0.34, presence: float = 0.0) -> Sparks:
    """Flashes that go off here and there, each at its own moment."""
    rng = rng_of(seed)
    at, when = rng.uniform(-1, 1, (count, 3)) * np.asarray(half), rng.uniform(0, every, count)
    age = lambda: ((clock() - when) % every) / life                                     # noqa: E731
    return space.add(Sparks(at, "#FFE2A0", lambda: radius * (0.35 + np.clip(age(), 0, 1)), lambda: np.where(age() < 1, 2.2 * (1 - np.clip(age(), 0, 1)) ** 1.5, 0)), presence=presence)


class Sunrise:
    """The edge of a planet, its thin air, and the Sun coming up behind it. ``rise`` runs from 0 to 1."""

    def __init__(self, space: Space, *, rise: float = 0.0, presence: float = 1.0) -> None:
        self.rise = rise
        self.item = space.add(Plate(self.draw), presence=presence)

    def draw(self, canvas, view, level) -> None:
        W, H = max(canvas.w // 2, 16), max(canvas.h // 2, 9)
        x, y = np.meshgrid((np.arange(W) + 0.5) / W - 0.5, (np.arange(H) + 0.5) / W)
        ball = 1.5
        horizon = 0.66 * H / W
        d = np.hypot(x, y - horizon - ball) - ball                      # height above the ground, in frame widths
        up = -0.045 + 0.115 * self.rise
        r = np.hypot(x, y - (horizon - up))
        open_ = np.clip(d / 0.0012 + 0.5, 0, 1)
        dawn = np.clip(0.25 + 1.1 * self.rise, 0, 1.3)
        near = np.exp(-np.abs(x) / 0.30)
        air = np.exp(-np.clip(d, 0, None) / 0.016) * (0.10 + near) * dawn * open_
        red = np.exp(-np.clip(d, 0, None) / 0.0055) * near ** 1.4 * dawn * open_
        disk = np.clip((0.031 - r) / 0.0015, 0, 1) * open_
        glow = (0.55 * np.exp(-r / 0.045) + 0.20 * np.exp(-r / 0.16)) * np.clip(self.rise * 1.6, 0.04, 1.3) * (0.10 + 0.90 * open_)
        land = (1 - open_) * np.exp(d / 0.05) * near * 0.10 * self.rise
        light = air[..., None] * np.array([0.10, 0.30, 0.85]) + red[..., None] * np.array([1.6, 0.55, 0.13]) + disk[..., None] * np.array([6.0, 4.6, 2.6]) \
            + glow[..., None] * np.array([1.5, 0.80, 0.30]) + land[..., None] * np.array([0.9, 0.5, 0.25])
        cover = np.repeat(open_[..., None], 3, -1).astype(np.float32)
        canvas.light *= 1 - level * (1 - resized(cover, canvas.w, canvas.h))
        canvas.light += resized(light.astype(np.float32), canvas.w, canvas.h) * np.float32(level)


def _blob(x, y, parts) -> np.ndarray:
    inside = np.zeros(len(x), dtype=bool)
    for cx, cy, a, b, tilt in parts:
        u, v = (x - cx) * np.cos(tilt) + (y - cy) * np.sin(tilt), -(x - cx) * np.sin(tilt) + (y - cy) * np.cos(tilt)
        inside |= (u / a) ** 2 + (v / b) ** 2 < 1
    return inside


def _ear(x, y, tip, left, right) -> np.ndarray:
    side = lambda p, q: (x - q[0]) * (p[1] - q[1]) - (p[0] - q[0]) * (y - q[1])          # noqa: E731
    a, b, c = side(tip, left) < 0, side(left, right) < 0, side(right, tip) < 0
    return (a == b) & (b == c)


def cat_points(awake: bool, count: int = 16000) -> np.ndarray:
    """A cat made of points, about 2.6 units tall: sitting up, or lying curled."""
    rng = rng_of(77 if awake else 78)
    x, y = rng.uniform(-2, 2, 400000), rng.uniform(-1.4, 1.6, 400000)
    if awake:
        inside = _blob(x, y, [(0, -0.55, 0.60, 0.80, 0), (0, 0.10, 0.40, 0.55, 0), (0, 0.72, 0.43, 0.37, 0), (-0.22, -1.22, 0.22, 0.13, 0), (0.22, -1.22, 0.22, 0.13, 0)])
        inside |= _ear(x, y, (-0.37, 1.36), (-0.41, 0.80), (-0.05, 1.02)) | _ear(x, y, (0.37, 1.36), (0.05, 1.02), (0.41, 0.80))
        s = np.linspace(0, 1, 60)
        tail = np.column_stack([0.50 + 0.62 * np.sin(s * 2.5), -1.15 + 1.25 * s ** 1.3])
        eyes = _blob(x, y, [(-0.16, 0.77, 0.065, 0.085, 0), (0.16, 0.77, 0.065, 0.085, 0)])
    else:
        inside = _blob(x, y, [(0.15, -0.88, 1.18, 0.47, 0), (0.60, -0.72, 0.68, 0.50, 0), (-0.86, -0.82, 0.42, 0.35, 0)])
        inside |= _ear(x, y, (-1.20, -0.22), (-1.24, -0.72), (-0.92, -0.52)) | _ear(x, y, (-0.58, -0.22), (-0.84, -0.52), (-0.50, -0.70))
        s = np.linspace(0, 1, 60)
        tail = np.column_stack([1.25 - 1.75 * s, -0.95 - 0.34 * np.sin(s * 3.0)])
        eyes = (np.abs(y + 0.84 - 1.2 * (np.abs(np.abs(x + 0.86) - 0.16)) ** 1.0) < 0.022) & (np.abs(np.abs(x + 0.86) - 0.16) < 0.09)
    for tx, ty in tail:
        inside |= (x - tx) ** 2 + (y - ty) ** 2 < 0.095 ** 2
    keep = np.nonzero(inside & ~eyes)[0][:count]
    return np.column_stack([x[keep], y[keep], rng.normal(0, 0.10, len(keep))])


class Walker(VGroup):
    """A small figure seen against the sky. ``step`` swings the legs."""

    def __init__(self, clock, height: float = 1.5, pace: float = 5.0, phase: float = 0.0, coat: float = 1.0) -> None:
        super().__init__()
        k, dark = height / 1.75, "#04060B"
        style = dict(fill_color=dark, fill_opacity=1, stroke_color="#6F86A8", stroke_width=1.6, stroke_opacity=0.8)
        self.legs = VGroup(*[Line(ORIGIN, DOWN * 0.1, stroke_color=dark, stroke_width=11 * k) for _ in range(2)])
        body = VMobject(**style).set_points_smoothly([np.array(p) * k for p in
               ((-0.10, 1.42, 0), (-0.24, 1.25, 0), (-0.25, 0.95, 0), (-0.27 * coat, 0.55, 0), (0.27 * coat, 0.55, 0), (0.25, 0.95, 0), (0.24, 1.25, 0), (0.10, 1.42, 0), (-0.10, 1.42, 0))])
        head = Circle(radius=0.145 * k).set_style(**style).move_to([0, 1.58 * k, 0])
        self.add(self.legs, body, head)
        self.foot = np.zeros(3)

        def swing(m):
            hip = body.get_bottom() + UP * 0.08 * k
            for i, leg in enumerate(self.legs):
                a = 0.36 * np.sin(pace * clock() + phase + np.pi * i)
                leg.put_start_and_end_on(hip, hip + 0.62 * k * np.array([np.sin(a), -np.cos(a), 0]))
        self.legs.add_updater(swing)
        swing(None)


def circle3d(radius: float, tilt: float = 0.0, turn: float = 0.0, samples: int = 121) -> np.ndarray:
    a = np.linspace(0, 2 * np.pi, samples)
    p = np.column_stack([radius * np.cos(a), 0 * a, radius * np.sin(a)])
    return p @ mu.rotation_x(tilt).T @ mu.rotation_y(turn).T


@lru_cache(maxsize=1)
def _nebula() -> np.ndarray:
    """(432, 768, 3) energy of an illustrative cloud of hydrogen in its own red."""
    rng = rng_of(61)
    total = np.zeros((432, 768))
    for k in (70, 34, 17, 8, 4, 2):
        g = gaussian_filter(rng.normal(size=total.shape), k, mode="wrap")
        total += g / g.std() * k ** 0.62
    total = (total - total.mean()) / total.std()
    fold = gaussian_filter(rng.normal(size=total.shape), 24, mode="wrap")
    fold = np.exp(-np.abs(fold / fold.std()) * 2.6)
    fold2 = gaussian_filter(rng.normal(size=total.shape), 9, mode="wrap")
    fold2 = np.exp(-np.abs(fold2 / fold2.std()) * 3.4)
    lane = gaussian_filter(rng.normal(size=total.shape), 15, mode="wrap")
    lane = np.exp(-np.abs(lane / lane.std()) * 2.2)                       # dark dust in front
    dens = np.clip(0.52 + 0.44 * total + 0.22 * fold + 0.10 * fold2, 0, 3) ** 2.0 * (1 - 0.62 * lane)
    y, x = np.mgrid[-1:1:432j, -1.5:1.5:768j]
    dens *= np.exp(-((x / 1.25) ** 2 + (y / 0.95) ** 2) ** 1.3)
    hot = np.clip(dens - 0.9, 0, None)[..., None]
    return (dens[..., None] * np.array([0.80, 0.055, 0.045]) + hot * np.array([0.35, 0.16, 0.18])).astype(np.float32)


def nebula(space: Space, presence: float = 0.0):
    """A slow push into the cloud; ``item.zoom`` is live."""
    def draw(canvas, view, level):
        z = plate.zoom
        h, w = int(432 / z), int(768 / z)
        a, b = (432 - h) // 2, (768 - w) // 2
        canvas.light += resized(_nebula()[a:a + h, b:b + w], canvas.w, canvas.h, 3) * np.float32(level)
    plate = Plate(draw)
    plate.zoom = 1.0
    return space.add(plate, presence=presence)


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace", "_value"]
