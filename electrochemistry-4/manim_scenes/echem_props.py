"""Props shared with Parts 1–2 (driven by ``utils.echem_models``); Part 3 reuses the
generic pieces (Beaker, bead, chips, bar meters) through ``conduct_props``.

3D (projected ``Stage`` bodies, no ThreeDScene):

* ``Beaker`` — a glass beaker whose liquid colour is read every frame (from
  Part 1, ported from the concentration film's ``Glassware``).
* ``cell_stage`` — two half-cells joined by a wire and a salt bridge: the
  Daniell cell (scenes 07, 09), the copper concentration cell (01, 15) and a
  half-cell against the standard hydrogen electrode (05). Ion counts follow a
  ``pm.CellRun``; ``meter_display`` puts model digits on its voltmeter.
* ``interface_stage`` — a schematic metal crystal at its surface: an atom
  leaves as a hydrated ion, an ion returns (scene 03).

2D instruments: ``Hill``, ``Circuit2D`` and ``cell_can`` (02), ``ExchangePlot``
(03), ``DoubleLayerView`` and ``PotentialProfile`` (04), ``mountain`` (05),
``SeriesScale`` (06), ``PotentialLadder`` (07), ``NernstPlot`` (11, 12, 16),
``MiniBeaker`` (12), ``GibbsPlot`` (13), ``LogRuler`` (14), ``DriftPanel`` (16).
"""

from __future__ import annotations

import math

from manim_scenes.opening_devices import CircuitBulb, device_plate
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
# The two-beaker cell (Daniell, copper concentration cell, against the SHE)
# ----------------------------------------------------------------------------

CELL = SimpleNamespace(base=-2.2, xl=-2.55, xr=2.55, radius=1.15, height=2.5, level=1.85, top=2.0,
                       e_dx=0.2, e_z=-0.1, e_w=0.62, e_d=0.11, e_bottom=-1.95, e_top=0.55,
                       leg=0.75, b_z=0.45, b_low=-1.3, b_top=1.05, gap=(-1.75, -1.15))

WATER_TINT = "#7E9AAB"          # the colour a solution fades toward as it is diluted

# One half-cell's look: electrode, its ions, its solution.
HALF = {
    "Zn": SimpleNamespace(metal=cfg.ZINC, ion=cfg.ZINC_ION, liquid=cfg.LIQUID_ZN, ion_r=0.085),
    "Cu": SimpleNamespace(metal=cfg.COPPER, ion=cfg.COPPER_ION, liquid=cfg.LIQUID_CU, ion_r=0.085),
    "H": SimpleNamespace(metal=cfg.PLATINUM, ion=cfg.HYDROGEN, liquid=cfg.ACID, ion_r=0.05),
}
SHE_RUN = pm.CellRun(events=0, zn_start=14, cu_start=12)


class Apparatus(Body):
    """Project a set of small hardware parts with a shared presence."""

    def __init__(self, centre, *parts, bias=0.0):
        super().__init__()
        self.centre, self.parts, self.bias = np.asarray(centre), parts, bias
        self.keep_in_frame = True

    def place(self, stage, rotation, visibility):
        for part in self.parts:
            part.place(stage, rotation, visibility)
        self.depth_key = float(stage.project(self.centre, rotation)[2][0])
        self.mob.submobjects = [part.mob for part in sorted(self.parts, key=lambda p: p.depth_key + p.bias)]


def voltmeter_body(centre) -> Apparatus:
    c = np.asarray(centre)
    case = Block(c, (1.55, .91, .39), "#526276", edge="#7D8D9D")
    bezel = Block(c + [0, .08, .202], (1.35, .59, .055), "#17232D", edge="#82949D")
    screen = Block(c + [0, .08, .235], (1.19, .45, .012), "#20362F", edge="#41625B")
    sockets = [Drum(c + [x, -.316, .206], .049, .019, color, stripe=color, sectors=2)
               for x, color in ((-.37, "#2B3944"), (.37, "#B0534A"))]
    return Apparatus(c, case, bezel, screen, *sockets, bias=.30)


def resistive_load(centre) -> Apparatus:
    c = np.asarray(centre)
    axis = (1, 0, 0)
    core = Drum(c, .175, .48, "#B5895D", axis=axis, stripe="#B5895D")
    stripes = [Drum(c + [x, 0, 0], .177, .031, color, axis=axis, stripe=color)
               for x, color in ((-.25, "#594131"), (-.12, "#1B2529"), (.035, "#AC5342"), (.29, "#BC9E57"))]
    caps = [Drum(c + [x, 0, 0], .115, .066, cfg.STEEL, axis=axis, stripe=cfg.STEEL)
            for x in (-.49, .49)]
    return Apparatus(c, core, *stripes, *caps, bias=.78)


def bench_meter(at, width: float = 2.85) -> VGroup:
    """Static close-up of the same housing used on the live cells."""
    stage = Stage(at=ORIGIN, yaw=.17, pitch=.12)
    meter = voltmeter_body(ORIGIN)
    stage.add_body(meter)
    output = meter.mob.scale_to_fit_width(width).move_to(at)
    bezel = meter.parts[2].mob
    output.readout = bezel.get_center()
    return output


def electrode_vessel(at, *, radius: float = 1.65, height: float = 2.65, probe: bool = False):
    """A glass bench vessel with the working end submerged in the liquid."""
    stage = Stage(at=at, yaw=.26, pitch=.22, distance=20)
    glass = Beaker(stage, [0, -height / 2, 0], radius=radius, height=height,
                   level=.75 * height, liquid_color=cfg.ACID if probe else cfg.LIQUID_ZN)
    if probe:
        tip_y = -height / 2 + .60
        top = np.array([0, height / 2 + .82, 0])
        length = top[1] - tip_y
        assembly = Drum([0, (top[1]+tip_y)/2, 0], .145, length/2, "#5C7A89",
                        axis=(0, 1, 0), stripe="#94B2BE")
        bulb = Ball([0, tip_y, 0], .245, "#8DD4E1", layers=24)
        collar = Drum(top - UP * .21, .22, .21, "#344B5C", axis=(0,1,0), stripe="#637D88")
        stage.add_body(assembly, bulb, collar)
    else:
        height_strip = height + .6
        top = np.array([0, height / 2 + .55, 0])
        plate = Block(top - UP * (height_strip / 2), (.57, height_strip, .16), cfg.ZINC, edge="#B4C4CB")
        stage.add_body(plate)
    return stage, glass, top


