"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.taylor_data``
recomputes each quoted number from ``utils.taylor_models``, turns it into the
words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed``
helper, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

import math
from fractions import Fraction

from utils import taylor_models as tm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDINAL = {2: "half", 3: "third", 4: "quarter", 5: "fifth", 6: "sixth", 10: "tenth"}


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
    """1715 → 'seventeen fifteen'; 1400 → 'fourteen hundred'."""
    high, low = divmod(year, 100)
    return f"{integer_words(high)} hundred" if low == 0 else f"{integer_words(high)} {integer_words(low)}"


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
    """Fraction(1, 2) -> 'one half'; Fraction(1, 6) -> 'one sixth'."""
    if f.denominator == 1:
        return integer_words(f.numerator)
    name = _ORDINAL[f.denominator]
    if abs(f.numerator) > 1:
        name += "s"
    return f"{integer_words(f.numerator)} {name}"


def frac(value: float, limit: int = 1000) -> Fraction:
    return Fraction(value).limit_denominator(limit)


def percent(value: int) -> str:
    return f"{integer_words(value)} percent"


# ---------------------------------------------------------------------------
# What each scene says
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str]]:
    O, X, F, A, S, C = tm.ORBIT, tm.EXP, tm.FALL, tm.AREA, tm.SQUARE, tm.CUBE
    Sn, K, H, B, Fl, Br, Hs = tm.SINE, tm.CALC, tm.HISTORY, tm.BELL, tm.FLAT, tm.BRIDGE, tm.HESSIAN
    half, sixth = fraction_words(frac(tm.HALF)), fraction_words(frac(tm.SIXTH))
    out = [
        # 01 four readings
        ("01", f"you recorded {integer_words(len(tm.LAYERS))} things"),
        # 02 explains the motion recipe in words; its displayed formula is
        # checked by the visual/model contracts rather than spoken-number matching.
        # 03 the coefficients and the misses
        ("03", f"with its {half}"),
        ("03", f"with a {sixth}"),
        ("03", f"about a {_ORDINAL[round(1 / O.orbit_fraction)]} of an orbit"),
        ("03", f"misses by {percent(O.miss_percent(0))} of the radius"),
        ("03", f"with velocity, {percent(O.miss_percent(1))}"),
        ("03", f"with acceleration, {percent(O.miss_percent(2))}"),
        ("03", f"with jerk, just {percent(O.miss_percent(3))}"),
        ("03", f"the {half} and the {sixth}"),
        # 04 matching height and slope
        ("04", f"e to the zero, which is {say(X.coeffs[0])}"),
        ("04", f"at zero is also {say(X.coeffs[1])}"),
        # 05 the bend and the falling powers
        ("05", f"second derivative at zero is {say(X.coeffs[0])}"),
        ("05", f"you get {integer_words(F.square_bend)} x"),
        ("05", f"again and you get {integer_words(F.square_bend)}"),
        ("05", f"only {half} of it"),
        ("05", ", then ".join(integer_words(k) for k in F.falls)),
        ("05", " times ".join(integer_words(k) for k in F.falls) + f" is {integer_words(F.product)}"),
        ("05", f"next knob is {fraction_words(Fraction(1, F.product))}"),
        ("05", f"three factorial is {integer_words(tm.FACTORIALS[3])}, four factorial is "
               f"{integer_words(tm.FACTORIALS[4])}, and five factorial is {integer_words(tm.FACTORIALS[5])}"),
        # 06 partial sums at x = 1
        ("06", f"one plus one is {say(X.at_check(1))}"),
        ("06", f"add one half: {say(X.at_check(2), 1)}"),
        ("06", f"add one sixth: about {say(X.at_check(3), 2)}"),
        ("06", f"one over {integer_words(tm.FACTORIALS[X.guess_order])}"),
        ("06", f"about {say(X.at_check(4), 3)}"),
        ("06", f"closes in on e, about {say(X.value, 3)}"),
        # 07 v–t areas
        ("07", f"{say(A.v0)} metres per second for {say(A.t)} seconds"),
        ("07", f"rectangle, {say(A.rectangle)} metres"),
        ("07", f"acceleration of {say(A.accel)} metres per second squared"),
        ("07", f"up to {say(A.v_end)} metres per second"),
        ("07", f"half of {say(A.t)} times {say(A.v_end)} is {say(A.triangle)} metres"),
        ("07", f"same {say(A.formula)} metres"),
        # 08 random pairs in the square
        ("08", f"inside those {say(S.T)} seconds"),
        ("08", f"drop {integer_words(S.n)} random pairs"),
        ("08", f"{integer_words(S.count)} land in our triangle, about half"),
        ("08", f"ordered in {integer_words(math.factorial(2))} ways"),
        # 09 the cube
        ("09", " times ".join(integer_words(k) for k in (3, 2, 1)) + f", {integer_words(C.pieces)} ways"),
        ("09", f"{integer_words(C.pieces)} tetrahedra"),
        ("09", f"each {fraction_words(frac(C.piece_volume))} of the cube"),
        ("09", f"of {integer_words(C.n)}, {integer_words(C.count)} land in one piece"),
        ("09", f"{integer_words(tm.FOUR_D_PIECES)} orderings, so one over {integer_words(tm.FOUR_D_PIECES)}"),
        # 11 sine's derivative cycle and denominators
        ("11", f"a cycle of {integer_words(len(Sn.cycle_at_zero))}"),
        ("11", ", ".join(integer_words(v) for v in Sn.cycle_at_zero)),
        ("11", f"x cubed over {integer_words(int(Sn.shown_terms[0]))}"),
        ("11", f"fifth over {integer_words(int(Sn.shown_terms[1]))}"),
        # 12 the calculator
        ("12", f"sine of {say(K.x, 1)}"),
        ("12", f"subtract {say(K.x, 1)} cubed over {integer_words(K.denominators[1])}"),
        ("12", f"fifth power over {integer_words(K.denominators[2])}"),
        ("12", f"seventh power over {integer_words(K.denominators[3])}"),
        ("12", f"{integer_words(K.terms).capitalize()} terms give {integer_words(K.shown_decimals)} correct decimal places"),
        ("12", f"about {integer_words(K.billionths)} billionths"),
        ("12", f"Around {year_words(H.madhava)}"),
        ("12", f"about {integer_words(H.centuries)} centuries"),
        ("12", f"in {year_words(H.taylor)}"),
        # 13 the bell at x = 1
        ("13", ", ".join(integer_words(v) for v in B.at_one(B.flips))),
        # 14 the towers
        ("14", f"exactly {integer_words(round(B.radius(0)))} unit from zero"),
        ("14", f"Its radius is {integer_words(round(B.radius(0)))}"),
        # 15 the challenge
        ("15", f"around x equals {integer_words(round(B.challenge_anchor))}"),
        ("15", f"root two away, about {say(B.radius(B.challenge_anchor), 2)}"),
        ("15", f"from about {say(B.challenge_reach[0], 2)} to {say(B.challenge_reach[1], 2)}"),
        # 16 the flat function
        ("16", f"x equals {fraction_words(frac(Fl.probe))}"),
        ("16", f"{integer_words(Fl.zeros_after_point)} zeros after the decimal point"),
        # 17 the bridge
        ("17", f"{integer_words(round(Br.length_m))} metre steel bridge"),
        ("17", f"warmed by {integer_words(round(Br.warming_c))} degrees"),
        ("17", f"about {say(Br.growth_cm, 1)} centimetres"),
        # 20 the Hessian
        ("20", f"ten to the {integer_words(Hs.exponent)}"),
    ]
    return out


