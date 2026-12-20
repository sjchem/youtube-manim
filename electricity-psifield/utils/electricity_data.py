"""A check on every number the narrator says, and every claim the film makes.

Nothing in this module imports Manim. ``python -m utils.electricity_data``
recomputes each quoted number from ``utils.physics_models``, converts it to
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed`` /
``sci_tex`` helpers, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

from math import floor, log10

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
    """1897 -> 'eighteen ninety-seven'; 1800 -> 'eighteen hundred'."""
    century, rest = divmod(year, 100)
    if rest == 0:
        return f"{integer_words(century)} hundred"
    return f"{integer_words(century)} {integer_words(rest)}"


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

W, F, D, H = pm.WIRE, pm.FERMI, pm.DRUDE, pm.HISTORY


def hundreds_words(n: int) -> str:
    """1836 -> 'eighteen hundred and thirty-six'."""
    hundreds, rest = divmod(int(n), 100)
    return f"{integer_words(hundreds)} hundred" + (f" and {integer_words(rest)}" if rest else "")


def spoken_numbers() -> list[tuple[str, str]]:
    gaps = pm.BAND_GAPS
    drift_hundredths = round(W.drift_mm_per_s * 100)
    v_f_hundreds = round(F.v_F_km_s / 100)
    signal_thousand_km = round(pm.SIGNAL_SPEED / 1e6)
    return [
        ("03", f"about two and a half thousand years ago"),
        ("03", f"in {year_words(H['franklin_fluid'])}"),
        ("03", f"in {year_words(H['volta'])}"),
        ("04", f"in {year_words(H['thomson'])}"),
        ("04", f"about {hundreds_words(round(pm.charge_to_mass_ratio()))} times lighter than a proton"),
        ("05", f"{integer_words(round(W.area * 1e6))} square millimetre"),
        ("05", f"carrying {integer_words(round(W.current))} amp"),
        ("05", f"about {integer_words(int(W.electrons_per_second // 1e18))} billion billion electrons"),
        ("05", f"{integer_words(round(pm.count_years(W.electrons_per_second) / 1e11) * 100)} billion years"),
        ("05", f"about {integer_words(drift_hundredths)} hundredths of a millimetre per second"),
        ("05", f"almost {integer_words(int(-(-W.hours_per_metre // 1)))} hours"),
        ("06", f"about {integer_words(signal_thousand_km)} thousand kilometres per second"),
        ("06", f"{integer_words(pm.AC.reversals_per_second)} times a second"),
        ("06", "about a quarter of a micrometre"),
        ("07", "twelve neighbours" if pm.count_nearest(3) == 12 else "?"),
        ("07", f"in {year_words(H['de_broglie'])}"),
        ("08", f"in {year_words(H['pauli'])}"),
        ("08", f"about {integer_words(v_f_hundreds)} hundred kilometres per second"),
        ("08", f"about {integer_words(round(pm.fermi_to_drift() / 1e10) * 10)} billion times slower"),
        ("09", f"{'five and a half' if abs(gaps['Diamond'] - 5.5) < 1e-9 else '?'} electronvolts"),
        ("09", f"about {say(gaps['Silicon'], 1)} electronvolts"),
        ("09", f"in {year_words(H['transistor'])}"),
        ("10", f"in {year_words(H['bloch'])}"),
        ("10", f"more than a {integer_words(100)[4:]} atoms"),
        ("12", f"in {year_words(H['poynting'])}"),
        ("13", f"{integer_words(round(pm.BULB_W))[4:]}-watt bulb takes in a {integer_words(round(pm.BULB_W))[4:]} joules"),
        ("13", f"of {year_words(H['maxwell'])}"),
        ("14", f"in {year_words(H['onnes'])}"),
        ("14", f"about {say(pm.MERCURY_TC, 1)} degrees above absolute zero"),
        ("14", f"in {year_words(H['high_tc'])}"),
        ("15", "one part in a billion"),
        ("16", f"{integer_words(v_f_hundreds)} hundred kilometres per second"),
    ]


def claims() -> list[tuple[bool, str]]:
    years_ago = pm.NOW_YEAR - pm.AMBER_YEAR
    return [
        (2400 < years_ago < 2750, "amber: about two and a half thousand years ago (03)"),
        (H["thomson"] - H["franklin_fluid"] > 100, "Franklin's convention predates the electron by over a century (03, 04)"),
        (W.drift_mm_per_s < 1.0 and pm.SNAIL_MM_S > 10 * W.drift_mm_per_s, "a snail beats the drift (01, 05)"),
        (3.5 < W.hours_per_metre < 4.0, "almost four hours per metre (05)"),
        (6.0 < pm.cord_hours() < 10.0, "a two-metre cord takes most of a night (05)"),
        (abs(pm.SIGNAL_SPEED / pm.C_LIGHT - 2 / 3) < 0.01, "signal about two thirds of c (06)"),
        (abs(pm.AC.amplitude_um - 0.25) < 0.03, "AC excursion about a quarter micrometre (06)"),
        (pm.AC.amplitude_um < pm.BACTERIUM_UM, "AC excursion smaller than a bacterium (06)"),
        (0.5e9 < 1 / pm.CU.lattice_a < 5e9, "atoms: a billion times smaller than everyday scale (07)"),
        (abs(pm.CU.lattice_a * 1e9 - 1 / 3) < 0.05, "lattice repeats roughly every third of a nanometre (07)"),
        (F.v_F_km_s > 1000, "Fermi speed above a thousand km/s (08, 16)"),
        (abs(pm.mean_velocity(pm.fermi_sphere_points(6.0))).max() < 1e-12, "filled sphere carries no current (08)"),
        (pm.thermal_jump_factor(gaps_d := pm.BAND_GAPS["Diamond"]) < 1e-40 < pm.thermal_jump_factor(pm.BAND_GAPS["Silicon"]),
         "diamond's gap blocks thermal jumps, silicon's does not entirely (09)"),
        (pm.DRUDE.lattice_spacings > 100, "mean free path more than a hundred atoms (10)"),
        (abs(pm.RESISTOR.inflow - pm.RESISTOR.joule) < 1e-9, "Poynting inflow into a resistor equals I^2 R (13)"),
        (abs(pm.COAX.integrated_power() - pm.COAX.power) < 1e-6 * pm.COAX.power, "field energy flux carries V I (12)"),
        (H["poynting"] - H["maxwell"] > 0, "Poynting's theorem follows Maxwell's equations (12, 13)"),
        (abs(pm.MERCURY_TC - 4.2) < 0.06, "mercury Tc about 4.2 K (14)"),
        (pm.QED_G_AGREEMENT < 1e-9, "QED agrees with the electron's g better than 1e-9 (15)"),
        (abs(pm.c_from_maxwell() - pm.C_LIGHT) < 1.0, "fields spread at the speed of light (11)"),
    ]


def main() -> int:
    from narration import SCRIPT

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
