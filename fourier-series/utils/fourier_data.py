"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.fourier_data``
recomputes each quoted number from ``utils.fourier_models``, turns it into the
words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed``
helper, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

import math
from fractions import Fraction

from utils import fourier_models as fm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDINAL = {2: "half", 3: "third", 4: "quarter", 5: "fifth", 6: "sixth", 7: "seventh", 9: "ninth",
            10: "tenth", 16: "sixteenth", 64: "sixty-fourth"}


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


# ---------------------------------------------------------------------------
# What each scene says
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str]]:
    C, Sh, T, F, A, S, D, H, P, K = (fm.CHORD, fm.SHADOW, fm.TIMBRE, fm.FAN, fm.ARROW, fm.SQUARE, fm.DRAWING,
                                     fm.HEAT, fm.PICTURE, fm.PACKET)
    n1, n3, n5 = C.harmonics
    a3, a5 = C.sizes[1], C.sizes[2]
    out = [
        # 01 the three tones
        ("01", f"hums {integer_words(int(C.f0))} times a second"),
        ("01", f"second is {integer_words(n3 // n1)} times as fast"),
        ("01", f"the third, {integer_words(n5 // n1)} times as fast"),
        ("01", f"three simple sounds"),
        # 02 Fourier's year
        ("02", f"in {year_words(1807)}"),
        # 03 the London Eye and the phase knob
        ("03", f"{integer_words(Sh.eye_radius_m)} metres in radius"),
        ("03", f"once in about {integer_words(Sh.eye_turn_min)} minutes"),
        ("03", f"a {_ORDINAL[round(1 / Sh.quarter_turn_fraction)]} turn head start"),
        # 04 the chain and the timbres
        ("04", f"the first turns {times_word(n1)}"),
        ("04", f"second turns {times_word(n3)}, and is {a_fraction(a3)} as long"),
        ("04", f"third turns {times_word(n5)}, and is {a_fraction(a5)} as long"),
        ("04", f"repeat {integer_words(int(T.f0))} times a second"),
        # 05 the fan
        ("05", f"turns {integer_words(int(F.turns_per_s))} times a second"),
        ("05", f"flashes {integer_words(int(F.flashes_matched))} times a second"),
        ("05", f"{integer_words(int(F.flashes_slow))} and a half times a second"),
        ("05", f"{'half' if abs(F.creep(F.flashes_slow) - 0.5) < 1e-9 else '?'} a turn each second"),
        # 06 the dial
        ("06", f"camera to {integer_words(C.locks[0])} turn per cycle"),
        ("06", f"dial to {integer_words(C.locks[1])}"),
        ("06", f"turns {times_word(C.locks[1])} per cycle"),
        ("06", f"at {integer_words(C.locks[2])}, the gold clock"),
        ("06", f"at {integer_words(C.locks[3])}, the coral one"),
        # 07 snapshots and the survivor
        ("07", f"lock the camera at {integer_words(n3)}"),
        ("07", f"at {integer_words(C.samples)} evenly spaced moments"),
        ("07", f"size {fraction_words(frac(C.lock(n3).real))}, starting angle zero"),
        ("07", f"camera at {integer_words(C.locks[1])}, the average lands on the centre"),
        # 08 the arrow and the averages
        ("08", f"{integer_words(A.across)} across and {integer_words(A.up)} up"),
        ("08", f"you get {integer_words(round(A.project((1, 0))))}"),
        ("08", f"its average is positive: {fraction_words(frac(fm.product_average(3, 3)))}"),
        ("08", f"it is {fraction_words(frac(C.project(3)))}, half of the hidden size, {fraction_words(a3)}"),
        ("08", f"a {integer_words(1)}-times wave against a {integer_words(3)}-times wave"),
        ("08", f"against a {integer_words(2)}-times wave, the average is zero"),
        # 09 the machine's readings b1 … b5
        ("09", "reads " + ", ".join(fraction_words(frac(C.b(m))) if abs(C.b(m)) > 1e-9 else "zero"
                                     for m in range(1, 6))),
        # 10 the square wave
        ("10", f"with {integer_words(S.cases[1])} waves, the tops flatten"),
        ("10", f"with {integer_words(S.cases[2])}, the sides get steep"),
        ("10", f"with {integer_words(S.cases[3])}, it is almost a perfect square"),
        ("10", "sits at pi over four"),
        ("10", "closes in on pi over four"),
        ("10", "one, minus a third, plus a fifth, minus a seventh"),
        # 11 Gibbs
        ("11", f"{integer_words(S.gibbs_cases[0])} waves: the overshoot is about "
               f"{percent(S.overshoot_percent(S.gibbs_cases[0]))} of the jump"),
        ("11", f"{integer_words(S.gibbs_cases[1])} waves: still about {percent(S.overshoot_percent(S.gibbs_cases[1]))}"),
        ("11", f"{integer_words(S.gibbs_cases[2])} waves: narrower again, and still about "
               f"{percent(S.overshoot_percent(S.gibbs_cases[2]))}"),
        # 12 the drawing stages
        ("12", f"{integer_words(D.stages[0])} clock draws a circle"),
        ("12", f"{integer_words(D.stages[1])} clocks, a lumpy blob"),
        ("12", f"{integer_words(D.stages[2])} clocks, and the notes appear"),
        ("12", f"{integer_words(D.stages[3])} clocks, and even the sharp corners"),
        # 13 compression
        ("13", f"out of {integer_words(D.total_clocks)} clocks"),
        ("13", f"the biggest {integer_words(D.keep_count)} already carry "
               f"{percent(int(100 * D.keep_fraction))} of the motion"),
        # 14 heat
        ("14", f"one half at {integer_words(H.hot)} degrees"),
        ("14", f"the other half at {integer_words(H.cold)}"),
        ("14", f"fades {integer_words(H.fade_rate(3))} times faster"),
        ("14", f"{integer_words(H.fade_rate(5))} times faster"),
        ("14", f"flattens to {integer_words(int(H.mean))} degrees"),
        # 15 pictures and packets
        ("15", f"keep a {_ORDINAL[int(1 / P.fraction(P.keeps[0]))]} of the wave ingredients"),
        ("15", f"keep one in {integer_words(int(1 / P.fraction(P.keeps[1])))}"),
        ("15", f"keep one in {integer_words(int(1 / P.fraction(P.keeps[2])))}"),
        ("15", f"{integer_words(P.tile)} by {integer_words(P.tile)} tiles"),
        ("15", f"add {integer_words(K.cases[1])} nearby waves"),
        ("15", f"add {integer_words(K.cases[2])}, and they cancel"),
        # 16 the revelation
        ("16", f"three times, size {fraction_words(frac(C.b(3)))}"),
        ("16", f"five times, size {fraction_words(frac(C.b(5)))}"),
        ("16", f"one times, size {fraction_words(frac(C.b(1)))}"),
    ]
    return out