def claims() -> list[tuple[bool, str]]:
    O, X, Sn, B, Bd, Bw, N, K = tm.ORBIT, tm.EXP, tm.SINE, tm.BELL, tm.BOND, tm.BOWL, tm.NEWTON, tm.CALC
    misses = [O.miss(k) for k in range(4)]
    stay = [O.stays_close(k) for k in range(4)]
    reach = [Sn.reach(d) for d in Sn.degrees]
    return [
        (all(a > b for a, b in zip(misses, misses[1:])), "every layer shrinks the miss (scene 03)"),
        (all(a < b for a, b in zip(stay, stay[1:])), "every layer hugs the orbit for longer (scene 03)"),
        (O.derivative(2) @ O.derivative(0) < 0, "acceleration points toward the planet (scene 02)"),
        (O.derivative(3) @ O.derivative(1) < 0, "jerk points backwards along the path (scene 02)"),
        (all(abs(X.at_check(k + 1) - X.value) < abs(X.at_check(k) - X.value) for k in range(6)),
         "the partial sums close in on e (scene 06)"),
        (abs(tm.SQUARE.fraction - 0.5) < 0.03, "about half of the random pairs are in order (scene 08)"),
        (abs(tm.CUBE.fraction - 1 / 6) < 0.02, "close to one in six random points share an ordering (scene 09)"),
        (all(a < b for a, b in zip(reach, reach[1:])), "each term wraps one more hump (scene 11)"),
        (K.correct_decimals(4) >= K.shown_decimals, "four terms: seven correct decimals (scene 12)"),
        (B.at_one(B.flips) == [1, 0, 1, 0], "the sums at x = 1 flip (scene 13)"),
        (abs(B.radius(0) - 1) < 1e-12, "both towers are one unit from zero (scene 14)"),
        (abs(B.radius(1.0) - math.sqrt(2)) < 1e-12, "from one, the towers are root two away (scene 15)"),
        (tm.FLAT.value > 0, "the flat function is positive away from zero (scene 16)"),
        (Bd.taylor[1] == 0 and Bd.taylor[2] > 0, "the slope term vanishes; the square term is a spring (scene 17)"),
        (Bd.taylor[3] < 0, "the cubic term tilts the well: stretching is easier (scene 18)"),
        (Bd.mean_q(Bd.energies[0]) < Bd.mean_q(Bd.energies[1]), "hotter shifts further outward (scene 18)"),
        (float(Bw.loss(*Bw.path[-1])) < float(Bw.loss(*Bw.path[0])), "gradient descent goes downhill (scene 19)"),
        (abs(N.bowl_jump - N.m) < 1e-12, "on an exact bowl, Newton needs one jump (scene 20)"),
        (len(N.path) - 1 > 1, "on a curved loss it takes a few jumps (scene 20)"),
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
    print(f"taylor_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
