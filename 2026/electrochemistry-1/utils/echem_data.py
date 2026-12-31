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


def spoken_numbers() -> list[tuple[str, str, str]]:
    """(scene, phrase, why): every number phrase that must appear in that scene's narration."""
    D, S, C = em.DANIELL, em.SCALES, em.CHALLENGE
    return [
        ("01", "part one", "the series part"),
        ("02", f"It gives up {integer_words(em.SWAP.electrons)} electrons", "Zn loses 2 e⁻"),
        ("02", f"Plus {integer_words(em.SWAP.zn_charge_after)}. The zinc atom becomes a zinc ion", "Zn²⁺"),
        ("02", f"with a charge of plus {integer_words(2)}", "Cu²⁺"),
        ("02", f"zinc gives exactly the {integer_words(em.SWAP.electrons)} electrons copper needs", "2 = 2"),
        ("04", f"about {rounded(-D.dg)} kilojoules available", f"−ΔG° = {-D.dg:.2f} kJ/mol"),
        ("05", f"in {year_words(em.DANIELL_YEAR)}", "Daniell, 1836"),
        ("07", f"Two electrons through the wire for every zinc atom", f"n = {D.n}"),
        ("07", "loses a tenth of a mole of atoms", f"{S.moles} mol"),
        ("07", f"The zinc loses about {rounded(S.zn_lost, 1)} grams", f"{S.zn_lost:.3f} g"),
        ("07", f"the copper gains about {rounded(S.cu_gained, 1)}", f"{S.cu_gained:.3f} g"),
        ("11", f"it already reads {say_digits(D.e_cell, 2)} volts", "E° = 1.10 V"),
        ("11", f"copper sits at plus {say_digits(D.e_cathode, 2)} volts", "E°(Cu²⁺/Cu)"),
        ("11", f"zinc at {say_digits(D.e_anode, 2)}", "E°(Zn²⁺/Zn)"),
        ("11", f"E cell equals E cathode minus E anode: {say_digits(D.e_cell, 2)} volts", "0.34 − (−0.76)"),
        ("11", f"can deliver {say_digits(D.e_cell, 2)} joules", "1.10 J per C"),
        ("11", f"In {year_words(em.VOLTA_YEAR)}, Alessandro Volta", "Volta's pile"),
        ("11", f"{integer_words(em.STACK.cells).capitalize()} Daniell cells in a row give {say_digits(em.STACK.voltage, 2)} volts",
         "3 × 1.10"),
        ("12", f"about {integer_words(int(em.FARADAY))} coulombs", "F"),
        ("12", f"at {say_digits(D.e_cell, 2)} volts, can deliver up to about {rounded(D.work_per_mol_e)} kilojoules",
         f"F·E = {D.work_per_mol_e:.2f} kJ"),
        ("12", f"Our reaction moves {integer_words(D.n)} moles of electrons", "n = 2"),
        ("12", f"Two times {rounded(D.work_per_mol_e)}: about {rounded(D.n * D.work_per_mol_e)} kilojoules",
         f"nFE = {D.n * D.work_per_mol_e:.2f} kJ"),
        ("13", f"the supply must exceed {say_digits(em.SUPPLY.minimum, 2)} volts", "E_applied > E°cell"),
        ("14", f"{em.WATER.ratio:.0f}".replace("2", "twice") + " as fast", "H₂ : O₂ = 2 : 1"),
        ("14", f"{integer_words(em.WATER.h2)} molecules of hydrogen for every {integer_words(em.WATER.o2)} of oxygen",
         "2H₂O → 2H₂ + O₂"),
        ("16", f"silver at plus {say_digits(C.e_cathode, 2)} volts", "E°(Ag⁺/Ag)"),
        ("16", f"magnesium at {say_digits(C.e_anode, 2)}", "E°(Mg²⁺/Mg)"),
        ("16", f"the cell gives {say_digits(C.e_cell, 2)} volts", "0.80 − (−2.37)"),
        ("17", f"{say_digits(D.e_cell, 2)} volts here", "E° recap"),
        ("17", f"Where do those {say_digits(D.e_cell, 2)} volts come from", "teaser"),
        ("17", "part two", "next episode"),
    ]


def claims() -> list[tuple[str, str, bool, str]]:
    """(scene, phrase, holds?, why): qualitative statements checked against the model."""
    D, R, N = em.DANIELL, em.RUN, em.NO_BRIDGE
    ps = [k / 60 for k in range(61)]
    return [
        ("02", "and it shrinks", em.SWAP.zn_ion < em.SWAP.zn_atom, "74 pm < 134 pm"),
        ("02", "becomes a neutral copper atom", em.SWAP.cu_charge_after == 0, "+2 − 2"),
        ("02", "Electrons are never created or destroyed", all(R.electrons_moved(p) == 2 * (R.zinc_ions(p) - R.zn_start) for p in ps),
         "electron bookkeeping"),
        ("03", "each wrapped in water molecules", em.HYDRATION_NUMBER == 6, "hexaaqua"),
        ("03", "the blue slowly fades", em.BEAKER.blue(1) < em.BEAKER.blue(0), "Cu²⁺ consumed"),
        ("03", "its Gibbs energy goes down", D.dg < 0, "ΔG° < 0"),
        ("04", "The solution warms", em.BEAKER.temperature(1) > em.BEAKER.t_start, "the beaker warms"),
        ("05", "From zinc to copper", D.e_cathode > D.e_anode, "electrons flow to the higher potential"),
        ("07", "a copper atom is slightly lighter than a zinc atom", em.MOLAR_MASS["Cu"] < em.MOLAR_MASS["Zn"], "63.55 < 65.38"),
        ("07", "for every copper atom that lands",
         all(R.zinc_ions(p) - R.zn_start == R.cu_start - R.copper_ions(p) for p in ps), "1 : 1"),
        ("08", "The current falls to zero", N.current(N.dead_by) < 0.01, "I → 0"),
        ("08", "builds a voltage that opposes the cell", N.opposing(N.dead_by) > 0.99 * D.e_cell, "V_opp → E"),
        ("09", "Both solutions stay almost exactly neutral", all(R.neutral_left(p) and R.neutral_right(p) for p in ps),
         "charge bookkeeping"),
        ("10", "a slow, steady drift", em.METAL_DRIFT.drift < 0.2 * em.METAL_DRIFT.speed, "drift ≪ thermal"),
        ("10", "positive ions one way, negative ions the other",
         em.ION_DRIFT.net_shift(em.ION_DRIFT.duration)[0] > 0 > em.ION_DRIFT.net_shift(em.ION_DRIFT.duration)[1], "drift signs"),
        ("11", "Copper's is higher, zinc's is lower", D.e_cathode > D.e_anode, "+0.34 > −0.76"),
        ("12", "A positive cell voltage means a negative delta G", D.e_cell > 0 > D.dg, "ΔG = −nFE"),
        ("13", "We're pushing the reaction uphill", em.SUPPLY.dg_driven > 0, "ΔG > 0 for the driven reaction"),
        ("15", "In a galvanic cell, the anode is negative", em.SIGNS[("galvanic", "anode")] == "-", "sign table"),
        ("15", "the anode is wired to the positive terminal", em.SIGNS[("electrolytic", "anode")] == "+", "sign table"),
        ("15", "The anode is always where oxidation happens", em.REACTION["anode"] == "oxidation", "definition"),
        ("16", "Magnesium is on the left, so it's the anode", em.CHALLENGE.anode == "Mg", "notation order"),
        ("17", "why does the reading change", round(em.TEASER.e, 2) != round(D.e_cell, 2), "Nernst preview"),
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
