"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.trig_data``
recomputes each quoted number from ``utils.trig_models``, converts it to the
words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed`` /
``pi_tex`` helpers, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

import math
from fractions import Fraction

from utils import trig_models as tm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDINAL = {2: "half", 3: "third", 4: "quarter", 5: "fifth", 25: "twenty-fifth"}


def integer_words(n: int) -> str:
    if n < 0:
        return "minus " + integer_words(-n)
    if n < 20:
        return _ONES[n]
    if n < 100:
        tens, ones = divmod(n, 10)
        return _TENS[tens] + ("-" + _ONES[ones] if ones else "")
    if n < 1000:
        hundreds, rest = divmod(n, 100)
        return f"{_ONES[hundreds]} hundred" + (f" and {integer_words(rest)}" if rest else "")
    thousands, rest = divmod(n, 1000)
    tail = "" if not rest else (f" and {integer_words(rest)}" if rest < 100 else f" {integer_words(rest)}")
    return f"{integer_words(thousands)} thousand" + tail


def fixed(value: float, decimals: int) -> str:
    """On-screen number with exactly the digits the narrator says."""
    out = f"{value:.{decimals}f}"
    return "0" + out[2:] if out.startswith("-0") and float(out) == 0 else out


def spoken(text: str) -> str:
    """'2.55' -> 'two point five five'; '-1' -> 'minus one'."""
    negative = text.startswith("-")
    whole, _, decimals = text.lstrip("-").partition(".")
    out = integer_words(int(whole))
    if decimals:
        out += " point " + " ".join(_ONES[int(d)] for d in decimals)
    return ("minus " if negative else "") + out


def say(value: float, decimals: int = 0) -> str:
    if decimals == 0 and abs(value - round(value)) > 1e-9:
        raise ValueError(f"{value} would be spoken as a whole number")
    return spoken(fixed(value, decimals))


def fraction_words(f: Fraction) -> str:
    """Fraction(3, 5) -> 'three fifths'; Fraction(1, 2) -> 'one half'."""
    if f.denominator == 1:
        return integer_words(f.numerator)
    name = _ORDINAL[f.denominator]
    if abs(f.numerator) > 1:
        name += "s"
    return f"{integer_words(f.numerator)} {name}"


def pi_words(f: Fraction) -> str:
    """Fraction(4, 3) -> 'four pi over three'; Fraction(-1, 6) -> 'minus pi over six'; 2 -> 'two pi'."""
    sign = "minus " if f < 0 else ""
    f = abs(f)
    head = "pi" if f.numerator == 1 else f"{integer_words(f.numerator)} pi"
    if f.denominator == 1:
        return sign + head
    return f"{sign}{head} over {integer_words(f.denominator)}"


def pi_tex(f: Fraction) -> str:
    """LaTeX for a multiple of pi: 4/3 -> '\\frac{4\\pi}{3}', -1/6 -> '-\\frac{\\pi}{6}', 2 -> '2\\pi'."""
    sign = "-" if f < 0 else ""
    f = abs(f)
    if f == 0:
        return "0"
    top = r"\pi" if f.numerator == 1 else rf"{f.numerator}\pi"
    if f.denominator == 1:
        return sign + top
    return rf"{sign}\frac{{{top}}}{{{f.denominator}}}"


def frac_tex(f: Fraction) -> str:
    """LaTeX for an on-screen coefficient: 1 -> '', 1/2 -> '\\tfrac{1}{2}'."""
    if f == 1:
        return ""
    return rf"\tfrac{{{f.numerator}}}{{{f.denominator}}}"


def deg_words(value: float, decimals: int = 0) -> str:
    return say(value, decimals) + " degrees"


