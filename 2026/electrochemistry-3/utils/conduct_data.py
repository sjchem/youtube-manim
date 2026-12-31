"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.conduct_data``
recomputes each quoted number from ``utils.conduct_models``, turns it into the
words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed``,
``signed`` and ``volts`` helpers, so the picture, the voice and the model
cannot disagree.
"""

from __future__ import annotations

import math
import re

from utils import conduct_models as cm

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
    """1.8 × 10⁻⁵ → 'one point eight times ten to the minus five'."""
    sign = "minus " if exponent < 0 else ""
    return f"{say_digits(mantissa, decimals)} times ten to the {sign}{integer_words(abs(exponent))}"


def sci(value: float) -> tuple[float, int]:
    exponent = int(math.floor(math.log10(abs(value))))
    return value / 10 ** exponent, exponent


def molar(c: float) -> str:
    """0.10 → 'zero point one zero molar' (digits as shown)."""
    decimals = {0.10: 2, 0.01: 2, 0.001: 3}[round(c, 3)]
    return f"{say_digits(c, decimals)} molar"


def kappa_tex(value: float, decimals: int) -> str:
    return fixed(value, decimals)


def percent(value: float, decimals: int = 0) -> str:
    return f"{fixed(100 * value, decimals)} %"


# ---------------------------------------------------------------------------
# Spoken numbers, scene by scene
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str, str]]:
    """(scene, phrase, why): every number phrase that must appear in that scene's narration."""
    W, P, Cal, Dq, A = cm.WATER, cm.PARADOX, cm.CAL, cm.DISSOC, cm.ACETIC
    a, b = P.a, P.b
    _, w_exp = sci(W.c_ion)
    ka_m, ka_x = Dq.ka_mantissa, Dq.ka_exponent
    alphas = [cm.alpha_weak(c) for c in cm.WEAK_STEPS]
    assert round(P.dilution) == 10 and cm.CUBE.side_cm == 10 and cm.CUBE.cubes == 1000
    return [
        ("01", "part three", "this episode"),
        ("02", f"At {integer_words(cm.CELSIUS)} degrees Celsius", "25 °C"),
        ("02", f"about ten to the minus {integer_words(-w_exp)} moles per litre", f"√Kw = {W.c_ion:.2e}"),
        ("02", "every half a billion water molecules", f"{W.molecules_per_ion:.3e} waters per H₃O⁺"),
        ("04", "Double the field, and the drift speed doubles", "v = u|E| is linear"),
        ("04", f"a field of {integer_words(int(cm.DRIFT.field_v_per_m / 100))} volt per centimetre", "100 V/m"),
        ("04", f"about {say(round(cm.DRIFT.v_um_s, 1), 1)} micrometres per second", f"u_K E = {cm.DRIFT.v_um_s:.3f} µm/s"),
        ("04", f"every {integer_words(int(cm.DRIFT.seconds))} seconds", f"{cm.DRIFT.distance_um:.0f} µm ≈ a hair"),
        ("05", "nearly twice as fast as lithium", f"λ°(K)/λ°(Li) = {cm.BAGGAGE.speed_ratio:.3f}"),
        ("06", f"about {integer_words(round(cm.FAST.h_over_na))} times faster than sodium ions", f"{cm.FAST.h_over_na:.2f}"),
        ("06", f"more than {integer_words(200)} years ago", f"Grotthuss {cm.GROTTHUSS_YEAR}"),
        ("07", f"{molar(cm.KCL_WEAK.c)} potassium chloride", "the standard solution"),
        ("07", f"{integer_words(int(cm.COLUMN.length))} centimetre long, with ends of {integer_words(int(cm.COLUMN.area))} square centimetre",
         "l = 1 cm, A = 1 cm²"),
        ("07", f"about {integer_words(cm.COLUMN.r_shown)} ohms", f"R = ρl/A = {cm.COLUMN.r:.1f} Ω"),
        ("08", "one siemens is one over an ohm", "S = Ω⁻¹"),
        ("09", f"{say_digits(Cal.kappa_std * 1e3, 3)} millisiemens per centimetre", "0.01 M KCl standard"),
        ("09", f"It reads {integer_words(int(Cal.r_std))} ohms", "R_standard"),
        ("09", f"about {say_digits(Cal.k_shown, 2)} per centimetre", f"K = {Cal.k_cell:.5f} cm⁻¹"),
        ("09", f"reads {integer_words(int(Cal.r_sample))} ohms", "R_sample"),
        ("09", f"Kappa is {say_digits(Cal.k_shown, 2)} over {integer_words(int(Cal.r_sample))}: {say_digits(Cal.kappa, 5)} siemens per centimetre",
         f"κ = {Cal.kappa:.5f} S/cm"),
        ("09", f"{say_digits(Cal.kappa_ms, 2)} millisiemens per centimetre", "mS/cm"),
        ("09", f"about {integer_words(round(cm.TEMP_COEFF * 100))} percent for every degree", "2 %/°C"),
        ("09", f"about {say_digits(round(W.kappa_us, 3), 3)} microsiemens per centimetre", f"κ_water = {W.kappa_us:.5f} µS/cm"),
        ("09", "about a million times better", f"seawater / ultrapure = {cm.LADDER.span:.3g}"),
        ("10", f"ten centimetres on each side", "1 L = (10 cm)³"),
        ("10", "a thousand cubic centimetres", "1000 cm³"),
        ("10", f"lambda m equals one thousand kappa over c", "Λm = 1000κ/c"),
        ("10", "a thousand times off", "factor 1000"),
        ("11", "ten times more dilute", "tenfold"),
        ("11", "only a tenth as many ions", f"{P.drawn_pairs} → {P.pairs_after} pairs"),
        ("11", f"At {molar(a.c)}, it's {say_digits(a.kappa_ms, 2)} millisiemens per centimetre", "κ(0.10 M)"),
        ("11", f"At {molar(b.c)}, just {say_digits(b.kappa_ms, 3)}", "κ(0.01 M)"),
        ("11", f"About {integer_words(round(P.kappa_drop * 100))} percent lower", f"{P.kappa_drop:.4f}"),
        ("11", f"One thousand times {say_digits(a.kappa, 5)}, over {say_digits(a.c, 2)}, gives {say(round(a.molar, 1), 1)}",
         f"Λm = {a.molar:.3f}"),
        ("11", f"After dilution: {say(round(b.molar, 1), 1)}", f"Λm = {b.molar:.3f}"),
        ("11", f"about {say(round(P.molar_rise * 100, 1), 1)} percent better", f"{P.molar_rise:.4f}"),
        ("12", f"At {molar(cm.WEAK_STEPS[0])}, alpha is only about {integer_words(round(alphas[0] * 100))} percent", f"α = {alphas[0]:.4f}"),
        ("12", f"to about {integer_words(round(alphas[1] * 100))} percent", f"α = {alphas[1]:.4f}"),
        ("12", "about twelve and a half percent", f"α = {alphas[2]:.4f}"),
        ("12", "one molecule in two hundred", f"vinegar 1 in {cm.VINEGAR.one_in:.0f}"),
        ("13", f"about {say(cm.LIMITING['HCl'], 1)}", "Λm°(HCl)"),
        ("13", f"about {say(A.limiting, 1)}", "Λm°(CH₃COOH)"),
        ("14", "two chloride shares", "ν(Cl) = 2 in CaCl₂"),
        ("14", f"{say(A.hcl, 1).capitalize()}, plus {say_digits(A.naac, 1)}, minus {say(A.nacl, 1)}: about {say(A.limiting, 1)}",
         "426.2 + 91.0 − 126.5"),
        ("15", f"Take {molar(Dq.c)} acetic acid", "c"),
        ("15", f"measures {say_digits(Dq.molar, 1)} siemens", "Λm measured (illustrative)"),
        ("15", f"Alpha is {say_digits(Dq.molar, 1)} over {say(Dq.limiting, 1)}: about {say_digits(Dq.alpha_shown, 3)}",
         f"α = {Dq.alpha:.5f}"),
        ("15", "One molecule in every eight", "α = 1/8"),
        ("15", f"about {power_words(round(ka_m, 1), 1, ka_x)}", f"Ka = {Dq.ka:.4e}"),
        ("16", f"{molar(cm.KCL_WEAK.c)} potassium chloride", "same solution as sc 07"),
        ("16", f"about {say_digits(round(cm.MIGRATION.kappa_ms_cm, 2), 2)} millisiemens per centimetre",
         f"κ = {cm.MIGRATION.kappa_ms_cm:.4f} mS/cm"),
        ("16", f"within about {integer_words(round(cm.MIGRATION.excess * 100))} percent", f"{cm.MIGRATION.excess:.4f}"),
        ("16", "part four", "next episode"),
    ]


