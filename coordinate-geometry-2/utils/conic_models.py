"""Every curve, cut, ball, orbit and number the lesson shows, with no Manim import.

Each worked example is one frozen dataclass: the givens are fields, every
intermediate the screen or the voice uses is a property. ``verify()`` checks
the textbook results and the brief's worked answers. Scenes, the spoken-number
checker (``utils.conic_data``) and the picture checker
(``utils.visual_contract_audit``) all read from here.

    python -m utils.conic_models
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

Point = tuple[float, float]
NAMES = ("circle", "ellipse", "parabola", "hyperbola")


def distance(p, q) -> float:
    return math.dist(p, q)


def kind_of(e: float) -> str:
    """The curve an eccentricity names."""
    if e < 1e-9:
        return "circle"
    return "parabola" if abs(e - 1) < 1e-9 else ("ellipse" if e < 1 else "hyperbola")


def clip_curve(points: np.ndarray, window) -> list[np.ndarray]:
    """The parts of a 2D polyline inside (x0, x1, y0, y1), cut exactly at the window's edge."""
    x0, x1, y0, y1 = window
    pts = np.asarray(points, dtype=float)
    out: list[list[np.ndarray]] = []
    for a, b in zip(pts[:-1], pts[1:]):
        d = b - a
        lo, hi = 0.0, 1.0
        for p, v, m, n in ((a[0], d[0], x0, x1), (a[1], d[1], y0, y1)):
            if abs(v) < 1e-14:
                if p < m or p > n:
                    lo, hi = 1.0, 0.0
                continue
            s, u = sorted(((m - p) / v, (n - p) / v))
            lo, hi = max(lo, s), min(hi, u)
        if hi <= lo:
            continue
        s, u = a + d * lo, a + d * hi
        if out and np.allclose(out[-1][-1], s, atol=1e-9):
            out[-1].append(u)
        else:
            out.append([s, u])
    return [np.array(piece) for piece in out]


# ---------------------------------------------------------------------------
# One focus, one directrix, one number
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Focal:
    """Every point with (distance to the focus) = e × (distance to the directrix).

    The focus is at (fx, 0); the directrix is the vertical line x = fx − d, on its left."""

    e: float
    d: float
    fx: float = 0.0

    @property
    def focus(self) -> Point:
        return (self.fx, 0.0)

    @property
    def directrix(self) -> float:
        return self.fx - self.d

    def to_focus(self, p) -> float:
        return math.hypot(p[0] - self.fx, p[1])

    def to_directrix(self, p) -> float:
        return abs(p[0] - self.directrix)

    def ratio(self, p) -> float:
        return self.to_focus(p) / max(self.to_directrix(p), 1e-9)

    def point(self, theta: float) -> Point:
        """The curve's point seen from the focus at angle theta (0 points away from the directrix)."""
        r = self.e * self.d / (1 - self.e * math.cos(theta))
        return (self.fx + r * math.cos(theta), r * math.sin(theta))

    def branches(self, reach: float = 40.0, samples: int = 420) -> list[np.ndarray]:
        """The curve as polylines out to ``reach`` from the focus; the near branch first."""
        e, ed = self.e, self.e * self.d

        def arc(lo: float, hi: float) -> np.ndarray:
            th = lo + (hi - lo) * (1 - np.cos(np.linspace(0, np.pi, samples))) / 2
            r = ed / (1 - e * np.cos(th))
            return np.column_stack([self.fx + r * np.cos(th), r * np.sin(th)])

        c = (1 - ed / reach) / e if e > 1e-12 else 2.0
        lo = math.acos(c) if c < 1 else 0.0
        out = [arc(lo, 2 * math.pi - lo)]
        if e > 1:
            c2 = (1 + ed / reach) / e
            if c2 < 1:
                hi = math.acos(c2)
                out.append(arc(-hi, hi))       # r is negative here: the far branch, beyond the directrix
        return out

    @property
    def x2_coefficient(self) -> float:
        """The number in front of x² once the rule is squared: 1 − e²."""
        return 1 - self.e ** 2


@dataclass(frozen=True)
class FireAndRiver:
    """The campfire (focus) and the straight river (directrix), and the three walks of the brief."""

    d: float = 2.4
    walks: tuple[float, ...] = (0.6, 1.0, 1.4)
    size: float = 2.4            # half-length kept fixed while e shrinks to a circle

    def curve(self, e: float) -> Focal:
        return Focal(e, self.d)

    def fixed_size(self, e: float, centre: float) -> Focal:
        """Half-length ``size`` and centre held still: the focus moves to the centre as e → 0."""
        return Focal(e, self.size * (1 - e * e) / e, centre - self.size * e)

    def wander(self, s: float) -> Point:
        """A free stroll, s from 0 to 1 (not on any curve)."""
        return (1.6 + 1.9 * math.cos(2 * math.pi * s + 0.4) + 0.5 * math.cos(4 * math.pi * s),
                0.2 + 1.75 * math.sin(2 * math.pi * s + 0.4))


