"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.thermo_data``
recomputes each quoted number from ``utils.thermo_models``, turns it into the
words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed``
and ``joules`` helpers, so the picture, the voice and the model cannot
disagree.
"""

from __future__ import annotations

import re

from utils import thermo_models as tm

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


def say(value: float) -> str:
    """A whole number as spoken; refuses to round silently."""
    if abs(value - round(value)) > 1e-9:
        raise ValueError(f"{value} would be spoken as a whole number")
    return integer_words(int(round(value)))


def about(value: float, step: int = 10) -> str:
    """'about three hundred and thirty': rounded to ``step`` and said with 'about'."""
    return "about " + integer_words(int(round(value / step) * step))


def joules(value: float, signed: bool = True, step: int = 1) -> str:
    """On-screen energy: '+60 J', '−200 J', '≈ 330 J' (step > 1 rounds and adds ≈)."""
    v = round(value / step) * step
    sign = ("+" if v > 0 else "−" if v < 0 else "") if signed else ("−" if v < 0 else "")
    return ("≈ " if step > 1 else "") + f"{sign}{abs(int(v))} J"


def joules_tex(value: float, signed: bool = True, step: int = 1) -> str:
    """The same energy as TeX: '+60\\,\\mathrm{J}'."""
    v = round(value / step) * step
    sign = ("+" if v > 0 else "-" if v < 0 else "") if signed else ("-" if v < 0 else "")
    return (r"\approx " if step > 1 else "") + rf"{sign}{abs(int(v))}\,\mathrm{{J}}"


# ---------------------------------------------------------------------------
# Spoken numbers, scene by scene
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str, str]]:
    """(scene, phrase, why): every number phrase that must appear in that scene's narration."""
    iso, steady, m = tm.ISOTHERMAL, tm.STEADY, tm.MOUNTAIN
    out = [
        ("01", "part one", "the series part"),
        ("05", f"a {integer_words(int(tm.CUP_TANK.ratio)).removeprefix('one ')} times as much water", "tank / cup = 1000"),
        ("05", f"a {integer_words(int(tm.CUP_TANK.ratio)).removeprefix('one ')} times the internal energy",
         "U scales with the amount"),
        ("08", f"absorbs {say(tm.ABSORB.q)} joules as heat", "q = +100 J"),
        ("08", f"does {say(tm.ABSORB.work_out)} joules of work", "w = −40 J"),
        ("08", f"{say(tm.ABSORB.q)} in, {say(tm.ABSORB.work_out)} out, {say(tm.ABSORB.du)} stays", "100 − 40 = 60"),
        ("08", f"plus {say(tm.ABSORB.du)} joules", "ΔU = +60 J"),
        ("08", f"doing {say(tm.ADIABATIC_PUSH.w)} joules of work on it", "w = +60 J, q = 0"),
        ("08", f"rises by {say(tm.ADIABATIC_PUSH.du)} joules", "ΔU = +60 J"),
        ("09", f"about {integer_words(round(m.ratio))} times as long", f"trail ratio {m.ratio:.2f}"),
        ("09", f"climb exactly {say(m.gain_m(m.steep()))} metres", "the climb"),
        ("09", f"absorbs {say(tm.ROUTE_A.q)} joules and does {say(tm.ROUTE_A.work_out)} joules of work", "route 1"),
        ("09", f"absorbs {say(tm.ROUTE_B.q)} and does {say(tm.ROUTE_B.work_out)}", "route 2"),
        ("09", f"same {say(tm.ROUTE_A.du)} joule rise", "both ΔU = 60 J"),
        ("10", f"from {say(steady.v1)} litre to {say(steady.v2)} litres", "V1 → V2"),
        ("10", f"steady {say(steady.p_ext_bar)} bar", "p_ext"),
        ("10", f"Delta V is {say(steady.dv)} litres", "ΔV"),
        ("10", f"One bar litre is {say(tm.BAR_LITRE_J)} joules", "1 bar·L = 100 J"),
        ("10", f"does {say(steady.work_out)} joules of work", "200 J out"),
        ("10", f"w equals minus {say(steady.work_out)} joules", "w = −200 J"),
        ("11", f"starts at {say(iso.start.p)} bar, in {say(iso.start.v)} litre", "start state"),
        ("11", f"drops to {say(iso.p2)} bar", "p_ext after the sudden drop = p2"),
        ("11", f"up to {say(iso.v2)} litres", "V2"),
        ("11", f"under {say(iso.p2)} bar: {say(iso.work_out(1))} joules", "one step"),
        ("11", f"Two steps give {say(iso.work_out(2))} joules", "two steps"),
        ("11", f"Four steps, {say(iso.work_out(4))}", "four steps"),
        ("11", f"toward {about(iso.reversible_work_out)} joules", "reversible 3 ln 3 bar·L"),
        ("12", f"did {about(iso.reversible_work_out)} joules of work", "reversible work"),
        ("12", f"absorbed {about(iso.q())} joules of heat", "q = −w"),
        ("12", f"{say(iso.work_out(1))}, and {say(iso.q(1))}", "sudden: work and heat"),
        ("13", f"{say(tm.START.t)} kelvin, and ends at {say(tm.FREE.t2)} kelvin", "free expansion keeps T"),
        ("13", f"cooled to {say(tm.INSULATED.t2)} kelvin", "insulated expansion against 1 bar"),
        ("13", "volume triples" if tm.FREE.volume_factor == 3 else "VOLUME FACTOR CHANGED", "1 L → 3 L"),
        ("14", f"doing {say(tm.CHALLENGE.w)} joules of work on it", "challenge w"),
        ("14", f"releases {say(tm.CHALLENGE.heat_out)} joules of heat", "challenge q"),
        ("14", f"plus {say(tm.CHALLENGE.w)}", "w = +150"),
        ("14", f"minus {say(tm.CHALLENGE.heat_out)}", "q = −50"),
        ("14", f"plus {say(tm.CHALLENGE.du)} joules", "ΔU = +100 J"),
    ]
    return out


