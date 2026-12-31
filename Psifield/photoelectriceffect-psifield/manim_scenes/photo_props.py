"""Props for light and electrons: photons, lit metal, the energy field, the
photocell, and small helpers for live drawings.

Every prop reads ``utils.physics_models``; ``utils.visual_contract_audit`` checks
the drawn geometry against the same model. Colour = quantity, see ``config.py``.
"""

from __future__ import annotations

from manim_scenes.common import *
from manim_scenes.stage3d import Body, Param, _LiveMixin, _circle_template, _polys_as_points, _segments_as_points, _value

BACK, TOP = -1e3, 1e3


def _rgb(colour: str) -> np.ndarray:
    return np.array(mu._hex_to_rgb(colour))


def _fill(m: VMobject, rgb, alpha: float) -> None:
    """set_fill without the colour parsing: these props repaint hundreds of shapes per frame."""
    m.fill_rgbas = np.array([[rgb[0], rgb[1], rgb[2], alpha]])


def _edge(m: VMobject, rgb, alpha: float) -> None:
    m.stroke_rgbas = np.array([[rgb[0], rgb[1], rgb[2], alpha]])


def rgb_hex(nm: float) -> str:
    return pm.colour(nm)


# ----------------------------------------------------------------------------
# Live drawing with its own fade
# ----------------------------------------------------------------------------


def _scale_opacity(mob: Mobject, alpha: float) -> None:
    for m in mob.family_members_with_points():
        if isinstance(m, VMobject):
            m.fill_rgbas[:, 3] *= alpha
            m.stroke_rgbas[:, 3] *= alpha
            if len(m.background_stroke_rgbas):
                m.background_stroke_rgbas[:, 3] *= alpha


class LiveDraw(_LiveMixin, VGroup):
    """Rebuilt from ``build()`` every frame, with an ``alpha`` the scene tweens
    via ``fade_to`` — never FadeIn a live object."""

    def __init__(self, build: Callable[[], Mobject], alpha: float = 1.0) -> None:
        super().__init__()
        self.build, self.alpha = build, float(alpha)
        self._live_draw_order = True
        self.refresh()
        self.add_updater(lambda m: m.refresh() if m._live else None)

    def refresh(self) -> "LiveDraw":
        if self.alpha <= 0.004:
            self.submobjects = []
            return self
        made = self.build()
        if self.alpha < 0.999:
            _scale_opacity(made, self.alpha)
        self.submobjects = [made]
        return self

    def fade_to(self, value: float, **kwargs) -> Param:
        return Param(self, lambda: self.alpha, lambda v: setattr(self, "alpha", v), value, **kwargs)


def ghost(scene: Scene, *builds: Callable[[], Mobject]):
    """Add live drawings to the scene, invisible; bring them in with ``fade_to(1)``."""
    made = [LiveDraw(b, alpha=0.0) for b in builds]
    scene.add(*made)
    return made[0] if len(made) == 1 else made


def early(fraction: float = 0.25):
    """A rate function that finishes in the first ``fraction`` of a longer play."""
    return lambda a: smooth(min(a / fraction, 1.0))


def late(fraction: float = 0.25):
    """A rate function that waits, then runs in the last ``fraction`` of a longer play."""
    return lambda a: smooth(max((a - 1 + fraction) / fraction, 0.0))


class Clock:
    """Scene time, running at ``rate``: ``clock()`` in seconds. Hidden motor object."""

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


_UNIT_CIRCLE = Circle(radius=1.0, num_components=5).points.copy()


def dots(points: np.ndarray, color: str, radius: float = 0.05, opacity: float = 1.0) -> VMobject:
    """Every point as a small disc, drawn as one filled mobject (screen coordinates)."""
    mob = VMobject(stroke_width=0, fill_color=color, fill_opacity=opacity)
    pts = np.asarray(points, dtype=float)
    if len(pts) == 0:
        return mob
    if pts.shape[1] == 2:
        pts = np.column_stack([pts, np.zeros(len(pts))])
    mob.points = (pts[:, None, :] + radius * _UNIT_CIRCLE[None, :, :]).reshape(-1, 3)
    return mob


def glowing_dots(points: np.ndarray, color: str, radius: float = 0.06, opacity: float = 1.0) -> VGroup:
    return VGroup(dots(points, color, radius * 2.6, 0.16 * opacity),
                  dots(points, mu.mix(color, cfg.WHITE, 0.3), radius, opacity))


def note(text: str, at=None, size: int | None = None) -> Text:
    """A muted honesty label: 'illustrative', 'slow motion', 'not to scale'."""
    label = txt(text, size or cfg.FONT["tiny"], cfg.MUTED)
    if at is not None:
        label.move_to(at)
    return label


def verdict(ok: bool, size: float = 0.26) -> Mobject:
    return check_mark(size) if ok else cross_mark(size * 0.9)