@dataclass(frozen=True)
class Hook:
    """The four strangers of the opening: an orbit, a dish, a flyby and a ring."""

    orbit: "Ellipse" = field(default_factory=lambda: Ellipse(2.35, 1.6))
    flyby: "Hyperbola" = field(default_factory=lambda: Hyperbola(0.75, 1.0))
    dish_p: float = 0.62
    ring: float = 1.5

    def planet(self, turns: float) -> Point:
        """Position after so many orbits, star at the left focus (equal areas in equal times)."""
        E, m = self.orbit, 2 * math.pi * (turns % 1.0)
        u = m if E.e < 0.8 else math.pi          # Newton from π always converges
        for _ in range(30):
            u -= (u - E.e * math.sin(u) - m) / (1 - E.e * math.cos(u))
        return (-E.a * math.cos(u), E.b * math.sin(u))

    def comet(self, m: float) -> Point:
        """Flyby on the left branch, star at the left focus; m = 0 is the closest point."""
        H = self.flyby
        f = math.asinh(m / H.e)
        for _ in range(60):
            f -= (H.e * math.sinh(f) - f - m) / (H.e * math.cosh(f) - 1)
        return H.point(f, -1)


# ---------------------------------------------------------------------------
# The cone, the glass and the balls
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Cone:
    """The double cone x² + z² = (k·y)², |y| ≤ H, cut by a plane tilted by ``tilt`` degrees.

    The plane passes through (x0, y0, 0) and contains the z direction; tilt 0 is level.
    The same cone, pivot and tilts as in Part 1."""

    k: float = 0.62
    height: float = 2.6
    pivot: Point = (-0.6, 1.25)
    ellipse_tilt: float = 28
    hyperbola_tilt: float = 80
    names: tuple[str, ...] = field(default=NAMES)

    @property
    def beta(self) -> float:
        """Angle between the axis and the side, degrees."""
        return math.degrees(math.atan(self.k))

    def alpha(self, tilt: float) -> float:
        """Angle between the axis and the glass, degrees."""
        return 90 - tilt

    def e(self, tilt: float) -> float:
        """cos α / cos β."""
        return math.sin(math.radians(tilt)) / math.cos(math.radians(self.beta))

    def tilt_for(self, e: float) -> float:
        return math.degrees(math.asin(e * math.cos(math.radians(self.beta))))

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

    def _roots(self, tilt: float) -> tuple[float, float]:
        """Where a tilted section crosses its own axis of symmetry (not for the parabola)."""
        s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
        x0, y0 = self.pivot
        al = self.k ** 2 * s * s - c * c
        be = 2 * (self.k ** 2 * y0 * s - x0 * c)
        ga = self.k ** 2 * y0 * y0 - x0 * x0
        disc = math.sqrt(max(be * be - 4 * al * ga, 0.0))
        lo, hi = sorted(((-be - disc) / (2 * al), (-be + disc) / (2 * al)))
        return lo, hi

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
            r1, r2 = self._roots(tilt)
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
        uw = np.atleast_2d(np.asarray(uw, dtype=float))
        s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
        x0, y0 = self.pivot
        return np.column_stack([x0 + uw[:, 0] * c, y0 + uw[:, 0] * s, uw[:, 1]])

    # --- the balls that touch the cone and the glass (Dandelin) ---------------------------------------------------
    def ball(self, tilt: float, upper: bool = False) -> tuple[np.ndarray, float]:
        """Centre and radius of the ball in the upper half that touches the cone and the glass.

        The lower ball sits between the tip and the glass; the upper one, above the glass
        (only for an ellipse)."""
        s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
        x0, y0 = self.pivot
        sb = math.sin(math.radians(self.beta))
        h = (y0 * c - x0 * s) / (c - sb if upper else c + sb)
        return np.array([0.0, h, 0.0]), h * sb

    def focus(self, tilt: float, upper: bool = False) -> np.ndarray:
        """Where that ball touches the glass."""
        s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
        centre, r = self.ball(tilt, upper)
        return centre + r * np.array([-s, c, 0.0]) * (-1 if upper else 1)

    def ring_height(self, tilt: float, upper: bool = False) -> float:
        """Height of the ring where that ball touches the cone."""
        return float(self.ball(tilt, upper)[0][1]) * math.cos(math.radians(self.beta)) ** 2

    def directrix_u(self, tilt: float) -> float:
        """Where the level of the lower ring meets the glass (u along the tilt)."""
        return (self.ring_height(tilt) - self.pivot[1]) / math.sin(math.radians(tilt))

    def on_ellipse(self, tilt: float, angle: float) -> np.ndarray:
        """A point of a closed cut, angle 0 = the high end."""
        lo, hi = self._roots(tilt)
        mid, half = (lo + hi) / 2, (hi - lo) / 2
        u = mid + half * math.cos(angle)
        wide = math.sqrt(max(float(self._w2(mid, tilt)), 0.0))
        return self.in_space([(u, wide * math.sin(angle))], tilt)[0]

    def down_the_side(self, p, level: float) -> np.ndarray:
        """From p along the cone's side to the ring at height ``level``."""
        p = np.asarray(p, dtype=float)
        return p * (level / p[1])


