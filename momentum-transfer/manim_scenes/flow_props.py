"""Props for the lesson: graphs, pipes, plates, gauges, trains and molecules.

Every prop maps the model to the screen through one function, so
``utils.visual_contract_audit`` can check a drawing against
``utils.momentum_models`` without rendering anything:

* ``Graph.p(x, y)`` for every plot;
* ``PipeView.p(xf, s)`` for a pipe in cut-away (xf along the pipe in [0, 1],
  s = r/R across it in [−1, 1]); its velocity arrows and tracers read the
  same profile function;
* ``PlateView.p(xf, eta)`` for the sliding-plate film (eta = y/h in [0, 1]).

Colour = quantity (see ``config.py``): velocity gold, momentum flux orange,
pressure blue, balanced forces green, viscosity and molecules periwinkle,
geometry teal, the Reynolds number cyan, eddies purple, heat coral.
"""

from __future__ import annotations

from manim_scenes.common import *
from utils.momentum_data import fixed, grouped


# ----------------------------------------------------------------------------
# A function graph
# ----------------------------------------------------------------------------

class Graph:
    """Axes for y = f(x): ``origin`` is where (0, 0) sits on screen; units are screen units per 1."""

    def __init__(self, origin=ORIGIN, x_unit: float = 1.0, y_unit: float = 1.0, x_range=(-4, 4), y_range=(-2, 3), *,
                 x_label: str = "x", y_label: str = "y", x_ticks: Sequence[float] = (), y_ticks: Sequence[float] = (),
                 grid: bool = True, tick_size: int = 30, label_color: str = cfg.MUTED, axis_color: str = cfg.MUTED,
                 tick_tex: dict | None = None, y_tick_tex: dict | None = None) -> None:
        self.origin = np.array(origin, dtype=float)
        self.xu, self.yu = float(x_unit), float(y_unit)
        self.x_range, self.y_range = tuple(x_range), tuple(y_range)
        x0, x1 = self.x_range
        y0, y1 = self.y_range
        self.grid = VGroup()
        if grid:
            for x in range(int(np.ceil(x0)), int(np.floor(x1)) + 1):
                if x:
                    self.grid.add(Line(self.p(x, y0), self.p(x, y1), stroke_color=cfg.GRID, stroke_width=1.4,
                                       stroke_opacity=0.45))
            for y in range(int(np.ceil(y0)), int(np.floor(y1)) + 1):
                if y:
                    self.grid.add(Line(self.p(x0, y), self.p(x1, y), stroke_color=cfg.GRID, stroke_width=1.4,
                                       stroke_opacity=0.45))
        self.grid.set_z_index(-1)
        self.x_axis = Arrow(self.p(x0 - 0.1 / self.xu, 0), self.p(x1 + 0.35 / self.xu, 0), buff=0,
                            stroke_color=axis_color, stroke_width=3.2, tip_length=0.22,
                            max_tip_length_to_length_ratio=0.05)
        self.y_axis = Arrow(self.p(0, y0 - 0.1 / self.yu), self.p(0, y1 + 0.35 / self.yu), buff=0,
                            stroke_color=axis_color, stroke_width=3.2, tip_length=0.22,
                            max_tip_length_to_length_ratio=0.07)
        self.axes = VGroup(self.x_axis, self.y_axis)
        self.names = VGroup()
        if x_label:
            self.names.add(eq(x_label, cfg.FONT["small"], label_color).next_to(self.x_axis.get_end(), DOWN, buff=0.14)
                           .align_to(self.x_axis.get_end(), RIGHT))
        if y_label:
            self.names.add(eq(y_label, cfg.FONT["small"], label_color).next_to(self.y_axis.get_end(), LEFT, buff=0.16)
                           .align_to(self.y_axis.get_end(), UP))
        self.ticks = VGroup()
        tick_tex = tick_tex or {}
        for x in x_ticks:
            mark = Line(self.p(x, 0) + DOWN * 0.08, self.p(x, 0) + UP * 0.08, stroke_color=cfg.MUTED, stroke_width=3)
            label = tick_tex.get(x, fixed(x, 0 if float(x).is_integer() else 1))
            self.ticks.add(mark, eq(label, tick_size / MATH_SCALE, cfg.MUTED).next_to(mark, DOWN, buff=0.1))
        for y in y_ticks:
            mark = Line(self.p(0, y) + LEFT * 0.08, self.p(0, y) + RIGHT * 0.08, stroke_color=cfg.MUTED, stroke_width=3)
            label = (y_tick_tex or {}).get(y, fixed(y, 0 if float(y).is_integer() else 1))
            self.ticks.add(mark, eq(label, tick_size / MATH_SCALE, cfg.MUTED).next_to(mark, LEFT, buff=0.1))
        self.group = VGroup(self.grid, self.axes, self.names, self.ticks)

    # --- geometry -------------------------------------------------------------------------------------------------
    def p(self, x: float, y: float = 0.0) -> np.ndarray:
        return self.origin + np.array([x * self.xu, y * self.yu, 0.0])

    def xy(self, point) -> tuple[float, float]:
        d = np.asarray(point, dtype=float) - self.origin
        return float(d[0] / self.xu), float(d[1] / self.yu)

    def inside(self, y: float, margin: float = 0.0) -> bool:
        return self.y_range[0] - margin <= y <= self.y_range[1] + margin

    # --- drawing --------------------------------------------------------------------------------------------------
    def path(self, f: Callable, x0: float, x1: float, samples: int = 240, margin: float = 0.25) -> VMobject:
        """A polyline y = f(x), broken where it leaves the y range (no clamped flat edges)."""
        xs = np.linspace(x0, x1, samples)
        ys = np.asarray(f(xs), dtype=float) if _vectorised(f) else np.array([f(x) for x in xs])
        lo, hi = self.y_range[0] - margin, self.y_range[1] + margin
        line = VMobject(fill_opacity=0)
        run: list[np.ndarray] = []
        for x, y in zip(xs, ys):
            if np.isfinite(y) and lo <= y <= hi:
                run.append(self.p(x, y))
            else:
                if len(run) > 1:
                    line.start_new_path(run[0])
                    line.add_points_as_corners(run[1:])
                run = []
        if len(run) > 1:
            line.start_new_path(run[0])
            line.add_points_as_corners(run[1:])
        return line

    def curve(self, f: Callable, x0: float, x1: float, color: str, width: float = 6, *, samples: int = 240,
              glow: bool = True, opacity: float = 1.0) -> VGroup:
        core = self.path(f, x0, x1, samples).set_stroke(color, width=width, opacity=opacity)
        group = VGroup()
        if glow:
            group.add(core.copy().set_stroke(color, width=width * 3.0, opacity=0.13 * opacity))
        group.add(core)
        group.core = core
        return group

    def live_curve(self, build: Callable[[], tuple], color: str, width: float = 6, glow: bool = True,
                   samples: int = 240) -> VGroup:
        """A curve rebuilt every frame from ``build() -> (f, x0, x1)``."""
        def make():
            f, x0, x1 = build()
            return self.curve(f, x0, x1, color, width, samples=samples, glow=glow)
        return live(VGroup(), make)

    def dot(self, x: float, y: float, color: str = cfg.ANCHOR, radius: float = 0.1) -> VGroup:
        return glow_dot(self.p(x, y), color, radius)

    def tangent_tip(self, x: float, y: float, slope: float, half: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
        return self.p(x - half, y - slope * half), self.p(x + half, y + slope * half)


def _vectorised(f: Callable) -> bool:
    try:
        out = f(np.array([0.1, 0.2]))
        return np.shape(out) == (2,)
    except Exception:  # noqa: BLE001
        return False



# ----------------------------------------------------------------------------
# A pipe in cut-away
# ----------------------------------------------------------------------------


class PipeView:
    """A horizontal pipe seen in section: walls above and below, liquid between.

    ``p(xf, s)``: xf ∈ [0, 1] along the pipe, s = r/R ∈ [−1, 1] across it
    (s = +1 the upper wall). ``half`` is the screen radius."""

    def __init__(self, center=ORIGIN, length: float = 10.0, half: float = 1.0, wall: float = 0.16) -> None:
        self.c = np.array(center, dtype=float)
        self.length, self.half, self.wall = float(length), float(half), float(wall)

    def p(self, xf: float, s: float = 0.0) -> np.ndarray:
        return self.c + np.array([(xf - 0.5) * self.length, s * self.half, 0.0])

    def s_of(self, point) -> float:
        return float((np.asarray(point, dtype=float)[1] - self.c[1]) / self.half)

    def walls(self, color: str = cfg.WALL, hatch: bool = True) -> VGroup:
        group = VGroup()
        for sign in (1, -1):
            y = self.c[1] + sign * (self.half + self.wall / 2)
            slab = Rectangle(width=self.length, height=self.wall, stroke_color=mu.mix(color, cfg.WHITE, 0.3),
                             stroke_width=2, fill_color=color, fill_opacity=0.85).move_to([self.c[0], y, 0])
            group.add(slab)
            if hatch:
                lines = VGroup()
                x0 = self.c[0] - self.length / 2
                count = int(self.length / 0.32)
                for k in range(count):
                    x = x0 + (k + 0.5) * self.length / count
                    lines.add(Line([x - 0.09, y - self.wall * 0.38, 0], [x + 0.09, y + self.wall * 0.38, 0],
                                   stroke_color=cfg.WALL_DARK, stroke_width=1.6))
                group.add(lines)
        return group

    def fluid(self, color: str = cfg.LIQUID_FILL, opacity: float = 0.38) -> Rectangle:
        return Rectangle(width=self.length, height=2 * self.half, stroke_width=0, fill_color=color,
                         fill_opacity=opacity).move_to(self.c)

    def body(self, color: str = cfg.LIQUID_FILL) -> VGroup:
        group = VGroup(self.fluid(color), self.walls())
        group.fluid, group.walls = group[0], group[1]
        return group

    def tip(self, xf: float, s: float, frac: Callable[[float], float], reach: float) -> np.ndarray:
        return self.p(xf, s) + RIGHT * reach * float(frac(s))

    def profile(self, frac: Callable[[float], float], reach: float, xf: float = 0.3, n: int = 9,
                color: str = cfg.VEL, curve: bool = True, edge: float = 0.9) -> VGroup:
        """Velocity arrows across the section at ``xf``: length = reach · u(s)/u_max."""
        arrows = VGroup()
        for s in np.linspace(-edge, edge, n):
            if frac(s) * reach > 0.12:
                arrows.add(VecArrow(self.p(xf, s), self.tip(xf, s, frac, reach), color, width=0.055, tip_len=0.17,
                                    glow=False, live=False))
        group = VGroup(Line(self.p(xf, -1), self.p(xf, 1), stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.6),
                       arrows)
        if curve:
            pts = [self.tip(xf, s, frac, reach) for s in np.linspace(-1, 1, 81)]
            group.add(polyline(pts, color, 4))
        group.arrows = arrows
        return group

    def tracers(self, clock: Callable[[], float], frac: Callable[[float], float], speed: float, *, rows: int = 7,
                per_row: int = 7, seed: int = 0, color: str = cfg.WHITE, radius: float = 0.05,
                edge: float = 0.86) -> VGroup:
        """Small dots in rows across the section, each moving at speed·u(s)/u_max (screen units per second)."""
        rng = np.random.default_rng(cfg.SEED + seed)
        ss = np.linspace(-edge, edge, rows)
        dots, specs = VGroup(), []
        for s in ss:
            for x0 in rng.uniform(0, self.length, per_row):
                dots.add(Dot(radius=radius, color=color, fill_opacity=0.9))
                specs.append((float(s), float(x0)))
        left = self.c[0] - self.length / 2

        def place(group: VGroup) -> None:
            t = clock()
            for dot, (s, x0) in zip(group, specs):
                x = (x0 + speed * float(frac(s)) * t) % self.length
                dot.move_to([left + x, self.c[1] + s * self.half, 0])

        place(dots)
        dots.add_updater(place)
        dots.specs = specs
        return dots


def parabola(s):
    """Laminar profile u/u_max = 1 − s²."""
    return 1.0 - np.asarray(s, dtype=float) ** 2


def seventh(s):
    """Schematic turbulent mean profile u/u_max = (1 − |s|)^(1/7)."""
    return pm.SEVENTH.profile(np.abs(np.asarray(s, dtype=float)))


def disc_section(center, radius: float, color: str = cfg.LIQUID_FILL, rim: str = cfg.WALL) -> VGroup:
    """An end-on view of a pipe: liquid disc inside a steel ring."""
    liquid = Circle(radius=radius, stroke_width=0, fill_color=color, fill_opacity=0.55).move_to(center)
    ring = Circle(radius=radius + 0.06, stroke_color=rim, stroke_width=8, fill_opacity=0).move_to(center)
    return VGroup(liquid, ring)


# ----------------------------------------------------------------------------
# The sliding plates
# ----------------------------------------------------------------------------


class PlateView:
    """A liquid film between a still bottom plate (eta = 0) and a moving top plate (eta = 1)."""

    def __init__(self, center=ORIGIN, width: float = 8.0, height: float = 3.0, plate: float = 0.22) -> None:
        self.c = np.array(center, dtype=float)
        self.width, self.height, self.plate = float(width), float(height), float(plate)

    def p(self, xf: float, eta: float) -> np.ndarray:
        return self.c + np.array([(xf - 0.5) * self.width, (eta - 0.5) * self.height, 0.0])

    def film(self, color: str = cfg.LIQUID_FILL, opacity: float = 0.4) -> Rectangle:
        return Rectangle(width=self.width, height=self.height, stroke_width=0, fill_color=color,
                         fill_opacity=opacity).move_to(self.c)

    def bottom(self) -> VGroup:
        slab = Rectangle(width=self.width + 0.4, height=self.plate, stroke_color=cfg.WHITE, stroke_width=1.5,
                         fill_color=cfg.WALL_DARK, fill_opacity=1).move_to(self.p(0.5, 0) + DOWN * self.plate / 2)
        hatch = VGroup(*[Line([x - 0.1, slab.get_bottom()[1], 0], [x + 0.1, slab.get_top()[1], 0],
                              stroke_color=cfg.WALL, stroke_width=1.5)
                         for x in np.linspace(slab.get_left()[0] + 0.2, slab.get_right()[0] - 0.2, 22)])
        return VGroup(slab, hatch)

    def top(self, offset: Callable[[], float] | None = None, color: str = cfg.WALL) -> VGroup:
        """The moving plate; its stripes slide with ``offset()`` so its motion is visible."""
        slab = Rectangle(width=self.width + 0.4, height=self.plate, stroke_color=cfg.WHITE, stroke_width=1.5,
                         fill_color=color, fill_opacity=1).move_to(self.p(0.5, 1) + UP * self.plate / 2)
        marks = VGroup(*[Line(ORIGIN, UP * self.plate * 0.7, stroke_color=cfg.WALL_DARK, stroke_width=3)
                         for _ in range(14)])
        left, span = slab.get_left()[0] + 0.15, self.width + 0.1
        y = slab.get_center()[1]

        def place(group: VGroup) -> None:
            shift = offset() if offset is not None else 0.0
            for k, m in enumerate(group):
                x = left + (k * span / len(group) + shift) % span
                m.move_to([x, y, 0])

        place(marks)
        if offset is not None:
            marks.add_updater(place)
        group = VGroup(slab, marks)
        group.slab, group.marks = slab, marks
        return group

    def arrows(self, frac: Callable[[float], float], reach: float, xf: float = 0.32, n: int = 9,
               color: str = cfg.VEL) -> VGroup:
        """Live velocity arrows at ``n`` heights: length reach·u/V from ``frac(eta)``."""
        etas = np.linspace(0.06, 0.94, n)
        group = VGroup()
        for eta in etas:
            tail = self.p(xf, eta)
            group.add(VecArrow(tail, lambda e=eta, a=tail: a + RIGHT * reach * float(frac(e)), color, width=0.06,
                               tip_len=0.2, glow=False))
        group.etas = etas
        return group

    def curve(self, frac: Callable[[float], float], reach: float, xf: float = 0.32, color: str = cfg.VEL) -> VMobject:
        """The live profile line through the arrow tips."""
        def build():
            pts = [self.p(xf, e) + RIGHT * reach * float(frac(e)) for e in np.linspace(0, 1, 41)]
            return polyline(pts, color, 4)
        return live(VMobject(), build)


# ----------------------------------------------------------------------------
# Gauges, bars, readouts
# ----------------------------------------------------------------------------


class Gauge(VGroup):
    """A pressure dial: the needle sweeps from 210° (zero) to −30° (``top``)."""

    def __init__(self, at, value: Callable[[], float], top: float, radius: float = 0.55,
                 color: str = cfg.PRESSURE) -> None:
        super().__init__()
        at = np.asarray(at, dtype=float)
        self.at, self.value, self.top, self.radius = at, value, float(top), radius
        face = Circle(radius=radius, stroke_color=cfg.WALL, stroke_width=5, fill_color=cfg.PANEL,
                      fill_opacity=0.95).move_to(at)
        scale = Arc(radius=radius * 0.78, start_angle=210 * DEGREES, angle=-240 * DEGREES, arc_center=at,
                    stroke_color=color, stroke_width=5, stroke_opacity=0.7)
        ticks = VGroup()
        for k in range(7):
            a = (210 - 40 * k) * DEGREES
            d = np.array([np.cos(a), np.sin(a), 0])
            ticks.add(Line(at + d * radius * 0.62, at + d * radius * 0.78, stroke_color=cfg.MUTED, stroke_width=2))
        self.needle = Line(at, at + UP * radius * 0.7, stroke_color=cfg.RED, stroke_width=5)
        hub = Circle(radius=0.06, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1).move_to(at)
        self.add(face, scale, ticks, self.needle, hub)
        self.needle.add_updater(lambda m: m.put_start_and_end_on(self.at, self.tip()))

    def angle(self) -> float:
        frac = float(np.clip(self.value() / self.top, 0, 1))
        return (210 - 240 * frac) * DEGREES

    def tip(self) -> np.ndarray:
        a = self.angle()
        return self.at + np.array([np.cos(a), np.sin(a), 0]) * self.radius * 0.7


def hbar(length: float, color: str, height: float = 0.42, opacity: float = 0.85) -> Rectangle:
    """A horizontal bar grown from its left edge (use GrowFromEdge(bar, LEFT))."""
    return Rectangle(width=max(length, 0.02), height=height, stroke_color=color, stroke_width=2,
                     fill_color=color, fill_opacity=opacity)


def vbar(height: float, color: str, width: float = 0.8, opacity: float = 0.85) -> Rectangle:
    return Rectangle(width=width, height=max(height, 0.02), stroke_color=color, stroke_width=2,
                     fill_color=color, fill_opacity=opacity)


def tag(latex: str, color: str, size: int | None = None) -> MathTex:
    return eq(latex, size or cfg.FONT["label"], color)


def given(latex: str, color: str, size: int | None = None) -> VGroup:
    """A given value on a dark pill, to sit on a prop."""
    return eq_chip(latex, color, size or cfg.FONT["small"])


# ----------------------------------------------------------------------------
# Trains (scene 03)
# ----------------------------------------------------------------------------


def train_car(color: str, width: float = 2.3, height: float = 0.72) -> VGroup:
    body = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=mu.mix(color, cfg.WHITE, 0.4),
                            stroke_width=2, fill_color=color, fill_opacity=0.95)
    windows = VGroup(*[RoundedRectangle(width=0.34, height=0.24, corner_radius=0.05, stroke_width=0,
                                        fill_color=cfg.BG, fill_opacity=0.85) for _ in range(4)])
    windows.arrange(RIGHT, buff=0.18).move_to(body).shift(UP * 0.08)
    wheels = VGroup(*[Circle(radius=0.11, stroke_color=cfg.MUTED, stroke_width=3, fill_color=cfg.WALL_DARK,
                             fill_opacity=1) for _ in range(2)])
    wheels.arrange(RIGHT, buff=width * 0.55).next_to(body, DOWN, buff=-0.06)
    return VGroup(body, windows, wheels)