def portrait(key: str, name: str, years: str = "", height: float = 3.0, at=ORIGIN, color: str = cfg.GOLD) -> Group:
    """A round public-domain photograph in a glowing ring, with the name below. A Group: it holds an image."""
    image = ImageMobject(str(cfg.PROJECT_ROOT / "assets" / "images" / f"{key}.png")).set_height(height)
    ring = VGroup(*[Circle(radius=height / 2, stroke_color=color, stroke_width=w, stroke_opacity=o)
                    for w, o in ((18, 0.12), (10, 0.2), (4, 1.0))])
    label = VGroup(txt(name, cfg.FONT["label"], cfg.WHITE))
    if years:
        label.add(txt(years, cfg.FONT["tiny"], cfg.MUTED))
    label.arrange(DOWN, buff=0.12).next_to(ring, DOWN, buff=0.25)
    return Group(image, ring, label).move_to(at)


# ----------------------------------------------------------------------------
# 3D bodies: photons, a beam, lit atoms, electrons
# ----------------------------------------------------------------------------


class Packets(Body):
    """Photons: short wiggles travelling along ``way``. ``heads()`` gives an (n, 3) array."""

    SAMPLES = 30

    def __init__(self, heads, way, color, *, length: float = 0.62, waves: float = 3.0, amp: float = 0.11,
                 width: float = 4.0, bias: float = TOP) -> None:
        super().__init__()
        self.heads, self.color, self.bias, self.length = heads, color, bias, length
        self.way = mu.unit(way)
        side = np.cross(self.way, [0.0, 0.0, 1.0])
        self.side = mu.unit(side if np.linalg.norm(side) > 1e-3 else [1.0, 0.0, 0.0])
        s = np.linspace(0, 1, self.SAMPLES)
        self.shape = (-self.way[None, :] * (s * length)[:, None]
                      + self.side[None, :] * (amp * np.sin(np.pi * s) ** 1.2 * np.sin(2 * np.pi * waves * s))[:, None])
        self.layers = [VMobject(stroke_width=w, fill_opacity=0) for w in (width * 4, width * 2.1, width)]
        self.alphas = (0.12, 0.25, 1.0)
        self.mob = VGroup(*self.layers)

    def place(self, stage, R, visibility) -> None:
        heads = np.asarray(_value(self.heads), dtype=float).reshape(-1, 3)
        self.depth_key = 0.0
        if len(heads) == 0:
            for m in self.layers:
                m.points = np.zeros((0, 3))
            return
        pts = (heads[:, None, :] + self.shape[None, :, :]).reshape(-1, 3)
        screen = stage.project(pts, R)[0].reshape(len(heads), self.SAMPLES, 3)
        pair = np.stack([screen[:, :-1], screen[:, 1:]], axis=2).reshape(-1, 3)
        path = _segments_as_points(pair)
        tint = _value(self.color)
        for m, a, c in zip(self.layers, self.alphas, (tint, tint, mu.mix(tint, cfg.WHITE, 0.35))):
            m.points = path
            m.set_stroke(c, opacity=a * visibility)


class Beam(Body):
    """A soft cone of light from a small source to a patch: the hull of two circles."""

    def __init__(self, source, patch, color, *, r0: float = 0.12, r1: float = 1.1, normal=(0, 1, 0), strength=0.16,
                 bias: float = -5.0) -> None:
        super().__init__()
        self.color, self.strength, self.bias = color, strength, bias
        a = np.linspace(0, 2 * np.pi, 28, endpoint=False)
        way = mu.unit(np.asarray(patch, float) - np.asarray(source, float))
        F0, F1 = mu.frame_from_axis(way), mu.frame_from_axis(normal)
        ring = np.column_stack([np.cos(a), np.sin(a), 0 * a])
        self.near = np.asarray(source, float) + r0 * ring @ F0.T
        self.rims = [np.asarray(patch, float) + r1 * k * ring @ F1.T for k in (1.0, 0.72, 0.42)]
        self.layers = [VMobject(stroke_width=0) for _ in self.rims]
        self.mob = VGroup(*self.layers)

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        tint, strength = _value(self.color), float(_value(self.strength))
        for m, rim in zip(self.layers, self.rims):
            hull = mu.convex_hull_2d(stage.project(np.vstack([self.near, rim]), R)[0][:, :2])
            pts = np.column_stack([hull, np.zeros(len(hull))])
            m.set_points_as_corners([*pts, pts[0]])
            m.set_fill(tint, opacity=strength * visibility)