# ---------------------------------------------------------------------------
# A torch on a wall
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Torch:
    """A cone of light, half-angle ``half`` degrees, from (0, y, D) onto the wall z = 0.

    ``lean`` tips the beam upward from straight at the wall."""

    half: float = 24
    reach: float = 2.0
    y: float = -1.1
    wall: tuple[float, float, float, float] = (-3.6, 3.6, -2.4, 3.3)
    leans: tuple[float, ...] = (0.0, 34.0, 66.0, 76.0)      # circle, ellipse, parabola, hyperbola

    @property
    def lamp(self) -> np.ndarray:
        return np.array([0.0, self.y, self.reach])

    def kind(self, lean: float) -> str:
        if abs(lean) < 1e-9:
            return "circle"
        edge = lean + self.half
        return "parabola" if abs(edge - 90) < 1e-9 else ("ellipse" if edge < 90 else "hyperbola")

    def axis(self, lean: float) -> np.ndarray:
        a = math.radians(lean)
        return np.array([0.0, math.sin(a), -math.cos(a)])

    def edge_rays(self, lean: float, count: int = 181) -> np.ndarray:
        """Directions around the edge of the beam; index 0 is its lowest side."""
        a, g = self.axis(lean), math.radians(self.half)
        up = np.array([0.0, math.cos(math.radians(lean)), math.sin(math.radians(lean))])
        side = np.array([1.0, 0.0, 0.0])
        psi = np.linspace(0, 2 * math.pi, count)
        return math.cos(g) * a + math.sin(g) * (-np.cos(psi)[:, None] * up + np.sin(psi)[:, None] * side)

    def edge(self, lean: float, count: int = 361, far: float = 60.0) -> np.ndarray:
        """The boundary of the light on the (endless) wall, as (x, y), out to ``far``."""
        v = self.edge_rays(lean, count)
        hit = -v[:, 2] > self.reach / far
        s = self.reach / -v[hit, 2]
        return np.column_stack([s * v[hit, 0], self.y + s * v[hit, 1]])

    def patch(self, lean: float) -> np.ndarray:
        """The lit part of the wall: the (convex) patch, clipped to the wall."""
        poly = self.edge(lean)
        x0, x1, y0, y1 = self.wall
        for axis, limit, sign in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
            out = []
            for a, b in zip(poly, np.roll(poly, -1, axis=0)):
                da, db = sign * (a[axis] - limit), sign * (b[axis] - limit)
                if da >= 0:
                    out.append(a)
                if da * db < 0:
                    out.append(a + (b - a) * da / (da - db))
            poly = np.array(out)
        return poly


# ---------------------------------------------------------------------------
# The parabola
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Parabola:
    """y² = 4px: focus (p, 0), directrix x = −p."""

    p: float = 2
    x: float = 2                 # the brief's test point (2, 4)

    @property
    def four_p(self) -> float:
        return 4 * self.p

    @property
    def y(self) -> float:
        return math.sqrt(self.four_p * self.x)

    @property
    def to_focus(self) -> float:
        return distance((self.x, self.y), (self.p, 0))

    @property
    def to_directrix(self) -> float:
        return self.x + self.p

    def at(self, y, p: float | None = None):
        return np.asarray(y) ** 2 / (4 * (p or self.p))


@dataclass(frozen=True)
class Throw:
    """A thrown ball, air ignored: a parabola with its vertex at (h, k), opening down."""

    h: float = 3.2
    k: float = 3.0
    release: Point = (0.0, 1.0)

    @property
    def p(self) -> float:
        """(x − h)² = −4p(y − k) through the release point."""
        return (self.release[0] - self.h) ** 2 / (4 * (self.k - self.release[1]))

    def y(self, x):
        return self.k - (np.asarray(x) - self.h) ** 2 / (4 * self.p)

    @property
    def lands(self) -> float:
        return self.h + math.sqrt(4 * self.p * self.k)


@dataclass(frozen=True)
class Dish:
    """A mirror y² = 4px. Rays come in from the right, parallel to the axis."""

    p: float = 1.5
    rim: float = 3.3             # largest |y| of the mirror
    start: float = 6.0           # the wavefront's starting x
    rays: int = 9

    @property
    def heights(self) -> np.ndarray:
        ys = np.linspace(-self.rim * 0.92, self.rim * 0.92, self.rays + 1)
        return ys

    def x(self, y):
        return np.asarray(y) ** 2 / (4 * self.p)

    def bounce(self, y: float) -> np.ndarray:
        """Unit direction after reflecting an incoming (−1, 0) ray at height y."""
        n = np.array([1.0, -y / (2 * self.p)])
        n /= np.linalg.norm(n)
        v = np.array([-1.0, 0.0])
        return v - 2 * (v @ n) * n

    def path_length(self, y: float) -> float:
        """From the wavefront to the mirror to the focus."""
        x = float(self.x(y))
        return (self.start - x) + distance((x, y), (self.p, 0))

    def front(self, y: float, s: float) -> Point:
        """Where that ray's pulse is after travelling a distance s (it stops at the focus)."""
        x = float(self.x(y))
        leg = self.start - x
        if s <= leg:
            return (self.start - s, y)
        s2 = min(s - leg, distance((x, y), (self.p, 0)))
        d = self.bounce(y)
        return (x + d[0] * s2, y + d[1] * s2)


