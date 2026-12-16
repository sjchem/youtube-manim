"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.momentum_data``
recomputes each quoted number from ``utils.momentum_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed``
helper, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

import math

from fractions import Fraction

from utils import momentum_models as mm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDINAL = {2: "half", 3: "third", 4: "quarter", 5: "fifth", 6: "sixth", 10: "tenth", 100: "hundredth",
            1000: "thousandth"}


def integer_words(n: int | float) -> str:
    if abs(n - round(n)) > 1e-9:
        raise ValueError(f"{n} is not a whole number")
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
        return f"{_ONES[hundreds]} hundred" + (f" and {integer_words(rest)}" if rest else "")
    thousands, rest = divmod(n, 1000)
    tail = "" if not rest else (f" and {integer_words(rest)}" if rest < 100 else f" {integer_words(rest)}")
    return f"{integer_words(thousands)} thousand" + tail


def year_words(year: int) -> str:
    """1883 → 'eighteen eighty-three'."""
    high, low = divmod(year, 100)
    return f"{integer_words(high)} hundred" if low == 0 else f"{integer_words(high)} {integer_words(low)}"


def fixed(value: float, decimals: int = 0) -> str:
    """On-screen number with exactly the digits the narrator says."""
    out = f"{value:.{decimals}f}"
    return "0" + out[2:] if out.startswith("-0") and float(out) == 0 else out


def grouped(value: float) -> str:
    """Whole number with a thin space between thousands: 100 000."""
    return f"{int(round(value)):,}".replace(",", r"\,")


def spoken(text: str) -> str:
    """'0.4' -> 'zero point four'."""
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


def fraction_words(f: Fraction, article: bool = False) -> str:
    """Fraction(1, 5) -> 'one fifth' (or 'a fifth'); Fraction(2, 100) -> 'two hundredths'."""
    if f.denominator == 1:
        return integer_words(f.numerator)
    name = _ORDINAL[f.denominator]
    if abs(f.numerator) > 1:
        name += "s"
        return f"{integer_words(f.numerator)} {name}"
    return f"{'a' if article else 'one'} {name}"


def hundredths(value: float) -> str:
    n = value * 100
    if abs(n - round(n)) > 1e-9:
        raise ValueError(f"{value} is not a whole number of hundredths")
    return f"{integer_words(n)} hundredth" + ("s" if round(n) != 1 else "")


def thousandths(value: float) -> str:
    n = value * 1000
    if abs(n - round(n)) > 1e-9:
        raise ValueError(f"{value} is not a whole number of thousandths")
    return f"{integer_words(n)} thousandth" + ("s" if round(n) != 1 else "")


