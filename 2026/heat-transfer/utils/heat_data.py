"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.heat_data``
recomputes each quoted number from ``utils.heat_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed``
helper, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

import math

from fractions import Fraction

from utils import heat_models as hm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDINAL = {2: "half", 3: "third", 4: "quarter", 5: "fifth", 6: "sixth", 10: "tenth", 100: "hundredth",
            1000: "thousandth"}


def integer_words(n: int | float) -> str:
    if abs(n - round(n)) > 1e-9:
        raise ValueError(f"{n} is not a whole number")
    n = int(round(n))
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
    """1883 → 'eighteen eighty-three'."""
    high, low = divmod(year, 100)
    return f"{integer_words(high)} hundred" if low == 0 else f"{integer_words(high)} {integer_words(low)}"


def fixed(value: float, decimals: int = 0) -> str:
    """On-screen number with exactly the digits the narrator says."""
    out = f"{value:.{decimals}f}"
    return "0" + out[2:] if out.startswith("-0") and float(out) == 0 else out


def grouped(value: float) -> str:
    """Whole number with a thin space between thousands: 100 000."""
    return f"{int(round(value)):,}".replace(",", r"\,")


def spoken(text: str) -> str:
    """'0.4' -> 'zero point four'."""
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


def fraction_words(f: Fraction, article: bool = False) -> str:
    """Fraction(1, 5) -> 'one fifth' (or 'a fifth'); Fraction(2, 100) -> 'two hundredths'."""
    if f.denominator == 1:
        return integer_words(f.numerator)
    name = _ORDINAL[f.denominator]
    if abs(f.numerator) > 1:
        name += "s"
        return f"{integer_words(f.numerator)} {name}"
    return f"{'a' if article else 'one'} {name}"


def hundredths(value: float) -> str:
    n = value * 100
    if abs(n - round(n)) > 1e-9:
        raise ValueError(f"{value} is not a whole number of hundredths")
    return f"{integer_words(n)} hundredth" + ("s" if round(n) != 1 else "")


def thousandths(value: float) -> str:
    n = value * 1000
    if abs(n - round(n)) > 1e-9:
        raise ValueError(f"{value} is not a whole number of thousandths")
    return f"{integer_words(n)} thousandth" + ("s" if round(n) != 1 else "")


# ---------------------------------------------------------------------------
# Every spoken number, built from the model
# ---------------------------------------------------------------------------


def about(value: float) -> str:
    return integer_words(round(value))