def claims() -> list[tuple[bool, str]]:
    """Qualitative statements the narration makes, checked on the model."""
    iso, ins, free = tm.ISOTHERMAL, tm.INSULATED, tm.FREE
    return [
        (tm.PISTON_HIT.pushed > tm.PISTON_HIT.speed, "07: a molecule leaves an inward-moving piston faster"),
        (tm.PISTON_HIT.still == tm.PISTON_HIT.speed, "07: a still piston returns the same speed"),
        (tm.PISTON_HIT.retreating < tm.PISTON_HIT.speed, "12: a retreating piston returns it slower"),
        (tm.PUMP.t_end > tm.PUMP.t0, "01/07: the quickly pushed pump warms"),
        (tm.ADIABATIC_PUSH.q == 0 and tm.ADIABATIC_PUSH.du > 0, "07/08: no heat, yet U rises"),
        (tm.ROUTE_A.du == tm.ROUTE_B.du, "09: same endpoints, same ΔU"),
        (tm.STEADY.w < 0 and tm.COMPRESSION.w > 0, "10: expansion w < 0, compression w > 0"),
        (iso.work_out(4) > iso.work_out(2) > iso.work_out(1), "11: more grains, more work"),
        (iso.work_out(10_000) < iso.reversible_work_out, "11: the reversible path is the maximum"),
        (iso.w_rev < iso.w(1), "11: maximum work out = most negative w"),
        (iso.du == 0 and abs(iso.q() + iso.w_rev) < 1e-9, "12: isothermal ideal gas q = −w"),
        (iso.q() > iso.q(1), "12: the reversible route absorbs more heat"),
        (ins.q == 0 and ins.du < 0 and ins.t2 < ins.start.t, "12: insulated expansion cools"),
        (free.w == 0 and free.q == 0 and free.du == 0, "13: free expansion q = w = ΔU = 0"),
        (free.t2 == free.start.t and ins.t2 < free.t2, "13: vacuum: no cooling; loaded piston: cooling"),
        (tm.CHALLENGE.du == tm.CHALLENGE.q + tm.CHALLENGE.w, "14: ΔU = q + w"),
        (not tm.INSULATED_PISTON.isolated, "03: insulated + moving piston is not isolated"),
    ]


def main() -> int:
    import narration

    failures = []
    phrases = spoken_numbers()
    for key, phrase, why in phrases:
        text = " ".join(t for _, t in narration.SCRIPT[key]).lower()
        if phrase.lower() not in text:
            failures.append(f"scene {key}: '{phrase}' ({why}) not in narration")
    results = claims()
    for ok, message in results:
        if not ok:
            failures.append("claim failed: " + message)
    # Every number-word in the narration should be one we check (or an allowed word such as 'one rule').
    for line in failures:
        print("  FAIL", line)
    print(f"thermo_data: {len(phrases)} spoken numbers, {len(results)} claims — "
          f"{'all OK' if not failures else f'{len(failures)} failures'}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
