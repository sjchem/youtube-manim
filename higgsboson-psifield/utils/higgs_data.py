"""A check on every number the narrator says, and every claim the film makes.

Nothing in this module imports Manim. ``python -m utils.higgs_data``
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
M = pm.MASS_MEV
MONTHS = ("January", "February", "March", "April", "May", "June", "July")


def nearest(value: float, step: int) -> int:
    return int(round(value / step) * step)


def age_in_the_room() -> int:
    """Peter Higgs' age on the day of the announcement."""
    (bm, bd, by), (am, ad, ay) = H["higgs_born"], H["announcement"]
    return ay - by - ((MONTHS.index(am), ad) < (MONTHS.index(bm), bd))


def _if(ok: bool, phrase: str) -> str:
    """The phrase, or a marker that can never be found, when the model no longer supports it."""
    return phrase if ok else f"[model disagrees: {phrase}]"


def spoken_numbers() -> list[tuple[str, str]]:
    ring = integer_words(round(pm.LHC_CIRCUMFERENCE_M / 1000))
    waited = integer_words(pm.years_waited())
    month, day, year = H["announcement"]
    brief = _if(pm.higgs_lifetime_s() < 1e-21, "less than a billionth of a trillionth of a second")
    return [
        ("01", f"For {waited} years"),
        ("01", f"in {year_words(year)}"),
        ("02", f"{ring} kilometres long"),
        ("04", f"about {integer_words(round(M['W'] / M['proton']))} protons"),
        ("04", f"In {year_words(H['papers'])}"),
        ("05", f"about {integer_words(round(pm.vev_gev()))} G e V"),
        ("06", f"In {year_words(H['party'])}"),
        ("07", f"about {integer_words(nearest(M['muon'] / M['electron'], 100))} times harder"),
        ("07", f"more than {integer_words(1000 * int(M['tau'] / M['electron'] // 1000))} times harder"),
        ("09", _if(round(log10(pm.crossover_time_s())) == -11, "A hundred-billionth of a second after the Big Bang")),
        ("09", f"about {integer_words(round(pm.crossover_kelvin() / 1e15))} million billion degrees"),
        ("09", f"about {integer_words(380)} thousand years" if pm.RECOMBINATION_YR == 380_000 else "?"),
        ("09", f"in {year_words(H['papers'])}"),
        ("10", f"{ring} kilometres around"),
        ("10", f"about {integer_words(round(pm.speed_shortfall_m_s()))} metres per second slower than light"),
        ("10", f"more than {integer_words(1000 * int(pm.laps_per_second() // 1000))} times every second"),
        ("11", f"one in {integer_words(round(pm.collisions_per_higgs() / 1e9))} billion"),
        ("11", brief),
        ("11", f"{integer_words(pm.ATLAS_HEIGHT_M)} metres tall"),
        ("11", f"About {integer_words(round(1000 * pm.BR_GAMMA_GAMMA))} in every thousand"),
        ("12", f"about {integer_words(round(M['higgs'] / 1000))} G e V"),
        ("12", f"about {integer_words(round(pm.higgs_in_proton_masses()))} times the mass of a proton"),
        ("12", _if(round(pm.one_in(5) / 1e5) == 35, "once in three and a half million tries")),
        ("12", f"nearly {integer_words(round(pm.coin_heads_in_a_row(5)))} heads in a row"),
        ("12", f"fourth of {month}, {year_words(year)}" if day == 4 else "?"),
        ("12", f"{integer_words(age_in_the_room())} years old"),
        ("12", f"waited {waited} years"),
        ("13", f"from {year_words(H['lederman_book'])}"),
        ("14", f"{integer_words(pm.BODY_KG)} kilograms"),
        ("14", _if(pm.body_higgs_rest_mass_kg() < 1, "less than one kilogram")),
        ("14", f"about {integer_words(round(100 - 100 * pm.body_higgs_rest_mass_kg() / pm.BODY_KG))} percent of you"),
        ("14", f"{integer_words(round(1 / pm.LIGHTER_ELECTRON))} times lighter, and every atom swells to "
               f"{integer_words(round(pm.bohr_radius_scale(pm.LIGHTER_ELECTRON)))} times the size"),
        ("15", f"about {integer_words(round(pm.DARK_TO_ORDINARY))} to one"),
        ("15", f"around {year_words(H['hl_lhc'])}"),
        ("16", brief),
    ]


def claims() -> list[tuple[bool, str]]:
    return [
        (pm.push_speed_ratio() > 1000, "one push: the little ball leaves thousands of times faster (03)"),
        (M["photon"] == 0 and M["gluon"] == 0, "the photon has no mass (03, 04, 07)"),
        (pm.weak_range_in_protons() < 0.01, "the weak force fades within a tiny fraction of a proton's width (04)"),
        (pm.CAR_KG[0] < pm.grape_scaled_top_kg() < pm.CAR_KG[1], "grape electron, car-sized top quark (07)"),
        (abs(pm.mass_from_yukawa(pm.yukawa("top")) * 1000 - M["top"]) < 1e-6, "mass = grip x field (07)"),
        (pm.landscape(1.0, 1.0) < pm.landscape(0.0, 1.0), "being on costs less energy than being off (08)"),
        (pm.vacuum_value(1.5) < 0.05 < 0.95 < pm.vacuum_value(0.2), "the field is off when hot and on when cold (09)"),
        (1e8 < pm.collisions_per_second_2012() < 1e9, "hundreds of millions of crashes per second (11)"),
        (2 < pm.seconds_per_higgs_2012() < 10, "a Higgs boson every few seconds in 2012 (11)"),
        (pm.light_crossing_of_atom() < 0.01, "light cannot cross an atom in a Higgs lifetime (11)"),
        (21 < pm.coin_heads_in_a_row(5) < 22, "five sigma is nearly 22 heads in a row (12)"),
        (abs(pm.invariant_mass(60.0, pm.partner_energy(60.0, 2.4), 2.4) - M["higgs"] / 1000) < 1e-9,
         "two flashes rebuild the mass (11)"),
        (pm.HIGGS_SPIN == 0, "no built-in spin (13)"),
        (pm.body_higgs_rest_mass_kg() < 1, "electrons + quarks < 1 kg of 70 kg (14)"),
        (1e5 < pm.top_to_electron() < 1e6, "the top grips hundreds of thousands of times harder (15)"),
        (pm.metastable_landscape(pm.FAR_DIP_AT) < pm.metastable_landscape(1.0), "the far valley is drawn deeper (15)"),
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
