"""A check on every number the narrator says, and every claim the film makes.

Nothing in this module imports Manim. ``python -m utils.bh_data`` recomputes
each quoted number from ``utils.physics_models``, converts it to the words the
narrator speaks, and confirms the phrase still appears in that scene of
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
_ORDINALS = {1: "first", 2: "second", 3: "third", 5: "fifth", 8: "eighth", 9: "ninth", 12: "twelfth"}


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
    thousands, rest = divmod(n, 1000)
    return f"{integer_words(thousands)} thousand" + (f" {integer_words(rest)}" if rest else "")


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
# Spoken numbers: (scene, phrase computed from the model)
# ---------------------------------------------------------------------------

H = pm.HISTORY
RS = pm.rs_table()
TH = {k: pm.hawking_temperature(m) for k, m in pm.HAWKING_TABLE.items()}


def percent(x: float) -> str:
    return integer_words(round(100 * pm.clock_rate(x)))


def spoken_numbers() -> list[tuple[str, str]]:
    sgr = pm.SGR_A_MSUN * pm.M_SUN
    return [
        ("02", f"about {integer_words(pm.SGR_A_MSUN / 1e6)} million times the mass of the Sun"),
        ("03", f"in {year_words(H['newton'])}"),
        ("03", f"about {integer_words(round(pm.AU / 1e9, -1))} million kilometers"),
        ("03", f"in {year_words(H['neptune'])}"),
        ("05", f"in {year_words(H['einstein_gr'])}"),
        ("05", f"in {year_words(H['eclipse'])}"),
        ("07", f"about {integer_words(round(pm.escape_velocity(pm.M_EARTH, pm.R_EARTH) / 1e3))} kilometers per second"),
        ("07", f"about {integer_words(round(pm.escape_velocity(pm.M_SUN, pm.R_SUN) / 1e3))}"),
        ("07", f"in {year_words(H['michell'])}"),
        ("07", f"in {year_words(H['laplace'])}"),
        ("08", f"in {year_words(H['schwarzschild'])}"),
        ("08", f"in {year_words(H['oppenheimer_snyder'])}"),
        ("08", f"in {year_words(H['kerr'])}"),
        ("08", f"in {year_words(H['penrose'])}"),
        ("08", f"in {year_words(H['wheeler'])}"),
        ("09", "about four and a half billion years" if abs(pm.SUN_AGE_GYR - 4.5) < 0.1 else "(Sun's age)"),
        ("11", f"around {integer_words(pm.TOV_RANGE_MSUN[0])} to {integer_words(pm.TOV_RANGE_MSUN[1])} solar masses"),
        ("13", f"about {integer_words(round(RS['sun'] / 1e3))} kilometers in radius"),
        ("13", f"about {integer_words(round(RS['earth'] * 1e3))} millimeters"),
        ("13", f"about {integer_words(round(RS['sgr_a'] / 1e9))} million kilometers"),
        ("13", f"about {integer_words(int(RS['m87'] / 1e12))} billion kilometers"),
        ("16", f"at {integer_words(pm.DILATION_TABLE[0])} schwarzschild radii, the near clock runs at about "
               f"{percent(pm.DILATION_TABLE[0])} percent"),
        ("16", f"at {integer_words(pm.DILATION_TABLE[2])}, about {percent(pm.DILATION_TABLE[2])} percent"),
        ("16", f"at {say(pm.DILATION_TABLE[4], 2)}, under ten percent" if 100 * pm.clock_rate(pm.DILATION_TABLE[4]) < 10
         else "(under ten)"),
        ("16", f"hover at {say(pm.DILATION_TABLE[5], 4)} schwarzschild radii"),
        ("16", f"about {integer_words(round(1 / pm.clock_rate(pm.DILATION_TABLE[5]), -1))} seconds pass far away"),
        ("17", f"gain about {integer_words(round(pm.gps_gravity_gain_us_per_day()))} microseconds a day"),
        ("17", f"slows them by about {integer_words(round(pm.gps_speed_loss_us_per_day()))}"),
        ("18", f"across a {integer_words(pm.BODY_LENGTH)}-meter body"),
        ("18", f"a ten-solar-mass black hole, the stretch across a two-meter body is about "
               f"{integer_words(round(pm.horizon_tidal(10 * pm.M_SUN) / pm.G_EARTH / 1e6, -1))} million g"),
        ("18", "about a ten-thousandth of g" if round(log10(pm.horizon_tidal(sgr) / pm.G_EARTH)) == -4 else "(sgr tide)"),
        ("19", "about a minute inside sagittarius a star" if abs(pm.max_proper_time_inside(sgr) / 60 - 1) < 0.1
         else "(minute)"),
        ("19", "less than a thousandth of a second inside a ten-solar-mass" if pm.max_proper_time_inside(10 * pm.M_SUN) < 1e-3
         else "(thousandth)"),
        ("20", f"in {year_words(H['kerr'])}"),
        ("21", f"in {year_words(H['gravity_probe_b'])}"),
        ("21", f"in {year_words(H['penrose_process'])}"),
        ("21", f"about {integer_words(round(100 * pm.extractable_fraction(1.0)))} percent"),
        ("22", f"about every {integer_words(round(pm.S2_PERIOD_YR))} years"),
        ("22", f"about {integer_words(round(pm.s2_mass_msun() / 1e6))} million solar masses"),
        ("23", "one and a half times the schwarzschild radius" if pm.PHOTON_SPHERE == 1.5 else "(photon sphere)"),
        ("23", date_words(pm.LIGO_DATE)),
        ("23", f"about {integer_words(pm.gw150914_radiated_msun())} suns' worth"),
        ("23", "about two tenths of a second" if pm.GW150914["duration_s"] == 0.2 else "(duration)"),
        ("24", date_words(pm.EHT_M87_DATE)),
        ("24", f"about {integer_words(pm.M87_DISTANCE_LY / 1e6)} million light-years"),
        ("24", "six and a half billion times the mass" if pm.M87_MSUN == 6.5e9 else "(m87 mass)"),
        ("24", date_words(pm.EHT_SGRA_DATE)),
        ("24", f"about {integer_words(pm.SGR_A_DISTANCE_LY / 1e3)} thousand light-years"),
        ("26", f"in {year_words(H['hawking'])}"),
        ("26", f"about {integer_words(round(TH['sun'] * 1e9))} billionths of a kelvin"),
        ("26", f"at about {power_words(TH['sgr_a'])} kelvin"),
        ("26", f"{power_words(pm.HAWKING_TABLE['mountain'])} kilograms"),
        ("26", f"about {say(pm.CMB_K, 1)} kelvin"),
        ("28", "five thousand one hundred twenty pi g squared m cubed"),
        ("28", f"around {power_words(pm.evaporation_years(pm.M_SUN))} years"),
        ("28", f"about {say(pm.AGE_UNIVERSE_YR / 1e9, 1)} billion years old"),
        ("31", f"in {year_words(H['page'])}"),
        ("31", f"in {year_words(H['islands'])} and {year_words(H['islands_2'])}"),
        ("32", f"k equals {integer_words(round(pm.kretschmann(1.0, 0.5) / 0.25))} g squared m squared"),
        ("33", f"about {sci_words(pm.planck_length(), 1)} meters"),
        ("33", f"roughly {integer_words(round(pm.planck_orders_below_proton()))} orders of magnitude"),
    ]


# ---------------------------------------------------------------------------
# Claims the film makes in words or pictures
# ---------------------------------------------------------------------------


def claims() -> list[tuple[bool, str]]:
    sgr = pm.SGR_A_MSUN * pm.M_SUN
    sig = pm.infall(6.0, 12, 0.6)
    return [
        (pm.newton_force(1, 1, 2) / pm.newton_force(1, 1, 1) == 0.25, "double the distance, a quarter of the pull (03)"),
        (abs(pm.radius_for_escape_speed(pm.M_SUN, pm.C_LIGHT) - RS["sun"]) < 1e-6, "v_e = c reproduces r_s (13)"),
        (0.014 < RS["earth"] * 2 < 0.025, "Earth's r_s is marble-sized: 18 mm across (13)"),
        (RS["m87"] / pm.AU > pm.NEPTUNE_ORBIT_AU, "M87*'s r_s is wider than Neptune's orbit (13)"),
        (abs(pm.schwarzschild_radius(2 * pm.M_SUN) / RS["sun"] - 2) < 1e-12, "r_s ∝ M (13)"),
        (pm.TOV_RANGE_MSUN[0] > pm.CHANDRASEKHAR_MSUN, "TOV limit above the white-dwarf limit (11)"),
        (50 < pm.most_bound_mass_number() < 70, "binding energy per nucleon peaks in the iron group (10)"),
        (pm.BURN_TIMES_YR["H"] > 1e6 and pm.BURN_TIMES_YR["Si"] * 365.25 < 2, "hydrogen: millions of years; silicon: a day (10)"),
        (pm.CORE_COLLAPSE_S < 1, "the core collapses in less than a second (10)"),
        (pm.ef_slopes(1.0)[1] == 0 and pm.ef_slopes(0.6)[1] < 0 < pm.ef_slopes(3.0)[1],
         "outgoing light hovers at the horizon, falls inside, escapes outside (15)"),
        (bool(np.all(np.diff(sig["arrive"], 2) > 0) and np.all(np.diff(sig["ratio"]) < 0)),
         "flashes arrive later and redder (17)"),
        (pm.hover_acceleration(np.array([1.0001]))[0] > 1000 * pm.hover_acceleration(np.array([10.0]))[0],
         "hovering thrust grows without limit (17)"),
        (abs(pm.gps_drift_km_per_day() - 11.5) < 1.0, "GPS error would grow by kilometres per day (17)"),
        (abs(pm.horizon_tidal(10 * pm.M_SUN) / pm.horizon_tidal(pm.M_SUN) - 0.01) < 1e-12, "ten times the mass, a hundred times gentler (18)"),
        (abs(pm.horizon_tidal(pm.M_SUN) - pm.tidal_stretch(pm.M_SUN, RS["sun"])) < 1e-3, "horizon tide is 2GML/r³ at r = r_s (18)"),
        (abs(pm.kerr_horizon(1.0) / pm.kerr_horizon(0.0) - 0.5) < 1e-12, "maximal spin halves the horizon radius (20)"),
        (float(pm.frame_drag_rate(np.array([3.0]), 0.9)[0]) > float(pm.frame_drag_rate(np.array([6.0]), 0.9)[0]),
         "frame dragging is stronger closer in (21)"),
        (1000 < pm.s2_pericentre_speed_km_s() < 10000, "S2 moves at thousands of km/s (22)"),
        (pm.GW150914["distance_bly"] > 1.0, "GW150914 more than a billion light-years away (23)"),
        (2.4 < pm.shadow_over_horizon() < 2.7, "shadow ≈ 2.5–2.6 × the horizon (24)"),
        (pm.bh_entropy_two_forms_agree(), "the two forms of S_BH agree (25)"),
        (pm.hawking_temperature(10 * pm.M_SUN) < pm.hawking_temperature(pm.M_SUN), "heavier black holes are colder (26)"),
        (TH["mountain"] > 1e11, "a 10¹² kg black hole is over a hundred billion kelvin (26)"),
        (TH["ten_suns"] < pm.CMB_K and TH["sun"] < pm.CMB_K, "stellar black holes are colder than the CMB (26)"),
        (abs(pm.evaporation_time(10 * pm.M_SUN) / pm.evaporation_time(pm.M_SUN) - 1000) < 1e-6, "t ∝ M³ (28)"),
        (pm.evaporation_years(pm.M_SUN) > 1e50 * pm.AGE_UNIVERSE_YR, "far longer than the age of the universe (28)"),
        (abs(pm.page_time() - 0.6464) < 1e-3, "schematic Page time model (31)"),
        (pm.penrose_singularity_is_flat(), "the singularity is a moment: a horizontal line (32)"),
        (pm.kretschmann(1.0) < np.inf and pm.kretschmann(1e-3) > 1e15, "K finite at r_s, divergent at r → 0 (32)"),
        (np.array_equal(pm.cat_map(pm.cat_map(pm.book_pixels(41), 41, 9), 41, -9), pm.book_pixels(41)),
         "the scrambling rule is exactly reversible (30)"),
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
            print(f"scene_{key}: narration should say «{phrase}»")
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