def cell_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.12, pitch: float = 0.24, run=pm.RUN,
               left: str = "Zn", right: str = "Cu", left_extra: int = 0,
               bulb_height: float | None = None) -> tuple[Stage, SimpleNamespace]:
    """Two half-cells joined by a wire (with a switch and a load) and a salt bridge.

    ``left`` / ``right`` pick each half-cell's look from ``HALF`` ("Zn", "Cu",
    or "H" for the standard hydrogen electrode: platinum, acid, H₂ bubbles).
    Knobs (``ns``): ``progress`` (reaction extent p), ``current`` (0 … 1),
    ``direction`` (+1 forward), ``switch`` (0 open … 1 closed), ``arrive``,
    ``e_on``, ``bulb_show``, ``bridge_show``, ``extra`` (0 … 1 of
    ``left_extra`` additional left-hand ions: dilution), ``tint_l`` /
    ``tint_r`` (solution colour strength), ``gas`` (H₂ bubbles); ``rate`` is
    dp/dt at full current while ``running``.

    The wire runs from the top of the left electrode (s = 0) to the top of the
    right one (s = 1); electrons move toward larger s when the cell runs
    forward. Every ion count follows ``run`` (``pm.CellRun``: the left is the
    anode side). The meter, the load and the bulb are faded only through
    their bodies' presence / their knobs."""
    C = CELL
    L, Rh = HALF[left], HALF[right]
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=20)
    k = SimpleNamespace(progress=Knob(0.0), current=Knob(0.0), direction=Knob(1.0), switch=Knob(1.0),
                        arrive=Knob(1.0), e_on=Knob(1.0), bulb_show=Knob(0.0), bridge_show=Knob(1.0),
                        extra=Knob(1.0), tint_l=Knob(1.0), tint_r=Knob(1.0), gas=Knob(1.0),
                        flow=Knob(0.0), bflow=Knob(0.0))
    k.rate = 0.0
    k.running = False
    lb = Beaker(stage, [C.xl, C.base, 0.0], radius=C.radius, height=C.height, level=C.level,
                liquid_color=lambda: mu.mix(WATER_TINT, L.liquid, float(np.clip(k.tint_l(), 0, 1))))
    rb = Beaker(stage, [C.xr, C.base, 0.0], radius=C.radius, height=C.height, level=C.level,
                liquid_color=lambda: mu.mix(WATER_TINT, Rh.liquid, float(np.clip(k.tint_r(), 0, 1))))
    e_h = C.e_top - C.e_bottom
    l_x, r_x = C.xl - C.e_dx, C.xr + C.e_dx
    e_y = (C.e_top + C.e_bottom) / 2
    l_plate = Block([l_x, e_y, C.e_z], (C.e_w, e_h, C.e_d), L.metal, edge=mu.shade(L.metal, 0.5))
    r_plate = Block([r_x, e_y, C.e_z], (C.e_w, e_h, C.e_d), Rh.metal, edge=mu.shade(Rh.metal, 0.5))
    wire_path = Path3([[l_x, C.e_top, C.e_z], [l_x, C.top, C.e_z], [r_x, C.top, C.e_z], [r_x, C.e_top, C.e_z]], 0.35)
    gap_a, gap_b = C.gap
    wire_a = Curve(Path3([[l_x, C.e_top, C.e_z], [l_x, C.top, C.e_z], [gap_a, C.top, C.e_z]], 0.35).points,
                   cfg.WIRE, width=7, glow=False)
    wire_b = Curve(Path3([[gap_b, C.top, C.e_z], [r_x, C.top, C.e_z], [r_x, C.e_top, C.e_z]], 0.35).points,
                   cfg.WIRE, width=7, glow=False)
    pivot = np.array([gap_a, C.top, C.e_z])
    lever_len = gap_b - gap_a

    def lever_tip():
        ang = (1 - k.switch()) * np.radians(38)
        return pivot + lever_len * np.array([np.cos(ang), np.sin(ang), 0.0])

    lever = Segment(pivot, lever_tip, mu.mix(cfg.WIRE, cfg.WHITE, 0.35), width=7, opacity=1.0)
    contacts = [Ball(pivot, 0.07, cfg.STEEL), Ball([gap_b, C.top, C.e_z], 0.07, cfg.STEEL)]

    # --- loads on the wire: a voltmeter, a resistive load, or a bulb ---------------------------
    centre = np.array([0.0, C.top, C.e_z])
    meter = voltmeter_body(centre)
    load = resistive_load(centre)
    supply = Block(centre, (1.5, 0.95, 0.5), cfg.SUPPLY, edge=cfg.MUTED)
    meter.presence = load.presence = supply.presence = 0.0
    bulb_parts: list[Body] = []
    if bulb_height is not None:
        def bulb_current():
            return k.current() if k.direction() > 0 else 0.0

        bulb_parts = [CircuitBulb(centre, bulb_current, height=bulb_height)]

    # --- salt bridge -----------------------------------------------------------------------------
    b_path = Path3([[C.xl + C.leg, C.b_low, C.b_z], [C.xl + C.leg, C.b_top, C.b_z],
                    [C.xr - C.leg, C.b_top, C.b_z], [C.xr - C.leg, C.b_low, C.b_z]], 0.45)
    tube = Curve(b_path.points, cfg.BRIDGE, width=30, glow=False, opacity=0.26)
    gel = Curve(b_path.points, "#D8CFB4", width=17, glow=False, opacity=0.34)
    plugs = [Ball(b_path.at(e)[0], 0.13, "#EDE6D2") for e in (0.0, 1.0)]
    n_b = 7

    def bridge_points(sign: float, offset: float, dz: float):
        s = np.mod(np.arange(n_b) / n_b + offset + sign * k.bflow(), 1.0)
        s = 0.06 + 0.88 * s
        return b_path.at(s) + np.array([0.0, 0.0, dz])

    an_bridge = Dots(lambda: bridge_points(-1.0, 0.0, 0.05), cfg.ANION, radius=0.075)
    cat_bridge = Dots(lambda: bridge_points(1.0, 0.5 / n_b, -0.05), cfg.CATION, radius=0.075)

    # --- ions in the solutions ---------------------------------------------------------------------
    rng = np.random.default_rng(cfg.SEED + 7)
    e_a = -C.e_dx / (C.radius * 0.84)
    e_b = C.e_z / (C.radius * 0.84)
    leg_a = C.leg / (C.radius * 0.84)
    leg_b = C.b_z / (C.radius * 0.84)
    avoid_l = [(e_a, e_b, 0.38), (leg_a, leg_b, 0.3)]
    avoid_r = [(-e_a, e_b, 0.38), (-leg_a, leg_b, 0.3)]
    l_homes = lb.inside(disc_samples(run.zn_start + run.events, rng, avoid=avoid_l))
    x_homes = lb.inside(disc_samples(max(left_extra, 1), rng, avoid=avoid_l))
    r_homes = rb.inside(disc_samples(run.cu_start, rng, avoid=avoid_r))
    an_homes = lb.inside(disc_samples(max(run.n * run.events, 1), rng, avoid=avoid_l))
    cat_homes = rb.inside(disc_samples(max(run.n * run.events, 1), rng, avoid=avoid_r))
    mouth_l = b_path.at(0.0)[0]
    mouth_r = b_path.at(1.0)[0]
    ys = np.linspace(-1.55, -0.65, max(run.events, 1))

    def l_face(j):
        return np.array([l_x + C.e_w / 2 * run.zn_thickness(k.progress()) + 0.05, ys[j], C.e_z + 0.08])

    def r_face(j):
        return np.array([r_x - C.e_w / 2 * run.cu_thickness(k.progress()) - 0.05, ys[::-1][j], C.e_z + 0.08])

    def extra_count() -> int:
        return int(round(left_extra * float(np.clip(k.extra(), 0, 1))))

    def left_ions():
        p = k.progress()
        pts = list(jiggle(l_homes[:run.zn_start], stage.clock, 0.05, 3))
        if left_extra:
            pts += list(jiggle(x_homes, stage.clock, 0.05, 8)[:extra_count()])
        live = jiggle(l_homes[run.zn_start:], stage.clock, 0.05, 4)
        for j in range(run.events):
            a, _ = run.event_window(j)
            if p <= a:
                continue
            u = ease_in_out(run.phase(j, p))
            pts.append(l_face(j) + (live[j] - l_face(j)) * u)
        return np.array(pts) if pts else np.zeros((0, 3))

    def right_ions():
        p = k.progress()
        live = jiggle(r_homes, stage.clock, 0.05, 5)
        pts = []
        for j in range(run.cu_start):
            if j >= run.events:
                pts.append(live[j])
                continue
            a, b = run.event_window(j)
            if p >= b:
                continue
            u = ease_in_out(run.phase(j, p))
            pts.append(live[j] + (r_face(j) - live[j]) * u)
        return np.array(pts) if pts else np.zeros((0, 3))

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
    l_ions = Dots(split(left_ions, True), L.ion, radius=L.ion_r)
    r_ions = Dots(split(right_ions, True), Rh.ion, radius=Rh.ion_r)
    l_back = Dots(split(left_ions, False), L.ion, radius=L.ion_r)
    r_back = Dots(split(right_ions, False), Rh.ion, radius=Rh.ion_r)
    l_back.bias = r_back.bias = -3.0
    l_ions.bias = r_ions.bias = 3.0
    an_in = Dots(lambda: arrivals(an_homes, mouth_l, 6), cfg.ANION, radius=0.075)
    cat_in = Dots(lambda: arrivals(cat_homes, mouth_r, 7), cfg.CATION, radius=0.075)

    # --- the hydrogen electrode's gas: an inlet tube and bubbles up the platinum ------------------
    gas_bodies: list[Body] = []
    if left == "H":
        nb = 18
        rb_ = np.random.default_rng(cfg.SEED + 21)
        ph = rb_.uniform(0, 1, nb)
        side = rb_.choice([-1.0, 1.0], nb)
        dz = rb_.uniform(-0.06, 0.06, nb)
        rise = (C.base + C.level) - (C.e_bottom + 0.05)

        def bubble_pts():
            s = np.mod(ph + 0.32 * stage.clock, 1.0)
            x = l_x + side * (C.e_w / 2 + 0.07 + 0.05 * np.sin(7 * s + 9 * ph))
            return np.column_stack([x, C.e_bottom + 0.05 + s * rise, C.e_z + 0.1 + dz])

        bubbles = Dots(bubble_pts, cfg.HYDROGEN, radius=0.055, alpha=0.85)
        inlet = Curve(np.array([[l_x - 0.62, C.top + 0.35, C.e_z], [l_x - 0.62, C.e_bottom + 0.15, C.e_z],
                                [l_x - 0.38, C.e_bottom + 0.05, C.e_z]]), cfg.GLASS, width=9, glow=False, opacity=0.55)
        gas_bodies = [bubbles, inlet]

    # --- electrons in the wire ------------------------------------------------------------------------
    n_e = 18
    electrons = GlowDots(lambda: wire_path.at(np.mod(np.arange(n_e) / n_e + k.flow(), 1.0)), cfg.ELECTRON,
                         radius=0.075, alpha=lambda: min(1.0, 2.5 * k.current()) * k.e_on())

    stage.add_body(l_plate, r_plate, wire_a, wire_b, lever, *contacts, *bulb_parts, meter, load, supply,
                   tube, gel, *plugs, an_bridge, cat_bridge, l_back, r_back, l_ions, r_ions, an_in, cat_in,
                   *gas_bodies, electrons)

    def follow(_m, dt):
        cur, d = k.current(), k.direction()
        k.flow.value += 0.11 * cur * d * dt
        k.bflow.value += 0.05 * cur * d * dt
        if ns.running:                     # read from ``ns``: scenes set ns.rate / ns.running
            k.progress.value = float(np.clip(k.progress() + ns.rate * cur * d * dt, 0.0, 1.0))
        p = k.progress()
        l_plate.half = np.array([C.e_w / 2 * run.zn_thickness(p), e_h / 2, C.e_d / 2 * run.zn_thickness(p)])
        r_plate.half = np.array([C.e_w / 2 * run.cu_thickness(p), e_h / 2, C.e_d / 2 * run.cu_thickness(p)])
        if bulb_parts:
            bulb_parts[0].presence = k.bulb_show()
        for body in (tube, gel, *plugs):
            body.presence = k.bridge_show()
        an_bridge.alpha = cat_bridge.alpha = k.bridge_show()
        an_in.alpha = cat_in.alpha = k.arrive()
        l_back.presence, r_back.presence = l_ions.presence, r_ions.presence
        for body in gas_bodies:
            body.presence = k.gas()

    stage.add_updater(follow, index=0)

    def label(mob: Mobject, point, offset=ORIGIN) -> Tag:
        tag = Tag(mob, point, offset)
        tag.presence = 0.0
        stage.add_overlay(tag)
        return tag

    ns = SimpleNamespace(**vars(k), left_beaker=lb, right_beaker=rb, left_plate=l_plate, right_plate=r_plate,
                         wire_path=wire_path, wire=[wire_a, wire_b], lever=lever, contacts=contacts,
                         bulb=bulb_parts, meter=meter, load=load, supply=supply, gas_bodies=gas_bodies,
                         bridge=[tube, gel, *plugs], bridge_path=b_path, bridge_dots=[an_bridge, cat_bridge],
                         l_ions=l_ions, r_ions=r_ions, ion_backs=[l_back, r_back], arrivals=[an_in, cat_in],
                         electrons=electrons, label=label, centre=centre, l_x=l_x, r_x=r_x, run=run,
                         left_ions=left_ions, right_ions=right_ions, extra_count=extra_count, e_count=n_e,
                         left_kind=left, right_kind=right,
                         l_top=np.array([l_x, C.e_top, C.e_z]), r_top=np.array([r_x, C.e_top, C.e_z]))
    ns.stage = stage
    return stage, ns


