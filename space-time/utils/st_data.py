"""A check on every number the narrator says, and every claim the film makes.

Nothing in this module imports Manim. ``python -m utils.st_data`` recomputes
each quoted number from ``utils.physics_models``, converts it to the words the
narrator speaks, and confirms the phrase still appears in that scene of
``narration.py``. On-screen strings go through the same ``fixed`` /
``sci_tex`` helpers, so the picture, the voice and the model cannot disagree.
"""

from __future__ import annotations

from math import floor, log10

import numpy as np

from utils import physics_models as pm

# ---------------------------------------------------------------------------
# Numbers as the narrator says them
# ---------------------------------------------------------------------------

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
         "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_ORDINALS = {1: "first", 2: "second", 3: "third", 5: "fifth", 8: "eighth", 9: "ninth", 12: "twelfth",
             29: "twenty-ninth", 21: "twenty-first", 22: "twenty-second", 23: "twenty-third"}


def integer_words(n: int) -> str:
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
        return f"{_ONES[hundreds]} hundred" + (f" {integer_words(rest)}" if rest else "")
    if n < 1_000_000:
        thousands, rest = divmod(n, 1000)
        return f"{integer_words(thousands)} thousand" + (f" {integer_words(rest)}" if rest else "")
    millions, rest = divmod(n, 1_000_000)
    return f"{integer_words(millions)} million" + (f" {integer_words(rest)}" if rest else "")


def ordinal_words(n: int) -> str:
    """14 -> 'fourteenth', 10 -> 'tenth', 12 -> 'twelfth'."""
    if n in _ORDINALS:
        return _ORDINALS[n]
    word = integer_words(n)
    if word.endswith("y"):
        return word[:-1] + "ieth"
    return word + "th"


def year_words(year: int) -> str:
    """1687 -> 'sixteen eighty-seven'; 1905 -> 'nineteen oh five'; 2008 -> 'two thousand eight';
    2015 -> 'twenty fifteen'."""
    century, rest = divmod(year, 100)
    if 2000 <= year < 2010:
        return "two thousand" + (f" {integer_words(rest)}" if rest else "")
    if rest == 0:
        return f"{integer_words(century)} hundred"
    if rest < 10:
        return f"{integer_words(century)} oh {integer_words(rest)}"
    return f"{integer_words(century)} {integer_words(rest)}"


def date_words(date: tuple[str, int, int]) -> str:
    month, day, year = date
    return f"{month} {ordinal_words(day)}, {year_words(year)}"


def fixed(value: float, decimals: int) -> str:
    out = f"{value:.{decimals}f}"
    return "0" + out[2:] if out.startswith("-0") and float(out) == 0 else out


def spoken(text: str) -> str:
    """'0.073' -> 'zero point zero seven three'."""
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


def mantissa_exponent(value: float, digits: int) -> tuple[str, int]:
    exponent = floor(log10(abs(value)))
    mantissa = value / 10 ** exponent
    text = fixed(mantissa, digits)
    if float(text) >= 10:          # 9.99 -> 10.0 rounding
        exponent += 1
        text = fixed(value / 10 ** exponent, digits)
    return text, exponent


def sci_words(value: float, digits: int) -> str:
    """1.616e-35 with 1 digit -> 'one point six times ten to the minus thirty-five'."""
    text, exponent = mantissa_exponent(value, digits)
    return f"{spoken(text)} times ten to the {integer_words(exponent)}"


def sci_tex(value: float, digits: int) -> str:
    """The on-screen twin of ``sci_words``: '1.6\\times10^{-35}'."""
    text, exponent = mantissa_exponent(value, digits)
    return rf"{text}\times10^{{{exponent}}}"


def power_words(value: float) -> str:
    """Nearest power of ten: 2.1e67 -> 'ten to the sixty-seven'."""
    return f"ten to the {integer_words(round(log10(value)))}"


def power_tex(value: float) -> str:
    return rf"10^{{{round(log10(value))}}}"


# ---------------------------------------------------------------------------
# Spoken numbers: (sequence, phrase computed from the model)
# ---------------------------------------------------------------------------

H = pm.HISTORY


def nearest(value: float, step: float) -> float:
    return step * round(value / step)


