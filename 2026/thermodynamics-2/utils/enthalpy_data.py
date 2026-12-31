"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.enthalpy_data``
recomputes each quoted number from ``utils.enthalpy_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed``
and ``kj`` helpers, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

import re

from utils import enthalpy_models as em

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


def fixed(value: float, decimals: int = 0) -> str:
    """On-screen number with exactly the digits the narrator says."""
    out = f"{value:.{decimals}f}"
    return "0" + out[2:] if out.startswith("-0") and float(out) == 0 else out


def say(value: float, decimals: int = 0) -> str:
    """A number as spoken, digit by digit after the point: 393.5 → 'three hundred and ninety-three point five'.

    Refuses to round silently: the value must already have at most ``decimals`` places."""
    if abs(value * 10 ** decimals - round(value * 10 ** decimals)) > 1e-6:
        raise ValueError(f"{value} would be spoken with only {decimals} decimals")
    text = fixed(abs(value), decimals)
    whole, _, frac = text.partition(".")
    words = integer_words(int(whole))
    if frac and int(frac):
        words += " point " + " ".join(_ONES[int(d)] for d in frac.rstrip("0"))
    return ("minus " if value < 0 else "") + words


def rounded(value: float, decimals: int = 0) -> str:
    """Say a value rounded to ``decimals`` places (the narration adds 'about' itself)."""
    return say(round(value, decimals), decimals)


def kj(value: float, decimals: int = 1, signed: bool = True) -> str:
    """On-screen energy: '−110.5 kJ', '+566.0 kJ'."""
    v = round(value, decimals)
    sign = ("+" if v > 0 else "−" if v < 0 else "") if signed else ("−" if v < 0 else "")
    return f"{sign}{fixed(abs(v), decimals)} kJ"


def mixed_tex(value: float) -> str:
    """A whole or half amount as TeX: 1.5 → '1\\tfrac12', 0.5 → '\\tfrac12', 2 → '2'."""
    whole, half = int(value), round((value - int(value)) * 2)
    if half not in (0, 1) or abs(value - whole - half / 2) > 1e-9:
        raise ValueError(f"{value} is not a whole or half amount")
    if not half:
        return str(whole)
    return (str(whole) if whole else "") + r"\tfrac12"


def kj_tex(value: float, decimals: int = 1, signed: bool = True, unit: bool = True) -> str:
    """The same energy as TeX: '-110.5\\,\\mathrm{kJ}'."""
    v = round(value, decimals)
    sign = ("+" if v > 0 else "-" if v < 0 else "") if signed else ("-" if v < 0 else "")
    return f"{sign}{fixed(abs(v), decimals)}" + (r"\,\mathrm{kJ}" if unit else "")


