"""A check on every number the narrator says, and every claim the lesson makes (Part 4).

Nothing in this module imports Manim. ``python -m utils.electrolysis_data``
recomputes each quoted number from ``utils.electrolysis_models``, turns it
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


def spoken_numbers() -> list[tuple[str, str, str]]:
    P, W, C, S, F, X = em.PLATING, em.WATER, em.COUNT, em.SECOND, em.FILM, em.EFFICIENCY
    E = em.E_STD
    ex = lambda v: sci(v)
    e_m, e_x = ex(em.E_CHARGE)
    n_m, n_x = ex(em.AVOGADRO)
    r_m, r_x = ex(C.per_second)
    return [
        ("01", f"Run {integer_words(int(P.current))} amperes", "worked current"),
        ("01", f"for {integer_words(int(P.minutes))} minutes", "worked time"),
        ("02", f"above {say_digits(em.REVERSE.e_cell, 2)} volts", "Daniell E°"),
        ("02", f"plus {say_digits(em.REVERSE.e_cell, 2)} volts", "forward E"),
        ("02", f"delta G is {integer_words(em.REVERSE.dg_forward)} kilojoules", "ΔG° = −nFE°"),
        ("04", f"above {integer_words(em.MOLTEN.melt_c)} degrees Celsius", "NaCl melts"),
        ("05", f"Sodium: {say_digits(E['Na'], 2)} volts", "E°(Na⁺/Na)"),
        ("05", f"Water: {say_digits(E['water_red'], 2)} volts", "E°(H₂O/H₂)"),
        ("05", f"{say_digits(E['O2'], 2)} volts, against {say_digits(E['Cl2'], 2)} for chlorine", "E°(O₂), E°(Cl₂)"),
        ("07", f"about {integer_words(round(W.dg))} kilojoules of Gibbs energy", "ΔG° water"),
        ("07", f"{integer_words(W.electrons)} moles of electrons", "n"),
        ("07", f"minimum is about {rounded(W.e_rev, 2)} volts", "E_rev"),
        ("07", f"run at {rounded(W.e_rev, 2)} volts", "E_rev"),
        ("07", f"Stack them up: {rounded(W.e_rev, 2)}, plus about {say_digits(W.overpotential, 2)}, plus "
               f"{say_digits(W.ohmic, 2)}. About {say_digits(W.operating, 2)} volts", "voltage stack"),
        ("07", f"about {rounded(W.e_tn, 2)} volts, the thermoneutral voltage", "E_tn"),
        ("08", f"{power_words(round(e_m, 3), 3, e_x)} coulombs", "e"),
        ("08", f"{power_words(round(n_m, 3), 3, n_x)}", "N_A"),
        ("08", f"about {integer_words(int(em.FARADAY))} coulombs", "F"),
        ("08", f"about {power_words(round(r_m, 2), 2, r_x)} electrons", "1/e"),
        ("08", f"at {integer_words(int(C.phone_current))} ampere for an hour moves {integer_words(int(C.phone_charge))} coulombs",
         "phone charge"),
        ("08", f"about {rounded(C.phone_moles, 3)} moles of electrons", "phone moles"),
        ("09", f"In {year_words(em.FARADAY_LAWS_YEAR)}, Michael Faraday", "Faraday's laws"),
        ("10", f"Send {integer_words(S.electrons_sent)} electrons", "same charge"),
        ("10", f"about {say(S.shown('Ag'), 1)} grams of silver", "M/z Ag"),
        ("10", f"{say(S.shown('Cu'), 1)} grams of copper", "M/z Cu"),
        ("10", f"only {say_digits(S.shown('Al'), 1)} grams of aluminium", "M/z Al"),
        ("10", f"in {year_words(em.SILVER_AMPERE.year)}", "international ampere"),
        ("10", f"deposits {say_digits(round(em.SILVER_AMPERE.mg_per_coulomb, 3), 3)} milligrams of silver", "1.118 mg/C"),
        ("11", f"{integer_words(int(P.current)).capitalize()} amperes, for {integer_words(int(P.minutes))} minutes", "givens"),
        ("11", f"{integer_words(int(P.minutes))} times {integer_words(em.SECONDS_PER_MINUTE)} is "
               f"{integer_words(int(P.seconds))} seconds", "t"),
        ("11", f"{integer_words(int(P.charge)).capitalize()} coulombs", "Q = It"),
        ("11", f"about {rounded(P.mol_e, 4)} moles of electrons", "n_e"),
        ("11", f"half as many moles of copper: about {rounded(P.mol_metal, 4)}", "n_Cu"),
        ("11", f"Multiply by {say(P.molar_mass, 2)} grams per mole", "M_Cu"),
        ("11", f"About {say_digits(round(P.mass, 3), 3)} grams of copper", "m"),
        ("12", f"{say_digits(round(P.mass, 3), 3)} grams at {integer_words(int(P.minutes))} minutes", "the answer"),
        ("12", f"At {integer_words(int(em.CHALLENGE.current))} amperes", "challenge"),
        ("12", f"{integer_words(int(em.CHALLENGE.minutes)).capitalize()} minutes. Same charge", "challenge answer"),
        ("12", f"at {integer_words(int(em.SLOW.current))} ampere, {integer_words(int(em.SLOW.minutes))} minutes", "slow"),
        ("13", f"our {say_digits(round(P.mass, 3), 3)} grams over {integer_words(int(F.area))} square centimetres", "film"),
        ("13", f"density is {say(F.density, 2)} grams per cubic centimetre", "ρ(Cu)"),
        ("13", f"about {rounded(F.thickness_um, 1)} micrometres", "d"),
        ("14", f"Follow {integer_words(X.units)} units", "charge units"),
        ("14", f"{integer_words(X.to_copper).capitalize()} make copper. {integer_words(X.to_hydrogen).capitalize()} make hydrogen",
         "split"),
        ("14", f"Here, {integer_words(round(100 * X.eta))} percent", "η_F"),
        ("14", f"{say_digits(X.eta, 2)} times {say_digits(round(P.mass, 3), 3)}. About "
               f"{say_digits(round(X.actual, 3), 3)} grams", "m_actual"),
        ("14", f"at {say_digits(W.operating, 2)} volts, doing a {rounded(W.e_rev, 2)} volt job", "voltage efficiency"),
        ("14", f"about {integer_words(round(100 * W.voltage_efficiency))} percent", "1.23 / 1.83"),
        ("15", f"One {integer_words(int(em.CAN.grams))} gram drink can", "can mass"),
        ("15", f"about {integer_words(em.CAN.charge_rounded)} coulombs", "can charge"),
        ("15", f"at {integer_words(int(em.CAN.smelter_amps))} amperes", "smelter current"),
        ("16", f"{integer_words(int(P.current)).capitalize()} amperes for {integer_words(int(P.minutes))} minutes: "
               f"{say_digits(round(P.mass, 3), 3)} grams of copper", "recap"),
    ]


def claims() -> list[tuple[str, str, bool, str]]:
    P, W, S, F, X, K = em.PLATING, em.WATER, em.SECOND, em.FILM, em.EFFICIENCY, em.COMPETITION
    return [
        ("02", "Now the electrons flow the other way", em.REVERSE.wins, "supply > E°cell"),
        ("02", "Backwards, both signs flip", em.REVERSE.e_back < 0 < em.REVERSE.dg_back, "ΔG and E swap sign"),
        ("03", "The signs flip, but the names never do",
         em.POLARITY["galvanic"]["anode"] == "−" and em.POLARITY["electrolytic"]["anode"] == "+", "polarity"),
        ("04", "double the sodium step", em.MOLTEN.factor == 2 and em.MOLTEN.balanced(), "electron balance"),
        ("04", "Two sodium chloride become two sodium, plus one chlorine",
         em.MOLTEN.overall()[0] == em.MOLTEN.overall()[1], "2NaCl → 2Na + Cl₂"),
        ("05", "The less negative one wins", K.cathode_winner == "water", "cathode: water"),
        ("05", "On potentials alone, oxygen should win", K.anode_on_potential == "O2", "E°(O₂) < E°(Cl₂)"),
        ("05", "So in concentrated brine, chlorine wins", K.anode_in_brine == "Cl2", "O₂ overpotential"),
        ("06", "four hydrogen and two oxygen, on both sides", W.atoms_balance(), "atoms"),
        ("06", "They make two hydrogen molecules, and one oxygen molecule", W.electrons_balance(), "4 e⁻"),
        ("06", "twice as fast", W.volume_ratio == 2, "2 : 1"),
        ("07", "Neither one changes the floor", round(W.e_rev, 2) < W.operating, "E_rev fixed by ΔG"),
        ("07", "so the cell neither warms nor cools", W.e_rev < W.e_tn < W.operating, "E_tn between"),
        ("09", "Double the charge, and you double the copper", em.FIRST.atoms(4) == 2 * em.FIRST.atoms(2), "m ∝ Q"),
        ("10", "Silver needs one per atom: six atoms", S.atoms("Ag") == 6, "z = 1"),
        ("10", "Copper needs two: three atoms", S.atoms("Cu") == 3, "z = 2"),
        ("10", "Aluminium needs three: just two atoms", S.atoms("Al") == 2, "z = 3"),
        ("10", "proportional to M over z", S.heaviest == "Ag", "equivalent mass"),
        ("11", "The scale agrees", round(round(P.mol_metal, 6) * P.molar_mass, 3) == round(P.mass, 3), "rounding"),
        ("12", "climbs twice as steeply", math.isclose(em.Deposit(current=4.0).rate_g_per_min,
                                                         2 * P.rate_g_per_min), "slope ∝ I"),
        ("12", "Only the charge matters", math.isclose(em.CHALLENGE.mass, P.mass) and math.isclose(em.SLOW.mass, P.mass),
         "same Q"),
        ("13", "merge into a continuous film", em.NUCLEATION.islands(1.0) == 1, "coalescence"),
        ("13", "rough, branching crystals sprout", em.GROWTH.roughness("branching") > 3 * em.GROWTH.roughness("compact"),
         "DLA"),
        ("13", "roughly a quarter of the width of a human hair", abs(F.hair_fraction - 0.25) < 0.01, "17.6 / 70"),
        ("14", "about a fifth of its charge", math.isclose(X.chrome, 0.2), "hard chrome"),
        ("15", "in about half a second", abs(em.CAN.seconds - 0.5) < 0.05, "Q / I"),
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
    print(f"electrolysis_data: {len(numbers)} spoken numbers, {len(statements)} claims — "
          f"{'all OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
