"""Every number the master class shows or says, computed — no Manim here.

Each worked example is a small frozen dataclass: the givens are fields, every
intermediate and answer is a property. Scenes read these values (through
``fx`` / ``deg`` so the screen rounds the way the voice does) and
``python -m utils.trig_data`` checks the narration says the same numbers.

``python -m utils.trig_models`` runs ``verify()``: textbook identities, the
NCERT example answers and every claim a worked example relies on.

Sources: NCERT Mathematics Class 11, Chapter 3 "Trigonometric Functions"
(radian measure, signs, allied angles, graphs, sum and difference formulas,
general solutions); NCERT Mathematics Class 12, Chapter 2 "Inverse
Trigonometric Functions" (principal value branches).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from fractions import Fraction

import numpy as np

PI = math.pi
DEG = PI / 180.0
SQRT2 = math.sqrt(2.0)
SQRT3 = math.sqrt(3.0)


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# ---------------------------------------------------------------------------
# Published course (Part 1 and Part 2): the values it already showed
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class WaveParameters:
    amplitude: float = 1.0
    angular_frequency: float = 1.0
    phase: float = 0.0
    vertical_shift: float = 0.0

    def value(self, theta):
        return self.amplitude * np.sin(self.angular_frequency * theta + self.phase) + self.vertical_shift

    @property
    def period(self) -> float:
        return math.inf if self.angular_frequency == 0 else 2 * PI / abs(self.angular_frequency)


def combine_tones(theta, amplitudes: tuple[float, ...], frequencies: tuple[float, ...],
                  phases: tuple[float, ...] | None = None):
    if len(amplitudes) != len(frequencies):
        raise ValueError("amplitudes and frequencies must have equal length")
    phase_values = phases or tuple(0.0 for _ in amplitudes)
    result = np.zeros_like(theta, dtype=float) if isinstance(theta, np.ndarray) else 0.0
    for amplitude, frequency, phase in zip(amplitudes, frequencies, phase_values, strict=True):
        result = result + amplitude * np.sin(frequency * theta + phase)
    return result


@dataclass(frozen=True)
class PythagorasTriple:
    """Scenes 04, 05, 08: the 3-4-5 triangle and its enlargement."""
    opposite: float = 3.0
    adjacent: float = 4.0
    scale: float = 1.35

    @property
    def hypotenuse(self) -> float:
        return math.hypot(self.opposite, self.adjacent)

    @property
    def scaled(self) -> tuple[float, float, float]:
        return (self.adjacent * self.scale, self.opposite * self.scale, self.hypotenuse * self.scale)

    @property
    def sin(self) -> Fraction:
        return Fraction(int(self.opposite), int(self.hypotenuse))

    @property
    def cos(self) -> Fraction:
        return Fraction(int(self.adjacent), int(self.hypotenuse))

    @property
    def tan(self) -> Fraction:
        return Fraction(int(self.opposite), int(self.adjacent))


TRIPLE = PythagorasTriple()

# Exact values of the special angles (scene 07), as (sin, cos) squared-over-4.
SPECIAL_DEGREES = (0, 30, 45, 60, 90)


def special_sin(deg: int) -> float:
    """sin of a special angle from the sqrt(n)/2 pattern: sqrt(0..4)/2."""
    return math.sqrt(SPECIAL_DEGREES.index(deg)) / 2


# ---------------------------------------------------------------------------
# Scene 03 — radian measure at work
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class RadianWork:
    deg_whole: int = 40          # NCERT Example 1: 40° 20′ in radians
    minutes: int = 20
    radians_given: float = 6.0   # NCERT Example 2: 6 rad in degrees
    hand_cm: float = 1.5         # NCERT Example 3 (adapted): minute hand 1.5 cm
    elapsed_min: int = 40

    @property
    def one_radian_deg(self) -> float:
        return 180.0 / PI

    @property
    def degrees_fraction(self) -> Fraction:
        return self.deg_whole + Fraction(self.minutes, 60)

    @property
    def radians_fraction(self) -> Fraction:
        """The multiple of pi: (40 + 1/3) / 180 = 121/540."""
        return self.degrees_fraction / 180

    @property
    def radians_value(self) -> float:
        return float(self.radians_fraction) * PI

    @property
    def to_degrees(self) -> float:
        return self.radians_given * 180.0 / PI

    @property
    def hand_turn_deg(self) -> float:
        return 360.0 * self.elapsed_min / 60

    @property
    def hand_turn_pi(self) -> Fraction:
        return Fraction(int(self.hand_turn_deg), 180)

    @property
    def arc_cm(self) -> float:
        return self.hand_cm * float(self.hand_turn_pi) * PI

    @property
    def arc_pi(self) -> Fraction:
        """Arc length as a multiple of pi centimetres."""
        return Fraction(self.hand_cm).limit_denominator(10) * self.hand_turn_pi

    @property
    def wrong_arc_cm(self) -> float:
        """The trap: l = r * theta with theta in degrees."""
        return self.hand_cm * self.hand_turn_deg


RADIAN = RadianWork()


# ---------------------------------------------------------------------------
# Scene 09 — signs in every quadrant and allied angles
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class AlliedAngles:
    base_deg: int = 30          # the reference point on the unit circle
    predict_deg: int = 210      # prediction: cos 210°
    big_deg: int = 765          # NCERT-style: sin 765°

    def point(self, deg: float) -> tuple[float, float]:
        return (math.cos(deg * DEG), math.sin(deg * DEG))

    @property
    def mirrors(self) -> dict[str, int]:
        """The base angle's three reflections, as angles in [0, 360)."""
        t = self.base_deg
        return {"y-axis": 180 - t, "origin": 180 + t, "x-axis": 360 - t}

    @property
    def predict_reference(self) -> int:
        return self.predict_deg - 180

    @property
    def predict_value(self) -> float:
        return math.cos(self.predict_deg * DEG)

    @property
    def big_turns(self) -> int:
        return self.big_deg // 360

    @property
    def big_reduced(self) -> int:
        return self.big_deg - 360 * self.big_turns

    @property
    def big_value(self) -> float:
        return math.sin(self.big_deg * DEG)


