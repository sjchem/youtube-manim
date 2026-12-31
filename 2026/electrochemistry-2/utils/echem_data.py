"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.echem_data``
recomputes each quoted number from ``utils.echem_models``, turns it into the
words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed``,
``signed`` and ``volts`` helpers, so the picture, the voice and the model
cannot disagree.
"""

from __future__ import annotations

import math
import re

from utils import echem_models as em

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
    """1836 → 'eighteen thirty-six', 1800 → 'eighteen hundred'."""
    head, tail = divmod(year, 100)
    return integer_words(head) + (" hundred" if tail == 0 else " " + integer_words(tail))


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
# Spoken numbers, scene by scene
# ---------------------------------------------------------------------------


def power_words(mantissa: float, decimals: int, exponent: int) -> str:
    """6.022 × 10²³ → 'six point zero two two times ten to the twenty-three'."""
    sign = "minus " if exponent < 0 else ""
    return f"{say_digits(mantissa, decimals)} times ten to the {sign}{integer_words(abs(exponent))}"


def sci(value: float) -> tuple[float, int]:
    exponent = int(math.floor(math.log10(abs(value))))
    return value / 10 ** exponent, exponent


def spoken_numbers() -> list[tuple[str, str, str]]:
    """(scene, phrase, why): every number phrase that must appear in that scene's narration."""
    D, C, V, X, XS = em.DANIELL, em.CONC, em.VOLTAGE, em.EXAMPLE, em.EXAMPLE_SWAPPED
    assert C.ratio == 100 and X.q == 100            # spoken as "a hundred" / "one hundred"
    e_m, e_x = sci(em.E_CHARGE)
    n_m, n_x = sci(em.AVOGADRO)
    ag, cu, zn = em.E_STD["Ag"], em.E_STD["Cu"], em.E_STD["Zn"]
    return [
        ("01", "Dilute the left solution, a hundred times", f"ratio {C.ratio:.0f}"),
        ("01", f"about {say_digits(C.e_shown, 3)} volts", f"(RT/2F) ln 100 = {C.e():.5f} V"),
        ("01", "part two", "the series part"),
        ("02", f"{integer_words(int(V.q)).capitalize()} coulombs falling here release {integer_words(int(V.du))} joules", "q, ΔU"),
        ("02", f"{say(V.dv, 1)} joules per coulomb", "ΔU/q"),
        ("02", f"So a {say(V.battery, 1)} volt battery", "AA cell"),
        ("02", f"up to {say(V.energy(1.0), 1)} joules of energy", "1 C × 1.5 V"),
        ("02", f"still reads {say_digits(V.battery, 2)} volts", "open circuit"),
        ("03", f"leaving its {integer_words(2)} electrons behind", "Zn → Zn²⁺ + 2e⁻"),
        ("03", f"collects {integer_words(2)} electrons from the metal", "Zn²⁺ + 2e⁻ → Zn"),
        ("05", f"Everest's height, {integer_words(em.EVEREST_M)} metres", "2020 survey"),
        ("05", f"the hydrogen at {integer_words(int(em.SHE.pressure_bar))} bar", "standard pressure"),
        ("05", f"effective concentration of {integer_words(int(em.SHE.activity))}", "unit activity"),
        ("05", f"{integer_words(em.SHE.celsius)} degrees Celsius", "25 °C"),
        ("05", f"the meter reads {say_digits(em.SHE.reading('Zn'), 2)} volts", "Zn vs SHE"),
        ("05", f"Swap in copper: plus {say_digits(em.SHE.reading('Cu'), 2)} volts", "Cu vs SHE"),
        ("06", f"plus {integer_words(2)} electrons give zinc, at {say_digits(zn, 2)} volts", "E°(Zn²⁺/Zn)"),
        ("07", f"its mysterious {say_digits(D.e_cell, 2)} volts", "E°cell"),
        ("07", f"Copper at plus {say_digits(cu, 2)}. Zinc at {say_digits(zn, 2)}", "the two rungs"),
        ("07", f"{say_digits(cu, 2).capitalize()}, minus {say_digits(zn, 2)}: {say_digits(D.e_cell, 2)} volts", "0.34 − (−0.76)"),
        ("07", f"needs {integer_words(2)} silver ions", "Cu + 2Ag⁺"),
        ("07", f"gives {say_digits(ag, 2)} minus {say_digits(cu, 2)}: {say_digits(em.CU_AG.e_cell, 2)} volts", "0.80 − 0.34"),
        ("07", f"both give {say(V.battery, 1)} volts", "AA and D"),
        ("08", f"a tiny charge: {power_words(round(e_m, 3), 3, e_x)} coulombs", f"e = {em.E_CHARGE:.4e} C"),
        ("08", f"{power_words(round(n_m, 3), 3, n_x)} of them", f"N_A = {em.AVOGADRO:.4e}"),
        ("08", f"about {integer_words(round(em.FARADAY_EXACT))} coulombs", f"F = {em.FARADAY_EXACT:.2f}"),
        ("08", f"{integer_words(D.n)} moles of electrons at {say_digits(D.e_cell, 2)} volts", "n = 2, E° = 1.10"),
        ("08", f"about minus {integer_words(round(-D.dg))} kilojoules", f"ΔG° = {D.dg:.3f} kJ"),
        ("08", f"gives {say_digits(em.FUEL_CELL.e_cell, 2)} volts: {integer_words(round(-em.FUEL_CELL.dg))} kilojoules",
         f"2 × F × 1.23 = {-em.FUEL_CELL.dg:.2f} kJ"),
        ("09", f"effective concentration of {integer_words(1)}", "standard state"),
        ("09", f"{integer_words(1)} mole per litre", "c°"),
        ("11", f"about {integer_words(int(em.T_STD))} kelvin", "298.15 K"),
        ("11", f"{integer_words(25)} degrees Celsius", "25 °C"),
        ("11", f"becomes {say_digits(em.NERNST_SHOWN, 5)} volts", f"RT ln10 / F = {em.NERNST_SLOPE:.6f} V"),
        ("11", f"with n equal to {integer_words(D.n)}", "Daniell n"),
        ("11", f"about {integer_words(round(em.NERNST_SHOWN / D.n * 1000))} millivolts", "29.58 mV per decade"),
        ("12", f"standard voltage {say_digits(D.e_cell, 2)} volts", "E°"),
        ("12", f"{say_digits(X.zn, 2)} molar", "Zn²⁺"),
        ("12", f"{say_digits(X.cu, 3)} molar", "Cu²⁺"),
        ("12", f"Q is {say_digits(X.zn, 2)} over {say_digits(X.cu, 3)}: {integer_words(int(X.q))}", "Q = 100"),
        ("12", f"so n is {integer_words(D.n)}", "n"),
        ("12", f"The log of {integer_words(int(X.q))} is {integer_words(int(X.log_q))}", "log 100"),
        ("12", f"{say_digits(D.e_cell, 2)}, minus {say_digits(em.NERNST_SHOWN, 5)}: about {say_digits(round(X.e, 3), 3)} volts",
         f"E = {X.e:.5f} V"),
        ("12", f"Now Q is {say_digits(XS.q, 2)}, its log is {say(XS.log_q)}", "Q = 0.01"),
        ("12", f"about {say_digits(round(XS.e, 3), 3)} volts", f"E = {XS.e:.5f} V"),
        ("12", f"up to {say_digits(round(em.PART1_TEASER.e, 2), 2)} volts", "Part 1 teaser"),
        ("12", f"about {integer_words(round(em.PH_SLOPE_MV))} millivolts", f"{em.PH_SLOPE_MV:.2f} mV per pH"),
        ("14", f"log K equals {integer_words(D.n)} times {say_digits(D.e_cell, 2)}, divided by {say_digits(em.NERNST_SHOWN, 5)}",
         "nE°/0.05916"),
        ("14", f"about {say(round(D.log_k, 1), 1)}", f"log K = {D.log_k:.4f}"),
        ("14", f"about {say(round(D.k_mantissa, 1), 1)} times ten to the {integer_words(D.k_exponent)}", f"K = {D.k_mantissa:.3f}e{D.k_exponent}"),
        ("14", f"followed by {integer_words(D.k_exponent)} zeros", "10³⁷"),
        ("14", f"modest {say_digits(D.e_cell, 2)} volts", "E°"),
        ("15", f"E equals {say_digits(em.NERNST_SHOWN, 5)} over {integer_words(C.n)}, times the log of "
               f"{say_digits(C.concentrated, 2)} over {say_digits(C.dilute, 3)}", "concentration cell"),
        ("15", f"The log is {integer_words(int(round(math.log10(C.ratio))))}", "log 100"),
        ("15", f"about {say_digits(C.e_shown, 3)} volts", f"E = {C.e():.5f} V"),
        ("15", f"about {integer_words(round(em.NERVE.ratio))} times more concentrated", "140/5"),
        ("15", f"about minus {integer_words(-round(em.NERVE.e_mv))} millivolts", f"E_K = {em.NERVE.e_mv:.2f} mV"),
        ("16", "part three", "next episode"),
    ]


