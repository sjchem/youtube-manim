"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.entropy_data``
recomputes each quoted number from ``utils.entropy_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed``
and ``signed`` helpers, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

import math
import re

from utils import entropy_models as em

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


def signed(value: float, decimals: int = 0) -> str:
    """On-screen signed number with a true minus: '+0.5', '−1.5'."""
    v = round(value, decimals)
    sign = "+" if v > 0 else "−" if v < 0 else ""
    return f"{sign}{fixed(abs(v), decimals)}"


def signed_tex(value: float, decimals: int = 0) -> str:
    v = round(value, decimals)
    sign = "+" if v > 0 else "-" if v < 0 else ""
    return f"{sign}{fixed(abs(v), decimals)}"


def power_tex(mantissa: float | None, exponent: int, decimals: int = 2) -> str:
    """'1.27\\times10^{30}' or '10^{30}'."""
    if mantissa is None:
        return rf"10^{{{exponent}}}"
    return rf"{fixed(mantissa, decimals)}\times10^{{{exponent}}}"


def mantissa(value: float) -> tuple[float, int]:
    exponent = int(math.floor(math.log10(abs(value))))
    return value / 10 ** exponent, exponent


# ---------------------------------------------------------------------------
# Spoken numbers, scene by scene
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str, str]]:
    """(scene, phrase, why): every number phrase that must appear in that scene's narration."""
    four, hundred, F, Rv = em.FOUR, em.HUNDRED, em.FUSION, em.RESERVOIRS
    Q, K = em.EQUILIBRIUM, em.KILN
    k_m, k_e = mantissa(em.K_B)
    na_m, na_e = mantissa(em.N_A)
    return [
        ("01", "part three", "the series part"),
        ("02", f"{say(em.FUSION_KJ, 2)} kilojoules per mole", "ΔH_fus = 6.01 kJ/mol"),
        ("03", f"{integer_words(four.n)} gas molecules", "four molecules"),
        ("03", "One molecule has two choices", "2¹"),
        ("03", f"Two molecules have {integer_words(em.Counting(2).total)} arrangements", "2² = 4"),
        ("03", f"two times two times two times two: {integer_words(four.total)}", "2⁴ = 16"),
        ("03", f"Watch all {integer_words(four.total)} appear", "16 arrangements"),
        ("03", f"All four on the left: just {integer_words(four.ways(4))} arrangement", "C(4,4) = 1"),
        ("03", f"Three and one: {integer_words(four.ways(3))}", "C(4,3) = 4"),
        ("03", f"Two and two: {integer_words(four.ways(2))} arrangements", "C(4,2) = 6"),
        ("04", f"With {integer_words(em.TWENTY.n)} molecules", "N = 20"),
        ("04", f"two to the power {integer_words(hundred.n)} arrangements", "2¹⁰⁰"),
        ("04", f"one followed by {integer_words(hundred.magnitude)} zeros", f"2¹⁰⁰ = {hundred.total:.3e}"),
        ("04", f"one chance in ten to the {integer_words(hundred.magnitude)}", f"P = {hundred.p_all_left:.2e}"),
        ("04", f"about {integer_words(round(na_m))} times ten to the {integer_words(na_e)}", "N_A ≈ 6 × 10²³"),
        ("05", f"A {integer_words(em.EXPANSION.n)} molecules".replace("A one hundred", "A hundred"), "100 molecules"),
        ("05", f"settles near {integer_words(em.EXPANSION.n // 2)}", "half of 100"),
        ("06", f"Three and one has {integer_words(four.ways(em.MACRO_LEFT))} microstates", "C(4,3) = 4"),
        ("06", f"about {say(round(k_m, 2), 2)} times ten to the {integer_words(k_e)} joules per kelvin", "k_B"),
        ("07", f"One has {integer_words(em.PAIR.a)} microstates, the other has {integer_words(em.PAIR.b)}", "10 and 20"),
        ("07", f"{integer_words(em.PAIR.a)} times {integer_words(em.PAIR.b)}: {integer_words(em.PAIR.combined)} combinations", "10 × 20 = 200"),
        ("07", f"The log of {integer_words(em.PAIR.combined)} is the log of {integer_words(em.PAIR.a)} plus the log of {integer_words(em.PAIR.b)}", "ln 200 = ln 10 + ln 20"),
        ("08", f"At minus {integer_words(round(em.ZERO_C - F.freezer))} degrees", "−10 °C"),
        ("08", f"loses about {integer_words(round(-F.freeze_system))} joules per kelvin per mole", f"ΔS_sys = {F.freeze_system:.2f}"),
        ("08", f"gain about {integer_words(round(F.freeze_surroundings))}", f"ΔS_surr = {F.freeze_surroundings:.2f}"),
        ("09", f"one at {integer_words(int(Rv.t_hot))} kelvin, one at {integer_words(int(Rv.t_cold))}", "400 K, 300 K"),
        ("09", f"{integer_words(int(Rv.q)).capitalize()} joules of heat", "q = 600 J"),
        ("09", f"loses {integer_words(int(Rv.q))} over {integer_words(int(Rv.t_hot))}: {say(-Rv.ds_hot, 1)} joules per kelvin", "−1.5 J/K"),
        ("09", f"gains {integer_words(int(Rv.q))} over {integer_words(int(Rv.t_cold))}: {say(Rv.ds_cold)}", "+2 J/K"),
        ("09", f"Plus {say(Rv.total, 1)} joules per kelvin", "+0.5 J/K"),
        ("09", f"the total would be {say(Rv.reversed_total, 1)}", "−0.5 J/K"),
        ("10", f"{say(-em.ZERO_C, 2)} degrees Celsius", "0 K = −273.15 °C"),
        ("10", "Omega is one", "Ω = 1"),
        ("12", f"Melting costs {say(em.FUSION_KJ, 2)} kilojoules per mole", "ΔH_fus"),
        ("12", f"about {integer_words(int(F.ds_spoken))} joules per kelvin more", f"ΔS_fus = {F.ds:.3f}"),
        ("12", f"At minus {integer_words(round(em.ZERO_C - F.cold))} degrees Celsius", "−10 °C"),
        ("12", f"about plus {integer_words(round(F.dg(F.cold)))} joules per mole", f"ΔG = {F.dg(F.cold):.2f}"),
        ("12", f"plus {integer_words(round(F.warm - em.ZERO_C))} degrees", "+10 °C"),
        ("12", f"about {integer_words(round(F.dg(F.warm)))} joules", f"ΔG = {F.dg(F.warm):.2f}"),
        ("12", f"{integer_words(round(F.dh)).capitalize()} over {integer_words(int(F.ds_spoken))}", "6010 / 22"),
        ("12", f"about {integer_words(round(F.t_balance_spoken))} kelvin", f"T = {F.t_balance_spoken:.2f}"),
        ("13", f"delta H is plus {integer_words(int(K.dh))} kilojoules", "kiln ΔH"),
        ("13", f"delta S plus {integer_words(int(K.ds))} joules per kelvin", "kiln ΔS"),
        ("13", f"{integer_words(int(K.dh * 1000))} over {integer_words(int(K.ds))}", "178000 / 160"),
        ("13", "about eleven hundred kelvin" if round(K.t_spoken) == 1100 else "MODEL CHANGED", f"T = {K.t_switch:.1f}"),
        ("13", f"Roughly {integer_words(round(K.celsius_spoken))} degrees Celsius", f"{K.celsius:.2f} °C"),
        ("14", f"about {say(round(Q.dg0 / 1000, 1), 1)} kilojoules", f"Δ_rG° = {Q.dg0 / 1000:.3f} kJ"),
        ("14", f"gives K equals {integer_words(round(Q.k))}", "K = 10"),
        ("14", f"{integer_words(round(Q.k))} B for every A", "B : A = 10"),
        ("15", f"about {integer_words(round(em.DIAMOND_DG))} kilojoules per mole", f"ΔG = {em.DIAMOND_DG}"),
    ]


