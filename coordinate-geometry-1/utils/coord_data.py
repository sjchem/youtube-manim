"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.coord_data``
recomputes each quoted number from ``utils.coord_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed`` and
``point_tex`` helpers, so the picture, the voice and the model cannot disagree.
No digit may appear in the narration at all: the cloned voice reads words.
"""

from __future__ import annotations

import math
import re
from fractions import Fraction

from utils import coord_models as cm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDINAL = {2: "half", 3: "third", 4: "quarter", 5: "fifth", 6: "sixth", 7: "seventh", 9: "ninth",
            10: "tenth", 16: "sixteenth", 64: "sixty-fourth"}
_ORDINAL_WORD = {3: "third", 4: "fourth", 5: "fifth", 10: "tenth"}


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
    """1807 → 'eighteen oh seven'; 1822 → 'eighteen twenty-two'; 1900 → 'nineteen hundred'."""
    high, low = divmod(year, 100)
    if low == 0:
        return f"{integer_words(high)} hundred"
    if low < 10:
        return f"{integer_words(high)} oh {integer_words(low)}"
    return f"{integer_words(high)} {integer_words(low)}"


def fixed(value: float, decimals: int = 0) -> str:
    """On-screen number with exactly the digits the narrator says."""
    out = f"{value:.{decimals}f}"
    return "0" + out[2:] if out.startswith("-0") and float(out) == 0 else out


def spoken(text: str) -> str:
    """'2.55' -> 'two point five five'; '-0.41' -> 'minus zero point four one'."""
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


def fraction_words(f: Fraction) -> str:
    """Fraction(1, 3) -> 'one third'; Fraction(1, 2) -> 'one half'."""
    if f.denominator == 1:
        return integer_words(f.numerator)
    name = _ORDINAL[f.denominator]
    if abs(f.numerator) > 1:
        name += "s"
    return f"{integer_words(f.numerator)} {name}"


def a_fraction(f: Fraction) -> str:
    """Fraction(1, 3) -> 'a third' (the spoken 'a third as long')."""
    assert f.numerator == 1
    return f"a {_ORDINAL[f.denominator]}"


def frac(value: float, limit: int = 1000) -> Fraction:
    return Fraction(value).limit_denominator(limit)


def percent(value: int) -> str:
    return f"{integer_words(value)} percent"


def times_word(n: int) -> str:
    return {1: "once", 2: "twice"}.get(n, f"{integer_words(n)} times")


def frac_tex(f: Fraction) -> str:
    """On-screen fraction: 1 → '1', 1/3 → '\\tfrac{1}{3}'."""
    return str(f.numerator) if f.denominator == 1 else rf"\tfrac{{{f.numerator}}}{{{f.denominator}}}"


def number_tex(v: float, decimals: int | None = None) -> str:
    """The shortest exact on-screen number: 3 → '3', 2.5 → '2.5', −1 → '-1'."""
    if decimals is not None:
        return fixed(v, decimals)
    return str(int(round(v))) if abs(v - round(v)) < 1e-9 else fixed(v, 1)


def point_tex(p) -> str:
    return rf"({number_tex(p[0])},\,{number_tex(p[1])})"


def signed_tex(v: float) -> str:
    """'+ 4' or '- 12' for the middle of an equation."""
    return f"{'+' if v >= 0 else '-'} {number_tex(abs(v))}"


def pair_words(p) -> str:
    """(4, 3) → 'four, three', the way an address is spoken."""
    return ", ".join(_half_words(v) for v in p)


def _half_words(v: float) -> str:
    whole = math.floor(abs(v))
    if abs(abs(v) - whole - 0.5) < 1e-9:
        return ("minus " if v < 0 else "") + integer_words(whole) + " and a half"
    return integer_words(int(round(v)))


# ---------------------------------------------------------------------------
# What each scene says
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str]]:
    W = integer_words
    A, R, C, S, T, X, P = cm.ADDRESS, cm.RULES, cm.CITY, cm.SLOPE, cm.TURN, cm.TAXI, cm.PAIR
    road, t, h, bowl, cr, bot = cm.ROAD, cm.TESTS, cm.HIDDEN, cm.BOWL, cm.CROSS, cm.ROBOT
    half = fraction_words(frac(S.m))
    return [
        ("01", f"x squared plus y squared equals {W(int(cm.HOOK.r ** 2))}"),
        ("02", f"in {year_words(A.year)}"),
        ("02", f"{W(A.fly[0])} steps across, then {W(A.fly[1])} steps up. {pair_words(A.fly)}"),
        ("02", f"here is {pair_words(A.left)}"),
        ("02", f"here is {pair_words(A.down)}"),
        ("03", f"x must equal {W(R.across)}"),
        ("03", f"exactly {W(R.across)} steps across"),
        ("03", f"y equals {W(R.up)}"),
        ("04", f"from a, at {pair_words(C.a)}, to b, at {pair_words(C.b)}"),
        ("04", f"{W(C.dx)} blocks across, and {W(C.dy)} blocks up. {W(C.blocks)} blocks in all"),
        ("04", f"{W(C.dx ** 2)} small tiles, and {W(C.dy ** 2)} small tiles"),
        ("04", f"{W(int(C.d ** 2))}. so its side is {W(int(C.d))}"),
        ("05", f"the distance stays {W(int(C.d))}"),
        ("05", f"still {W(int(C.d))}"),
        ("05", f"that is {pair_words(C.mid)}"),
        ("06", f"passes through {pair_words(S.p)}, and {pair_words(S.q)}"),
        ("06", f"the run is {W(S.run)}. the rise is {W(S.rise)}. so the slope is {half}"),
        ("06", f"always {half}"),
        ("06", f"{W(int(cm.SIGN.percent))} percent means you climb {W(cm.SIGN.rise)} metres for every {W(cm.SIGN.run).replace('one ', '')} metres"),
        ("07", f"flat: there is no rise, so the slope is {W(int(T.slope(T.flat)))}"),
        ("07", f"at {W(T.diagonal)} degrees, rise equals run, and the slope is {W(round(T.slope(T.diagonal)))}"),
        ("07", f"at {W(T.steep)} degrees, it is the square root of three, about {say(T.slope(T.steep), 1)}"),
        ("08", f"{W(X.fee)} rupees to start, and {W(X.rate)} for each kilometre"),
        ("08", f"{W(X.trip)} kilometres costs {W(X.cost)}"),
        ("09", f"one point on a line, {pair_words(P.anchor)}, and its slope, {half}"),
        ("09", f"y equals {half} x, plus {W(P.c1)}"),
        ("09", f"x minus {W(-P.general[1])} y, plus {W(P.general[2])}, equals zero"),
        ("09", f"x minus {W(P.vertical_x)} equals zero"),
        ("10", f"{half} x, plus {W(P.c1)}. and {W(P.m2)} x, plus {W(P.c2)}"),
        ("10", f"try {pair_words(tuple(round(v) for v in P.crossing))}"),
        ("10", f"half of {W(P.anchor[0])}, plus {W(P.c1)}, is {W(round(P.first.y(P.anchor[0])))}"),
        ("10", f"{W(P.m2 * P.anchor[0])}, plus {W(P.c2)}, is {W(round(P.second.y(P.anchor[0])))}"),
        ("10", f"charges {W(X.fee2)} to start, but only {W(X.rate2)} for each kilometre"),
        ("10", f"below {W(int(X.even))} kilometres, take the first. beyond {W(int(X.even))}, take the second"),
        ("11", f"{W(P.step[0])} across, {W(int(P.step[1]))} up"),
        ("11", f"the slope was {half}. now it is {W(P.m2)}"),
        ("11", f"multiply the two slopes, and you get {W(int(P.product))}"),
        ("12", f"in {W(road.a)} x, plus {W(road.b)} y, minus {W(-road.c)}, equals zero"),
        ("12", f"{W(road.a)} across, {W(road.b)} up"),
        ("12", f"our point, {pair_words(road.p)}, into the left side. we get {W(road.value)}"),
        ("12", f"which is {W(int(road.step_length))}. the distance is {say(road.d, 1)}"),
        ("13", f"they always make {W(int(t.r ** 2))}"),
        ("14", f"circle of radius {W(t.r)}. {pair_words(t.on)} gives {W(int(t.circle.total(*t.on)))}"),
        ("14", f"{pair_words(t.inside)} gives {W(t.inside[0] ** 2)} plus {W(t.inside[1] ** 2)}, which is {W(t.circle.total(*t.inside))}"),
        ("14", f"{pair_words(t.outside)} gives {W(t.circle.total(*t.outside))}"),
        ("15", f"x minus {W(int(h.circle.h))}, squared, plus y plus {W(int(-h.circle.k))}, squared, equals {W(int(h.right))}"),
        ("15", f"the centre is {pair_words(h.circle.centre)}"),
        ("15", f"the radius is {W(int(h.circle.r))}, not {W(int(h.right))}"),
        ("16", f"y plus {W(int(h.e / 2))}, squared"),
        ("16", f"the missing corner is {W(int(h.add_x))} tiles"),
        ("16", f"{W(-h.f)}, plus {W(int(h.add_x))}, plus {W(int(h.add_y))}, is {W(int(h.right))}"),
        ("16", f"centre {pair_words(h.circle.centre)}, and radius {W(int(h.circle.r))}"),
        ("17", f"up to height {W(bowl.levels[0])}. the shoreline is a circle of radius {W(int(bowl.shoreline(bowl.levels[0])))}"),
        ("17", f"at height {W(bowl.levels[1])}, the radius is {W(int(bowl.shoreline(bowl.levels[1])))}. at height {W(bowl.levels[2])}, it is {W(int(bowl.shoreline(bowl.levels[2])))}"),
        ("18", f"at height {W(cr.heights[0])}, x squared plus {W(cr.heights[0] ** 2)} equals {W(cr.r ** 2)}. so x squared is {W(cr.x_squared(cr.heights[0]))}"),
        ("18", f"plus and minus root {W(cr.x_squared(cr.heights[0]))}"),
        ("18", f"at height {W(cr.heights[1])}, they merge. x squared is {W(cr.x_squared(cr.heights[1]))}"),
        ("18", f"up to height {W(cr.heights[2])}, and x squared would have to be {W(cr.x_squared(cr.heights[2]))}"),
        ("19", f"circle of radius {W(cr.r)}"),
        ("19", f"{W(-road.c)} over {W(int(road.step_length))}, {say(road.d_origin, 1)}. that is less than {W(cr.r)}"),
        ("20", f"d is {W(round(bot.d_start))}, and r is {W(bot.r)}"),
        ("22", f"one cone. {W(len(cm.CONE.names))} curves"),
    ]


def claims() -> list[tuple[bool, str]]:
    H, C, S, X, P, road, cr, bot, q = (cm.HOOK, cm.CITY, cm.SLOPE, cm.TAXI, cm.PAIR, cm.ROAD, cm.CROSS, cm.ROBOT, cm.QUAKE)
    return [
        (abs(C.dx ** 2 + C.dy ** 2 - C.d ** 2) < 1e-9, "the two small squares fill the big one (04)"),
        ((-C.dx) ** 2 == C.dx ** 2, "squares ignore the direction of travel (05)"),
        (cm.TURN.slope(89.9) > 500, "the slope races away near the vertical (07)"),
        (cm.TURN.slope(100) < 0, "past the vertical the slope is negative (07)"),
        (cm.Line.slope_intercept(1.7, 1).y(0) == 1, "turning m keeps the y-intercept (08)"),
        (cm.Line(1, 0, -P.vertical_x).m is None, "a vertical line has no slope (09)"),
        (P.first.meet(cm.Line.slope_intercept(P.m1, 3)) is None, "equal slopes never meet (10)"),
        (X.fare(3) < X.fare2(3) and X.fare(8) > X.fare2(8), "first taxi below the crossing, second beyond (10)"),
        (P.first.normal[0] * P.second.normal[0] + P.first.normal[1] * P.second.normal[1] == 0, "the pair is perpendicular (11)"),
        (abs(road.line.distance((4, 3)) - 2.4) < 1e-9, "12 / 5 = 2.4 (12)"),
        (road.line.value(0, 0) < 0 < road.line.value(*road.p), "the two sides have opposite signs, so the bars matter (12)"),
        (cm.BOWL.shoreline(-0.01) is None, "below zero there is no shoreline (17)"),
        ([cr.count(y) for y in cr.heights] == [2, 1, 0], "two answers, one, none (18)"),
        (road.d_origin < cr.r, "the old road crosses the circle twice (19)"),
        (bot.d_start < bot.r < bot.d_safe, "the robot's path clears the pillar after the shift (20)"),
        (len(q.candidates) == 2, "two circles leave two places (21)"),
        (len(H.fail_points()) > 3 * H.passing, "most points say no (01)"),
        (cm.CONE.kind(cm.CONE.parabola_tilt) == "parabola", "parallel to the side: a parabola (22)"),
    ]


_DIGIT = re.compile(r"[0-9]")


def main() -> int:
    from narration import SCRIPT

    failed = 0
    numbers = spoken_numbers()
    for key, phrase in numbers:
        text = " ".join(line for _, line in SCRIPT[key]).lower()
        if phrase.lower() not in text:
            print(f"scene_{key}: narration does not say «{phrase}»")
            failed += 1
    for key, beats in SCRIPT.items():
        for _, line in beats:
            if _DIGIT.search(line):
                print(f"scene_{key}: digits in the narration: «{line[:60]}…»")
                failed += 1
    for ok, claim in claims():
        if not ok:
            print(f"claim fails: {claim}")
            failed += 1
    print(f"coord_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