class _Digits:
    """Cached Text for live readouts: one Text per distinct string."""

    def __init__(self, size: int, color: str, width: float) -> None:
        self.size, self.color, self.width, self.cache = size, color, width, {}

    def __call__(self, text: str) -> Text:
        if text not in self.cache:
            mob = txt(text, self.size, self.color)
            if mob.width > self.width:
                fit_width(mob, self.width)
            self.cache[text] = mob
        return self.cache[text].copy()


def meter_display(stage: Stage, ns: SimpleNamespace, value: Callable[[], float], decimals: int = 2, *,
                  color: str = cfg.VOLTAGE, unit: str = "V", signed: bool = False, width: float = 1.02) -> Mobject:
    """The digits on the cell's voltmeter face, redrawn from ``value()`` (model numbers only)."""
    face = ns.centre + np.array([0.0, 0.08, 0.25])
    digits = _Digits(cfg.FONT["small"], color, width)

    def build():
        v = value()
        body = rd.signed(v, decimals) if signed else rd.fixed(v, decimals)
        point, size, _ = stage.project(face)
        readout = digits(f"{body} {unit}")
        fit_width(readout, min(width, 1.04 * size[0]))
        return readout.move_to(point[0])

    return always_redraw(build)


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
    ion; "exchange" — on one zinc surface an atom leaves (clock ``u``) and a
    hydrated Zn²⁺ returns and joins the crystal (clock ``ns.v``). ``ns.u``
    (0 … 1) is the event clock."""
    I, D, A = pm.INTERFACE, pm.Departure(), pm.Arrival()
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=16)
    u = Knob(0.0)
    color = cfg.ZINC if metal == "Zn" else cfg.COPPER
    r_atom = I.radius(metal, False)
    sites = I.sites()
    leaving = mode in ("anode", "direct", "exchange")
    arriving = mode in ("cathode", "direct", "exchange")
    arr = metal if mode == "exchange" else "Cu"
    v = Knob(0.0) if mode == "exchange" else u
    skip = int(np.argmin(np.linalg.norm(sites - np.asarray(D.site), axis=1))) if leaving else -1
    lattice = [Ball(s, r_atom, color, layers=16) for i, s in enumerate(sites) if i != skip]
    bodies: list[Body] = list(lattice)
    rng = np.random.default_rng(cfg.SEED + 11)
    oct_dirs = I.octahedron()
    ns = SimpleNamespace(u=u, v=v, lattice=lattice, mode=mode, metal=metal)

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
        cu_r_ion, cu_r_atom = I.radius(arr, True), I.radius(arr, False)
        ion_color = cfg.ZINC_ION if arr == "Zn" else cfg.COPPER_ION
        cu_ion = Ball(lambda: A.ion(v()), cu_r_ion, ion_color)
        cu_atom = Ball(lambda: A.ion(v()), cu_r_ion, cfg.ZINC if arr == "Zn" else cfg.COPPER)
        cu_atom.presence = 0.0
        cu_glow = Halo(cu_ion, ion_color, reach=2.4, peak=0.22)
        free = scattered(np.asarray(A.site) + [0.6, 0.0, 0.0], 6, 1.2, 1.8)
        cu_shell = water_bodies(lambda: A.ion(v()), lambda: 1 - A.shed(v()), free)
        bodies += [cu_glow, cu_ion, cu_atom, *cu_shell]
        ns.cu_ion, ns.cu_atom, ns.cu_glow, ns.cu_shell = cu_ion, cu_atom, cu_glow, cu_shell
        ns.cu_r_ion, ns.cu_r_atom = cu_r_ion, cu_r_atom

    hop = np.array([0.12, (D.site[1] + A.site[1]) / 2, 0.3])

    def electron(j: int) -> np.ndarray:
        t = u()
        if mode in ("anode", "exchange"):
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
    extra: list[Body] = []
    if mode == "exchange":
        def back_alpha() -> float:
            t = v()
            return float(np.clip((t - 0.38) / 0.07, 0, 1) * np.clip((0.86 - t) / 0.1, 0, 1))

        returning = GlowDots(lambda: np.array([A.electron(0, v()), A.electron(1, v())]), cfg.ELECTRON, radius=0.075,
                             alpha=back_alpha, glow=3.0)
        returning.bias = 60.0
        extra = [returning]
        ns.returning = returning
    bath = rng.uniform([0.55, -1.75, -0.9], [2.7, 1.75, 0.9], (waters, 3))
    solvent = Dots(lambda: jiggle(bath, stage.clock, 0.06, 9), cfg.WATER_O, radius=0.055, alpha=0.35)
    boundary = Face([[0.02, -1.9, -1.0], [0.02, 1.9, -1.0], [0.02, 1.9, 1.0], [0.02, -1.9, 1.0]], cfg.GLASS,
                    opacity=0.04, edge_opacity=0.25)
    stage.add_body(boundary, solvent, *bodies, electrons, *extra)
    ns.electrons, ns.solvent, ns.boundary = electrons, solvent, boundary
    ns.electron = electron

    def follow(_m, dt):
        t = u()
        if leaving:
            ion.radius = r_atom + (ns.r_ion - r_atom) * D.shrink(t)
            glow.presence = D.shrink(t)
        if arriving:
            b = A.become(v())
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



def phone_icon(at) -> VGroup:
    body = RoundedRectangle(width=1.5, height=2.7, corner_radius=0.22, stroke_color=cfg.MUTED, stroke_width=4,
                            fill_color=cfg.PANEL_2, fill_opacity=1)
    screen = RoundedRectangle(width=1.26, height=2.3, corner_radius=0.14, stroke_width=0, fill_color=cfg.CYAN,
                              fill_opacity=0.08)
    group = VGroup(body, screen).move_to(at)
    group.light = screen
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




# ----------------------------------------------------------------------------
# Scene 02 — the analogy hill, batteries and a simple circuit
# ----------------------------------------------------------------------------


class Hill(VGroup):
    """An analogy landscape: height = electrical potential energy of a + charge.

    A smooth step from a high shelf (x = 0) down to a low one (x = 1); the
    drop is ``du × unit`` screen units. Not the path of electrons in a wire."""

    def __init__(self, du: float = pm.VOLTAGE.du, *, at=ORIGIN, span: float = 6.4, unit: float = 0.9,
                 color: str = cfg.ENERGY) -> None:
        super().__init__()
        self.origin, self.span, self.drop = np.asarray(at, dtype=float), span, du * unit
        pts = [self.point(x) for x in np.linspace(0, 1, 140)]
        core = VMobject(stroke_color=mu.mix(color, cfg.WHITE, 0.25), stroke_width=7, fill_opacity=0).set_points_smoothly(pts)
        glow = core.copy().set_stroke(color, width=22, opacity=0.14)
        decorative(glow)
        ground = VMobject(stroke_width=0, fill_color=color, fill_opacity=0.08)
        ground.set_points_as_corners([*pts, self.point(1) + DOWN * 0.5, self.point(0) + DOWN * (0.5 + self.drop), pts[0]])
        decorative(ground)
        self.add(ground, glow, core)
        self.core = core

    def level(self, x: float) -> float:
        s = float(np.clip((x - 0.2) / 0.6, 0, 1))
        return -self.drop * (s * s * (3 - 2 * s))

    def point(self, x: float) -> np.ndarray:
        return self.origin + np.array([(x - 0.5) * self.span, self.drop / 2 + self.level(x), 0.0])

    def ball_at(self, x: float, radius: float = 0.3) -> np.ndarray:
        return self.point(x) + UP * radius

    def drop_arrow(self, color: str = cfg.ENERGY, x_off: float = 0.5) -> Arrow:
        top, bottom = self.point(0)[1], self.point(1)[1]
        xr = self.point(1)[0] + x_off
        return Arrow([xr, top, 0], [xr, bottom, 0], buff=0, stroke_width=7, color=color,
                     max_tip_length_to_length_ratio=0.1)


def plus_charge(radius: float = 0.3) -> VGroup:
    """A glowing positive test charge."""
    core = Circle(radius=radius, stroke_color=mu.shade(cfg.PLUS, 0.6), stroke_width=3, fill_color=cfg.PLUS,
                  fill_opacity=1)
    glow = Circle(radius=radius * 1.7, stroke_width=0, fill_color=cfg.PLUS, fill_opacity=0.16)
    decorative(glow)
    bar = Line(LEFT * radius * 0.5, RIGHT * radius * 0.5, stroke_color=cfg.BG, stroke_width=7)
    up = Line(DOWN * radius * 0.5, UP * radius * 0.5, stroke_color=cfg.BG, stroke_width=7)
    return VGroup(glow, core, bar, up)


def cell_can(at, *, height: float = 1.6, width: float = 0.46, wrap: str = cfg.GIBBS, label: str | None = None,
             size: int | None = None) -> VGroup:
    """A lit dry cell with a metal shoulder, positive terminal and inset base."""
    stage = Stage(at=ORIGIN, yaw=0.12, pitch=.23, distance=18)
    r = width / 2
    axis = (0, 1, 0)
    stage.add_body(
        Drum([0, -.05*height, 0], r, .42*height, wrap, axis=axis, stripe=wrap),
        Drum([0, .416*height, 0], r*.995, .053*height, "#A0A9AD", axis=axis, stripe="#AAB8BD"),
        Drum([0, .493*height, 0], r*.35, .026*height, "#C6D2D7", axis=axis, stripe="#C6D2D7"),
        Drum([0, -.474*height, 0], r*.98, .022*height, "#98A9B2", axis=axis, stripe="#98A9B2"),
    )
    body = stage.world
    mark = txt("+", max(16, int(cfg.FONT["small"] * min(1.0, height / 2.1))), cfg.WHITE)
    mark.move_to(stage.screen_point([0.0, .31*height, r+.02]))
    group = VGroup(body, mark).move_to(at)
    group.body = body
    if label:
        tag = txt(label, size or cfg.FONT["small"], cfg.VOLTAGE).next_to(group, DOWN, buff=0.25)
        group.add(tag)
        group.tag = tag
    return group


AA_SIZE = (0.46, 1.6)                      # 14.5 × 50.5 mm, drawn 1.6 tall
D_SIZE = (0.46 * 34.2 / 14.5, 1.6 * 61.5 / 50.5)   # 34.2 × 61.5 mm at the same scale


class Circuit2D(Group):
    """A dry cell, a switch, a bulb and an ammeter in a loop, with a voltmeter across the cell.

    Knobs: ``switch`` (0 open … 1 closed), ``current`` (0 … 1, drives the
    electrons, the bulb glow and the ammeter needle). Electrons leave the
    cell's − end (bottom), go round the external loop and return to + (top)."""

    def __init__(self, at=ORIGIN, *, w: float = 6.0, h: float = 3.6, volts: float = pm.VOLTAGE.battery) -> None:
        super().__init__()
        c = np.asarray(at, dtype=float)
        self.switch, self.current, self.flow = Knob(0.0), Knob(0.0), Knob(0.0)
        x0, x1, y0, y1 = c[0] - w / 2, c[0] + w / 2, c[1] - h / 2, c[1] + h / 2
        self.cell = cell_can([x0, c[1], 0], height=1.5, width=0.5)
        top_t, bot_t = self.cell.get_top()[1], self.cell.get_bottom()[1]
        sw_a, sw_b = np.array([c[0] - 0.9, y1, 0]), np.array([c[0] - 0.1, y1, 0])
        self.bulb_at = np.array([x1, c[1], 0])
        self.amm_at = np.array([c[0] + 0.6, y0, 0])
        socket = RoundedRectangle(width=.69, height=.42, corner_radius=.08, stroke_color="#60707C",
                                  stroke_width=2.3, fill_color="#283643", fill_opacity=1)
        socket.move_to(self.bulb_at + RIGHT * .66)
        lower = socket.get_left() + DOWN * .12
        upper = socket.get_left() + UP * .12
        bend_l = np.array([x1, lower[1], 0])
        bend_u = np.array([x1 - .24, upper[1], 0])
        wire = VGroup(
            polyline([[x0, bot_t, 0], [x0, y0, 0], self.amm_at + LEFT * 0.42], cfg.WIRE, 6),
            polyline([self.amm_at + RIGHT * 0.42, [x1, y0, 0], bend_l, lower], cfg.WIRE, 6),
            polyline([upper, bend_u, [bend_u[0], y1, 0], sw_b], cfg.WIRE, 6),
            polyline([sw_a, [x0, y1, 0], [x0, top_t, 0]], cfg.WIRE, 6))
        self.wire = wire
        pivot = Dot(sw_a, radius=0.07, color=cfg.STEEL)
        contact = Dot(sw_b, radius=0.07, color=cfg.STEEL)
        lever = Line(sw_a, sw_b, stroke_color=mu.mix(cfg.WIRE, cfg.WHITE, 0.4), stroke_width=7)
        lamp_height = 1.8
        lamp_center = socket.get_top() + UP * (0.402 * lamp_height)
        self.dark = device_plate("bulb", lamp_center, lamp_height)
        self.lit = device_plate("bulb", lamp_center, lamp_height, powered=True)
        self._lamp_current = None
        amm = Circle(radius=0.42, stroke_color=cfg.MUTED, stroke_width=3, fill_color=cfg.PANEL_2, fill_opacity=1).move_to(self.amm_at)
        amm_t = txt("A", cfg.FONT["tiny"], cfg.ELECTRON).move_to(self.amm_at + DOWN * 0.18)
        dial = Arc(radius=0.3, start_angle=PI * 0.8, angle=-PI * 0.6, arc_center=self.amm_at + DOWN * 0.08,
                   stroke_color=cfg.MUTED, stroke_width=2)
        needle = Line(self.amm_at + DOWN * 0.08, self.amm_at + DOWN * 0.08 + 0.3 * np.array([np.cos(PI * 0.8), np.sin(PI * 0.8), 0]),
                      stroke_color=cfg.ELECTRON, stroke_width=4)
        vm_at = np.array([x0 - 1.55, c[1], 0])
        vm = Circle(radius=0.48, stroke_color=cfg.MUTED, stroke_width=3, fill_color=cfg.PANEL_2, fill_opacity=1).move_to(vm_at)
        vm_t = txt("V", cfg.FONT["small"], cfg.VOLTAGE).move_to(vm_at)
        leads = VGroup(polyline([vm_at + UP * 0.48, [vm_at[0], top_t + 0.25, 0], [x0, top_t + 0.25, 0]], cfg.MUTED, 3),
                       polyline([vm_at + DOWN * 0.48, [vm_at[0], bot_t - 0.25, 0], [x0, bot_t - 0.25, 0]], cfg.MUTED, 3))
        self.reading = txt(rd.volts(volts), cfg.FONT["body"], cfg.VOLTAGE).next_to(vm, LEFT, buff=0.33)
        self.vm_at = vm_at
        # Electron path: − end → bottom → ammeter → right → bulb → top → switch → + end.
        corners = [[x0, bot_t, 0], [x0, y0, 0], [x1, y0, 0], bend_l, lower,
                   lower + RIGHT * .2, upper + RIGHT * .2, upper, bend_u,
                   [bend_u[0], y1, 0], [x0, y1, 0], [x0, top_t, 0]]
        self.path = np.array(corners, dtype=float)
        seg = np.linalg.norm(np.diff(self.path, axis=0), axis=1)
        self.cum = np.concatenate([[0], np.cumsum(seg)]) / seg.sum()
        n_e = 16
        self.electrons = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.075, glow=0.6) for _ in range(n_e)])
        self.add(wire, leads, self.cell, pivot, contact, lever, self.electrons, amm, dial, needle,
                 amm_t, vm, vm_t, socket, self.dark, self.lit)
        self.lever, self.needle = lever, needle
        self.voltmeter = VGroup(vm, vm_t, leads)
        self.ammeter = VGroup(amm, dial, needle, amm_t)
        self.sw = (sw_a, sw_b)
        self.add_updater(lambda m, dt: m.refresh(dt))
        self.refresh(0.0)

    def at(self, s: np.ndarray) -> np.ndarray:
        s = np.mod(np.atleast_1d(s), 1.0)
        out = []
        for v in s:
            i = int(np.clip(np.searchsorted(self.cum, v, side="right") - 1, 0, len(self.path) - 2))
            f = (v - self.cum[i]) / (self.cum[i + 1] - self.cum[i])
            out.append(self.path[i] + (self.path[i + 1] - self.path[i]) * f)
        return np.array(out)

    def refresh(self, dt: float) -> None:
        cur = float(np.clip(self.current(), 0, 1)) * float(np.clip(self.switch(), 0, 1))
        self.flow.value += 0.08 * cur * dt
        n = len(self.electrons)
        pts = self.at(np.arange(n) / n + self.flow())
        for dot, p in zip(self.electrons, pts):
            dot.move_to(p).set_opacity(min(1.0, 2.0 * cur))
        a, b = self.sw
        ang = (1 - float(np.clip(self.switch(), 0, 1))) * np.radians(35)
        self.lever.put_start_and_end_on(a, a + (b - a)[0] * np.array([np.cos(ang), np.sin(ang), 0]))
        if cur != self._lamp_current:
            self.lit.set_opacity(cur)
            self._lamp_current = cur
        hub = self.amm_at + DOWN * 0.08
        theta = PI * 0.8 - PI * 0.6 * cur
        self.needle.put_start_and_end_on(hub, hub + 0.3 * np.array([np.cos(theta), np.sin(theta), 0]))


