"""Every number, line, circle and cone slice the lesson shows, with no Manim import.

Each worked example is one frozen dataclass: the givens are fields, every
intermediate the screen or the voice uses is a property. ``verify()`` checks
the textbook results and the brief's worked answers. Scenes, the spoken-number
checker (``utils.coord_data``) and the picture checker
(``utils.visual_contract_audit``) all read from here.

    python -m utils.coord_models
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

Point = tuple[float, float]


def distance(p: Point, q: Point) -> float:
    return math.hypot(q[0] - p[0], q[1] - p[1])


def midpoint(p: Point, q: Point) -> Point:
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


# ---------------------------------------------------------------------------
# Lines and circles as rules
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Line:
    """Ax + By + C = 0, with A and B not both zero. The rule every form shares."""

    a: float
    b: float
    c: float

    def __post_init__(self) -> None:
        if self.a == 0 and self.b == 0:
            raise ValueError("A and B cannot both be zero")

    @classmethod
    def slope_intercept(cls, m: float, c: float) -> "Line":
        return cls(m, -1.0, c)

    @classmethod
    def point_angle(cls, p: Point, angle: float) -> "Line":
        """Through ``p`` at ``angle`` radians: works for every direction, vertical included."""
        s, k = math.sin(angle), math.cos(angle)
        return cls(s, -k, k * p[1] - s * p[0])

    @property
    def vertical(self) -> bool:
        return abs(self.b) < 1e-9

    @property
    def m(self) -> float | None:
        """The slope −A/B, or None: a vertical line has no slope."""
        return None if self.vertical else -self.a / self.b

    @property
    def intercept(self) -> float | None:
        return None if self.vertical else -self.c / self.b

    @property
    def normal(self) -> Point:
        return (self.a, self.b)

    @property
    def normal_length(self) -> float:
        return math.hypot(self.a, self.b)

    def value(self, x, y):
        """Ax + By + C: zero exactly on the line, one sign on each side."""
        return self.a * x + self.b * y + self.c

    def y(self, x):
        return -(self.a * x + self.c) / self.b

    def distance(self, p: Point) -> float:
        return abs(self.value(*p)) / self.normal_length

    def foot(self, p: Point) -> Point:
        t = self.value(*p) / self.normal_length ** 2
        return (p[0] - self.a * t, p[1] - self.b * t)

    def meet(self, other: "Line") -> Point | None:
        det = self.a * other.b - other.a * self.b
        if abs(det) < 1e-12:
            return None
        return ((self.b * other.c - other.b * self.c) / det, (other.a * self.c - self.a * other.c) / det)

    def clip(self, x0: float, x1: float, y0: float, y1: float) -> tuple[Point, Point] | None:
        """The part of the line inside a window (its two end points), or None."""
        px, py = self.foot(((x0 + x1) / 2, (y0 + y1) / 2))
        dx, dy = -self.b / self.normal_length, self.a / self.normal_length
        lo, hi = -1e9, 1e9
        for p, d, a, b in ((px, dx, x0, x1), (py, dy, y0, y1)):
            if abs(d) < 1e-12:
                if p < a - 1e-9 or p > b + 1e-9:
                    return None
                continue
            t0, t1 = sorted(((a - p) / d, (b - p) / d))
            lo, hi = max(lo, t0), min(hi, t1)
        if hi - lo < 1e-9:
            return None
        return (px + dx * lo, py + dy * lo), (px + dx * hi, py + dy * hi)


@dataclass(frozen=True)
class Circle:
    """(x − h)² + (y − k)² = r²."""

    h: float
    k: float
    r: float

    @classmethod
    def general(cls, d: float, e: float, f: float) -> "Circle | None":
        """x² + y² + Dx + Ey + F = 0, or None when r² would be negative."""
        r2 = d * d / 4 + e * e / 4 - f
        return None if r2 < 0 else cls(-d / 2, -e / 2, math.sqrt(r2))

    @property
    def centre(self) -> Point:
        return (self.h, self.k)

    def total(self, x, y):
        """(x − h)² + (y − k)²: the number the rule compares with r²."""
        return (x - self.h) ** 2 + (y - self.k) ** 2

    def side(self, p: Point) -> str:
        gap = self.total(*p) - self.r ** 2
        return "on" if abs(gap) < 1e-9 else ("inside" if gap < 0 else "outside")

    def point(self, angle: float) -> Point:
        return (self.h + self.r * math.cos(angle), self.k + self.r * math.sin(angle))

    def tangent(self, angle: float) -> Line:
        """The line that touches the circle at ``point(angle)``."""
        n = (math.cos(angle), math.sin(angle))
        p = self.point(angle)
        return Line(n[0], n[1], -(n[0] * p[0] + n[1] * p[1]))

    def meets(self, line: Line) -> list[Point]:
        """0, 1 or 2 crossing points."""
        d = line.distance(self.centre)
        if d > self.r + 1e-9:
            return []
        fx, fy = line.foot(self.centre)
        half = math.sqrt(max(self.r ** 2 - d ** 2, 0.0))
        if half < 1e-6:
            return [(fx, fy)]
        ux, uy = -line.b / line.normal_length, line.a / line.normal_length
        return [(fx - ux * half, fy - uy * half), (fx + ux * half, fy + uy * half)]

    def overlap(self, other: "Circle") -> list[Point]:
        """Where two circles cross (their common chord meets either one)."""
        chord = Line(2 * (other.h - self.h), 2 * (other.k - self.k),
                     (self.h ** 2 - other.h ** 2) + (self.k ** 2 - other.k ** 2) - self.r ** 2 + other.r ** 2)
        return self.meets(chord)


# ---------------------------------------------------------------------------
# 01, 23 — the cloud of points and its question
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Cloud:
    """Points that fail (random) plus points that pass y = x; the passers then move to the circle."""

    failing: int = 520
    passing: int = 150
    half_x: float = 6.6
    half_y: float = 3.7
    r: float = 3.0
    seed: int = 20261225

    @property
    def line(self) -> Line:
        return Line(1, -1, 0)

    @property
    def circle(self) -> Circle:
        return Circle(0, 0, self.r)

    def fail_points(self) -> np.ndarray:
        """Random points that obey neither rule (kept clear of both shapes)."""
        rng = np.random.default_rng(self.seed)
        p = np.column_stack([rng.uniform(-self.half_x, self.half_x, 4 * self.failing),
                             rng.uniform(-self.half_y, self.half_y, 4 * self.failing)])
        off_line = np.abs(p[:, 0] - p[:, 1]) > 0.22
        off_circle = np.abs(np.hypot(p[:, 0], p[:, 1]) - self.r) > 0.16
        return p[off_line & off_circle][: self.failing]

    def line_points(self) -> np.ndarray:
        rng = np.random.default_rng(self.seed + 1)
        x = np.sort(rng.uniform(-self.half_y, self.half_y, self.passing))
        return np.column_stack([x, x])

    def circle_points(self, circle: Circle | None = None) -> np.ndarray:
        """The same points, sent round the circle in order."""
        c = circle or self.circle
        a = np.linspace(-0.75 * math.pi, 1.25 * math.pi, self.passing, endpoint=False)
        return np.column_stack([c.h + c.r * np.cos(a), c.k + c.r * np.sin(a)])

    grown: float = 4.0            # x² + y² = 16
    moved: Point = (3.0, 0.0)     # (x − 3)² + y² = 9


# ---------------------------------------------------------------------------
# 02, 03 — addresses and rules
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Address:
    year: int = 1637
    fly: Point = (3, 2)
    left: Point = (-4, 1)
    down: Point = (-2, -2)


@dataclass(frozen=True)
class Rules:
    across: float = 3
    up: float = 2


# ---------------------------------------------------------------------------
# 04, 05 — the taxi, the drone and the midpoint
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class City:
    a: Point = (1, 1)
    b: Point = (5, 4)

    @property
    def dx(self) -> float:
        return self.b[0] - self.a[0]

    @property
    def dy(self) -> float:
        return self.b[1] - self.a[1]

    @property
    def corner(self) -> Point:
        return (self.b[0], self.a[1])

    @property
    def blocks(self) -> float:
        return abs(self.dx) + abs(self.dy)

    @property
    def d(self) -> float:
        return distance(self.a, self.b)

    @property
    def mid(self) -> Point:
        return midpoint(self.a, self.b)

    slides: tuple[Point, ...] = ((-4.0, -4.0), (-6.0, -1.0), (0.0, 0.0))


# ---------------------------------------------------------------------------
# 06, 07 — slope
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SlopeLine:
    p: Point = (2, 2)
    q: Point = (6, 4)
    # pairs of x-values for the similar triangles
    pairs: tuple[tuple[float, float], ...] = ((0, 2), (2, 6), (-2, 8))

    @property
    def run(self) -> float:
        return self.q[0] - self.p[0]

    @property
    def rise(self) -> float:
        return self.q[1] - self.p[1]

    @property
    def m(self) -> float:
        return self.rise / self.run

    @property
    def line(self) -> Line:
        return Line.slope_intercept(self.m, self.p[1] - self.m * self.p[0])


@dataclass(frozen=True)
class RoadSign:
    rise: float = 10      # metres
    run: float = 100      # metres

    @property
    def m(self) -> float:
        return self.rise / self.run

    @property
    def percent(self) -> float:
        return 100 * self.m


@dataclass(frozen=True)
class Turning:
    flat: float = 0
    diagonal: float = 45
    steep: float = 60
    vertical: float = 90
    falling: float = 135

    @staticmethod
    def slope(degrees: float) -> float | None:
        """tan θ, or None at the vertical: there is no run to divide by."""
        if abs((degrees % 180) - 90) < 1e-6:
            return None
        return math.tan(math.radians(degrees))


# ---------------------------------------------------------------------------
# 08, 09, 10, 11 — the forms of a line, and pairs of lines
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Taxi:
    """Illustrative fares: fee + rate × kilometres, in rupees."""

    fee: float = 50
    rate: float = 20
    trip: float = 5
    fee2: float = 100
    rate2: float = 10

    def fare(self, km):
        return self.fee + self.rate * km

    def fare2(self, km):
        return self.fee2 + self.rate2 * km

    @property
    def cost(self) -> float:
        return self.fare(self.trip)

    @property
    def even(self) -> float:
        """Kilometres at which the two taxis cost the same."""
        return (self.fee2 - self.fee) / (self.rate - self.rate2)


@dataclass(frozen=True)
class Pair:
    """y = ½x + 1 and y = −2x + 6, the brief's crossing lines."""

    m1: float = 0.5
    c1: float = 1
    m2: float = -2
    c2: float = 6
    anchor: Point = (2, 2)
    general: tuple[float, float, float] = (1, -2, 2)
    vertical_x: float = 3

    @property
    def first(self) -> Line:
        return Line.slope_intercept(self.m1, self.c1)

    @property
    def second(self) -> Line:
        return Line.slope_intercept(self.m2, self.c2)

    @property
    def crossing(self) -> Point:
        return self.first.meet(self.second)

    @property
    def step(self) -> Point:
        """One step along the first line: two across, one up."""
        return (2, 2 * self.m1)

    @property
    def turned(self) -> Point:
        """The same step after a quarter turn: (a, b) → (−b, a)."""
        a, b = self.step
        return (-b, a)

    @property
    def turned_slope(self) -> float:
        return self.turned[1] / self.turned[0]

    @property
    def product(self) -> float:
        return self.m1 * self.m2


