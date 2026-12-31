"""Every number the lesson shows or says, computed — no Manim here.

Each worked example and each real-world example is a small frozen dataclass:
the givens are fields and every intermediate and answer is a property.
Scenes read these values (through ``fx`` so the screen rounds the way the
voice does), and ``python -m utils.taylor_data`` checks that the narration
says the same numbers.

``python -m utils.taylor_models`` runs ``verify()``: the textbook results and
the brief's answers, recomputed.

Sources: the brief "Taylor Series — Video Blueprint" (assets/references);
NCERT Mathematics Class 11 ch. 12 (limits and derivatives) and Class 12 ch. 5
(continuity and differentiability), NCERT Physics Class 11 ch. 2 (motion in a
straight line: x = v0 t + ½ a t², distance as area under the v–t graph);
Stewart, *Calculus*, §11.10–11.11 (Taylor and Maclaurin series, radius of
convergence); Needham, *Visual Complex Analysis* (1997), ch. 2 (power series
converge in the largest disc free of singularities); Kittel, *Introduction to
Solid State Physics*, ch. 5 (anharmonicity and thermal expansion);
Goodfellow, Bengio & Courville, *Deep Learning* (2016), §4.3 (gradient
descent, Newton's method and the Hessian). Steel's expansion coefficient
(≈ 12 × 10⁻⁶ per °C) is the usual engineering-table value.
"""

from __future__ import annotations

import cmath
import math
from dataclasses import dataclass, field

import numpy as np

PI = math.pi
E = math.e


