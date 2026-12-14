"""Props for the lesson: graphs, the orbit, the ship, atoms and springs.

Every graph maps data to the screen through one function, ``Graph.p(x, y)``,
and the orbit through ``OrbitView.p(v)``, so ``utils.visual_contract_audit``
can check a drawing (a tangent's slope, a ghost path's points, a tower's
position) against the model without rendering anything.

Colour = quantity (see ``config.py``): the true function white, the layers
teal / gold / orange / purple, higher approximations green, the anchor cyan,
factorials rose, misses and walls red.
"""

from __future__ import annotations

from manim_scenes.common import *
from utils.taylor_data import fixed
from manim_scenes.hero_ship import HeroShip


# ----------------------------------------------------------------------------
# A function graph
# ----------------------------------------------------------------------------


class Graph:
    """Axes for y = f(x): ``origin`` is where (0, 0) sits on screen; units are screen units per 1."""

    def __init__(self, origin=ORIGIN, x_unit: float = 1.0, y_unit: float = 1.0, x_range=(-4, 4), y_range=(-2, 3), *,
                 x_label: str = "x", y_label: str = "y", x_ticks: Sequence[float] = (), y_ticks: Sequence[float] = (),
                 grid: bool = True, tick_size: int = 30, label_color: str = cfg.MUTED, axis_color: str = cfg.MUTED,
                 tick_tex: dict | None = None) -> None:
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
            label = fixed(y, 0 if float(y).is_integer() else 1)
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
# The orbit of chapter 1
# ----------------------------------------------------------------------------


class OrbitView:
    """The planet at ``center``; one orbit radius is ``unit`` screen units."""

    def __init__(self, center=ORIGIN, unit: float = 2.4, orbit=None) -> None:
        self.center = np.array(center, dtype=float)
        self.unit = float(unit)
        self.orbit = orbit or pm.ORBIT

    def p(self, v) -> np.ndarray:
        v = np.asarray(v, dtype=float)
        return self.center + self.unit * np.array([v[0], v[1], 0.0])

    def at(self, t: float) -> np.ndarray:
        return self.p(self.orbit.true(t))

    def ring(self, color: str = cfg.TRUE, width: float = 3.0, opacity: float = 0.55) -> Circle:
        return Circle(radius=self.orbit.radius * self.unit, stroke_color=color, stroke_width=width,
                      stroke_opacity=opacity).move_to(self.center)

    def ghost(self, order: int, upto: float | Callable[[], float] | None = None, color: str | None = None,
              width: float = 5, horizon: float | None = None, bound: tuple[float, float] = (7.6, 3.7)) -> VMobject:
        """The order-n prediction drawn from t = 0 to ``upto``, cut where it leaves the frame."""
        horizon = horizon or self.orbit.horizon
        end = float(upto() if callable(upto) else (horizon if upto is None else upto))
        ts = np.linspace(0, max(end, 1e-3), 140)
        pts = [self.p(self.orbit.predict(order, t)) for t in ts]
        keep = []
        for q in pts:
            if abs(q[0]) > bound[0] or abs(q[1]) > bound[1]:
                break
            keep.append(q)
        if len(keep) < 2:
            keep = [pts[0], pts[0] + RIGHT * 1e-3]
        color = color or cfg.LAYER[min(order, 3)]
        line = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_as_corners(keep)
        return line

    def live_ghost(self, order: int, clock: Callable[[], float], color: str | None = None, width: float = 5) -> VMobject:
        return live(VMobject(), lambda: self.ghost(order, clock, color, width))


def planet(at, radius: float = 0.55) -> VGroup:
    """A softly lit planet with a glow and a thin ring of atmosphere."""
    body = VGroup()
    for k, frac in enumerate(np.linspace(1.0, 0.25, 9)):
        c = mu.mix("#2E6FA0", "#9FE3F2", k / 8)
        body.add(Circle(radius=radius * frac, stroke_width=0, fill_color=c, fill_opacity=1)
                 .move_to((1 - frac) * radius * np.array([-0.32, 0.32, 0])))
    atmosphere = Circle(radius=radius * 1.08, stroke_color="#9FE3F2", stroke_width=3, stroke_opacity=0.5)
    glow = halo(radius * 1.9, "#6FC7E8", layers=6, peak_opacity=0.12)
    group = VGroup(decorative(glow), body, atmosphere)
    group.shift(np.asarray(at, dtype=float))      # built around the origin, then placed: the glow stays centred
    return group


# Diagram sizes preserve the footprint of the original compact symbol.
SHIP_DIAGRAM_SCALE = 0.56


