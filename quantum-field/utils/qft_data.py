"""A check on every number the narrator says, and every claim the film makes.

Nothing in this module imports Manim. ``python -m utils.qft_data``
recomputes each quoted number from ``utils.physics_models``, converts it to
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed`` /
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


def year_words(year: int) -> str:
    """1897 -> 'eighteen ninety-seven'; 1900 -> 'nineteen hundred'; 1905 -> 'nineteen oh five';
    2008 -> 'two thousand eight'; 2012 -> 'twenty twelve'."""
    century, rest = divmod(year, 100)
    if 2000 <= year < 2010:
        return "two thousand" + (f" {integer_words(rest)}" if rest else "")
    if rest == 0:
        return f"{integer_words(century)} hundred"
    if rest < 10:
        return f"{integer_words(century)} oh {integer_words(rest)}"
    return f"{integer_words(century)} {integer_words(rest)}"


def decade_words(year: int) -> str:
    """1830 -> 'eighteen thirties'."""
    words = year_words(year - year % 10)
    return words[:-1] + "ies" if words.endswith("y") else words + "s"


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
    """7.34e-5 with 1 digit -> 'seven point three times ten to the minus five'."""
    text, exponent = mantissa_exponent(value, digits)
    return f"{spoken(text)} times ten to the {integer_words(exponent)}"


def sci_tex(value: float, digits: int) -> str:
    """The on-screen twin of ``sci_words``: '7.3\\times10^{-5}'."""
    text, exponent = mantissa_exponent(value, digits)
    return rf"{text}\times10^{{{exponent}}}"


def power_words(value: float) -> str:
    """Nearest power of ten: 8.5e22 -> 'ten to the twenty-three'."""
    return f"ten to the {integer_words(round(log10(value)))}"


# ---------------------------------------------------------------------------
# Spoken numbers: (scene, phrase computed from the model)
# ---------------------------------------------------------------------------

H = pm.HISTORY


def spoken_numbers() -> list[tuple[str, str]]:
    return [
        ("03", f"{integer_words(pm.ROOM['window'])} degrees Celsius"),
        ("03", f"near the heater, {integer_words(pm.ROOM['heater'])}"),
        ("03", f"in between, {integer_words(pm.ROOM['middle'])}"),
        ("04", f"the {decade_words(H['faraday'])}"),
        ("05", f"the mid {decade_words(H['maxwell'])}"),
        ("05", f"about {sci_words(pm.c_from_maxwell(), 0)} meters per second"),
        ("06", f"in {year_words(H['michelson_morley'])}"),
        ("06", f"in {year_words(H['einstein'])}"),
        ("06", f"about {integer_words(round(pm.AU / 1e9, -1))} million kilometers"),
        ("06", f"about {integer_words(round(pm.sunlight_minutes()))} minutes"),
        ("07", f"by {year_words(H['planck'])}"),
        ("07", f"in {year_words(H['schrodinger'])}"),
        ("09", f"in {year_words(H['dirac'])}"),
        ("09", f"in {year_words(H['anderson'])}"),
        ("15", f"about {sci_words(pm.M_E, 3)} kilograms"),
        ("15", f"about minus {sci_words(pm.E_CHARGE, 3)} coulombs"),
        ("15", "spin: one half" if pm.ELECTRON["spin"] == 0.5 else "(spin)"),
        ("19", f"in {year_words(H['noether'])}"),
        ("20", f"in {year_words(H['higgs'])}"),
        ("20", f"about {integer_words(round(pm.higgs_vev()))} G e V"),
        ("21", f"{year_words(H['higgs_discovery'])}"),
        ("21", f"about {integer_words(round(pm.HIGGS_MASS_GEV))} G e V"),
        ("21", "almost fifty years" if 45 <= H["higgs_discovery"] - H["higgs"] < 50 else "(recount the years)"),
        ("24", f"in {year_words(H['lamb'])}"),
        ("24", f"about {integer_words(round(pm.LAMB_SHIFT_MHZ))} megahertz"),
        ("24", f"about {sci_words(pm.lamb_shift_ev(), 2)} electron volts"),
        ("25", f"in {year_words(H['casimir'])}"),
        ("25", f"grows {integer_words(round(pm.casimir_ratio_halving()))} times"),
        ("25", f"in {year_words(H['lamoreaux'])}"),
        ("26", f"in {year_words(H['konstanz'])}"),
        ("28", f"in {year_words(H['correlations'])}"),
        ("28", f"about {integer_words(pm.VACUUM_EXPERIMENT_2022['pulse_fs'])} femtoseconds"),
        ("28", f"about {integer_words(pm.VACUUM_EXPERIMENT_2022['light_time_fs'])} femtoseconds"),
        ("28", f"in {year_words(H['reeh_schlieder'])}"),
        ("29", f"in {year_words(H['unruh'])}"),
        ("29", f"{say(pm.G_EARTH, 2)} meters per second squared"),
        ("29", f"about {sci_words(pm.unruh_temperature(pm.G_EARTH), 0)} kelvin"),
        ("29", f"about {sci_words(pm.unruh_acceleration_for(1.0), 2)} meters per second squared"),
        ("30", f"in {year_words(H['hawking'])}"),
        ("32", f"about {integer_words(round(pm.ANNIHILATION_PHOTON_KEV))} k e V"),
        ("32", f"about {say(pm.PAIR_THRESHOLD_MEV, 3)} M e V"),
        ("33", f"the {year_words(H['nobel_qed'])} Nobel Prize"),
        ("34", f"about one over {integer_words(int(1 / pm.fine_structure()))}"),
        ("34", f"roughly one over {integer_words(round(pm.ALPHA_MZ_INVERSE))}"),
        ("34", f"in {year_words(H['asymptotic_freedom'])}"),
        ("34", f"in {year_words(H['schwinger_g2'])}"),
        ("34", f"about {say(pm.schwinger_term(), 5)}"),
        ("34", f"in {year_words(H['g_factor'])}"),
        ("34", f"g over two equals {spoken(pm.G_HALF_2023)}"),
        ("34", f"about {say(pm.g_half_relative_ppt(), 2)} parts per trillion"),
        ("35", f"about {integer_words(int(pm.PROTON_MEV))} M e V"),
        ("35", f"about {say(pm.UP_MEV, 1)} M e V each"),
        ("35", f"about {say(pm.DOWN_MEV, 1)}"),
        ("35", f"about {say(pm.valence_quark_sum(), 1)} M e V"),
        ("35", f"roughly {integer_words(round(100 * pm.valence_fraction()))} percent"),
        ("36", f"in {year_words(H['wilson_lattice'])}"),
        ("36", f"in {year_words(H['lattice_masses'])}"),
        ("36", f"in {year_words(H['innsbruck'])}"),
        ("37", f"about {power_words(pm.DARK_ENERGY_J_M3)} joules per cubic meter"),
        ("37", f"roughly {integer_words(round(pm.cosmological_mismatch_orders(), -1))} orders of magnitude"),
        ("37", f"about {sci_words(pm.planck_length(), 1)} meters"),
    ]


# ---------------------------------------------------------------------------
# Claims the film makes in words or pictures
# ---------------------------------------------------------------------------


def claims() -> list[tuple[bool, str]]:
    g = pm.VACUUM_FIELD.correlation(range(0, 40))
    return [
        (abs(pm.c_from_maxwell() - pm.C_LIGHT) < 1.0, "1/sqrt(mu0 eps0) is the speed of light (05)"),
        (pm.ejects(pm.BLUE_NM) and not pm.ejects(pm.RED_NM), "blue ejects from potassium, red does not (07)"),
        (abs(pm.oscillator_level(0) - 0.5) < 1e-12, "lowest rung is half a quantum (10, 22)"),
        (all(abs(pm.ladder_up(n) ** 2 - (n + 1)) < 1e-12 for n in range(6)), "a† gives sqrt(n+1) (13)"),
        (bool(np.allclose(pm.fermion_creation_squared(), 0)), "(b†)^2 = 0 (16)"),
        (0.9 < pm.yukawa(pm.FERMION_MASSES_GEV["top"]) and pm.yukawa(pm.FERMION_MASSES_GEV["electron"]) < 1e-5,
         "top couples strongly, the electron barely (20)"),
        (bool(np.all(np.diff(g) < 0) and g[-1] > 0), "vacuum correlation fades with distance, not abruptly (27)"),
        (abs(pm.casimir_ratio_halving() - 16) < 1e-9, "halving the gap gives sixteen times the pressure (25)"),
        (pm.unruh_temperature(2 * pm.G_EARTH) > pm.unruh_temperature(pm.G_EARTH), "Unruh T grows with a (29)"),
        (pm.hawking_temperature(10 * pm.M_SUN) < pm.hawking_temperature(pm.M_SUN), "heavier black holes are colder (30)"),
        (abs(pm.PAIR_THRESHOLD_MEV - 2 * pm.ANNIHILATION_PHOTON_KEV / 1000) < 1e-12, "threshold = two photon energies (32)"),
        (float(pm.alpha_s_one_loop(1000.0)) < float(pm.alpha_s_one_loop(10.0)), "strong coupling weakens at high energy (34)"),
        (pm.ALPHA_MZ_INVERSE < 1 / pm.fine_structure(), "alpha grows toward the Z mass (34)"),
        (pm.valence_fraction() < 0.011, "valence quark masses are about one percent of the proton (35)"),
        (115 < pm.cosmological_mismatch_orders() < 125, "roughly 120 orders of magnitude (37)"),
        (pm.TRAPPED_IONS_2016 <= 6, "a few trapped ions (36)"),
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
