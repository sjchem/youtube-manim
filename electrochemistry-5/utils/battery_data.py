"""A check on every number the narrator says, and every claim the lesson makes (Part 5).

Nothing in this module imports Manim. ``python -m utils.battery_data``
recomputes each quoted number from ``utils.battery_models``, turns it
into the words the narrator speaks, and confirms the phrase still appears in
that scene of ``narration.py``. On-screen strings go through the same
``fixed``, ``signed`` and ``volts`` helpers, so the picture, the voice and the
model cannot disagree.
"""

from __future__ import annotations

import math
import re

from utils import electrolysis_models as em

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
    """1833 → 'eighteen thirty-three', 1908 → 'nineteen oh eight', 1800 → 'eighteen hundred'."""
    head, tail = divmod(year, 100)
    if tail == 0:
        return integer_words(head) + " hundred"
    return integer_words(head) + (" oh " if tail < 10 else " ") + integer_words(tail)


def fixed(value: float, decimals: int = 0) -> str:
    """On-screen number with exactly the digits the narrator says."""
    out = f"{value:.{decimals}f}"
    return "0" + out[2:] if out.startswith("-0") and float(out) == 0 else out


def say(value: float, decimals: int = 0) -> str:
    """A number as spoken, digit by digit after the point, trailing zeros dropped: 6.5 → 'six point five'.

    Refuses to round silently: the value must already have at most ``decimals`` places."""
    if abs(value * 10 ** decimals - round(value * 10 ** decimals)) > 1e-6:
        raise ValueError(f"{value} would be spoken with only {decimals} decimals")
    text = fixed(abs(value), decimals)
    whole, _, frac = text.partition(".")
    words = integer_words(int(whole))
    if frac and int(frac):
        words += " point " + " ".join(_ONES[int(d)] for d in frac.rstrip("0"))
    return ("minus " if value < 0 else "") + words


def say_digits(value: float, decimals: int) -> str:
    """Like ``say`` but keeps every shown digit, as voltages are read: 1.10 → 'one point one zero'."""
    if abs(value * 10 ** decimals - round(value * 10 ** decimals)) > 1e-6:
        raise ValueError(f"{value} would be spoken with only {decimals} decimals")
    whole, _, frac = fixed(abs(value), decimals).partition(".")
    words = integer_words(int(whole)) + (" point " + " ".join(_ONES[int(d)] for d in frac) if frac else "")
    return ("minus " if value < 0 else "") + words


def rounded(value: float, decimals: int = 0) -> str:
    """Say a value rounded to ``decimals`` places (the narration adds 'about' itself)."""
    return say(round(value, decimals), decimals)


def signed(value: float, decimals: int = 0) -> str:
    """On-screen signed number with a true minus: '+0.34', '−0.76'."""
    v = round(value, decimals)
    sign = "+" if v > 0 else "−" if v < 0 else ""
    return f"{sign}{fixed(abs(v), decimals)}"


def signed_tex(value: float, decimals: int = 0) -> str:
    v = round(value, decimals)
    sign = "+" if v > 0 else "-" if v < 0 else ""
    return f"{sign}{fixed(abs(v), decimals)}"


def volts(value: float) -> str:
    """A voltage on screen, always two decimals: '1.10 V'."""
    return f"{fixed(value, 2)} V"


def thousands(value: float, tex: bool = False) -> str:
    """'96 485' with a thin space, as the screen shows large counts (``tex``: LaTeX's ``\\,``)."""
    return f"{int(round(value)):,}".replace(",", r"\," if tex else "\u2009")


# ---------------------------------------------------------------------------


def power_words(mantissa: float, decimals: int, exponent: int) -> str:
    """1.8 × 10⁻⁵ → 'one point eight times ten to the minus five'."""
    sign = "minus " if exponent < 0 else ""
    return f"{say_digits(mantissa, decimals)} times ten to the {sign}{integer_words(abs(exponent))}"


def sci(value: float) -> tuple[float, int]:
    exponent = int(math.floor(math.log10(abs(value))))
    return value / 10 ** exponent, exponent


def percent(value: float, decimals: int = 0) -> str:
    return f"{fixed(100 * value, decimals)} %"