def claims() -> list[tuple[str, str, bool, str]]:
    """(scene, phrase, holds?, why): qualitative statements checked against the model."""
    D, C, X, XS, G, EX = em.DANIELL, em.CONC, em.EXAMPLE, em.EXAMPLE_SWAPPED, em.GIBBS, em.EXCHANGE
    ps = [k / 60 for k in range(61)]
    cath = C.e() > 0                                   # positive E with the concentrated side as cathode
    return [
        ("01", "so there's no voltage", em.close(C.e(0.1, 0.1), 0.0), "equal concentrations"),
        ("01", "from the dilute side to the concentrated side", cath, "dilute = anode"),
        ("03", "Soon atoms leave and ions return at the same rate", abs(EX.net(EX.settled_by)) < 0.01, "rates converge"),
        ("03", "the exchange never stops", EX.returning(EX.settled_by) > 0.9 * EX.equilibrium, "exchange current"),
        ("03", "Every ion that leaves makes the metal a little more negative", EX.leaving(0) > EX.leaving(EX.tau), "dissolution slows"),
        ("04", "less than a nanometre", em.DOUBLE_LAYER.compact < 1.0, "compact layer 0.3 nm"),
        ("04", "hundreds of millions of volts per metre", 1e8 <= em.DOUBLE_LAYER.field < 1e9, f"{em.DOUBLE_LAYER.field:.2e} V/m"),
        ("04", "its interface settles at a different potential", em.DOUBLE_LAYER_CU.phi_metal != em.DOUBLE_LAYER.phi_metal, "schematic"),
        ("05", "defined as exactly zero volts", em.SHE.e == 0.0, "convention"),
        ("06", "Copper sits higher. Silver, higher still", em.E_STD["Zn"] < em.E_STD["Cu"] < em.E_STD["Ag"], "series"),
        ("06", "magnesium and zinc atoms give electrons away easily", max(em.E_STD["Mg"], em.E_STD["Zn"]) < em.E_STD["H"], "low end"),
        ("06", "The higher one, copper, is reduced", em.cathode_of("Zn", "Cu") == "Cu", "Zn–Cu"),
        ("06", "Now copper is the lower one, so copper is oxidized", em.anode_of("Cu", "Ag") == "Cu", "Cu–Ag"),
        ("06", "sit lower than iron", em.E_STD["Zn"] < em.E_STD["Fe"], "sacrificial anode"),
        ("07", "Energy per charge stays exactly the same", em.close(em.DOUBLING.voltage[0], em.DOUBLING.voltage[1]), "intensive"),
        ("08", "Positive voltage, negative delta G", D.e_cell > 0 > D.dg, "ΔG = −nFE"),
        ("09", "Zinc ions pile up on the left", em.COMPOSITION.conc(1)[0] > em.COMPOSITION.conc(0)[0], "Zn²⁺ grows"),
        ("09", "As the cell runs, Q climbs, and the voltage slowly falls",
         em.COMPOSITION.q(1) > em.COMPOSITION.q(0) and em.COMPOSITION.e(1) < em.COMPOSITION.e(0), "Q ↑ E ↓"),
        ("11", "When Q is one, its log is zero, and E is exactly the standard voltage", em.close(D.nernst(1.0), D.e_cell), "intercept"),
        ("11", "Every tenfold rise in Q lowers the voltage", D.nernst(10.0) < D.nernst(1.0), "negative slope"),
        ("12", "Below.", X.e < D.e_cell, "Q > 1"),
        ("12", "the correction turns positive", XS.e > D.e_cell, "Q < 1"),
        ("13", "At the bottom, the curve is flat", abs(G.slope(G.xi_eq)) < 1e-9, "dG/dξ = 0"),
        ("13", "the cell voltage is zero", abs(G.voltage(G.xi_eq)) < 1e-9, "E = 0"),
        ("14", "by more than ten trillion trillion trillion to one", D.log_k > 37, "K > 10³⁷"),
        ("15", "the standard voltage is exactly zero", em.E_STD["Cu"] - em.E_STD["Cu"] == 0, "same couple"),
        ("15", "The dilute side.", cath, "dilute = anode"),
        ("15", "the voltage fades to zero", em.close(C.e(*C.run_down(1.0)), 0.0), "equal concentrations"),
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
    # Any digit in the narration is a mistake: the cloned voice reads words.
    for key, line in text.items():
        if re.search(r"\d", line):
            print(f"  FAIL scene {key}: digits in narration")
            failed += 1
    print(f"echem_data: {len(numbers)} spoken numbers, {len(statements)} claims — "
          f"{'all OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