ALLIED = AlliedAngles()


def quadrant_of(deg: float) -> int:
    d = deg % 360
    if 0 < d < 90:
        return 1
    if 90 < d < 180:
        return 2
    if 180 < d < 270:
        return 3
    if 270 < d < 360:
        return 4
    return 0


# Which functions are positive in each quadrant (All, Sine, Tangent, Cosine).
POSITIVE_IN = {1: ("sin", "cos", "tan"), 2: ("sin",), 3: ("tan",), 4: ("cos",)}


# ---------------------------------------------------------------------------
# Scene 11 — the other four graphs
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class OtherGraphs:
    probe_deg: float = 50.0      # the tangent-line construction is shown at this angle

    @property
    def tan_probe(self) -> float:
        return math.tan(self.probe_deg * DEG)

    @property
    def tan_period(self) -> float:
        return PI

    @property
    def sec_period(self) -> float:
        return 2 * PI


OTHER = OtherGraphs()

# Domain and range table (NCERT Class 11, 3.3): (function, domain, range) in LaTeX.
DOMAIN_RANGE: tuple[tuple[str, str, str], ...] = (
    (r"\sin x", r"\mathbb{R}", r"[-1,\,1]"),
    (r"\cos x", r"\mathbb{R}", r"[-1,\,1]"),
    (r"\tan x", r"x\neq(2n+1)\tfrac{\pi}{2}", r"\mathbb{R}"),
    (r"\cot x", r"x\neq n\pi", r"\mathbb{R}"),
    (r"\sec x", r"x\neq(2n+1)\tfrac{\pi}{2}", r"(-\infty,-1]\cup[1,\infty)"),
    (r"\csc x", r"x\neq n\pi", r"(-\infty,-1]\cup[1,\infty)"),
)


# ---------------------------------------------------------------------------
# Scene 14 — principal values (Class 12, Chapter 2)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PrincipalValues:
    sin_arg: Fraction = Fraction(-1, 2)     # sin^-1(-1/2)
    cos_arg: Fraction = Fraction(-1, 2)     # cos^-1(-1/2)
    trap_pi: Fraction = Fraction(3, 5)      # sin^-1(sin 3pi/5)

    @property
    def arcsin_value(self) -> float:
        return math.asin(float(self.sin_arg))

    @property
    def arcsin_pi(self) -> Fraction:
        return Fraction(round(self.arcsin_value / PI * 6), 6)

    @property
    def arccos_value(self) -> float:
        return math.acos(float(self.cos_arg))

    @property
    def arccos_pi(self) -> Fraction:
        return Fraction(round(self.arccos_value / PI * 3), 3)

    @property
    def trap_value(self) -> float:
        return math.asin(math.sin(float(self.trap_pi) * PI))

    @property
    def trap_answer_pi(self) -> Fraction:
        return 1 - self.trap_pi