class TrainLine(VGroup):
    """An endless train on a track at height ``y``: cars scroll right with ``offset()``.

    Cars wrap round a span wider than the camera, so none pops in view."""

    SPAN = 20.0

    def __init__(self, y: float, offset: Callable[[], float], color: str, cars: int = 7, gap: float = 0.5) -> None:
        super().__init__()
        self.y, self.offset = y, offset
        track = Line([-9.0, y - 0.48, 0], [9.0, y - 0.48, 0], stroke_color=cfg.MUTED, stroke_width=4)
        sleepers = VGroup(*[Line([x, y - 0.56, 0], [x, y - 0.4, 0], stroke_color=cfg.WALL_DARK, stroke_width=4)
                            for x in np.arange(-8.8, 8.9, 0.45)])
        self.cars = VGroup(*[train_car(color) for _ in range(cars)])
        self.pitch = self.SPAN / cars
        self.add(sleepers, track, self.cars)
        self.cars.add_updater(lambda m: self.place())
        self.place()

    def car_x(self, k: int) -> float:
        return (k * self.pitch + self.offset()) % self.SPAN - self.SPAN / 2

    def place(self) -> None:
        for k, car in enumerate(self.cars):
            car.move_to([self.car_x(k), self.y, 0])


# ----------------------------------------------------------------------------
# Molecules, eddies, people
# ----------------------------------------------------------------------------