# ----------------------------------------------------------------------------
# Scene 03 — leaving and returning rates (illustrative)
# ----------------------------------------------------------------------------


class ExchangePlot(VGroup):
    """Rates of atoms leaving (coral) and ions returning (cyan) traced up to ``clock()``."""

    def __init__(self, clock: Callable[[], float], *, at=ORIGIN, x_length: float = 5.2, y_length: float = 2.9) -> None:
        super().__init__()
        X = pm.EXCHANGE
        top = X.start_out * 1.1
        self.axes = plot_axes((0, X.duration, 1), (0, top, 1), x_length=x_length, y_length=y_length, at=at,
                              x_label=r"t", y_label=r"\mathrm{rate}", y_color=cfg.WHITE)
        self.clock, self.model = clock, X
        self.out = VMobject(stroke_color=cfg.OXIDATION, stroke_width=6, fill_opacity=0)
        self.back = VMobject(stroke_color=cfg.REDUCTION, stroke_width=6, fill_opacity=0)

        def redraw(_m):
            t = float(np.clip(self.clock(), 0, X.duration))
            ts = np.linspace(0, max(t, 1e-3), 80)
            self.out.set_points_smoothly([self.axes.c2p(x, X.leaving(x)) for x in ts])
            self.back.set_points_smoothly([self.axes.c2p(x, X.returning(x)) for x in ts])

        self.out.add_updater(redraw)
        redraw(None)
        self.add(self.axes, self.out, self.back)