def diagram_ship(view: OrbitView, clock, size: float = 0.52, *, opacity: float = 1.0, flame: bool = True) -> HeroShip:
    """The shared 3D mesh, updated in place during an orbital animation."""
    return HeroShip(view, clock, size=size * SHIP_DIAGRAM_SCALE, opacity=opacity, flame=flame)


def ship_at(view: OrbitView, t: float, color: str = cfg.WHITE, size: float = 0.52, flame: bool = True) -> HeroShip:
    """A frozen 3D craft at the orbit's exact anchor, nose along velocity."""
    craft = diagram_ship(view, lambda: t, size, flame=flame)
    craft.freeze_pose()
    if color != cfg.WHITE:
        craft.set_color(color)
    return craft


class _ShipIconView:
    """A +x heading for a standalone icon, using the same mesh and lighting."""
    orbit = type("IconOrbit", (), {"true": staticmethod(lambda t: np.array([0.0, -1.0]))})()

    @staticmethod
    def at(t):
        return ORIGIN.copy()


def ship(color: str = cfg.WHITE, size: float = 0.52, flame: bool = True) -> HeroShip:
    """A frozen 3D spaceship pointing along +x; safe to rotate and position."""
    return ship_at(_ShipIconView(), 0.0, color, size, flame)


def star_field(seed: int = 7, count: int = 70) -> VGroup:
    rng = np.random.default_rng(cfg.SEED + seed)
    stars = VGroup()
    for _ in range(count):
        x, y = rng.uniform(-8.4, 8.4), rng.uniform(-4.7, 4.7)
        r = rng.uniform(0.01, 0.028)
        stars.add(Dot([x, y, 0], radius=r, color=cfg.WHITE, fill_opacity=rng.uniform(0.2, 0.55)))
    return decorative(stars)


# ----------------------------------------------------------------------------
# Atoms and springs (chapter 6A)
# ----------------------------------------------------------------------------


def spring_between(a, b, coils: int = 9, amp: float = 0.16, color: str = cfg.MUTED, width: float = 4) -> VMobject:
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    d = b - a
    n = np.linalg.norm(d)
    u = d / n if n > 1e-6 else RIGHT
    side = np.array([-u[1], u[0], 0.0])
    pts = [a, a + u * n * 0.12]
    for k in range(coils * 2):
        frac = 0.12 + 0.76 * (k + 0.5) / (coils * 2)
        pts.append(a + u * n * frac + side * amp * (1 if k % 2 == 0 else -1))
    pts += [a + u * n * 0.88, b]
    return VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_as_corners(pts)


class Knob3(VGroup):
    """A dial for one coefficient: the pointer turns clockwise by ``value`` quarter turns."""

    def __init__(self, label: str, color: str, radius: float = 0.46) -> None:
        super().__init__()
        self.radius, self.color = radius, color
        self.ring = Circle(radius=radius, stroke_color=color, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=0.95)
        ticks = VGroup(*[Line(UP * radius * 0.78, UP * radius * 0.95, stroke_color=cfg.MUTED, stroke_width=2)
                         .rotate(-a, about_point=ORIGIN) for a in np.linspace(0, PI, 5)])
        self.pointer = Line(ORIGIN, UP * radius * 0.72, stroke_color=color, stroke_width=7)
        self.hub = Dot(ORIGIN, radius=0.06, color=color)
        self.label = eq(label, cfg.FONT["label"], color).next_to(self.ring, DOWN, buff=0.16)
        self.add(self.ring, ticks, self.pointer, self.hub, self.label)
        self.value = 0.0

    def set_to(self, value: float) -> "Knob3":
        self.pointer.rotate(-(value - self.value) * PI / 2, about_point=self.ring.get_center())
        self.value = value
        return self

    def turn_to(self, value: float, **kwargs) -> Animation:
        """Rotate the pointer to ``value`` (1 = a quarter turn clockwise)."""
        delta = -(value - self.value) * PI / 2
        self.value = value
        return Rotate(self.pointer, delta, about_point=self.ring.get_center(), **kwargs)


def knob_row(labels: Sequence[str], colors: Sequence[str], at=ORIGIN, buff: float = 0.55) -> VGroup:
    row = VGroup(*[Knob3(label, color) for label, color in zip(labels, colors)]).arrange(RIGHT, buff=buff)
    return row.move_to(at)


def term_chip(latex: str, color: str, size: int | None = None) -> VGroup:
    return eq_chip(latex, color, size or cfg.FONT["body"])


__all__ = [name for name in dir() if not name.startswith("_")] + ["cfg", "pm", "mu", "rd", "np", "SimpleNamespace"]
