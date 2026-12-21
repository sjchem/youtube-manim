"""The lesson's recurring props, every one driven by ``utils.echem_models``.

3D (projected ``Stage`` bodies, no ThreeDScene):

* ``Beaker`` — a glass beaker with liquid whose colour is read every frame
  (ported from the concentration film's ``Glassware``): a back body (rear
  wall, liquid, surface) behind everything inside and a front body (rims,
  silhouette, reflections, a faint liquid tint) in front of it.
* ``reaction_beaker_stage`` — zinc in copper sulfate (scenes 01, 03, 04, 06):
  the copper coat grows, the blue fades, warmth rises (``pm.BEAKER``).
* ``cell_stage`` — the Daniell cell (scenes 01, 05–13, 15–17): two beakers,
  zinc and copper electrodes, a wire with a switch, a load (bulb, voltmeter or
  DC supply), a salt bridge, electrons in the wire and ions in the solutions
  and the bridge — all bookkept by ``pm.RUN`` on one reaction-extent knob.
* ``swap_stage`` — two big atoms trading two electrons (scene 02).
* ``interface_stage`` — a schematic metal crystal at its surface: an atom
  leaves as a hydrated ion, an ion lands and becomes an atom (scenes 03, 07).

2D instruments: ``Thermometer``, ``PotentialLadder``, ``GibbsSlope``,
``CurrentPlot``, ``Scale``, ``DriftPanel`` and the scene-14 application minis.
"""

from __future__ import annotations

from manim_scenes.opening_devices import CircuitBulb
from manim_scenes.common import *
from manim_scenes.stage3d import Body, _value, _vec

# ----------------------------------------------------------------------------
# Small 2D helpers
# ----------------------------------------------------------------------------


def note(text: str, color: str = cfg.MUTED, size: int | None = None) -> Text:
    """A muted honesty label: 'illustrative', 'schematic', 'slowed down'."""
    return txt(text, size or cfg.FONT["tiny"], color)


def chem(formula: str, size: int | None = None, color: str = cfg.WHITE) -> MathTex:
    """Upright chemistry: chem('Zn -> Zn^{2+} + 2e^-'); '->' becomes a long arrow."""
    body = formula.replace("<=>", r"\;\rightleftharpoons\;").replace("->", r"\;\longrightarrow\;")
    body = body.replace(" + ", r"\,+\,")
    return eq(rf"\mathrm{{{body}}}", size or cfg.FONT["body"], color)


def lines(*rows: str, color: str = cfg.WHITE, size: int | None = None, buff: float = 0.2) -> VGroup:
    """Short stacked text lines (centred): never one long shrunken line."""
    return VGroup(*[txt(r, size or cfg.FONT["body"], color) for r in rows]).arrange(DOWN, buff=buff)


def flow_arrow(start, end, color: str, label: str | None = None, side=UP, size: int | None = None) -> VGroup:
    """A static glowing arrow with an optional text label beside its middle."""
    arrow = VecArrow(np.asarray(start, dtype=float), np.asarray(end, dtype=float), color, width=0.14, tip_len=0.38)
    group = VGroup(arrow)
    if label:
        tag = txt(label, size or cfg.FONT["small"], color)
        mid = (np.asarray(start, dtype=float) + np.asarray(end, dtype=float)) / 2
        tag.next_to(mid, side, buff=0.25)
        group.add(tag)
        group.tag = tag
    group.arrow = arrow
    return group


def ion_tex(symbol: str, charge: str = "", color: str = cfg.WHITE, size: int | None = None) -> MathTex:
    """'Zn^{2+}' typeset upright: ion_tex('Zn', '2+')."""
    sup = f"^{{{charge}}}" if charge else ""
    return eq(rf"\mathrm{{{symbol}}}{sup}", size or cfg.FONT["body"], color)


def charge_mark(sign: str, size: int = 44) -> VGroup:
    """A round + or − badge (salmon / sky)."""
    color = cfg.PLUS if sign == "+" else cfg.MINUS
    disc = Circle(radius=0.2, stroke_color=color, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.9)
    bar = Line(LEFT * 0.11, RIGHT * 0.11, stroke_color=color, stroke_width=6)
    group = VGroup(disc, bar)
    if sign == "+":
        group.add(Line(DOWN * 0.11, UP * 0.11, stroke_color=color, stroke_width=6))
    return group.scale(size / 44)


def half_equation(left: list[str], right: list[str], e_index: int | None, color: str = cfg.WHITE) -> MathTex:
    """A half (or whole) equation as separate MathTex parts; the electron term is gold."""
    parts = [*left, r"\longrightarrow", *right]
    tex = eq(parts, cfg.FONT["section"], cfg.WHITE)
    if e_index is not None:
        tex[e_index].set_color(cfg.ELECTRON)
    return tex


def electron_badge(radius: float = 0.12) -> VGroup:
    """A flat glowing electron marker (gold) for 2D panels."""
    return bead(ORIGIN, cfg.ELECTRON, radius, glow=0.8)


class Thermometer(VGroup):
    """A 2D thermometer in °C. Its column height and colour follow ``reading()``."""

    def __init__(self, reading: Callable[[], float], at=ORIGIN, height: float = 3.0, *, low: float = 0.0,
                 high: float = 60.0, decimals: int = 0) -> None:
        super().__init__()
        self.reading, self.low, self.high = reading, low, high
        tube = RoundedRectangle(width=0.42, height=height, corner_radius=0.21, stroke_color=cfg.WHITE,
                                stroke_width=3, stroke_opacity=0.85, fill_color=cfg.PANEL, fill_opacity=0.9)
        color = self.tint(reading())
        bulb = Circle(radius=0.36, stroke_color=cfg.WHITE, stroke_width=3, fill_color=color,
                      fill_opacity=1).move_to(tube.get_bottom() + DOWN * 0.18)
        column = Rectangle(width=0.2, height=0.1, stroke_width=0, fill_color=color, fill_opacity=1)
        glow = Rectangle(width=0.36, height=0.1, stroke_width=0, fill_color=color, fill_opacity=0.2)
        number = DecimalNumber(reading(), num_decimal_places=decimals, font_size=cfg.FONT["body"] * MATH_SCALE,
                               color=cfg.WHITE)
        number.set_stroke(cfg.BG, width=0.6, opacity=0.85, background=True)
        unit_mob = txt("°C", cfg.FONT["body"], cfg.MUTED)
        self.readout = VGroup(number, unit_mob).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)
        self.readout.next_to(bulb, DOWN, buff=0.22)
        self.add(glow, tube, column, bulb, self.readout)
        self.tube, self.column, self.bulb, self.glow_rect = tube, column, bulb, glow
        self.span = height - 0.3
        self.move_to(at)
        self.refresh()
        self.add_updater(lambda m: m.refresh())

    def tint(self, celsius: float) -> str:
        f = float(np.clip((celsius - self.low) / (self.high - self.low), 0, 1))
        return cfg.temp_color(240 + 140 * f)

    def refresh(self) -> None:
        t = float(self.reading())
        h = self.span * float(np.clip((t - self.low) / (self.high - self.low), 0.02, 1.0))
        base = self.tube.get_bottom()[1] + 0.06
        x = self.tube.get_center()[0]
        color = self.tint(t)
        for rect in (self.column, self.glow_rect):
            rect.stretch_to_fit_height(h)
            rect.move_to([x, base + h / 2, 0])
            rect.set_fill(color)
        self.bulb.set_fill(color)
        number, unit_mob = self.readout
        number.set_value(t)
        unit_mob.next_to(number, RIGHT, buff=0.18, aligned_edge=DOWN)


# ----------------------------------------------------------------------------
# Paths: polylines with rounded corners, sampled by arc length
# ----------------------------------------------------------------------------


class Path3:
    """A polyline through 3D corners with rounded corners, evaluated by arc-length fraction."""

    def __init__(self, corners, radius: float = 0.3, per_corner: int = 8) -> None:
        c = [np.asarray(p, dtype=float) for p in corners]
        pts = [c[0]]
        for a, b, d in zip(c[:-2], c[1:-1], c[2:]):
            u, v = mu.unit(a - b), mu.unit(d - b)
            r = min(radius, 0.45 * np.linalg.norm(a - b), 0.45 * np.linalg.norm(d - b))
            p, q = b + u * r, b + v * r
            for t in np.linspace(0, 1, per_corner):
                pts.append((1 - t) ** 2 * p + 2 * (1 - t) * t * b + t ** 2 * q)
        pts.append(c[-1])
        self.points = np.array(pts)
        seg = np.linalg.norm(np.diff(self.points, axis=0), axis=1)
        self.cum = np.concatenate([[0.0], np.cumsum(seg)])
        self.length = float(self.cum[-1])

    def at(self, s) -> np.ndarray:
        """Point(s) at arc-length fraction ``s`` (scalar or array, clipped to 0 … 1)."""
        s = np.clip(np.atleast_1d(np.asarray(s, dtype=float)), 0, 1) * self.length
        out = np.column_stack([np.interp(s, self.cum, self.points[:, k]) for k in range(3)])
        return out

    def shifted(self, offset) -> np.ndarray:
        return self.points + np.asarray(offset, dtype=float)


# ----------------------------------------------------------------------------
# A glass beaker (ported from the concentration film's Glassware)
# ----------------------------------------------------------------------------