# ----------------------------------------------------------------------------
# Scene 04 — the electrical double layer (schematic cross-section)
# ----------------------------------------------------------------------------


class DoubleLayerView(VGroup):
    """Metal on the left (x < 0), solution on the right, ``per_nm`` screen units per nanometre.

    Knobs: ``charge`` (surface − marks), ``orient`` (waters turn their H
    toward the negative surface; near ones most), ``gather`` (cations move into
    the compact layer), ``diffuse`` (the extra cations of the diffuse cloud
    arrive), ``bands`` (the two layers shaded and named). Positions of the
    diffuse cations follow ``model.excess`` (an exponential fall into the bulk)."""

    def __init__(self, at=ORIGIN, *, model: pm.DoubleLayer = pm.DOUBLE_LAYER, width: float = 12.4, height: float = 3.1,
                 metal_w: float = 2.2, per_nm: float = 2.0, seed: int = 31) -> None:
        super().__init__()
        self.model, self.per_nm = model, per_nm
        c = np.asarray(at, dtype=float)
        self.x_surface = c[0] - width / 2 + metal_w
        self.left, self.right = c[0] - width / 2, c[0] + width / 2
        self.y0, self.y1 = c[1] - height / 2, c[1] + height / 2
        self.charge, self.orient, self.gather, self.diffuse, self.bands = (Knob(0.0) for _ in range(5))
        rng = np.random.default_rng(seed)
        frame = Rectangle(width=width, height=height, stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.5,
                          fill_color=cfg.PANEL, fill_opacity=0.55).move_to(c)
        metal_bg = Rectangle(width=metal_w, height=height, stroke_width=0, fill_color="#2A3A4C", fill_opacity=0.9)
        metal_bg.move_to([self.left + metal_w / 2, c[1], 0])
        rows = np.linspace(self.y0 + 0.35, self.y1 - 0.35, 5)
        atoms = VGroup(*[Circle(radius=0.2, stroke_width=0, fill_color=cfg.ZINC, fill_opacity=0.9).move_to([x, y, 0])
                         for x in np.arange(self.x_surface - 0.3, self.left + 0.1, -0.5) for y in rows])
        self.rows = rows
        self.minus = VGroup(*[charge_mark("-", 34).move_to([self.x_surface - 0.02, y, 0]) for y in rows])
        # Shaded layers: compact (one band), diffuse (fading strips).
        cx = self.x_of(model.compact)
        compact = Rectangle(width=cx - self.x_surface, height=height, stroke_width=0, fill_color=cfg.GOLD,
                            fill_opacity=0.16).move_to([(cx + self.x_surface) / 2, c[1], 0])
        strips = VGroup()
        edges = np.linspace(cx, self.x_of(model.compact + 3 * model.debye), 13)
        for a, b in zip(edges[:-1], edges[1:]):
            mid = self.nm_of((a + b) / 2)
            strips.add(Rectangle(width=b - a, height=height, stroke_width=0, fill_color=cfg.CATION,
                                 fill_opacity=0.13 * model.excess(mid)).move_to([(a + b) / 2, c[1], 0]))
        self.compact_band, self.diffuse_band = compact, strips
        self._band_base = [0.16] + [s.get_fill_opacity() for s in strips]
        # Waters.
        n_w = 22
        wx = rng.uniform(self.x_surface + 0.25, self.right - 0.3, n_w)
        wy = rng.uniform(self.y0 + 0.25, self.y1 - 0.25, n_w)
        order = np.argsort(wx)
        wx, wy = wx[order], wy[order]
        self.w_home = np.column_stack([wx, wy])
        self.w_rand = rng.uniform(0, 2 * np.pi, n_w)
        self.waters = VGroup()
        for _ in range(n_w):
            o = Circle(radius=0.1, stroke_width=0, fill_color=cfg.WATER_O, fill_opacity=0.9)
            h1 = Circle(radius=0.06, stroke_width=0, fill_color=cfg.WATER_H, fill_opacity=0.9)
            h2 = h1.copy()
            self.waters.add(VGroup(o, h1, h2))
        # Cations: five to the compact layer, extra ones to the diffuse cloud; a neutral bulk of both.
        self.c_final = np.array([[cx - 0.02, y] for y in rows])
        self.c_start = np.column_stack([rng.uniform(self.x_of(2.6), self.right - 0.3, 5), rng.uniform(self.y0 + 0.3, self.y1 - 0.3, 5)])
        xs = []
        while len(xs) < 7:
            x = rng.uniform(model.compact + 0.15, model.compact + 3.2 * model.debye)
            if rng.uniform() < model.excess(x):
                xs.append(x)
        self.d_final = np.column_stack([[self.x_of(x) for x in xs], rng.uniform(self.y0 + 0.3, self.y1 - 0.3, 7)])
        self.d_start = self.d_final + np.column_stack([rng.uniform(2.2, 3.4, 7), np.zeros(7)])
        self.d_start[:, 0] = np.minimum(self.d_start[:, 0], self.right - 0.3)
        self.cations = VGroup(*[self._ion("+") for _ in range(5)])
        self.d_cations = VGroup(*[self._ion("+") for _ in range(7)])
        bx = rng.uniform(self.x_of(3.6), self.right - 0.3, 8)
        by = rng.uniform(self.y0 + 0.3, self.y1 - 0.3, 8)
        self.bulk = VGroup(*[self._ion("+" if i % 2 else "-").move_to([x, y, 0]) for i, (x, y) in enumerate(zip(bx, by))])
        self.add(frame, compact, strips, metal_bg, atoms, self.minus, self.waters, self.bulk, self.cations, self.d_cations)
        self.frame, self.atoms, self.metal_bg = frame, atoms, metal_bg
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    @staticmethod
    def _ion(sign: str) -> VGroup:
        color = cfg.CATION if sign == "+" else cfg.ANION
        disc = Circle(radius=0.17, stroke_width=0, fill_color=color, fill_opacity=0.95)
        bar = Line(LEFT * 0.08, RIGHT * 0.08, stroke_color=cfg.BG, stroke_width=4)
        group = VGroup(disc, bar)
        if sign == "+":
            group.add(Line(DOWN * 0.08, UP * 0.08, stroke_color=cfg.BG, stroke_width=4))
        return group

    def x_of(self, nm: float) -> float:
        return self.x_surface + nm * self.per_nm

    def nm_of(self, x: float) -> float:
        return (x - self.x_surface) / self.per_nm

    def water_angle(self, i: int) -> float:
        """Direction from O to the H pair: random → toward the metal (π) for near waters."""
        near = math.exp(-self.nm_of(self.w_home[i, 0]) / 1.6)
        w = float(np.clip(self.orient(), 0, 1)) * near
        a, b = self.w_rand[i], PI
        d = (b - a + PI) % (2 * PI) - PI
        return a + d * w

    def refresh(self) -> None:
        for mark in self.minus:
            mark.set_opacity(float(np.clip(self.charge(), 0, 1)))
        for i, wat in enumerate(self.waters):
            o, h1, h2 = wat
            ang = self.water_angle(i)
            p = np.array([*self.w_home[i], 0.0])
            o.move_to(p)
            for h, s in ((h1, 1), (h2, -1)):
                a = ang + s * np.radians(52)
                h.move_to(p + 0.13 * np.array([np.cos(a), np.sin(a), 0]))
        g = pm.ease(self.gather())
        for ion, a, b in zip(self.cations, self.c_start, self.c_final):
            ion.move_to([*(a + (b - a) * g), 0.0])
        d = pm.ease(self.diffuse())
        for ion, a, b in zip(self.d_cations, self.d_start, self.d_final):
            ion.move_to([*(a + (b - a) * d), 0.0])
            ion.set_opacity(min(1.0, 1.6 * d))
        f = float(np.clip(self.bands(), 0, 1))
        self.compact_band.set_fill(opacity=self._band_base[0] * f)
        for s, base in zip(self.diffuse_band, self._band_base[1:]):
            s.set_fill(opacity=base * f)


