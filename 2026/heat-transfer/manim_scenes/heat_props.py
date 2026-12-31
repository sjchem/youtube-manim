"""Props for the heat-transfer lesson.

Every prop maps the model to the screen through one function, so
``utils.visual_contract_audit`` can check a drawing against
``utils.heat_models`` without rendering anything:

* ``Graph.p(x, y)`` for every plot (from Episode 1);
* ``temp_color(theta)`` paints a temperature fraction θ ∈ [0, 1] (cold → hot);
* ``Strip`` is a bar heated along its length by a live θ(s) (spoons, rods, walls);
* ``Lattice`` jiggles atoms with an amplitude set by the local θ;
* ``WallStack.p(x, T)`` places the layered exchanger wall and its temperature
  staircase; ``ResistanceBar.x_of(R)`` lays resistances end to end;
* ``PlateView`` (Episode 1) and ``BoundaryPlate.p(x, eta)`` for flat-plate layers;
* ``exchanger_stage()`` builds the projected 3D shell-and-tube exchanger.

Colour = quantity (see ``config.py``): heat coral, cold ice blue, temperature
orange, properties periwinkle, deposit amber, geometry teal, dimensionless
numbers cyan, resistance purple, velocity gold.
"""

from __future__ import annotations

from manim_scenes.common import *
from manim_scenes.stage3d import Body
from utils.heat_data import fixed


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


def molecule(point, color: str = cfg.VISC, radius: float = 0.07) -> VGroup:
    return glow_dot(point, color, radius, reach=2.4)


def swirl(center, radius: float, color: str = cfg.EDDY, clockwise: bool = True, width: float = 5) -> VGroup:
    """A curved eddy arrow (most of a circle)."""
    sweep = -1.6 * PI if clockwise else 1.6 * PI
    return turn_arrow(center, radius, 0.3, sweep, color, width=width, tip=min(0.22, radius * 0.7))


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




# ----------------------------------------------------------------------------
# Temperature colour
# ----------------------------------------------------------------------------

MID_WARM = "#E9C46A"


def temp_color(theta: float) -> str:
    """θ = 0 cold (ice blue) → θ = ½ warm (sand) → θ = 1 hot (coral)."""
    th = float(np.clip(theta, 0.0, 1.0))
    if th < 0.5:
        return mu.mix(cfg.COLD, MID_WARM, th / 0.5)
    return mu.mix(MID_WARM, cfg.HOT, (th - 0.5) / 0.5)


def colorbar(at, height: float = 3.0, width: float = 0.32, hot: str = "hot", cold: str = "cold") -> VGroup:
    """A vertical cold → hot key."""
    cells = VGroup(*[Rectangle(width=width, height=height / 24, stroke_width=0, fill_color=temp_color(k / 23),
                               fill_opacity=1) for k in range(24)]).arrange(UP, buff=0)
    frame = Rectangle(width=width, height=height, stroke_color=cfg.MUTED, stroke_width=1.5).move_to(cells)
    top = txt(hot, cfg.FONT["tiny"], cfg.HOT).next_to(frame, UP, buff=0.12)
    bottom = txt(cold, cfg.FONT["tiny"], cfg.COLD).next_to(frame, DOWN, buff=0.12)
    return VGroup(cells, frame, top, bottom).move_to(at)


def heat_arrow(tail, tip, width: float = 0.11, live: bool = True, color: str = cfg.HEAT) -> VecArrow:
    return VecArrow(tail, tip, color, width=width, tip_len=0.3, live=live)


# ----------------------------------------------------------------------------
# A strip heated along its length (spoons, rods, a wall seen edge-on)
# ----------------------------------------------------------------------------