# ---------------------------------------------------------------------------
# Spoken numbers, scene by scene
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str, str]]:
    """(scene, phrase, why): every number phrase that must appear in that scene's narration."""
    c, d, k, wi, b = em.CARBON, em.DH_DU, em.CALORIMETER, em.WATER_IRON, em.BOMB_CUP
    h, bd, bh, hcl = em.HEATING, em.BUILDING, em.BORN_HABER, em.HCL
    floor = ["ground floor", "first", "second", "third", "fourth", "fifth"]
    return [
        ("01", "part two", "the series part"),
        ("04", f"gives out {say(-d.q_p)} kilojoules as heat", "q_p = −100 kJ"),
        ("04", f"delta H is {say(d.dh)} kilojoules", "ΔH = q_p"),
        ("04", f"another {say(-d.w)} kilojoules of work", "w = −5 kJ"),
        ("04", f"{say(-d.q_p).capitalize()} left as heat, and {say(-d.w)} left as work", "the two exits"),
        ("04", f"Delta U is {say(d.du)} kilojoules", "ΔU = −105 kJ"),
        ("04", f"makes {say(d.dn_gas)} extra moles of gas", "Δn_g = 2"),
        ("04", f"roughly {rounded(d.push)} kilojoules", f"2RT = {d.push:.2f} kJ"),
        ("05", f"Say it's {say(k.heat_capacity)} kilojoules per kelvin", "C = 8 kJ/K"),
        ("05", f"by {say(k.rise, 1)} kelvin", "ΔT = 1.5 K"),
        ("05", f"{say(k.heat_capacity).capitalize()} times {say(k.rise, 1)}", "C × ΔT"),
        ("05", f"gained {say(k.q_cal)} kilojoules", "q_cal = +12 kJ"),
        ("05", f"gave out {say(-k.q_reaction)} kilojoules as heat", "q_rxn = −12 kJ"),
        ("06", f"same {say(wi.energy_kj, 2)} kilojoules", "the energy given"),
        ("06", f"{say(wi.mass_g / 1000)} kilogram of water", "1 kg"),
        ("06", f"warms by just {say(wi.water_rise)} kelvin", f"water ΔT = {wi.water_rise:.2f}"),
        ("06", f"by about {rounded(wi.iron_rise)}", f"iron ΔT = {wi.iron_rise:.2f}"),
        ("06", f"about {rounded(wi.ratio)} times smaller", f"c ratio {wi.ratio:.2f}"),
        ("07", f"about {integer_words(-round(b.q_v))} kilojoules come out", f"q_V = {b.q_v:.2f}"),
        ("07", f"At constant pressure, {integer_words(-round(b.q_p))}", f"q_p = {b.q_p:.1f}"),
        ("07", f"about {rounded(b.gap)} kilojoule more", f"gap {b.gap:.2f}"),
        ("08", f"climbs to {say(h.t_melt)} degrees", "melting point"),
        ("08", f"about {rounded(h.fusion)} kilojoules for water", f"Δ_fusH = {h.fusion}"),
        ("08", f"warms to {say(h.t_boil)} degrees", "boiling point"),
        ("08", f"about {rounded(h.vaporisation)} kilojoules per mole", f"Δ_vapH = {h.vaporisation}"),
        ("08", f"nearly {rounded(h.ratio)} times the melting step", f"ratio {h.ratio:.2f}"),
        ("09", f"releases {say(em.WATER_STATES.gap)} kilojoules per mole more", "liquid vs vapour"),
        ("09", f"same {say(em.ARGON.dt)} kelvin rise", "ΔT = 1 K"),
        ("09", f"about {rounded(em.ARGON.extra, 1)} joules", f"R = {em.ARGON.extra:.3f}"),
        ("10", f"Start on the {floor[bd.start]}", "start floor"),
        ("10", f"finish on the {floor[bd.finish]}", "finish floor"),
        ("10", f"climb to the {floor[bd.detour_top]} floor, then walk down {say(bd.detour_top - bd.finish)}", "detour"),
        ("10", f"Both end {say(bd.change(bd.lift))} floors up", "same change"),
        ("11", f"releases {say(-c.burn_graphite, 1)} kilojoules per mole", "C → CO₂"),
        ("11", f"releasing {say(-c.burn_co)} kilojoules per mole", "CO → CO₂"),
        ("11", f"{say(-c.burn_graphite, 1)}, less {say(-c.burn_co)}, leaves {say(-c.missing, 1)}", "the subtraction"),
        ("11", f"is {say(c.missing, 1)} kilojoules per mole", "the answer"),
        ("12", f"about {rounded(em.FORMATION['C(diamond)'])} kilojoules higher", "diamond +1.9"),
        ("12", f"at {say(em.T_STD, 2)} kelvin", "table temperature"),
        ("12", f"about {integer_words(round(em.METHANE.dh))} kilojoules per mole", f"ΔcH = {em.METHANE.dh:.1f}"),
        ("13", f"{say(em.MORSE.depth)} kilojoules per mole for hydrogen", "H–H"),
        ("13", f"costs {say(hcl.cost)} kilojoules", "679 in"),
        ("13", f"releases {say(hcl.release)}", "864 out"),
        ("13", f"about {say(hcl.dh)} kilojoules", "−185"),
        ("14", f"release {integer_words(-round(bh.formation))} kilojoules per mole", f"Δ_fH = {bh.formation}"),
        ("14", f"about {integer_words(round(bh.atomise_na))}", f"atomise Na {bh.atomise_na}"),
        ("14", f"about {say(bh.atomise_cl)} more", "½ Cl₂"),
        ("14", f"a big bill, {say(bh.ionise_na)}", "ionisation"),
        ("14", f"give back about {integer_words(-round(bh.electron_gain_cl))}", f"EA {bh.electron_gain_cl}"),
        ("14", f"land {integer_words(-round(bh.formation))} below the start", "formation"),
        ("14", f"release {say(-bh.lattice_formation)} kilojoules", "lattice from the cycle"),
        ("14", f"is {say(bh.lattice_formation)}", "lattice formation sign"),
        ("14", f"is plus {say(bh.lattice_dissociation)}", "lattice dissociation sign"),
        ("15", f"delta H of {say(em.CO_BURN.dh)} kilojoules per mole", "CO combustion"),
        ("15", f"{say(em.CHALLENGE.reactants[0][0])} moles of carbon dioxide", "2CO₂"),
        ("15", f"{say(em.CHALLENGE.products[0][0])} moles of carbon monoxide", "2CO"),
        ("15", f"{say(em.CHALLENGE.products[1][0])} mole of oxygen", "O₂"),
        ("15", f"flips to plus {say(em.CO_BURN.reversed().dh)}", "reversed"),
        ("15", f"plus {say(em.CHALLENGE.dh)} kilojoules", "doubled"),
    ]