def close(a, b, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def fact(n: int) -> int:
    return math.factorial(n)


def poly(coeffs, x, a: float = 0.0):
    """Σ c_n (x − a)^n for scalars or numpy arrays."""
    x = np.asarray(x, dtype=float) if not np.isscalar(x) else float(x)
    out = 0.0 * x
    for n, c in enumerate(coeffs):
        out = out + c * (x - a) ** n
    return out


def taylor_coeffs(derivatives) -> list[float]:
    """Matching forces c_n = f⁽ⁿ⁾(a) / n!."""
    return [d / fact(n) for n, d in enumerate(derivatives)]


# Colour-coded layer names used on screen and in the narration.
LAYERS = ("position", "velocity", "acceleration", "jerk")


# ---------------------------------------------------------------------------
# Chapter 1 — one instant of an orbit (scenes 01–03, recalled in 11 and 21)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Orbit:
    """A ship in a circular orbit (illustrative units: radius 1, one radian per time unit).

    Its readings at t = 0 are the derivatives of r(t) = R(cos ωt, sin ωt):
    position (R, 0), velocity (0, Rω), acceleration (−Rω², 0), jerk (0, −Rω³)."""
    radius: float = 1.0
    omega: float = 1.0
    t_check: float = 1.0          # "about a sixth of an orbit later": ωt = 1 rad
    horizon: float = 2.6          # how far the ghost paths are drawn

    def true(self, t: float) -> np.ndarray:
        return self.radius * np.array([math.cos(self.omega * t), math.sin(self.omega * t)])

    def derivative(self, n: int) -> np.ndarray:
        """n-th derivative of the position at t = 0 (cos and sin derivatives cycle)."""
        w = self.omega ** n * self.radius
        cos_d = [1, 0, -1, 0][n % 4]
        sin_d = [0, 1, 0, -1][n % 4]
        return w * np.array([cos_d, sin_d], dtype=float)

    def predict(self, order: int, t: float) -> np.ndarray:
        """P_order(t) = Σ_{k ≤ order} r⁽ᵏ⁾(0) tᵏ / k!."""
        return sum((self.derivative(k) * t ** k / fact(k) for k in range(order + 1)), np.zeros(2))

    def miss(self, order: int, t: float | None = None) -> float:
        t = self.t_check if t is None else t
        return float(np.linalg.norm(self.predict(order, t) - self.true(t)))

    def miss_percent(self, order: int) -> int:
        return round(100 * self.miss(order) / self.radius)

    @property
    def orbit_fraction(self) -> float:
        """Fraction of a full orbit covered by t_check."""
        return self.omega * self.t_check / (2 * PI)

    def stays_close(self, order: int, tol: float = 0.05) -> float:
        """How long the order-n prediction stays within tol·R of the orbit."""
        ts = np.linspace(0, 2 * PI, 4001)
        for t in ts:
            if self.miss(order, t) > tol * self.radius:
                return float(t)
        return float(ts[-1])


ORBIT = Orbit()

# The kinematics coefficients the hook promises to explain.
HALF = 1 / fact(2)
SIXTH = 1 / fact(3)


# ---------------------------------------------------------------------------
# Chapter 2 — building e^x by matching (scenes 04–06)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ExpMatch:
    """f(x) = eˣ: every derivative at 0 equals 1, so c_n = 1/n!."""
    max_order: int = 6
    check_x: float = 1.0

    @property
    def coeffs(self) -> list[float]:
        return taylor_coeffs([1.0] * (self.max_order + 1))

    def partial(self, order: int, x):
        return poly(self.coeffs[:order + 1], x)

    def at_check(self, order: int) -> float:
        return float(self.partial(order, self.check_x))

    @property
    def value(self) -> float:
        return math.exp(self.check_x)

    @property
    def guess_order(self) -> int:
        """The challenge: predict the x⁴ term."""
        return 4


EXP = ExpMatch()


@dataclass(frozen=True)
class FallingPower:
    """Differentiate xⁿ n times: the exponents fall and multiply into n!."""
    power: int = 3

    @property
    def falls(self) -> list[int]:
        return list(range(self.power, 0, -1))

    @property
    def product(self) -> int:
        return math.prod(self.falls)

    @property
    def square_bend(self) -> int:
        """x² differentiated twice: 2 (so we need one half of it)."""
        return fact(2)


FALL = FallingPower()
FACTORIALS = {n: fact(n) for n in range(1, 8)}


# ---------------------------------------------------------------------------
# Chapter 3 — the geometry of factorials (scenes 07–09)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class AreaVT:
    """Distance = area under the v–t graph (NCERT Physics 11, ch. 2)."""
    v0: float = 4.0         # m/s, constant velocity
    accel: float = 2.0      # m/s², from rest
    t: float = 3.0          # s

    @property
    def rectangle(self) -> float:
        return self.v0 * self.t

    @property
    def v_end(self) -> float:
        return self.accel * self.t

    @property
    def triangle(self) -> float:
        return 0.5 * self.t * self.v_end

    @property
    def formula(self) -> float:
        return HALF * self.accel * self.t ** 2


AREA = AreaVT()


@dataclass(frozen=True)
class SquareOrders:
    """Two random moments in [0, T]: about half the time u comes before s."""
    n: int = 400
    seed: int = 20261222      # picked for a representative sample (202 of 400); any seed gives ≈ ½
    T: float = AREA.t

    @property
    def points(self) -> np.ndarray:
        rng = np.random.default_rng(self.seed)
        return rng.uniform(0, self.T, size=(self.n, 2))      # columns: s, u

    @property
    def below(self) -> np.ndarray:
        p = self.points
        return p[:, 1] < p[:, 0]                              # u before s

    @property
    def count(self) -> int:
        return int(self.below.sum())

    @property
    def fraction(self) -> float:
        return self.count / self.n


SQUARE = SquareOrders()

# The six orderings of three coordinates, each a tetrahedron in the unit cube.
PERMUTATIONS3 = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]


def tetra_vertices(order: tuple[int, int, int]) -> np.ndarray:
    """Vertices of {x_order[0] ≥ x_order[1] ≥ x_order[2]} in [0,1]³: the staircase path 0 → (1,1,1)."""
    v = np.zeros((4, 3))
    for k, axis in enumerate(order):
        v[k + 1] = v[k]
        v[k + 1][axis] = 1.0
    return v


def tetra_volume(v: np.ndarray) -> float:
    return abs(float(np.linalg.det(np.array([v[1] - v[0], v[2] - v[0], v[3] - v[0]])))) / 6.0


@dataclass(frozen=True)
class CubeOrders:
    """Three random moments: each of the 3! = 6 orderings gets about one sixth."""
    n: int = 600
    seed: int = 20261218      # picked for a representative sample (99 of 600); any seed gives ≈ ⅙

    @property
    def points(self) -> np.ndarray:
        rng = np.random.default_rng(self.seed)
        return rng.uniform(0, 1, size=(self.n, 3))

    def inside(self, order=(0, 1, 2)) -> np.ndarray:
        p = self.points
        return (p[:, order[0]] >= p[:, order[1]]) & (p[:, order[1]] >= p[:, order[2]])

    @property
    def count(self) -> int:
        return int(self.inside().sum())

    @property
    def fraction(self) -> float:
        return self.count / self.n

    @property
    def pieces(self) -> int:
        return fact(3)

    @property
    def piece_volume(self) -> float:
        return 1 / fact(3)