class PotentialProfile(VGroup):
    """φ(x) under the cross-section, on the same x scale; the bulk solution is the zero reference."""

    def __init__(self, view: DoubleLayerView, *, y_length: float = 2.1, at_y: float = -2.2,
                 models: Sequence[tuple[pm.DoubleLayer, str]] = ((pm.DOUBLE_LAYER, cfg.ZINC),)) -> None:
        super().__init__()
        lo, hi = view.nm_of(view.left), view.nm_of(view.right - 0.4)
        x_len = (view.right - 0.4) - view.left
        self.axes = Axes(x_range=[lo, hi, 1], y_range=[0, 1.15, 0.5], x_length=x_len, y_length=y_length,
                         axis_config={"stroke_color": cfg.MUTED, "stroke_width": 3, "include_ticks": False,
                                      "tip_width": 0.2, "tip_height": 0.2}, tips=True)
        self.axes.shift([view.left - self.axes.c2p(lo, 0)[0], at_y - self.axes.c2p(lo, 0)[1], 0])
        self.view = view
        name = eq(r"\varphi", cfg.FONT["label"], cfg.VOLTAGE).next_to(self.axes.y_axis.get_end(), RIGHT, buff=0.15)
        dist = txt("distance from the metal", cfg.FONT["tiny"], cfg.MUTED)
        dist.next_to(self.axes.x_axis.get_end(), UP, buff=0.12).align_to(self.axes.x_axis.get_end(), RIGHT)
        zero = txt("bulk = 0", cfg.FONT["tiny"], cfg.MUTED).next_to(self.axes.c2p(hi, 0), UP, buff=0.12).shift(LEFT * 3.0)
        surface = DashedLine(self.axes.c2p(0, 0), self.axes.c2p(0, 1.1), color=cfg.MUTED, stroke_width=2, dash_length=0.1)
        self.add(self.axes, name, dist, surface)
        self.zero_label, self.dist_label, self.name = zero, dist, name
        self.curves = VGroup()
        for model, color in models:
            self.curves.add(self.curve(model, color))

    def curve(self, model: pm.DoubleLayer, color: str) -> VGroup:
        lo, hi = self.axes.x_range[0], self.axes.x_range[1]
        xs = np.concatenate([np.linspace(lo, 0, 10), np.linspace(1e-3, model.compact, 12),
                             np.linspace(model.compact, hi, 90)])
        pts = [self.axes.c2p(x, model.phi(x)) for x in xs]
        core = VMobject(stroke_color=color, stroke_width=6, fill_opacity=0).set_points_as_corners(pts)
        glow = core.copy().set_stroke(color, width=18, opacity=0.14)
        decorative(glow)
        group = VGroup(glow, core)
        group.core, group.model = core, model
        return group