def claims() -> list[tuple[bool, str]]:
    C, F, S, D, H, P, K = fm.CHORD, fm.FAN, fm.SQUARE, fm.DRAWING, fm.HEAT, fm.PICTURE, fm.PACKET
    return [
        (all(abs(C.lock(m) - C.size_of(m)) < 1e-12 for m in C.locks), "lock + average returns each hidden size (06–07)"),
        (abs(C.lock(2)) < 1e-12, "no 2× clock: the average at two is the centre (06–07)"),
        (all(abs(C.spinner_average(n, 3)) < 1e-12 for n in (1, 5)), "spinning clocks average to zero (07)"),
        (abs(fm.product_average(1, 3)) < 1e-9, "1× and 3× waves are perpendicular (08)"),
        (abs(F.creep(F.flashes_matched)) < 1e-12 and F.creep(F.flashes_slow) > 0,
         "matched strobe freezes; slower strobe creeps forward (05)"),
        (abs(S.at_jump(S.cases[-1])) < 1e-12, "the series lands on the midpoint at the jump (10)"),
        (abs(S.at_middle(100000) - math.pi / 4) < 1e-4, "1 − 1/3 + 1/5 − … = π/4 (10)"),
        (all(S.overshoot_percent(N) == 9 for N in S.gibbs_cases), "the overshoot stays about 9 % (11)"),
        (S.peak_time(S.gibbs_cases[0]) > S.peak_time(S.gibbs_cases[1]) > S.peak_time(S.gibbs_cases[2]),
         "the ripple gets narrower (11)"),
        (all(D.error(a) > D.error(b) for a, b in zip(D.stages, D.stages[1:])), "more clocks draw closer (12)"),
        (D.energy_share(D.keep_count) >= D.keep_fraction, "the biggest few clocks carry almost all of it (13)"),
        (H.fade_rate(3) == 9 and H.fade_rate(5) == 25, "fast harmonics fade fastest (14)"),
        (P.star_brightness(P.keeps[1]) < P.star_brightness(P.keeps[0]) < P.star_brightness(64),
         "the stars fade first as fine waves go (15)"),
        (P.planet_match(P.keeps[-1]) > 0.6, "the planet's broad shape survives (15)"),
        (K.width(K.cases[0]) > K.width(K.cases[1]) > K.width(K.cases[2]), "more waves, a tighter packet (15)"),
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
    print(f"fourier_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