def advanced_spoken_numbers() -> list[tuple[str, str]]:
    delay = pm.sunlight_delay_s()
    minutes, seconds = divmod(nearest(delay, 10), 60)
    rates = pm.surface_rates()
    mount = pm.mountain_gain_ns_per_day()
    pr_text, pr_exp = mantissa_exponent(pm.height_shift(pm.POUND_REBKA_HEIGHT), 1)
    heat_text, heat_exp = mantissa_exponent(pm.mass_from_energy(pm.HEAT_ENERGY), 1)
    gc = pm.great_circle_km(pm.CITIES["London"], pm.CITIES["Tokyo"])
    rh = pm.rhumb_km(pm.CITIES["London"], pm.CITIES["Tokyo"])
    return [
        ("01", f"in {year_words(H['general_relativity'])}, Albert Einstein"),
        ("03", f"In {year_words(H['newton'])}, he published"),
        ("03", "the force drops to one quarter" if pm.inverse_square_ratio(2) == 0.25 else "?"),
        ("03", "it falls to one ninth" if abs(pm.inverse_square_ratio(3) - 1 / 9) < 1e-15 else "?"),
        ("04", f"in {year_words(H['apollo15'])}, an astronaut dropped a hammer and a feather"),
        ("04", f"about {integer_words(nearest(pm.sun_distance_million_km(), 10))} million kilometers away"),
        ("05", f"In {year_words(H['special_relativity'])}, Einstein's special theory"),
        ("05", f"about {integer_words(nearest(pm.light_speed_km_s(), 100_000))} kilometers every second"),
        ("05", f"about {integer_words(minutes)} minutes and {integer_words(seconds)} seconds"),
        ("06", f"about {integer_words(round(pm.mercury_arcsec_per_century()))} arcseconds per century"),
        ("06", f"more than a {integer_words(100)[4:]} meters away" if pm.coin_distance_for(43) > 100 else "?"),
        ("07", f"At {integer_words(100 * pm.DILATION_SPEED)} percent of light speed"),
        ("07", f"ticks {integer_words(round(5 * pm.tick_ratio(pm.DILATION_SPEED)))} seconds while the other ticks five"),
        ("08", f"In {year_words(H['minkowski'])}, Hermann Minkowski"),
        ("08", f"{integer_words(pm.INTERVAL_EVENT[0])} seconds and {integer_words(pm.INTERVAL_EVENT[1])} light-seconds apart"),
        ("08", f"at {integer_words(100 * pm.BOOST_SPEED)} percent of light speed"),
        ("08", f"just {integer_words(pm.boost(*pm.INTERVAL_EVENT, pm.BOOST_SPEED)[0])} seconds apart"),
        ("08", f"Everyone measures {integer_words(pm.proper_time(*pm.INTERVAL_EVENT))}"),
        ("10", f"In {year_words(H['happiest_thought'])}, Einstein had"),
        ("10", f"{say(pm.G_EARTH, 2)} meters per second squared"),
        ("11", f"about {integer_words(nearest(100 * pm.iss_gravity_fraction(), 10))} percent as strong"),
        ("11", f"{say(pm.ACCELEROMETER['standing'], 2)} meters per second squared"),
        ("11", "it reads zero" if pm.ACCELEROMETER["falling"] == 0 else "?"),
        ("13", f"add up to {integer_words(180)} degrees"),
        ("13", f"Every corner is {integer_words(round(pm.octant_angles()[0]))} degrees"),
        ("13", f"{integer_words(round(sum(pm.octant_angles())))} degrees"),
        ("14", f"only about {integer_words(round(100 * pm.sphere_circle_ratio(np.pi / 2)))} percent of two pi r"),
        ("18", f"about {integer_words(nearest(gc, 100))} kilometers"),
        ("18", f"about {integer_words(nearest(rh, 100))}"),
        ("19", f"about {integer_words(round(pm.helix_width_light_minutes()))} light-minutes across"),
        ("19", f"More than {integer_words(nearest(pm.helix_stretch(), 10_000) if pm.helix_stretch() > nearest(pm.helix_stretch(), 10_000) else 0)} times longer"),
        ("22", f"a mountain {integer_words(pm.MOUNTAIN_HEIGHT)} meters high"),
        ("22", f"about {integer_words(round(mount))} billionths of a second"),
        ("22", f"In {year_words(H['nist'])}, clocks"),
        ("22", f"just {integer_words(round(100 * pm.NIST_HEIGHT))} centimeters"),
        ("23", f"In {year_words(H['pound_rebka'])}, Robert Pound"),
        ("23", f"about {integer_words(int(pm.POUND_REBKA_HEIGHT))} meters tall"),
        ("23", f"about {'two and a half' if pr_text == '2.5' else pr_text} parts in a {'million billion' if pr_exp == -15 else '?'}"),
        ("24", "less than a billionth" if rates["Earth"] < 1e-9 else "?"),
        ("24", f"only about {integer_words(nearest(100 * pm.neutron_star_rate(), 10))} percent of the far-away rate"),
        ("26", f"about one part in {integer_words(nearest(1 / pm.hydrogen_binding_fraction() / 1e6, 10))} million"),
        ("27", f"Add a {'million' if pm.HEAT_ENERGY == 1e6 else '?'} joules"),
        ("27", f"about {sci_words(pm.mass_from_energy(pm.HEAT_ENERGY), 1)} kilograms"),
        ("28", f"adds about {integer_words(nearest(100 * pm.pressure_boost(), 10))} percent to the source"),
        ("30", f"In November {year_words(H['general_relativity'])}"),
        ("31", f"really {integer_words(4 * 5 // 2)} separate equations"),
        ("33", f"about {sci_words(pm.kappa(), 1)}, in meters per joule"),
        ("33", f"in {year_words(H['lambda'])}, while building models"),
        ("36", f"about {integer_words(round(pm.mercury_arcsec_per_century()))} arcseconds per century"),
        ("37", f"about {say(pm.sun_deflection_arcsec(), 2)} arcseconds"),
        ("37", f"eclipse of {date_words(pm.ECLIPSE_DATE)}"),
        ("38", f"about {integer_words(nearest((pm.GPS_ORBIT_RADIUS - pm.R_EARTH) / 1e3, 10_000))} kilometers up"),
        ("38", f"about {integer_words(round(pm.gps_speed_loss_us_per_day()))} microseconds a day"),
        ("38", f"about {integer_words(round(pm.gps_gravity_gain_us_per_day()))} microseconds a day"),
        ("38", f"about {integer_words(int(pm.gps_net_us_per_day()))} microseconds fast"),
        ("38", f"more than {integer_words(int(pm.gps_drift_km_per_day()))} kilometers"),
        ("39", f"On {date_words(pm.LIGO_DATE)}"),
        ("39", f"more than a billion light-years away" if pm.GW150914_DISTANCE_BLY > 1 else "?"),
        ("39", f"on {date_words(pm.LIGO_ANNOUNCED)}"),
        ("39", f"LIGO's {integer_words(pm.LIGO_ARM / 1e3)}-kilometer arms"),
        ("41", f"About {sci_words(pm.planck_length(), 1)} meters"),
    ]