def claims() -> list[tuple[str, str, bool, str]]:
    """(scene, phrase, model agrees?, why)."""
    four, F, Rv, Q, L = em.FOUR, em.FUSION, em.RESERVOIRS, em.EQUILIBRIUM, em.LANDSCAPE
    E = em.EXPANSION
    return [
        ("01", "Energy is conserved in both films", abs(em.SHATTER.energy_bookkeeping()) < 1e-9, "fall: KE = PE lost"),
        ("02", "It absorbs heat, and still happens on its own", em.COLD_PACK_KJ > 0, "endothermic dissolving"),
        ("03", "The even split wins.", max(four.splits, key=lambda s: s[1])[0] == four.n // 2, "C(4,2) is the largest"),
        ("04", "the bars crowd toward the middle", em.TWENTY.within(0.1) > four.within(0.1), "narrower spread"),
        ("04", "almost certainly never see it", em.UNIVERSE_AGE_S * em.HUNDRED.p_all_left < 1e-12, "4e17 looks × 8e-31"),
        ("05", "the wall keeps them there", bool((E.frames[: int(E.confined * E.rate) + 1, :, 0] <= 0).all()), "all left"),
        ("05", "the laws of motion run the film backwards", E.reversal_error() < 1e-6, "time-reversible integrator"),
        ("07", "Counts multiply", em.PAIR.combined == em.PAIR.a * em.PAIR.b, "10 × 20"),
        ("08", "The total still rises", F.freeze_total > 0, f"+{F.freeze_total:.2f} J/K"),
        ("09", "The same heat counts for more entropy where it's colder", Rv.ds_cold > -Rv.ds_hot, "2 > 1.5"),
        ("09", "Forbidden.", Rv.reversed_total < 0, "−0.5 < 0"),
        ("10", "So S equals zero", em.boltzmann(1) == 0, "ln 1 = 0"),
        ("10", "Zero entropy doesn't mean frozen still", em.CRYSTAL.amplitude(0) > 0, "zero-point amplitude"),
        ("11", "So total entropy up means Gibbs energy down", em.GIBBS_BARS.ds_total > 0 > em.GIBBS_BARS.dg, "−TΔS_total"),
        ("12", "The ice stays ice.", F.dg(F.cold) > 0, "ΔG > 0 at −10 °C"),
        ("12", "and the ice melts", F.dg(F.warm) < 0, "ΔG < 0 at +10 °C"),
        ("13", "delta G is negative at every temperature", all(em.PEROXIDE.favourable(t) for t in (10, 300, 3000)), "H₂O₂"),
        ("13", "positive at every temperature", not any(em.OZONE.favourable(t) for t in (10, 300, 3000)), "O₃"),
        ("13", "favourable only when it's hot enough, like melting ice", em.MELTING.favourable(300) and not em.MELTING.favourable(250), "melting"),
        ("13", "favourable only when it's cold enough, like water freezing", em.FREEZING.favourable(250) and not em.FREEZING.favourable(300), "freezing"),
        ("14", "There, the slope is zero", abs(Q.slope(Q.xi_eq)) < 1e-9, "Δ_rG = 0"),
        ("14", "Make it more negative, and K grows", Q.k_of(2 * Q.dg0) > Q.k, "K = e^(−ΔG°/RT)"),
        ("14", "Molecules still flip both ways, at equal rates", min(em.FLIPS.flips(20, em.FLIPS.duration)) > 5, "flips continue"),
        ("15", "graphite is more stable than diamond", em.DIAMOND_DG < 0, "ΔG < 0"),
        ("15", "a deeper valley beyond a mountain", L.right[1] < L.left[1] < L.pass_height, "landscape"),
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
    print(f"entropy_data: {len(numbers)} spoken numbers, {len(statements)} claims — "
          f"{'all OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
