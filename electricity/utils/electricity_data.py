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


def spoken_numbers() -> list[tuple[str, str]]:
    gaps = pm.BAND_GAPS
    return [
        ("03", f"in {year_words(H['gilbert'])}"),
        ("05", f"in {year_words(H['volta'])}"),
        ("05", f"in {year_words(H['oersted'])}"),
        ("05", f"in {year_words(H['ohm'])}"),
        ("05", f"in {year_words(H['faraday'])}"),
        ("05", "in the eighteen sixties"),
        ("05", f"in {year_words(H['poynting'])}"),
        ("06", f"in {year_words(H['thomson'])}"),
        ("06", f"about {year_words(int(round(pm.charge_to_mass_ratio(), -2)))} times smaller"),
        ("07", f"about {sci_words(pm.E_CHARGE, 1)} coulombs"),
        ("07", f"about {sci_words(W.electrons_per_second, 2)} electrons"),
        ("07", f"more than {integer_words(int(W.electrons_per_second // 1e18))} billion billion"),
        ("08", f"about {sci_words(pm.N_CU, 1)} per cubic meter"),
        ("08", f"about {sci_words(W.drift_speed, 1)} meters per second"),
        ("08", f"about {say(W.drift_mm_per_s, 3)} millimeters per second"),
        ("08", f"about {say(W.hours_per_metre, 1)} hours"),
        ("09", f"about {sci_words(W.drift_speed, 0)} meters per second"),
        ("09", f"about {say(F.v_F / 1e6, 2)} million meters per second"),
        ("09", f"nearly {integer_words(round(pm.orders_of_magnitude()))} orders of magnitude"),
        ("10", f"at {integer_words(int(pm.AC.frequency))} hertz"),
        ("10", f"{integer_words(pm.AC.reversals_per_second)} times every second"),
        ("10", f"about {say(pm.AC.amplitude_um, 2)} micrometers"),
        ("11", f"atomic number {integer_words(pm.CU.Z)}"),
        ("12", f"about {say(pm.CU.lattice_a * 1e9, 4)} nanometers"),
        ("12", f"about {sci_words(pm.CU.n_from_lattice, 1)} atoms per cubic meter"),
        ("12", f"{integer_words(pm.count_nearest(3))} nearest neighbors"),
        ("13", f"in {year_words(H['drude'])}"),
        ("13", f"about {integer_words(round(100 * pm.electronic_heat_ratio()))} percent"),
        ("14", f"in {year_words(H['de_broglie'])}"),
        ("15", f"around {power_words(pm.CU.atoms_per_cm3)} atoms"),
        ("17", f"in {year_words(H['pauli'])}"),
        ("18", f"about {say(F.E_F_eV, 1)} electron volts"),
        ("18", f"about {say(F.v_F / 1e6, 2)} million meters per second"),
        ("18", f"about {integer_words(round(F.v_F_km_s, -1))} kilometers per second"),
        ("19", f"about {integer_words(round(pm.fermi_to_drift() / 1e9, -1))} billion times"),
        ("20", f"about {say(pm.kT_eV(), 3)} electron volts"),
        ("20", f"copper's {integer_words(round(F.E_F_eV))}"),
        ("21", f"about {say(gaps['Diamond'], 1)} electron volts"),
        ("21", f"about {say(pm.kT_eV(), 3)} electron volts"),
        ("22", f"about {say(gaps['Silicon'], 2)} electron volts"),
        ("22", f"Germanium, {say(gaps['Germanium'], 2)}"),
        ("22", f"Silicon, {say(gaps['Silicon'], 2)}"),
        ("22", f"Gallium arsenide, {say(gaps['Gallium arsenide'], 2)}"),
        ("22", f"Diamond, {say(gaps['Diamond'], 1)} electron volts"),
        ("24", f"in {year_words(H['transistor'])}"),
        ("25", f"about {sci_words(D.tau, 1)} seconds"),
        ("25", f"about {integer_words(round(D.mean_free_path_nm, -1))} nanometers"),
        ("25", "more than a hundred lattice spacings" if 100 < D.lattice_spacings < 200 else "(recount the spacings)"),
        ("26", f"in {year_words(H['bloch'])}"),
        ("28", f"in {year_words(H['onnes'])}"),
        ("28", f"about {say(pm.MERCURY_TC, 1)} kelvin"),
        ("28", f"in {year_words(H['meissner'])}"),
        ("29", f"in {year_words(H['bcs'])}"),
        ("30", f"almost {integer_words(round(pm.c_from_maxwell() / 1e6, -2))} million meters per second"),
        ("32", f"in {year_words(H['poynting'])}"),
        ("32", f"with {integer_words(int(pm.COAX.voltage))} volts and {integer_words(int(pm.COAX.current))} amperes"),
        ("32", f"{integer_words(int(round(pm.COAX.integrated_power())))} watts"),
    ]


# ---------------------------------------------------------------------------
# Claims the film makes in words or pictures
# ---------------------------------------------------------------------------


def claims() -> list[tuple[bool, str]]:
    return [
        (W.drift_mm_per_s < 1.0, "drift is less than a millimeter per second (01)"),
        (F.v_F_km_s > 1000, "Fermi states faster than a thousand km/s (02)"),
        (H["thomson"] - H["franklin_fluid"] > 100, "convention predates the electron by over a century (04)"),
        (pm.SIGNAL_SPEED / 1e8 >= 1, "signal of the order of 1e8 m/s (09)"),
        (pm.AC.amplitude_um < pm.BACTERIUM_UM, "AC excursion smaller than a bacterium (10)"),
        (abs(pm.CU.n_from_lattice - pm.N_CU) / pm.N_CU < 0.01, "4/a^3 is the drift-speed n (12)"),
        (pm.electronic_heat_ratio() < 0.02, "electron heat capacity ~1% of classical (13)"),
        (abs(pm.zone_edge_gap() - 2 * 0.18) < 0.01, "gap = 2|V1| at the zone edge (16)"),
        (all(abs(pm.chain_levels(N)).max() <= 2 + 1e-9 for N in (2, 10, 300)), "band width independent of N (15)"),
        (abs(pm.mean_velocity(pm.fermi_sphere_points(6.0))).max() < 1e-12, "filled Fermi sphere: <v> = 0 (19, 20)"),
        (pm.thermal_jump_factor(pm.BAND_GAPS["Diamond"]) < 1e-40, "diamond's gap blocks thermal jumps (21)"),
        (pm.DRUDE.lattice_spacings > 100, "mean free path > 100 lattice spacings (25)"),
        (abs(pm.COAX.integrated_power() - pm.COAX.power) < 1e-6 * pm.COAX.power, "coax flux integrates to V I (32)"),
        (abs(pm.RESISTOR.inflow - pm.RESISTOR.joule) < 1e-9, "Poynting inflow = I^2 R (33)"),
        (abs(pm.c_from_maxwell() - pm.C_LIGHT) < 1.0, "1/sqrt(mu0 eps0) = c (30)"),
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