class Strip(VGroup):
    """A bar from ``start`` along ``direction``; cell k shows θ(s_k), s ∈ [0, 1] along it.

    ``theta(s)`` may read live trackers; the cells recolour every frame."""

    def __init__(self, start, length: float, thickness: float, theta: Callable[[np.ndarray], np.ndarray], *,
                 direction=RIGHT, cells: int = 60, outline: str = cfg.MUTED, round_end: bool = False) -> None:
        super().__init__()
        self.start = np.asarray(start, dtype=float)
        self.dir = mu.unit(np.asarray(direction, dtype=float))
        self.length, self.thickness, self.theta = float(length), float(thickness), theta
        self.s = (np.arange(cells) + 0.5) / cells
        normal = np.array([-self.dir[1], self.dir[0], 0.0])
        self.cells = VGroup()
        step = self.length / cells
        for s in self.s:
            c = self.start + self.dir * s * self.length
            corners = [c + self.dir * step * 0.52 * a + normal * self.thickness / 2 * b for a, b in
                       ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            self.cells.add(Polygon(*corners, stroke_width=0, fill_opacity=1))
        a, b = self.start, self.start + self.dir * self.length
        self.frame = Polygon(a + normal * self.thickness / 2, b + normal * self.thickness / 2,
                             b - normal * self.thickness / 2, a - normal * self.thickness / 2,
                             stroke_color=outline, stroke_width=2, fill_opacity=0)
        self.add(self.cells, self.frame)
        self.recolor()
        self.cells.add_updater(lambda m: self.recolor())

    def point(self, s: float) -> np.ndarray:
        return self.start + self.dir * float(s) * self.length

    def recolor(self) -> None:
        values = np.asarray(self.theta(self.s), dtype=float)
        for cell, th in zip(self.cells, values):
            cell.set_fill(temp_color(th), opacity=1)


# ----------------------------------------------------------------------------
# A lattice of atoms whose jiggle follows the local temperature
# ----------------------------------------------------------------------------


class Lattice(VGroup):
    """``cols × rows`` atoms on a square grid; atom (i, j) jiggles with an
    amplitude ∝ √θ(x_i) (thermal motion) around its site, and is coloured by θ.

    ``theta(xf)`` takes the column fraction in [0, 1]; ``clock()`` drives the
    phases. Schematic: amplitudes are exaggerated, not to scale."""

    def __init__(self, center, cols: int, rows: int, spacing: float, theta: Callable[[np.ndarray], np.ndarray],
                 clock: Callable[[], float], *, radius: float = 0.1, amp: float = 0.13, seed: int = 0,
                 bonds: bool = True) -> None:
        super().__init__()
        rng = np.random.default_rng(cfg.SEED + seed)
        self.cols, self.rows, self.spacing = cols, rows, spacing
        self.theta, self.clock, self.amp = theta, clock, amp
        c = np.asarray(center, dtype=float)
        xs = (np.arange(cols) - (cols - 1) / 2) * spacing
        ys = (np.arange(rows) - (rows - 1) / 2) * spacing
        self.sites = np.array([[c[0] + x, c[1] + y, 0.0] for y in ys for x in xs])
        self.xf = np.array([i / max(cols - 1, 1) for _ in ys for i in range(cols)])
        n = len(self.sites)
        self.freq = rng.uniform(5.0, 9.0, (n, 2))
        self.phase = rng.uniform(0, TAU, (n, 2))
        self.atoms = VGroup(*[Circle(radius=radius, stroke_width=1.2, stroke_color=cfg.BG, fill_opacity=1)
                              for _ in range(n)])
        self.bonds = VGroup()
        self.pairs = []
        if bonds:
            for j in range(rows):
                for i in range(cols):
                    k = j * cols + i
                    if i + 1 < cols:
                        self.pairs.append((k, k + 1))
                    if j + 1 < rows:
                        self.pairs.append((k, k + cols))
            self.bonds = VGroup(*[Line(ORIGIN, RIGHT, stroke_color=cfg.MUTED, stroke_width=1.6, stroke_opacity=0.4)
                                  for _ in self.pairs])
        self.add(self.bonds, self.atoms)
        self.place()
        self.atoms.add_updater(lambda m: self.place())

    def positions(self) -> np.ndarray:
        t = self.clock()
        th = np.asarray(self.theta(self.xf), dtype=float)
        a = self.amp * np.sqrt(np.clip(th, 0, 1) + 0.04)
        dx = a * np.sin(self.freq[:, 0] * t + self.phase[:, 0])
        dy = a * np.sin(self.freq[:, 1] * t + self.phase[:, 1])
        return self.sites + np.column_stack([dx, dy, np.zeros_like(dx)])

    def place(self) -> None:
        pos = self.positions()
        th = np.asarray(self.theta(self.xf), dtype=float)
        for atom, p, value in zip(self.atoms, pos, th):
            atom.move_to(p).set_fill(temp_color(value), opacity=1)
        for line, (a, b) in zip(self.bonds, self.pairs):
            line.put_start_and_end_on(pos[a], pos[b])


# ----------------------------------------------------------------------------
# The layered exchanger wall and its temperature staircase (scenes 14–17)
# ----------------------------------------------------------------------------

LAYER_COLORS = {"hot film": cfg.HOT, "deposit": cfg.FOUL, "steel wall": cfg.STEEL, "cold film": cfg.COLD}
LAYER_WIDTH = {"hot film": 1.6, "deposit": 0.75, "steel wall": 0.75, "cold film": 1.6}   # schematic screen widths


class WallStack:
    """Layers from the hot fluid (left) to the cold fluid (right), drawn with
    schematic widths (``LAYER_WIDTH``, not to scale); temperatures map to height.

    ``p(x, T)``: x in screen units from the left edge of the stack; T in °C."""

    def __init__(self, wall: hm.Wall, left: float = -6.4, bottom: float = -2.6, height: float = 4.6,
                 t_lo: float = 15.0, t_hi: float = 85.0, bulk: float = 1.0) -> None:
        self.wall, self.left, self.bottom, self.height = wall, left, bottom, height
        self.t_lo, self.t_hi, self.bulk = t_lo, t_hi, bulk

    def p(self, x: float, temp: float) -> np.ndarray:
        y = self.bottom + self.height * (temp - self.t_lo) / (self.t_hi - self.t_lo)
        return np.array([self.left + x, y, 0.0])

    def edges(self) -> list[float]:
        """x of every interface: bulk hot | layers ... | bulk cold."""
        xs = [0.0, self.bulk]
        for layer in self.wall.layers:
            xs.append(xs[-1] + LAYER_WIDTH[layer.name])
        xs.append(xs[-1] + self.bulk)
        return xs

    @property
    def width(self) -> float:
        return self.edges()[-1]

    def bands(self, opacity: float = 0.32) -> VGroup:
        xs = self.edges()
        group = VGroup()
        top = self.p(0, self.t_hi)[1]
        for k, layer in enumerate(self.wall.layers):
            a, b = xs[k + 1], xs[k + 2]
            solid = layer.name in ("steel wall", "deposit")
            rect = Rectangle(width=b - a, height=top - self.bottom, stroke_width=0,
                             fill_color=LAYER_COLORS[layer.name], fill_opacity=0.85 if solid else opacity)
            rect.move_to([self.left + (a + b) / 2, (top + self.bottom) / 2, 0])
            group.add(rect)
        for k, color in ((0, cfg.HOT), (-1, cfg.COLD)):
            a, b = (xs[0], xs[1]) if k == 0 else (xs[-2], xs[-1])
            rect = Rectangle(width=b - a, height=top - self.bottom, stroke_width=0, fill_color=color,
                             fill_opacity=opacity * 0.6)
            rect.move_to([self.left + (a + b) / 2, (top + self.bottom) / 2, 0])
            group.add(rect)
        return group

    def points(self) -> list[np.ndarray]:
        """The staircase: flat in the bulk fluids, a straight drop across each layer."""
        xs, temps = self.edges(), self.wall.staircase()
        pts = [self.p(xs[0], temps[0])]
        for x, temp in zip(xs[1:-1], temps):
            pts.append(self.p(x, temp))
        pts.append(self.p(xs[-2], temps[-1]))
        pts.append(self.p(xs[-1], temps[-1]))
        return pts

    def staircase(self, color: str = cfg.TEMP, width: float = 6) -> VGroup:
        line = polyline(self.points(), color, width)
        glow = line.copy().set_stroke(color, width=width * 3, opacity=0.14)
        return VGroup(glow, line)

    def drop_span(self, name: str) -> tuple[np.ndarray, np.ndarray]:
        """Top and bottom of the temperature drop across one layer."""
        names = [layer.name for layer in self.wall.layers]
        k = names.index(name)
        temps, xs = self.wall.staircase(), self.edges()
        return self.p(xs[k + 2], temps[k]), self.p(xs[k + 2], temps[k + 1])


LAYER_SHORT = {"hot film": "hot film", "steel wall": "steel", "cold film": "cold film", "deposit": "deposit"}


def layer_names(stack: WallStack) -> VGroup:
    xs = stack.edges()
    top = stack.p(0, stack.t_hi)[1]
    group = VGroup()
    for k, layer in enumerate(stack.wall.layers):
        x = stack.left + (xs[k + 1] + xs[k + 2]) / 2
        label = txt(LAYER_SHORT[layer.name], cfg.FONT["small"], LAYER_COLORS[layer.name])
        y = {"steel wall": stack.bottom - 0.38, "deposit": top + 0.95}.get(layer.name, top + 0.35)
        label.move_to([x + (0.3 if layer.name == "deposit" else 0.0), y, 0])
        group.add(label)
    return group



class ResistanceBar:
    """Resistances laid end to end: length ∝ R (in m²·K/kW) from ``start``."""

    def __init__(self, start, unit: float, height: float = 0.62) -> None:
        self.start, self.unit, self.height = np.asarray(start, dtype=float), float(unit), float(height)

    def x_of(self, milli: float) -> float:
        return float(self.start[0] + self.unit * milli)

    def segments(self, wall: hm.Wall, order: Sequence[str] | None = None) -> VGroup:
        group = VGroup()
        cum = 0.0
        layers = {layer.name: layer for layer in wall.layers}
        for name in order or [layer.name for layer in wall.layers]:
            if name not in layers:
                continue
            r = layers[name].milli
            rect = Rectangle(width=max(self.unit * r, 0.035), height=self.height, stroke_color=cfg.BG, stroke_width=2,
                             fill_color=LAYER_COLORS[name], fill_opacity=0.92)
            rect.move_to([self.x_of(cum + r / 2), self.start[1], 0])
            rect.layer = name
            group.add(rect)
            cum += r
        group.total = cum
        return group


# ----------------------------------------------------------------------------
# A flat plate with its velocity and thermal boundary layers (scenes 11–12)
# ----------------------------------------------------------------------------


class BoundaryPlate:
    """A hot plate along y = ``y0`` from x0 to x0 + length; free stream above.

    Similarity: a layer of similarity height η sits at y = scale·η·√(xf),
    xf ∈ (0, 1] along the plate; ``scale`` maps η to screen units at the end."""

    def __init__(self, x0: float = -6.0, y0: float = -2.2, length: float = 11.0, scale: float = 0.3) -> None:
        self.x0, self.y0, self.length, self.scale = x0, y0, length, scale

    def p(self, xf: float, eta: float) -> np.ndarray:
        return np.array([self.x0 + xf * self.length, self.y0 + self.scale * eta * math.sqrt(max(xf, 0.0)), 0.0])

    def edge(self, eta99: float, color: str, width: float = 5, dashed: bool = False, cap: float = 9.0) -> VMobject:
        xs = np.linspace(0, 1, 90)
        pts = [self.p(x, eta99) for x in xs]
        pts = [np.array([q[0], min(q[1], self.y0 + cap), 0]) for q in pts]
        if dashed:
            group = VGroup(*[Line(pts[k], pts[k + 1], stroke_color=color, stroke_width=width)
                             for k in range(0, len(pts) - 1, 2)])
            return group
        return polyline(pts, color, width)

    def plate(self) -> VGroup:
        slab = Rectangle(width=self.length, height=0.22, stroke_color=mu.mix(cfg.HOT, cfg.WHITE, 0.3), stroke_width=2,
                         fill_color=cfg.HOT, fill_opacity=0.9)
        slab.move_to([self.x0 + self.length / 2, self.y0 - 0.11, 0])
        return slab


import math  # noqa: E402  (used by BoundaryPlate)


def thermal_bands(plate: BoundaryPlate, pr: float, cap: float = 9.0,
                  levels=(0.05, 0.2, 0.4, 0.6, 0.8), opacity: float = 0.2) -> VGroup:
    """Warm fluid over a plate: nested regions inside θ = level (computed Pohlhausen θ for ``pr``),
    each tinted temp_color(level); stacked, they shade from cool at the edge to hot at the wall."""
    e, th = hm.BLASIUS.theta_table(pr)
    xs = np.linspace(0, 1, 70)
    bands = VGroup()
    for level in levels:
        eta = float(np.interp(level, th[::-1], e[::-1]))
        top = [plate.p(x, eta) for x in xs[::-1]]
        top = [np.array([q[0], min(q[1], plate.y0 + cap), 0]) for q in top]
        pts = [plate.p(x, 0) for x in xs] + top
        bands.add(Polygon(*pts, stroke_width=0, fill_color=temp_color(level), fill_opacity=opacity))
    return bands


# ----------------------------------------------------------------------------
# The shell-and-tube exchanger (scenes 01, 18, 19, 20)
# ----------------------------------------------------------------------------

SHELL_HALF = 4.4      # half length of the shell (world units)
SHELL_R = 1.55
TUBE_R = 0.11


def tube_layout() -> list[tuple[float, float]]:
    """(y, z) of each tube: a hexagonal bundle inside the shell."""
    pts = []
    pitch = 0.62
    for row in range(-3, 4):
        y = row * pitch * math.sqrt(3) / 2
        offset = 0.5 * pitch if row % 2 else 0.0
        for k in range(-4, 5):
            z = k * pitch + offset
            if y * y + z * z <= (SHELL_R - 0.3) ** 2:
                pts.append((y, z))
    return pts


BAFFLES = (-2.7, -0.9, 0.9, 2.7)     # x of each segmental baffle
BAFFLE_CUT = 0.42                     # window height as a fraction of the shell radius (from the edge)


def shell_path(x):
    """Height of the zig-zag shell-side stream: it crosses each baffle through its window,
    top and bottom alternately (window k at sign (−1)^k)."""
    x = np.asarray(x, dtype=float)
    s = BAFFLES[1] - BAFFLES[0]
    return 0.95 * SHELL_R * 0.8 * np.cos(np.pi * (x - BAFFLES[0]) / s)


def baffle_poly(x: float, k: int, samples: int = 40) -> np.ndarray:
    """A segmental baffle: the shell disc minus the window at sign (−1)^k."""
    sign = 1 if k % 2 == 0 else -1
    cut = SHELL_R * (1 - BAFFLE_CUT)
    a0 = math.acos(cut / SHELL_R)
    if sign > 0:
        angles = np.linspace(math.pi / 2 + a0, math.pi / 2 + 2 * math.pi - a0, samples)
    else:
        angles = np.linspace(-math.pi / 2 + a0, -math.pi / 2 + 2 * math.pi - a0, samples)
    r = SHELL_R * 0.985
    return np.array([[x, r * math.sin(a), r * math.cos(a)] for a in angles])


class TubeSheet(Disc):
    """Metal end plate with recessed tube mouths drawn on its face."""

    def __init__(self, x: float, tubes: list[tuple[float, float]]) -> None:
        super().__init__([x, 0, 0], SHELL_R * 0.99, "#37566D", normal=RIGHT,
                         opacity=1.0, stroke=cfg.STEEL)
        centres = np.array([[x, y, z] for y, z in tubes], dtype=float).reshape(-1, 3)
        self.bores = centres[:, None, :] + self.ring[None, :, :] * (TUBE_R * 0.85)
        self.ports = VGroup(*[
            VMobject(fill_color="#0A1C2A", stroke_color="#92B3C4", stroke_width=2.2)
            for _ in tubes
        ])
        self.mob.add(self.ports)

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        super().place(stage, R, visibility)
        projected = stage.project(self.bores.reshape(-1, 3), R)[0].reshape(self.bores.shape)
        for port, screen in zip(self.ports, projected):
            port.set_points_as_corners([*screen, screen[0]])
            port.set_fill(opacity=visibility).set_stroke(opacity=visibility * 0.85)


def exchanger_stage(at=ORIGIN, *, zoom: float = 1.0, yaw: float = 0.55, pitch: float = 0.3, deposit=None,
                    baffles: bool = True, tube_flow: bool = True, shell_flow: bool = True, distance: float = 26,
                    seed: int = 7, shell_speed: float = 0.9, tube_speed: float = 1.1, cut: float = 0.35) -> Stage:
    """The projected 3D shell-and-tube exchanger, cut away to show its bundle.

    Cold water runs through the tubes (+x, blue tracers), hot oil zig-zags
    across the bundle around the baffles (−x, coral tracers): counterflow.
    ``deposit()`` (0..1) thickens an amber layer on the tubes' outside."""
    stage = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=distance)
    rng = np.random.default_rng(cfg.SEED + seed)
    tubes = [(y, z) for y, z in tube_layout() if z <= cut]      # the near tubes are cut away
    steel = cfg.STEEL
    deposit = deposit or (lambda: 0.0)

    # back half of the shell (the near half is cut away)
    arc = np.linspace(math.pi * 0.0, math.pi, 15)

    def shell_point(x, a):
        return [x, SHELL_R * math.cos(a), -SHELL_R * math.sin(a)]

    shell = [Face([shell_point(-SHELL_HALF, a), shell_point(SHELL_HALF, a), shell_point(SHELL_HALF, b),
                   shell_point(-SHELL_HALF, b)], mu.mix("#2E5878", cfg.TEAL, 0.2 + 0.3 * abs(math.cos(a))),
                  opacity=0.26, edge_opacity=0.0) for a, b in zip(arc[:-1], arc[1:])]
    for face in shell:
        face.bias = -3.0
    rims = [Segment(shell_point(-SHELL_HALF, a), shell_point(SHELL_HALF, a), cfg.TEAL, 3.0, 0.7) for a in (0.0, math.pi)]
    flanges = [Hoop([x, 0, 0], SHELL_R * 1.03, steel, axis=(1, 0, 0), width=14, stripes=0) for x in (-SHELL_HALF, SHELL_HALF)]
    sheets = [TubeSheet(x, tubes) for x in (-SHELL_HALF, SHELL_HALF)]
    bodies = [*shell, *rims, *sheets]
    if baffles:
        for k, xb in enumerate(BAFFLES):
            face = Face(baffle_poly(xb, k), "#5C7F99", opacity=0.4, edge_opacity=0.7)
            face.bias = -1.5
            bodies.append(face)

    # The tube ends sit behind the sheets. The deposit stops on the shell side.
    tube_bodies = []
    for y, z in tubes:
        sleeve = Drum([0, y, z], lambda: TUBE_R * (1.0 + 0.9 * float(deposit())), SHELL_HALF - 0.20, cfg.FOUL,
                      axis=(1, 0, 0), sectors=2, stripe=cfg.FOUL, opacity=0.8)
        sleeve.bias = 0.002
        core = Drum([0, y, z], TUBE_R, SHELL_HALF - 0.02, steel, axis=(1, 0, 0), sectors=2, stripe=steel)
        tube_bodies += [sleeve, core]

    def sleeve_update():
        d = float(deposit())
        for body in tube_bodies[0::2]:
            body.presence = 1.0 if d > 0.01 else 0.0

    stage.sleeve_update = sleeve_update
    bodies += tube_bodies

    if tube_flow:
        n = 90
        pick = rng.integers(0, len(tubes), n)
        phase = rng.uniform(0, 2 * SHELL_HALF, n)
        ty = np.array([tubes[i][0] for i in pick])
        tz = np.array([tubes[i][1] for i in pick])

        def cold_points(phase=phase, ty=ty, tz=tz):
            x = -SHELL_HALF + (phase + tube_speed * stage.clock) % (2 * SHELL_HALF)
            return np.column_stack((x, ty, tz))

        bodies.append(Dots(cold_points, cfg.COLD, radius=0.045, alpha=0.95))
    if shell_flow:
        n = 120
        hphase = rng.uniform(0, 2 * SHELL_HALF, n)
        jy = rng.uniform(-0.25, 0.25, n)
        jz = rng.uniform(-1.0, 1.0, n) * SHELL_R * 0.75

        def hot_points():
            x = SHELL_HALF - (hphase + shell_speed * stage.clock) % (2 * SHELL_HALF)
            y = np.clip(shell_path(x) + jy, -SHELL_R * 0.92, SHELL_R * 0.92)
            zmax = np.sqrt(np.maximum(SHELL_R ** 2 * 0.85 - y ** 2, 0.01))
            z = np.clip(jz, -zmax, zmax)
            return np.column_stack((x, y, z))

        bodies.append(Dots(hot_points, cfg.HOT, radius=0.05, alpha=0.9))
    bodies += flanges
    stage.add_body(*bodies)
    stage.add_updater(lambda m, dt: sleeve_update())
    stage.tubes = tubes
    return stage