def grams(value: float, decimals: int = 3) -> str:
    """A mass on screen: '0.790 g'."""
    return f"{fixed(value, decimals)} g"


def sig(value: float, digits: int) -> str:
    """'0.02487' — ``digits`` significant figures, as the worked example shows moles."""
    decimals = digits - 1 - int(math.floor(math.log10(abs(value))))
    return fixed(value, decimals)


# ---------------------------------------------------------------------------
# Spoken numbers, scene by scene
# ---------------------------------------------------------------------------



def million_words(n: int) -> str:
    """31 536 000 → 'thirty-one million, five hundred and thirty-six thousand'."""
    millions, rest = divmod(int(n), 1_000_000)
    thousands_, ones = divmod(rest, 1000)
    out = f"{integer_words(millions)} million"
    if thousands_:
        out += f", {integer_words(thousands_)} thousand"
    if ones:
        out += f" {integer_words(ones)}"
    return out


def hundreds_words(n: int) -> str:
    """3600 → 'thirty-six hundred' (as a clock-time count is read)."""
    head, tail = divmod(int(n), 100)
    assert tail == 0
    return f"{integer_words(head)} hundred"


# ---------------------------------------------------------------------------
# Spoken numbers, scene by scene
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str, str]]:
    from utils import battery_models as bm

    P, C, K, L, G = bm.PHONE, bm.CORROSION, bm.COASTAL, bm.LOOP, bm.GRAPHITE
    S, A, Z = bm.SIZES, bm.AGEING, bm.PROTECT
    return [
        ("03", f"giving up {integer_words(bm.ALK.negative_r[2][0])} electrons per atom", "Zn → Zn²⁺ + 2e⁻"),
        ("03", f"about {rounded(S.nominal, 1)} volts", "nominal 1.5 V"),
        ("03", f"holds about {integer_words(round(S.ratio))} times the charge", "D / AA"),
        ("04", f"{integer_words(bm.LEAD.cells)} compartments", "six cells"),
        ("04", f"Each cell gives about {integer_words(int(bm.LEAD.cell_volts))} volts", "2 V"),
        ("04", f"{integer_words(bm.LEAD.cells).capitalize()} in series: about "
               f"{integer_words(int(bm.LEAD.battery_volts))} volts", "12 V"),
        ("06", f"one lithium fits for every {integer_words(bm.CARBON_PER_LI)} carbon atoms", "LiC₆"),
        ("06", f"carries {integer_words(int(bm.FARADAY))} coulombs", "F"),
        ("06", f"{integer_words(bm.CARBON_PER_LI)} times {say_digits(bm.MOLAR_MASS['C'], 2)}, about "
               f"{say_digits(round(G.molar_mass, 2), 2)} grams", "M(C₆)"),
        ("06", f"one milliampere-hour is {say(bm.COULOMBS_PER_MAH, 1)} coulombs", "1 mAh = 3.6 C"),
        ("06", f"About {integer_words(round(G.mah_per_gram))} milliampere-hours per gram of graphite", "372 mAh/g"),
        ("06", f"molar mass {say_digits(bm.MOLAR_MASS['LiFePO4'], 2)} grams per mole", "M(LiFePO₄)"),
        ("06", f"about {integer_words(round(bm.LFP.mah_per_gram))} milliampere-hours per gram", "170 mAh/g"),
        ("06", f"about {integer_words(round(bm.LI_METAL.mah_per_gram / G.mah_per_gram))} times more than graphite",
         "Li metal / graphite"),
        ("07", f"After a thousand cycles here, about {integer_words(round(100 * A.retention(A.end_cycles)))} percent",
         "q(1000)"),
        ("08", f"{say(P.volts, 1)} volts, {integer_words(int(P.mah))} milliampere-hours", "label"),
        ("08", f"is {integer_words(int(P.ah))} ampere-hours", "3 Ah"),
        ("08", f"for {hundreds_words(bm.SECONDS_PER_HOUR)} seconds", "1 Ah = 3600 C"),
        ("08", f"the charge is {integer_words(int(P.charge))} coulombs", "10 800 C"),
        ("08", f"about {say_digits(round(P.mol_e, 3), 3)} moles of electrons", "Q / F"),
        ("08", f"{say(P.volts, 1).capitalize()} volts times {integer_words(int(P.ah))} ampere-hours: "
               f"{say(round(P.wh, 1), 1)} watt-hours, about {integer_words(round(P.kj))} kilojoules", "energy"),
        ("09", f"At {integer_words(int(P.current))} ampere, our phone cell gives {say(P.power(P.current), 1)} watts, "
               f"for about {integer_words(round(P.hours(P.current)))} hours", "1 A"),
        ("09", f"At {integer_words(int(P.heavy))} amperes", "3 A"),
        ("09", f"{say(round(P.power(P.heavy), 1), 1).capitalize()} watts, for about "
               f"{integer_words(round(P.hours(P.heavy)))} hour", "3 A result"),
        ("09", f"illustrative {say(P.resistance, 1)} ohms", "R"),
        ("09", f"leaves {say(round(P.terminal(P.current), 2), 1)} volts", "3.6 V"),
        ("09", f"leave {say(round(P.terminal(P.heavy), 2), 1)}", "3.4 V"),
        ("09", f"{integer_words(round(P.heavy / P.current))} times the current, "
               f"{integer_words(round(P.heat(P.heavy) / P.heat(P.current)))} times the heat", "I²R"),
        ("10", f"into {integer_words(bm.FUEL.protons_per_h2)} protons and {integer_words(bm.FUEL.electrons_per_h2)} "
               f"electrons", "per H₂"),
        ("10", f"give {integer_words(bm.electrons(bm.FUEL.anode_r))} protons and "
               f"{integer_words(bm.electrons(bm.FUEL.anode_r))} electrons", "2H₂ → 4H⁺ + 4e⁻"),
        ("11", f"{say_digits(L.reversible, 2)} volts", "E_rev"),
        ("11", f"about {say_digits(L.electrolyser, 2)} volts", "electrolyser"),
        ("11", f"illustrative {say_digits(L.fuel_cell, 2)} volts", "fuel cell"),
        ("11", f"about {integer_words(round(100 * L.back_fraction))} percent comes back", "0.70 / 1.83"),
        ("12", f"give up {integer_words(bm.electrons(bm.RUST.anode_r))} electrons each", "Fe → Fe²⁺ + 2e⁻"),
        ("14", f"one microampere on each square centimetre", "i_corr"),
        ("14", f"A year is {million_words(bm.SECONDS_PER_YEAR)} seconds", "seconds per year"),
        ("14", f"about {rounded(C.charge, 1)} coulombs", "Q"),
        ("14", f"by {integer_words(C.z)} electrons per iron atom", "z"),
        ("14", f"about {say_digits(round(C.mass_mg, 2), 2)} milligrams", "m"),
        ("14", f"{say_digits(bm.DENSITY['Fe'], 2)} grams per cubic centimetre", "ρ"),
        ("14", f"about {rounded(C.um_per_year, 1)} micrometres thick", "11.6 µm/yr"),
        ("14", f"{integer_words(round(K.i_ua / C.i_ua))} times the current", "coast"),
        ("14", f"about {integer_words(round(K.um_per_year))} micrometres a year", "116 µm/yr"),
        ("15", f"{say_digits(bm.E_STD['Zn'], 2)} volts", "E°(Zn)"),
        ("15", f"{say_digits(bm.E_STD['Fe'], 2)}", "E°(Fe)"),
        ("15", f"about {rounded(Z.zinc_kg, 1)} kilograms of zinc", "Faraday: zinc per ampere-year"),
        ("15", f"at least {say(bm.CHROMIUM_MIN_PERCENT, 1)} percent chromium", "stainless"),
    ]


