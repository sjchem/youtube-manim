"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.sch_data``
recomputes each quoted number from ``utils.sch_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed`` and
``point_tex`` helpers, so the picture, the voice and the model cannot disagree.
No digit may appear in the narration at all: the cloned voice reads words.
"""

from __future__ import annotations

import math
import re
from fractions import Fraction

import numpy as np

from utils import sch_models as pm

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

EQUATION_YEAR, DE_BROGLIE_YEAR, RINGS_YEAR, NOBEL_YEAR = 1926, 1924, 1927, 2023


def spoken_numbers() -> list[tuple[str, str]]:
    W = integer_words
    B, H1 = pm.BOX, pm.HYDROGEN
    small, big = W(round(pm.BLUE.size)), W(round(pm.RED.size))
    hair = round(pm.HAIR / round(pm.BLUE.size) / 1000)
    fall = H1.energy(3) - H1.energy(2)
    four = round(pm.HALF_BOX.energy(1) / B.energy(1))
    assert round(math.log10(pm.BALL.smaller)) == 19 and pm.HC == 1240
    return [
        ("01", f"{W(len(pm.DOTS))} bottles"),
        ("01", ". ".join(d.name for d in pm.DOTS)),
        ("01", f"in {year_words(2013)}"),
        ("01", f"in {year_words(EQUATION_YEAR)}"),
        ("02", f"about {big} nanometres wide. the small one, only about {small}"),
        ("02", f"about {W(hair)} thousand times wider"),
        ("03", f"in {year_words(DE_BROGLIE_YEAR)}, louis de broglie"),
        ("03", f"{W(RINGS_YEAR - DE_BROGLIE_YEAR)} years later"),
        ("04", f"half as long, and the energy of motion becomes {W(round(pm.kinetic(0.5) / pm.kinetic(1)))} times as big"),
        ("07", "thousands of times"),
        ("09", f"the energy is {W(round(B.energy(2) / B.energy(1)))} times as big. with three half waves, {W(round(B.energy(3) / B.energy(1)))} times"),
        ("10", f"in a box {W(round(B.length))} nanometre long. the first step comes out at {say(B.energy(1), 2)} electron volts"),
        ("10", f"the second step is {W(round(B.energy(2) / B.energy(1)))} times as high. {say(B.energy(2), 1)}. so the jump between them is about {say(B.jump(2, 1), 1)} electron volts"),
        ("10", f"half the length, {W(four)} times the energy. {say(pm.HALF_BOX.energy(1), 1)} electron volts"),
        ("11", "about ten billion billion times smaller than a proton"),
        ("12", "orange. yellow. green. blue."),
        ("13", f"about {big} nanometres lies at the red end. about {small} nanometres, at the blue end"),
        ("14", "first blue. then green. yellow. orange. and finally red"),
        ("14", "in twenty twenty-three"),
        ("15", f"at {say(H1.energy(1), 1)} electron volts"),
        ("16", f"the higher step is minus {say(abs(H1.energy(3)), 2)} electron volts"),
        ("16", f"the lower one is minus {say(abs(H1.energy(2)), 2)}"),
        ("16", f"the photon gets {say(fall, 2)} electron volts"),
        ("16", f"divide twelve hundred and forty by {say(fall, 2)}. the answer is {W(round(H1.line(3, 2)))} nanometres"),
        ("18", f"by just a tenth of a nanometre, and the current becomes about {W(round(pm.NEEDLE.factor(0.1)))} times smaller"),
    ]


def claims() -> list[tuple[bool, str]]:
    x = np.linspace(0, 1, 1001)
    low, high = (pm.STEP.wave(v, np.linspace(0, pm.STEP.length, 2001)) for v in (3.0, 7.0))
    g = np.linspace(0, pm.STEP.length, 2001)
    zeros = lambda w: int((np.diff(np.sign(w[1:-1])) != 0).sum())
    right = g > pm.STEP.edge
    crossings = lambda w: g[1:-1][:-1][np.diff(np.sign(w[1:-1])) != 0]
    gaps = lambda c: float(np.diff(c).mean())
    c = crossings(low)
    ends = [pm.shoot(f * pm.BOX.energy(1))[1][-1] for f in (0.6, 1.0, 1.4)]
    t = pm.TUNNEL
    return [
        (pm.BLUE.size == min(d.size for d in pm.DOTS), "the smallest crystals are the blue ones (01, 12)"),
        (pm.RED.gap < pm.BLUE.gap, "a small fall is red, a big fall is blue (02)"),
        (RINGS_YEAR == 1927 and pm.RINGS.hits(4000).shape == (4000, 2), "rings, not one spot (03)"),
        (np.hypot(*pm.RINGS.hits(4000).T).min() > 0.8 > np.median(np.hypot(*pm.RINGS.smear(4000).T)), "little balls would fill the middle (03)"),
        (pm.wavelength(200) < pm.wavelength(50), "faster electron, shorter wave (03)"),
        (pm.bend_radius(1, 3) < pm.bend_radius(1, 6), "a shorter wave bends more sharply (04)"),
        (gaps(c[c > pm.STEP.edge]) > 1.6 * gaps(c[c < pm.STEP.edge]), "over the higher floor the wave is longer (06)"),
        (zeros(high[right]) == 0 and abs(high[right][0]) > 0.05 and abs(high[right][-200]) < 1e-3, "above the total it fades, but reaches in (06)"),
        (abs(pm.BOX.wave(3, 1 / 3)) < 1e-9, "no electron where the wave crosses zero (07)"),
        (ends[0] > 0.2 and abs(ends[1]) < 1e-3 and ends[2] < -0.2, "too little misses, too much overshoots, E₁ lands (08)"),
        (pm.BOX.energy(1) > 0, "the lowest step is not zero (09)"),
        (pm.HC / pm.BOX.jump(2, 1) > 750, "the jump of the 1 nm box is infrared (10)"),
        (np.diff(pm.rungs(9, 9)).max() < np.diff(pm.rungs(1, 9)).min(), "a bigger box: closer steps (11)"),
        (700 < pm.HC / pm.BULK_GAP < 750, "bulk CdSe falls in the deep red (13)"),
        (pm.brus(2.1) - pm.dot_gap(2.1) > 5 * (pm.brus(6.2) - pm.dot_gap(6.2)), "the simple box exaggerates for the smallest dots (13)"),
        (pm.HYDROGEN.energy(4) - pm.HYDROGEN.energy(3) < pm.HYDROGEN.energy(2) - pm.HYDROGEN.energy(1), "the atom's steps crowd at the top (15)"),
        (np.allclose(np.abs(pm.BOX.wave(1, x) * np.exp(-1j * 2.0)) ** 2, pm.BOX.wave(1, x) ** 2), "one step: the chance never changes (17)"),
        (abs(pm.SLOSH.period - 2 * math.pi * pm.HBAR_FS / pm.BOX.jump(2, 1)) < 1e-12, "it rocks in the rhythm of the light (17)"),
        (t.energy < t.wall and 0.05 < t.passed() < 0.25, "not enough energy to climb, and still a small part passes (18)"),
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
    print(f"sch_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