# ---------------------------------------------------------------------------
# 12 — the shortest path
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Road:
    a: float = 3
    b: float = 4
    c: float = -12
    p: Point = (4, 3)

    @property
    def line(self) -> Line:
        return Line(self.a, self.b, self.c)

    @property
    def value(self) -> float:
        return self.line.value(*self.p)

    @property
    def step_length(self) -> float:
        return self.line.normal_length

    @property
    def d(self) -> float:
        return self.line.distance(self.p)

    @property
    def foot(self) -> Point:
        return self.line.foot(self.p)

    @property
    def d_origin(self) -> float:
        return self.line.distance((0, 0))


# ---------------------------------------------------------------------------
# 13–17 — circles
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Tests:
    r: float = 3
    on: Point = (3, 0)
    inside: Point = (2, 2)
    outside: Point = (3, 2)

    @property
    def circle(self) -> Circle:
        return Circle(0, 0, self.r)

    def players(self, n: int = 26, seed: int = 20261225) -> np.ndarray:
        """Start positions and velocities of the players in the healing-circle demo."""
        rng = np.random.default_rng(seed)
        return np.column_stack([rng.uniform(-4.6, 4.6, n), rng.uniform(-3.1, 3.1, n),
                                rng.uniform(-0.9, 0.9, n), rng.uniform(-0.9, 0.9, n)])

    @staticmethod
    def bounce(u: np.ndarray, half: float) -> np.ndarray:
        """Fold a straight path back into [−half, half] by exact reflection."""
        w = np.mod(u + half, 4 * half)
        return np.where(w > 2 * half, 4 * half - w, w) - half

    def positions(self, t: float) -> np.ndarray:
        s = self.players()
        return np.column_stack([self.bounce(s[:, 0] + s[:, 2] * t, 4.6), self.bounce(s[:, 1] + s[:, 3] * t, 3.1)])


