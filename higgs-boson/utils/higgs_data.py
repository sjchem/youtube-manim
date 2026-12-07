"""A check on every number the narrator says, and every claim the film makes.

Nothing in this module imports Manim. ``python -m utils.higgs_data`` recomputes
each quoted number from ``utils.physics_models``, converts it to the words the
narrator speaks, and confirms the phrase still appears in that sequence of
``narration.py``. On-screen strings go through the same ``fixed`` /
``sci_tex`` helpers, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

from math import floor, log10

import numpy as np

from utils import physics_models as pm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDINALS = {1: "first", 2: "second", 3: "third", 5: "fifth", 8: "eighth", 9: "ninth", 12: "twelfth",
             29: "twenty-ninth", 21: "twenty-first", 22: "twenty-second", 23: "twenty-third"}


def integer_words(n: int) -> str:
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
        return f"{_ONES[hundreds]} hundred" + (f" {integer_words(rest)}" if rest else "")
    if n < 1_000_000:
        thousands, rest = divmod(n, 1000)
        return f"{integer_words(thousands)} thousand" + (f" {integer_words(rest)}" if rest else "")
    millions, rest = divmod(n, 1_000_000)
    return f"{integer_words(millions)} million" + (f" {integer_words(rest)}" if rest else "")


def ordinal_words(n: int) -> str:
    """14 -> 'fourteenth', 10 -> 'tenth', 12 -> 'twelfth'."""
    if n in _ORDINALS:
        return _ORDINALS[n]
    word = integer_words(n)
    if word.endswith("y"):
        return word[:-1] + "ieth"
    return word + "th"


def year_words(year: int) -> str:
    """1687 -> 'sixteen eighty-seven'; 1905 -> 'nineteen oh five'; 2008 -> 'two thousand eight';
    2015 -> 'twenty fifteen'."""
    century, rest = divmod(year, 100)
    if 2000 <= year < 2010:
        return "two thousand" + (f" {integer_words(rest)}" if rest else "")
    if rest == 0:
        return f"{integer_words(century)} hundred"
    if rest < 10:
        return f"{integer_words(century)} oh {integer_words(rest)}"
    return f"{integer_words(century)} {integer_words(rest)}"


def date_words(date: tuple[str, int, int]) -> str:
    month, day, year = date
    return f"{month} {ordinal_words(day)}, {year_words(year)}"


def fixed(value: float, decimals: int) -> str:
    out = f"{value:.{decimals}f}"
    return "0" + out[2:] if out.startswith("-0") and float(out) == 0 else out


def spoken(text: str) -> str:
    """'0.073' -> 'zero point zero seven three'."""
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


def mantissa_exponent(value: float, digits: int) -> tuple[str, int]:
    exponent = floor(log10(abs(value)))
    mantissa = value / 10 ** exponent
    text = fixed(mantissa, digits)
    if float(text) >= 10:          # 9.99 -> 10.0 rounding
        exponent += 1
        text = fixed(value / 10 ** exponent, digits)
    return text, exponent


def sci_words(value: float, digits: int) -> str:
    """1.616e-35 with 1 digit -> 'one point six times ten to the minus thirty-five'."""
    text, exponent = mantissa_exponent(value, digits)
    return f"{spoken(text)} times ten to the {integer_words(exponent)}"


def sci_tex(value: float, digits: int) -> str:
    """The on-screen twin of ``sci_words``: '1.6\\times10^{-35}'."""
    text, exponent = mantissa_exponent(value, digits)
    return rf"{text}\times10^{{{exponent}}}"


def power_words(value: float) -> str:
    """Nearest power of ten: 2.1e67 -> 'ten to the sixty-seven'."""
    return f"ten to the {integer_words(round(log10(value)))}"


def power_tex(value: float) -> str:
    return rf"10^{{{round(log10(value))}}}"


# ---------------------------------------------------------------------------
# Spoken numbers: (sequence, phrase computed from the model)
# ---------------------------------------------------------------------------

H = pm.HISTORY
M = pm.MASS_MEV


def nearest(value: float, step: float) -> float:
    return step * round(value / step)


def gev(name: str) -> float:
    return M[name] / 1000


def age_on(born: tuple[int, int, int], on: tuple[int, int, int]) -> int:
    years = on[0] - born[0]
    return years - (1 if (on[1], on[2]) < (born[1], born[2]) else 0)


HIGGS_BORN = (1929, 5, 29)
ANNOUNCED = (2012, 7, 4)
BROUT_DIED = 2011
EINSTEIN_EMC2 = 1905
LHC_DIPOLES = 1232


def announcement_words() -> str:
    month, day, year = H["announcement"]
    return f"fourth of {month}, {year_words(year)}" if day == 4 else "?"


def spoken_numbers() -> list[tuple[str, str]]:
    higgs = integer_words(round(gev("higgs")))
    return [
        ("01", f"in {year_words(H['announcement'][2])}"),
        ("02", announcement_words()),
        ("02", f"{integer_words(round(pm.LHC_CIRCUMFERENCE_M / 1000))} kilometres around"),
        ("02", f"about {higgs} G e V"),
        ("02", f"about {integer_words(nearest(pm.higgs_in_proton_masses(), 10))} times the mass of a proton"),
        ("03", f"{integer_words(age_on(HIGGS_BORN, ANNOUNCED))}-year-old"),
        ("03", f"in {year_words(H['papers'])}"),
        ("03", f"waited {integer_words(pm.years_waited())} years"),
        ("03", f"in {year_words(H['nobel'])}"),
        ("03", f"died in {year_words(BROUT_DIED)}"),
        ("03", f"in {year_words(H['lederman_book'])}"),
        ("03", f"nearly {integer_words(nearest(pm.years_waited(), 10))} years"),
        ("04", "about one sixth" if round(1 / pm.moon_weight_fraction()) == 6 else "?"),
        ("05", f"in {year_words(EINSTEIN_EMC2)}"),
        ("07", f"about {say(round(gev('W'), 1), 1)} G e V"),
        ("07", f"about {say(round(gev('Z'), 1), 1)}"),
        ("07", "about a thousandth of the width of a proton"
         if round(log10(pm.weak_range_in_protons())) == -3 else "?"),
        ("10", f"about {integer_words(round(pm.vev_gev()))} G e V"),
        ("13", "about half an M e V" if round(2 * M["electron"]) == 1 else "?"),
        ("13", f"about {integer_words(nearest(M['muon'] / M['electron'], 100))} times more"),
        ("13", f"more than {integer_words(1000 * floor(M['tau'] / M['electron'] / 1000))} times the electron"),
        ("13", f"about {integer_words(round(gev('top')))} G e V"),
        ("13", f"more than {integer_words(100_000 * floor(pm.top_to_electron() / 100_000))} times heavier"),
        ("17", f"about {integer_words(round(pm.vev_gev()))} G e V"),
        ("19", "a hundred-billionth of a second" if round(log10(pm.crossover_time_s())) == -11 else "?"),
        ("19", f"about {integer_words(round(pm.crossover_kelvin() / 1e15))} million billion degrees"),
        ("21", f"about {higgs} G e V"),
        ("22", "less than a thousandth of a billionth of a billionth of a second"
         if pm.higgs_lifetime_s() < 1e-21 else "?"),
        ("23", f"{say(pm.MAGNET_K, 1)} degrees above absolute zero"),
        ("23", f"more than a {integer_words(1000)} superconducting magnets".replace("a one thousand", "a thousand")
         if LHC_DIPOLES > 1000 else "?"),
        ("23", f"about {integer_words(round(pm.speed_shortfall_m_s()))} metres per second slower than light"),
        ("23", f"more than {integer_words(1000 * floor(pm.laps_per_second() / 1000))} times every second"),
        ("24", f"one collision in {integer_words(round(pm.collisions_per_higgs() / 1e9))} billion"),
        ("25", f"about {integer_words(round(1000 * pm.BR_GAMMA_GAMMA))} of every thousand"),
        ("25", f"about one Higgs in {integer_words(nearest(1 / pm.four_lepton_fraction(), 1000))}"),
        ("26", f"about {higgs} G e V"),
        ("27", "three and a half million" if round(pm.one_in(5) / 1e5) == 35 else "?"),
        ("27", announcement_words()),
        ("28", f"{integer_words(pm.BODY_KG)} kilograms"),
        ("28", f"about {integer_words(nearest(1000 * pm.body_electron_kg(), 10))} grams"),
        ("29", f"about {say(round(M['up'], 1), 1)} M e V"),
        ("29", f"about {say(round(M['down'], 1), 1)}"),
        ("29", f"about {integer_words(round(pm.quark_sum_mev()))} M e V"),
        ("29", f"about {integer_words(floor(M['proton']))} M e V"),
        ("29", f"about {integer_words(round(100 * pm.proton_quark_fraction()))} percent"),
        ("29", f"other {integer_words(100 - round(100 * pm.proton_quark_fraction()))} percent"),
        ("30", f"{integer_words(pm.BODY_KG)}-kilogram"),
        ("30", "less than a kilogram" if pm.body_higgs_rest_mass_kg() < 1 else "?"),
        ("30", f"about {integer_words(round(100 - 100 * pm.body_higgs_rest_mass_kg() / pm.BODY_KG))} percent of you"),
        ("31", f"{integer_words(round(1 / pm.LIGHTER_ELECTRON))} times lighter, and every atom grows "
               f"{integer_words(round(pm.bohr_radius_scale(pm.LIGHTER_ELECTRON)))} times wider"),
        ("33", "hundreds of thousands of times" if 1e5 < pm.top_to_electron() < 1e6 else "?"),
        ("33", "at least a million times less" if pm.neutrino_lightness() > 1e6 else "?"),
        ("34", "one hundred thousand trillion times larger" if pm.hierarchy_orders() == 17 else "?"),
        ("34", f"at {higgs} G e V"),
        ("35", f"{say(pm.AGE_UNIVERSE_GYR, 1)} billion years"),
        ("36", f"around {year_words(H['hl_lhc'])}"),
        ("36", "more than three times longer" if 3 < pm.fcc_over_lhc() < 4 else "?"),
        ("37", f"in {year_words(H['announcement'][2])}"),
    ]


def iron_atom_gev() -> float:
    return 55.934_936 * pm.U_MEV / 1000


def claims() -> list[tuple[bool, str]]:
    return [
        (M["photon"] == 0 and M["gluon"] == 0, "photon and gluon are massless (05, 12, 13, 20)"),
        (gev("W") > iron_atom_gev() and gev("Z") > iron_atom_gev(), "W and Z outweigh an iron atom (07)"),
        (abs(gev("W") - 80.4) < 0.05 and abs(gev("Z") - 91.2) < 0.05, "W 80.4, Z 91.2 GeV as in the brief (07)"),
        (pm.HIGGS_SPIN == 0 and pm.HIGGS_CHARGE == 0, "Higgs: spin 0, charge 0 (22)"),
        (2 < pm.higgs_light_distance_fm() / pm.nucleus_diameter_fm(238) < 5,
         "light crosses only a few nuclei in a Higgs lifetime (22)"),
        (pm.MAGNET_K < pm.CMB_K, "LHC magnets are colder than outer space (23)"),
        (LHC_DIPOLES > 1000, "more than a thousand superconducting dipoles (23)"),
        (1e8 < pm.collisions_per_second_2012() < 1e9, "hundreds of millions of collisions per second in 2012 (24)"),
        (0.9 < gev("top") / pm.gold_atom_gev() < 1, "the top quark is almost as heavy as a gold atom (13)"),
        (pm.mass_from_yukawa(pm.yukawa("top")) > 170, "m = y v / sqrt 2 gives the top mass (13)"),
        (all(M[a] < M[b] for a, b in zip(pm.LADDER, pm.LADDER[1:])), "the ladder climbs in order (13)"),
        (abs(pm.invariant_mass(60.0, pm.partner_energy(60.0, 2.4), 2.4) - gev("higgs")) < 1e-9,
         "two photons rebuild the Higgs mass (26)"),
        (abs(pm.significance(1.0) - 5) < 1e-12 and pm.significance(0.25) == 2.5, "significance grows as sqrt(data) (26)"),
        (pm.body_electron_kg() < pm.body_higgs_rest_mass_kg() < 1, "electrons + quarks < 1 kg of 70 kg (30)"),
        (pm.vacuum_value(1.5) < 0.05 < 0.95 < pm.vacuum_value(0.2), "the field is ~0 hot and ~v cold (19, 20)"),
        (pm.years_waited() == 48 and nearest(pm.years_waited(), 10) == 50, "48 years: 'nearly fifty' (03)"),
        (age_on(HIGGS_BORN, ANNOUNCED) == 83 and pm.higgs_age_at_death() == 94, "Higgs' ages (03)"),
        (round(log10(pm.weak_range_in_protons())) == -3, "weak range ~ a thousandth of a proton (07)"),
        (abs(pm.hat(1.0)) < 1e-12 and pm.hat(0.0) > 0, "the hat's valley is away from zero (17, 18)"),
    ]


def main() -> int:
    from narration import SEGMENT_SCRIPT as SCRIPT

    def norm(s: str) -> str:
        return " ".join(s.lower().replace("’", "'").split())

    failed = False
    numbers = spoken_numbers()
    for key, phrase in numbers:
        text = norm(" ".join(line for _, line in SCRIPT[key]))
        if norm(phrase) not in text:
            print(f"sequence {key}: narration should say «{phrase}»")
            failed = True
    for ok, label in claims():
        if not ok:
            print(f"claim failed: {label}")
            failed = True
    if failed:
        return 1
    print(f"Spoken numbers check passed: {len(numbers)} numbers and {len(claims())} claims agree with the model.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