# ----------------------------------------------------------------------------
# Jiggling particles in a container (scene 03)
# ----------------------------------------------------------------------------


class Jiggle(VGroup):
    """``n`` particles at seeded sites inside ``box`` (a Mobject's bounding box),
    jiggling with amplitude ∝ √θ and coloured by θ = ``theta()``. Schematic."""

    def __init__(self, box: Mobject, n: int, theta: Callable[[], float], clock: Callable[[], float], *,
                 radius: float = 0.06, amp: float = 0.12, seed: int = 0, pad: float = 0.12) -> None:
        super().__init__()
        rng = np.random.default_rng(cfg.SEED + seed)
        self.box, self.theta, self.clock, self.amp, self.pad = box, theta, clock, amp, pad
        self.u = rng.uniform(0, 1, (n, 2))
        self.freq = rng.uniform(6, 11, (n, 2))
        self.phase = rng.uniform(0, TAU, (n, 2))
        self.dots = VGroup(*[Circle(radius=radius, stroke_width=0, fill_opacity=1) for _ in range(n)])
        self.add(self.dots)
        self.place()
        self.dots.add_updater(lambda m: self.place())

    def place(self) -> None:
        lo = self.box.get_corner(DL) + np.array([self.pad, self.pad, 0])
        hi = self.box.get_corner(UR) - np.array([self.pad, self.pad, 0])
        th = float(np.clip(self.theta(), 0, 1))
        a = self.amp * math.sqrt(th + 0.03)
        t = self.clock()
        color = temp_color(th)
        for k, dot in enumerate(self.dots):
            base = lo + (hi - lo) * np.array([self.u[k, 0], self.u[k, 1], 0])
            off = a * np.array([math.sin(self.freq[k, 0] * t + self.phase[k, 0]),
                                math.sin(self.freq[k, 1] * t + self.phase[k, 1]), 0])
            dot.move_to(base + off).set_fill(color, opacity=0.95)