@dataclass(frozen=True)
class Hidden:
    """x² + y² − 4x + 2y − 4 = 0, the brief's disguised circle."""

    d: float = -4
    e: float = 2
    f: float = -4

    @property
    def add_x(self) -> float:
        return (self.d / 2) ** 2

    @property
    def add_y(self) -> float:
        return (self.e / 2) ** 2

    @property
    def right(self) -> float:
        return -self.f + self.add_x + self.add_y

    @property
    def circle(self) -> Circle:
        return Circle.general(self.d, self.e, self.f)


@dataclass(frozen=True)
class Bowl:
    levels: tuple[float, ...] = (9, 4, 1, 0)
    below: float = -1.5
    r_max: float = 3.6

    @staticmethod
    def height(x, y):
        return x * x + y * y

    @staticmethod
    def shoreline(level: float) -> float | None:
        """Radius of the water's edge, or None when no point is that low."""
        return None if level < 0 else math.sqrt(level)


# ---------------------------------------------------------------------------
# 18, 19 — line meets circle, tangents
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Crossing:
    r: float = 3
    heights: tuple[float, ...] = (2, 3, 4)

    @property
    def circle(self) -> Circle:
        return Circle(0, 0, self.r)

    def x_squared(self, y: float) -> float:
        return self.r ** 2 - y ** 2

    def count(self, y: float) -> int:
        x2 = self.x_squared(y)
        return 0 if x2 < -1e-9 else (1 if x2 < 1e-9 else 2)


