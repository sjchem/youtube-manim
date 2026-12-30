"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.photo_data``
recomputes each quoted number from ``utils.photo_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed`` and
``point_tex`` helpers, so the picture, the voice and the model cannot disagree.
No digit may appear in the narration at all: the cloned voice reads words.
"""

from __future__ import annotations

import math
import re
from fractions import Fraction

from utils import photo_models as pm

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

HERTZ_YEAR, STOPWATCH_YEAR, EINSTEIN_YEAR, SPLITTER_YEAR, ATTO_YEAR = 1887, 1928, 1905, 1986, 2018


def spoken_numbers() -> list[tuple[str, str]]:
    W = integer_words
    CS, NA, CU, PT = pm.CAESIUM, pm.SODIUM, pm.COPPER, pm.PLATINUM
    V, G = pm.VIOLET, pm.GREEN
    v0, na = pm.k_max(V.nm), pm.k_max(V.nm, NA)
    billionths = W(round(pm.CLOCK.beams * 1e9))
    rule = "twelve hundred and forty"
    assert pm.HC == 1240 and abs(pm.WAIT.years - 0.5) < 0.06
    return [
        ("01", "about half a year"),
        ("02", f"for caesium, the price is only {say(CS.phi, 2)}"),
        ("02", f"sodium asks for {say(NA.phi, 2)}. copper, {say(CU.phi, 2)}. platinum, {say(PT.phi, 2)}"),
        ("03", f"in {year_words(HERTZ_YEAR)}, heinrich hertz"),
        ("04", "our half a year"),
        ("07", f"a wavelength of {W(round(CS.edge))} nanometres"),
        ("08", f"it is {say(v0, 2)} volts"),
        ("08", f"carried {say(v0, 2)} electron volts"),
        ("09", f"in {year_words(STOPWATCH_YEAR)}, ernest lawrence"),
        ("09", f"less than {billionths} billionths of a second"),
        ("10", f"in {year_words(EINSTEIN_YEAR)}"),
        ("11", f"divide {rule} by the wavelength"),
        ("11", f"for violet light, {W(round(V.nm))} nanometres, that is {say(V.photon, 1)}"),
        ("11", f"leaving caesium costs {say(CS.phi, 2)}. what is left? {say(v0, 2)}"),
        ("11", f"could just climb: {say(v0, 2)} volts"),
        ("13", f"its price is {say(NA.phi, 2)}"),
        ("13", f"a wavelength of {W(round(G.nm))} nanometres"),
        ("13", f"{rule}, divided by {W(round(G.nm))}, is {say(G.photon, 2)}. that is less than {say(NA.phi, 2)}"),
        ("13", f"now try violet, {W(round(V.nm))} nanometres"),
        ("13", f"{say(V.photon, 1)}, minus {say(NA.phi, 2)}. that gives {say(na, 2)} volts"),
        ("16", f"in {year_words(SPLITTER_YEAR)}"),
        ("17", "in twenty eighteen, physicists timed it"),
        ("17", f"about {W(round(pm.CLOCK.atto * 1e18))} attoseconds"),
        ("17", f"less than {billionths} billionths of a second"),
    ]


def claims() -> list[tuple[bool, str]]:
    E, T, F, M = pm.Escape, pm.TUBE, pm.FIELD, pm.MILLIKAN
    yellow = 570 <= pm.CAESIUM.edge <= 590
    k = [pm.k_max(nm) for nm in (570, 530, 470, 400)]
    return [
        (not pm.frees(pm.RED.nm) and pm.frees(pm.VIOLET.nm), "the red beam stays below threshold while violet frees electrons (01)"),
        (pm.CAESIUM.phi == min(m.phi for m in pm.METALS), "caesium has the lowest price shown (02)"),
        (F.wave(0.4).max() == F.wave(0.4).min(), "a wave gives every atom the same share (04)"),
        (abs(len(E(400, 60).at(2.2)) / len(E(400, 30).at(2.2)) - 2) < 0.25, "twice the light, twice the electrons (06)"),
        (E(400, 60).k_max == E(400, 6).k_max, "the top speed ignores brightness (06)"),
        (not pm.frees(pm.RED.nm) and not pm.frees(605), "red and orange free nothing (07)"),
        (yellow, "the border lies in the yellow (07)"),
        (all(a < b for a, b in zip(k, k[1:])), "bluer light, faster electrons (07)"),
        (T.share(-T.v0) == 0 and T.current(0, 2) == 2 * T.current(0, 1), "brighter lifts the curve; same start (08)"),
        ((T.energies(30) >= 0.3).mean() > (T.energies(30) >= 0.6).mean(), "a higher hill stops more electrons (08)"),
        (pm.CLOCK.beams < pm.CLOCK.wave, "the stopwatch beats the wave (09)"),
        (pm.RED.photon < pm.CAESIUM.phi < pm.VIOLET.photon, "red falls short, violet pays (10)"),
        ((F.photon(400, 1) > 0).sum() == 1, "one electron gets everything (10)"),
        (abs(M.slope(pm.CAESIUM) - M.slope(pm.SODIUM)) < 0.02 * M.slope(pm.CAESIUM), "the same slope for both metals (12)"),
        (M.volts(7, pm.SODIUM) < M.volts(7, pm.CAESIUM), "a dearer metal shifts the line (12)"),
        (not pm.frees(pm.GREEN.nm, pm.SODIUM), "the challenge: no electrons (13)"),
        (pm.CAMERA.noise(2) > pm.CAMERA.noise(60), "more photons, clearer photo (14)"),
        (pm.CLOCK.atto < pm.CLOCK.beams, "the last clock is the shortest (17)"),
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
    print(f"photo_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