def mug_bodies(at, radius: float, height: float, liquid: str) -> tuple[Body, ...]:
    """Projected ceramic mug at a fixed centre or a live centre function."""
    if callable(at):
        centre = at
    else:
        point = np.asarray(at, dtype=float)
        centre = lambda: point
    ceramic = "#6BA9B2"
    angles = np.linspace(-PI / 2, PI / 2, 32)
    handle = RIGHT * (radius * 0.94) + np.column_stack((
        0.58 * height * np.cos(angles), 0.32 * height * np.sin(angles), np.zeros_like(angles),
    ))
    return (
        Disc(lambda: centre() - UP * (height / 2 + 0.08), radius * 1.56, cfg.CYAN, opacity=0.15, soft=True, bias=-3),
        Curve(lambda: centre() + handle, "#286675", width=16, glow=False, bias=-0.8),
        Curve(lambda: centre() + handle, ceramic, width=8, glow=False, bias=-0.79),
        Drum(centre, radius, height / 2, ceramic, axis=UP, stripe=ceramic, rim="#B9DDE1"),
        Disc(lambda: centre() + UP * (height / 2 + 0.018), radius * 0.89, liquid,
             opacity=1, stroke="#B58459", bias=0.15),
        Hoop(lambda: centre() + UP * (height / 2 + 0.025), radius * 0.96, "#99CCD1", axis=UP, width=6, stripes=0),
    )