# ---------------------------------------------------------------------------
# 20 — the robot and the pillar
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Robot:
    """A straight path 3x − 4y + C = 0 past a pillar at the origin. The robot is treated as a point."""

    r: float = 2
    c_start: float = 5
    c_safe: float = 13

    def path(self, c: float) -> Line:
        return Line(3, -4, c)

    @property
    def d_start(self) -> float:
        return self.path(self.c_start).distance((0, 0))

    @property
    def d_safe(self) -> float:
        return self.path(self.c_safe).distance((0, 0))


# ---------------------------------------------------------------------------
# 21 — three circles find an earthquake
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Quake:
    """An illustrative flat map: shallow quake, distances known exactly."""

    epicentre: Point = (0.0, 0.5)
    offsets: tuple[Point, ...] = ((-2.4, -1.8), (2.0, -1.5), (1.2, 1.6))
    km_per_unit: float = 40

    @property
    def stations(self) -> tuple[Point, ...]:
        ex, ey = self.epicentre
        return tuple((ex + x, ey + y) for x, y in self.offsets)

    @property
    def circles(self) -> tuple[Circle, ...]:
        return tuple(Circle(*s, distance(s, self.epicentre)) for s in self.stations)

    @property
    def km(self) -> tuple[float, ...]:
        return tuple(c.r * self.km_per_unit for c in self.circles)

    @property
    def candidates(self) -> list[Point]:
        """The two places left after two circles, the true epicentre first."""
        return sorted(self.circles[0].overlap(self.circles[1]), key=lambda p: distance(p, self.epicentre))