PRINCIPAL = PrincipalValues()


# ---------------------------------------------------------------------------
# Scene 15 — general solutions
# ---------------------------------------------------------------------------


def sin_general(alpha: float, n: int) -> float:
    """x = n pi + (-1)^n alpha solves sin x = sin alpha."""
    return n * PI + (-1) ** n * alpha


def cos_general(alpha: float, n: int, sign: int) -> float:
    return 2 * n * PI + sign * alpha


def tan_general(alpha: float, n: int) -> float:
    return n * PI + alpha


@dataclass(frozen=True)
class GeneralSolution:
    level: Fraction = Fraction(1, 2)          # demo: sin x = 1/2
    # Worked example (NCERT Class 11, Ex. 3.4-style): 2 cos^2 x + 3 sin x = 0
    a2: int = 2
    b1: int = 3

    @property
    def demo_alpha(self) -> float:
        return math.asin(float(self.level))

    @property
    def quadratic(self) -> tuple[int, int, int]:
        """With cos^2 = 1 - sin^2:  2 - 2 s^2 + 3 s = 0  ->  2 s^2 - 3 s - 2 = 0."""
        return (self.a2, -self.b1, -self.a2)

    @property
    def roots(self) -> tuple[float, float]:
        a, b, c = self.quadratic
        disc = math.sqrt(b * b - 4 * a * c)
        return ((-b - disc) / (2 * a), (-b + disc) / (2 * a))

    @property
    def valid_root(self) -> float:
        return next(r for r in self.roots if -1 <= r <= 1)

    @property
    def rejected_root(self) -> float:
        return next(r for r in self.roots if not -1 <= r <= 1)

    @property
    def alpha(self) -> float:
        return math.asin(self.valid_root)

    @property
    def alpha_pi(self) -> Fraction:
        return Fraction(round(self.alpha / PI * 6), 6)

    def solutions(self, n_range=range(-3, 4)) -> list[float]:
        return sorted(sin_general(self.alpha, n) for n in n_range)


GENERAL = GeneralSolution()


# ---------------------------------------------------------------------------
# Scene 17 — identities at work
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class IdentityWork:
    trap_a: int = 30
    trap_b: int = 60
    big: int = 45
    small: int = 30
    triple_check: int = 30

    @property
    def trap_left(self) -> float:
        return math.sin((self.trap_a + self.trap_b) * DEG)

    @property
    def trap_right(self) -> float:
        return math.sin(self.trap_a * DEG) + math.sin(self.trap_b * DEG)

    @property
    def target(self) -> int:
        return self.big - self.small

    @property
    def sin_target(self) -> float:
        return (math.sqrt(6) - SQRT2) / 4

    @property
    def tan_target(self) -> float:
        return 2 - SQRT3

    @property
    def target_rad(self) -> float:
        return self.target * DEG

    def sin3(self, x_deg: float) -> float:
        s = math.sin(x_deg * DEG)
        return 3 * s - 4 * s ** 3


IDENTITY = IdentityWork()


# ---------------------------------------------------------------------------
# Scene 18 — a sin x + b cos x = R sin(x + alpha)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Harmonic:
    a: float = 3.0     # coefficient of sin x
    b: float = 4.0     # coefficient of cos x
    practice_a: float = 5.0
    practice_b: float = 12.0

    @property
    def R(self) -> float:
        return math.hypot(self.a, self.b)

    @property
    def alpha(self) -> float:
        return math.atan2(self.b, self.a)

    @property
    def alpha_deg(self) -> float:
        return self.alpha / DEG

    @property
    def x_max_deg(self) -> float:
        return 90.0 - self.alpha_deg

    @property
    def naive_max(self) -> float:
        return self.a + self.b

    @property
    def practice_R(self) -> float:
        return math.hypot(self.practice_a, self.practice_b)

    def value(self, x: float) -> float:
        return self.a * math.sin(x) + self.b * math.cos(x)

    def compact(self, x: float) -> float:
        return self.R * math.sin(x + self.alpha)


HARMONIC = Harmonic()