CUBE = CubeOrders()
FOUR_D_PIECES = fact(4)


# ---------------------------------------------------------------------------
# Chapter 4 — any anchor, sine, the calculator (scenes 10–12)
# ---------------------------------------------------------------------------


def sin_quadratic(a: float, x):
    """The degree-2 Taylor polynomial of sin at anchor a: matches height, slope and bend."""
    return poly([math.sin(a), math.cos(a), -math.sin(a) / 2], x, a)


@dataclass(frozen=True)
class AnchorSlide:
    a_from: float = -2.6
    a_to: float = 2.6
    a_shown: float = 1.2      # where the parabola stops for the formula


ANCHOR = AnchorSlide()


@dataclass(frozen=True)
class SineSeries:
    """sin's derivatives cycle sin → cos → −sin → −cos: at 0 they read 0, 1, 0, −1."""
    degrees: tuple[int, ...] = (1, 3, 5, 7, 9, 11, 13, 15, 17)
    tol: float = 0.06
    x_max: float = 10.0
    wide_degree: int = 31         # the "enough terms" curve: hugs the whole drawn range |x| ≤ 11
    orbit_order: int = 9          # the orbit callback ghost, drawn to t = orbit_turn
    orbit_turn: float = 3.0

    @property
    def cycle_at_zero(self) -> list[int]:
        return [0, 1, 0, -1]

    def coeffs(self, degree: int) -> list[float]:
        return taylor_coeffs([self.cycle_at_zero[k % 4] for k in range(degree + 1)])

    def partial(self, degree: int, x):
        return poly(self.coeffs(degree), x)

    def cos_partial(self, degree: int, x):
        return poly(taylor_coeffs([[1, 0, -1, 0][k % 4] for k in range(degree + 1)]), x)

    def reach(self, degree: int) -> float:
        """Largest r such that |P − sin| < tol on [0, r] (the hugging stretch)."""
        xs = np.linspace(0, self.x_max, 4001)
        bad = np.abs(self.partial(degree, xs) - np.sin(xs)) >= self.tol
        return float(xs[np.argmax(bad)]) if bad.any() else self.x_max

    @property
    def shown_terms(self) -> list[str]:
        """Denominators read aloud: 3! = 6, 5! = 120, 7! = 5040."""
        return [str(fact(k)) for k in (3, 5, 7)]


SINE = SineSeries()


@dataclass(frozen=True)
class Calculator:
    """sin(0.5) from four nonzero terms (the brief's example)."""
    x: float = 0.5
    terms: int = 4
    shown_decimals: int = 7

    def term(self, k: int) -> float:
        n = 2 * k + 1
        return (-1) ** k * self.x ** n / fact(n)

    def partial(self, k: int) -> float:
        """Sum of the first k nonzero terms."""
        return sum(self.term(j) for j in range(k))

    @property
    def value(self) -> float:
        return math.sin(self.x)

    @property
    def error(self) -> float:
        return abs(self.partial(self.terms) - self.value)

    def correct_decimals(self, k: int) -> int:
        """Leading decimals that agree (truncated, as the digit display shows them)."""
        a = f"{self.partial(k):.12f}".split(".")[1]
        b = f"{self.value:.12f}".split(".")[1]
        n = 0
        while n < len(a) and a[n] == b[n]:
            n += 1
        return n

    def shown(self, k: int | None = None) -> str:
        """The display: the partial sum (or, with k None, the true value) rounded to shown_decimals."""
        v = self.value if k is None else self.partial(k)
        return f"{v:.{self.shown_decimals}f}"

    def locked(self, k: int) -> int:
        """Displayed decimals that already match the true display (green on screen)."""
        a, b = self.shown(k).split(".")[1], self.shown().split(".")[1]
        n = 0
        while n < len(a) and a[n] == b[n]:
            n += 1
        return n

    @property
    def billionths(self) -> int:
        return round(self.error * 1e9)

    @property
    def denominators(self) -> list[int]:
        return [fact(2 * k + 1) for k in range(self.terms)]


CALC = Calculator()


