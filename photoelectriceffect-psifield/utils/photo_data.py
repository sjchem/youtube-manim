"""A check on every number the narrator says, and every claim the film makes.

Nothing in this module imports Manim. ``python -m utils.photo_data``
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


# ---------------------------------------------------------------------------
# What each scene says
# ---------------------------------------------------------------------------

def spoken_numbers() -> list[tuple[str, str]]:
    W, Y, G = integer_words, year_words, pm.HISTORY
    beams = W(round(pm.CLOCK.beams * 1e9))
    assert abs(pm.WAIT.years - 0.5) < 0.06 and pm.HILLS.waves[-1] == pm.VIOLET.nm
    return [
        ("01", f"january, {Y(G.surveyor)}"),
        ("04", f"in {Y(G.hertz)}, heinrich hertz"),
        ("04", f"he died at {W(G.age(G.hertz_born, G.hertz_died))}"),
        ("05", "a hundred times fainter than a full moon"),
        ("05", "about half a year"),
        ("06", f"in {Y(G.lenard)}, philipp lenard"),
        ("08", f"in {Y(G.beams)}, ernest lawrence"),
        ("08", "we start at half a year"),
        ("08", f"at {beams} billionths of a second"),
        ("08", "more than a million billion times too early"),
        ("09", f"in {Y(G.einstein)}"),
        ("09", f"he was {W(G.age(G.einstein_born, G.einstein_paper))} years old"),
        ("11", "about half a percent"),
        ("13", f"in {Y(G.einstein_prize)}, einstein"),
        ("13", f"in {Y(G.memoir)}, at {W(G.memoir - G.millikan_born)}, millikan"),
        ("14", f"came in {Y(G.splitter)}"),
        ("15", f"in {'twenty ' + W(G.lab_dust - 2000)}, a team"),
        ("16", f"in {'twenty ' + W(G.tungsten - 2000)}, physicists"),
        ("16", f"about {W(round(pm.CLOCK.atto * 1e18))} attoseconds"),
        ("16", "it just doesn't take half a year"),
    ]


def claims() -> list[tuple[bool, str]]:
    E, T, F, M, R, G = pm.Escape, pm.TUBE, pm.FIELD, pm.MILLIKAN, pm.RAINBOW, pm.HISTORY
    return [
        (pm.WAIT.days > 60, "by the old laws it must wait for months (01)"),
        (pm.PLATINUM.phi > 2 * pm.CAESIUM.phi, "platinum's price is more than twice caesium's (03)"),
        (F.wave(0.4).max() == F.wave(0.4).min(), "a wave gives every atom the same share (05)"),
        (abs(len(E(400, 60).at(2.2)) / len(E(400, 30).at(2.2)) - 2) < 0.25, "more light, more electrons (06)"),
        (E(400, 60).k_max == E(400, 6).k_max, "the top speed ignores brightness (06)"),
        (not pm.frees(pm.RED.nm) and pm.frees(pm.VIOLET.nm), "red frees nothing, violet does (07)"),
        (0.2 < R.border < 0.6 and R.energy(1.0) > R.energy(0.7) > 0, "a sharp border; further past it, higher (07)"),
        (pm.CLOCK.beams < pm.ROAD.time(13), "the stopwatch lies past a millionth of a second (08)"),
        (pm.RED.photon < pm.VIOLET.photon, "a violet photon carries more (09)"),
        (pm.CAESIUM.phi == min(m.phi for m in pm.METALS), "caesium has the lowest price shown (03)"),
        (abs(M.slope(pm.CAESIUM) - pm.H_EV * 1e14) < 0.02 * pm.H_EV * 1e14, "the slope gives Planck's constant (11)"),
        (T.share(-T.v0) == 0, "the hill stops even the fastest electron (11)"),
        ((F.photon(400, 1) > 0).sum() == 1, "one photon, one electron (12)"),
        (pm.RED.photon < pm.CAESIUM.phi < pm.VIOLET.photon, "red falls short, violet pays (12)"),
        (G.millikan_prize == G.einstein_prize + 1, "Millikan's prize came a year later (13)"),
        (sum(pm.SPLITTER.through) not in (0, pm.SPLITTER.count), "some photons pass, some reflect (14)"),
        (2 < pm.JUMP.top_cm < 10, "several centimetres (15)"),
        (pm.CLOCK.atto < pm.CLOCK.beams, "the last clock is the shortest (16)"),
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