# ---------------------------------------------------------------------------
# Spoken numbers, scene by scene
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str]]:
    R, A, P, G, I, H, T, B = (tm.RADIAN, tm.ALLIED, tm.PRINCIPAL, tm.GENERAL, tm.IDENTITY, tm.HARMONIC,
                              tm.TRIANGLE, tm.BEATS)
    tri = tm.TRIPLE
    out: list[tuple[str, str]] = [
        # Published course, re-narrated
        ("02", say(R.one_radian_deg, 1)),
        ("04", f"area {integer_words(int(tri.opposite ** 2))}"),
        ("04", f"area {integer_words(int(tri.adjacent ** 2))}"),
        ("04", integer_words(int(tri.hypotenuse ** 2))),
        ("05", fraction_words(tri.sin)),
        ("05", fraction_words(tri.cos)),
        ("05", fraction_words(tri.tan)),
        ("05", say(tri.scale, 2)),
        ("05", ", ".join(say(v, 2 if v != round(v, 1) else 1) for v in tri.scaled[:2]) + ", and " + say(tri.scaled[2], 2)),
        ("08", f"{fraction_words(tri.cos ** 2)} plus {fraction_words(tri.sin ** 2)} makes one"),
        ("08", f"{fraction_words(tri.cos)}, {fraction_words(tri.sin)}, and one"),
        # Scene 03
        ("03", say(R.one_radian_deg, 1)),
        ("03", f"{integer_words(R.deg_whole)} degrees {integer_words(R.minutes)} minutes"),
        ("03", f"{integer_words(R.radians_fraction.numerator)} pi over {integer_words(R.radians_fraction.denominator)}"),
        ("03", say(R.radians_value, 3) + " radians"),
        ("03", f"{integer_words(int(R.degrees_fraction * 3))} thirds"),
        ("03", say(R.radians_given) + " radians"),
        ("03", say(R.to_degrees, 1) + " degrees"),
        ("03", say(2 * math.pi, 2) + " radians"),
        ("03", say(R.hand_cm, 1) + " centimetres"),
        ("03", f"{integer_words(R.elapsed_min)} minutes"),
        ("03", integer_words(int(R.hand_turn_deg)) + " degrees"),
        ("03", pi_words(R.hand_turn_pi) + " radians"),
        ("03", pi_words(R.arc_pi) + " centimetres"),
        ("03", say(R.arc_cm, 2) + " centimetres"),
        ("03", integer_words(int(R.wrong_arc_cm)) + " centimetres"),
        # Scene 09
        ("09", integer_words(A.mirrors["y-axis"]) + " degrees"),
        ("09", integer_words(A.mirrors["origin"]) + " degrees"),
        ("09", "minus " + integer_words(A.base_deg) + " degrees"),
        ("09", "cosine two hundred and ten is minus root three over two"),
        ("09", integer_words(A.big_deg) + " degrees"),
        ("09", f"{integer_words(A.big_turns)} full turns plus {integer_words(A.big_reduced)}"),
        ("09", "root two over two"),
        # Scene 14
        ("14", pi_words(P.arcsin_pi)),
        ("14", pi_words(P.arccos_pi)),
        ("14", pi_words(P.trap_pi)),
        ("14", pi_words(P.trap_answer_pi)),
        # Scene 15
        ("15", pi_words(Fraction(1, 6))),
        ("15", "five pi over six"),
        ("15", "sine x is minus one half, or sine x is two"),
        ("15", "sine of " + pi_words(G.alpha_pi)),
        ("15", "times " + pi_words(G.alpha_pi)),
        ("15", "seven pi over six"),
        # Scene 17
        ("17", "thirty and sixty degrees"),
        ("17", say(I.trap_right, 3)),
        ("17", "fifteen is forty-five minus thirty"),
        ("17", say(I.sin_target, 4)),
        ("17", say(I.target_rad, 3) + " radians"),
        ("17", "two minus root three"),
        ("17", "three times one half, minus four times one eighth, is one"),
        # Scene 18
        ("18", "three sine x plus four cos x"),
        ("18", "seven: three plus four"),
        ("18", "length root of three squared plus four squared: " + say(H.R)),
        ("18", "R is " + say(H.R)),
        ("18", "tangent alpha is four thirds"),
        ("18", say(H.alpha_deg, 2) + " degrees"),
        ("18", say(H.x_max_deg, 2) + " degrees"),
        ("18", "minimum is minus " + say(H.R)),
        # Scene 20
        ("20", f"Side b is {say(T.b)}, side c is {say(T.c)}"),
        ("20", say(T.A_deg) + " degrees"),
        ("20", f"twenty-five plus sixty-four minus forty: forty-nine"),
        ("20", f"Side a is {say(T.a)}"),
        ("20", say(T.sin_B, 3)),
        ("20", "about " + say(T.B_deg, 1) + " degrees"),
        ("20", "about " + say(T.C_deg, 1) + " degrees"),
        ("20", "ten root three"),
        ("20", say(T.area, 1) + " square units"),
        # Scene 22
        ("22", integer_words(int(B.f1)) + " hertz"),
        ("22", integer_words(int(B.f2)) + " hertz"),
        ("22", integer_words(int(B.mean)) + " hertz"),
        ("22", integer_words(int(B.beat_rate)) + " beats per second"),
    ]
    return out


