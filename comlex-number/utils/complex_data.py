"""A check on every number the narrator says, and every claim the lesson makes.

Nothing in this module imports Manim. ``python -m utils.complex_data``
recomputes each quoted number from ``utils.complex_models``, turns it into
the words the narrator speaks, and confirms the phrase still appears in that
scene of ``narration.py``. On-screen strings go through the same ``fixed`` /
``ctex`` helpers, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

import math
from fractions import Fraction

from utils import complex_models as cm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDINAL = {2: "half", 3: "third", 4: "quarter", 5: "fifth"}
_PLACES = {1: "first", 2: "second", 3: "third", 4: "fourth"}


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


def spoken(text: str) -> str:
    """'2.55' -> 'two point five five'; '-1' -> 'minus one'."""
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
    """Fraction(4, 3) -> 'four thirds'; Fraction(1, 2) -> 'one half'."""
    if f.denominator == 1:
        return integer_words(f.numerator)
    name = _ORDINAL[f.denominator]
    if abs(f.numerator) > 1:
        name += "s"
    return f"{integer_words(f.numerator)} {name}"


def pi_words(f: Fraction) -> str:
    """Fraction(1, 3) -> 'pi over three'; Fraction(2) -> 'two pi'."""
    sign = "minus " if f < 0 else ""
    f = abs(f)
    head = "pi" if f.numerator == 1 else f"{integer_words(f.numerator)} pi"
    return sign + head if f.denominator == 1 else f"{sign}{head} over {integer_words(f.denominator)}"


def pi_tex(f: Fraction) -> str:
    sign = "-" if f < 0 else ""
    f = abs(f)
    if f == 0:
        return "0"
    top = r"\pi" if f.numerator == 1 else rf"{f.numerator}\pi"
    return sign + top if f.denominator == 1 else rf"{sign}\frac{{{top}}}{{{f.denominator}}}"


def deg_words(value: float, decimals: int = 0) -> str:
    return say(value, decimals) + " degrees"


def deg_tex(value: float, decimals: int = 0) -> str:
    return rf"{fixed(value, decimals)}^\circ"


def _part(value: float, decimals: int) -> str:
    return fixed(abs(value), decimals)


def ctex(z: complex, decimals: int = 0) -> str:
    """LaTeX for a complex number as the lesson writes it: '3 + 2i', '-1 + 2i', '-i', '6i', '2.5 - 0.5i'."""
    a, b = round(z.real, decimals), round(z.imag, decimals)
    a = 0.0 if a == 0 else a
    b = 0.0 if b == 0 else b
    imag = "" if b == 0 else ("i" if abs(b) == 1 else f"{_part(b, decimals)}i")
    if a == 0 and b == 0:
        return "0"
    if b == 0:
        return fixed(a, decimals)
    if a == 0:
        return ("-" if b < 0 else "") + imag
    return f"{fixed(a, decimals)} {'-' if b < 0 else '+'} {imag}"


def cwords(z: complex, decimals: int = 0) -> str:
    """'three plus two i', 'minus one plus two i', 'minus i', 'six i', 'two point five minus zero point five i'."""
    a, b = round(z.real, decimals), round(z.imag, decimals)
    a = 0.0 if a == 0 else a
    b = 0.0 if b == 0 else b
    imag = "" if b == 0 else ("i" if abs(b) == 1 else f"{say(abs(b), decimals)} i")
    if a == 0 and b == 0:
        return "zero"
    if b == 0:
        return say(a, decimals)
    if a == 0:
        return ("minus " if b < 0 else "") + imag
    return f"{say(a, decimals)} {'minus' if b < 0 else 'plus'} {imag}"


def walk_words(z: complex) -> str:
    """'right three, up two' for the plotting scene."""
    a, b = int(z.real), int(z.imag)
    return (f"{'right' if a > 0 else 'left'} {integer_words(abs(a))}, "
            f"{'up' if b > 0 else 'down'} {integer_words(abs(b))}")


# ---------------------------------------------------------------------------
# Spoken numbers, scene by scene
# ---------------------------------------------------------------------------


def spoken_numbers() -> list[tuple[str, str]]:
    L, B, R, H = cm.LADDER, cm.BOMBELLI, cm.ROOT_TRAP, cm.HOOK
    A, P, C, D = cm.ADD, cm.PRODUCT, cm.CONJ, cm.DIVISION
    M, T, Po, PP, Dm, EL, Ap = cm.MODARG, cm.TIMES_I, cm.POLAR, cm.POLAR_PRODUCT, cm.DEMOIVRE, cm.EULER_LIMIT, cm.APPS
    out: list[tuple[str, str]] = [
        # 01 hook
        ("01", "multiply it by " + say(abs(H.doubled) / abs(H.z))),
        ("01", "multiply it by minus one"),
        ("01", f"{integer_words(len(H.cycle()) - 1)} quarter turns"),
        # 02 the growing line
        ("02", f"x plus {integer_words(L.shift)} equals {integer_words(L.target)}"),
        ("02", f"x is {integer_words(L.negative_root)}"),
        ("02", f"{integer_words(L.coeff)} x equals one"),
        ("02", fraction_words(L.half)),
        ("02", f"x squared equals {integer_words(L.square)}"),
        ("02", "about " + say(L.root, 3)),
        ("02", f"x squared equals {integer_words(L.impossible)}"),
        ("02", f"y equals {integer_words(L.impossible)}"),
        # 03 visual cancellation and the square-root prediction
        ("03", f"{integer_words(B.year // 100)} {integer_words(B.year % 100)}"),
        ("03", f"x cubed equals {integer_words(B.p)} x plus {integer_words(B.q)}"),
        ("03", cwords(B.guess)),
        ("03", cwords(B.guess.conjugate())),
        ("03", f"out comes {say(B.answer)}"),
        ("03", f"{say(B.answer)} cubed is {say(B.lhs)}"),
        ("03", f"{integer_words(B.p)} times {say(B.answer)} plus {integer_words(B.q)} is {say(B.rhs)}"),
        ("03", f"root {integer_words(R.a)} times root {integer_words(R.b)}"),
        ("03", f"{integer_words(int(math.sqrt(-R.a)))} i times {integer_words(int(math.sqrt(-R.b)))} i"),
        ("03", f"which is {say(R.right.real)}, not plus {say(R.wrong)}"),
        # 04 powers of i
        ("04", f"{integer_words(cm.I_35.n)} is {integer_words(cm.I_35.fours)} fours plus {integer_words(cm.I_35.remainder)}"),
        ("04", f"which is {cwords(cm.I_35.value)}"),
        ("04", f"power {integer_words(cm.I_CHALLENGE.n)}"),
        ("04", f"{integer_words(cm.I_CHALLENGE.n)} is {integer_words(cm.I_CHALLENGE.fours)} fours plus "
               f"{integer_words(cm.I_CHALLENGE.remainder)}"),
        ("04", f"i squared: {cwords(cm.I_CHALLENGE.value)}"),
        # 05 plane
        ("05", cwords(cm.PLANE_EXAMPLE)),
        ("05", f"walk {integer_words(int(cm.PLANE_EXAMPLE.real))} units"),
        ("05", f"{integer_words(int(cm.PLANE_EXAMPLE.imag))} units up"),
        ("05", f"the real part, a, is {integer_words(int(cm.PLANE_EXAMPLE.real))}"),
        ("05", f"the imaginary part, b, is {integer_words(int(cm.PLANE_EXAMPLE.imag))}"),
        # 07 add / subtract
        ("07", f"{cwords(A.z)}, plus {cwords(A.w)}, equals {cwords(A.total)}"),
        ("07", f"{cwords(A.minuend)}, minus {cwords(A.subtrahend)}, is {cwords(A.difference)}"),
        # 08 multiply
        ("08", f"multiply {cwords(P.z)} by {cwords(P.w)}"),
        ("08", "two times one is two. two times i is two i. i times one is i"),
        ("08", f"gives {cwords(P.value)}"),
        # 09 conjugate
        ("09", f"{cwords(C.z)} and {cwords(C.bar)}"),
        ("09", f"is {say(C.total.real)}"),
        ("09", f"nine minus four i squared: nine plus four, {say(C.norm.real)}"),
        # 10 division as reverse action, then a short conjugate calculation
        ("10", f"divide {cwords(D.top)} by {cwords(D.bottom)}"),
        ("10", f"denominator, {cwords(D.helper)}"),
        ("10", f"which is {say(D.new_bottom)}"),
        ("10", cwords(D.new_top)),
        ("10", cwords(D.quotient, 1)),
        ("10", f"gives {cwords(D.check)}"),
        ("10", f"turn back {integer_words(round(cm.arg_deg(D.bottom)))} degrees"),
        # 11 modulus
        ("11", f"draw {cwords(M.z)}"),
        ("11", f"root {integer_words(int(M.modulus ** 2))}, which is {say(M.modulus)}"),
        ("11", ", ".join(cwords(z) for z in M.same_circle)),
        ("11", f"radius {say(M.modulus)}"),
        ("11", f"bigger than {cwords(M.rival)}"),
        # 12 heading first; calculator ratio follows
        ("12", f"tan theta is {fraction_words(M.tan)}"),
        ("12", f"about {deg_words(M.arg, 2)}"),
        ("12", f"take {cwords(M.trap)}"),
        ("12", f"{fraction_words(M.trap_tan)} again"),
        ("12", deg_words(M.trap_arg, 2)),
        # 13 times i
        ("13", f"{cwords(T.z)}. times i, it becomes {cwords(T.image)}"),
        ("13", f"root {integer_words(round(T.length ** 2))}"),
        ("13", "turns ninety degrees"),
        # 14 multiplier actions, with no unnecessary decimal angle readings
        ("14", f"multiply by {say(cm.REALS.grow)}, and every arrow doubles"),
        ("14", f"multiply by {fraction_words(Fraction(cm.REALS.shrink).limit_denominator())}"),
        ("14", f"multiply by {say(cm.REALS.flip)}, and every arrow spins a half turn"),
        ("14", f"turns {deg_words(cm.REALS.half_turn)}"),
        ("14", f"multiplier: {cwords(P.w)}"),
        ("14", f"{integer_words(round(P.w_arg))} degrees farther"),
        ("14", f"exactly {cwords(P.value)}"),
        # 15 dials
        ("15", "length one and angle ninety degrees"),
        # 16 two routes to the same point
        ("16", "one plus root three i"),
        ("16", f"face {deg_words(Po.theta_deg)}"),
        ("16", f"distance of {say(Po.r)}"),
        # 17 product
        ("17", f"{say(PP.r1)} at {deg_words(PP.alpha)}, times {say(PP.r2)} at {deg_words(PP.beta)}, is "
               f"{say(PP.r)} at {deg_words(PP.angle)}"),
        ("17", f"that's {cwords(PP.value)}"),
        # 18 repeat the same geometric action
        ("18", f"circle at {deg_words(Dm.step_deg)}"),
        ("18", f"{integer_words(Dm.steps_home)} steps"),
        ("18", f"length root two, at {deg_words(Dm.base_arg)}"),
        ("18", f"length is {say(Dm.worked_mod)}"),
        ("18", f"turn is {deg_words(Dm.worked_angle)}"),
        ("18", f"it's {cwords(Dm.worked)}"),
        ("18", f"two to the sixth is {say(Dm.challenge_mod)}"),
        ("18", f"times six is {integer_words(round(Dm.challenge_angle))}"),
        ("18", f"simply {say(Dm.challenge.real)}"),
        # 19 smaller steps approach a circle
        ("19", "about " + say(cm.E, 3)),
        ("19", f"into {integer_words(EL.steps[0])} steps"),
        ("19", f"{integer_words(EL.steps[1])} smaller steps"),
        ("19", f"{integer_words(EL.steps[2])}, closer still"),
        ("19", f"{integer_words(EL.steps[-1])} steps, the length is only about {say(EL.end_mod(EL.steps[-1]), 2)}"),
        # 21 probability bars for two exclusive outcomes
        ("21", f"amplitude of {say(Ap.amplitudes[0].real, 1)} gives {integer_words(round(100*Ap.probabilities[0]))} percent"),
        ("21", f"{say(Ap.amplitudes[1].imag, 1)} i gives {integer_words(round(100*Ap.probabilities[1]))} percent"),
        ("21", f"{integer_words(round(100*Ap.total))} percent altogether"),
    ]
    for z in cm.QUADRANT_POINTS:
        out.append(("06", f"{cwords(z)}: {walk_words(z)}. {_PLACES[cm.quadrant(z)]} quadrant"))
    return out


def claims() -> list[tuple[bool, str]]:
    L, H, P, C, M, T, Dm, EL = cm.LADDER, cm.HOOK, cm.PRODUCT, cm.CONJ, cm.MODARG, cm.TIMES_I, cm.DEMOIVRE, cm.EULER_LIMIT
    angles = {round(cm.arg_deg(P.z), 6), round(cm.arg_deg(P.w), 6)}
    return [
        (L.gap() > 0, "the parabola y = x² and the line y = −1 never meet"),
        (abs(H.turned) == abs(H.z) and abs(H.doubled) == 2 * abs(H.z), "×i keeps the length; ×2 doubles it"),
        (H.cycle()[-1] == H.z, "four quarter turns bring the arrow home"),
        (round(P.arg, 6) not in angles and P.arg > max(angles), "the product points in a new direction (upward)"),
        (C.norm.imag == 0 and C.norm.real >= 0, "z z̄ is real and never negative"),
        (abs(abs(M.z) - abs(M.rival)) < 1e-12, "3 + 4i and 4 + 3i have equal moduli"),
        (abs(abs(M.trap_arg - M.calculator) - 180) < 1e-9, "the calculator's angle points the opposite way"),
        (T.dot == 0, "iz is perpendicular to z"),
        (abs(cm.DIVISION.new_bottom - abs(cm.DIVISION.bottom) ** 2) < 1e-12, "the new denominator is |1 + i|²"),
        (all(abs(Dm.power(n + 1)) > abs(Dm.power(n)) for n in range(8)), "powers of 1 + i spiral outward"),
        (abs(Dm.worked.real) < 1e-9 and Dm.worked.imag < 0, "(1 + i)⁶ points straight down"),
        (EL.end_mod(EL.steps[0]) > EL.end_mod(EL.steps[-1]) > 1, "more steps land closer to the unit circle"),
        (EL.end(EL.steps[0]).real < 0 and EL.end(EL.steps[0]).imag > 0, "four steps land near −1 but too far out"),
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
    print(f"complex_data: {len(numbers)} spoken numbers, {len(claims())} claims — "
          f"{'OK' if not failed else f'{failed} FAILED'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