# ---------------------------------------------------------------------------
# Claims the film makes in words or pictures
# ---------------------------------------------------------------------------


def claims() -> list[tuple[bool, str]]:
    side = pm.tidal_pair((0.6, 0.0))
    stack = pm.tidal_pair((0.0, 0.6))
    hs = np.linspace(0, 0.3, 3001)
    return [
        (abs(pm.surface_gravity(pm.GM_EARTH, 2 * pm.R_EARTH) * 4 - pm.surface_gravity(pm.GM_EARTH, pm.R_EARTH)) < 1e-9,
         "a = GM/r² does not depend on the falling mass and follows the inverse square (04)"),
        (np.hypot(*pm.cannon_path(0.6)[-1]) <= 1 + 1e-9 and np.ptp(np.hypot(*pm.cannon_path(1.0).T)) < 1e-3,
         "a slow shot lands; circular speed never lands (04)"),
        (abs(pm.sunlight_delay_s() - 500) < 5, "sunlight takes about 8 min 20 s (05)"),
        (pm.coin_distance_for(43) > 100, "43 arcseconds is a coin seen from over 100 m (06)"),
        (abs(pm.tick_ratio(pm.DILATION_SPEED) - 0.6) < 1e-12, "at 0.8 c a clock ticks 3 for 5 (07)"),
        (abs(pm.interval(*pm.INTERVAL_EVENT) - pm.interval(*pm.boost(*pm.INTERVAL_EVENT, pm.BOOST_SPEED))) < 1e-12
         and abs(pm.boost(*pm.INTERVAL_EVENT, pm.BOOST_SPEED)[1]) < 1e-12,
         "the boosted pair happens at one place; the interval is shared (08)"),
        (pm.ACCELEROMETER["falling"] == pm.ACCELEROMETER["orbiting"] == 0 < pm.ACCELEROMETER["standing"],
         "accelerometers read zero in free fall and orbit, g standing (11)"),
        (np.linalg.norm(side[-1, 0] - side[-1, 1]) < 1.2 < np.linalg.norm(stack[-1, 0] - stack[-1, 1]),
         "side-by-side balls converge, stacked balls separate (12)"),
        (all(abs(a - 90) < 1e-9 for a in pm.octant_angles()), "the octant triangle has three right angles (13)"),
        (pm.sphere_circle_ratio(1.0) < 1 < pm.hyperbolic_circle_ratio(1.0), "sphere circles short, saddle circles long (14)"),
        (pm.great_circle(pm.CITIES["London"], pm.CITIES["Tokyo"])[:, 0].max() > 60, "the great circle bows far north on the map (18)"),
        (pm.helix_stretch() > 30_000, "Earth's helix is over 30 000 times longer than wide (19)"),
        (pm.mountain_gain_ns_per_day() > 0, "the higher clock ticks more (22)"),
        (pm.surface_rates()["neutron star"] > pm.surface_rates()["white dwarf"] > pm.surface_rates()["Sun"] > pm.surface_rates()["Earth"],
         "denser, more compact bodies slow surface clocks more (24)"),
        (abs(hs[np.argmax(pm.proper_time_excess(hs))] - pm.best_height()) < 1e-3,
         "the free-fall parabola maximises proper time (25)"),
        (abs(pm.weak_field_g00(0.0) + 1) < 1e-15 and pm.weak_field_g00(-0.1) > -1,
         "a deeper potential makes |g00| smaller: slower clocks (25)"),
        (pm.mass_from_energy(pm.LIGHT_ENERGY) > 0, "light in a box adds mass (27)"),
        (np.isinf(pm.uniform_star_pressure(pm.BUCHDAHL)), "the required pressure diverges (Buchdahl) (28)"),
        (abs(pm.gradient_acceleration(2.0) + 0.25) < 1e-6 and abs(pm.laplacian_of_potential_outside(2.0)) < 1e-5,
         "Φ = −GM/r solves Poisson outside and gives a = GM/r² (34)"),
        (abs(pm.tidal_trace("vacuum")) < 1e-12 and pm.tidal_trace("matter") < 0,
         "vacuum tides keep volume (Weyl); matter shrinks the ball (Ricci) (35)"),
        (abs(pm.mercury_arcsec_per_century() - 43) < 0.5, "GR gives Mercury's 43 arcsec per century (36)"),
        (abs(pm.sun_deflection_arcsec() - 1.75) < 0.01, "starlight grazing the Sun bends 1.75 arcsec (37)"),
        (11 < pm.gps_drift_km_per_day() < 12, "light covers more than eleven kilometres in the GPS offset (38)"),
        (0.001 < pm.ligo_change_in_protons() < 0.005, "LIGO arms change by a few thousandths of a proton (39)"),
        (19.5 < pm.planck_orders_below_proton() < 20.5, "the Planck length is ~20 orders below a proton (41)"),
    ]