# ----------------------------------------------------------------------------
# Scene 05 — a mountain measured from sea level
# ----------------------------------------------------------------------------


def mountain(at=ORIGIN, height: float = 3.0, width: float = 5.0) -> VGroup:
    c = np.asarray(at, dtype=float)
    base = c[1]
    peaks = [[-0.5, 0.0], [-0.34, 0.42], [-0.2, 0.3], [0.02, 1.0], [0.16, 0.72], [0.3, 0.8], [0.5, 0.0]]
    pts = [[c[0] + px * width, base + py * height, 0] for px, py in peaks]
    rock = Polygon(*pts, stroke_color="#9FB4C6", stroke_width=3, fill_color="#3C5368", fill_opacity=1)
    snow = Polygon(pts[3], [pts[3][0] - 0.38, pts[3][1] - 0.6, 0], [pts[3][0] - 0.1, pts[3][1] - 0.45, 0],
                   [pts[3][0] + 0.12, pts[3][1] - 0.62, 0], [pts[3][0] + 0.32, pts[3][1] - 0.5, 0],
                   stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.9)
    sea = Rectangle(width=width + 1.6, height=0.5, stroke_width=0, fill_color=cfg.BLUE, fill_opacity=0.35)
    sea.move_to([c[0], base - 0.25, 0])
    level = DashedLine([c[0] - width / 2 - 0.8, base, 0], [c[0] + width / 2 + 0.8, base, 0], color=cfg.CYAN,
                       stroke_width=3, dash_length=0.14)
    group = VGroup(sea, rock, snow, level)
    group.peak, group.base_y, group.level = np.array(pts[3]), base, level
    return group


# ----------------------------------------------------------------------------
# Scene 06 — the electrochemical series on a horizontal scale
# ----------------------------------------------------------------------------

COUPLE_TEX = {
    "Mg": r"\mathrm{Mg^{2+}/Mg}", "Zn": r"\mathrm{Zn^{2+}/Zn}", "Fe": r"\mathrm{Fe^{2+}/Fe}",
    "H": r"\mathrm{H^{+}/H_2}", "Cu": r"\mathrm{Cu^{2+}/Cu}", "Ag": r"\mathrm{Ag^{+}/Ag}",
}
COUPLE_COLOR = {"Mg": cfg.MAGNESIUM, "Zn": cfg.ZINC, "Fe": cfg.IRON, "H": cfg.PLATINUM, "Cu": cfg.COPPER,
                "Ag": cfg.SILVER}


class SeriesScale(VGroup):
    """A linear volt scale, left to right, with one mark per couple (``pm.E_STD``)."""

    def __init__(self, keys: Sequence[str] = pm.SERIES, *, lo: float = -2.6, hi: float = 1.05, width: float = 12.6,
                 at=ORIGIN, above: Sequence[str] = ("Mg", "H", "Ag")) -> None:
        super().__init__()
        # Never self.width: that is Mobject's bounding-box width, and setting it rescales.
        self.lo, self.hi, self.span = lo, hi, width
        self.origin = np.asarray(at, dtype=float)
        axis = Arrow(self.point(lo) + LEFT * 0.1, self.point(hi) + RIGHT * 0.35, buff=0, stroke_width=4,
                     color=cfg.MUTED, max_tip_length_to_length_ratio=0.03)
        name = eq(r"E^\circ\,/\,\mathrm{V}", cfg.FONT["label"], cfg.VOLTAGE).next_to(axis.get_end(), DOWN, buff=0.25)
        self.add(axis, name)
        self.axis, self.name = axis, name
        self.marks: dict[str, VGroup] = {}
        for key in keys:
            self.marks[key] = self.mark(key, key in above)

    def x_of(self, value: float) -> float:
        return float(self.point(value)[0])

    def point(self, value: float) -> np.ndarray:
        f = (value - self.lo) / (self.hi - self.lo)
        return self.origin + np.array([-self.span / 2 + f * self.span, 0.0, 0.0])

    def mark(self, key: str, up: bool) -> VGroup:
        e = pm.E_STD[key]
        p = self.point(e)
        side = UP if up else DOWN
        tick = Line(p, p + side * 0.55, stroke_color=COUPLE_COLOR[key], stroke_width=4)
        dot = Dot(p, radius=0.12, color=COUPLE_COLOR[key])
        couple = eq(COUPLE_TEX[key], cfg.FONT["small"], cfg.WHITE).next_to(tick, side, buff=0.12)
        value = txt(rd.signed(e, 2) + " V", cfg.FONT["small"], COUPLE_COLOR[key]).next_to(couple, side, buff=0.12)
        group = VGroup(tick, dot, couple, value)
        group.dot, group.couple, group.value, group.e, group.key = dot, couple, value, e, key
        return group

    def ring(self, key: str, color: str) -> VGroup:
        dot = self.marks[key].dot
        core = Circle(radius=0.32, stroke_color=color, stroke_width=6).move_to(dot)
        glow = Circle(radius=0.32, stroke_color=color, stroke_width=18, stroke_opacity=0.2).move_to(dot)
        return VGroup(glow, core)


# ----------------------------------------------------------------------------
# Scenes 11 / 12 / 16 — the Nernst line, E against log Q
# ----------------------------------------------------------------------------


class NernstPlot(VGroup):
    """E = E° − (0.05916/n) log₁₀ Q for ``cell``, log Q from ``lo`` to ``hi``.

    The axes are drawn over u = log Q − lo (so the E axis sits at the left);
    ``point(log_q)`` gives the screen point on the line."""

    def __init__(self, cell: pm.Cell = pm.DANIELL, *, at=ORIGIN, lo: int = -4, hi: int = 4, e_lo: float = 0.96,
                 e_hi: float = 1.24, x_length: float = 6.6, y_length: float = 4.2) -> None:
        super().__init__()
        self.cell, self.lo, self.hi = cell, lo, hi
        self.axes = plot_axes((0, hi - lo, 1), (e_lo, e_hi, 0.05), x_length=x_length, y_length=y_length, at=at,
                              x_label=r"\log_{10} Q", y_label=r"E\,/\,\mathrm{V}", x_color=cfg.QUOTIENT,
                              y_color=cfg.VOLTAGE, y_ticks=(1.0, 1.1, 1.2))
        ticks = VGroup()
        for v in range(lo, hi, 2):           # the last value sits under the axis tip and its label
            p = self.axes.c2p(v - lo, e_lo)
            ticks.add(Line(p + DOWN * 0.08, p + UP * 0.08, stroke_color=cfg.MUTED, stroke_width=2.5),
                      txt(rd.signed(v) if v else "0", 28, cfg.MUTED).next_to(p, DOWN, buff=0.14))
        self.x_ticks = ticks
        grid = VGroup(*[DashedLine(self.axes.c2p(0, y), self.axes.c2p(hi - lo, y), color=cfg.GRID, stroke_width=1.5,
                                   dash_length=0.08).set_opacity(0.6) for y in (1.0, 1.1, 1.2)])
        decorative(grid)
        self.line = curve_on(self.axes, lambda u: cell.nernst_shortcut(10 ** (u + lo)), 0, hi - lo, cfg.VOLTAGE, width=6)
        self.add(grid, self.axes, ticks, self.line)

    def e(self, log_q: float) -> float:
        return self.cell.nernst_shortcut(10 ** log_q)

    def point(self, log_q: float) -> np.ndarray:
        return self.axes.c2p(log_q - self.lo, self.e(log_q))

    def marker(self, log_q: float, color: str = cfg.GOLD, label: bool = True, side=UP) -> VGroup:
        dot = Dot(self.point(log_q), radius=0.12, color=color)
        glow = Dot(self.point(log_q), radius=0.24, color=color).set_opacity(0.25)
        group = VGroup(glow, dot)
        if label:
            tag = txt(rd.fixed(round(self.e(log_q), 3), 3) + " V", cfg.FONT["small"], color).next_to(dot, side, buff=0.2)
            group.add(tag)
            group.tag = tag
        group.dot = dot
        return group