def cup(at, width: float = 1.5, height: float = 1.4, liquid: str = cfg.HOT) -> VGroup:
    """A mug seen from the side: body, handle and liquid inside."""
    at = np.asarray(at, dtype=float)
    body = RoundedRectangle(width=width, height=height, corner_radius=0.18, stroke_color=cfg.WHITE, stroke_width=4,
                            fill_color=cfg.PANEL, fill_opacity=0.9).move_to(at)
    handle = Arc(radius=height * 0.28, start_angle=-PI / 2, angle=PI, arc_center=body.get_right() + LEFT * 0.02,
                 stroke_color=cfg.WHITE, stroke_width=6)
    fill = Rectangle(width=width - 0.18, height=height * 0.72, stroke_width=0, fill_color=liquid,
                     fill_opacity=0.35).move_to(body.get_bottom() + UP * (height * 0.36 + 0.09))
    group = VGroup(handle, body, fill)
    group.body, group.liquid = body, fill
    return group


def tub(at, width: float = 5.2, height: float = 2.0, liquid: str = cfg.COLD) -> VGroup:
    at = np.asarray(at, dtype=float)
    body = RoundedRectangle(width=width, height=height, corner_radius=0.5, stroke_color=cfg.WHITE, stroke_width=4,
                            fill_color=cfg.PANEL, fill_opacity=0.9).move_to(at)
    fill = Rectangle(width=width - 0.5, height=height * 0.7, stroke_width=0, fill_color=liquid,
                     fill_opacity=0.3).move_to(body.get_bottom() + UP * (height * 0.35 + 0.12))
    feet = VGroup(*[RoundedRectangle(width=0.36, height=0.3, corner_radius=0.1, stroke_width=0, fill_color=cfg.WALL,
                                     fill_opacity=1).move_to(body.get_corner(DOWN + s) + UP * 0.02 + RIGHT * (-s[0]) * 0.6)
                    for s in (LEFT, RIGHT)])
    group = VGroup(feet, body, fill)
    group.body, group.liquid = body, fill
    return group