def _ring_arcs(P: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Split a projected ring into its lower (front) and upper (back) arcs, each left to right."""
    n = len(P)
    i_left, i_right = int(np.argmin(P[:, 0])), int(np.argmax(P[:, 0]))
    a = [(i_left + k) % n for k in range((i_right - i_left) % n + 1)]
    b = [(i_right + k) % n for k in range((i_left - i_right) % n + 1)]
    arc_a, arc_b = P[a], P[b][::-1]
    if arc_a[:, 1].mean() <= arc_b[:, 1].mean():
        return arc_a, arc_b
    return arc_b, arc_a


def _poly(mob: VMobject, pts: np.ndarray, closed: bool = True) -> None:
    pts = np.asarray(pts)
    if len(pts) < 2:
        mob.points = np.zeros((0, 3))
        return
    mob.set_points_as_corners([*pts, pts[0]] if closed else list(pts))


class Beaker:
    """A cylindrical beaker on a stage; ``origin`` is the centre of its base.

    ``level`` (height of the liquid) and ``liquid_color`` (a colour or a
    zero-argument function) are read every frame; ``glass_alpha`` and
    ``liquid_alpha`` fade the parts."""

    SAMPLES = 48

    def __init__(self, stage: Stage, origin, *, radius: float = 1.15, height: float = 2.5, level: float = 1.85,
                 liquid_color=cfg.LIQUID_CU, glass_color: str = cfg.GLASS) -> None:
        self.stage, self.origin = stage, np.asarray(origin, dtype=float)
        self.radius, self.height, self.level = float(radius), float(height), float(level)
        self.liquid_color, self.glass_color = liquid_color, glass_color
        self.glass_alpha = self.liquid_alpha = 1.0
        self.tint = 0.10
        theta = np.linspace(0, 2 * np.pi, self.SAMPLES, endpoint=False)
        self._cs = np.column_stack([np.cos(theta), np.zeros_like(theta), np.sin(theta)])
        self.back = _BeakerBack(self)
        self.front = _BeakerFront(self)
        stage.add_body(self.back, self.front)

    def color(self) -> str:
        return _value(self.liquid_color)

    def ring(self, y: float, shrink: float = 1.0) -> np.ndarray:
        return self.origin + self._cs * self.radius * shrink + np.array([0.0, y, 0.0])

    def outline(self, top: float, R: np.ndarray) -> tuple[np.ndarray, list[np.ndarray]]:
        rings = [self.stage.project(self.ring(y), R)[0] for y in np.linspace(0, top, 6)]
        lower_bottom, _ = _ring_arcs(rings[0])
        _, upper_top = _ring_arcs(rings[-1])
        right = [r[np.argmax(r[:, 0])] for r in rings[1:-1]]
        left = [r[np.argmin(r[:, 0])] for r in rings[1:-1]][::-1]
        return np.array([*lower_bottom, *right, *upper_top[::-1], *left]), rings

    def surface_y(self) -> float:
        return float(self.origin[1] + self.level)

    def inside(self, u: np.ndarray) -> np.ndarray:
        """Unit coordinates (a, v, b) (a, b in the unit disc, v in 0 … 1) → points in the liquid."""
        u = np.atleast_2d(np.asarray(u, dtype=float))
        y = 0.12 + u[:, 1] * (self.level - 0.3)
        r = self.radius * 0.84
        return self.origin + np.column_stack([u[:, 0] * r, y, u[:, 2] * r])

    def set_attr(self, name: str, value: float, **kwargs) -> Param:
        return Param(self.stage, lambda: getattr(self, name), lambda v: setattr(self, name, v), value, **kwargs)


class _BeakerBack(Body):
    def __init__(self, glass: Beaker) -> None:
        super().__init__()
        self.glass = glass
        g = glass
        self.wall = VMobject(stroke_width=0, fill_color=g.glass_color, fill_opacity=0.05)
        self.floor = VMobject(stroke_color=g.glass_color, stroke_width=2.0, stroke_opacity=0.35, fill_opacity=0)
        self.rim = VMobject(stroke_color=g.glass_color, stroke_width=2.6, stroke_opacity=0.45, fill_opacity=0)
        self.liquid = VMobject(stroke_width=0, fill_color=g.color(), fill_opacity=0.32)
        self.bands = [VMobject(stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0) for _ in range(5)]
        self.surface = VMobject(stroke_color=cfg.WHITE, stroke_width=2.2, stroke_opacity=0.5, fill_color=g.color(),
                                fill_opacity=0.25)
        self.mob = VGroup(self.wall, self.floor, self.rim, self.liquid, *self.bands, self.surface)
        self._shown = None

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        g = self.glass
        self.depth_key = -1e5
        outline, rings = g.outline(g.height, R)
        _poly(self.wall, outline)
        _poly(self.floor, rings[0])
        _, upper = _ring_arcs(rings[-1])
        _poly(self.rim, upper, closed=False)
        color = g.color()
        if color != self._shown:
            self.liquid.set_fill(color)
            self.surface.set_fill(mu.mix(color, cfg.WHITE, 0.25)).set_stroke(mu.mix(color, cfg.WHITE, 0.55))
            for band in self.bands:
                band.set_fill(mu.mix(color, cfg.WHITE, 0.2))
            self._shown = color
        if g.level > 1e-3:
            liquid, lrings = g.outline(g.level, R)
            _poly(self.liquid, liquid)
            _poly(self.surface, lrings[-1])
            left = np.array([r[np.argmin(r[:, 0])] for r in lrings])
            right = np.array([r[np.argmax(r[:, 0])] for r in lrings])
            for band, (lo, hi) in zip(self.bands, zip(np.linspace(0.06, 0.7, 5), np.linspace(0.28, 0.92, 5))):
                _poly(band, np.vstack([left + (right - left) * lo, (left + (right - left) * hi)[::-1]]))
        else:
            for m in (self.liquid, self.surface, *self.bands):
                m.points = np.zeros((0, 3))
        a, la = visibility * g.glass_alpha, visibility * g.liquid_alpha
        self.wall.set_fill(opacity=0.05 * a)
        self.floor.set_stroke(opacity=0.35 * a)
        self.rim.set_stroke(opacity=0.45 * a)
        self.liquid.set_fill(opacity=0.32 * la)
        for band, w in zip(self.bands, (0.03, 0.045, 0.05, 0.04, 0.025)):
            band.set_fill(opacity=w * la)
        self.surface.set_fill(opacity=0.25 * la).set_stroke(opacity=0.5 * la)


class _BeakerFront(Body):
    def __init__(self, glass: Beaker) -> None:
        super().__init__()
        self.glass = glass
        g = glass
        light = mu.mix(g.glass_color, cfg.WHITE, 0.4)
        self.tint = VMobject(stroke_width=0, fill_color=g.color(), fill_opacity=0.1)
        self.meniscus = VMobject(stroke_color=cfg.WHITE, stroke_width=2.6, stroke_opacity=0.7, fill_opacity=0)
        self.left = VMobject(stroke_color=light, stroke_width=3.0, stroke_opacity=0.7, fill_opacity=0)
        self.right = VMobject(stroke_color=light, stroke_width=3.0, stroke_opacity=0.7, fill_opacity=0)
        self.rim = VMobject(stroke_color=light, stroke_width=3.6, stroke_opacity=0.85, fill_opacity=0)
        self.bottom = VMobject(stroke_color=light, stroke_width=3.0, stroke_opacity=0.6, fill_opacity=0)
        self.shine = VMobject(stroke_color=cfg.WHITE, stroke_width=9, stroke_opacity=0.12, fill_opacity=0)
        self.reflections = [VMobject(stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0) for _ in range(2)]
        self.mob = VGroup(self.tint, self.meniscus, self.left, self.right, self.bottom, self.shine,
                          *self.reflections, self.rim)
        self._shown = None

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        g = self.glass
        self.depth_key = 1e5
        _, rings = g.outline(g.height, R)
        right = np.array([r[np.argmax(r[:, 0])] for r in rings])
        left = np.array([r[np.argmin(r[:, 0])] for r in rings])
        _poly(self.left, left, closed=False)
        _poly(self.right, right, closed=False)
        lower_top, _ = _ring_arcs(rings[-1])
        _poly(self.rim, lower_top, closed=False)
        lower_bottom, _ = _ring_arcs(rings[0])
        _poly(self.bottom, lower_bottom, closed=False)
        for band, (lo, hi) in zip(self.reflections, ((0.07, 0.11), (0.86, 0.89))):
            _poly(band, np.vstack([left[1:-1] + (right - left)[1:-1] * lo, (left[1:-1] + (right - left)[1:-1] * hi)[::-1]]))
        shine = left + (right - left) * 0.16
        _poly(self.shine, shine[1:-1], closed=False)
        color = g.color()
        if color != self._shown:
            self.tint.set_fill(color)
            self.meniscus.set_stroke(mu.mix(color, cfg.WHITE, 0.6))
            self._shown = color
        if g.level > 1e-3:
            liquid, lrings = g.outline(g.level, R)
            lower_surface, _ = _ring_arcs(lrings[-1])
            _poly(self.meniscus, lower_surface, closed=False)
            _poly(self.tint, liquid)
        else:
            self.meniscus.points = np.zeros((0, 3))
            self.tint.points = np.zeros((0, 3))
        a = visibility * g.glass_alpha
        for mob, base in ((self.left, 0.7), (self.right, 0.7), (self.rim, 0.85), (self.bottom, 0.6), (self.shine, 0.12)):
            mob.set_stroke(opacity=base * a)
        for band, opacity in zip(self.reflections, (0.11, 0.07)):
            band.set_fill(opacity=opacity * a)
        self.meniscus.set_stroke(opacity=0.7 * visibility * g.liquid_alpha)
        self.tint.set_fill(opacity=g.tint * visibility * g.liquid_alpha)


class LiveDots(Dots):
    """``Dots`` whose colour and alpha are re-read every frame."""

    def __init__(self, points, color_fn: Callable[[], str], alpha_fn: Callable[[], float] | None = None, **kwargs) -> None:
        super().__init__(points, color_fn(), **kwargs)
        self.color_fn, self.alpha_fn = color_fn, alpha_fn
        self._shown_color = None

    def place(self, stage, R, visibility) -> None:
        if self.alpha_fn is not None:
            self.alpha = float(self.alpha_fn())
        super().place(stage, R, visibility)
        c = self.color_fn()
        if c != self._shown_color:
            for base, middle, _ in self.layers:
                base.set_fill(mu.shade(c, 0.55))
                middle.set_fill(c)
            self._shown_color = c


class GlowDots(Body):
    """Glowing points (electrons): a soft halo layer under a bright core, all batched."""

    def __init__(self, points, color: str, *, radius: float = 0.07, alpha=1.0, glow: float = 2.6) -> None:
        super().__init__()
        self.points, self.color, self.radius, self.alpha, self.glow = points, color, float(radius), alpha, glow
        self.template = Circle(radius=1.0, num_components=6).points.copy()
        self.halo = VMobject(stroke_width=0, fill_color=color, fill_opacity=0.22)
        self.core = VMobject(stroke_width=0, fill_color=mu.mix(color, cfg.WHITE, 0.35), fill_opacity=1)
        self.mob = VGroup(self.halo, self.core)

    def _circles(self, centres, radii) -> np.ndarray:
        if len(centres) == 0:
            return np.zeros((0, 3))
        pts = self.template[None, :, :] * radii[:, None, None] + centres[:, None, :]
        pts[:, :, 2] = 0
        return pts.reshape(-1, 3)

    def place(self, stage, R, visibility) -> None:
        pts = np.asarray(_value(self.points), dtype=float).reshape(-1, 3)
        a = float(_value(self.alpha)) * visibility
        if len(pts) == 0 or a <= 0.004:
            self.halo.points = np.zeros((0, 3))
            self.core.points = np.zeros((0, 3))
            self.depth_key = -1e9
            return
        screen, size, depth = stage.project(pts, R)
        self.depth_key = float(depth.mean()) + 0.5
        r = self.radius * size
        self.halo.points = self._circles(screen, r * self.glow)
        self.core.points = self._circles(screen, r)
        self.halo.set_fill(opacity=0.22 * a)
        self.core.set_fill(opacity=a)


def jiggle(homes: np.ndarray, clock: float, amp: float = 0.05, seed: int = 0) -> np.ndarray:
    """A smooth deterministic thermal wobble around fixed homes."""
    n = len(homes)
    rng = np.random.default_rng(seed)
    f = rng.uniform(0.6, 1.6, (n, 3))
    ph = rng.uniform(0, 2 * np.pi, (n, 3))
    return homes + amp * np.sin(f * clock + ph)


def disc_samples(n: int, rng, *, avoid=()) -> np.ndarray:
    """``n`` unit-cylinder coordinates (a, v, b), keeping away from discs ``avoid`` = [(a, b, r), …]."""
    out = []
    while len(out) < n:
        a, b = rng.uniform(-1, 1, 2)
        if a * a + b * b > 1:
            continue
        if any((a - x) ** 2 + (b - z) ** 2 < r * r for x, z, r in avoid):
            continue
        out.append([a, rng.uniform(0.05, 0.95), b])
    return np.array(out)


# ----------------------------------------------------------------------------
# Scenes 01 / 03 / 04 / 06 — zinc in copper sulfate
# ----------------------------------------------------------------------------


def reaction_beaker_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.3, pitch: float = 0.28,
                          ions: int = 22) -> tuple[Stage, SimpleNamespace]:
    """A beaker of copper sulfate with a zinc strip; ``ns.clock`` (0 … 1) runs the time-lapse."""
    B = pm.BEAKER
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=18)
    clock = Knob(0.0)
    base = -1.55
    beaker = Beaker(stage, [0.0, base, 0.0], radius=1.25, height=2.9, level=2.15,
                    liquid_color=lambda: mu.mix(cfg.LIQUID_ZN, cfg.LIQUID_CU, B.blue(clock())))
    surface = base + 2.15
    strip = Block([0.0, base + 0.1 + 1.55, 0.0], (0.72, 3.1, 0.12), cfg.ZINC, edge=mu.shade(cfg.ZINC, 0.5))
    wet = surface - (base + 0.1)
    coat = Block([0.0, base + 0.1 + wet / 2, 0.0], (0.77, wet, 0.17), cfg.COPPER, edge=mu.shade(cfg.COPPER, 0.5))
    coat.presence = 0.0
    coat.bias = 2.0                                     # the coat wraps the strip: draw it over
    rng = np.random.default_rng(cfg.SEED + 3)
    n_speck = 70
    speck = np.column_stack([rng.uniform(-0.38, 0.38, n_speck), rng.uniform(base + 0.15, surface - 0.05, n_speck),
                             rng.choice([-0.09, 0.09], n_speck)])
    specks = Dots(lambda: speck[:int(n_speck * min(1.0, 1.6 * B.coat(clock())))], mu.mix(cfg.COPPER, cfg.WHITE, 0.15),
                  radius=0.045)
    homes = disc_samples(ions, rng, avoid=[(0.0, 0.0, 0.42)])
    cu_pts = beaker.inside(homes)
    cu = Dots(lambda: jiggle(cu_pts, stage.clock, 0.05, 1)[:int(round(ions * B.blue(clock())))], cfg.COPPER_ION,
              radius=0.085)
    zn_homes = beaker.inside(disc_samples(ions, rng, avoid=[(0.0, 0.0, 0.42)]))
    zn = Dots(lambda: jiggle(zn_homes, stage.clock, 0.05, 2)[:int(round(ions * 0.8 * B.coat(clock())))], cfg.ZINC_ION,
              radius=0.075)
    wisps = []
    for k, (x0, z0) in enumerate(((-0.75, 0.2), (0.6, -0.3), (0.15, 0.55))):
        def wisp(k=k, x0=x0, z0=z0):
            s = np.linspace(0, 1, 26)
            ph = 1.6 * stage.clock + 2.3 * k
            return np.column_stack([x0 + 0.16 * np.sin(5 * s + ph) * s, surface + 0.15 + 1.5 * s,
                                    z0 + 0.1 * np.cos(4 * s + ph)])
        wisps.append(Curve(wisp, cfg.HEAT, width=4, opacity=0.6))
    stage.add_body(strip, coat, specks, cu, zn, *wisps)

    def follow(_m, dt):
        c = B.coat(clock())
        coat.presence = 0.92 * min(1.0, 1.3 * c)
        warm = float(np.clip((B.temperature(clock()) - B.t_start) / (B.t_end - B.t_start), 0, 1))
        for w in wisps:
            w.presence = warm * getattr(w, "gate", 1.0)

    stage.add_updater(follow, index=0)
    return stage, SimpleNamespace(clock=clock, beaker=beaker, strip=strip, coat=coat, cu=cu, zn=zn, wisps=wisps,
                                  temp=lambda: B.temperature(clock()), surface=surface, base=base)


# ----------------------------------------------------------------------------
# The Daniell cell
# ----------------------------------------------------------------------------

CELL = SimpleNamespace(base=-2.2, xl=-2.55, xr=2.55, radius=1.15, height=2.5, level=1.85, top=2.0,
                       e_dx=0.2, e_z=-0.1, e_w=0.62, e_d=0.11, e_bottom=-1.95, e_top=0.55,
                       leg=0.75, b_z=0.45, b_low=-1.3, b_top=1.05, gap=(-1.75, -1.15))


def cell_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.12, pitch: float = 0.24,
               run=pm.RUN, bulb_height: float | None = None) -> tuple[Stage, SimpleNamespace]:
    """The Daniell cell. Knobs (``ns``): ``progress`` (reaction extent p), ``current`` (0 … 1),
    ``direction`` (+1 galvanic, −1 driven backwards), ``switch`` (0 open … 1 closed),
    ``lift`` (0 bridge in … 1 out), ``bridge_ions``, ``arrive``, ``e_on``, ``bulb_show``,
    ``bridge_show``, ``imbalance``; the bulb and the bridge are faded only through their
    knobs (the updater sets their presence every frame); ``rate`` is dp/dt at full current while ``running``.

    The wire runs from the top of the zinc electrode (s = 0) to the top of the
    copper electrode (s = 1); electrons move toward larger s when the cell runs
    forward. Every ion count follows ``run`` (``pm.RUN``). A ``bulb_height`` selects
    the rendered glass bulb and sets its height in model units."""
    C = CELL
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=20)
    k = SimpleNamespace(progress=Knob(0.0), current=Knob(0.0), direction=Knob(1.0), switch=Knob(1.0),
                        lift=Knob(0.0), bridge_ions=Knob(1.0), arrive=Knob(1.0), e_on=Knob(1.0),
                        bulb_show=Knob(1.0), bridge_show=Knob(1.0), imbalance=Knob(0.0), flow=Knob(0.0), bflow=Knob(0.0))
    k.rate = 0.0
    k.running = False
    left = Beaker(stage, [C.xl, C.base, 0.0], radius=C.radius, height=C.height, level=C.level,
                  liquid_color=cfg.LIQUID_ZN)
    right = Beaker(stage, [C.xr, C.base, 0.0], radius=C.radius, height=C.height, level=C.level,
                   liquid_color=cfg.LIQUID_CU)
    e_h = C.e_top - C.e_bottom
    zn_x, cu_x = C.xl - C.e_dx, C.xr + C.e_dx
    e_y = (C.e_top + C.e_bottom) / 2
    zinc = Block([zn_x, e_y, C.e_z], (C.e_w, e_h, C.e_d), cfg.ZINC, edge=mu.shade(cfg.ZINC, 0.5))
    copper = Block([cu_x, e_y, C.e_z], (C.e_w, e_h, C.e_d), cfg.COPPER, edge=mu.shade(cfg.COPPER, 0.5))
    wire_path = Path3([[zn_x, C.e_top, C.e_z], [zn_x, C.top, C.e_z], [cu_x, C.top, C.e_z], [cu_x, C.e_top, C.e_z]], 0.35)
    gap_a, gap_b = C.gap
    wire_a = Curve(Path3([[zn_x, C.e_top, C.e_z], [zn_x, C.top, C.e_z], [gap_a, C.top, C.e_z]], 0.35).points,
                   cfg.WIRE, width=7, glow=False)
    wire_b = Curve(Path3([[gap_b, C.top, C.e_z], [cu_x, C.top, C.e_z], [cu_x, C.e_top, C.e_z]], 0.35).points,
                   cfg.WIRE, width=7, glow=False)
    pivot = np.array([gap_a, C.top, C.e_z])
    lever_len = gap_b - gap_a

    def lever_tip():
        ang = (1 - k.switch()) * np.radians(38)
        return pivot + lever_len * np.array([np.cos(ang), np.sin(ang), 0.0])

    lever = Segment(pivot, lever_tip, mu.mix(cfg.WIRE, cfg.WHITE, 0.35), width=7, opacity=1.0)
    contacts = [Ball(pivot, 0.07, cfg.STEEL), Ball([gap_b, C.top, C.e_z], 0.07, cfg.STEEL)]

    # --- loads ---------------------------------------------------------------------------------
    centre = np.array([0.0, C.top, C.e_z])
    if bulb_height is None:
        bulb_base = Block(centre + [0, 0.05, 0], (0.32, 0.3, 0.32), cfg.STEEL)
        bulb_off = Ball(centre + [0, 0.46, 0], 0.34, "#B9C6D2")
        bulb_on = Ball(centre + [0, 0.46, 0], 0.34, cfg.BULB)
        bulb_glow = Halo(bulb_on, cfg.BULB, reach=3.4, peak=0.34)
        bulb_parts = [bulb_base, bulb_off, bulb_on, bulb_glow]
    else:
        def bulb_current():
            return k.current() if k.direction() > 0 else 0.0

        bulb_parts = [CircuitBulb(centre, bulb_current, height=bulb_height)]
    meter = Block(centre, (1.35, 0.9, 0.3), cfg.SUPPLY, edge=cfg.MUTED)
    supply = Block(centre, (1.5, 0.95, 0.5), cfg.SUPPLY, edge=cfg.MUTED)
    for body in (meter, supply):
        body.presence = 0.0

    # --- salt bridge -----------------------------------------------------------------------------
    b_path = Path3([[C.xl + C.leg, C.b_low, C.b_z], [C.xl + C.leg, C.b_top, C.b_z],
                    [C.xr - C.leg, C.b_top, C.b_z], [C.xr - C.leg, C.b_low, C.b_z]], 0.45)
    lift_vec = lambda: np.array([0.0, 2.3 * k.lift(), 0.0])  # noqa: E731
    tube = Curve(lambda: b_path.points + lift_vec(), cfg.BRIDGE, width=30, glow=False, opacity=0.26)
    gel = Curve(lambda: b_path.points + lift_vec(), "#D8CFB4", width=17, glow=False, opacity=0.34)
    plugs = [Ball(lambda e=e: b_path.at(e)[0] + lift_vec(), 0.13, "#EDE6D2") for e in (0.0, 1.0)]
    n_b = 7

    def bridge_points(sign: float, offset: float, dz: float):
        s = np.mod(np.arange(n_b) / n_b + offset + sign * k.bflow(), 1.0)
        s = 0.06 + 0.88 * s
        return b_path.at(s) + lift_vec() + np.array([0.0, 0.0, dz])

    no3_bridge = Dots(lambda: bridge_points(-1.0, 0.0, 0.05), cfg.ANION, radius=0.075)
    k_bridge = Dots(lambda: bridge_points(1.0, 0.5 / n_b, -0.05), cfg.CATION, radius=0.075)

    # --- ions in the solutions ---------------------------------------------------------------------
    rng = np.random.default_rng(cfg.SEED + 7)
    e_a = -C.e_dx / (C.radius * 0.84)
    e_b = C.e_z / (C.radius * 0.84)
    leg_a = C.leg / (C.radius * 0.84)
    leg_b = C.b_z / (C.radius * 0.84)
    avoid_l = [(e_a, e_b, 0.38), (leg_a, leg_b, 0.3)]
    avoid_r = [(-e_a, e_b, 0.38), (-leg_a, leg_b, 0.3)]
    zn_homes = left.inside(disc_samples(run.zn_start + run.events, rng, avoid=avoid_l))
    cu_homes = right.inside(disc_samples(run.cu_start, rng, avoid=avoid_r))
    no3_homes = left.inside(disc_samples(run.n * run.events, rng, avoid=avoid_l))
    k_homes = right.inside(disc_samples(run.n * run.events, rng, avoid=avoid_r))
    mouth_l = b_path.at(0.0)[0]
    mouth_r = b_path.at(1.0)[0]
    ys = np.linspace(-1.55, -0.65, run.events)

    def zn_face(j):
        return np.array([zn_x + C.e_w / 2 * run.zn_thickness(k.progress()) + 0.05, ys[j], C.e_z + 0.08])

    def cu_face(j):
        return np.array([cu_x - C.e_w / 2 * run.cu_thickness(k.progress()) - 0.05, ys[::-1][j], C.e_z + 0.08])

    def zinc_ions():
        p = k.progress()
        pts = list(jiggle(zn_homes[:run.zn_start], stage.clock, 0.05, 3))
        live = jiggle(zn_homes[run.zn_start:], stage.clock, 0.05, 4)
        for j in range(run.events):
            a, _ = run.event_window(j)
            if p <= a:
                continue
            u = ease_in_out(run.phase(j, p))
            pts.append(zn_face(j) + (live[j] - zn_face(j)) * u)
        return np.array(pts)

    def copper_ions():
        p = k.progress()
        live = jiggle(cu_homes, stage.clock, 0.05, 5)
        pts = []
        for j in range(run.cu_start):
            if j >= run.events:
                pts.append(live[j])
                continue
            a, b = run.event_window(j)
            if p >= b:
                continue
            u = ease_in_out(run.phase(j, p))
            pts.append(live[j] + (cu_face(j) - live[j]) * u)
        return np.array(pts)

    def arrivals(homes, mouth, seed):
        p = k.progress()
        live = jiggle(homes, stage.clock, 0.05, seed)
        pts = []
        for j in range(run.events):
            a, _ = run.event_window(j)
            if p <= a:
                continue
            u = ease_in_out(run.phase(j, p))
            for i in range(run.n):
                h = live[j * run.n + i]
                pts.append(mouth + (h - mouth) * u)
        return np.array(pts) if pts else np.zeros((0, 3))

    def split(fn, front: bool):
        def pick():
            pts = fn()
            if len(pts) == 0:
                return pts
            return pts[(pts[:, 2] > C.e_z) == front]
        return pick

    # Ions behind the electrode plane are a separate body, so the plate hides them.
    zn_ions = Dots(split(zinc_ions, True), cfg.ZINC_ION, radius=0.085)
    cu_ions = Dots(split(copper_ions, True), cfg.COPPER_ION, radius=0.085)
    zn_back = Dots(split(zinc_ions, False), cfg.ZINC_ION, radius=0.085)
    cu_back = Dots(split(copper_ions, False), cfg.COPPER_ION, radius=0.085)
    zn_back.bias = cu_back.bias = -3.0
    zn_ions.bias = cu_ions.bias = 3.0
    no3_in = Dots(lambda: arrivals(no3_homes, mouth_l, 6), cfg.ANION, radius=0.075)
    k_in = Dots(lambda: arrivals(k_homes, mouth_r, 7), cfg.CATION, radius=0.075)

    # --- electrons in the wire ------------------------------------------------------------------------
    n_e = 18
    electrons = GlowDots(lambda: wire_path.at(np.mod(np.arange(n_e) / n_e + k.flow(), 1.0)), cfg.ELECTRON,
                         radius=0.075, alpha=lambda: min(1.0, 2.5 * k.current()) * k.e_on())

    # --- charge marks for the no-bridge experiment ---------------------------------------------------
    plus = [Tag(charge_mark("+", 40), left.inside(np.array([[0.2 + 0.25 * i, 0.25 + 0.2 * (i % 2), -0.5]]))[0])
            for i in range(3)]
    minus = [Tag(charge_mark("-", 40), right.inside(np.array([[-0.65 + 0.25 * i, 0.25 + 0.2 * (i % 2), -0.5]]))[0])
             for i in range(3)]
    for tag in (*plus, *minus):
        tag.presence = 0.0

    stage.add_body(zinc, copper, wire_a, wire_b, lever, *contacts, *bulb_parts, meter,
                   supply, tube, gel, *plugs, no3_bridge, k_bridge, zn_back, cu_back, zn_ions, cu_ions, no3_in, k_in, electrons)
    stage.add_overlay(*plus, *minus)

    def follow(_m, dt):
        cur, d = k.current(), k.direction()
        k.flow.value += 0.11 * cur * d * dt
        bridge_in = 1.0 - k.lift()
        k.bflow.value += 0.05 * cur * d * dt * bridge_in
        if ns.running:                     # read from ``ns``: scenes set ns.rate / ns.running
            k.progress.value = float(np.clip(k.progress() + ns.rate * cur * d * dt, 0.0, 1.0))
        p = k.progress()
        zinc.half = np.array([C.e_w / 2 * run.zn_thickness(p), e_h / 2, C.e_d / 2 * run.zn_thickness(p)])
        copper.half = np.array([C.e_w / 2 * run.cu_thickness(p), e_h / 2, C.e_d / 2 * run.cu_thickness(p)])
        show = k.bulb_show()
        glow = cur if d > 0 else 0.0
        if bulb_height is None:
            bulb_base.presence = show
            bulb_off.presence = show * (1 - glow)
            bulb_on.presence = show * glow
            bulb_glow.presence = show * glow
        else:
            bulb_parts[0].presence = show
        for body in (tube, gel, *plugs):
            body.presence = max(0.0, 1.0 - 0.75 * k.lift()) * k.bridge_show()
        no3_bridge.alpha = k_bridge.alpha = k.bridge_ions() * bridge_in * k.bridge_show()
        no3_in.alpha = k_in.alpha = k.arrive()
        zn_back.presence, cu_back.presence = zn_ions.presence, cu_ions.presence
        for tag in (*plus, *minus):
            tag.presence = k.imbalance()

    stage.add_updater(follow, index=0)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns = SimpleNamespace(**vars(k), left=left, right=right, zinc=zinc, copper=copper, wire_path=wire_path,
                         wire=[wire_a, wire_b], lever=lever, contacts=contacts,
                         bulb=bulb_parts, meter=meter, supply=supply,
                         bridge=[tube, gel, *plugs], bridge_path=b_path, bridge_dots=[no3_bridge, k_bridge],
                         zn_ions=zn_ions, cu_ions=cu_ions, ion_backs=[zn_back, cu_back], arrivals=[no3_in, k_in], electrons=electrons,
                         plus=plus, minus=minus, label=label, centre=centre, zn_x=zn_x, cu_x=cu_x, run=run,
                         zinc_ions=zinc_ions, copper_ions=copper_ions, e_count=n_e,
                         zn_top=np.array([zn_x, C.e_top, C.e_z]), cu_top=np.array([cu_x, C.e_top, C.e_z]))
    ns.stage = stage
    return stage, ns


def ease_in_out(u: float) -> float:
    return pm.ease(u)


def hide_parts(ns: SimpleNamespace, *names: str) -> None:
    """Set the presence of named cell parts (lists or bodies) to zero before ``show``."""
    for name in names:
        part = getattr(ns, name)
        for body in (part if isinstance(part, (list, tuple)) else [part]):
            body.presence = 0.0


def part_fade(stage: Stage, part, value: float, **kwargs) -> list[Param]:
    bodies = part if isinstance(part, (list, tuple)) else [part]
    return [stage.fade(b, value, **kwargs) for b in bodies]


# ----------------------------------------------------------------------------
# Scene 02 — two atoms trade two electrons
# ----------------------------------------------------------------------------


def _bezier(a, c, b, u: float) -> np.ndarray:
    return (1 - u) ** 2 * a + 2 * (1 - u) * u * c + u ** 2 * b


def swap_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.15, pitch: float = 0.18,
               apart: float = 2.4) -> tuple[Stage, SimpleNamespace]:
    """A zinc atom and a copper(II) ion, drawn at their real radii (``pm.SWAP``).

    Knobs: ``give`` (0 … 1) carries the two electrons from zinc to copper,
    ``shrink`` turns Zn (134 pm) into Zn²⁺ (74 pm), ``become`` turns Cu²⁺
    (73 pm) into Cu (128 pm)."""
    S = pm.SWAP
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=16)
    give, shrink, become = Knob(0.0), Knob(0.0), Knob(0.0)
    zp, cp = np.array([-apart, 0.0, 0.0]), np.array([apart, 0.0, 0.0])
    zn = Ball(zp, S.zn_atom, cfg.ZINC)
    zn_halo = Halo(zn, cfg.ZINC, reach=1.9, peak=0.1)
    cu_ion = Ball(cp, S.cu_ion, cfg.COPPER_ION)
    cu_halo = Halo(cu_ion, cfg.COPPER_ION, reach=2.4, peak=0.2)
    cu_atom = Ball(cp, S.cu_ion, cfg.COPPER)
    cu_atom.presence = 0.0
    angles = (np.radians(48), np.radians(-20))

    def start(j: int) -> np.ndarray:
        r = zn.radius + 0.16
        a = angles[j]
        wobble = 0.06 * np.sin(1.7 * stage.clock + 1.9 * j)
        return zp + r * np.array([np.cos(a), np.sin(a) + wobble, 0.35])

    def end(j: int) -> np.ndarray:
        r = cu_atom.radius + 0.16
        a = np.pi - angles[j]
        return cp + r * np.array([np.cos(a), np.sin(a), 0.35])

    def electron(j: int) -> np.ndarray:
        u = pm.ease(give())
        a, b = start(j), end(j)
        ctrl = (a + b) / 2 + np.array([0.0, 1.7 - 0.5 * j, 0.4])
        return _bezier(a, ctrl, b, u)

    electrons = [Ball(lambda j=j: electron(j), 0.13, cfg.ELECTRON) for j in range(S.electrons)]
    halos = [Halo(e, cfg.ELECTRON, reach=3.0, peak=0.3) for e in electrons]
    for e in electrons:
        e.bias = 5.0
    stage.add_body(zn_halo, zn, cu_halo, cu_ion, cu_atom, *halos, *electrons)

    def follow(_m, dt):
        zn.radius = S.zn_atom + (S.zn_ion - S.zn_atom) * pm.ease(shrink())
        b = pm.ease(become())
        cu_atom.radius = S.cu_ion + (S.cu_atom - S.cu_ion) * b
        cu_atom.presence = b
        cu_ion.presence = 1 - b
        cu_halo.presence = 1 - b
        zn_halo.presence = 0.4 + 0.6 * pm.ease(shrink())

    stage.add_updater(follow, index=0)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    return stage, SimpleNamespace(give=give, shrink=shrink, become=become, zn=zn, cu_ion=cu_ion, cu_atom=cu_atom,
                                  electrons=electrons, halos=halos, zp=zp, cp=cp, label=label, electron=electron)


# ----------------------------------------------------------------------------
# Scenes 03 / 07 — the metal | solution interface (schematic)
# ----------------------------------------------------------------------------


def interface_stage(metal: str = "Zn", mode: str = "anode", at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.5,
                    pitch: float = 0.22, waters: int = 34) -> tuple[Stage, SimpleNamespace]:
    """A schematic crystal (metal at x < 0) meeting its solution.

    ``mode``: "anode" — a surface atom leaves as a hydrated ion and its two
    electrons stay in the metal (``pm.Departure``); "cathode" — a hydrated
    Cu²⁺ arrives, sheds its water, takes two electrons from the metal and
    joins the surface (``pm.Arrival``); "direct" — both on one zinc surface,
    the electrons hopping straight from the leaving zinc to the arriving copper
    ion. ``ns.u`` (0 … 1) is the event clock."""
    I, D, A = pm.INTERFACE, pm.Departure(), pm.Arrival()
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=16)
    u = Knob(0.0)
    color = cfg.ZINC if metal == "Zn" else cfg.COPPER
    r_atom = I.radius(metal, False)
    sites = I.sites()
    leaving = mode in ("anode", "direct")
    arriving = mode in ("cathode", "direct")
    skip = int(np.argmin(np.linalg.norm(sites - np.asarray(D.site), axis=1))) if leaving else -1
    lattice = [Ball(s, r_atom, color, layers=16) for i, s in enumerate(sites) if i != skip]
    bodies: list[Body] = list(lattice)
    rng = np.random.default_rng(cfg.SEED + 11)
    oct_dirs = I.octahedron()
    ns = SimpleNamespace(u=u, lattice=lattice, mode=mode, metal=metal)

    def scattered(centre, count, lo=1.0, hi=1.6):
        dirs = rng.normal(0, 1, (count, 3))
        dirs[:, 0] = np.abs(dirs[:, 0]) + 0.4          # outward, into the solution
        dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
        return np.asarray(centre) + dirs * rng.uniform(lo, hi, (count, 1))

    def water_bodies(bound_centre, weight, free_o):
        """Six waters: oxygens + hydrogens interpolated free → bound with ``weight()``."""
        out = []
        for i, d in enumerate(oct_dirs):
            free = free_o[i]
            spin = rng.normal(0, 1, 3)
            spin /= np.linalg.norm(spin)

            def parts(i=i, d=d, free=free, spin=spin):
                o_b, h1_b, h2_b = I.water(bound_centre(), d)
                w = weight()
                o = free + (o_b - free) * w
                h1 = o + ((h1_b - o_b) * w + I.oh * spin * (1 - w))
                side = np.cross(spin, [0.0, 0.0, 1.0])
                side = side / (np.linalg.norm(side) + 1e-9)
                h2 = o + ((h2_b - o_b) * w + I.oh * (0.3 * spin + 0.95 * side) * (1 - w))
                return o, h1, h2

            ob = Ball(lambda p=parts: p()[0], 0.105, cfg.WATER_O, layers=12)
            hb1 = Ball(lambda p=parts: p()[1], 0.06, cfg.WATER_H, layers=10)
            hb2 = Ball(lambda p=parts: p()[2], 0.06, cfg.WATER_H, layers=10)
            out += [ob, hb1, hb2]
        return out

    if leaving:
        r_ion = I.radius(metal, True)
        ion = Ball(lambda: D.ion(u()), r_atom, color)
        glow = Halo(ion, cfg.ZINC_ION if metal == "Zn" else cfg.COPPER_ION, reach=2.4, peak=0.22)
        shell = water_bodies(lambda: D.ion(u()), lambda: D.gather(u()), scattered(D.out, 6))
        bodies += [glow, ion, *shell]
        ns.ion, ns.ion_glow, ns.shell = ion, glow, shell
        ns.r_ion, ns.r_atom = r_ion, r_atom
    if arriving:
        cu_r_ion, cu_r_atom = I.radius("Cu", True), I.radius("Cu", False)
        cu_ion = Ball(lambda: A.ion(u()), cu_r_ion, cfg.COPPER_ION)
        cu_atom = Ball(lambda: A.ion(u()), cu_r_ion, cfg.COPPER)
        cu_atom.presence = 0.0
        cu_glow = Halo(cu_ion, cfg.COPPER_ION, reach=2.4, peak=0.22)
        free = scattered(np.asarray(A.site) + [0.6, 0.0, 0.0], 6, 1.2, 1.8)
        cu_shell = water_bodies(lambda: A.ion(u()), lambda: 1 - A.shed(u()), free)
        bodies += [cu_glow, cu_ion, cu_atom, *cu_shell]
        ns.cu_ion, ns.cu_atom, ns.cu_glow, ns.cu_shell = cu_ion, cu_atom, cu_glow, cu_shell
        ns.cu_r_ion, ns.cu_r_atom = cu_r_ion, cu_r_atom

    hop = np.array([0.12, (D.site[1] + A.site[1]) / 2, 0.3])

    def electron(j: int) -> np.ndarray:
        t = u()
        if mode == "anode":
            return D.electron(j, t)
        if mode == "cathode":
            return A.electron(j, t)
        a = np.asarray(D.site) + np.array([0.12, 0.18 if j == 0 else -0.18, 0.12])
        b = np.asarray(A.site) + np.array([-0.05, 0.16 if j == 0 else -0.16, 0.12])
        h = hop + np.array([0.0, 0.14 * (1 - 2 * j), 0.0])
        if t < 0.45:
            return a + (h - a) * pm.ease((t - 0.05) / 0.3)
        return h + (b - h) * pm.ease((t - 0.45) / 0.3)

    def electron_alpha() -> float:
        t = u()
        if mode == "cathode":
            return float(np.clip((t - 0.38) / 0.07, 0, 1) * np.clip((0.86 - t) / 0.1, 0, 1))
        if mode == "direct":
            return float(np.clip((0.86 - t) / 0.1, 0, 1))
        return 1.0

    electrons = GlowDots(lambda: np.array([electron(0), electron(1)]), cfg.ELECTRON, radius=0.075,
                         alpha=electron_alpha, glow=3.0)
    electrons.bias = 60.0
    bath = rng.uniform([0.55, -1.75, -0.9], [2.7, 1.75, 0.9], (waters, 3))
    solvent = Dots(lambda: jiggle(bath, stage.clock, 0.06, 9), cfg.WATER_O, radius=0.055, alpha=0.35)
    boundary = Face([[0.02, -1.9, -1.0], [0.02, 1.9, -1.0], [0.02, 1.9, 1.0], [0.02, -1.9, 1.0]], cfg.GLASS,
                    opacity=0.04, edge_opacity=0.25)
    stage.add_body(boundary, solvent, *bodies, electrons)
    ns.electrons, ns.solvent, ns.boundary = electrons, solvent, boundary
    ns.electron = electron

    def follow(_m, dt):
        t = u()
        if leaving:
            ion.radius = r_atom + (ns.r_ion - r_atom) * D.shrink(t)
            glow.presence = D.shrink(t)
        if arriving:
            b = A.become(t)
            cu_ion.presence = 1 - b
            cu_glow.presence = 1 - b
            cu_atom.presence = b
            cu_atom.radius = cu_r_ion + (cu_r_atom - cu_r_ion) * b

    stage.add_updater(follow, index=0)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns.label = label
    ns.stage = stage
    return stage, ns


# ----------------------------------------------------------------------------
# Scene 11 / 16 — the ladder of electrode potentials
# ----------------------------------------------------------------------------


class PotentialLadder(VGroup):
    """A vertical E° axis with one bar per electrode; ``y_of(E)`` is linear in volts."""

    def __init__(self, entries: Sequence[tuple[str, str, float, str]], *, lo: float, hi: float, height: float = 5.6,
                 at=ORIGIN, bar: float = 2.4, show_values: bool = True) -> None:
        super().__init__()
        self.lo, self.hi, self.h = lo, hi, height
        self.origin = np.asarray(at, dtype=float)
        axis = Arrow(self.point(lo) + DOWN * 0.15, self.point(hi) + UP * 0.35, buff=0, stroke_width=4,
                     color=cfg.MUTED, max_tip_length_to_length_ratio=0.05)
        name = eq(r"E^\circ\,/\,\mathrm{V}", cfg.FONT["label"], cfg.VOLTAGE).next_to(axis.get_end(), UP, buff=0.1)
        zero = DashedLine(self.point(0) + LEFT * 0.25, self.point(0) + RIGHT * (bar + 0.3), color=cfg.MUTED,
                          stroke_width=2, dash_length=0.1).set_opacity(0.6)
        zero_t = txt("0", cfg.FONT["tiny"], cfg.MUTED).next_to(self.point(0), LEFT, buff=0.35)
        self.add(axis, name, zero, zero_t)
        self.axis, self.name = axis, name
        self.bars: dict[str, VGroup] = {}
        for key, couple, value, color in entries:
            y = self.point(value)
            line = Line(y + RIGHT * 0.2, y + RIGHT * (0.2 + bar), stroke_color=color, stroke_width=10)
            glow = line.copy().set_stroke(color, width=26, opacity=0.18)
            decorative(glow)
            label = eq(couple, cfg.FONT["small"], color).next_to(line, RIGHT, buff=0.25)
            row = VGroup(glow, line, label)
            if show_values:
                val = txt(rd.signed(value, 2) + " V", cfg.FONT["small"], cfg.WHITE).next_to(y, LEFT, buff=0.35)
                row.add(val)
                row.value = val
            row.line, row.label, row.e = line, label, value
            self.bars[key] = row

    def point(self, value: float) -> np.ndarray:
        f = (value - self.lo) / (self.hi - self.lo)
        return self.origin + np.array([0.0, -self.h / 2 + f * self.h, 0.0])

    def y_of(self, value: float) -> float:
        return float(self.point(value)[1])

    def gap(self, top: str, bottom: str, color: str = cfg.VOLTAGE, x: float = 1.4) -> VGroup:
        a, b = self.bars[top].line, self.bars[bottom].line
        xa = a.get_start()[0] + x
        arrow = DoubleArrow([xa, b.get_center()[1] + 0.08, 0], [xa, a.get_center()[1] - 0.08, 0], buff=0,
                            stroke_width=6, color=color, tip_length=0.24)
        diff = self.bars[top].e - self.bars[bottom].e
        label = txt(rd.volts(diff), cfg.FONT["section"], color).next_to(arrow, RIGHT, buff=0.25)
        group = VGroup(arrow, label)
        group.arrow, group.label, group.diff = arrow, label, diff
        return group


# ----------------------------------------------------------------------------
# Scene 12 / 13 — the Gibbs-energy slope
# ----------------------------------------------------------------------------


class GibbsSlope(VGroup):
    """Reactants on a high shelf, products ``|ΔG|`` lower (``unit`` screen units per kJ).

    A conceptual picture of the whole reaction, not an electron's path: the
    curve is a smooth step, the dashed shelf halfway marks one mole of
    electrons' share (F·E). ``ball_at(x)`` puts the marker on the curve."""

    def __init__(self, dg: float = pm.DANIELL.dg, *, at=ORIGIN, width: float = 8.0, unit: float = 0.0185,
                 color: str = cfg.GIBBS, steps: int = 2) -> None:
        super().__init__()
        self.dg, self.unit, self.span, self.steps = dg, unit, width, steps
        self.origin = np.asarray(at, dtype=float)
        self.drop = abs(dg) * unit
        xs = np.linspace(0, 1, 160)
        pts = [self.point(x) for x in xs]
        core = VMobject(stroke_color=color, stroke_width=7, fill_opacity=0).set_points_smoothly(pts)
        glow = core.copy().set_stroke(color, width=22, opacity=0.15)
        decorative(glow)
        ground = VMobject(stroke_width=0, fill_color=color, fill_opacity=0.08)
        ground.set_points_as_corners([*pts, self.point(1) + DOWN * 0.6, self.point(0) + DOWN * (0.6 + self.drop),
                                      pts[0]])
        self.add(ground, glow, core)
        self.core = core
        self.shelves = VGroup()
        for i in range(1, steps):
            y = self.point(0)[1] - self.drop * i / steps
            self.shelves.add(DashedLine([self.point(0)[0], y, 0], [self.point(1)[0], y, 0], color=cfg.MUTED,
                                        stroke_width=2.4, dash_length=0.12).set_opacity(0.7))

    def level(self, x: float) -> float:
        """Shelf profile: a smooth step from 0 (x = 0) down to −drop (x = 1)."""
        s = float(np.clip((x - 0.22) / 0.56, 0, 1))
        return -self.drop * (s * s * (3 - 2 * s))

    def point(self, x: float) -> np.ndarray:
        return self.origin + np.array([(x - 0.5) * self.span, self.drop / 2 + self.level(x), 0.0])

    def ball_at(self, x: float, radius: float = 0.24) -> np.ndarray:
        return self.point(x) + UP * radius

    def brace_drop(self, color: str = cfg.GIBBS, x_off: float = 0.45) -> VGroup:
        top, bottom = self.point(0)[1], self.point(1)[1]
        xr = self.point(1)[0] + x_off
        arrow = Arrow([xr, top, 0], [xr, bottom, 0], buff=0, stroke_width=6, color=color,
                      max_tip_length_to_length_ratio=0.1)
        return arrow


def energy_bar(value: float, unit: float, color: str, *, width: float = 0.8, label: str | None = None) -> VGroup:
    """A static vertical bar of ``value × unit`` height, bottom at the origin."""
    h = max(abs(value) * unit, 0.02)
    rect = Rectangle(width=width, height=h, stroke_color=mu.shade(color, 0.6), stroke_width=2, fill_color=color,
                     fill_opacity=0.9).move_to([0, h / 2, 0])
    glow = Rectangle(width=width + 0.22, height=h + 0.22, stroke_width=0, fill_color=color, fill_opacity=0.12).move_to(rect)
    decorative(glow)
    group = VGroup(glow, rect)
    if label:
        tag = txt(label, cfg.FONT["small"], color).next_to(rect, UP, buff=0.15)
        group.add(tag)
        group.tag = tag
    group.rect = rect
    return group


# ----------------------------------------------------------------------------
# Scene 08 — current against time without a bridge
# ----------------------------------------------------------------------------


class CurrentPlot(VGroup):
    """I(t)/I₀ = e^(−t/τ) traced live up to ``clock()`` (``pm.NO_BRIDGE``, slowed, illustrative)."""

    def __init__(self, clock: Callable[[], float], *, at=ORIGIN, t_max: float = 5.0, x_length: float = 5.4,
                 y_length: float = 3.0) -> None:
        super().__init__()
        N = pm.NO_BRIDGE
        self.axes = plot_axes((0, t_max, 1), (0, 1.15, 0.5), x_length=x_length, y_length=y_length, at=at,
                              x_label=r"t", y_label=r"I", y_color=cfg.ELECTRON)
        self.clock, self.t_max = clock, t_max
        trace = VMobject(stroke_color=cfg.ELECTRON, stroke_width=6, fill_opacity=0)
        dot = Dot(radius=0.09, color=cfg.ELECTRON)

        def redraw(m):
            t = float(np.clip(self.clock(), 0, t_max))
            ts = np.linspace(0, max(t, 1e-3), 80)
            pts = [self.axes.c2p(x, N.current(x)) for x in ts]
            m.set_points_smoothly(pts) if len(pts) > 2 else None
            dot.move_to(pts[-1])

        trace.add_updater(redraw)
        redraw(trace)
        self.add(self.axes, trace, dot)
        self.trace, self.dot = trace, dot


# ----------------------------------------------------------------------------
# Scene 07 — two scales
# ----------------------------------------------------------------------------


class Scale(VGroup):
    """A digital scale holding an electrode bar; the bar's height and the display follow ``change()`` (grams)."""

    def __init__(self, change: Callable[[], float], color: str, name: str, *, at=ORIGIN, bar_h: float = 2.2,
                 per_gram: float = 0.06) -> None:
        super().__init__()
        self.change = change
        body = RoundedRectangle(width=2.6, height=0.62, corner_radius=0.12, stroke_color=cfg.MUTED, stroke_width=3,
                                fill_color=cfg.PANEL_2, fill_opacity=1)
        pan = RoundedRectangle(width=2.2, height=0.14, corner_radius=0.06, stroke_width=0, fill_color=cfg.STEEL,
                               fill_opacity=1).next_to(body, UP, buff=0.04)
        self.add(body, pan)
        self.move_to(at)
        bottom = pan.get_top()[1]
        x = pan.get_center()[0]
        bar = Rectangle(width=0.62, height=bar_h, stroke_color=mu.shade(color, 0.5), stroke_width=2, fill_color=color,
                        fill_opacity=1)
        shine = Rectangle(width=0.12, height=bar_h * 0.9, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.18)
        number = txt("+0.0 g", cfg.FONT["body"], cfg.WHITE)
        name_t = txt(name, cfg.FONT["small"], color).next_to(body, DOWN, buff=0.25)

        def fit(_m=None):
            h = max(bar_h + per_gram * self.change(), 0.1)
            bar.stretch_to_fit_height(h).move_to([x, bottom + h / 2, 0])
            shine.stretch_to_fit_height(h * 0.9).move_to([x - 0.17, bottom + h / 2, 0])
            value = self.change()
            new = txt(rd.signed(value, 1) + " g", cfg.FONT["body"], cfg.WHITE if abs(value) < 0.05 else color)
            new.move_to(body)
            number.become(new)

        fit()
        bar.add_updater(fit)
        self.add(bar, shine, number, name_t)
        self.bar, self.number, self.body, self.name_t = bar, number, body, name_t


# ----------------------------------------------------------------------------
# Scene 10 — drift panels
# ----------------------------------------------------------------------------


class DriftPanel(VGroup):
    """A box of walkers from a ``pm.Drift`` model at time ``clock()`` (positives and negatives coloured)."""

    def __init__(self, model: pm.Drift, clock: Callable[[], float], *, at=ORIGIN, scale: float = 1.0,
                 pos_color: str = cfg.CATION, neg_color: str = cfg.ELECTRON, lattice: bool = False,
                 trail: int = 0) -> None:
        super().__init__()
        self.model, self.clock, self.k = model, clock, scale
        w, h = model.width * scale, model.height * scale
        frame = RoundedRectangle(width=w + 0.4, height=h + 0.4, corner_radius=0.18, stroke_color=cfg.MUTED,
                                 stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.75).move_to(at)
        self.add(frame)
        self.frame = frame
        self.corner = frame.get_center() + np.array([-w / 2, -h / 2, 0])
        if lattice:
            cores = VGroup(*[Circle(radius=0.13 * scale, stroke_width=0, fill_color=cfg.ZINC, fill_opacity=0.35).move_to(
                self.corner + np.array([x, y, 0]) * scale)
                for x in np.arange(0.35, model.width, 0.7) for y in np.arange(0.3, model.height, 0.65)])
            decorative(cores)
            self.add(cores)
        signs = model.signs()
        self.pos = VGroup(*[bead(ORIGIN, pos_color, 0.1 * scale) for s in signs if s > 0])
        self.neg = VGroup(*[bead(ORIGIN, neg_color, 0.085 * scale, glow=0.5 if neg_color == cfg.ELECTRON else 0) for s in signs if s < 0])
        self.add(self.pos, self.neg)
        self.trail_n = trail
        self.trail = VMobject(stroke_color=cfg.ELECTRON, stroke_width=3, stroke_opacity=0.65, fill_opacity=0)
        if trail:
            self.add(self.trail)
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def screen(self, xy: np.ndarray) -> np.ndarray:
        return self.corner + np.column_stack([xy, np.zeros(len(xy))]) * self.k

    def refresh(self) -> None:
        t = float(self.clock())
        p = self.screen(self.model.at(t))
        signs = self.model.signs()
        for dot, q in zip(self.pos, p[signs > 0]):
            dot.move_to(q)
        for dot, q in zip(self.neg, p[signs < 0]):
            dot.move_to(q)
        if self.trail_n:
            ts = np.linspace(max(0.0, t - 2.5), t, self.trail_n)
            raw = np.array([self.model.unwrapped(x)[0] for x in ts])
            shift = raw[-1] - self.model.at(t)[0]
            local = raw - shift
            inside = (local[:, 0] >= 0) & (local[:, 0] <= self.model.width)
            first = len(local) - int(np.argmin(inside[::-1])) if not inside.all() else 0   # last run inside the box
            pts = self.screen(local[first:])
            self.trail.set_points_as_corners(pts) if len(pts) > 1 else self.trail.clear_points()


# ----------------------------------------------------------------------------
# Scene 14 — four applications, one at a time (2D minis, illustrative)
# ----------------------------------------------------------------------------


def _bath(at, width: float = 4.6, height: float = 2.8, color: str = cfg.LIQUID_CU) -> VGroup:
    glass = VGroup(Line([-width / 2, height / 2, 0], [-width / 2, -height / 2, 0]),
                   Line([-width / 2, -height / 2, 0], [width / 2, -height / 2, 0]),
                   Line([width / 2, -height / 2, 0], [width / 2, height / 2, 0])).set_stroke(cfg.GLASS, 4, 0.85)
    liquid = Rectangle(width=width - 0.1, height=height * 0.78, stroke_width=0, fill_color=color, fill_opacity=0.3)
    liquid.align_to(glass, DOWN).shift(UP * 0.05)
    group = VGroup(liquid, glass).move_to(at)
    group.liquid, group.glass = liquid, glass
    return group


def battery_symbol(at, flip: bool = False) -> VGroup:
    long = Line(UP * 0.36, DOWN * 0.36, stroke_width=6, color=cfg.WHITE)
    short = Line(UP * 0.2, DOWN * 0.2, stroke_width=10, color=cfg.WHITE).shift(RIGHT * 0.22)
    cell = VGroup(long, short)
    plus = charge_mark("+", 34).next_to(long, UP, buff=0.12)
    minus = charge_mark("-", 34).next_to(short, UP, buff=0.12)
    group = VGroup(cell, plus, minus).move_to(at)
    if flip:
        group.rotate(PI)
        plus.rotate(PI)
        minus.rotate(PI)
    group.plus, group.minus = plus, minus
    return group


def key_shape(at, size: float = 1.0) -> VMobject:
    """A house key: a round bow, a shaft and two teeth."""
    bow = Circle(radius=0.42, num_components=24)
    pts = list(bow.points)
    key = VMobject(stroke_color=cfg.STEEL, stroke_width=4, fill_color=cfg.STEEL, fill_opacity=1)
    key.set_points_as_corners([[-0.15, -0.5, 0], [0.15, -0.5, 0], [0.15, -1.6, 0], [0.42, -1.6, 0], [0.42, -1.85, 0],
                               [0.15, -1.85, 0], [0.15, -2.05, 0], [0.36, -2.05, 0], [0.36, -2.3, 0], [-0.15, -2.3, 0],
                               [-0.15, -0.5, 0]])
    bow_m = VMobject(stroke_color=cfg.STEEL, stroke_width=4, fill_color=cfg.STEEL, fill_opacity=1).set_points(np.array(pts))
    hole = Circle(radius=0.14, stroke_width=0, fill_color=cfg.BG, fill_opacity=1)
    group = VGroup(bow_m, key, hole).scale(size).move_to(at)
    return group


class PlatingMini(VGroup):
    """Copper plating a key: anode copper bar (left), key as cathode (right); ``coat()`` 0 … 1."""

    def __init__(self, coat: Callable[[], float], clock: Callable[[], float], at=ORIGIN) -> None:
        super().__init__()
        bath = _bath(at)
        anode = Rectangle(width=0.4, height=2.5, stroke_color=mu.shade(cfg.COPPER, 0.5), fill_color=cfg.COPPER,
                          fill_opacity=1).move_to(bath.get_center() + LEFT * 1.5 + UP * 0.35)
        key = key_shape(bath.get_center() + RIGHT * 1.35 + UP * 0.55, 0.8)
        layer = key.copy().set_fill(opacity=0).set_stroke(cfg.COPPER, width=0.1)
        top = bath.get_top()[1] + 0.9
        wire_l = VMobject(stroke_color=cfg.WIRE, stroke_width=5).set_points_as_corners(
            [anode.get_top(), [anode.get_x(), top, 0], [bath.get_x() - 0.4, top, 0]])
        wire_r = VMobject(stroke_color=cfg.WIRE, stroke_width=5).set_points_as_corners(
            [[bath.get_x() + 0.4, top, 0], [key.get_x(), top, 0], key.get_top()])
        batt = battery_symbol([bath.get_x(), top, 0], flip=False)
        rng = np.random.default_rng(cfg.SEED + 41)
        lanes = rng.uniform(-0.9, 0.6, 8)
        offs = rng.uniform(0, 1, 8)
        ions = VGroup(*[bead(ORIGIN, cfg.COPPER_ION, 0.09) for _ in lanes])
        a_x, k_x = anode.get_right()[0] + 0.1, key.get_left()[0] - 0.05

        def move(m):
            t = clock()
            for dot, y, o in zip(m, lanes, offs):
                f = (o + 0.35 * t) % 1.0
                dot.move_to([a_x + (k_x - a_x) * f, bath.get_y() + y, 0])

        ions.add_updater(move)
        move(ions)
        layer.add_updater(lambda m: m.set_stroke(cfg.COPPER, width=1 + 9 * coat(), opacity=min(1.0, 2 * coat())))
        self.add(bath, wire_l, wire_r, batt, anode, key, layer, ions)
        self.key, self.layer, self.ions, self.anode, self.bath, self.batt = key, layer, ions, anode, bath, batt


class RefiningMini(VGroup):
    """Impure copper anode shrinks, pure copper cathode grows, mud falls; ``progress()`` 0 … 1."""

    def __init__(self, progress: Callable[[], float], at=ORIGIN) -> None:
        super().__init__()
        bath = _bath(at)
        y0 = bath.get_y() + 0.25
        rng = np.random.default_rng(cfg.SEED + 43)
        anode = Rectangle(width=0.8, height=2.3, stroke_color=mu.shade(cfg.COPPER, 0.4), fill_color=mu.shade(cfg.COPPER, 0.7),
                          fill_opacity=1).move_to([bath.get_x() - 1.3, y0, 0])
        specks = VGroup(*[Dot(radius=0.05, color=cfg.GRAY).move_to(anode.get_center() + [rng.uniform(-0.3, 0.3),
                                                                                       rng.uniform(-1.0, 1.0), 0])
                          for _ in range(14)])
        cathode = Rectangle(width=0.12, height=2.3, stroke_color=mu.shade(cfg.COPPER, 0.5), fill_color=mu.mix(cfg.COPPER, cfg.WHITE, 0.15),
                            fill_opacity=1).move_to([bath.get_x() + 1.3, y0, 0])
        mud = VGroup(*[Dot(radius=0.06, color=cfg.GRAY) for _ in range(14)])
        floor = bath.get_bottom()[1] + 0.12
        drop_x = rng.uniform(-0.3, 0.3, 14)

        def update(_m=None):
            p = float(np.clip(progress(), 0, 1))
            anode.stretch_to_fit_width(max(0.8 * (1 - 0.55 * p), 0.05))
            anode.move_to([bath.get_x() - 1.3, y0, 0])
            cathode.stretch_to_fit_width(0.12 + 0.5 * p)
            cathode.move_to([bath.get_x() + 1.3, y0, 0])
            for i, (s, d) in enumerate(zip(specks, mud)):
                f = float(np.clip(p * 14 - i, 0, 1))
                s.set_opacity(1 - f)
                start = specks[i].get_center()
                d.move_to([anode.get_x() + drop_x[i], start[1] + (floor - start[1]) * f, 0])
                d.set_opacity(1.0 if f > 0 else 0.0)

        anode.add_updater(lambda m: update())
        update()
        self.add(bath, anode, specks, cathode, mud)
        self.anode, self.cathode, self.mud, self.bath = anode, cathode, mud, bath


class WaterMini(VGroup):
    """Two inverted tubes over electrodes: H₂ volume twice O₂ (``pm.WATER``) for ``charge()`` mol e⁻."""

    def __init__(self, charge: Callable[[], float], clock: Callable[[], float], at=ORIGIN, unit: float = 0.55) -> None:
        super().__init__()
        W = pm.WATER
        bath = _bath(at, color=cfg.GLASS)
        tubes, gases = VGroup(), []
        xs = (bath.get_x() - 1.1, bath.get_x() + 1.1)
        top = bath.get_top()[1] + 1.4
        tube_h = 3.3
        for x in xs:
            tube = VGroup(Line([x - 0.38, top - tube_h, 0], [x - 0.38, top, 0]),
                          Arc(radius=0.38, start_angle=0, angle=PI, arc_center=[x, top, 0]),
                          Line([x + 0.38, top, 0], [x + 0.38, top - tube_h, 0])).set_stroke(cfg.GLASS, 4, 0.9)
            tubes.add(tube)
        self.tops = top
        h2_x, o2_x = xs     # left tube over the cathode (−): hydrogen; right over the anode (+): oxygen
        colors = (cfg.HYDROGEN, cfg.OXYGEN)
        for x, c in zip(xs, colors):
            gas = Rectangle(width=0.7, height=0.01, stroke_width=0, fill_color=c, fill_opacity=0.35)
            gases.append(gas)

        def fill(_m=None):
            h2, o2 = W.volumes(charge())
            for gas, x, v in zip(gases, xs, (h2, o2)):
                h = max(v * unit, 0.01)
                gas.stretch_to_fit_height(h).move_to([x, top + 0.2 - h / 2, 0])

        gases[0].add_updater(lambda m: fill())
        fill()
        electrodes = VGroup(*[Rectangle(width=0.16, height=0.9, stroke_width=0, fill_color=cfg.STEEL, fill_opacity=1)
                              .move_to([x, bath.get_bottom()[1] + 0.75, 0]) for x in xs])
        rng = np.random.default_rng(cfg.SEED + 47)
        bub = VGroup()
        seeds = []
        for x, rate, c in ((h2_x, 2, cfg.HYDROGEN), (o2_x, 1, cfg.OXYGEN)):
            for i in range(5 * rate):
                b = Circle(radius=0.06, stroke_color=c, stroke_width=2, fill_opacity=0)
                bub.add(b)
                seeds.append((x + rng.uniform(-0.2, 0.2), rng.uniform(0, 1), rate))
        bottom = bath.get_bottom()[1] + 1.2

        def rise(m):
            t = clock()
            for b, (x, o, rate) in zip(m, seeds):
                f = (o + 0.35 * t) % 1.0
                b.move_to([x + 0.05 * np.sin(9 * f + o * 6), bottom + (top - 0.4 - bottom) * f, 0])
                b.set_stroke(opacity=0.9 * (1 - f) if charge() > 0 else 0)

        bub.add_updater(rise)
        rise(bub)
        self.add(bath, *gases, tubes, electrodes, bub)
        self.gases, self.tubes, self.xs, self.bath, self.electrodes = gases, tubes, xs, bath, electrodes


class PhoneMini(VGroup):
    """A phone whose battery fills from ``pm.PHONE.start`` to ``level()``."""

    def __init__(self, level: Callable[[], float], at=ORIGIN) -> None:
        super().__init__()
        body = RoundedRectangle(width=2.2, height=4.2, corner_radius=0.32, stroke_color=cfg.MUTED, stroke_width=4,
                                fill_color=cfg.PANEL_2, fill_opacity=1).move_to(at)
        screen = RoundedRectangle(width=1.9, height=3.6, corner_radius=0.2, stroke_width=0, fill_color="#0B3355",
                                  fill_opacity=1).move_to(body)
        shell = RoundedRectangle(width=0.9, height=1.7, corner_radius=0.08, stroke_color=cfg.WHITE, stroke_width=4,
                                 fill_opacity=0).move_to(body.get_center() + UP * 0.2)
        nub = Rectangle(width=0.36, height=0.12, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1).next_to(shell, UP, buff=0)
        fill = Rectangle(width=0.72, height=0.1, stroke_width=0, fill_color=cfg.GREEN, fill_opacity=0.95)
        pct = txt("20 %", cfg.FONT["small"], cfg.WHITE)
        base = shell.get_bottom()[1] + 0.09

        def update(_m=None):
            f = float(np.clip(level(), 0, 1))
            h = max(1.52 * f, 0.02)
            fill.stretch_to_fit_height(h).move_to([shell.get_x(), base + h / 2, 0])
            fill.set_fill(cfg.GREEN if f > 0.5 else (cfg.GOLD if f > 0.25 else cfg.RED))
            new = txt(f"{round(100 * f)} %", cfg.FONT["small"], cfg.WHITE).next_to(shell, DOWN, buff=0.3)
            pct.become(new)

        fill.add_updater(lambda m: update())
        update()
        self.add(body, screen, shell, nub, fill, pct)
        self.body, self.fill, self.pct, self.shell = body, fill, pct, shell


# ----------------------------------------------------------------------------
# Everyday devices (scenes 01 / 06 / 09 / 14)
# ----------------------------------------------------------------------------


def battery_badge(at, size: float = 0.5) -> VGroup:
    shell = RoundedRectangle(width=0.95, height=0.48, corner_radius=0.08, stroke_color=cfg.WHITE, stroke_width=3,
                             fill_opacity=0)
    nub = Rectangle(width=0.08, height=0.2, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1).next_to(shell, RIGHT, buff=0)
    fill = Rectangle(width=0.62, height=0.3, stroke_width=0, fill_color=cfg.GREEN, fill_opacity=0.95)
    fill.align_to(shell, LEFT).shift(RIGHT * 0.1)
    return VGroup(shell, nub, fill).scale(size / 0.5).move_to(at)


def phone_icon(at) -> VGroup:
    body = RoundedRectangle(width=1.5, height=2.7, corner_radius=0.22, stroke_color=cfg.MUTED, stroke_width=4,
                            fill_color=cfg.PANEL_2, fill_opacity=1)
    screen = RoundedRectangle(width=1.26, height=2.3, corner_radius=0.14, stroke_width=0, fill_color=cfg.CYAN,
                              fill_opacity=0.08)
    group = VGroup(body, screen).move_to(at)
    group.light = screen
    return group


def car_icon(at) -> VGroup:
    body = Polygon([-1.6, -0.2, 0], [1.6, -0.2, 0], [1.6, 0.25, 0], [0.9, 0.35, 0], [0.45, 0.85, 0], [-0.75, 0.85, 0],
                   [-1.2, 0.35, 0], [-1.6, 0.3, 0], stroke_color=cfg.MUTED, stroke_width=4, fill_color=cfg.PANEL_2,
                   fill_opacity=1)
    window = Polygon([-0.6, 0.4, 0], [0.35, 0.4, 0], [0.3, 0.72, 0], [-0.55, 0.72, 0], stroke_width=0,
                     fill_color=cfg.CYAN, fill_opacity=0.15)
    wheels = VGroup(*[Circle(radius=0.32, stroke_color=cfg.MUTED, stroke_width=4, fill_color=cfg.BG, fill_opacity=1)
                      .move_to([x, -0.22, 0]) for x in (-0.95, 0.95)])
    beam = Polygon([1.6, 0.12, 0], [2.6, 0.45, 0], [2.6, -0.35, 0], stroke_width=0, fill_color="#FFE27A", fill_opacity=0.0)
    group = VGroup(beam, body, window, wheels).move_to(at)
    group.light = beam
    return group


def flashlight_icon(at) -> VGroup:
    barrel = RoundedRectangle(width=1.5, height=0.5, corner_radius=0.12, stroke_color=cfg.MUTED, stroke_width=4,
                              fill_color=cfg.PANEL_2, fill_opacity=1)
    head = Polygon([0.75, -0.25, 0], [1.2, -0.45, 0], [1.2, 0.45, 0], [0.75, 0.25, 0], stroke_color=cfg.MUTED,
                   stroke_width=4, fill_color=cfg.PANEL_2, fill_opacity=1)
    beam = Polygon([1.2, -0.42, 0], [2.6, -0.95, 0], [2.6, 0.95, 0], [1.2, 0.42, 0], stroke_width=0,
                   fill_color="#FFE27A", fill_opacity=0.0)
    group = VGroup(beam, barrel, head).move_to(at)
    group.light = beam
    return group



__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace",
                                                                   "_bezier"]