# ---------------------------------------------------------------------------
# 22 — two pins, and the cone
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class TwoPins:
    half_gap: float = 2.0     # pins at (±c, 0)
    total: float = 6.0        # string: distance + distance

    @property
    def a(self) -> float:
        return self.total / 2

    @property
    def b(self) -> float:
        return math.sqrt(self.a ** 2 - self.half_gap ** 2)

    def point(self, t: float) -> Point:
        return (self.a * math.cos(t), self.b * math.sin(t))

    def lengths(self, t: float) -> Point:
        p = self.point(t)
        return distance(p, (-self.half_gap, 0)), distance(p, (self.half_gap, 0))


@dataclass(frozen=True)
class Cone:
    """The double cone x² + z² = (k·y)², |y| ≤ H, cut by a plane tilted by ``tilt`` degrees.

    The plane passes through (x0, y0, 0) and contains the z direction; tilt 0 is level."""

    k: float = 0.62
    height: float = 2.6
    pivot: Point = (-0.6, 1.25)
    ellipse_tilt: float = 28
    hyperbola_tilt: float = 80
    names: tuple[str, ...] = field(default=("circle", "ellipse", "parabola", "hyperbola"))

    @property
    def parabola_tilt(self) -> float:
        """The tilt of the cone's own side."""
        return math.degrees(math.atan(1 / self.k))

    @property
    def tilts(self) -> tuple[float, ...]:
        return (0.0, self.ellipse_tilt, self.parabola_tilt, self.hyperbola_tilt)

    def kind(self, tilt: float) -> str:
        if abs(tilt) < 1e-9:
            return "circle"
        gap = tilt - self.parabola_tilt
        return "parabola" if abs(gap) < 1e-6 else ("ellipse" if gap < 0 else "hyperbola")

    def _w2(self, u, tilt: float):
        s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
        x0, y0 = self.pivot
        return self.k ** 2 * (y0 + u * s) ** 2 - (x0 + u * c) ** 2

    def branches(self, tilt: float, samples: int = 160) -> list[np.ndarray]:
        """The cut, as (u, w) curves in the plane: u along the tilt, w along z."""
        s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
        x0, y0 = self.pivot
        # w² = αu² + βu + γ
        al = self.k ** 2 * s * s - c * c
        be = 2 * (self.k ** 2 * y0 * s - x0 * c)
        ga = self.k ** 2 * y0 * y0 - x0 * x0
        if abs(s) > 1e-9:
            window = sorted(((-self.height - y0) / s, (self.height - y0) / s))
        else:
            window = [-1e6, 1e6]
        if abs(al) < 1e-9:
            root = -ga / be
            spans = [(root, window[1])] if be > 0 else [(window[0], root)]
        else:
            disc = math.sqrt(max(be * be - 4 * al * ga, 0.0))
            r1, r2 = sorted(((-be - disc) / (2 * al), (-be + disc) / (2 * al)))
            spans = [(r1, r2)] if al < 0 else [(window[0], r1), (r2, window[1])]
        out = []
        for lo, hi in spans:
            lo2, hi2 = max(lo, window[0]), min(hi, window[1])
            if hi2 - lo2 < 1e-6:
                continue
            # cosine spacing packs samples near the turning points
            u = lo2 + (hi2 - lo2) * (1 - np.cos(np.linspace(0, np.pi, samples))) / 2
            w = np.sqrt(np.clip(self._w2(u, tilt), 0, None))
            closed = al < -1e-9 and lo2 <= lo + 1e-9 and hi2 >= hi - 1e-9
            if closed:
                loop = np.vstack([np.column_stack([u, w]), np.column_stack([u[::-1], -w[::-1]])])
            elif w[0] < w[-1]:          # turning point at the low end: open towards +u
                loop = np.vstack([np.column_stack([u[::-1], w[::-1]]), np.column_stack([u, -w])])
            else:                       # turning point at the high end
                loop = np.vstack([np.column_stack([u, w]), np.column_stack([u[::-1], -w[::-1]])])
            out.append(loop)
        return out

    def in_space(self, uw: np.ndarray, tilt: float) -> np.ndarray:
        s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
        x0, y0 = self.pivot
        return np.column_stack([x0 + uw[:, 0] * c, y0 + uw[:, 0] * s, uw[:, 1]])


