"""A check on every number the narrator says, and every claim the film makes.

Nothing in this module imports Manim. ``python -m utils.wave_data``
recomputes each quoted number from ``utils.physics_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed``
helper, so the picture, the voice and the model cannot disagree.
No digit may appear in the narration at all: the cloned voice reads words.
"""

from __future__ import annotations

import re

from utils import physics_models as pm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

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


def thousands(value: float) -> str:
    """8849 -> '8,849'."""
    return f"{value:,.0f}"


# ---------------------------------------------------------------------------
# What each scene says
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str]]:
    W, Y = integer_words, year_words
    S, G = pm.SUN, pm.HISTORY
    million = W(round(1 / S.leak() / 1e6))
    return [
        ("01", f"more than {W(int(S.core / 1e6))} million degrees"),
        ("01", f"trusted in {Y(G.christmas[0])}"),
        ("01", f"in {Y(G.first_paper[0])}, one line"),
        ("03", f"about {W(round(S.climb, -1).__int__())} metres"),
        ("03", f"printed that reply in {Y(G.eddington)}"),
        ("04", f"about {W(round(pm.ATOM.lifetime * 1e12))} trillionths of a second"),
        ("04", f"in {Y(G.de_broglie)}, a young french prince"),
        ("05", f"he was {W(G.age)} years old"),
        ("05", "by the end of january"),
        ("08", f"in {Y(G.descartes)}, rené descartes"),
        ("08", f"in june, {Y(G.lorentz_letter[0])}"),
        ("08", "about two weeks later"),
        ("10", "more than a thousand kilometres wide"),
        ("12", f"the summer of {Y(G.born_paper[0])}"),
        ("12", f"{W(G.born_nobel - G.born_paper[0])} years later"),
        ("12", "a hundred percent"),
        ("13", "less than ten millionths of a millimetre"),
        ("14", f"in {Y(G.stars)}, robert atkinson"),
        ("14", f"their {W(round(S.climb, -1).__int__())} metres of everest"),
        ("14", f"roughly one in {million} million"),
        ("14", f"about {W(round(S.burn, -2).__int__())} million tonnes"),
        ("15", f"in {'twenty ' + W(G.real_test - 2000)}, physicists"),
        ("16", f"about {W(round(S.light_minutes))} minutes"),
    ]


def claims() -> list[tuple[bool, str]]:
    import numpy as np

    S, G, x = pm.SUN, pm.HISTORY, np.linspace(0, 1, 201)
    tries = pm.WALL.tries(5)
    return [
        (S.typical < S.barrier / 100, "the Sun isn't nearly hot enough (01)"),
        (S.log_over + S.log_protons < 0, "not one proton in the Sun goes over the top (03)"),
        (G.eddington == G.first_paper[0], "the answer arrived in the same year (03)"),
        (pm.ATOM.lifetime < 0.1, "gone before you could blink (04)"),
        (max(pm.ring_gap(3), pm.ring_gap(4)) < 1e-9 < pm.ring_gap(3.5), "three and four fit, three and a half does not (04)"),
        (G.first_paper[:2] == (1926, 1) and G.last_paper[:2] == (1926, 6), "January, then June (05)"),
        (np.abs(pm.rope(x, 0.25).real).max() < 1e-9 < np.abs(pm.rope(x, 0.25)).max(), "the shadow goes flat, the rope does not (07)"),
        (13 <= G.last_paper[2] - G.lorentz_letter[2] <= 16, "about two weeks (08)"),
        (pm.HYDROGEN.bending(0.5) > pm.HYDROGEN.bending(1.0), "a smaller wave bends more (09)"),
        (pm.HYDROGEN.squeezed(0.5) > pm.HYDROGEN.squeezed(1.0) < pm.HYDROGEN.squeezed(2.0), "a size where it balances (09)"),
        (640 < pm.HYDROGEN.line(3, 2) < 700, "hydrogen's line is red (09)"),
        (pm.FREE.one_second > 1000, "more than a thousand kilometres (10)"),
        (G.italy < G.japan, "Italy, and later Japan (11)"),
        (abs(sum(abs(pm.rope(x, 0.3)) ** 2) - sum(abs(pm.rope(x, 0.0)) ** 2)) < 1e-9, "a turning wave keeps its total (12)"),
        (pm.WALL.energy < pm.WALL.wall, "less energy than it needs (13)"),
        (tries == [False, False, False, False, True], "back four times, then through (13)"),
        (pm.THICK_WALL.passed() < 0.01 * pm.WALL.passed(), "a thicker wall: the chance all but disappears (13)"),
        (G.flash_wall_nm < 10, "a memory chip's wall (13)"),
        (S.core_power / 1000 < S.body_power / S.body_volume / 1000, "litre for litre, less heat than a body (14)"),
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
    print(f"wave_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