def claims() -> list[tuple[str, str, bool, str]]:
    from utils import battery_models as bm

    P, C, K = bm.PHONE, bm.CORROSION, bm.COASTAL
    return [
        ("01", "Something gives up electrons. Something else takes them", bm.HOOK.same_count, "two halves"),
        ("02", "every litre does more work", bm.RES_TALL.work / bm.RES_TALL.volume > bm.RES_BASE.work, "drop ↑"),
        ("02", "Same work per litre, twice as many litres",
         bm.RES_WIDE.work == 2 * bm.RES_BASE.work and bm.RES_WIDE.drop == bm.RES_BASE.drop, "volume ↑"),
        ("03", "They turned it inside out", bm.ZINC_CARBON.zinc_outside() and not bm.ALKALINE.zinc_outside(),
         "zinc moves to the core"),
        ("03", "cancel the electrons and hydroxide, and one overall reaction remains", bm.ALK.sum_is_overall(),
         "halves add"),
        ("04", "both become lead sulfate", bm.LEAD.balanced(), "PbSO₄ on both plates"),
        ("04", "The acid is used up and water appears", bm.LEAD.acid(1) < bm.LEAD.acid(0) and bm.LEAD.water(1) > 0,
         "acid → water"),
        ("05", "lithium is the lightest metal of all", bm.MOLAR_MASS["Li"] < 7, "Li 6.94 g/mol"),
        ("05", "Their electrons can't follow", bm.GRAPHITE_RXN.balanced(), "one e⁻ per Li⁺"),
        ("06", "A heavier host stores less per gram", bm.LFP.mah_per_gram < bm.GRAPHITE.mah_per_gram, "170 < 372"),
        ("07", "capacity falls fast at first, then slowly",
         (1 - bm.AGEING.retention(100)) > (bm.AGEING.retention(900) - bm.AGEING.retention(1000)), "√N"),
        ("09", "three times the power, a third of the time, the same energy",
         math.isclose(P.power(P.heavy) * P.hours(P.heavy), P.power(P.current) * P.hours(P.current)), "E = P t"),
        ("09", "the voltage hits the cut-off sooner, and less energy comes out",
         P.delivered(P.heavy) < P.delivered(P.current) and P.energy_delivered(P.heavy) < P.energy_delivered(P.current),
         "I R"),
        ("10", "Overall: two hydrogen plus one oxygen make two water", bm.FUEL.balanced(), "2H₂ + O₂ → 2H₂O"),
        ("10", "That's part four's water electrolysis, in reverse", bm.FUEL.is_electrolysis_reversed(), "reverse"),
        ("11", "a fuel cell under load gives less", bm.LOOP.fuel_cell < bm.LOOP.reversible < bm.LOOP.electrolyser,
         "0.70 < 1.23 < 1.83"),
        ("12", "form hydroxide ions: a cathode", bm.RUST.balanced(), "O₂ + 2H₂O + 4e⁻ → 4OH⁻"),
        ("13", "The oxygen-poor region becomes the anode", bm.DROP.zone(0) == "anode"
         and bm.DROP.oxygen(0) < bm.DROP.oxygen(0.9), "differential aeration"),
        ("13", "a ring of rust where they meet", bm.DROP.zone(0.6) == "ring", "ring between zones"),
        ("14", "Ten times faster", math.isclose(K.um_per_year, 10 * C.um_per_year), "rate ∝ i"),
        ("14", "a millimetre of steel in under nine years", K.years_to_lose(1) < 9, "1 mm / 116 µm"),
        ("15", "so it gives up electrons first", bm.PROTECT.sacrificed == "Zn", "E°(Zn) < E°(Fe)"),
    ]


def main() -> int:
    from narration import SCRIPT

    failed = 0
    text = {key: " ".join(line for _, line in beats) for key, beats in SCRIPT.items()}
    numbers = spoken_numbers()
    for key, phrase, why in numbers:
        if phrase not in text.get(key, ""):
            print(f"  FAIL scene {key}: «{phrase}» not in narration ({why})")
            failed += 1
    statements = claims()
    for key, phrase, ok, why in statements:
        if phrase not in text.get(key, ""):
            print(f"  FAIL scene {key}: claim «{phrase}» not in narration ({why})")
            failed += 1
        elif not ok:
            print(f"  FAIL scene {key}: model contradicts «{phrase}» ({why})")
            failed += 1
    for key, line in text.items():
        if re.search(r"\d", line):
            print(f"  FAIL scene {key}: digits in narration")
            failed += 1
    print(f"battery_data: {len(numbers)} spoken numbers, {len(statements)} claims — "
          f"{'all OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