class Atoms(Body):
    """Solid little spheres, sorted one by one, so a crystal looks solid. ``light()``
    returns (colour, strength 0..1, centre, reach): atoms near the centre take its colour."""

    def __init__(self, points, color: str, radius: float, *, light=None, bias: float = 0.0) -> None:
        super().__init__()
        self.points = np.asarray(points, dtype=float)
        self.radius, self.light, self.bias = float(radius), light, bias
        self.base = _rgb(color)
        self.template = _circle_template(6)
        self.cells = [VGroup(*[VMobject(stroke_width=0) for _ in range(3)]) for _ in self.points]
        self.mob = VGroup(*self.cells)

    def tints(self) -> np.ndarray:
        """Colour of every atom under the present light."""
        out = np.repeat(self.base[None, :], len(self.points), axis=0)
        if self.light is None:
            return out
        hue, strength, centre, reach = self.light()
        glow = _rgb(hue)
        w = strength * np.exp(-(((self.points - np.asarray(centre)) ** 2).sum(axis=1)) / reach ** 2)
        return out * (1 - 0.85 * w[:, None]) + glow[None, :] * (0.95 * w[:, None])

    def place(self, stage, R, visibility) -> None:
        screen, size, depth = stage.project(self.points, R)
        self.depth_key = float(depth.mean())
        tints = np.clip(self.tints(), 0, 1)
        order = np.argsort(depth)
        for i, cell in enumerate(self.cells):
            r, c, rgb = self.radius * size[i], screen[i], tints[i]
            for m, scale, shift, shade in zip(cell, (1.0, 0.76, 0.26), (0.0, 0.17, 0.4), (0.42, 0.95, None)):
                m.points = self.template * r * scale + c + np.array([-shift, shift, 0]) * r
                _fill(m, rgb * shade if shade else (1.0, 1.0, 1.0), visibility * (1 if shade else 0.55))
        self.mob.submobjects = [self.cells[i] for i in order]


def slab(nx: int, ny: int, nz: int, step: float, top: float = 0.0) -> np.ndarray:
    """Centres of a crystal whose top layer lies at y = ``top``."""
    x, y, z = np.meshgrid((np.arange(nx) - (nx - 1) / 2) * step, top - np.arange(ny) * step,
                          (np.arange(nz) - (nz - 1) / 2) * step, indexing="ij")
    return np.column_stack([x.ravel(), y.ravel(), z.ravel()])


def sea(count: int, half, t: float, *, speed: float = 0.9, seed: int = 7) -> np.ndarray:
    """Loose electrons wandering in a box centred at 0: straight flights folded back at the walls."""
    rng = np.random.default_rng(cfg.SEED + seed)
    half = np.asarray(half, dtype=float)
    at = rng.uniform(-1, 1, (count, 3)) * half
    v = rng.normal(size=(count, 3))
    v *= speed / np.linalg.norm(v, axis=1, keepdims=True)
    u = (at + v * t + half) % (4 * half)
    return np.where(u > 2 * half, 4 * half - u, u) - half


class GlowDots(Body):
    """Glowing points of one colour (electrons): a soft disc and a bright core each."""

    def __init__(self, points, color: str = cfg.ELECTRON, radius: float = 0.07, *, bias: float = TOP, alpha: float = 1.0) -> None:
        super().__init__()
        self.points, self.radius, self.bias, self.alpha = points, radius, bias, alpha
        self.template = _circle_template(6)
        self.soft = VMobject(stroke_width=0, fill_color=color)
        self.mid = VMobject(stroke_width=0, fill_color=color)
        self.core = VMobject(stroke_width=0, fill_color=mu.mix(color, cfg.WHITE, 0.6))
        self.mob = VGroup(self.soft, self.mid, self.core)

    def place(self, stage, R, visibility) -> None:
        pts = np.asarray(_value(self.points), dtype=float).reshape(-1, 3)
        self.depth_key = 0.0
        if len(pts) == 0:
            for m in self.mob:
                m.points = np.zeros((0, 3))
            return
        screen, size, _ = stage.project(pts, R)
        r = float(_value(self.radius)) * size
        for m, k, a in ((self.soft, 2.6, 0.2), (self.mid, 1.0, 1.0), (self.core, 0.55, 1.0)):
            m.points = (self.template[None] * (r * k)[:, None, None] + screen[:, None, :]).reshape(-1, 3)
            m.set_fill(opacity=a * self.alpha * visibility)


# ----------------------------------------------------------------------------
# The energy field: one column per atom, and the sheet at the price of leaving
# ----------------------------------------------------------------------------