# ---------------------------------------------------------------------------
# The ellipse
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Ellipse:
    """x²/a² + y²/b² = 1 with foci (±c, 0): the brief's 5, 3, 4."""

    a: float = 5
    b: float = 3

    @property
    def c(self) -> float:
        return math.sqrt(self.a ** 2 - self.b ** 2)

    @property
    def e(self) -> float:
        return self.c / self.a

    @property
    def total(self) -> float:
        return 2 * self.a

    @property
    def foci(self) -> tuple[Point, Point]:
        return (-self.c, 0.0), (self.c, 0.0)

    def point(self, t: float) -> Point:
        return (self.a * math.cos(t), self.b * math.sin(t))

    def points(self, n: int = 240) -> np.ndarray:
        t = np.linspace(0, 2 * math.pi, n + 1)
        return np.column_stack([self.a * np.cos(t), self.b * np.sin(t)])

    def lengths(self, t: float) -> tuple[float, float]:
        p = self.point(t)
        return distance(p, self.foci[0]), distance(p, self.foci[1])

    def shares(self, t: float) -> tuple[float, float]:
        """x²/a² and y²/b² at that point: they add up to one."""
        return math.cos(t) ** 2, math.sin(t) ** 2

    @classmethod
    def fixed_a(cls, a: float, e: float) -> "Ellipse":
        return cls(a, a * math.sqrt(max(1 - e * e, 0.0)))


@dataclass(frozen=True)
class WhisperRoom:
    """A room whose wall is an ellipse. Sound leaves one focus in every direction."""

    ellipse: Ellipse = Ellipse(5, 3)
    rays: int = 28

    @property
    def angles(self) -> np.ndarray:
        return (np.arange(self.rays) + 0.5) * 2 * math.pi / self.rays

    def wall(self, angle: float) -> Point:
        """Where the ray leaving the left focus at ``angle`` meets the wall."""
        E = self.ellipse
        r = E.b ** 2 / (E.a - E.c * math.cos(angle))
        return (-E.c + r * math.cos(angle), r * math.sin(angle))

    def front(self, angle: float, s: float) -> Point:
        """The pulse after a distance s: out to the wall, then on to the other focus."""
        F1, F2 = self.ellipse.foci
        w = self.wall(angle)
        out = distance(F1, w)
        if s <= out:
            u = s / out
            return (F1[0] + (w[0] - F1[0]) * u, w[1] * u)
        u = min((s - out) / distance(w, F2), 1.0)
        return (w[0] + (F2[0] - w[0]) * u, w[1] * (1 - u))


# ---------------------------------------------------------------------------
# The hyperbola
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Hyperbola:
    """x²/a² − y²/b² = 1 with foci (±c, 0): the brief's 3, 4, 5."""

    a: float = 3
    b: float = 4

    @property
    def c(self) -> float:
        return math.hypot(self.a, self.b)

    @property
    def e(self) -> float:
        return self.c / self.a

    @property
    def difference(self) -> float:
        return 2 * self.a

    @property
    def slope(self) -> float:
        """Asymptotes y = ± (b/a) x."""
        return self.b / self.a

    @property
    def foci(self) -> tuple[Point, Point]:
        return (-self.c, 0.0), (self.c, 0.0)

    def point(self, t: float, side: int = 1) -> Point:
        return (side * self.a * math.cosh(t), self.b * math.sinh(t))

    def branch(self, side: int = 1, reach: float = 4.6, n: int = 241) -> np.ndarray:
        t = np.linspace(-reach, reach, n)
        return np.column_stack([side * self.a * np.cosh(t), self.b * np.sinh(t)])

    def lengths(self, t: float, side: int = 1) -> tuple[float, float]:
        p = self.point(t, side)
        return distance(p, self.foci[0]), distance(p, self.foci[1])

    def shares(self, t: float) -> tuple[float, float]:
        """x²/a² and y²/b² at that point: their difference stays one."""
        return math.cosh(t) ** 2, math.sinh(t) ** 2

    def gap(self, t: float) -> float:
        """Straight distance from the curve to its nearest asymptote."""
        x, y = self.point(abs(t))
        return abs(self.b * x - self.a * y) / self.c


@dataclass(frozen=True)
class SignFlip:
    """One pair of numbers, two signs: x²/25 ± y²/9 = 1."""

    a: float = 5
    b: float = 3

    @property
    def closed(self) -> Ellipse:
        return Ellipse(self.a, self.b)

    @property
    def open(self) -> Hyperbola:
        return Hyperbola(self.a, self.b)