def claims() -> list[tuple[str, str, bool, str]]:
    """(scene, phrase in the narration, model condition, why): qualitative statements the model must support."""
    c, d, b, h = em.CARBON, em.DH_DU, em.BOMB_CUP, em.HEATING
    return [
        ("01", "Some carbon goes all the way to carbon dioxide", dict(em.FLAME_MIX)["CO₂"] > 0, "the flame makes a mixture"),
        ("02", "It rises.", em.ROOM.v2 > em.ROOM.v1, "more gas → bigger volume at constant p, T"),
        ("02", "Some energy left as work", em.ROOM.w < 0, "w < 0 for the expanding products"),
        ("04", "Delta U counts everything that left", d.du < d.dh < 0, "ΔU more negative than ΔH"),
        ("05", "If the reaction releases energy, the calorimeter warms", em.CALORIMETER.q_reaction < 0 < em.CALORIMETER.q_cal,
         "q_rxn = −q_cal"),
        ("06", "The iron, by about", em.WATER_IRON.iron_rise > em.WATER_IRON.water_rise, "iron warms more"),
        ("07", "about one kilojoule more comes out as heat", b.q_p < b.q_v < 0 and b.dn_gas < 0,
         "the gas shrinks: |q_p| > |q_V|"),
        ("08", "and then it stops", h.temperature(h.edges[1] + 1) == h.temperature(h.edges[2] - 1) == 0, "the plateau"),
        ("08", "for much longer", h.vaporisation > h.fusion, "the boiling plateau is longer"),
        ("09", "Liquid water and water vapour sit on different floors", em.WATER_STATES.liquid < em.WATER_STATES.vapour,
         "liquid is the lower floor"),
        ("09", "The piston.", em.ARGON.q_piston > em.ARGON.q_rigid, "C_p > C_v"),
        ("10", "Neither.", em.BUILDING.change(em.BUILDING.lift) == em.BUILDING.change(em.BUILDING.detour), "same rise"),
        ("11", "Both journeys end on the same floor", em.CO_BURN.products == ((1, "CO₂(g)"),), "both end on CO₂"),
        ("12", "For carbon, that's graphite", em.FORMATION["C(graphite)"] == 0, "graphite is the zero"),
        ("12", "The products sit far below the reactants", em.METHANE.end < em.METHANE.start, "exothermic"),
        ("12", "delta H flips its sign", em.METHANE.reversed().dh == -em.METHANE.dh, "reverse"),
        ("13", "It costs energy.", em.MORSE.energy(10.0) > em.MORSE.energy(em.MORSE.r_e), "separated atoms are higher"),
        ("13", "More comes out than went in", em.HCL.release > em.HCL.cost, "864 > 679"),
        ("14", "We're now far above where we started", em.BORN_HABER.bill > 0, "the peak of the climb"),
        ("14", "Still uphill.", em.BORN_HABER.levels[4] > 0, "after electron gain the ions are still above the start"),
        ("15", "Uphill on the map", em.CHALLENGE.dh > 0, "endothermic"),
        ("16", "diamond sits slightly above graphite", em.DIAMOND_TO_GRAPHITE < 0, "diamond → graphite downhill"),
        ("16", "Ice melting in a warm room absorbs energy", h.fusion > 0, "fusion is endothermic"),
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
    print(f"enthalpy_data: {len(numbers)} spoken numbers, {len(statements)} claims — "
          f"{'all OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