def molecule(point, color: str = cfg.VISC, radius: float = 0.07) -> VGroup:
    return glow_dot(point, color, radius, reach=2.4)


def swirl(center, radius: float, color: str = cfg.EDDY, clockwise: bool = True, width: float = 5) -> VGroup:
    """A curved eddy arrow (most of a circle)."""
    sweep = -1.6 * PI if clockwise else 1.6 * PI
    return turn_arrow(center, radius, 0.3, sweep, color, width=width, tip=min(0.22, radius * 0.7))


def medallion(initials: str, name: str, when: str, color: str = cfg.GOLD) -> VGroup:
    ring = Circle(radius=0.85, stroke_color=color, stroke_width=6, fill_color=cfg.PANEL, fill_opacity=1)
    letters = txt(initials, 56, color).move_to(ring)
    caption_ = VGroup(txt(name, cfg.FONT["label"], cfg.WHITE), txt(when, cfg.FONT["small"], cfg.MUTED))
    caption_.arrange(DOWN, buff=0.12).next_to(ring, DOWN, buff=0.28)
    return VGroup(ring, letters, caption_)


def pump(at, radius: float = 0.62, angle: Callable[[], float] | None = None) -> VGroup:
    """A centrifugal pump icon: a casing with a turning impeller."""
    at = np.asarray(at, dtype=float)
    casing = Circle(radius=radius, stroke_color=cfg.WALL, stroke_width=7, fill_color=cfg.PANEL,
                    fill_opacity=1).move_to(at)
    blades = VGroup()

    def build_blades(m: VGroup) -> None:
        a0 = angle() if angle is not None else 0.0
        m.submobjects = []
        for k in range(6):
            a = a0 + k * TAU / 6
            m.add(Line(at, at + radius * 0.78 * np.array([np.cos(a), np.sin(a), 0]), stroke_color=cfg.BLUE,
                       stroke_width=5))

    build_blades(blades)
    if angle is not None:
        blades.add_updater(build_blades)
    hub = Circle(radius=0.1, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1).move_to(at)
    label = txt("pump", cfg.FONT["tiny"], cfg.MUTED).next_to(casing, DOWN, buff=0.16)
    group = VGroup(casing, blades, hub, label)
    group.blades = blades
    return group


def regime_color(re: float) -> str:
    return {"laminar": cfg.RE, "transitional": cfg.GOLD, "turbulent": cfg.EDDY}[pm.regime(re)]