@dataclass(frozen=True)
class Tower:
    """Two rings joined by straight, rigid sticks. Twisting one ring makes a waist."""

    radius: float = 1.9
    stick: float = 5.2
    sticks: int = 36
    twist: float = 120           # degrees, fully twisted

    def height(self, twist: float) -> float:
        """The sticks keep their length, so the rings come closer."""
        return math.sqrt(self.stick ** 2 - (2 * self.radius * math.sin(math.radians(twist) / 2)) ** 2)

    def ends(self, twist: float) -> tuple[np.ndarray, np.ndarray]:
        h = self.height(twist)
        a = np.arange(self.sticks) * 2 * math.pi / self.sticks
        half = math.radians(twist) / 2
        ring = lambda ang, y: np.column_stack([self.radius * np.cos(ang), np.full(len(ang), y), self.radius * np.sin(ang)])
        return ring(a - half, -h / 2), ring(a + half, h / 2)

    def waist(self, twist: float) -> float:
        return self.radius * math.cos(math.radians(twist) / 2)

    def outline(self, twist: float, n: int = 61) -> np.ndarray:
        """Radius of the surface against height: r² = waist² + (slope · y)², a hyperbola."""
        h, w = self.height(twist), self.waist(twist)
        y = np.linspace(-h / 2, h / 2, n)
        k2 = (self.radius ** 2 - w ** 2) / (h / 2) ** 2
        return np.column_stack([np.sqrt(w ** 2 + k2 * y ** 2), y])


# ---------------------------------------------------------------------------
# One equation: A x² + B xy + C y² + D x + E y + F = 0
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class General:
    a: float
    b: float
    c: float

    @property
    def test(self) -> float:
        """B² − 4AC."""
        return self.b ** 2 - 4 * self.a * self.c

    @property
    def kind(self) -> str:
        """For an ordinary curve (not a point, a line pair or nothing)."""
        v = 0.0 if abs(self.test) < 1e-9 else self.test
        if v < 0:
            return "circle" if abs(self.a - self.c) < 1e-9 and abs(self.b) < 1e-9 else "ellipse"
        return "parabola" if v == 0 else "hyperbola"

    def turned(self, degrees: float) -> "General":
        """The same curve after turning it anticlockwise."""
        s, c = math.sin(math.radians(degrees)), math.cos(math.radians(degrees))
        a, b, d = self.a, self.b, self.c
        return General(a * c * c - b * s * c + d * s * s, 2 * (a - d) * s * c + b * (c * c - s * s),
                       a * s * s + b * s * c + d * c * c)


@dataclass(frozen=True)
class Turned:
    """x² + 4y² = 9, turned; and the challenge xy = 1."""

    start: General = General(1, 0, 4)
    f: float = 9
    angle: float = 35
    quiz: General = General(0, 1, 0)

    @property
    def ellipse(self) -> Ellipse:
        return Ellipse(math.sqrt(self.f / self.start.a), math.sqrt(self.f / self.start.c))

    def points(self, degrees: float, n: int = 160) -> np.ndarray:
        s, c = math.sin(math.radians(degrees)), math.cos(math.radians(degrees))
        p = self.ellipse.points(n)
        return np.column_stack([p[:, 0] * c - p[:, 1] * s, p[:, 0] * s + p[:, 1] * c])

    def quiz_branch(self, side: int = 1, lo: float = 0.2, hi: float = 5.0, n: int = 90) -> np.ndarray:
        x = np.geomspace(lo, hi, n)
        return side * np.column_stack([x, 1 / x])


# ---------------------------------------------------------------------------
# Orbits and sound
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Cannon:
    """Newton's mountain: a sideways launch at distance 1 from the planet's centre, with GM = 1.

    Speed² = 1 + e, so e = 0 needs the circular speed and e = 1 exactly √2 times that."""

    shots: tuple[float, ...] = (0.0, 0.6, 1.0, 1.5)
    planet: float = 0.72
    earth: float = 0.0167        # NASA planetary fact sheet
    halley: float = 0.967        # JPL small-body database, 1P/Halley
    oumuamua: float = 1.20       # JPL small-body database, 1I/ʻOumuamua (2017)

    def speed(self, e: float) -> float:
        return math.sqrt(1 + e)

    def period(self, e: float) -> float:
        a = 1 / (1 - e)
        return 2 * math.pi * a ** 1.5

    def flight(self, e: float, duration: float, dt: float = 0.002) -> np.ndarray:
        """RK4 flight from the mountain top (0, 1), fired to the right: rows (t, x, y)."""
        def f(s):
            r3 = math.hypot(s[0], s[1]) ** 3
            return np.array([s[2], s[3], -s[0] / r3, -s[1] / r3])
        s = np.array([0.0, 1.0, self.speed(e), 0.0])
        out = [(0.0, 0.0, 1.0)]
        for i in range(int(round(duration / dt))):
            k1 = f(s)
            k2 = f(s + dt / 2 * k1)
            k3 = f(s + dt / 2 * k2)
            k4 = f(s + dt * k3)
            s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            out.append(((i + 1) * dt, s[0], s[1]))
        return np.array(out)

    def orbit(self, e: float, reach: float = 60.0) -> np.ndarray:
        """The same path from geometry alone: a conic with one focus at the planet's centre."""
        curve = Focal(e, (1 + e) / e) if e > 1e-9 else None
        if curve is None:
            t = np.linspace(0, 2 * math.pi, 241)
            return np.column_stack([np.sin(t), np.cos(t)])
        p = curve.branches(reach)[0]                    # nearest point at (−1, 0); turn it to (0, 1)
        return np.column_stack([p[:, 1], -p[:, 0]])