# ---------------------------------------------------------------------------
# Scene 20 — solving a triangle (SAS)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class TriangleSAS:
    b: float = 5.0
    c: float = 8.0
    A_deg: float = 60.0

    @property
    def a_squared(self) -> float:
        return self.b ** 2 + self.c ** 2 - 2 * self.b * self.c * math.cos(self.A_deg * DEG)

    @property
    def a(self) -> float:
        return math.sqrt(self.a_squared)

    @property
    def sin_B(self) -> float:
        return self.b * math.sin(self.A_deg * DEG) / self.a

    @property
    def B_deg(self) -> float:
        return math.degrees(math.asin(self.sin_B))

    @property
    def C_deg(self) -> float:
        return 180.0 - self.A_deg - self.B_deg

    @property
    def area(self) -> float:
        return 0.5 * self.b * self.c * math.sin(self.A_deg * DEG)

    @property
    def area_root3(self) -> float:
        """Area as a multiple of root three (exact for A = 60°)."""
        return 0.5 * self.b * self.c * 0.5

    @property
    def sine_ratio(self) -> float:
        return self.a / math.sin(self.A_deg * DEG)

    def vertices(self) -> dict[str, np.ndarray]:
        """A at the origin, side c along +x, so b runs at angle A (model units)."""
        A = np.array([0.0, 0.0, 0.0])
        B = np.array([self.c, 0.0, 0.0])
        C = self.b * np.array([math.cos(self.A_deg * DEG), math.sin(self.A_deg * DEG), 0.0])
        return {"A": A, "B": B, "C": C}


TRIANGLE = TriangleSAS()


# ---------------------------------------------------------------------------
# Scene 22 — beats: sum to product
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Beats:
    f1: float = 440.0       # tuning-fork A
    f2: float = 442.0       # a string 2 Hz sharp
    show_f1: float = 10.0   # slowed copy drawn on screen
    show_f2: float = 12.0

    @property
    def mean(self) -> float:
        return (self.f1 + self.f2) / 2

    @property
    def half_difference(self) -> float:
        return abs(self.f2 - self.f1) / 2

    @property
    def beat_rate(self) -> float:
        return abs(self.f2 - self.f1)

    @property
    def show_mean(self) -> float:
        return (self.show_f1 + self.show_f2) / 2

    @property
    def show_half(self) -> float:
        return abs(self.show_f2 - self.show_f1) / 2

    def show_sum(self, t):
        return np.sin(2 * PI * self.show_f1 * t) + np.sin(2 * PI * self.show_f2 * t)

    def show_product(self, t):
        return 2 * np.sin(2 * PI * self.show_mean * t) * np.cos(2 * PI * self.show_half * t)

    def show_envelope(self, t):
        return 2 * np.abs(np.cos(2 * PI * self.show_half * t))


BEATS = Beats()


# ---------------------------------------------------------------------------
# Scene 23 — Fourier square wave
# ---------------------------------------------------------------------------


def square_partial(x, terms: int):
    """Odd-harmonic partial sum of a square wave of height 1: (4/pi) sum sin(kx)/k."""
    total = 0.0 * np.asarray(x, dtype=float)
    for k in range(1, 2 * terms, 2):
        total = total + np.sin(k * np.asarray(x, dtype=float)) / k
    return 4 / PI * total


# ---------------------------------------------------------------------------
# verify()
# ---------------------------------------------------------------------------


