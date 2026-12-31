"""A check on every number the narrator says, and every claim the film makes.

Nothing in this module imports Manim. ``python -m utils.field_data``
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
    """1897 -> 'eighteen ninety-seven'; 1905 -> 'nineteen oh five'."""
    century, rest = divmod(year, 100)
    if rest == 0:
        return f"{integer_words(century)} hundred"
    if rest < 10:
        return f"{integer_words(century)} oh {integer_words(rest)}"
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

H = pm.HISTORY


def spoken_numbers() -> list[tuple[str, str]]:
    return [
        ("05", f"In {year_words(H['maxwell'])}"),
        ("05", f"About {integer_words(round(pm.c_from_maxwell() / 1e6, -1))} thousand kilometres per second"),
        ("05", f"In {year_words(H['michelson_morley'])}"),
        ("05", f"In {year_words(H['einstein'])}"),
        ("06", f"In {year_words(H['planck'])}"),
        ("06", f"almost {integer_words(round(pm.photons_per_second(1.0) / 1e18))} billion billion photons"),
        ("07", f"In {year_words(H['tonomura'])}"),
        ("08", f"about {integer_words(round(pm.apple_electrons() / 1e24))} million billion billion"),
        ("09", f"in {year_words(H['pauli'])}"),
        ("10", f"In {year_words(H['anderson'])}"),
        ("11", f"{integer_words(pm.particle_kinds())} kinds of particle"),
        ("11", f"{integer_words(len(pm.STANDARD_MODEL['quarks']))} fields for the quarks"),
        ("11", f"{integer_words(len(pm.STANDARD_MODEL['leptons']))} more for the electron"),
        ("11", f"{integer_words(len(pm.STANDARD_MODEL['forces']))} for the carriers of force"),
        ("12", f"In {year_words(H['higgs'])}"),
        ("12", f"more than a {integer_words(int(pm.higgs_in_protons() // 10 * 10))[4:].replace('hundred ', 'hundred and ')} times"),
        ("14", f"about {integer_words(round(pm.quark_mass_percent()))} percent of its mass"),
        ("16", f"In {year_words(H['casimir'])}"),
        ("16", f"grows {integer_words(round(pm.casimir_pressure(0.5) / pm.casimir_pressure(1.0)))} times"),
        ("16", f"In {year_words(H['lamoreaux'])}"),
        ("17", "one part in a trillion"),
        ("17", "to within half a millimetre"),
    ]


def claims() -> list[tuple[bool, str]]:
    return [
        (pm.photons_per_second(1.0) < 3e18, "a watt of light is almost (just under) three billion billion photons (06)"),
        (pm.photon_energy_j(pm.BLUE_NM) > pm.photon_energy_j(pm.RED_NM), "blue lumps are bigger than red (06)"),
        (abs(pm.apple_electrons() / 5e25 - 1) < 0.05, "about 5e25 electrons in a 150 g apple (08)"),
        (pm.pauli_filling(6) == [2, 4], "electrons stack up layer on layer (09)"),
        (3 <= pm.apple_positrons_per_day() <= 7, "an apple makes a few positrons a day (10)"),
        (pm.particle_kinds() == 17, "6 + 6 + 4 + 1 = 17 (11)"),
        (pm.higgs_in_protons() > 130, "Higgs boson heavier than 130 protons (12)"),
        (pm.HIGGS_LIFETIME_S < 1e-18, "the Higgs boson is gone almost at once (12)"),
        (0.8 < pm.quark_mass_percent() < 1.2, "three quark masses are about 1 % of the proton (14)"),
        (abs(pm.casimir_pressure(1e-6) * 16 - pm.casimir_pressure(0.5e-6)) < 1e-9, "halving the gap gives x16 (16)"),
        (pm.G_TEST_RELATIVE <= 1e-12, "electron magnetism tested to one part in a trillion (17)"),
        (pm.moon_error_mm() < 0.5, "a trillionth of the way to the Moon is under half a millimetre (17)"),
        (80 < pm.string_if_atom_were_universe() < 250, "atom -> universe makes a string a tall building (19)"),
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