@dataclass(frozen=True)
class Clap:
    """Three microphones and one clap, in metres."""

    mics: tuple[Point, ...] = ((-3.0, -1.6), (3.0, -1.6), (3.4, 2.4))
    clap: Point = (1.1, 1.5)
    sound: float = 343.0         # m/s in air at 20 °C

    def far(self, i: int) -> float:
        return distance(self.clap, self.mics[i])

    def difference(self, i: int, j: int) -> float:
        """How much further the clap travels to mic i than to mic j (metres)."""
        return self.far(i) - self.far(j)

    def delay_ms(self, i: int, j: int) -> float:
        return 1000 * self.difference(i, j) / self.sound

    def branch(self, i: int, j: int, reach: float = 3.2, n: int = 161, both: bool = False):
        """All places with that same difference: one branch, bent round the nearer microphone j."""
        F, G = np.array(self.mics[i]), np.array(self.mics[j])
        diff = self.difference(i, j)
        if diff < 0:
            F, G, diff = G, F, -diff
        a, c = diff / 2, distance(F, G) / 2
        b = math.sqrt(c * c - a * a)
        u = (G - F) / (2 * c)
        v = np.array([-u[1], u[0]])
        t = np.linspace(-reach, reach, n)
        near = (F + G) / 2 + np.outer(a * np.cosh(t), u) + np.outer(b * np.sinh(t), v)
        return (near, (F + G) - near) if both else near


@dataclass(frozen=True)
class Table:
    """The family portrait: one row per curve."""

    names: tuple[str, ...] = NAMES
    e: tuple[str, ...] = ("e = 0", "0 < e < 1", "e = 1", "e > 1")
    samples: tuple[float, ...] = (0.0, 0.6, 1.0, 1.4)


HOOK = Hook()
FIRE = FireAndRiver()
CONE = Cone()
SCOOP = Cone(k=0.4, height=4.2, pivot=(0.0, 2.2), ellipse_tilt=30)      # the tall cone for the balls
TORCH = Torch()
PARA = Parabola()
THROW = Throw()
DISH = Dish()
ELL = Ellipse()
ROOM = WhisperRoom()
HYP = Hyperbola()
FLIP = SignFlip()
TOWER = Tower()
TURNED = Turned()
CANNON = Cannon()
CLAP = Clap()
TABLE = Table()