# ---------------------------------------------------------------------------
# Every spoken number, built from the model
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str]]:
    P, S, M, Pl, R, W = mm.PIPE, mm.SMALL, mm.MYSTERY, mm.PLATE, mm.RACE, mm.WATER_PIPE
    T, Tu, Pw = mm.TEMPS, mm.TURB, mm.POWER_USE
    out = [
        # 01 the hook
        ("01", f"{integer_words(P.length)} metres of pipe, {integer_words(P.diameter * 100)} centimetres wide"),
        ("01", f"{integer_words(M.ratio)} times"),
        ("01", f"from {integer_words(P.kpa)} kilopascals to {integer_words(S.kpa)}"),
        # 03 the trains
        ("03", f"their average, {say(mm.TRAINS.average)} metres per second"),
        # 05 temperature
        ("05", f"water at {integer_words(T.hot_water)} degrees is about a third as viscous as at {integer_words(T.cold)}"),
        ("05", f"air at {integer_words(T.hot_air)} degrees is about {integer_words(T.air_percent)} percent more viscous"),
        # 07 the plate
        ("07", f"viscosity of {say(Pl.fluid.mu, 1)} pascal seconds, a hundred times water"),
        ("07", f"the gap is {integer_words(Pl.gap_mm)} millimetres"),
        ("07", f"at {say(Pl.speed, 1)} metres per second"),
        ("07", f"gradient of {integer_words(Pl.gradient)} per second"),
        ("07", f"{integer_words(Pl.stress)} pascals"),
        ("07", f"plate of half a square metre, that is a steady pull of {integer_words(Pl.force)} newtons"),
        # 08 the race
        ("08", f"each {integer_words(R.gap_cm)} centimetre deep"),
        ("08", f"for water, about {integer_words(R.water_time)} seconds"),
        ("08", f"for honey, about {hundredths(R.honey_time)} of a second: {integer_words(R.ratio)} times faster"),
        # 10 the parabola
        ("10", f"the average is {say(P.mean_speed, 1)} metres per second"),
        ("10", f"the centre runs at {integer_words(P.u_max)} metre per second"),
        # 11 Reynolds
        ("11", year_words(mm.REYNOLDS_YEAR)),
        # 12 the clocks
        ("12", f"spreads across in about {integer_words(P.diffusion_time)} seconds"),
        ("12", f"in {fraction_words(Fraction(P.travel_time).limit_denominator(10), article=True)} of a second"),
        ("12", f"the reynolds number is {integer_words(P.reynolds)}. that's in the laminar range"),
        ("12", f"water at {integer_words(W.mean_speed)} metre per second"),
        ("12", f"would need {integer_words(W.diffusion_time)} seconds, nearly three hours"),
        ("12", f"in {fraction_words(Fraction(W.travel_time).limit_denominator(10), article=True)} of a second"),
        ("12", f"the reynolds number is {integer_words(W.reynolds)}. that's in the turbulent range"),
        ("12", f"below about {integer_words(mm.LAMINAR_LIMIT)}"),
        ("12", f"above about {integer_words(mm.TURBULENT_LIMIT)}"),
        # 13 turbulent profile
        ("13", f"about {integer_words(mm.SEVENTH.percent)} percent of the peak, instead of {integer_words(mm.LAMINAR_MEAN_PERCENT)}"),
        # 14 pressure drop
        ("14", f"{integer_words(P.kpa)} kilopascals over {integer_words(P.length)} metres"),
        ("14", f"wall stress of just {integer_words(P.wall_stress)} pascals"),
        ("14", f"about {thousandths(P.warming)} of a degree"),
        # 15 the reveal
        ("15", f"a {_ORDINAL[int(round(P.area / S.area))]} of the area"),
        ("15", f"{integer_words(M.speed_factor)} times faster"),
        ("15", f"wall stress is {integer_words(M.stress_factor)} times larger"),
        ("15", f"end face {integer_words(P.area / S.area)} times smaller"),
        ("15", f"{integer_words(M.speed_factor)} times {integer_words(M.gradient_factor)} times "
               f"{integer_words(M.geometry_factor)}: {integer_words(M.ratio)}"),
        ("15", "one hundred and twenty-eight mu l q over pi d to the fourth"),
        ("15", f"from {integer_words(P.reynolds)} to {integer_words(S.reynolds)}"),
        ("15", f"from {integer_words(P.kpa)} to {integer_words(S.kpa)} kilopascals"),
        # 16 turbulent
        ("16", f"would cost {integer_words(Tu.constant_f)} times"),
        ("16", f"water at {integer_words(Tu.big.mean_speed)} metre per second"),
        ("16", f"about {integer_words(Tu.smooth_round)} times"),
        ("16", f"about {integer_words(Tu.steel_round)} times"),
        ("16", f"about {integer_words(Pw.before_round)} watts becomes about {integer_words(round(Pw.after_kw))} kilowatt"),
        # 17 unity
        ("17", f"about {integer_words(mm.DIFF.prandtl_round)} times faster than heat"),
        # 18 synthesis
        ("18", f"{integer_words(M.ratio)} times larger"),
        ("18", f"multiplies it {integer_words(M.ratio)} times"),
    ]
    return out