# ----------------------------------------------------------------------------
# Scene 12 — small beakers whose dot count shows concentration (schematic)
# ----------------------------------------------------------------------------


def dots_for(conc: float) -> int:
    """Schematic dot count for a concentration in mol/L (a log scale: 0.001 → 4, 0.1 → 28)."""
    return int(round(4 + 12 * math.log10(conc / 0.001)))


class MiniBeaker(VGroup):
    """A projected glass beaker with seeded marks showing solution composition."""

    def __init__(self, at, color: str, count: Callable[[], float], *, max_count: int = 40, width: float = 2.2,
                 height: float = 2.3, seed: int = 5) -> None:
        super().__init__()
        stage = Stage(at=at, yaw=.18, pitch=.23, distance=22)
        beaker = Beaker(stage, [0, -height/2, 0], radius=width*.47, height=height, level=.76*height,
                        liquid_color=color)
        rng = np.random.default_rng(seed)
        spots, scales, _ = stage.project(beaker.inside(disc_samples(max_count, rng)))
        self.dots = VGroup(*[Dot(pos, radius=.067*size, color=mu.mix(color, cfg.WHITE, .15))
                             for pos, size in zip(spots, scales)])
        self.count, self.liquid = count, beaker.back.liquid
        self.add(beaker.back.mob, self.dots, beaker.front.mob)
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def shown(self) -> int:
        return int(np.clip(round(self.count()), 0, len(self.dots)))

    def refresh(self) -> None:
        n = self.shown()
        for i, d in enumerate(self.dots):
            d.set_opacity(1.0 if i < n else 0.0)
        self.liquid.set_fill(opacity=0.08 + 0.32 * n / len(self.dots))


# ----------------------------------------------------------------------------
# Scene 13 — Gibbs energy against reaction extent (illustrative shape)
# ----------------------------------------------------------------------------


class GibbsPlot(VGroup):
    """G(ξ) from ``pm.GIBBS`` with a marker at ``xi()``, its tangent, and the slope as a voltage."""

    def __init__(self, xi: Callable[[], float], *, at=ORIGIN, x_length: float = 6.6, y_length: float = 4.0) -> None:
        super().__init__()
        G = pm.GIBBS
        self.model, self.xi = G, xi
        gs = [G.g(x) for x in np.linspace(0.001, 0.999, 200)]
        self.g0, top = min(gs) - 0.25, max(gs) + 0.35
        self.axes = plot_axes((0, 1, 0.5), (0, top - self.g0, 1), x_length=x_length, y_length=y_length, at=at,
                              x_label=r"\xi", y_label=r"G", x_color=cfg.MUTED, y_color=cfg.GIBBS)
        self.curve = curve_on(self.axes, lambda x: G.g(x) - self.g0, 0.004, 0.996, cfg.GIBBS, width=6)
        self.ball = VGroup(Dot(radius=0.24, color=cfg.GOLD).set_opacity(0.25), Dot(radius=0.13, color=cfg.GOLD))
        self.tangent = Line(ORIGIN, RIGHT, stroke_color=cfg.VOLTAGE, stroke_width=6)
        self.add(self.axes, self.curve, self.tangent, self.ball)
        self.add_updater(lambda m: m.refresh())
        self.refresh()

    def point(self, x: float) -> np.ndarray:
        return self.axes.c2p(x, self.model.g(x) - self.g0)

    def refresh(self) -> None:
        x = float(np.clip(self.xi(), 0.01, 0.99))
        p = self.point(x)
        self.ball.move_to(p)
        h = 0.09
        a = self.axes.c2p(x - h, self.model.g(x) - self.g0 - self.model.slope(x) * h)
        b = self.axes.c2p(x + h, self.model.g(x) - self.g0 + self.model.slope(x) * h)
        d = (b - a) / max(np.linalg.norm(b - a), 1e-6)
        self.tangent.put_start_and_end_on(p - d * 0.85, p + d * 0.85)


# ----------------------------------------------------------------------------
# Scene 14 — a ruler of powers of ten
# ----------------------------------------------------------------------------


class LogRuler(VGroup):
    """Ticks at 10⁰ … 10^``top``, one per factor of ten; ``fill`` (0 … 1) grows a bar to ``value``."""

    def __init__(self, value: float, *, top: int = 38, at=ORIGIN, width: float = 12.4) -> None:
        super().__init__()
        self.value, self.top, self.span = value, top, width
        self.origin = np.asarray(at, dtype=float)
        base = Line(self.x(0), self.x(top), stroke_color=cfg.MUTED, stroke_width=3)
        ticks = VGroup()
        labels = VGroup()
        for i in range(top + 1):
            long = i % 10 == 0
            ticks.add(Line(self.x(i), self.x(i) + UP * (0.36 if long else 0.18), stroke_color=cfg.MUTED,
                           stroke_width=3 if long else 2))
            if long:
                labels.add(eq(rf"10^{{{i}}}", cfg.FONT["tiny"], cfg.MUTED).next_to(self.x(i), DOWN, buff=0.18))
        self.fill = Knob(0.0)
        bar = Rectangle(width=0.01, height=0.22, stroke_width=0, fill_color=cfg.QUOTIENT, fill_opacity=0.9)
        self.bar = bar
        self.add(base, ticks, labels, bar)
        self.ticks, self.labels = ticks, labels
        bar.add_updater(lambda _m: self.refresh())
        self.refresh()

    def x(self, power: float) -> np.ndarray:
        return self.origin + np.array([-self.span / 2 + power / self.top * self.span, 0.0, 0.0])

    def refresh(self, _m=None) -> None:
        end = self.value * float(np.clip(self.fill(), 0, 1))
        w = max(self.x(end)[0] - self.x(0)[0], 0.01)
        self.bar.stretch_to_fit_width(w).move_to(self.x(0) + RIGHT * w / 2 + UP * 0.11)




def reading_panel(value: Callable[[], float], decimals: int = 2, *, at=ORIGIN, title: str = "voltmeter",
                  unit: str = "V", color: str = cfg.VOLTAGE, signed: bool = False, width: float = 3.2) -> VGroup:
    """A big, phone-readable meter display beside a 3D cell: a title over live digits (model values only)."""
    box = RoundedRectangle(width=width, height=1.75, corner_radius=0.18, stroke_color=color, stroke_width=3,
                           fill_color=cfg.PANEL_2, fill_opacity=0.95).move_to(at)
    head = txt(title, cfg.FONT["tiny"], cfg.MUTED).move_to(box.get_top() + DOWN * 0.36)
    digits = _Digits(cfg.FONT["title"], color, width - 0.4)
    anchor = box.get_center() + DOWN * 0.22

    def build():
        v = value()
        body = rd.signed(v, decimals) if signed else rd.fixed(v, decimals)
        return digits(f"{body} {unit}").move_to(anchor)

    number = always_redraw(build)
    group = VGroup(box, head, number)
    group.box, group.number = box, number
    return group


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace",
                                                                     "math", "_Digits"]