def claims() -> list[tuple[str, str, bool, str]]:
    """(scene, phrase, holds?, why): qualitative statements checked against the model."""
    H, T, Bg, P = cm.HOOK, cm.THERMAL, cm.BAGGAGE, cm.PARADOX
    on = T.mean_shift(T.t_on + T.ramp, T.duration)
    off = T.mean_shift(0.5, T.t_on - 0.5)
    cur = T.current(T.t_on + T.ramp, T.duration)
    alphas = [cm.alpha_weak(c) for c in cm.WEAK_STEPS]
    return [
        ("01", "Salt water: the meter leaps", H.dial(H.salt) > 3 * H.dial(H.water), "salt ≫ water"),
        ("01", "Sugar water: almost nothing again", H.dial(H.sugar) - H.dial(H.water) < 0.2, "sugar ≈ water"),
        ("01", "The solution conducts less", P.b.kappa < P.a.kappa, "κ falls"),
        ("01", "molar conductivity goes up", P.b.molar > P.a.molar, "Λm rises"),
        ("02", "though not quite zero", cm.WATER.kappa_us > 0, "κ_water > 0"),
        ("03", "there's no net movement", max(abs(off[0]), abs(off[1])) < 0.3, f"field off: {off[0]:.2f}, {off[1]:.2f}"),
        ("03", "Sodium ions feel a push along the field", on[0] > 0, "cations +x"),
        ("03", "Chloride ions feel a push the opposite way", on[1] < 0, "anions −x"),
        ("03", "both carry current the same way", cur[0] > 0 and cur[1] > 0, "both I > 0"),
        ("03", "a slow, steady average motion", T.drift < 0.5 * T.speed, "drift ≪ jiggle"),
        ("04", "A more mobile ion drifts faster", cm.mobility("K") > cm.mobility("Li"), "u_K > u_Li"),
        ("05", "Lithium is the smaller ion", Bg.bare[0] < Bg.bare[1], f"{Bg.bare[0]:.0f} vs {Bg.bare[1]:.0f} pm"),
        ("05", "Potassium wins", Bg.speed_ratio > 1, "λ°(K) > λ°(Li)"),
        ("05", "Its moving size ends up bigger than potassium's", Bg.moving[0] > Bg.moving[1],
         f"Stokes {Bg.moving[0]:.0f} vs {Bg.moving[1]:.0f} pm"),
        ("06", "No single proton travels far", cm.RELAY.proton_travel(0) < cm.RELAY.spacing, "shift < O–O"),
        ("06", "which is why they're fast too", cm.FAST.oh_over_cl > 2, "λ°(OH⁻) > 2 λ°(Cl⁻)"),
        ("07", "It doubles", cm.close(cm.LONG.r, 2 * cm.COLUMN.r), "R ∝ l"),
        ("07", "so the resistance halves", cm.close(cm.WIDE.r, cm.COLUMN.r / 2), "R ∝ 1/A"),
        ("08", "but just one conductivity",
         all(cm.close(c.length / (c.r * c.area), cm.COLUMN.kappa) for c in (cm.COLUMN, cm.LONG, cm.WIDE, cm.BIG)), "κ fixed"),
        ("09", "the reading would creep", cm.POLAR.dc(6) > cm.POLAR.dc(0), "DC polarisation"),
        ("10", "the conductivity would simply double", cm.close(cm.PER_MOLE.kappa()[1], 2 * cm.PER_MOLE.kappa()[0]), "ideal"),
        ("10", "it comes out exactly the same", cm.close(*cm.PER_MOLE.molar()), "κ/c"),
        ("11", "Kappa falls", P.b.kappa < P.a.kappa, "κ ↓"),
        ("11", "that drag weakens", cm.KCL_WEAK.debye_nm > cm.KCL_STRONG.debye_nm, "atmosphere spreads"),
        ("12", "It goes up", alphas[0] < alphas[1] < alphas[2], "α ↑ on dilution"),
        ("12", "the ions per litre still fall", all(alphas[i] * cm.WEAK_STEPS[i] > alphas[i + 1] * cm.WEAK_STEPS[i + 1]
                                                   for i in range(2)), "cα ↓"),
        ("12", "It's concentrated, yet weak", cm.VINEGAR.c > 0.5 and cm.VINEGAR.alpha < 0.01, "vinegar"),
        ("13", "falls gently", cm.CURVES.hcl(0.1) > 0.95 * cm.LIMITING["HCl"], "HCl line"),
        ("13", "It hugs the floor, then shoots up near zero",
         cm.CURVES.acetic(0.1) < 0.1 * cm.ACETIC.limiting and cm.CURVES.acetic(0.002) > 0.7 * cm.ACETIC.limiting, "acetic curve"),
        ("14", "The hydrogen ion's share dwarfs the others",
         all(cm.LAMBDA0["H"] > 2.5 * v for k, v in cm.LAMBDA0.items() if k not in ("H", "OH")), "λ°(H⁺)"),
        ("14", "The sodium shares cancel. The chloride shares cancel", cm.ACETIC.leftover() == {"H": 1, "Ac": 1}, "Kohlrausch"),
        ("15", "roughly proportional to the fraction ionized", abs(cm.CURVES.acetic(math.sqrt(cm.DISSOC.c)) - cm.DISSOC.molar) < 0.2,
         "Ostwald at Ka 1.8e-5 gives 49.0"),
        ("16", "within about six percent of the measured value", cm.MIGRATION.kappa_ms_cm > cm.KCL_WEAK.kappa_ms,
         "limiting mobilities overshoot"),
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
    print(f"conduct_data: {len(numbers)} spoken numbers, {len(statements)} claims — "
          f"{'all OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