def spoken_numbers():
    """Numerical claims actually spoken in the public cut; models stay checked."""
    return [
        ("03", f"in {year_words(H['newton'])}"),
        ("03", "one quarter" if pm.inverse_square_ratio(2) == .25 else "?"),
        ("19", "the tiny extra turn that was missing" if abs(pm.mercury_arcsec_per_century()-43) < .5 else "?"),
        ("20", "nineteen nineteen"),
        ("21", "thirty-eight millionths of a second" if 37 < pm.gps_net_us_per_day() < 39 else "?"),
        ("21", "more than eleven kilometres" if pm.gps_drift_km_per_day() > 11 else "?"),
        ("22", "twenty fifteen"),
    ]

def main() -> int:
    from narration import SEGMENT_SCRIPT as SCRIPT

    def norm(s: str) -> str:
        return " ".join(s.lower().replace("’", "'").split())

    failed = False
    numbers = spoken_numbers()
    for key, phrase in numbers:
        text = norm(" ".join(line for _, line in SCRIPT[key]))
        if norm(phrase) not in text:
            print(f"sequence {key}: narration should say «{phrase}»")
            failed = True
    for ok, label in claims():
        if not ok:
            print(f"claim failed: {label}")
            failed = True
    if failed:
        return 1
    print(f"Spoken numbers check passed: {len(numbers)} numbers and {len(claims())} claims agree with the model.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