class EnergyField(Body):
    """``heights()`` is an (n, n) array in eV. Columns up to φ take the colour of the
    light; whatever sticks out above the sheet is kinetic energy, in green."""

    def __init__(self, heights, phi, color, *, step: float = 0.46, scale: float = 0.9, sheet: float = 0.20,
                 fill: float = 0.74) -> None:
        super().__init__()
        self.heights, self.phi, self.color = heights, phi, color
        self.step, self.unit_y, self.sheet, self.fill = step, scale, sheet, fill
        self.n = pm.FIELD.n
        self.lower = [VMobject(stroke_width=0.8) for _ in range(3 * self.n ** 2)]
        self.upper = [VMobject(stroke_width=0.8) for _ in range(3 * self.n ** 2)]
        self.tiles = VMobject(stroke_width=0, fill_color=cfg.CAESIUM)
        self.glass = VMobject(stroke_color=cfg.PRICE, stroke_width=3.2, fill_color=cfg.PRICE)
        self.mob = VGroup()

    def corner(self, i: float, j: float) -> tuple[float, float]:
        return (i - self.n / 2) * self.step, (j - self.n / 2) * self.step

    def top(self, i: int, j: int, energy: float) -> np.ndarray:
        """World point above cell (i, j) at ``energy``."""
        x, z = self.corner(i + 0.5, j + 0.5)
        return np.array([x, energy * self.unit_y, z])

    def place(self, stage, R, visibility) -> None:
        E, phi = np.asarray(_value(self.heights), dtype=float).reshape(-1), float(_value(self.phi))
        tint, green = _rgb(_value(self.color)), _rgb(cfg.KINETIC)
        n, h = self.n, 0.5 * self.step * self.fill
        centres = np.array([self.top(i, j, 0) for i in range(n) for j in range(n)])
        ring = h * np.array([[-1, 0, -1], [1, 0, -1], [1, 0, 1], [-1, 0, 1]])

        def corners(level: np.ndarray) -> np.ndarray:
            """Screen corners (cells, 4, 3) of every column's cross-section at ``level`` eV."""
            pts = centres[:, None, :] + ring[None, :, :] + np.array([0, 1.0, 0]) * (level * self.unit_y)[:, None, None]
            return stage.project(pts.reshape(-1, 3), R)[0].reshape(-1, 4, 3)
        depth = stage.project(centres, R)[2]
        self.depth_key = float(depth.mean())
        ground, at_price, tops = corners(0 * E), corners(np.minimum(E, phi)), corners(E)
        self.tiles.points = _polys_as_points(list(ground))
        self.tiles.set_fill(opacity=0.42 * visibility)
        front = (3, 2) if (R @ np.array([0, 0, 1.0]))[2] >= 0 else (0, 1)
        side = (2, 1) if (R @ np.array([1.0, 0, 0]))[2] >= 0 else (3, 0)
        low, high = [], []
        for rank in np.argsort(depth):
            if E[rank] < 0.015:
                continue
            for part, lo, hi, colour, out, tall in ((self.lower, ground, at_price, tint, low, True),
                                                    (self.upper, at_price, tops, green, high, E[rank] - phi > 1e-3)):
                if not tall:
                    continue
                a, b = lo[rank], hi[rank]
                polys = (np.array([a[front[0]], a[front[1]], b[front[1]], b[front[0]]]),
                         np.array([a[side[0]], a[side[1]], b[side[1]], b[side[0]]]), b)
                for k, (poly, shade) in enumerate(zip(polys, (0.62, 0.44, 1.0))):
                    m = part[3 * rank + k]
                    m.points = _polys_as_points([poly])
                    _fill(m, colour * shade, visibility)
                    _edge(m, colour * 0.35, 0.7 * visibility)
                    out.append(m)
        w = self.n / 2 * self.step + 0.12
        quad = np.array([[a * w, phi * self.unit_y, b * w] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        s = stage.project(quad, R)[0]
        self.glass.set_points_as_corners([*s, s[0]])
        self.glass.set_fill(opacity=float(_value(self.sheet)) * visibility)
        self.glass.set_stroke(opacity=(0.95 if float(_value(self.sheet)) > 0 else 0) * visibility)
        self.mob.submobjects = [self.tiles, *low, self.glass, *high]


class WaveSheet(Body):
    """Flat wavefronts gliding down onto the surface: bright bars of light, evenly spread."""

    def __init__(self, t, color, half: float, *, top: float = 3.4, gap: float = 0.62, speed: float = 0.7, floor: float = 0.0) -> None:
        super().__init__()
        self.t, self.color, self.half, self.top_y, self.gap, self.speed, self.floor = t, color, half, top, gap, speed, floor
        self.fronts = [VMobject(stroke_width=2.4) for _ in range(int(top / gap) + 2)]
        self.mob = VGroup(*self.fronts)
        self.bias = TOP / 2

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        tint = _value(self.color)
        shift = (self.t() * self.speed) % self.gap
        w = self.half
        for k, m in enumerate(self.fronts):
            y = self.top_y - shift - (k - 1) * self.gap
            floor = float(_value(self.floor))
            if not floor < y < self.top_y:
                m.points = np.zeros((0, 3))
                continue
            s = stage.project(np.array([[a * w, y, b * w] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]), R)[0]
            m.set_points_as_corners([*s, s[0]])
            fade = min((self.top_y - y) / 0.8, 1.0) * min((y - floor) / 0.25, 1.0)
            m.set_fill(tint, opacity=0.13 * fade * visibility).set_stroke(tint, opacity=0.75 * fade * visibility)


# ----------------------------------------------------------------------------
# The photocell
# ----------------------------------------------------------------------------


class GlassTube(Body):
    """Transparent cylinder with thick end rims and reflections on its curved wall."""

    def __init__(self, half: float, radius: float, *, at=ORIGIN, upright: bool = False) -> None:
        super().__init__()
        self.bias = BACK
        a = np.linspace(0, 2 * np.pi, 48, endpoint=False)
        self.turn = mu.rotation_about(OUT, np.pi / 2) if upright else np.eye(3)
        self.at = np.asarray(at, dtype=float)
        self.ends = [self.ring(sx * half, radius, a) for sx in (-1, 1)]
        self.inner = [self.ring(sx * (half - 0.08), radius * 0.94, a) for sx in (-1, 1)]
        self.body = VMobject(stroke_width=2.8, stroke_color=cfg.ICE_BLUE, fill_color=cfg.ICE_BLUE)
        self.rims = [VMobject(stroke_width=2.8, stroke_color=cfg.ICE_BLUE, fill_color=cfg.ICE_BLUE) for _ in self.ends]
        self.seals = [VMobject(stroke_width=1.6, stroke_color=cfg.WHITE) for _ in self.inner]
        angles = np.linspace(0.47, 0.92, 8)
        self.strips = [np.array([self.ring(-half * 0.92, radius, [lo, hi]),
                                 self.ring(half * 0.92, radius, [hi, lo])]).reshape(-1, 3)
                       for lo, hi in zip(angles, angles[1:])]
        self.glints = [VMobject(stroke_width=0, fill_color=cfg.ICE_BLUE) for _ in self.strips]
        self.mob = VGroup(self.body, *self.rims, *self.seals, *self.glints)

    def ring(self, x, r, angles) -> np.ndarray:
        circle = np.column_stack([np.full(len(angles), x), r * np.cos(angles), r * np.sin(angles)])
        return circle @ self.turn.T + self.at

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        hull = mu.convex_hull_2d(stage.project(np.vstack(self.ends), R)[0][:, :2])
        pts = np.column_stack([hull, np.zeros(len(hull))])
        self.body.set_points_as_corners([*pts, pts[0]])
        self.body.set_fill(opacity=0.09 * visibility).set_stroke(opacity=0.58 * visibility)
        for m, end in zip(self.rims, self.ends):
            s = stage.project(end, R)[0]
            m.set_points_as_corners([*s, s[0]])
            m.set_fill(opacity=0.04 * visibility).set_stroke(opacity=0.42 * visibility)
        for m, inner in zip(self.seals, self.inner):
            s = stage.project(inner, R)[0]
            m.set_points_as_corners([*s, s[0]])
            m.set_stroke(opacity=0.25 * visibility)
        for k, (m, strip) in enumerate(zip(self.glints, self.strips)):
            s = stage.project(strip, R)[0]
            m.set_points_as_corners([*s, s[0]])
            strength = 0.05 + 0.13 * np.exp(-((k - 2) / 1.55) ** 2)
            m.set_fill(opacity=strength * visibility)


class Photocell:
    """The experiment. Knobs ``nm``, ``bright`` (0..1), ``volts``; everything drawn follows them:
    the beam's colour and strength, the photons, the electrons (``pm.Stream``), the wire and the meter."""

    GAP, PLATE = 2.1, 1.0            # half the gap between the plates; plate radius
    SOURCE = np.array([1.2, 2.35, 1.5])

    def __init__(self, scene: Scene, *, at=(-2.7, 0.75, 0), zoom: float = 1.0, nm: float = 400.0, bright: float = 0.5,
                 volts: float = 0.0, metal: pm.Metal = pm.CAESIUM, rate: float = 16.0) -> None:
        self.metal = metal
        self.extra_light = 0.0      # glare beyond full brightness (light only, never electrons)
        self.nm, self.bright, self.volts = Knob(nm), Knob(bright), Knob(volts)
        self.clock = Clock(scene)
        self.stream = pm.Stream(rate=rate, radius=0.72 * self.PLATE)
        G = self.GAP
        self.stage = s = Stage(at=at, zoom=zoom, yaw=0.32, pitch=0.22, distance=22)
        self.glass = s.add_body(GlassTube(G + 0.75, 1.5))
        self.emitter = s.add_body(Drum((-G - 0.06, 0, 0), self.PLATE, 0.06, cfg.CAESIUM, axis=(1, 0, 0), stripe=cfg.CAESIUM))
        self.collector = s.add_body(Drum((G + 0.06, 0, 0), self.PLATE, 0.06, cfg.STEEL, axis=(1, 0, 0), stripe=cfg.STEEL))
        for end in (-1, 1):
            s.add_body(Drum((end * (G + 0.56), 0, 0), 0.10, 0.49, cfg.STEEL, axis=RIGHT))
            s.add_body(Drum((end * (G + 0.76), 0, 0), 0.24, 0.09, cfg.ICE_BLUE, axis=RIGHT))
        self.hit = np.array([-G, 0.0, 0.0])
        self.way = mu.unit(self.hit - self.SOURCE)
        self.beam = s.add_body(Beam(self.SOURCE, self.hit, self.tint, r1=0.8, normal=(1, 0, 0),
                                    strength=lambda: 0.05 + 0.20 * self.glare()))
        self.photons = s.add_body(Packets(self.photon_heads, self.way, self.tint, length=0.5, amp=0.09))
        self.electrons = s.add_body(GlowDots(self.electron_points, radius=0.075))
        self.lamp = s.add_body(Drum(self.SOURCE - self.way * 0.28, 0.27, 0.28, "#55677D", axis=self.way, stripe=cfg.STEEL))
        self.lens = s.add_body(Drum(self.SOURCE, 0.21, 0.025, cfg.ICE_BLUE, axis=self.way))
        self.lens.bias = 0.03

    def tint(self) -> str:
        return rgb_hex(self.nm())

    def glare(self) -> float:
        return min(self.bright(), 1.0) + self.extra_light

    @property
    def v0(self) -> float:
        return pm.k_max(self.nm(), self.metal)

    def current(self) -> float:
        """Photocurrent in units of the saturation current at full brightness."""
        return pm.TUBE.current(self.volts(), min(self.bright(), 1.0), self.v0)

    def photon_heads(self) -> np.ndarray:
        rng = np.random.default_rng(cfg.SEED + 31)
        far = np.linalg.norm(self.hit - self.SOURCE)
        count = 26
        spots = rng.uniform(-1, 1, (count, 3)) * 0.5
        phase = (self.clock() * 0.55 + np.arange(count) * 0.6180339887) % 1.0
        on = rng.permutation(count) < max(1, round(count * self.glare() * 0.6)) if self.bright() > 0.01 else np.zeros(count, bool)
        ends = self.hit + spots * np.array([0, 1.3, 1.3])
        return (self.SOURCE + (ends - self.SOURCE) * phase[:, None])[on & (phase * far > 0.3)]

    def electron_points(self) -> np.ndarray:
        x, spot = self.stream.at(self.clock(), min(self.bright(), 1.0), self.v0, self.volts())
        return np.column_stack([-self.GAP + 2 * self.GAP * x, spot]) if len(x) else np.zeros((0, 3))

    # --- the circuit, in 2D under the tube ---------------------------------------------------------------------------
    def wire_path(self, drop: float = 2.35) -> np.ndarray:
        s = self.stage
        a, b = s.screen_point((self.GAP + 0.14, 0, 0)), s.screen_point((-self.GAP - 0.14, 0, 0))
        a2, b2 = s.screen_point((self.GAP + 1.32, 0, 0)), s.screen_point((-self.GAP - 1.32, 0, 0))
        low = self.stage.center_point()[1] - drop
        return np.array([a, a2, [a2[0], low, 0], [b2[0], low, 0], b2, b])

    def circuit(self, drop: float = 2.35) -> VGroup:
        """Wire (static), current beads (live) and the meter, whose needle follows ``current()``."""
        path = self.wire_path(drop)
        wire = VGroup(polyline(path, mu.shade(cfg.MUTED, 0.45), 9), polyline(path, cfg.MUTED, 3.5))
        seg = np.linalg.norm(np.diff(path, axis=0), axis=1)
        far = np.concatenate([[0], np.cumsum(seg)])
        self._run = 0.0

        def beads() -> VMobject:
            n = int(round(26 * min(self.current() / 0.6, 1.2)))
            if n == 0:
                return VGroup()
            d = ((np.arange(n) / n) * far[-1] + self.clock() * 0.9) % far[-1]
            pts = np.column_stack([np.interp(d, far, path[:, k]) for k in range(3)])
            return glowing_dots(pts, cfg.ELECTRON, 0.055)
        centre = np.array([(path[2][0] + path[3][0]) / 2, path[2][1], 0])
        return SimpleNamespace(wire=wire, beads=beads, meter=lambda: meter_face(self.current() / 0.75, centre), centre=centre)


def meter_face(level: float, at, radius: float = 0.62) -> VGroup:
    """A round ammeter; ``level`` 0..1 turns the needle from left to right."""
    at = np.asarray(at, dtype=float)
    face = Circle(radius=radius, stroke_color=cfg.CURRENT, stroke_width=4.5, fill_color=cfg.PANEL, fill_opacity=1).move_to(at)
    marks = VGroup(*[Line(at + 0.78 * radius * np.array([np.cos(a), np.sin(a), 0]), at + 0.92 * radius * np.array([np.cos(a), np.sin(a), 0]),
                          stroke_color=cfg.MUTED, stroke_width=2.5) for a in np.linspace(np.pi * 0.85, np.pi * 0.15, 7)])
    a = np.pi * (0.85 - 0.70 * float(np.clip(level, 0, 1)))
    foot = at + DOWN * 0.18
    needle = Line(foot, foot + 0.84 * radius * np.array([np.cos(a), np.sin(a), 0]), stroke_color=cfg.WHITE, stroke_width=5)
    return VGroup(face, marks, needle, Dot(foot, radius=0.06, color=cfg.CURRENT))


# ----------------------------------------------------------------------------
# 2D instruments
# ----------------------------------------------------------------------------


class Spectrum:
    """A bar of the visible colours, long waves on the left. ``x(nm)`` maps to the screen."""

    LONG, SHORT = 680.0, 385.0

    def __init__(self, at=ORIGIN, length: float = 6.0, height: float = 0.5) -> None:
        self.at, self.length, self.high = np.asarray(at, dtype=float), length, height
        n = 96
        w = length / n
        self.bar = VGroup(*[Rectangle(width=w * 1.15, height=height, stroke_width=0, fill_color=rgb_hex(self.nm_at((k + 0.5) / n)),
                                      fill_opacity=0.95).move_to(self.at + RIGHT * (-length / 2 + (k + 0.5) * w)) for k in range(n)])
        frame = RoundedRectangle(width=length + 0.08, height=height + 0.08, corner_radius=0.08, stroke_color=cfg.WHITE, stroke_width=2.5,
                                 stroke_opacity=0.7).move_to(self.at)
        self.group = VGroup(self.bar, frame)

    def nm_at(self, u: float) -> float:
        return self.LONG + (self.SHORT - self.LONG) * u

    def x(self, nm: float) -> float:
        return self.at[0] - self.length / 2 + self.length * (nm - self.LONG) / (self.SHORT - self.LONG)

    def pointer(self, nm: float) -> VGroup:
        tip = np.array([self.x(nm), self.at[1] + self.high / 2 + 0.06, 0])
        tri = Polygon(tip, tip + [0.19, 0.34, 0], tip + [-0.19, 0.34, 0], stroke_color=cfg.WHITE, stroke_width=2.5, fill_color=rgb_hex(nm), fill_opacity=1)
        return VGroup(tri, Line(tip, tip + DOWN * (self.high + 0.12), stroke_color=cfg.WHITE, stroke_width=4))

    def border(self, nm: float, color: str = cfg.PRICE) -> Line:
        x = self.x(nm)
        return Line([x, self.at[1] - self.high / 2 - 0.3, 0], [x, self.at[1] + self.high / 2 + 0.3, 0], stroke_color=color, stroke_width=6)


def dial(name: str, value: Callable[[], float], color, at, length: float = 3.2) -> Callable[[], VGroup]:
    """Builder of a live knob: name, a track and a bead at ``value()`` in 0..1."""
    at = np.asarray(at, dtype=float)
    label = txt(name, cfg.FONT["small"], cfg.WHITE).move_to(at + UP * 0.42)

    def build() -> VGroup:
        u = float(np.clip(value(), 0, 1))
        a, b = at + LEFT * length / 2, at + RIGHT * length / 2
        tint = color() if callable(color) else color
        return VGroup(label.copy(), Line(a, b, stroke_color=cfg.MUTED, stroke_width=8, stroke_opacity=0.45),
                      Line(a, a + (b - a) * max(u, 1e-3), stroke_color=tint, stroke_width=8), glow_dot(a + (b - a) * u, tint, 0.17))
    return build


class TimeRuler:
    """A logarithmic ruler of time: every step is ten times longer. ``x(seconds)`` maps to the screen."""

    def __init__(self, at=ORIGIN, length: float = 13.4) -> None:
        C = pm.CLOCK
        self.at, self.length, self.lo, self.hi = np.asarray(at, dtype=float), length, C.lo, C.hi
        left, right = self.at + LEFT * length / 2, self.at + RIGHT * length / 2
        self.rail = Line(left, right, stroke_color=cfg.WHITE, stroke_width=5)
        self.ticks = VGroup()
        for d in range(self.lo, self.hi + 1):
            big = d % 3 == 0
            x = self.x(10.0 ** d)
            self.ticks.add(Line([x, self.at[1] - (0.2 if big else 0.1), 0], [x, self.at[1] + (0.2 if big else 0.1), 0],
                                stroke_color=cfg.WHITE if big else cfg.MUTED, stroke_width=4 if big else 2.5))
        names = {-18: "attosecond", -9: "billionth", 0: "1 second"}
        self.names = VGroup(*[txt(n, cfg.FONT["tiny"], cfg.MUTED).move_to([self.x(10.0 ** d), self.at[1] - 0.52, 0]) for d, n in names.items()])
        self.names[0].align_to(left + LEFT * 0.3, LEFT)
        self.group = VGroup(self.rail, self.ticks, self.names)

    def x(self, seconds: float) -> float:
        return self.at[0] - self.length / 2 + self.length * (np.log10(seconds) - self.lo) / (self.hi - self.lo)

    def flag(self, seconds: float, label: str, color: str, height: float = 1.0, side: float = 0.0, below: bool = False) -> VGroup:
        """A pin at a time, with its label above (or below) the ruler; ``side`` nudges the label sideways."""
        s = -1 if below else 1
        foot = np.array([self.x(seconds), self.at[1], 0])
        pole = Line(foot, foot + UP * s * height, stroke_color=color, stroke_width=4.5)
        body = chip(label, color, cfg.FONT["small"]).move_to(foot + UP * s * (height + 0.32) + RIGHT * side)
        out = VGroup(pole, glow_dot(foot, color, 0.12), body)
        out.foot, out.body = foot, body
        return out


def stopwatch(at, radius: float, turn: Callable[[], float], color: Callable[[], str] | str = cfg.WAVE) -> Callable[[], VGroup]:
    """Builder of a big clock face: a rim, twelve marks, a swept sector and a hand; ``turn()`` in revolutions."""
    at = np.asarray(at, dtype=float)

    def build() -> VGroup:
        tint = color() if callable(color) else color
        u = turn()
        rim = VGroup(*[Circle(radius=radius, stroke_color=tint, stroke_width=w, stroke_opacity=o, fill_color=cfg.PANEL,
                              fill_opacity=0.75 if w == 5 else 0).move_to(at) for w, o in ((20, 0.10), (11, 0.16), (5, 1.0))])
        marks = VGroup(*[Line(at + radius * 0.84 * np.array([np.sin(a), np.cos(a), 0]), at + radius * 0.93 * np.array([np.sin(a), np.cos(a), 0]),
                              stroke_color=cfg.WHITE, stroke_width=4) for a in np.arange(12) * TAU / 12])
        a = TAU * u
        hand = Line(at, at + radius * 0.76 * np.array([np.sin(a), np.cos(a), 0]), stroke_color=cfg.WHITE, stroke_width=7)
        knob = RoundedRectangle(width=0.3, height=0.24, corner_radius=0.06, stroke_width=0, fill_color=tint, fill_opacity=1).move_to(at + UP * (radius + 0.16))
        return VGroup(knob, rim, marks, hand, Dot(at, radius=0.1, color=tint))
    return build


def live_number(value: Callable[[], float], unit: str, at, *, decimals: int = 0, color: str = cfg.WHITE, size: int = 60) -> Callable[[], VGroup]:
    """Builder of a big centred number with a unit, e.g. '198 days'."""
    at = np.asarray(at, dtype=float)
    tail = txt(unit, int(size * 0.72), color)

    def build() -> VGroup:
        num = txt(rd.fixed(float(value()), decimals), size, color)
        row = VGroup(num, tail.copy()).arrange(RIGHT, buff=0.22, aligned_edge=DOWN)
        for member in row.get_family():
            member._tile_label = True
        return row.move_to(at)
    return build


def promise(number: int, text: str, icon_color: str = cfg.WAVE, width: float = 6.5) -> VGroup:
    """One of the wave's three promises, as a card."""
    badge = VGroup(Circle(radius=0.34, stroke_color=icon_color, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=1),
                   txt(str(number), cfg.FONT["label"], icon_color))
    label = fit_width(txt(text, cfg.FONT["small"], cfg.WHITE), width - 1.5)
    row = VGroup(badge, label).arrange(RIGHT, buff=0.3)
    back = RoundedRectangle(width=width, height=1.0, corner_radius=0.22, stroke_color=icon_color, stroke_width=2.5, fill_color=cfg.PANEL, fill_opacity=0.92)
    row.move_to(back).align_to(back, LEFT).shift(RIGHT * 0.3)
    out = VGroup(back, row)
    out.back, out.badge, out.label = back, badge, label
    return out


def spark(a, b, tick: int, color: str = cfg.UV, *, strands: int = 3, jitter: float = 0.16, width: float = 4.0, seed: int = 0) -> VGroup:
    """A jagged spark between two screen points; ``tick`` picks a new shape."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    d = b - a
    side = np.array([-d[1], d[0], 0.0]) / max(np.linalg.norm(d), 1e-6)
    out = VGroup()
    for k in range(strands):
        rng = np.random.default_rng(cfg.SEED + 1000 * tick + 17 * k + seed)
        u = np.linspace(0, 1, 10)
        off = rng.uniform(-1, 1, 10) * jitter * np.sin(np.pi * u) ** 0.6 * (1 + 0.5 * k)
        pts = a + d * u[:, None] + side * off[:, None]
        out.add(polyline(pts, color, width * 3.4, 0.16), polyline(pts, mu.mix(color, cfg.WHITE, 0.75), width / (1 + 0.6 * k), 1.0))
    return out


def waiting_ring(at, radius: float, turn: Callable[[], float]) -> Callable[[], VGroup]:
    """Builder of a ring of six months; ``turn()`` (0..1) is the share that has passed."""
    at = np.asarray(at, dtype=float)
    names = [txt(m, cfg.FONT["tiny"], cfg.MUTED).move_to(at + (radius + 0.42) * np.array([np.sin(a), np.cos(a), 0]))
             for m, a in zip(("1", "2", "3", "4", "5", "6"), np.arange(1, 7) * TAU / 6)]
    head = VGroup(txt("months", cfg.FONT["label"], cfg.WAVE)).move_to(at)

    def build() -> VGroup:
        u = float(np.clip(turn(), 0, 1))
        rim = VGroup(*[Circle(radius=radius, stroke_color=cfg.WAVE, stroke_width=w, stroke_opacity=o, fill_color=cfg.PANEL,
                              fill_opacity=0.72 if w == 22 else 0).move_to(at) for w, o in ((22, 0.10), (12, 0.22))])
        ticks = VGroup(*[Line(at + radius * 0.88 * d, at + radius * 1.06 * d, stroke_color=cfg.WHITE, stroke_width=3.5)
                         for d in (np.array([np.sin(a), np.cos(a), 0]) for a in np.arange(6) * TAU / 6)])
        out = VGroup(rim, ticks, *[n.copy() for n in names], head.copy())
        if u > 0.002:
            out.add(Arc(radius=radius, start_angle=PI / 2, angle=-TAU * u, arc_center=at, stroke_color=cfg.WAVE, stroke_width=13))
        a = TAU * u
        tip = at + radius * np.array([np.sin(a), np.cos(a), 0])
        out.add(dots([tip], cfg.WHITE, 0.12), dots([tip], cfg.WAVE, 0.30, 0.25))
        for member in out.get_family():
            member._tile_label = True
        return out
    return build


PROMISES = ("brighter → faster electrons", "any colour works", "faint light → a long wait")

__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace"]