HOOK = Cloud()
ADDRESS = Address()
RULES = Rules()
CITY = City()
SLOPE = SlopeLine()
SIGN = RoadSign()
TURN = Turning()
TAXI = Taxi()
PAIR = Pair()
ROAD = Road()
TESTS = Tests()
HIDDEN = Hidden()
BOWL = Bowl()
CROSS = Crossing()
ROBOT = Robot()
QUAKE = Quake()
PINS = TwoPins()
CONE = Cone()


def verify() -> int:
    """Textbook results and the brief's answers. Returns the number of checks; raises on a failure."""
    n = 0

    def ok(condition: bool, message: str) -> None:
        nonlocal n
        n += 1
        if not condition:
            raise AssertionError(message)

    close = lambda a, b, tol=1e-9: abs(a - b) < tol
    # the hook's cloud
    f = HOOK.fail_points()
    ok(len(f) == HOOK.failing, "hook: not enough failing points")
    ok(np.min(np.abs(f[:, 0] - f[:, 1])) > 0.2, "hook: a dark point passes y = x")
    ok(np.allclose(HOOK.line.value(*HOOK.line_points().T), 0), "hook: a bright point fails y = x")
    ok(np.allclose((HOOK.circle_points() ** 2).sum(axis=1), 9), "hook: circle points fail x² + y² = 9")
    # distance and midpoint
    ok((CITY.dx, CITY.dy) == (4, 3) and close(CITY.d, 5), "city: 3-4-5")
    ok(CITY.blocks == 7, "city: seven blocks")
    ok(CITY.mid == (3, 2.5), "city: midpoint")
    ok(close(distance(CITY.a, CITY.mid), distance(CITY.mid, CITY.b)), "city: midpoint is fair")
    ok(close(distance(CITY.b, CITY.a), CITY.d), "city: same distance backwards")
    # slope
    ok(close(SLOPE.m, 0.5), "slope: one half")
    for x0, x1 in SLOPE.pairs:
        ok(close((SLOPE.line.y(x1) - SLOPE.line.y(x0)) / (x1 - x0), SLOPE.m), "slope: every pair agrees")
    ok(close(SIGN.percent, 10), "sign: ten percent")
    ok(TURN.slope(90) is None and close(TURN.slope(0), 0) and close(TURN.slope(45), 1), "turning: 0, 45, 90")
    ok(close(TURN.slope(60), math.sqrt(3)) and TURN.slope(135) < 0, "turning: 60, 135")
    # forms of the line
    ok(TAXI.cost == 150 and TAXI.even == 5, "taxi: 150 rupees, break-even 5 km")
    ok(TAXI.fare(4) < TAXI.fare2(4) and TAXI.fare(6) > TAXI.fare2(6), "taxi: first cheaper below, second beyond")
    g = Line(*PAIR.general)
    ok(close(g.m, PAIR.m1) and close(g.intercept, PAIR.c1) and close(g.value(*PAIR.anchor), 0), "pair: three forms agree")
    ok(np.allclose(PAIR.crossing, (2, 2)), "pair: crossing at (2, 2)")
    ok(close(PAIR.product, -1) and close(PAIR.turned_slope, PAIR.m2), "pair: perpendicular")
    ok(PAIR.step == (2, 1) and PAIR.turned == (-1, 2), "pair: the quarter turn")
    for deg in (10, 35, 71, 120):
        ok(close(TURN.slope(deg) * TURN.slope(deg + 90), -1), "perpendicular slopes multiply to −1")
    # the shortest path
    ok(ROAD.value == 12 and ROAD.step_length == 5 and close(ROAD.d, 2.4), "road: 12 / 5 = 2.4")
    ok(close(distance(ROAD.p, ROAD.foot), ROAD.d) and close(ROAD.line.value(*ROAD.foot), 0), "road: the foot")
    ok(close(ROAD.d_origin, 2.4), "road: 2.4 from the origin")
    for x in np.linspace(-1, 6, 29):
        ok(distance(ROAD.p, (x, ROAD.line.y(x))) >= ROAD.d - 1e-9, "road: nothing beats the perpendicular")
    # circles
    c = TESTS.circle
    ok([c.side(p) for p in (TESTS.on, TESTS.inside, TESTS.outside)] == ["on", "inside", "outside"], "tests: sides")
    ok(c.total(*TESTS.inside) == 8 and c.total(*TESTS.outside) == 13, "tests: 8 and 13")
    ok(HIDDEN.circle == Circle(2, -1, 3), "hidden: centre (2, −1), r = 3")
    ok((HIDDEN.add_x, HIDDEN.add_y, HIDDEN.right) == (4, 1, 9), "hidden: 4 + 4 + 1 = 9")
    ok([BOWL.shoreline(v) for v in BOWL.levels] == [3, 2, 1, 0] and BOWL.shoreline(-1) is None, "bowl: shorelines")
    ok(Circle.general(0, 0, 1) is None, "general form with r² < 0 has no points")
    # line meets circle
    ok([CROSS.x_squared(y) for y in CROSS.heights] == [5, 0, -7], "crossing: 5, 0, −7")
    for y in CROSS.heights:
        ok(len(CROSS.circle.meets(Line(0, 1, -y))) == CROSS.count(y), "crossing: algebra counts the points")
    ok(len(CROSS.circle.meets(ROAD.line)) == 2, "the old road crosses twice")
    for a in np.linspace(0, 6, 13):
        t = CROSS.circle.tangent(a)
        ok(close(t.distance((0, 0)), 3) and len(CROSS.circle.meets(t)) == 1, "a tangent touches once, d = r")
    # robot, quake
    ok(close(ROBOT.d_start, 1) and ROBOT.d_start < ROBOT.r < ROBOT.d_safe, "robot: d = 1, then clear")
    ok(close(ROBOT.path(ROBOT.c_start).m, ROBOT.path(ROBOT.c_safe).m), "robot: same slope")
    for q in QUAKE.circles:
        ok(close(q.total(*QUAKE.epicentre), q.r ** 2), "quake: the epicentre is on every circle")
    ok(np.allclose(QUAKE.km, (120, 100, 80)), "quake: distances in km")
    ok(len(QUAKE.candidates) == 2 and distance(*QUAKE.candidates) > 2, "quake: two well separated candidates")
    ok(abs(QUAKE.circles[2].total(*QUAKE.candidates[1]) - QUAKE.circles[2].r ** 2) > 1, "quake: the third circle decides")
    # ellipse and cone
    for t in np.linspace(0, 6, 9):
        ok(close(sum(PINS.lengths(t)), PINS.total), "two pins: the total is fixed")
    ok([CONE.kind(t) for t in CONE.tilts] == list(CONE.names), "cone: the four kinds, in order")
    ok([len(CONE.branches(t)) for t in CONE.tilts] == [1, 1, 1, 2], "cone: only the hyperbola has two pieces")
    for t in CONE.tilts:
        for b in CONE.branches(t):
            p = CONE.in_space(b, t)
            ok(np.allclose(p[:, 0] ** 2 + p[:, 2] ** 2, (CONE.k * p[:, 1]) ** 2, atol=1e-9), f"cone: cut at {t} is on the cone")
    gap = lambda b: float(np.linalg.norm(b[0] - b[-1]))
    ok(all(gap(CONE.branches(t)[0]) < 1e-6 for t in CONE.tilts[:2]), "cone: circle and ellipse close up")
    ok(all(gap(b) > 0.5 for t in CONE.tilts[2:] for b in CONE.branches(t)), "cone: parabola and hyperbola stay open")
    lo, hi = CONE.branches(CONE.hyperbola_tilt)
    ok(CONE.in_space(lo, 80)[:, 1].max() < 0 < CONE.in_space(hi, 80)[:, 1].min(), "cone: the hyperbola cuts both halves")
    e = CONE.in_space(CONE.branches(CONE.ellipse_tilt)[0], CONE.ellipse_tilt)
    ok(e[:, 1].max() < CONE.height, "cone: the ellipse closes below the rim")
    return n


if __name__ == "__main__":
    print(f"coord_models: {verify()} checks — OK")