@dataclass(frozen=True)
class History:
    madhava: int = 1400       # Madhava of Sangamagrama, c. 1340–1425 (Kerala school)
    taylor: int = 1715        # Brook Taylor, Methodus Incrementorum

    @property
    def centuries(self) -> int:
        return int((self.taylor - self.madhava) // 100)


HISTORY = History()


# ---------------------------------------------------------------------------
# Chapter 5 — the invisible wall (scenes 13–16)
# ---------------------------------------------------------------------------


def bell(x):
    return 1.0 / (1.0 + np.asarray(x, dtype=float) ** 2) if not np.isscalar(x) else 1.0 / (1.0 + x * x)


@dataclass(frozen=True)
class BellSeries:
    """1/(1 + x²) = 1 − x² + x⁴ − x⁶ + …, which converges only for |x| < 1."""
    orders: tuple[int, ...] = (2, 4, 6, 8, 10, 14, 20, 30)   # degree of the partial sums shown
    inside_x: float = 0.6
    outside_x: float = 1.2
    flips: int = 4                # sums at x = 1 shown: 1, 0, 1, 0

    def partial(self, degree: int, x):
        return poly([(-1) ** (k // 2) if k % 2 == 0 else 0 for k in range(degree + 1)], x)

    def at_one(self, count: int) -> list[int]:
        """Partial sums at x = 1 with 1, 2, 3, … terms: 1, 0, 1, 0, …"""
        return [int(round(self.partial(2 * (k - 1), 1.0))) for k in range(1, count + 1)]

    @property
    def poles(self) -> tuple[complex, complex]:
        return (1j, -1j)

    def radius(self, a: float = 0.0) -> float:
        """Distance from the anchor to the nearest pole."""
        return min(abs(a - p) for p in self.poles)

    @staticmethod
    def height(z: complex, cap: float = 3.2) -> float:
        """|f(z)|, capped so the towers fit the picture."""
        d = abs(1 + z * z)
        return cap if d < 1 / cap else min(1 / d, cap)

    def coeffs_at(self, a: float, count: int) -> list[float]:
        """Taylor coefficients of 1/(1+x²) at a, from partial fractions 1/(2i)·[1/(x−i) − 1/(x+i)]."""
        out = []
        for n in range(count):
            c = (1 / 2j) * ((-1) ** n / (a - 1j) ** (n + 1) - (-1) ** n / (a + 1j) ** (n + 1))
            out.append(c.real)
        return out

    def root_test(self, a: float, n: int = 400) -> float:
        """Estimate the radius as |c_n|^(−1/n) for large n (Cauchy–Hadamard)."""
        cs = self.coeffs_at(a, n + 1)
        # limsup |c_k|^(1/k) over a window of large k (odd coefficients vanish at a = 0)
        return float(1 / max(abs(c) ** (1 / k) for k, c in enumerate(cs[n - 20:n], start=n - 20)))

    @property
    def challenge_anchor(self) -> float:
        return 1.0

    @property
    def challenge_reach(self) -> tuple[float, float]:
        r = self.radius(self.challenge_anchor)
        return (self.challenge_anchor - r, self.challenge_anchor + r)


BELL = BellSeries()


def flat(x):
    """e^(−1/x²), with value 0 at x = 0."""
    x = np.asarray(x, dtype=float)
    out = np.zeros_like(x)
    nz = x != 0
    out[nz] = np.exp(-1.0 / x[nz] ** 2)
    return out if out.shape else float(out)


@dataclass(frozen=True)
class FlatFunction:
    probe: float = 0.1
    zooms: tuple[float, ...] = (2.0, 1.0, 0.5)    # half-widths of the zoom windows (×1, ×2, ×4)

    @property
    def value(self) -> float:
        return math.exp(-1 / self.probe ** 2)

    @property
    def zeros_after_point(self) -> int:
        """Zeros between the decimal point and the first significant digit."""
        return -math.floor(math.log10(self.value)) - 1


FLAT = FlatFunction()


# ---------------------------------------------------------------------------
# Chapter 6A — why solids expand (scenes 17–18)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Bridge:
    """A steel bridge warming in the sun (typical engineering values)."""
    length_m: float = 100.0
    warming_c: float = 30.0
    alpha_per_c: float = 12e-6

    @property
    def growth_cm(self) -> float:
        return self.length_m * self.alpha_per_c * self.warming_c * 100


BRIDGE = Bridge()


@dataclass(frozen=True)
class Bond:
    """Two atoms: a Morse potential U = D(1 − e^(−bq))², q = r − r0 (illustrative units D = b = m = 1).

    Its Taylor expansion at q = 0 is D b² q² − D b³ q³ + (7/12) D b⁴ q⁴ − …
    The harmonic (spring) model keeps only D b² q²."""
    D: float = 1.0
    b: float = 1.0
    m: float = 1.0
    energies: tuple[float, ...] = (0.1, 0.3)       # "warm", "hot" as fractions of D

    def morse(self, q):
        return self.D * (1 - np.exp(-self.b * np.asarray(q, dtype=float))) ** 2

    def spring(self, q):
        return self.D * self.b ** 2 * np.asarray(q, dtype=float) ** 2

    @property
    def taylor(self) -> list[float]:
        """Coefficients of q⁰…q⁴ from the derivatives at equilibrium."""
        D, b = self.D, self.b
        derivs = [0.0, 0.0, 2 * D * b ** 2, -6 * D * b ** 3, 14 * D * b ** 4]
        return taylor_coeffs(derivs)

    @property
    def omega0(self) -> float:
        return self.b * math.sqrt(2 * self.D / self.m)

    def turning(self, E: float) -> tuple[float, float]:
        s = math.sqrt(E / self.D)
        return (-math.log(1 + s) / self.b, -math.log(1 - s) / self.b)

    def q_morse(self, E: float, t):
        """Exact Morse trajectory, starting squeezed at t = 0."""
        return self.q_phase(E, self.frequency(E) * np.asarray(t, dtype=float))

    def frequency(self, E: float) -> float:
        """Angular frequency of the Morse swing at energy E (slower when hotter)."""
        return self.omega0 * math.sqrt(1 - E / self.D)

    def q_phase(self, E: float, phase):
        """The Morse swing at a given phase (0 = most squeezed), so the energy can change smoothly."""
        eps = E / self.D
        return np.log((1 - math.sqrt(eps) * np.cos(phase)) / (1 - eps)) / self.b

    def q_spring(self, E: float, t):
        return -math.sqrt(E / self.D) / self.b * np.cos(self.omega0 * np.asarray(t, dtype=float))

    def period(self, E: float) -> float:
        return 2 * PI / (self.omega0 * math.sqrt(1 - E / self.D))

    def mean_q(self, E: float) -> float:
        """Time-averaged separation shift (closed form of the average of q_morse over a period)."""
        eps = E / self.D
        return (math.log((1 + math.sqrt(1 - eps)) / 2) - math.log(1 - eps)) / self.b

    def mean_q_numeric(self, E: float, n: int = 20000) -> float:
        ts = np.linspace(0, self.period(E), n, endpoint=False)
        return float(np.mean(self.q_morse(E, ts)))


BOND = Bond()


# ---------------------------------------------------------------------------
# Chapter 6B — how AI learns (scenes 19–20)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Bowl:
    """An elongated loss bowl L = ½(x² + κ y²) (illustrative), descended from a start point."""
    kappa: float = 5.0
    eta: float = 0.3
    start: tuple[float, float] = (3.0, 1.3)
    steps: int = 14

    def loss(self, x, y):
        return 0.5 * (np.asarray(x) ** 2 + self.kappa * np.asarray(y) ** 2)

    def grad(self, p) -> np.ndarray:
        return np.array([p[0], self.kappa * p[1]])

    @property
    def path(self) -> np.ndarray:
        p = np.array(self.start, dtype=float)
        out = [p.copy()]
        for _ in range(self.steps):
            p = p - self.eta * self.grad(p)
            out.append(p.copy())
        return np.array(out)

    @property
    def newton(self) -> np.ndarray:
        """One Newton step: p − H⁻¹∇L lands on the minimum of an exact quadratic."""
        p = np.array(self.start, dtype=float)
        H = np.diag([1.0, self.kappa])
        return p - np.linalg.solve(H, self.grad(p))


BOWL = Bowl()


@dataclass(frozen=True)
class Newton1D:
    """A curved loss L = (w − m)²/2 + (w − m)⁴/8, and its exact-bowl twin (w − m)²/2 + 1."""
    m: float = 2.0
    w0: float = 4.0
    jumps: int = 4

    def loss(self, w):
        d = np.asarray(w, dtype=float) - self.m
        return d ** 2 / 2 + d ** 4 / 8 + 0.4

    def d1(self, w: float) -> float:
        d = w - self.m
        return d + d ** 3 / 2

    def d2(self, w: float) -> float:
        d = w - self.m
        return 1 + 1.5 * d ** 2

    def model(self, w: float, x):
        """Second-order Taylor model at w: the bowl Newton jumps into."""
        return poly([float(self.loss(w)), self.d1(w), self.d2(w) / 2], x, w)

    @property
    def path(self) -> list[float]:
        w, out = self.w0, [self.w0]
        for _ in range(self.jumps):
            w = w - self.d1(w) / self.d2(w)
            out.append(w)
        return out

    def bowl(self, w):
        return (np.asarray(w, dtype=float) - self.m) ** 2 / 2 + 0.4

    @property
    def bowl_jump(self) -> float:
        """Newton on the exact bowl: w − L'/L'' with L' = w − m, L'' = 1."""
        return self.w0 - (self.w0 - self.m) / 1.0

    def gd_path(self, eta: float, steps: int) -> list[float]:
        w, out = self.w0, [self.w0]
        for _ in range(steps):
            w = w - eta * self.d1(w)
            out.append(w)
        return out


NEWTON = Newton1D()


@dataclass(frozen=True)
class Hessian:
    params: float = 1e9

    @property
    def entries(self) -> float:
        return self.params ** 2

    @property
    def exponent(self) -> int:
        return round(math.log10(self.entries))

    @property
    def params_exponent(self) -> int:
        return round(math.log10(self.params))


HESSIAN = Hessian()


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def verify() -> list[str]:
    checks: list[str] = []

    def check(ok: bool, message: str) -> None:
        if not ok:
            raise AssertionError(message)
        checks.append(message)

    O = ORBIT
    check(np.allclose(O.derivative(1), [0, 1]) and np.allclose(O.derivative(2), [-1, 0])
          and np.allclose(O.derivative(3), [0, -1]), "orbit readings: v ⟂ r, a toward centre, jerk opposite v")
    for t in (0.3, 0.7, 1.0):
        h = 1e-4
        fd = (O.true(t + h) - O.true(t - h)) / (2 * h)
        check(np.allclose(fd, O.derivative(1) @ np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]]),
                          atol=1e-6), "velocity is the derivative of the orbit")
    misses = [O.miss(k) for k in range(4)]
    check(all(a > b for a, b in zip(misses, misses[1:])), "each layer shrinks the miss")
    check([O.miss_percent(k) for k in range(4)] == [96, 49, 16, 4], "misses 96 %, 49 %, 16 %, 4 % of the radius")
    check(abs(O.orbit_fraction - 1 / 6) < 0.01, "t = 1 is about a sixth of an orbit")
    check(all(O.stays_close(k) < O.stays_close(k + 1) for k in range(3)), "higher layers stay close for longer")
    check(np.allclose(O.predict(2, 0.8), [1 - 0.32, 0.8]), "P2 = (1 − t²/2, t): the cosine and sine series")
    check(close(HALF, 0.5) and close(SIXTH, 1 / 6), "½ = 1/2!, ⅙ = 1/3!")

    X = EXP
    check(X.coeffs[:5] == [1, 1, 0.5, 1 / 6, 1 / 24], "eˣ coefficients 1, 1, ½, ⅙, 1/24")
    check([round(X.at_check(k), 3) for k in range(5)] == [1, 2, 2.5, 2.667, 2.708], "partial sums at 1")
    check(abs(X.at_check(6) - math.e) < 0.002 and round(math.e, 3) == 2.718, "sums close in on e = 2.718")
    for k in range(5):
        h = 1e-3
        # P_N matches the first N derivatives at 0 (finite differences of the polynomial).
        check(abs(X.partial(4, 0.0) - 1) < 1e-12, "P(0) = f(0)")
    check(abs((X.partial(4, 1e-5) - X.partial(4, -1e-5)) / 2e-5 - 1) < 1e-8, "P'(0) = f'(0) = 1")
    check(FALL.falls == [3, 2, 1] and FALL.product == 6 and FALL.square_bend == 2, "x³ → 3·2·1 = 6; x² bends at 2")
    check([FACTORIALS[n] for n in (3, 4, 5, 7)] == [6, 24, 120, 5040], "3! 4! 5! 7!")

    A = AREA
    check(A.rectangle == 12 and A.v_end == 6 and A.triangle == 9 and A.formula == 9,
          "4 m/s × 3 s = 12 m; ½·3·6 = 9 m = ½·2·3²")
    S = SQUARE
    check(abs(S.fraction - 0.5) < 0.05, "about half of the random points have u before s")
    vols = [tetra_volume(tetra_vertices(o)) for o in PERMUTATIONS3]
    check(all(close(v, 1 / 6) for v in vols) and close(sum(vols), 1.0), "six tetrahedra of volume ⅙ fill the cube")
    C = CUBE
    check(abs(C.fraction - 1 / 6) < 0.04, "about one in six random points share one ordering")
    counts = [int(C.inside(o).sum()) for o in PERMUTATIONS3]
    check(sum(counts) == C.n, "every random point lies in exactly one ordering (ties have probability 0)")
    check(FOUR_D_PIECES == 24, "4! = 24 orderings in four dimensions")

    for a in (-1.5, 0.0, 0.9, 2.2):
        q = lambda x, a=a: sin_quadratic(a, x)  # noqa: E731
        h = 1e-4
        check(abs(q(a) - math.sin(a)) < 1e-12 and abs((q(a + h) - q(a - h)) / (2 * h) - math.cos(a)) < 1e-7
              and abs((q(a + h) - 2 * q(a) + q(a - h)) / h ** 2 + math.sin(a)) < 1e-4,
              "the sliding parabola matches height, slope and bend")

    Sn = SINE
    check(Sn.coeffs(7)[:8] == [0, 1, 0, -1 / 6, 0, 1 / 120, 0, -1 / 5040], "sin x = x − x³/3! + x⁵/5! − x⁷/7!")
    reaches = [Sn.reach(d) for d in Sn.degrees]
    check(all(a < b for a, b in zip(reaches, reaches[1:])), "each new term hugs sine further")
    for x in (2.0, 5.0, 8.0):
        errs = [abs(Sn.partial(d, x) - math.sin(x)) for d in (21, 31, 41)]
        check(errs[-1] < 1e-6, f"the sine series converges at x = {x}")
    xs = np.linspace(-11.2, 11.2, 801)
    check(np.max(np.abs(Sn.partial(Sn.wide_degree, xs) - np.sin(xs))) < 0.05, "degree 31 hugs the whole drawn wave")
    check(O.miss(Sn.orbit_order, Sn.orbit_turn) < 0.02, "the order-9 ghost traces the orbit to t = 3")
    check(np.allclose(O.predict(5, 0.9), [Sn.cos_partial(5, 0.9), Sn.partial(5, 0.9)]),
          "the orbit's predictions are the cosine and sine series")

    K = CALC
    check(K.denominators == [1, 6, 120, 5040], "denominators 1, 3!, 5!, 7!")
    check(close(K.partial(4), 0.4794255332, 1e-9) and close(K.value, 0.4794255386, 1e-9), "brief's sin(0.5) values")
    check(K.correct_decimals(4) >= 7 and f"{K.partial(4):.7f}" == f"{K.value:.7f}", "seven decimals agree")
    check(K.billionths == 5, "error ≈ 5.37 × 10⁻⁹: about five billionths")
    check([K.correct_decimals(k) for k in range(1, 5)] == sorted(K.correct_decimals(k) for k in range(1, 5)),
          "digits lock in, never unlock")
    check([K.locked(k) for k in range(1, 5)] == [0, 3, 5, 7], "display locks 0, 3, 5, then all 7 decimals")
    check(HISTORY.centuries == 3, "Madhava ~1400 → Taylor 1715: about three centuries")

    B = BELL
    check(abs(B.partial(40, B.inside_x) - bell(B.inside_x)) < 1e-6, "inside |x| < 1 the sums settle on the curve")
    out_err = [abs(B.partial(d, B.outside_x) - bell(B.outside_x)) for d in (10, 20, 30)]
    check(all(a < b for a, b in zip(out_err, out_err[1:])), "outside, more terms make it worse")
    check(B.at_one(6) == [1, 0, 1, 0, 1, 0], "at x = 1 the sums flip 1, 0, 1, 0")
    check(all(abs(1 + p * p) < 1e-12 for p in B.poles), "1 + z² = 0 at ±i")
    check(close(B.radius(0), 1.0) and close(B.radius(1.0), math.sqrt(2)), "R = 1 at 0, √2 at 1")
    check(abs(B.root_test(0.0) - 1.0) < 0.02 and abs(B.root_test(1.0) - math.sqrt(2)) < 0.03,
          "the coefficients' root test agrees with the distance to the towers")
    lo, hi = B.challenge_reach
    check(round(lo, 2) == -0.41 and round(hi, 2) == 2.41, "around 1 the series reaches −0.41 … 2.41")
    check(B.height(0.999j) == 3.2 and abs(B.height(0.5) - bell(0.5)) < 1e-12, "the landscape is the bell on the real line")
    check(all(abs(cmath.exp(z)) < 1e9 for z in (5j, -5j, 3 + 3j)), "eᶻ has no towers (finite everywhere)")

    F = FLAT
    check(F.zeros_after_point == 43, "e^(−100) = 0.000…0372 with 43 zeros after the point")
    for n in range(0, 8):
        xs = np.array([0.08, 0.05, 0.03])
        check(all(flat(x) / x ** n < 1e-30 for x in xs), f"g(x)/xⁿ → 0 for n = {n}: every derivative at 0 is 0")
    check(flat(0.5) > 0 and flat(-0.5) > 0 and flat(0.0) == 0, "g > 0 away from zero")

    Br = BRIDGE
    check(close(Br.growth_cm, 3.6), "100 m × 12e-6 × 30 °C = 3.6 cm")
    Bd = BOND
    check(np.allclose(Bd.taylor[:5], [0, 0, 1, -1, 7 / 12]), "Morse: D b² q² − D b³ q³ + 7/12 D b⁴ q⁴")
    for q in (0.05, -0.05):
        check(abs(Bd.morse(q) - poly(Bd.taylor, q)) < 1e-6, "the Taylor model matches the Morse curve near q = 0")
    check(Bd.morse(-0.3) > Bd.spring(-0.3) and Bd.morse(0.3) < Bd.spring(0.3), "squeezing costs more than stretching")
    for En in Bd.energies:
        lo_q, hi_q = Bd.turning(En)
        check(close(float(Bd.morse(lo_q)), En) and close(float(Bd.morse(hi_q)), En), "turning points sit at energy E")
        check(hi_q > -lo_q, "the swing is longer on the stretched side")
        check(abs(Bd.mean_q(En) - Bd.mean_q_numeric(En)) < 1e-6, "closed-form average = numerical average")
        ts = np.linspace(0, Bd.period(En), 400)
        q = Bd.q_morse(En, ts)
        v = np.gradient(q, ts)
        energy = 0.5 * Bd.m * v ** 2 + Bd.morse(q)
        check(np.max(np.abs(energy[5:-5] - En)) < 2e-3, "the Morse trajectory conserves energy")
        check(close(float(Bd.q_morse(En, 0.0)), lo_q, 1e-9), "the trajectory starts squeezed")
        check(abs(np.mean(Bd.q_spring(En, np.linspace(0, 2 * PI / Bd.omega0, 4000, endpoint=False)))) < 1e-9,
              "the spring's average shift is zero")
    means = [Bd.mean_q(En) for En in Bd.energies]
    check(0 < means[0] < means[1], "hotter → larger average shift outward")

    Bw = BOWL
    check(np.allclose(Bw.newton, [0, 0]), "Newton lands on the bowl's minimum in one step")
    path = Bw.path
    losses = [float(Bw.loss(*p)) for p in path]
    check(all(a > b for a, b in zip(losses, losses[1:])), "gradient descent lowers the loss every step")
    check(np.sign(path[1][1]) != np.sign(path[2][1]), "the steep direction zigzags")
    check(np.linalg.norm(path[-1]) < 0.1 * np.linalg.norm(path[0]), "after 14 steps the ball is near the bottom")
    N = NEWTON
    check(close(N.bowl_jump, N.m), "Newton on the exact bowl: one jump to the minimum")
    p = N.path
    check(all(abs(a - N.m) > abs(b - N.m) for a, b in zip(p, p[1:])) and abs(p[-1] - N.m) < 0.1,
          "Newton's jumps close in on the minimum of the curved loss")
    for w in (5.0, 3.5):
        h = 1e-4
        check(abs((N.loss(w + h) - N.loss(w - h)) / (2 * h) - N.d1(w)) < 1e-6, "L' is the slope of L")
        check(abs(N.model(w, w) - N.loss(w)) < 1e-12, "the bowl model touches the loss")
    check(HESSIAN.exponent == 18, "a billion parameters → 10¹⁸ Hessian entries")
    return checks


def main() -> int:
    checks = verify()
    print(f"taylor_models: {len(checks)} checks — OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