def verify() -> list[str]:
    checks: list[str] = []

    def check(ok: bool, text: str) -> None:
        if not ok:
            raise AssertionError(text)
        checks.append(text)

    # Published course values
    check(close(TRIPLE.hypotenuse, 5.0), "3-4-5: hypotenuse 5")
    check(TRIPLE.sin ** 2 + TRIPLE.cos ** 2 == 1, "(3/5)^2 + (4/5)^2 = 1")
    check(all(close(a, b) for a, b in zip(TRIPLE.scaled, (5.4, 4.05, 6.75))), "x1.35 -> 5.4, 4.05, 6.75")
    check(all(close(special_sin(d), math.sin(d * DEG)) for d in SPECIAL_DEGREES), "sin = sqrt(n)/2 pattern")
    check(close(180 / PI, 57.29577951308232), "one radian = 57.3 degrees")
    check(close(WaveParameters(angular_frequency=2).period, PI), "period of sin 2x is pi")
    check(abs(complex(math.cos(PI), math.sin(PI)) + 1) < 1e-12, "e^{i pi} = -1")

    # Scene 03
    check(RADIAN.radians_fraction == Fraction(121, 540), "40°20' = 121 pi / 540")
    check(close(round(RADIAN.radians_value, 3), 0.704), "121 pi / 540 ≈ 0.704 rad")
    check(close(round(RADIAN.to_degrees, 1), 343.8), "6 rad ≈ 343.8°")
    check(RADIAN.hand_turn_deg == 240 and RADIAN.hand_turn_pi == Fraction(4, 3), "40 min -> 240° = 4pi/3")
    check(RADIAN.arc_pi == 2 and close(round(RADIAN.arc_cm, 2), 6.28), "l = 2 pi cm ≈ 6.28 cm")
    check(close(RADIAN.wrong_arc_cm, 360.0), "degree trap: 360 cm")

    # Scene 09
    check(ALLIED.mirrors == {"y-axis": 150, "origin": 210, "x-axis": 330}, "mirrors of 30°: 150, 210, 330")
    for name, deg in ALLIED.mirrors.items():
        x, y = ALLIED.point(deg)
        bx, by = ALLIED.point(ALLIED.base_deg)
        check(close(abs(x), abs(bx)) and close(abs(y), abs(by)), f"{name} mirror keeps |cos|, |sin|")
    check(close(ALLIED.predict_value, -SQRT3 / 2) and ALLIED.predict_reference == 30, "cos 210° = -√3/2")
    check(ALLIED.big_turns == 2 and ALLIED.big_reduced == 45, "765° = 2 turns + 45°")
    check(close(ALLIED.big_value, SQRT2 / 2), "sin 765° = √2/2")
    for q, funcs in POSITIVE_IN.items():
        deg = 90 * q - 45
        signs = {"sin": math.sin(deg * DEG) > 0, "cos": math.cos(deg * DEG) > 0, "tan": math.tan(deg * DEG) > 0}
        check({f for f, pos in signs.items() if pos} == set(funcs), f"quadrant {q}: positive {funcs}")
    for t in (10, 30, 50, 80):
        r = t * DEG
        check(close(math.sin(PI - r), math.sin(r)) and close(math.cos(PI - r), -math.cos(r)), f"pi - {t}°")
        check(close(math.sin(PI + r), -math.sin(r)) and close(math.cos(PI + r), -math.cos(r)), f"pi + {t}°")
        check(close(math.sin(-r), -math.sin(r)) and close(math.cos(-r), math.cos(r)), f"-{t}°")
        check(close(math.sin(PI / 2 - r), math.cos(r)), f"pi/2 - {t}°")

    # Scene 11
    check(close(math.tan(OTHER.probe_deg * DEG + PI), OTHER.tan_probe), "tan has period pi")
    check(not close(math.cos(OTHER.probe_deg * DEG + PI), math.cos(OTHER.probe_deg * DEG)), "sec does not repeat at pi")
    xs = np.linspace(-6, 6, 2001)
    secs = 1 / np.cos(xs[np.abs(np.cos(xs)) > 1e-6])
    check(np.all(np.abs(secs) >= 1 - 1e-12), "|sec x| >= 1")

    # Scene 14
    check(PRINCIPAL.arcsin_pi == Fraction(-1, 6), "sin^-1(-1/2) = -pi/6")
    check(PRINCIPAL.arccos_pi == Fraction(2, 3), "cos^-1(-1/2) = 2pi/3")
    check(close(PRINCIPAL.trap_value, float(PRINCIPAL.trap_answer_pi) * PI), "sin^-1(sin 3pi/5) = 2pi/5")
    check(float(PRINCIPAL.trap_pi) > 0.5, "3pi/5 lies outside [-pi/2, pi/2]")

    # Scene 15
    check(close(GENERAL.demo_alpha, PI / 6), "sin x = 1/2: alpha = pi/6")
    demo = [sin_general(GENERAL.demo_alpha, n) for n in range(-2, 4)]
    check(all(close(math.sin(x), 0.5) for x in demo), "every n pi + (-1)^n pi/6 has sine 1/2")
    check(GENERAL.quadratic == (2, -3, -2), "2 s^2 - 3 s - 2 = 0")
    check(close(GENERAL.valid_root, -0.5) and close(GENERAL.rejected_root, 2.0), "roots -1/2 and 2")
    check(GENERAL.alpha_pi == Fraction(-1, 6), "alpha = -pi/6")
    for x in GENERAL.solutions():
        check(close(2 * math.cos(x) ** 2 + 3 * math.sin(x), 0.0, 1e-9), f"x = {x:.4f} solves the equation")
    ncert = sorted(n * PI + (-1) ** n * 7 * PI / 6 for n in range(-3, 4))
    ours = set(round(x, 9) for x in (sin_general(GENERAL.alpha, n) for n in range(-8, 9)))
    check(all(round(x, 9) in ours for x in ncert), "same set as NCERT's n pi + (-1)^n 7pi/6")
    for n in range(-2, 3):
        for s in (1, -1):
            check(close(math.cos(cos_general(PI / 3, n, s)), 0.5), "2n pi ± alpha solves cos x = cos alpha")
        check(close(math.tan(tan_general(PI / 3, n)), SQRT3), "n pi + alpha solves tan x = tan alpha")

    # Scene 17
    check(close(IDENTITY.trap_left, 1.0) and close(round(IDENTITY.trap_right, 3), 1.366), "sin 90 = 1 vs 1.366")
    check(close(IDENTITY.sin_target, math.sin(15 * DEG)), "sin 15° = (√6 - √2)/4")
    check(close(round(IDENTITY.sin_target, 4), 0.2588), "sin 15° ≈ 0.2588")
    check(close(IDENTITY.tan_target, math.tan(15 * DEG)), "tan 15° = 2 - √3")
    check(close(round(IDENTITY.target_rad, 3), 0.262), "15° ≈ 0.262 rad, close to sin 15°")
    for d in (10, 30, 47):
        check(close(IDENTITY.sin3(d), math.sin(3 * d * DEG)), f"sin 3x identity at {d}°")
    check(close(IDENTITY.sin3(IDENTITY.triple_check), 1.0), "sin 90° = 3/2 - 1/2 = 1")

    # Scene 18
    check(close(HARMONIC.R, 5.0) and HARMONIC.naive_max == 7, "R = 5, not 7")
    check(close(round(HARMONIC.alpha_deg, 2), 53.13), "alpha ≈ 53.13°")
    check(close(round(HARMONIC.x_max_deg, 2), 36.87), "maximum at x ≈ 36.87°")
    check(all(close(HARMONIC.value(x), HARMONIC.compact(x), 1e-9) for x in np.linspace(-7, 7, 57)),
          "3 sin x + 4 cos x = 5 sin(x + alpha)")
    grid = np.linspace(0, 2 * PI, 20001)
    vals = HARMONIC.a * np.sin(grid) + HARMONIC.b * np.cos(grid)
    check(close(float(vals.max()), 5.0, 1e-6) and close(float(vals.min()), -5.0, 1e-6), "range [-5, 5]")
    check(close(HARMONIC.practice_R, 13.0), "practice: 5 sin x + 12 cos x has maximum 13")

    # Scene 20
    check(close(TRIANGLE.a_squared, 49.0) and close(TRIANGLE.a, 7.0), "a^2 = 49, a = 7")
    check(close(round(TRIANGLE.sin_B, 3), 0.619), "sin B ≈ 0.619")
    check(close(round(TRIANGLE.B_deg, 1), 38.2) and close(round(TRIANGLE.C_deg, 1), 81.8), "B ≈ 38.2°, C ≈ 81.8°")
    check(TRIANGLE.b < TRIANGLE.a, "b < a so B < A: B is acute, no ambiguity")
    check(close(TRIANGLE.area, TRIANGLE.area_root3 * SQRT3) and TRIANGLE.area_root3 == 10, "area = 10√3")
    check(close(round(TRIANGLE.area, 1), 17.3), "area ≈ 17.3")
    check(close(TRIANGLE.c / math.sin(TRIANGLE.C_deg * DEG), TRIANGLE.sine_ratio), "law of sines holds for c")
    check(max(TRIANGLE.C_deg, TRIANGLE.B_deg, TRIANGLE.A_deg) == TRIANGLE.C_deg and TRIANGLE.c > TRIANGLE.a,
          "longest side c faces the largest angle C")
    v = TRIANGLE.vertices()
    check(close(float(np.linalg.norm(v["B"] - v["C"])), TRIANGLE.a), "drawn BC = a")

    # Scene 22
    check(close(BEATS.beat_rate, 2.0) and close(BEATS.mean, 441.0), "440 & 442 Hz: 441 Hz tone, 2 beats/s")
    ts = np.linspace(0, 1, 4001)
    check(np.allclose(BEATS.show_sum(ts), BEATS.show_product(ts)), "sin a + sin b = 2 sin((a+b)/2) cos((a-b)/2)")
    check(np.all(np.abs(BEATS.show_sum(ts)) <= BEATS.show_envelope(ts) + 1e-9), "envelope bounds the sum")

    # Scene 23
    check(close(float(square_partial(PI / 2, 400)), 1.0, 2e-3), "odd harmonics converge to the square wave")
    return checks


if __name__ == "__main__":
    results = verify()
    print(f"trig_models: {len(results)} checks passed")
