"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.conic_data``
recomputes each quoted number from ``utils.conic_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed`` and
``point_tex`` helpers, so the picture, the voice and the model cannot disagree.
No digit may appear in the narration at all: the cloned voice reads words.
"""

from __future__ import annotations

import math
import re
from fractions import Fraction

from utils import conic_models as cm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDINAL = {2: "half", 3: "third", 4: "quarter", 5: "fifth", 6: "sixth", 7: "seventh", 9: "ninth",
            10: "tenth", 16: "sixteenth", 64: "sixty-fourth"}
_ORDINAL_WORD = {3: "third", 4: "fourth", 5: "fifth", 10: "tenth"}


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


def year_words(year: int) -> str:
    """1807 → 'eighteen oh seven'; 1822 → 'eighteen twenty-two'; 1900 → 'nineteen hundred'."""
    high, low = divmod(year, 100)
    if low == 0:
        return f"{integer_words(high)} hundred"
    if low < 10:
        return f"{integer_words(high)} oh {integer_words(low)}"
    return f"{integer_words(high)} {integer_words(low)}"


def fixed(value: float, decimals: int = 0) -> str:
    """On-screen number with exactly the digits the narrator says."""
    out = f"{value:.{decimals}f}"
    return "0" + out[2:] if out.startswith("-0") and float(out) == 0 else out


def spoken(text: str) -> str:
    """'2.55' -> 'two point five five'; '-0.41' -> 'minus zero point four one'."""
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
    """Fraction(1, 3) -> 'one third'; Fraction(1, 2) -> 'one half'."""
    if f.denominator == 1:
        return integer_words(f.numerator)
    name = _ORDINAL[f.denominator]
    if abs(f.numerator) > 1:
        name += "s"
    return f"{integer_words(f.numerator)} {name}"


def a_fraction(f: Fraction) -> str:
    """Fraction(1, 3) -> 'a third' (the spoken 'a third as long')."""
    assert f.numerator == 1
    return f"a {_ORDINAL[f.denominator]}"


def frac(value: float, limit: int = 1000) -> Fraction:
    return Fraction(value).limit_denominator(limit)


def percent(value: int) -> str:
    return f"{integer_words(value)} percent"


def times_word(n: int) -> str:
    return {1: "once", 2: "twice"}.get(n, f"{integer_words(n)} times")


def frac_tex(f: Fraction) -> str:
    """On-screen fraction: 1 → '1', 1/3 → '\\tfrac{1}{3}'."""
    return str(f.numerator) if f.denominator == 1 else rf"\tfrac{{{f.numerator}}}{{{f.denominator}}}"


def number_tex(v: float, decimals: int | None = None) -> str:
    """The shortest exact on-screen number: 3 → '3', 2.5 → '2.5', −1 → '-1'."""
    if decimals is not None:
        return fixed(v, decimals)
    return str(int(round(v))) if abs(v - round(v)) < 1e-9 else fixed(v, 1)


def point_tex(p) -> str:
    return rf"({number_tex(p[0])},\,{number_tex(p[1])})"


def signed_tex(v: float) -> str:
    """'+ 4' or '- 12' for the middle of an equation."""
    return f"{'+' if v >= 0 else '-'} {number_tex(abs(v))}"


def pair_words(p) -> str:
    """(4, 3) → 'four, three', the way an address is spoken."""
    return ", ".join(_half_words(v) for v in p)


def _half_words(v: float) -> str:
    whole = math.floor(abs(v))
    if abs(abs(v) - whole - 0.5) < 1e-9:
        return ("minus " if v < 0 else "") + integer_words(whole) + " and a half"
    return integer_words(int(round(v)))


# ---------------------------------------------------------------------------
# What each scene says
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str]]:
    W = integer_words
    F, P, E, H, T, N, D = cm.FIRE, cm.PARA, cm.ELL, cm.HYP, cm.TURNED, cm.CANNON, cm.CONE
    third = Fraction(H.c / H.a).limit_denominator(9)
    return [
        ("01", f"{W(len(cm.NAMES))} such different curves"),
        ("01", f"{W(len(D.names))} incredible curves"),
        ("05", f"e is exactly {W(round(F.walks[1]))}"),
        ("06", f"at {say(F.walks[0], 1)}, you must stay closer to the fire"),
        ("06", f"one number, {W(len(cm.NAMES))} curves"),
        ("07", f"in {year_words(DANDELIN_YEAR)}, germinal dandelin"),
        ("08", f"level, {W(round(D.e(0)))}. tilted, below one. parallel to the side, exactly {W(round(D.e(D.parabola_tilt)))}"),
        ("09", f"try p equals {W(P.p)}, so y squared equals {W(P.four_p)} x"),
        ("09", f"when x is {W(P.x)}, y is {W(int(P.y))}"),
        ("09", f"from the focus? {W(int(P.to_focus))}. and from the directrix? also {W(int(P.to_directrix))}"),
        ("10", "turn the whole picture by ninety degrees"),
        ("12", f"it equals the string: {W(int(E.total))}"),
        ("12", f"each half of the string is {W(int(E.lengths(math.pi / 2)[0]))}, and the pin is {W(int(E.c))} from the centre. so b must be {W(E.b)}"),
        ("12", f"a {W(E.b)}, {W(int(E.c))}, {W(E.a)} triangle"),
        ("14", f"its radius is {W(E.a)}"),
        ("14", f"from {W(E.a)} down to {W(E.b)}"),
        ("14", f"{W(int(E.c))} over {W(E.a)} is {say(E.e, 1)}"),
        ("16", f"always {W(int(H.difference))} more than the other"),
        ("16", f"the difference stays {W(int(H.difference))}"),
        ("16", f"they are {W(H.a)} from the centre, and the foci are {W(int(H.c))}. so e is {W(third.numerator)} over {W(third.denominator)}"),
        ("18", f"a equals {W(H.a)}, and b equals {W(H.b)}"),
        ("21", f"a is {W(T.quiz.a)}, c is {W(T.quiz.c)}, and b is {W(T.quiz.b)}. so the answer is {W(T.quiz.test)}"),
        ("21", f"turned by {W(45)} degrees"),
        ("22", f"e is about {say(N.earth, 2)}. almost a circle"),
        ("22", f"for halley's comet, about {say(N.halley, 2)}"),
        ("22", f"in twenty seventeen, a visitor from another star came past, with an e of about {say(N.oumuamua, 1)}"),
    ]


DANDELIN_YEAR = 1822


def claims() -> list[tuple[bool, str]]:
    F, C, S, E, H, N, K, T = cm.FIRE, cm.CONE, cm.SCOOP, cm.ELL, cm.HYP, cm.CANNON, cm.CLAP, cm.TORCH
    near = F.curve(0.6).branches()[0]
    wide = lambda p: cm.Parabola(p).at(4)
    return [
        ([len(C.branches(t)) for t in C.tilts] == [1, 1, 1, 2], "only the hyperbola comes in two pieces (01, 03)"),
        (C.pivot[1] * C.k > 0 and C.kind(0) == "circle", "a level cut is a circle (02)"),
        ([T.kind(x) for x in T.leans] == list(cm.NAMES), "the torch makes all four (04)"),
        (all(F.curve(0.6).to_focus(p) < F.curve(0.6).to_directrix(p) for p in near), "below one you stay closer to the fire (06)"),
        (max(p[0] for p in F.curve(0.9).branches()[0]) > max(p[0] for p in near), "the ellipse grows longer as e rises (06)"),
        (F.fixed_size(0.05, 0).directrix < -40, "the river runs away as e goes to zero (06)"),
        (S.e(S.ellipse_tilt) < 1 and C.e(C.hyperbola_tilt) > 1, "e follows the tilt (08)"),
        (wide(1) > wide(3), "a larger p makes a wider parabola: less depth at the same height (10)"),
        (max(cm.DISH.path_length(y) for y in cm.DISH.heights) - min(cm.DISH.path_length(y) for y in cm.DISH.heights) < 1e-9, "all rays arrive together (11)"),
        (cm.Ellipse.fixed_a(5, 0).b == 5, "e = 0 with a fixed is a circle (14)"),
        (E.b ** 2 + E.c ** 2 == E.a ** 2, "b² + c² = a² (12)"),
        (H.lengths(2)[0] > H.lengths(1)[0] and H.lengths(2)[1] > H.lengths(1)[1], "both distances grow, the difference stays (16)"),
        (H.gap(4) < 0.05 < H.gap(1), "the gap to the asymptote shrinks (18)"),
        (cm.TOWER.waist(cm.TOWER.twist) < 0.6 * cm.TOWER.radius, "a visible waist (19)"),
        (cm.Focal(1, 1).x2_coefficient == 0, "x² disappears at e = 1 (20)"),
        (cm.TURNED.start.turned(30).b != 0, "a turned ellipse has an xy term (21)"),
        ([cm.kind_of(e) for e in N.shots] == list(cm.NAMES), "faster shots run through the family (22)"),
        (abs(N.speed(1.0) - math.sqrt(2)) < 1e-12, "e = 1 at the escape speed (22)"),
        (N.earth < 0.02 and N.halley < 1 < N.oumuamua, "Earth nearly round, Halley bound, the visitor unbound (22)"),
        (K.far(1) < K.far(0) and K.far(2) < K.far(0), "the first microphone is the far one (23)"),
    ]


_DIGIT = re.compile(r"[0-9]")


def main() -> int:
    from narration import SCRIPT

    failed = 0
    numbers = spoken_numbers()
    for key, phrase in numbers:
        text = " ".join(line for _, line in SCRIPT[key]).lower()
        if phrase.lower() not in text:
            print(f"scene_{key}: narration does not say «{phrase}»")
            failed += 1
    for key, beats in SCRIPT.items():
        for _, line in beats:
            if _DIGIT.search(line):
                print(f"scene_{key}: digits in the narration: «{line[:60]}…»")
                failed += 1
    for ok, claim in claims():
        if not ok:
            print(f"claim fails: {claim}")
            failed += 1
    print(f"conic_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