def spoken_numbers() -> list[tuple[str, str]]:
    M, C, F, E = hm.MYSTERY, hm.CLEAN, hm.FOULED, hm.EXCHANGER
    T, S, Sl, Co, N, Tr = hm.TEA, hm.SPOONS, hm.SLAB, hm.COFFEE, hm.NUSSELT, hm.TRADE
    fixes = {name: wall.u for name, wall in hm.FIXES}
    out = [
        # 01 the hook
        ("01", f"{integer_words(M.loss_percent)} percent"),
        ("01", f"from {about(C.u)} to {about(F.u)} watts per square metre per kelvin"),
        ("01", f"just {integer_words(F.deposit * 1000)} millimetre thick"),
        # 03 tea and bath
        ("03", f"tea at {integer_words(T.cup_temp)} degrees, and a warm bath at {integer_words(T.bath_temp)}"),
        ("03", f"about {integer_words(T.ratio)} times more energy"),
        ("03", f"{integer_words(T.bath_mass / T.cup_mass)} times more water"),
        # 06 spoons
        ("06", f"after {integer_words(S.minutes)} minutes"),
        # 07 Fourier
        ("07", f"{integer_words(Sl.thickness * 1000)} millimetre thick, with {integer_words(Sl.delta_t)} degrees"),
        ("07", f"k equal to {integer_words(hm.STEEL.k)} watts per metre per kelvin"),
        ("07", f"{integer_words(Sl.steel_kw)} kilowatts through every square metre"),
        ("07", f"k of {say(hm.WOOD.k, 2)}"),
        ("07", f"just {integer_words(Sl.wood_w)} watts: a {integer_words(Sl.flux(hm.STEEL) / Sl.flux(hm.WOOD))} times less"
               .replace("a one hundred", "a hundred")),
        ("07", f"copper, at about {integer_words(hm.COPPER.k)}"),
        ("07", f"about {integer_words(round(hm.COPPER.k / hm.AIR.k, -3))} times lower"),
        # 08 diffusivity
        ("08", f"about {integer_words(round(S.alpha_ratio, -1))} times wood's"),
        # 09 coffee film
        ("09", f"from about {say(Co.film_still_mm, 1)} millimetres to about {say(Co.film_blow_mm, 2)}"),
        # 10 Newton's law of cooling
        ("10", f"h of about {integer_words(Co.h_still)} watts per square metre per kelvin"),
        ("10", f"with {integer_words(Co.delta_t)} degrees of difference, that is {integer_words(Co.still)} watts per square metre"),
        ("10", f"h rises to about {integer_words(Co.h_blow)}"),
        ("10", f"now drive {integer_words(Co.blow)} watts per square metre: {integer_words(Co.ratio)} times faster"),
        # 12 Prandtl
        ("12", f"in water, nu is about {integer_words(round(hm.WATER.prandtl))} times alpha"),
        ("12", f"near one {'hundredth' if hm.SODIUM_PR == 0.01 else '?'}"),
        ("12", f"in air, at about {say(round(hm.AIR.prandtl, 1), 1)}"),
        ("12", f"in water, at about {integer_words(round(hm.WATER.prandtl))}"),
        ("12", f"at about {integer_words(hm.OIL.prandtl // 100)} hundred"),
        # 13 Nusselt
        ("13", f"tube {say(N.diameter * 100, 1)} centimetres wide, with h of one thousand"),
        ("13", f"the nusselt number is {integer_words(N.nu)}"),
        ("13", f"just {say(N.film_mm, 1)} millimetres, one {_tens_ordinal(N.nu)} of the tube"),
        ("13", f"raises h about {say(round(Tr.h_gain, 1), 1)} times"),
        # 15 the clean wall
        ("15", f"h of one thousand, resists {integer_words(C.r('hot film') * 1000)} unit"),
        ("15", f"just {hundredths(round(C.r('steel wall') * 1000, 2))} of a unit"),
        ("15", f"about {say(round(C.total * 1000, 2), 2)} units"),
        ("15", f"about {about(C.u)} watts per square metre per kelvin"),
        # 16 the mystery solved
        ("16", f"only {say(hm.DEPOSIT.k, 1)}, {integer_words(M.deposit_vs_steel)} times lower"),
        ("16", f"{integer_words(F.r('deposit') * 1000)} whole units"),
        ("16", f"from about {integer_words(round(C.total * 1000))} units to about {integer_words(round(F.total * 1000))}"),
        ("16", f"u falls from {about(C.u)} to {about(F.u)}"),
        ("16", f"{integer_words(M.loss_percent)} percent of the heat flow"),
        ("16", f"takes {integer_words(round(100 * F.share('deposit')))} percent of the whole temperature drop"),
        # 17 the fixes
        ("17", f"more than {integer_words(int(hm.COPPER.k / hm.STEEL.k) // 5 * 5)} times better"),
        ("17", f"from {about(F.u)} to {about(fixes['copper wall'])}"),
        ("17", f"gives about {about(fixes['double the cold-side h'])}"),
        ("17", f"back to {about(fixes['clean the deposit'])}"),
        # 18 the exchanger
        ("18", f"cools from {integer_words(E.hot_in).replace('one hundred', 'one hundred')} to {integer_words(E.hot_out)} degrees"),
        ("18", f"warms from {integer_words(E.cold_in)} to {integer_words(E.cold_out)}"),
        ("18", f"shrinks from {integer_words(E.dt_hot_end)} to {integer_words(E.dt_cold_end)}"),
        ("18", f"logarithmic mean is about {integer_words(round(E.lmtd))}"),
        ("18", f"{integer_words(E.area)} square metres of clean area"),
        ("18", f"about {say(round(M.area_factor, 1), 1)} times the area"),
        # 19 the trade
        ("19", f"raises h about {say(round(Tr.h_gain, 1), 1)} times"),
        ("19", f"pressure drop about {say(round(Tr.dp_gain, 1), 1)} times"),
        ("19", f"pumping power about {say(round(Tr.power_gain, 1), 1)} times"),
        # 20 recap
        ("20", f"one millimetre of deposit"),
    ]
    return out


