"""Every number the lesson shows or says, computed — no Manim here.

Each worked example is a small frozen dataclass: the givens are fields and
every intermediate and answer is a property. Scenes read these values
(through ``ctex`` / ``fx`` so the screen rounds the way the voice does), and
``python -m utils.complex_data`` checks that the narration says the same
numbers.

``python -m utils.complex_models`` runs ``verify()``: the textbook results
and the brief's answers, recomputed.

Sources: NCERT Mathematics Class 11, Chapter 4 "Complex Numbers and Quadratic
Equations" (4.2 complex numbers, 4.3 algebra of complex numbers incl. powers
of i and the √a·√b caution, 4.4 modulus and conjugate, 4.5 Argand plane and
polar representation, principal argument −π < θ ≤ π); the brief
"Complex Numbers Visualized — Masterplan" (assets/references); Needham,
*Visual Complex Analysis* (1997), ch. 1 (multiplication as rotation and
scaling); Stewart, *Calculus*, Appendix H (De Moivre, Euler's formula).
"""

from __future__ import annotations

import cmath
import math
from dataclasses import dataclass, field
from fractions import Fraction

PI = math.pi
DEG = PI / 180.0
SQRT3 = math.sqrt(3.0)
E = math.e


def close(a: complex | float, b: complex | float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def arg_deg(z: complex) -> float:
    """Principal argument in degrees, in (−180°, 180°] (NCERT 4.5)."""
    if z == 0:
        raise ValueError("the argument of 0 is undefined")
    return math.degrees(cmath.phase(z))


def quadrant(z: complex) -> int:
    if z.real == 0 or z.imag == 0:
        return 0
    if z.real > 0:
        return 1 if z.imag > 0 else 4
    return 2 if z.imag > 0 else 3


# ---------------------------------------------------------------------------
# Chapter 1 — the number line keeps growing (scene 02)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class NumberLadder:
    """Equations that each demanded new numbers."""
    shift: int = 3          # x + 3 = 1
    target: int = 1
    coeff: int = 2          # 2x = 1
    square: int = 2         # x^2 = 2
    impossible: int = -1    # x^2 = -1

    @property
    def negative_root(self) -> int:
        return self.target - self.shift

    @property
    def half(self) -> Fraction:
        return Fraction(1, self.coeff)

    @property
    def root(self) -> float:
        return math.sqrt(self.square)

    @staticmethod
    def parabola(x: float) -> float:
        return x * x

    def gap(self) -> float:
        """Smallest vertical distance between y = x² and y = −1 (they never meet)."""
        return 0.0 - self.impossible   # min of x² is 0, at x = 0


LADDER = NumberLadder()


# ---------------------------------------------------------------------------
# Chapter 2 — inventing i (scenes 01, 03, 04)
# ---------------------------------------------------------------------------

I = 1j


@dataclass(frozen=True)
class Hook:
    """Scene 01: the same arrow multiplied by 2, by −1 and by i."""
    z: complex = 2 + 1j

    @property
    def doubled(self) -> complex:
        return 2 * self.z

    @property
    def flipped(self) -> complex:
        return -self.z

    @property
    def turned(self) -> complex:
        return I * self.z

    def cycle(self) -> list[complex]:
        return [self.z * I ** k for k in range(5)]


HOOK = Hook()


@dataclass(frozen=True)
class Bombelli:
    """Scene 03: Bombelli's cubic x³ = 15x + 4 (L'Algebra, 1572).

    Cardano's formula for x³ = px + q gives x = ∛(q/2 + √D) + ∛(q/2 − √D)
    with D = (q/2)² − (p/3)³ = −121, so √D = 11i; (2 ± i)³ = 2 ± 11i."""
    p: int = 15
    q: int = 4
    guess: complex = 2 + 1j
    year: int = 1572                 # L'Algebra; the narration says "the fifteen hundreds"

    @property
    def square(self) -> complex:
        return self.guess ** 2

    @property
    def discriminant(self) -> int:
        return (self.q // 2) ** 2 - (self.p // 3) ** 3

    @property
    def root_d(self) -> complex:
        return 1j * math.sqrt(-self.discriminant)

    @property
    def cube(self) -> complex:
        return self.guess ** 3

    @property
    def answer(self) -> float:
        return (self.guess + self.guess.conjugate()).real

    @property
    def lhs(self) -> float:
        return self.answer ** 3

    @property
    def rhs(self) -> float:
        return self.p * self.answer + self.q


BOMBELLI = Bombelli()


@dataclass(frozen=True)
class RootTrap:
    """Scene 03: √(−4)·√(−9) is −6, not √36 = 6 (NCERT 4.3 note)."""
    a: int = -4
    b: int = -9

    @property
    def right(self) -> complex:
        return (1j * math.sqrt(-self.a)) * (1j * math.sqrt(-self.b))

    @property
    def wrong(self) -> float:
        return math.sqrt(self.a * self.b)


ROOT_TRAP = RootTrap()


def i_power(n: int) -> complex:
    return [1, 1j, -1, -1j][n % 4]


@dataclass(frozen=True)
class PowerOfI:
    """Scene 04: reduce the exponent mod 4."""
    n: int

    @property
    def fours(self) -> int:
        return self.n // 4

    @property
    def remainder(self) -> int:
        return self.n % 4

    @property
    def value(self) -> complex:
        return i_power(self.n)


I_35 = PowerOfI(35)
I_CHALLENGE = PowerOfI(2026)


# ---------------------------------------------------------------------------
# Chapter 3 — the complex plane (scenes 05, 06)
# ---------------------------------------------------------------------------

PLANE_EXAMPLE = 3 + 2j
QUADRANT_POINTS: tuple[complex, ...] = (3 + 2j, -2 + 3j, -3 - 2j, 2 - 3j)


# ---------------------------------------------------------------------------
# Chapter 4 — arithmetic (scenes 07–10)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class AddSub:
    z: complex = 2 + 1j
    w: complex = 1 + 2j
    minuend: complex = 3 + 2j
    subtrahend: complex = 1 + 1j
    slide: complex = 1.5 + 0.5j      # translation shown on a grid of points (illustrative)

    @property
    def total(self) -> complex:
        return self.z + self.w

    @property
    def difference(self) -> complex:
        return self.minuend - self.subtrahend


ADD = AddSub()


@dataclass(frozen=True)
class Product:
    """Scene 08 and scene 14: (2 + i)(1 + i) = 1 + 3i."""
    z: complex = 2 + 1j
    w: complex = 1 + 1j

    @property
    def terms(self) -> tuple[complex, complex, complex, complex]:
        """FOIL: a·c, a·di, bi·c, bi·di (the last one is i² · b d)."""
        a, b, c, d = self.z.real, self.z.imag, self.w.real, self.w.imag
        return (a * c, a * d * 1j, b * c * 1j, b * d * (1j * 1j))

    @property
    def value(self) -> complex:
        return self.z * self.w

    @property
    def z_mod(self) -> float:
        return abs(self.z)

    @property
    def w_mod(self) -> float:
        return abs(self.w)

    @property
    def z_arg(self) -> float:
        return arg_deg(self.z)

    @property
    def w_arg(self) -> float:
        return arg_deg(self.w)

    @property
    def mod(self) -> float:
        return abs(self.value)

    @property
    def arg(self) -> float:
        return arg_deg(self.value)


PRODUCT = Product()


@dataclass(frozen=True)
class Conjugate:
    z: complex = 3 + 2j

    @property
    def bar(self) -> complex:
        return self.z.conjugate()

    @property
    def total(self) -> complex:
        return self.z + self.bar

    @property
    def norm(self) -> complex:
        return self.z * self.bar


CONJ = Conjugate()


@dataclass(frozen=True)
class Division:
    """Scene 10: (3 + 2i)/(1 + i) = (5 − i)/2."""
    top: complex = 3 + 2j
    bottom: complex = 1 + 1j

    @property
    def helper(self) -> complex:
        return self.bottom.conjugate()

    @property
    def new_top(self) -> complex:
        return self.top * self.helper

    @property
    def top_terms(self) -> tuple[complex, complex, complex, complex]:
        a, b, c, d = self.top.real, self.top.imag, self.helper.real, self.helper.imag
        return (a * c, a * d * 1j, b * c * 1j, b * d * (1j * 1j))

    @property
    def new_bottom(self) -> float:
        value = self.bottom * self.helper
        assert abs(value.imag) < 1e-12
        return value.real

    @property
    def quotient(self) -> complex:
        return self.new_top / self.new_bottom

    @property
    def check(self) -> complex:
        return self.bottom * self.quotient


DIVISION = Division()


# ---------------------------------------------------------------------------
# Chapter 5 — modulus and argument (scenes 11, 12)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ModArg:
    z: complex = 3 + 4j
    same_circle: tuple[complex, ...] = (5 + 0j, 4 + 3j, -3 + 4j, -5j)
    rival: complex = 4 + 3j          # "is 3 + 4i bigger than 4 + 3i?"
    trap: complex = -3 - 4j          # calculator's tan⁻¹ lands in the wrong quadrant

    @property
    def modulus(self) -> float:
        return abs(self.z)

    @property
    def tan(self) -> Fraction:
        return Fraction(int(self.z.imag), int(self.z.real))

    @property
    def arg(self) -> float:
        return arg_deg(self.z)

    @property
    def trap_tan(self) -> Fraction:
        return Fraction(int(self.trap.imag), int(self.trap.real))

    @property
    def calculator(self) -> float:
        """What tan⁻¹(b/a) returns: always between −90° and 90°."""
        return math.degrees(math.atan(self.trap.imag / self.trap.real))

    @property
    def trap_arg(self) -> float:
        return arg_deg(self.trap)

    @property
    def trap_past_half(self) -> float:
        """The same direction measured counterclockwise past 180°."""
        return 180.0 + self.calculator


MODARG = ModArg()


# ---------------------------------------------------------------------------
# Chapter 6 — multiplication is rotation and scaling (scenes 13–15)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class TimesI:
    z: complex = 2 + 1j

    @property
    def image(self) -> complex:
        return 1j * self.z

    @property
    def dot(self) -> float:
        """Real dot product of z and iz: zero means perpendicular."""
        return self.z.real * self.image.real + self.z.imag * self.image.imag

    @property
    def length(self) -> float:
        return abs(self.z)


TIMES_I = TimesI()


@dataclass(frozen=True)
class RealMultipliers:
    """Scene 14: real multipliers only scale (and a negative one also turns 180°)."""
    z: complex = 2 + 1j
    grow: float = 2.0
    shrink: float = 0.5
    flip: float = -1.0

    @property
    def half_turn(self) -> float:
        return abs(arg_deg(self.flip))


REALS = RealMultipliers()

# A small house in the first quadrant: the shape that every multiplier acts on.
HOUSE: tuple[complex, ...] = (1.0 + 0.5j, 2.2 + 0.5j, 2.2 + 1.5j, 1.6 + 2.15j, 1.0 + 1.5j)
HOUSE_DOOR: tuple[complex, ...] = (1.45 + 0.5j, 1.75 + 0.5j, 1.75 + 1.05j, 1.45 + 1.05j)


def transform(points, w: complex) -> list[complex]:
    return [w * p for p in points]


@dataclass(frozen=True)
class Dials:
    """Scene 15: the multiplier w = r(cos φ + i sin φ), dial by dial (illustrative path)."""
    angle_only: float = 60.0        # degrees, length 1
    length_only: float = 1.5        # length, back at angle 0
    both: tuple[float, float] = (1.3, 135.0)

    @staticmethod
    def w(r: float, deg: float) -> complex:
        return cmath.rect(r, deg * DEG)


DIALS = Dials()


def shape_angles(points) -> list[float]:
    """Interior angles (degrees) of a polygon — unchanged by any multiplier."""
    out = []
    n = len(points)
    for k in range(n):
        a, b, c = points[k - 1], points[k], points[(k + 1) % n]
        u, v = a - b, c - b
        out.append(math.degrees(abs(cmath.phase(v / u))))
    return out


# ---------------------------------------------------------------------------
# Chapter 7 — polar form and De Moivre (scenes 16–18)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Polar:
    """Scene 16: 1 + √3 i = 2(cos π/3 + i sin π/3)."""
    a: float = 1.0
    b: float = SQRT3

    @property
    def z(self) -> complex:
        return complex(self.a, self.b)

    @property
    def r(self) -> float:
        return abs(self.z)

    @property
    def theta_deg(self) -> float:
        return arg_deg(self.z)

    @property
    def theta_pi(self) -> Fraction:
        return Fraction(self.theta_deg / 180).limit_denominator(12)

    @property
    def back(self) -> complex:
        return self.r * complex(math.cos(self.theta_deg * DEG), math.sin(self.theta_deg * DEG))


POLAR = Polar()


@dataclass(frozen=True)
class PolarProduct:
    """Scene 17: 2∠30° × 3∠60° = 6∠90° = 6i; long-hand: (√3 + i)(3/2 + 3√3/2 i)."""
    r1: float = 2.0
    alpha: float = 30.0
    r2: float = 3.0
    beta: float = 60.0

    @property
    def z1(self) -> complex:
        return cmath.rect(self.r1, self.alpha * DEG)

    @property
    def z2(self) -> complex:
        return cmath.rect(self.r2, self.beta * DEG)

    @property
    def r(self) -> float:
        return self.r1 * self.r2

    @property
    def angle(self) -> float:
        return self.alpha + self.beta

    @property
    def value(self) -> complex:
        return self.z1 * self.z2


POLAR_PRODUCT = PolarProduct()


@dataclass(frozen=True)
class DeMoivre:
    """Scene 18: unit steps of 30°, the spiral of (1 + i)^n, and the challenge."""
    step_deg: float = 30.0
    base: complex = 1 + 1j
    worked_n: int = 6
    challenge_base: complex = complex(1.0, SQRT3)
    challenge_n: int = 6

    @property
    def unit(self) -> complex:
        return cmath.rect(1.0, self.step_deg * DEG)

    @property
    def steps_home(self) -> int:
        return round(360 / self.step_deg)

    def unit_power(self, n: int) -> complex:
        return self.unit ** n

    @property
    def base_mod(self) -> float:
        return abs(self.base)

    @property
    def base_arg(self) -> float:
        return arg_deg(self.base)

    def power(self, n: int) -> complex:
        return self.base ** n

    @property
    def worked_mod(self) -> float:
        return self.base_mod ** self.worked_n

    @property
    def worked_angle(self) -> float:
        return self.base_arg * self.worked_n

    @property
    def worked(self) -> complex:
        return self.power(self.worked_n)

    @property
    def challenge_mod(self) -> float:
        return abs(self.challenge_base) ** self.challenge_n

    @property
    def challenge_angle(self) -> float:
        return arg_deg(self.challenge_base) * self.challenge_n

    @property
    def challenge(self) -> complex:
        return self.challenge_base ** self.challenge_n


DEMOIVRE = DeMoivre()


# ---------------------------------------------------------------------------
# Chapter 8 — Euler's formula (scenes 19, 20)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class EulerLimit:
    """Scene 19: (1 + iπ/n)^n → e^{iπ} = −1 (the compound-interest limit, complex)."""
    angle: float = PI
    steps: tuple[int, ...] = (4, 8, 16, 64)

    def factor(self, n: int) -> complex:
        return 1 + 1j * self.angle / n

    def path(self, n: int) -> list[complex]:
        f = self.factor(n)
        return [f ** k for k in range(n + 1)]

    def end(self, n: int) -> complex:
        return self.factor(n) ** n

    def end_mod(self, n: int) -> float:
        return abs(self.end(n))


EULER_LIMIT = EulerLimit()


@dataclass(frozen=True)
class EulerIdentity:
    r1: float = 2.0
    alpha_pi: Fraction = Fraction(1, 6)
    r2: float = 3.0
    beta_pi: Fraction = Fraction(1, 3)

    @staticmethod
    def e_i(theta: float) -> complex:
        return cmath.exp(1j * theta)

    @property
    def product(self) -> complex:
        return (self.r1 * self.e_i(float(self.alpha_pi) * PI)) * (self.r2 * self.e_i(float(self.beta_pi) * PI))


EULER = EulerIdentity()


def helix(theta: float) -> tuple[float, float, float]:
    """Scene 20: the 3D path (θ, cos θ, sin θ) of e^{iθ} lifted along θ."""
    return (theta, math.cos(theta), math.sin(theta))


# ---------------------------------------------------------------------------
# Chapter 9 — applications (scene 21); illustrative values
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Applications:
    amplitudes: tuple[complex, complex] = (0.6 + 0j, 0.8j)
    phase_deg: float = 40.0          # current lags voltage (illustrative)
    current_amp: float = 0.7         # current amplitude relative to the voltage (illustrative)
    sprite_turn_deg: float = 30.0
    # Fourier: odd harmonics with amplitudes 1/k — the first terms of a square wave (illustrative)
    harmonics: tuple[int, ...] = (1, 3, 5)

    @property
    def fourier(self) -> tuple[tuple[int, float], ...]:
        return tuple((k, 1.0 / k) for k in self.harmonics)

    @property
    def probabilities(self) -> tuple[float, float]:
        return tuple(abs(a) ** 2 for a in self.amplitudes)  # type: ignore[return-value]

    @property
    def total(self) -> float:
        return sum(self.probabilities)


APPS = Applications()


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def verify() -> list[str]:
    checks: list[str] = []

    def check(ok: bool, text: str) -> None:
        if not ok:
            raise AssertionError(text)
        checks.append(text)

    L = LADDER
    check(L.negative_root + L.shift == L.target, "x + 3 = 1 → x = −2")
    check(L.coeff * L.half == 1, "2x = 1 → x = 1/2")
    check(close(L.root ** 2, 2) and round(L.root, 3) == 1.414, "x² = 2 → ±√2 ≈ ±1.414")
    check(all(L.parabola(x / 10) >= 0 > L.impossible for x in range(-40, 41)), "x² ≥ 0 > −1: no crossing")

    check(HOOK.cycle()[4] == HOOK.z and close(HOOK.turned, -1 + 2j), "four quarter turns return; i(2+i) = −1+2i")
    check(I * I == -1, "i² = −1")
    check((-I) ** 2 == -1, "(−i)² = −1")

    B = BOMBELLI
    check(B.discriminant == -121 and close(B.root_d, 11j), "D = 4 − 125 = −121, √D = 11i")
    check(close(B.cube, 2 + 11j) and close(B.guess.conjugate() ** 3, 2 - 11j), "(2 ± i)³ = 2 ± 11i")
    check(close(B.answer, 4) and close(B.lhs, 64) and close(B.rhs, 64), "x = 4: 64 = 15·4 + 4")
    check(close(B.square, 3 + 4j) and close(B.square * B.guess, B.cube), "(2+i)² = 3+4i; (3+4i)(2+i) = 2+11i")
    check(1500 <= B.year < 1600, "Bombelli's L'Algebra is from the fifteen hundreds")

    check(close(ROOT_TRAP.right, -6) and close(ROOT_TRAP.wrong, 6), "√−4·√−9 = −6, not 6")

    check([i_power(k) for k in range(5)] == [1, 1j, -1, -1j, 1], "i⁰…i⁴ = 1, i, −1, −i, 1")
    check(all(close(I ** k, i_power(k)) for k in range(40)), "powers of i repeat every 4")
    check(I_35.fours == 8 and I_35.remainder == 3 and I_35.value == -1j, "i³⁵ = i³ = −i")
    check(I_CHALLENGE.fours == 506 and I_CHALLENGE.remainder == 2 and I_CHALLENGE.value == -1, "i²⁰²⁶ = −1")

    check([quadrant(z) for z in QUADRANT_POINTS] == [1, 2, 3, 4], "the four points sit in quadrants 1–4")

    check(ADD.total == 3 + 3j and ADD.difference == 2 + 1j, "(2+i)+(1+2i) = 3+3i; (3+2i)−(1+i) = 2+i")
    check(ADD.difference + ADD.subtrahend == ADD.minuend, "z − w is the arrow from w to z")

    P = PRODUCT
    check(sum(P.terms) == P.value == 1 + 3j, "(2+i)(1+i) = 2 + 2i + i − 1 = 1 + 3i")
    check(close(P.mod, P.z_mod * P.w_mod) and close(P.mod, math.sqrt(10)), "|1+3i| = √5·√2 = √10")
    check(close(P.arg, P.z_arg + P.w_arg) and round(P.z_arg, 2) == 26.57 and round(P.arg, 2) == 71.57,
          "arg: 26.57° + 45° = 71.57°")

    C = CONJ
    check(C.bar == 3 - 2j and C.total == 6 and C.norm == 13, "z̄ = 3−2i; z + z̄ = 6; z z̄ = 13")

    D = DIVISION
    check(D.new_top == 5 - 1j and sum(D.top_terms) == D.new_top and D.new_bottom == 2, "(3+2i)(1−i) = 5 − i; (1+i)(1−i) = 2")
    check(close(D.quotient, 2.5 - 0.5j) and close(D.check, D.top), "(5 − i)/2 = 2.5 − 0.5i; (1+i)(2.5−0.5i) = 3+2i")
    check(close(D.quotient, D.top / D.bottom), "agrees with direct division")

    M = MODARG
    check(close(M.modulus, 5) and all(close(abs(z), 5) for z in M.same_circle), "|3+4i| = 5; same-circle points")
    check(close(abs(M.rival), M.modulus) and M.rival != M.z, "3+4i and 4+3i: equal moduli, different numbers")
    check(M.tan == Fraction(4, 3) and round(M.arg, 2) == 53.13, "tan θ = 4/3, θ ≈ 53.13°")
    check(M.trap_tan == Fraction(4, 3) and round(M.calculator, 2) == 53.13, "−3−4i: tan⁻¹ says 53.13°")
    check(round(M.trap_arg, 2) == -126.87 and quadrant(M.trap) == 3, "principal arg(−3−4i) ≈ −126.87° (Q3)")
    check(close(M.trap_past_half - 360, M.trap_arg), "233.13° − 360° = −126.87°")

    T = TIMES_I
    check(T.image == -1 + 2j and T.dot == 0 and close(abs(T.image), T.length), "i(2+i) = −1+2i, ⟂, same length")
    for p in HOUSE:
        q = 1j * p
        check(close(abs(q), abs(p)) and close(q.real, -p.imag) and close(q.imag, p.real), "(a, b) → (−b, a)")
    check(close(1j * (1j * HOUSE[0]), -HOUSE[0]), "two quarter turns = −1")
    check(close(2 * HOUSE[0] / HOUSE[0], 2) and close(-1 * HOUSE[2], -HOUSE[2]), "real multipliers scale / flip")

    for r, deg in ((1.0, DIALS.angle_only), (DIALS.length_only, 0.0), DIALS.both):
        w = DIALS.w(r, deg)
        moved = transform(HOUSE, w)
        check(all(close(abs(b), r * abs(a)) for a, b in zip(HOUSE, moved)), f"|w z| = {r}|z|")
        check(all(close(arg_deg(b / a), deg if deg <= 180 else deg - 360, 1e-7) for a, b in zip(HOUSE, moved)),
              f"arg(w z) = arg z + {deg}°")
        check(all(close(x, y, 1e-9) for x, y in zip(shape_angles(HOUSE), shape_angles(moved))),
              "interior angles survive the multiplier")
    R = REALS
    check(close(R.z, PRODUCT.z), "scene 14 reuses the product's z")
    for k in (R.grow, R.shrink):
        check(close(abs(k * R.z), k * abs(R.z)) and close(arg_deg(k * R.z), arg_deg(R.z)), f"× {k}: scale only")
    check(close(R.half_turn, 180) and close(abs(arg_deg(R.flip * R.z) - arg_deg(R.z)), 180), "× (−1): half turn")
    w45 = PRODUCT.w
    check(close(w45, 1 + 1j) and close(PRODUCT.z + 1j * PRODUCT.z, PRODUCT.value), "(1+i)z = z + iz")

    Po = POLAR
    check(close(Po.r, 2) and close(Po.theta_deg, 60) and Po.theta_pi == Fraction(1, 3), "1+√3i: r 2, θ 60° = π/3")
    check(close(Po.back, Po.z), "2(cos 60° + i sin 60°) = 1 + √3 i")

    PP = POLAR_PRODUCT
    check(close(PP.z1, SQRT3 + 1j) and close(PP.z2, 1.5 + 1.5 * SQRT3 * 1j), "2∠30° = √3+i; 3∠60° = 3/2 + 3√3/2 i")
    check(close(PP.value, 6j) and PP.r == 6 and PP.angle == 90, "product 6∠90° = 6i")
    for a in (10, 50, 130, -70):
        for b in (20, 75, -150):
            za, zb = cmath.rect(1, a * DEG), cmath.rect(1, b * DEG)
            check(close(za * zb, cmath.rect(1, (a + b) * DEG)), "angles add (addition formulas)")
            check(close(za / zb, cmath.rect(1, (a - b) * DEG)), "division subtracts angles")

    Dm = DEMOIVRE
    check(Dm.steps_home == 12 and close(Dm.unit_power(12), 1), "twelve 30° steps return to 1")
    for n in range(1, 13):
        check(close(Dm.unit_power(n), complex(math.cos(n * Dm.step_deg * DEG), math.sin(n * Dm.step_deg * DEG))),
              "De Moivre (unit)")
    check(close(Dm.base_mod, math.sqrt(2)) and close(Dm.base_arg, 45), "1 + i = √2∠45°")
    check(close(Dm.worked_mod, 8) and close(Dm.worked_angle, 270) and close(Dm.worked, -8j), "(1+i)⁶ = 8∠270° = −8i")
    check(close(Dm.challenge_mod, 64) and close(Dm.challenge_angle, 360) and close(Dm.challenge, 64),
          "(1+√3i)⁶ = 64∠360° = 64")
    check(close((1 + 1j) ** 8, 16) and close((1 + 1j) ** 10, 32j), "(1+i)⁸ = 16, (1+i)¹⁰ = 32i (pinned comment)")

    EL = EULER_LIMIT
    mods = [EL.end_mod(n) for n in EL.steps]
    check(all(a > b > 1 for a, b in zip(mods, mods[1:])), "the overshoot shrinks with more steps")
    check(round(EL.end_mod(64), 2) == 1.08, "64 steps: length ≈ 1.08")
    check(abs(EL.end(10 ** 6) + 1) < 1e-5, "(1 + iπ/n)^n → −1")
    check(abs(cmath.exp(1j * PI) + 1) < 1e-15, "e^{iπ} + 1 = 0")
    for th in (0.3, 1.0, 2.5, -1.2):
        check(close(cmath.exp(1j * th), complex(math.cos(th), math.sin(th))), "e^{iθ} = cos θ + i sin θ")
    check(close(EULER.product, 6j), "2e^{iπ/6} · 3e^{iπ/3} = 6e^{iπ/2} = 6i")
    check(close(complex(*helix(PI)[1:]), -1), "helix at θ = π is over −1")

    A = APPS
    check(close(A.probabilities[0], 0.36) and close(A.probabilities[1], 0.64) and close(A.total, 1),
          "|0.6|² + |0.8i|² = 0.36 + 0.64 = 1")
    t0 = PI / 2 - 0.2                 # just before the jump: the partial sum is near the square wave's top
    part = sum(a * math.sin(k * t0) for k, a in A.fourier)
    check(all(k % 2 == 1 for k in A.harmonics) and 0.6 < part * 4 / PI < 1.4, "odd harmonics 1/k sum toward a square wave")
    check(0 < A.phase_deg < 90 and 0 < A.current_amp < 1, "phasor values are illustrative and drawable")
    rot = cmath.exp(1j * A.sprite_turn_deg * DEG)
    check(all(close(abs(rot * p), abs(p)) for p in HOUSE), "a sprite turned by e^{iθ} keeps every distance from 0")
    return checks


def main() -> int:
    checks = verify()
    print(f"complex_models: {len(checks)} checks — OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