def claims() -> list[tuple[bool, str]]:
    A, P, G, I, H, T = tm.ALLIED, tm.PRINCIPAL, tm.GENERAL, tm.IDENTITY, tm.HARMONIC, tm.TRIANGLE
    R = tm.RADIAN
    return [
        (R.hand_turn_deg < 360, "40 minutes is less than a full turn"),
        (R.wrong_arc_cm > 50 * R.arc_cm, "the degree trap is over fifty times too large"),
        (abs(R.to_degrees - 360) < 20, "6 rad is almost a full turn"),
        (tm.quadrant_of(A.predict_deg) == 3 and A.predict_value < 0, "210° is in quadrant 3, cosine negative"),
        (tm.quadrant_of(A.mirrors["y-axis"]) == 2, "150° is in quadrant 2"),
        (math.sin(math.radians(A.mirrors["y-axis"])) > 0 > math.cos(math.radians(A.mirrors["y-axis"])),
         "at 150° sine stays positive, cosine flips"),
        (abs(math.tan(math.radians(89.9))) > 500, "tan runs to infinity near 90°"),
        (-math.pi / 2 <= P.arcsin_value <= math.pi / 2, "sin^-1 answer lies in the principal range"),
        (0 <= P.arccos_value <= math.pi, "cos^-1 answer lies in [0, pi]"),
        (float(P.trap_pi) > 0.5 and abs(math.sin(float(P.trap_pi) * math.pi)
                                        - math.sin(float(P.trap_answer_pi) * math.pi)) < 1e-12,
         "3pi/5 and 2pi/5 have the same sine"),
        (abs(G.rejected_root) > 1, "sin x = 2 is rejected by the range"),
        (I.trap_left != I.trap_right, "sine does not split over a sum"),
        (abs(I.sin_target - I.target_rad) < 0.005, "sin 15° is close to 15° in radians"),
        (H.R < H.naive_max, "the true maximum 5 is below the naive 7"),
        (abs(math.sin(math.pi / 2) * H.a + math.cos(math.pi / 2) * H.b - H.a) < 1e-12,
         "where sine peaks, cosine is zero"),
        (T.b < T.a and T.B_deg < T.A_deg, "b < a so B < A: no ambiguous case"),
        (T.C_deg > T.A_deg > T.B_deg and T.c > T.a > T.b, "largest side faces the largest angle"),
        (abs(T.A_deg + T.B_deg + T.C_deg - 180) < 1e-9, "angles add to 180°"),
    ]


def main() -> int:
    from narration import SCRIPT

    failed = 0
    numbers = spoken_numbers()
    for key, phrase in numbers:
        text = " ".join(line for _, line in SCRIPT[key]).lower()
        if phrase.lower() not in text:
            print(f"scene_{key}: narration does not say «{phrase}»")
            failed += 1
    for ok, claim in claims():
        if not ok:
            print(f"claim fails: {claim}")
            failed += 1
    print(f"trig_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