def claims() -> list[tuple[bool, str]]:
    P, S, M = mm.PIPE, mm.SMALL, mm.MYSTERY
    run = mm.GAS.run()
    sp = mm.TRAINS.speeds()
    return [
        (mm.SLOPE.mean_speed(mm.WATER) > 1000 * mm.SLOPE.mean_speed(mm.HONEY), "water wins the slope race (scene 04)"),
        (mm.HONEY.mu / mm.WATER.mu >= 2000, "honey is several thousand times more viscous (scene 04)"),
        (sp[-1][0] - sp[-1][1] < 0.2 * (sp[0][0] - sp[0][1]), "the train speeds creep together (scene 03)"),
        (abs(sum(sp[-1]) - sum(sp[0])) < 1e-9, "their total momentum never changes (scene 03)"),
        (float(run["down"].mean()) > float(run["up"].mean()), "downward crossers carry more momentum (scene 05)"),
        (0.30 < mm.TEMPS.water_ratio < 0.37, "hot water is about a third as viscous (scene 05)"),
        (mm.TEMPS.air_ratio > 1, "hot air is more viscous (scene 05)"),
        (abs(mm.LIQUID.mu / mm.WATER.mu - 100) < 1e-9, "the process liquid is a hundred times water (scene 07)"),
        (2.5 < mm.WATER_PIPE.diffusion_time / 3600 < math.ceil(mm.WATER_PIPE.diffusion_time / 3600) == 3,
         "ten thousand seconds is nearly three hours (scene 12)"),
        (mm.PLATE.u_frac(0.5, mm.WATER.nu * 0.1 / mm.RACE.gap ** 2) < 0.01, "water's middle barely moves in 0.1 s (scene 08)"),
        (mm.SEVENTH.percent > mm.LAMINAR_MEAN_PERCENT, "turbulent profile is flatter (scene 13)"),
        (abs(mm.PLATE.area - 0.5) < 1e-12, "the plate is half a square metre (scene 07)"),
        (mm.HONEY.nu > mm.WATER.nu, "momentum spreads faster in honey (scene 08)"),
        (abs(float(P.u(P.radius))) < 1e-12, "no slip at the wall (scene 09)"),
        (abs(P.u_max - 2 * P.mean_speed) < 1e-12, "the average is half the peak (scene 10)"),
        (mm.regime(P.reynolds) == "laminar" and mm.regime(mm.WATER_PIPE.reynolds) == "turbulent",
         "the process pipe is laminar, the water pipe turbulent (scene 12)"),
        (2.5 < mm.WATER_PIPE.diffusion_time / 3600 < 3.0, "ten thousand seconds is nearly three hours (scene 12)"),
        (mm.SEVENTH.mean_over_max > 0.5, "the turbulent profile is flatter (scene 13)"),
        (abs(P.pressure_drop * P.area - P.wall_stress * 2 * 3.141592653589793 * P.radius * P.length) < 1e-6,
         "pressure force balances wall drag (scene 14)"),
        (P.dissipation(P.radius) > P.dissipation(P.radius / 2) > P.dissipation(0.0),
         "heating is strongest near the wall (scene 14)"),
        (abs(M.ratio - 16) < 1e-9 and mm.regime(S.reynolds) == "laminar", "sixteen is exact: still laminar (scene 15)"),
        (abs(S.length / S.diameter / (P.length / P.diameter) - 2) < 1e-12, "L over D doubles (scene 16)"),
        (mm.TURB.smooth < mm.TURB.constant_f < mm.TURB.steel, "32 is conditional: smooth below, steel above (scene 16)"),
        (100 < mm.DIFF.schmidt < 1000, "momentum spreads hundreds of times faster than salt (scene 17)"),
    ]


def main() -> int:
    from narration import SCRIPT

    failed = 0
    numbers = spoken_numbers()
    for key, phrase in numbers:
        text = " ".join(line for _, line in SCRIPT[key]).lower()
        if phrase.lower() not in text:
            print(f"scene_{key}: narration does not say «{phrase}»")
            failed += 1
    for ok, claim in claims():
        if not ok:
            print(f"claim fails: {claim}")
            failed += 1
    print(f"momentum_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
