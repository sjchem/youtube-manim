"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.uncertainty_data``
recomputes each quoted number from ``utils.uncertainty_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed`` /
``sci_tex`` helpers, so the picture, the voice and the model cannot disagree.
No digit may appear in the narration at all: the cloned voice reads words.
"""

from __future__ import annotations

import math
import re
from fractions import Fraction

from utils import uncertainty_models as um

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




def mantissa_exponent(value: float, digits: int) -> tuple[float, int]:
    """1.0546e-34, 3 → (1.055, -34): the mantissa rounded as it is spoken and shown."""
    exponent = int(math.floor(math.log10(abs(value))))
    mantissa = round(value / 10 ** exponent, digits)
    if abs(mantissa) >= 10:
        mantissa, exponent = round(mantissa / 10, digits), exponent + 1
    return mantissa, exponent


def sci_words(value: float, digits: int) -> str:
    """1.0546e-34, 3 → 'one point zero five five times ten to the minus thirty-four'."""
    m, e = mantissa_exponent(value, digits)
    return f"{say(m, digits)} times ten to the {integer_words(e)}"


def sci_tex(value: float, digits: int) -> str:
    """The on-screen twin of ``sci_words``: '1.055 \\times 10^{-34}'."""
    m, e = mantissa_exponent(value, digits)
    return rf"{fixed(m, digits)} \times 10^{{{e}}}"


def round_to(value: float, step: float) -> float:
    return round(value / step) * step


def grouped(value: int) -> str:
    """580000 → '580,000' (the screen's thousands separator)."""
    return f"{value:,}"


# ---------------------------------------------------------------------------
# What each scene says
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str]]:
    D, B, BU, T, SH, SL, E = um.DEBROGLIE, um.BEATS, um.BUILD, um.TRADE, um.SHAPES, um.SLIT, um.EVERYDAY
    s_wide, s_mid, s_narrow = T.sigmas
    k_wide, k_mid, k_narrow = (p.dk for p in T.cases)
    out = [
        # 04 de Broglie
        ("04", f"in {year_words(D.year)}"),
        ("04", f"through {integer_words(int(D.volts))} volts"),
        ("04", f"about {say(D.wavelength_nm, 3)} nanometres"),
        ("04", f"{'double' if D.momenta[1] / D.momenta[0] == 2 else '?'} the momentum, and the wavelength halves"),
        # 05 beats
        ("05", f"{'twice' if B.gaps[0] / B.gaps[1] == 2 else '?'} as close, twice as long"),
        # 06 the build
        ("06", f"add a {_ORDINAL_WORD[BU.stages[0]]} wave"),
        ("06", f"then a {_ORDINAL_WORD[BU.stages[1]]}"),
        ("06", f"then {integer_words(BU.stages[2])}"),
        ("06", f"spread of {integer_words(BU.stages[3])} wavelengths"),
        # 08 the trade-off machine
        ("08", f"a position spread of {integer_words(int(s_wide))} units"),
        ("08", f"its wavenumber spread is only {a_fraction(frac(k_wide))}"),
        ("08", f"squeeze the packet to {fraction_words(frac(s_mid / s_wide)).replace('one ', '')} its width"),
        ("08", f"a {_ORDINAL[int(s_wide / s_narrow)]} of the width, {integer_words(int(k_narrow / k_wide))} times the spread"),
        ("08", f"{integer_words(int(s_wide))} times {a_fraction(frac(k_wide))}"),
        ("08", f"{integer_words(int(s_mid))} times {a_fraction(frac(k_mid))}"),
        ("08", f"{a_fraction(frac(s_narrow))} times {integer_words(int(k_narrow))}"),
        ("08", f"always {fraction_words(frac(T.cases[0].product))}"),
        # 10 the inequality
        ("10", f"is at least {fraction_words(frac(SH.floor))}"),
        ("10", f"scores {say(SH.products[1], 2)}"),
        ("10", f"about {say(SH.products[2], 1)}"),
        ("10", "nothing goes below " + fraction_words(frac(SH.floor))),
        # 12 the slit
        ("12", f"in {year_words(SL.year)}"),
        # 14 everyday
        ("14", f"about {sci_words(um.HBAR, 3)} joule seconds"),
        ("14", f"of {integer_words(int(round(E.ball_mass * 1000)))} grams"),
        ("14", f"about {sci_words(E.ball_dv, 0)} metres per second"),
        ("14", f"about {integer_words(int(round_to(E.drift_years, 1e9) / 1e9))} billion years"),
        ("14", f"of {say(E.electron_dx * 1e9, 1)} nanometres"),
        ("14", f"about {integer_words(int(round_to(E.electron_dv, 1e4)))} metres per second"),
        ("14", f"about {integer_words(int(round(E.parker_ratio)))} times the parker solar probe's record speed"),
        ("14", f"{integer_words(int(round(E.mass_ratio)))} times heavier"),
        ("14", f"about {integer_words(int(round(E.proton_dv)))} metres per second"),
    ]
    return out


def claims() -> list[tuple[bool, str]]:
    D, B, BU, T, SH, SL, E, P = um.DEBROGLIE, um.BEATS, um.BUILD, um.TRADE, um.SHAPES, um.SLIT, um.EVERYDAY, um.PILES
    return [
        (D.schematic_wavelength(D.momenta[1]) < D.schematic_wavelength(D.momenta[0]), "faster electron, shorter wave (04)"),
        (0.05 < D.wavelength_nm < 0.5, "0.123 nm is about the width of an atom (04)"),
        (B.lump(B.gaps[1]) > B.lump(B.gaps[0]), "closer wavelengths, longer lumps (05)"),
        (B.tone_gaps[1] < B.tone_gaps[0], "tuning slows the beats (05)"),
        (BU.repeat(BU.stages[0]) < BU.half_view, "three waves repeat inside the view (06)"),
        (BU.far_ratio(BU.bell) < 0.04, "the bell of forty waves leaves one packet (06)"),
        (all(abs(p.product - 0.5) < 1e-12 for p in T.cases), "the Gaussian cases all have product one half (08)"),
        (um.SOUND.width(um.SOUND.click_sigma) > 100 * um.SOUND.width(um.SOUND.long_sigma), "a click has a broad spectrum (09)"),
        (min(SH.products) >= SH.floor - 1e-9 and abs(SH.products[0] - SH.floor) < 1e-9, "bell on the floor, nothing below (10)"),
        (abs(E.textbook_form - um.HBAR / 2) < 1e-48, "h over four pi is h-bar over two (10)"),
        (SL.spot(SL.widths[1]) > SL.spot(SL.widths[0]), "narrower slit, wider pattern (12)"),
        (abs(P.product - 0.5) < 1e-12, "identical electrons: Δx Δp = ħ/2 (13)"),
        (E.ball_dv < 1e-25 and E.electron_dv > 1e5, "negligible for a ball, huge for an electron (14)"),
        (E.proton_dv < E.electron_dv / 1000, "heavier things feel it less (14)"),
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
    print(f"uncertainty_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