def _tens_ordinal(n: float) -> str:
    words = {10: "tenth", 20: "twentieth", 30: "thirtieth", 40: "fortieth", 50: "fiftieth"}
    return words[int(round(n))]


def claims() -> list[tuple[bool, str]]:
    M, C, F, E = hm.MYSTERY, hm.CLEAN, hm.FOULED, hm.EXCHANGER
    run = hm.GAS.run()
    fixes = {name: wall.u for name, wall in hm.FIXES}
    B = hm.BLASIUS
    return [
        (hm.TEA.bath_energy > hm.TEA.cup_energy and hm.TEA.flows_from == "cup",
         "the bath holds more energy, yet heat flows from the cup (scene 03)"),
        (float(run["right"].mean()) > float(run["left"].mean()), "hot-to-cold crossers carry more energy (scene 04)"),
        (abs(len(run["right"]) - len(run["left"])) <= 0.06 * (len(run["right"]) + len(run["left"])),
         "almost as many molecules cross each way (scene 04)"),
        (hm.SPOONS.handle_temp(hm.STEEL) > 40 > hm.SPOONS.handle_temp(hm.WOOD), "the steel handle burns, the wood does not (scene 06)"),
        (hm.SLAB.gradient < 0 < hm.SLAB.flux(hm.STEEL), "the minus sign sends heat downhill (scene 07)"),
        (hm.LADDER[0] is hm.COPPER and hm.LADDER[-1] is hm.AIR, "copper tops the ladder and still air ends it (scene 07)"),
        (hm.STEEL.alpha > hm.WOOD.alpha, "warmth spreads faster in steel (scene 08)"),
        (hm.COFFEE.film_blow_mm < hm.COFFEE.film_still_mm, "blowing thins the film (scene 09)"),
        (abs(hm.COFFEE.ratio - hm.COFFEE.h_blow / hm.COFFEE.h_still) < 1e-12, "same ΔT: flux scales with h (scene 10)"),
        (0.8 < B.thickness_ratio(hm.AIR.prandtl) < 1.25, "in air the two layers are almost the same (scene 11)"),
        (2.5 < hm.RACE.water < 3, "momentum reaches more than two and a half times deeper in water (scene 12)"),
        (B.thickness_ratio(hm.SODIUM_PR) > 3, "a liquid metal's thermal layer is far thicker (scene 12)"),
        (0.45 < B.thickness_ratio(hm.WATER.prandtl) < 0.55, "water's thermal layer is about half as thick (scene 12)"),
        (B.thickness_ratio(hm.OIL.prandtl) < 0.1, "the oil's thermal layer is less than a tenth (scene 12)"),
        (abs(hm.NUSSELT.diameter / (hm.NUSSELT.film_mm / 1000) - hm.NUSSELT.nu) < 1e-9, "Nu = D / film (scene 13)"),
        (C.share("hot film") + C.share("cold film") > 0.95, "almost all the clean drop is in the films (scene 15)"),
        (F.r("deposit") > C.total, "one millimetre outweighs the metal and both films (scene 16)"),
        (fixes["clean the deposit"] > fixes["double the cold-side h"] > fixes["copper wall"], "cleaning wins (scene 17)"),
        (hm.COPPER.k / hm.STEEL.k > 25, "copper conducts more than 25× better than steel (scene 17)"),
        (900 < E.duty_clean_kw < 1000, "nearly a megawatt (scene 18)"),
        (E.dt_cold_end < E.lmtd < E.dt_hot_end, "the log mean lies between the end gaps (scene 18)"),
        (hm.TRADE.dp_gain > hm.TRADE.h_gain, "pressure drop rises faster than h (scene 19)"),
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
    print(f"heat_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