def verify() -> int:
    """Textbook results and the brief's answers. Returns the number of checks; raises on a failure."""
    n = 0

    def ok(condition: bool, message: str) -> None:
        nonlocal n
        n += 1
        if not condition:
            raise AssertionError(message)

    close = lambda a, b, tol=1e-9: abs(a - b) < tol
    # clipping
    piece = clip_curve(np.array([(-3.0, 0.0), (3.0, 0.0)]), (-1, 1, -1, 1))
    ok(len(piece) == 1 and np.allclose(piece[0], [(-1, 0), (1, 0)]), "clip: a segment")
    ok(len(clip_curve(ELL.points(), (-6, 6, -1, 1))) >= 2, "clip: an ellipse in two pieces")
    # focus and directrix
    for e in (0.2, 0.6, 0.93, 1.0, 1.4, 2.2):
        F = FIRE.curve(e)
        parts = F.branches()
        ok(len(parts) == (2 if e > 1 else 1), f"focal: pieces at e = {e}")
        for part in parts:
            ok(np.allclose([F.ratio(p) for p in part[::7]], e, rtol=1e-6), f"focal: ratio at e = {e}")
        closed = np.linalg.norm(parts[0][0] - parts[0][-1]) < 1e-6
        ok(closed == (e < 1), f"focal: open or closed at e = {e}")
        ok((F.x2_coefficient > 1e-12) == (e < 1), "one minus e squared changes sign at 1")
        # (1 − e²)x² + y² − 2e²dx − e²d² = 0
        x, y = F.branches()[0][100]
        ok(close((1 - e * e) * x * x + y * y - 2 * e * e * F.d * x - (e * F.d) ** 2, 0, 1e-6), "focal: squared form")
    ok(all(p[0] < FIRE.curve(1.4).directrix for p in FIRE.curve(1.4).branches()[1]), "the far branch is across the river")
    small = FIRE.fixed_size(0.02, 0.0)
    r = np.hypot(*small.branches()[0].T)
    ok(r.max() - r.min() < 0.002 * FIRE.size and abs(small.fx) < 0.05 and small.directrix < -100, "e → 0: a circle, river far away")
    for q in (0.0, 0.2, 0.77):
        x, y = HOOK.planet(q)
        ok(close((x / HOOK.orbit.a) ** 2 + (y / HOOK.orbit.b) ** 2, 1, 1e-6), "hook: the planet is on its ellipse")
    for q in (-3.0, 0.0, 2.0):
        x, y = HOOK.comet(q)
        ok(x < 0 and close((x / HOOK.flyby.a) ** 2 - (y / HOOK.flyby.b) ** 2, 1, 1e-6), "hook: the comet is on its hyperbola")
    # cone cuts
    for cone in (CONE, SCOOP):
        for tilt in (0.0, cone.ellipse_tilt, cone.parabola_tilt, cone.hyperbola_tilt):
            for b in cone.branches(tilt):
                p = cone.in_space(b, tilt)
                ok(np.allclose(p[:, 0] ** 2 + p[:, 2] ** 2, (cone.k * p[:, 1]) ** 2, atol=1e-9), f"cone: cut at {tilt}")
            # the slice obeys the page's rule, with the ball's touching point as focus
            centre, rad = cone.ball(tilt)
            sb, cb = math.sin(math.radians(cone.beta)), math.cos(math.radians(cone.beta))
            ok(close(rad, centre[1] * sb), "ball touches the cone")
            F = cone.focus(tilt)
            ok(close(np.linalg.norm(F - centre), rad), "ball touches the glass at F")
            ok(np.allclose(cone.in_space([((F[1] - cone.pivot[1]) / math.sin(math.radians(tilt)) if tilt else F[0] - cone.pivot[0], 0)], tilt)[0], F), "F is on the glass")
            level = cone.ring_height(tilt)
            for b in cone.branches(tilt)[-1:]:
                for u, w in b[::40]:
                    P = cone.in_space([(u, w)], tilt)[0]
                    if P[1] <= 0:
                        continue
                    T = cone.down_the_side(P, level)
                    PF, PT = np.linalg.norm(P - F), np.linalg.norm(P - T)
                    ok(close(PF, PT, 1e-6), f"equal tangents at tilt {tilt}")
                    if tilt:
                        ok(close(PF, cone.e(tilt) * abs(u - cone.directrix_u(tilt)), 1e-6), f"PF = e PM at tilt {tilt}")
    ok([CONE.kind(t) for t in CONE.tilts] == list(NAMES), "cone: the four kinds")
    ok([kind_of(CONE.e(t)) for t in CONE.tilts] == list(NAMES), "cone: e names the same kinds")
    ok(close(CONE.e(40), math.cos(math.radians(CONE.alpha(40))) / math.cos(math.radians(CONE.beta))), "e = cos α / cos β")
    ok(close(CONE.tilt_for(1.0), CONE.parabola_tilt), "e = 1 at the side's own tilt")
    # two balls: the string rule
    t = SCOOP.ellipse_tilt
    F1, F2 = SCOOP.focus(t), SCOOP.focus(t, True)
    slant = (SCOOP.ring_height(t, True) - SCOOP.ring_height(t)) / math.cos(math.radians(SCOOP.beta))
    lo, hi = SCOOP._roots(t)
    for q in np.linspace(0, 6, 13):
        P = SCOOP.on_ellipse(t, q)
        ok(close(P[0] ** 2 + P[2] ** 2, (SCOOP.k * P[1]) ** 2, 1e-9), "scoop: P is on the cone")
        ok(close(np.linalg.norm(P - F1) + np.linalg.norm(P - F2), slant, 1e-9), "two balls: the sum is ring to ring")
    ok(close(slant, hi - lo, 1e-9), "ring to ring equals the long axis")
    # torch
    ok([TORCH.kind(x) for x in TORCH.leans] == list(NAMES), "torch: the four kinds")
    c = TORCH.edge(0.0)
    ok(np.allclose(np.hypot(c[:, 0], c[:, 1] - TORCH.y), TORCH.reach * math.tan(math.radians(TORCH.half))), "torch: straight on, a circle")
    for lean in TORCH.leans:
        a, v = TORCH.axis(lean), TORCH.edge_rays(lean)
        ok(np.allclose(v @ a, math.cos(math.radians(TORCH.half))), "torch: rays on the cone")
        q = TORCH.patch(lean)
        ok(len(q) > 20 and q[:, 1].max() <= TORCH.wall[3] + 1e-9, "torch: the patch is on the wall")
    ok(TORCH.patch(TORCH.leans[1])[:, 1].max() < TORCH.wall[3] - 0.2, "torch: the ellipse closes on the wall")
    # parabola
    ok((PARA.four_p, PARA.y, PARA.to_focus, PARA.to_directrix) == (8, 4, 4, 4), "parabola: y² = 8x, (2, 4), 4 = 4")
    for y in np.linspace(-5, 5, 11):
        ok(close(distance((PARA.at(y), y), (PARA.p, 0)), PARA.at(y) + PARA.p), "parabola: PF = PM")
    ok(close(THROW.y(THROW.release[0]), THROW.release[1]) and close(float(THROW.y(THROW.lands)), 0, 1e-9), "throw: release and landing")
    lengths = [DISH.path_length(y) for y in DISH.heights]
    ok(np.allclose(lengths, DISH.start + DISH.p), "dish: equal paths")
    for y in DISH.heights:
        ok(np.allclose(DISH.front(y, 99), (DISH.p, 0), atol=1e-9), "dish: every ray meets the focus")
    # ellipse
    ok((ELL.c, ELL.e, ELL.total) == (4, 0.8, 10), "ellipse: 5, 3, 4, 0.8, 10")
    for q in np.linspace(0, 6, 13):
        ok(close(sum(ELL.lengths(q)), 10) and close(sum(ELL.shares(q)), 1), "ellipse: sum 10, shares 1")
    ok(ELL.lengths(math.pi / 2) == (5, 5), "ellipse: the top, five and five")
    G = Focal(ELL.e, ELL.b ** 2 / ELL.c, -ELL.c)
    ok(np.allclose([(p[0] / 5) ** 2 + (p[1] / 3) ** 2 for p in G.branches()[0][::9]], 1), "ellipse: c/a is the same e")
    ok(Ellipse.fixed_a(5, 0.999).b < 0.25, "fixed length, e → 1: a segment")
    for a in ROOM.angles:
        w = ROOM.wall(a)
        ok(close((w[0] / 5) ** 2 + (w[1] / 3) ** 2, 1), "whisper: the wall")
        normal = np.array([w[0] / 25, w[1] / 9])
        normal /= np.linalg.norm(normal)
        i, o = np.subtract(w, ROOM.ellipse.foci[0]), np.subtract(ROOM.ellipse.foci[1], w)
        ok(close(i @ normal / np.linalg.norm(i), -(o @ normal) / np.linalg.norm(o)), "whisper: equal angles")
        ok(np.allclose(ROOM.front(a, 10), (4, 0)), "whisper: all arrive together")
    # hyperbola
    ok((HYP.c, HYP.difference) == (5, 6) and close(HYP.e, 5 / 3), "hyperbola: 3, 4, 5, 5/3")
    for q in np.linspace(-2, 2, 9):
        d1, d2 = HYP.lengths(q)
        ok(close(d1 - d2, 6, 1e-6), "hyperbola: the difference")
        d1, d2 = HYP.lengths(q, -1)
        ok(close(d2 - d1, 6, 1e-6), "hyperbola: the mirror branch")
        u, v = HYP.shares(q)
        ok(close(u - v, 1, 1e-6), "hyperbola: shares differ by one")
    gaps = [HYP.gap(q) for q in np.linspace(0, 4, 20)]
    ok(all(a > b > 0 for a, b in zip(gaps, gaps[1:])), "the gap shrinks and never vanishes")
    ok(FLIP.closed == ELL, "the flipped equation is the ellipse we built")
    # tower
    for tw in (0, 60, TOWER.twist):
        lo_, hi_ = TOWER.ends(tw)
        ok(np.allclose(np.linalg.norm(hi_ - lo_, axis=1), TOWER.stick), "tower: rigid sticks")
        mid = (lo_ + hi_) / 2
        ok(np.allclose(np.hypot(mid[:, 0], mid[:, 2]), TOWER.waist(tw)), "tower: waist")
        for s in (0.2, 0.8):
            q = lo_ + (hi_ - lo_) * s
            out = TOWER.outline(tw)
            ok(np.allclose(np.hypot(q[:, 0], q[:, 2]), np.interp(q[:, 1], out[:, 1], out[:, 0]), atol=2e-3), "tower: sticks lie on the outline's surface")
    # general equation
    ok(TURNED.quiz.test == 1 and TURNED.quiz.kind == "hyperbola", "xy = 1: B² − 4AC = 1")
    for g in (0, 20, TURNED.angle, 90):
        ok(close(TURNED.start.turned(g).test, TURNED.start.test), "turning keeps B² − 4AC")
        gen = TURNED.start.turned(g)
        x, y = TURNED.points(g).T
        ok(np.allclose(gen.a * x * x + gen.b * x * y + gen.c * y * y, TURNED.f), "turned coefficients fit the turned curve")
    ok(General(1, 0, 1).kind == "circle" and General(0, 0, 1).kind == "parabola" and General(1, 0, -1).kind == "hyperbola", "kinds from A, B, C")
    q = TURNED.quiz_branch()
    ok(np.allclose(q[:, 0] * q[:, 1], 1), "xy = 1")
    # orbits
    for e in CANNON.shots:
        path = CANNON.flight(e, 6.0)
        r_, x_, y_ = np.hypot(path[:, 1], path[:, 2]), path[:, 1], path[:, 2]
        ok(np.allclose(r_ * (1 + e * y_ / r_), 1 + e, atol=1e-4), f"cannon: the flight at e = {e} is the conic")
        ok(r_.min() > CANNON.planet, "cannon: it misses the planet")
    ok([kind_of(e) for e in CANNON.shots] == list(NAMES), "cannon: the four kinds")
    # sound
    for i, j in ((0, 1), (0, 2)):
        b = CLAP.branch(i, j)
        ok(np.allclose([distance(p, CLAP.mics[i]) - distance(p, CLAP.mics[j]) for p in b], CLAP.difference(i, j)), "clap: branch")
        ok(np.min(np.hypot(*(b - CLAP.clap).T)) < 0.15, "clap: on the branch")
        ok(CLAP.difference(i, j) > 0, "clap: the first mic is the far one")
    return n


if __name__ == "__main__":
    print(f"conic_models: {verify()} checks — OK")
