"""Every number the film shows or speaks, and every computed picture, from physical constants.

Nothing here imports Manim, so ``python -m utils.physics_models`` checks the
models with plain numbers. Scenes and narration never type a value that this
module can compute; ``python -m utils.st_data`` confirms that every number the
narrator says still matches what is computed here.

Units. SI throughout for quoted quantities. Pictures use convenient scaled
units, stated per function (for example r_s = 1 near a black hole, Earth radii
for Newton's cannon, c = 1 on spacetime diagrams).

Models, and the simplification each one makes (named again in the README):

* ``cannon_path`` — Newton's cannon: a projectile fired horizontally from a
  tall mountain under inverse-square gravity (RK4, Earth radii, GM = 1).
* ``tidal_pair`` — two test masses falling toward a point mass (Newtonian
  free fall, RK4): side-by-side pairs converge, stacked pairs separate.
* ``boost`` / ``interval`` — Lorentz transformations (c = 1) and the
  invariant interval; the brief's 5 s / 3 light-second example.
* ``light_clock`` — the bouncing pulse of a moving light clock.
* ``octant_triangle`` / ``sphere_circle_ratio`` — exact spherical geometry.
* ``roll_sheet`` — an isometric roll of a flat sheet onto a cylinder.
* ``great_circle`` — the geodesic between two cities on a spherical Earth,
  and its Mercator map.
* ``earth_helix`` — Earth's worldline around the Sun (circular orbit).
* ``proper_time_excess`` — weak-field proper time of a thrown ball's candidate
  paths; the maximum is the Newtonian parabola (the "wristwatch" principle).
* ``uniform_star_pressure`` — Schwarzschild's exact interior solution for a
  star of uniform density: its central pressure and the Buchdahl limit.
* ``tidal_ball`` — a small ball of free test particles deformed by the
  Newtonian tidal tensor: traceless (Weyl-like, volume kept) in vacuum,
  isotropic (Ricci-like, shrinking) inside uniform matter.
* ``precessing_orbit`` — a Keplerian ellipse whose axis turns by the GR rate
  per orbit, multiplied by a stated exaggeration factor for visibility.
* ``null_geodesic`` — exact Schwarzschild photon orbits u'' + u = (3/2) r_s u² (RK4).
* ``lens_images`` — weak-field point-lens images of an extended source.
* ``disk_image`` — the lensed accretion disk of the opening black hole
  (Beloborodov 2002 light bending, primary image): a sketch, not a ray tracer.
* ``plus_ring`` — a ring of free test masses under a plus-polarised
  gravitational wave (strain exaggerated).
"""

from __future__ import annotations

from math import asin, atan2, cos, log10, pi, sin, sqrt

import numpy as np

# ---------------------------------------------------------------------------
# CODATA 2018 constants (exact where SI defines them) and astronomical values
# ---------------------------------------------------------------------------

C_LIGHT = 299_792_458.0           # m/s (exact)
H_PLANCK = 6.62607015e-34         # J s (exact)
HBAR = H_PLANCK / (2 * pi)        # J s
G_NEWTON = 6.67430e-11            # m^3 kg^-1 s^-2
EV = 1.602176634e-19              # J (exact)
M_PROTON = 1.67262192369e-27      # kg
M_ELECTRON = 9.1093837015e-31     # kg
RYDBERG_EV = 13.605693122994      # hydrogen ground-state binding energy, eV
PROTON_RADIUS_M = 0.84e-15        # charge radius ≈ 0.84 fm

G_EARTH = 9.81                    # m/s^2, one "g" (the brief's value)
M_SUN = 1.98847e30                # kg
R_SUN = 6.957e8                   # m (IAU nominal)
M_EARTH = 5.9722e24               # kg
R_EARTH = 6.371e6                 # m (mean)
GM_EARTH = 3.986004418e14         # m^3/s^2
GM_SUN = 1.32712440018e20         # m^3/s^2
AU = 1.495978707e11               # m (exact, IAU 2012)
LIGHT_YEAR = 9.4607304725808e15   # m
YEAR = 365.25 * 86400.0           # s (Julian year)
DAY = 86400.0                     # s
CENTURY = 100 * YEAR

ISS_ALTITUDE = 400e3              # m, the station's typical height
GPS_ORBIT_RADIUS = 26_560e3       # m

MERCURY = {"a": 5.7909e10, "e": 0.2056, "period_days": 87.969}
# Mercury's perihelion budget, arcseconds per century (Clemence 1947, relative to the fixed stars):
# observed advance and the part explained by the other planets' Newtonian tugs.
MERCURY_BUDGET = {"observed": 574.10, "planets": 531.63}

NEUTRON_STAR = {"mass_msun": 1.4, "radius_km": 12.0}       # a typical neutron star
WHITE_DWARF = {"mass_msun": 0.6, "radius_km": 8_700.0}     # a typical white dwarf (about Earth-sized)

MOUNTAIN_HEIGHT = 3000.0          # m, the film's mountain
NIST_HEIGHT = 0.33                # m, Chou et al. (Science 2010)
POUND_REBKA_HEIGHT = 22.5         # m, the Jefferson tower at Harvard
COIN_DIAMETER = 0.024             # m, a coin about the size of a euro or quarter

LIGO_ARM = 4_000.0                # m
GW150914_STRAIN = 1.0e-21         # peak strain
GW150914_DISTANCE_BLY = 1.3       # billion light-years

HISTORY = {
    "newton": 1687, "special_relativity": 1905, "happiest_thought": 1907, "minkowski": 1908,
    "general_relativity": 1915, "schwarzschild": 1916, "lambda": 1917, "eclipse": 1919,
    "pound_rebka": 1959, "apollo15": 1971, "nist": 2010, "ligo": 2015, "ligo_announced": 2016,
}
ECLIPSE_DATE = ("May", 29, 1919)
LIGO_DATE = ("September", 14, 2015)
LIGO_ANNOUNCED = ("February", 11, 2016)


# ---------------------------------------------------------------------------
# Chapters 1–3 — Newton's gravity and its limits
# ---------------------------------------------------------------------------


def newton_force(m1: float, m2: float, r: float) -> float:
    return G_NEWTON * m1 * m2 / r ** 2


MARS = {"a": 1.5237, "period_days": 686.98, "inclination_deg": 1.85}


def mars_sky_track(days: float, samples: int = 400, start: float = -170.0) -> np.ndarray:
    """Mars as seen from Earth (circular, coplanar-enough orbits; Mars tilted by its inclination):
    returns (n, 2) of (ecliptic longitude, latitude) in degrees over ``days`` starting ``start`` days
    before an opposition. Around opposition the longitude runs backwards: the retrograde loop that
    made planets 'wander'."""
    t = np.linspace(start, start + days, samples)
    we, wm = 2 * pi / 365.25, 2 * pi / MARS["period_days"]
    earth = np.column_stack([np.cos(we * t), np.sin(we * t), np.zeros_like(t)])
    node = 0.9                                  # node angle chosen so the loop opens (a stated choice)
    ang = wm * t
    i = MARS["inclination_deg"] * pi / 180
    x, y = MARS["a"] * np.cos(ang), MARS["a"] * np.sin(ang)
    z = MARS["a"] * np.sin(ang - node) * np.sin(i)
    rel = np.column_stack([x, y, z]) - earth
    lon = np.unwrap(np.arctan2(rel[:, 1], rel[:, 0])) * 180 / pi
    lat = np.arcsin(rel[:, 2] / np.linalg.norm(rel, axis=1)) * 180 / pi
    return np.column_stack([lon, lat])


def inverse_square_ratio(k: float) -> float:
    """Force at k times the distance, relative to the original: 1/k²."""
    return newton_force(1, 1, k) / newton_force(1, 1, 1)


def surface_gravity(GM: float, r: float) -> float:
    """a = GM/r²: the falling object's own mass has cancelled."""
    return GM / r ** 2


def iss_gravity_fraction() -> float:
    return surface_gravity(GM_EARTH, R_EARTH + ISS_ALTITUDE) / surface_gravity(GM_EARTH, R_EARTH)


def sun_distance_million_km() -> float:
    return AU / 1e9


def sunlight_delay_s() -> float:
    return AU / C_LIGHT


def light_speed_km_s() -> float:
    return C_LIGHT / 1e3


def cannon_path(v_over_circular: float, r0: float = 1.18, duration: float = 30.0, steps: int = 3000) -> np.ndarray:
    """Newton's cannon (GM = 1, Earth radius = 1): fired horizontally from radius r0.

    Returns (n, 2) points; stops when the ball hits the ground or closes one orbit."""
    v0 = v_over_circular / sqrt(r0)
    state = np.array([0.0, r0, v0, 0.0])
    h = duration / steps

    def f(s):
        x, y, vx, vy = s
        r3 = (x * x + y * y) ** 1.5
        return np.array([vx, vy, -x / r3, -y / r3])

    pts = [state[:2].copy()]
    swept = 0.0
    for _ in range(steps):
        k1 = f(state)
        k2 = f(state + 0.5 * h * k1)
        k3 = f(state + 0.5 * h * k2)
        k4 = f(state + h * k3)
        new = state + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        swept += abs(atan2(new[0] * state[1] - new[1] * state[0], new[0] * state[0] + new[1] * state[1]))
        state = new
        if np.hypot(*state[:2]) < 1.0:
            # finish exactly on the ground
            d = state[:2] / np.hypot(*state[:2])
            pts.append(d)
            break
        pts.append(state[:2].copy())
        if swept >= 2 * pi:
            break
    return np.array(pts)


def precession_per_orbit(GM: float, a: float, e: float) -> float:
    """GR perihelion advance per orbit, radians: Δφ = 6πGM / (a(1 − e²)c²)."""
    return 6 * pi * GM / (a * (1 - e * e) * C_LIGHT ** 2)


def mercury_arcsec_per_century() -> float:
    orbits = CENTURY / (MERCURY["period_days"] * DAY)
    return precession_per_orbit(GM_SUN, MERCURY["a"], MERCURY["e"]) * orbits * 180 / pi * 3600


def coin_distance_for(arcsec: float, diameter: float = COIN_DIAMETER) -> float:
    """Distance at which a coin subtends the given angle, metres."""
    return diameter / (arcsec / 3600 * pi / 180)


def precessing_orbit(turns: float, e: float = 0.45, shift_per_orbit: float = 0.35, samples: int = 900) -> np.ndarray:
    """r = p / (1 + e cos((1 − δ)φ)) with δ = shift/2π: the axis turns by ``shift_per_orbit`` radians
    each time around (the GR rate times an exaggeration factor). Semi-latus rectum p = 1."""
    phi = np.linspace(0, 2 * pi * turns, samples)
    delta = shift_per_orbit / (2 * pi)
    r = 1.0 / (1 + e * np.cos((1 - delta) * phi))
    return np.column_stack([r * np.cos(phi), r * np.sin(phi)])


# ---------------------------------------------------------------------------
# Chapter 4 — special relativity and flat spacetime (c = 1 in diagrams)
# ---------------------------------------------------------------------------


def gamma(v: float) -> float:
    """Lorentz factor for v in units of c."""
    return 1 / sqrt(1 - v * v)


def tick_ratio(v: float) -> float:
    """Moving clock's ticks per tick of the clock at rest: Δτ / Δt = sqrt(1 − v²)."""
    return 1 / gamma(v)


DILATION_SPEED = 0.8              # "eighty percent of light speed"
INTERVAL_EVENT = (5.0, 3.0)       # Δt = 5 s, Δx = 3 light-seconds
BOOST_SPEED = 0.6                 # "sixty percent of light speed"


def boost(t: np.ndarray | float, x: np.ndarray | float, v: float):
    """Lorentz boost with velocity v (c = 1): returns (t', x')."""
    g = gamma(v)
    return g * (np.asarray(t) - v * np.asarray(x)), g * (np.asarray(x) - v * np.asarray(t))


def interval(t: float, x: float) -> float:
    """s² = −t² + x² (c = 1, the brief's sign convention)."""
    return -t * t + x * x


def proper_time(t: float, x: float) -> float:
    return sqrt(-interval(t, x))


def light_clock(v: float, ticks: int = 3, height: float = 1.0, samples: int = 240) -> np.ndarray:
    """Path of a light pulse in a light clock moving at v (c = 1, mirror gap = height),
    seen from the frame where the clock moves: (n, 2) points over ``ticks`` round trips."""
    g = gamma(v)
    one_way = height * g                  # time for one mirror-to-mirror leg in this frame
    t = np.linspace(0, 2 * ticks * one_way, samples)
    phase = (t / one_way) % 2
    y = height * np.where(phase < 1, phase, 2 - phase)
    return np.column_stack([v * t, y])


# ---------------------------------------------------------------------------
# Chapter 5 — free fall, weight and tides
# ---------------------------------------------------------------------------

ACCELEROMETER = {   # situation -> reading in m/s², the brief's table
    "standing": G_EARTH, "falling": 0.0, "orbiting": 0.0, "rocket": G_EARTH,
}


def tidal_pair(offset, centre_distance: float = 6.0, duration: float = 1.9, steps: int = 800) -> np.ndarray:
    """Two particles released at rest at (0, centre_distance) ± offset, falling toward a point mass
    at the origin (GM = 50, a picture unit chosen so the fall is visible). Returns (steps+1, 2, 2)."""
    GM = 50.0
    off = np.asarray(offset, dtype=float)
    pos = np.array([[0.0, centre_distance] + off, [0.0, centre_distance] - off])
    vel = np.zeros_like(pos)
    h = duration / steps

    def acc(p):
        r3 = np.linalg.norm(p, axis=1, keepdims=True) ** 3
        return -GM * p / r3

    out = [pos.copy()]
    for _ in range(steps):
        a = acc(pos)
        vel = vel + 0.5 * h * a
        pos = pos + h * vel
        vel = vel + 0.5 * h * acc(pos)
        out.append(pos.copy())
    return np.array(out)


def tidal_ball(points: np.ndarray, strength: float, kind: str = "vacuum") -> np.ndarray:
    """Deform a ball of free particles (initially at rest) by the Newtonian tidal tensor.

    ``vacuum`` — outside a mass, E = diag(+2, −1, −1) along the radial (x) axis: stretched
    radially, squeezed sideways, trace zero (volume kept to first order: Weyl-like).
    ``matter`` — inside uniform matter, E = −I: every direction shrinks (Ricci-like).
    Displacement after a short time is ½ E x t²; ``strength`` stands for ½ t² × GM/r³."""
    p = np.asarray(points, dtype=float)
    if kind == "vacuum":
        E = np.diag([2.0, -1.0, -1.0])
    elif kind == "matter":
        E = -np.eye(3)
    else:
        raise ValueError(kind)
    return p + strength * p @ E.T


def tidal_trace(kind: str) -> float:
    return float(np.trace(np.diag([2.0, -1.0, -1.0]) if kind == "vacuum" else -np.eye(3)))


# ---------------------------------------------------------------------------
# Chapter 6 — curvature you can measure from inside
# ---------------------------------------------------------------------------


def sphere_point(lat: float, lon: float, radius: float = 1.0) -> np.ndarray:
    """A point on a sphere (y up, latitude/longitude in radians)."""
    return radius * np.array([cos(lat) * cos(lon), sin(lat), cos(lat) * sin(lon)])


def arc(a: np.ndarray, b: np.ndarray, samples: int = 60) -> np.ndarray:
    """Great-circle arc between two points of one sphere (slerp)."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    r = np.linalg.norm(a)
    ua, ub = a / r, b / np.linalg.norm(b)
    omega = np.arccos(np.clip(np.dot(ua, ub), -1, 1))
    t = np.linspace(0, 1, samples)[:, None]
    if omega < 1e-9:
        return np.repeat(a[None, :], samples, axis=0)
    return r * (np.sin((1 - t) * omega) * ua + np.sin(t * omega) * ub) / np.sin(omega)


def corner_angle(at: np.ndarray, b: np.ndarray, c: np.ndarray) -> float:
    """Angle at vertex ``at`` of a spherical triangle, between the great circles to b and c (degrees)."""
    at = np.asarray(at, dtype=float) / np.linalg.norm(at)
    tb = np.asarray(b, dtype=float) - np.dot(b, at) * at
    tc = np.asarray(c, dtype=float) - np.dot(c, at) * at
    return float(np.degrees(np.arccos(np.clip(np.dot(tb, tc) / (np.linalg.norm(tb) * np.linalg.norm(tc)), -1, 1))))


def octant_triangle() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """North pole, then two equator points a quarter of the way around: the brief's triangle."""
    return sphere_point(pi / 2, 0.0), sphere_point(0.0, 0.0), sphere_point(0.0, pi / 2)


def octant_angles() -> list[float]:
    n, a, b = octant_triangle()
    return [corner_angle(n, a, b), corner_angle(a, b, n), corner_angle(b, n, a)]


def sphere_circle_ratio(r_over_R: float) -> float:
    """Circumference of a geodesic circle of radius r on a sphere of radius R, over 2πr: sin(x)/x."""
    return sin(r_over_R) / r_over_R


def hyperbolic_circle_ratio(r_over_R: float) -> float:
    """The same on a surface of constant negative curvature: sinh(x)/x (> 1)."""
    return float(np.sinh(r_over_R) / r_over_R)


def roll_sheet(points: np.ndarray, bend: float, radius: float = 1.0) -> np.ndarray:
    """Roll the x-z sheet about an axis parallel to z, without stretching.

    ``bend`` 0 → flat; 1 → wrapped on a cylinder of ``radius``. Arc length along x is kept
    exactly (an isometry): the point at x lands at angle x/ρ on a circle of radius ρ = radius/bend."""
    p = np.asarray(points, dtype=float)
    if bend < 1e-6:
        return p.copy()
    rho = radius / bend
    ang = p[:, 0] / rho
    return np.column_stack([rho * np.sin(ang), p[:, 1] + rho * (1 - np.cos(ang)), p[:, 2]])


CITIES = {"London": (51.51, -0.13), "Tokyo": (35.68, 139.69)}


def great_circle(a: tuple[float, float], b: tuple[float, float], samples: int = 90) -> np.ndarray:
    """Latitude/longitude (degrees) along the great circle from a to b."""
    pa = sphere_point(np.radians(a[0]), np.radians(a[1]))
    pb = sphere_point(np.radians(b[0]), np.radians(b[1]))
    path = arc(pa, pb, samples)
    lat = np.degrees(np.arcsin(np.clip(path[:, 1], -1, 1)))
    lon = np.degrees(np.arctan2(path[:, 2], path[:, 0]))
    return np.column_stack([lat, lon])


def great_circle_km(a: tuple[float, float], b: tuple[float, float]) -> float:
    pa = sphere_point(np.radians(a[0]), np.radians(a[1]))
    pb = sphere_point(np.radians(b[0]), np.radians(b[1]))
    return float(np.arccos(np.clip(np.dot(pa, pb), -1, 1)) * R_EARTH / 1e3)


def rhumb_km(a: tuple[float, float], b: tuple[float, float]) -> float:
    """Constant-bearing distance on a spherical Earth (straight on Mercator).

    Integrating the line element along a rhumb gives R*hypot(Δφ, qΔλ),
    with q = Δφ/Δψ and ψ = asinh(tan φ). The parallel limit is q = cos φ.
    """
    lat1, lon1 = np.radians(a)
    lat2, lon2 = np.radians(b)
    dlat = lat2 - lat1
    dlon = (lon2 - lon1 + np.pi) % (2 * np.pi) - np.pi
    dpsi = np.arcsinh(np.tan(lat2)) - np.arcsinh(np.tan(lat1))
    q = dlat / dpsi if abs(dpsi) > 1e-12 else np.cos(lat1)
    return float(np.hypot(dlat, q * dlon) * R_EARTH / 1e3)


# ---------------------------------------------------------------------------
# Chapter 7 — geodesics in spacetime
# ---------------------------------------------------------------------------


def helix_width_light_minutes() -> float:
    """Diameter of Earth's orbit in light-minutes."""
    return 2 * AU / C_LIGHT / 60


def helix_stretch() -> float:
    """One light-year of time per loop, over the loop's width: how stretched the true helix is."""
    return LIGHT_YEAR / (2 * AU)


def earth_helix(turns: float, pitch: float, radius: float = 1.0, samples: int = 400) -> np.ndarray:
    """Earth's worldline (x, t, z) for a circular orbit: a helix of the given picture pitch per turn."""
    s = np.linspace(0, turns, samples)
    return np.column_stack([radius * np.cos(2 * pi * s), pitch * s, radius * np.sin(2 * pi * s)])


PHOTON_SPHERE = 1.5                         # r_s
CRITICAL_IMPACT = 1.5 * sqrt(3)             # b_c = (3√3/2) r_s
SHADOW_RADIUS = CRITICAL_IMPACT
ISCO = 3.0                                  # r_s


def null_geodesic(b: float, x_start: float = -14.0, max_phi: float = 4 * pi, steps: int = 3000) -> np.ndarray:
    """A light ray coming in from the left with impact parameter b (r_s = 1), as (n, 2) points.

    Integrates u'' + u = (3/2) u² in φ (u = 1/r) with RK4; stops at the horizon or when it
    leaves the picture."""
    r0 = sqrt(x_start ** 2 + b * b)
    phi0 = np.arctan2(b, x_start)
    u = 1 / r0
    du = np.cos(phi0) / b
    h = -max_phi / steps
    pts = []
    phi = phi0

    def f(state):
        uu, vv = state
        return np.array([vv, -uu + 1.5 * uu * uu])

    for _ in range(steps):
        r = 1 / u if u > 1e-9 else 1e9
        pts.append((r * np.cos(phi), r * np.sin(phi)))
        if r < 1.0 or (len(pts) > 20 and r > abs(x_start) * 1.05):
            break
        s = np.array([u, du])
        k1 = f(s)
        k2 = f(s + 0.5 * h * k1)
        k3 = f(s + 0.5 * h * k2)
        k4 = f(s + h * k3)
        s = s + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        u, du = s
        phi += h
        if u <= 0:
            break
    return np.array(pts)


def deflection_angle(b: float) -> float:
    """Total bending of an escaping ray with impact parameter b (r_s = 1), from ``null_geodesic``."""
    ray = null_geodesic(b, x_start=-60.0 * b, max_phi=1.2 * pi, steps=24000)
    d = ray[-1] - ray[-200]             # outgoing direction; the ray came in along +x
    return float(abs(atan2(d[1], d[0])))


def weak_lens_path(b: float, alpha: float, xs: np.ndarray) -> np.ndarray:
    """A light ray passing a point mass at the origin with impact parameter b, in the weak-field
    (small-angle) form: its slope bends smoothly from 0 to −α, with dy/dx = −(α/2)(1 + x/√(x² + b²)).
    Integrated: y = b − (α/2)(x + √(x² + b²) − b). Pictures pass an exaggerated α and say so."""
    xs = np.asarray(xs, dtype=float)
    ys = b - 0.5 * alpha * (xs + np.sqrt(xs * xs + b * b) - b)
    return np.column_stack([xs, ys])


def sun_deflection_arcsec() -> float:
    """Weak-field bending of starlight grazing the Sun: α = 4GM/(bc²) with b = R_sun."""
    return 4 * GM_SUN / (R_SUN * C_LIGHT ** 2) * 180 / pi * 3600


# ---------------------------------------------------------------------------
# Chapter 8 — gravity and time
# ---------------------------------------------------------------------------


def potential_difference(GM: float, r_low: float, r_high: float) -> float:
    """Φ(high) − Φ(low) for Φ = −GM/r, J/kg."""
    return GM * (1 / r_low - 1 / r_high)


def mountain_gain_ns_per_day(height: float = MOUNTAIN_HEIGHT) -> float:
    return potential_difference(GM_EARTH, R_EARTH, R_EARTH + height) / C_LIGHT ** 2 * DAY * 1e9


def height_shift(height: float, g: float = G_EARTH) -> float:
    """Fractional frequency shift g h / c² over a small height."""
    return g * height / C_LIGHT ** 2


def schwarzschild_rate(GM: float, r: float) -> float:
    """dτ/dt = sqrt(1 − 2GM/(r c²)) for a static clock."""
    return sqrt(1 - 2 * GM / (r * C_LIGHT ** 2))


def clock_rate(x: np.ndarray | float) -> np.ndarray | float:
    """Static clock rate at r = x r_s: sqrt(1 − 1/x) (0 at and inside the horizon)."""
    x = np.asarray(x, dtype=float)
    return np.sqrt(np.clip(1 - 1 / np.maximum(x, 1e-9), 0, 1))


def surface_rates() -> dict[str, float]:
    """1 − (clock rate) at the surface of each body: how much slower than a distant clock."""
    ns = NEUTRON_STAR["mass_msun"] * GM_SUN
    wd = WHITE_DWARF["mass_msun"] * GM_SUN
    return {
        "Earth": 1 - schwarzschild_rate(GM_EARTH, R_EARTH),
        "Sun": 1 - schwarzschild_rate(GM_SUN, R_SUN),
        "white dwarf": 1 - schwarzschild_rate(wd, WHITE_DWARF["radius_km"] * 1e3),
        "neutron star": 1 - schwarzschild_rate(ns, NEUTRON_STAR["radius_km"] * 1e3),
    }


def neutron_star_rate() -> float:
    return schwarzschild_rate(NEUTRON_STAR["mass_msun"] * GM_SUN, NEUTRON_STAR["radius_km"] * 1e3)


def proper_time_excess(h: np.ndarray | float, T: float = 1.0, g: float = 1.0) -> np.ndarray | float:
    """Weak-field proper time gained (× c²) along z(t) = 4h t(T − t)/T², from t = 0 to T:
    ∫ (g z − v²/2) dt = (2/3) g h T − (8/3) h² / T. Maximal at h = g T²/8 (free fall)."""
    h = np.asarray(h, dtype=float)
    return (2 / 3) * g * h * T - (8 / 3) * h * h / T


def best_height(T: float = 1.0, g: float = 1.0) -> float:
    return g * T * T / 8


def throw_path(h: float, T: float = 1.0, samples: int = 80) -> np.ndarray:
    t = np.linspace(0, T, samples)
    return np.column_stack([t, 4 * h * t * (T - t) / T ** 2])


def weak_field_g00(phi_over_c2: np.ndarray | float) -> np.ndarray | float:
    """g₀₀ ≈ −(1 + 2Φ/c²)."""
    return -(1 + 2 * np.asarray(phi_over_c2, dtype=float))


# ---------------------------------------------------------------------------
# Chapter 9 — what is the source of gravity?
# ---------------------------------------------------------------------------


def hydrogen_binding_fraction() -> float:
    """Binding energy over the hydrogen atom's rest energy (13.6 eV / m_H c²)."""
    return RYDBERG_EV * EV / ((M_PROTON + M_ELECTRON) * C_LIGHT ** 2)


def mass_from_energy(energy_j: float) -> float:
    """ΔM = ΔE / c²."""
    return energy_j / C_LIGHT ** 2


M_PROTON_MEV = 938.272088         # proton rest energy, MeV (CODATA)
QUARK_MASS_MEV = {"up": 2.16, "down": 4.70}   # PDG current-quark masses, MeV


def quark_mass_fraction() -> float:
    """The proton's two up and one down current-quark masses over its mass (≈ 1%)."""
    return (2 * QUARK_MASS_MEV["up"] + QUARK_MASS_MEV["down"]) / M_PROTON_MEV


HEAT_ENERGY = 1e6                 # J, "a million joules"
LIGHT_ENERGY = 1.0                # J of light in a mirrored box


def uniform_star_pressure(compactness: np.ndarray | float) -> np.ndarray | float:
    """Central pressure / (ρc²) of Schwarzschild's uniform-density interior, for compactness r_s/R.

    p_c/ρc² = (1 − sqrt(1 − r_s/R)) / (3 sqrt(1 − r_s/R) − 1): infinite at r_s/R = 8/9 (Buchdahl)."""
    k = np.asarray(compactness, dtype=float)
    s = np.sqrt(1 - k)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(k < 8 / 9, (1 - s) / (3 * s - 1), np.inf)


BUCHDAHL = 8 / 9


def neutron_star_compactness() -> float:
    return 2 * NEUTRON_STAR["mass_msun"] * GM_SUN / (NEUTRON_STAR["radius_km"] * 1e3 * C_LIGHT ** 2)


def pressure_boost() -> float:
    """3p/(ρc²) at the centre of the uniform-density model neutron star: how much pressure adds
    to the active source ρc² + 3p of a static fluid."""
    return float(3 * uniform_star_pressure(neutron_star_compactness()))


# ---------------------------------------------------------------------------
# Chapter 10 — the field equations
# ---------------------------------------------------------------------------


def kappa() -> float:
    """Einstein's coupling 8πG/c⁴ in m/J."""
    return 8 * pi * G_NEWTON / C_LIGHT ** 4


def kappa_cgs() -> float:
    """The same coupling in centimetres per erg (1 m = 100 cm, 1 J = 10⁷ erg): only the units changed."""
    return kappa() * 100 / 1e7


OMEGA_MATTER, OMEGA_LAMBDA = 0.31, 0.69        # flat ΛCDM, Planck 2018 (rounded)


def lcdm_scale_factor(x: np.ndarray | float) -> np.ndarray | float:
    """Scale factor of a flat universe of matter + Λ, a(x) = (Ωm/ΩΛ)^(1/3) sinh^(2/3)(1.5 √ΩΛ x),
    with x = H₀t (so a = 1 today). Its second derivative changes sign: deceleration, then acceleration."""
    x = np.asarray(x, dtype=float)
    return (OMEGA_MATTER / OMEGA_LAMBDA) ** (1 / 3) * np.sinh(1.5 * np.sqrt(OMEGA_LAMBDA) * x) ** (2 / 3)


def lcdm_turnaround() -> float:
    """H₀t where the expansion stops slowing and starts speeding up (ä = 0): sinh² = ½."""
    return float(np.arcsinh(np.sqrt(0.5)) / (1.5 * np.sqrt(OMEGA_LAMBDA)))


def newton_potential(r: np.ndarray | float, GM: float = 1.0) -> np.ndarray | float:
    return -GM / np.asarray(r, dtype=float)


def gradient_acceleration(r: float, GM: float = 1.0, h: float = 1e-5) -> float:
    """a = −dΦ/dr by finite difference: recovers GM/r² (pointing inward)."""
    return -(newton_potential(r + h, GM) - newton_potential(r - h, GM)) / (2 * h)


def laplacian_of_potential_outside(r: float, GM: float = 1.0, h: float = 1e-3) -> float:
    """∇²Φ in spherical symmetry, (1/r²) d/dr (r² dΦ/dr), numerically: zero outside the mass."""
    def flux(x):
        return x * x * (newton_potential(x + h, GM) - newton_potential(x - h, GM)) / (2 * h)
    return (flux(r + h) - flux(r - h)) / (2 * h) / (r * r)


# ---------------------------------------------------------------------------
# Chapter 11 — evidence
# ---------------------------------------------------------------------------


def lens_images(source: np.ndarray, theta_e: float) -> tuple[np.ndarray, np.ndarray]:
    """Weak-field point-lens images (2D sky, lens at the origin) of source points (n, 2).

    Each source point at offset β gives θ± = (β ± sqrt(β² + 4θ_E²))/2 along its direction."""
    s = np.asarray(source, dtype=float)
    beta = np.linalg.norm(s, axis=1) + 1e-9
    unit = s / beta[:, None]
    root = np.sqrt(beta * beta + 4 * theta_e * theta_e)
    return unit * ((beta + root) / 2)[:, None], unit * ((beta - root) / 2)[:, None]


def point_lens(beta: np.ndarray, theta_e: float) -> tuple[np.ndarray, np.ndarray]:
    beta = np.asarray(beta, dtype=float)
    root = np.sqrt(beta * beta + 4 * theta_e * theta_e)
    return (beta + root) / 2, (beta - root) / 2


def gps_gravity_gain_us_per_day() -> float:
    """Clock gain from weaker gravity in orbit, microseconds per day (weak field)."""
    return potential_difference(GM_EARTH, R_EARTH, GPS_ORBIT_RADIUS) / C_LIGHT ** 2 * DAY * 1e6


def gps_speed_loss_us_per_day() -> float:
    """Clock loss from orbital speed v²/2c², microseconds per day."""
    return GM_EARTH / GPS_ORBIT_RADIUS / (2 * C_LIGHT ** 2) * DAY * 1e6


def gps_net_us_per_day() -> float:
    return gps_gravity_gain_us_per_day() - gps_speed_loss_us_per_day()


def gps_drift_km_per_day() -> float:
    return gps_net_us_per_day() * 1e-6 * C_LIGHT / 1e3


def ligo_arm_change_m() -> float:
    return GW150914_STRAIN * LIGO_ARM


def ligo_change_in_protons() -> float:
    """Arm change as a fraction of a proton's width (2 × charge radius)."""
    return ligo_arm_change_m() / (2 * PROTON_RADIUS_M)


def plus_ring(angles: np.ndarray, strain: float, phase: float, radius: float = 1.0) -> np.ndarray:
    """Free test masses on a ring under a plus-polarised wave travelling along the line of sight."""
    h = strain * np.cos(phase)
    x = radius * np.cos(angles) * (1 + h / 2)
    y = radius * np.sin(angles) * (1 - h / 2)
    return np.column_stack([x, y])


def chirp(t: np.ndarray, t_merge: float = 1.0, f0: float = 3.0) -> tuple[np.ndarray, np.ndarray]:
    """Leading-order inspiral: f ∝ (t_c − t)^(−3/8), amplitude ∝ f^(2/3); a decaying ringdown after.
    Dimensionless shape only. Returns (strain, frequency)."""
    t = np.asarray(t, dtype=float)
    tau = np.maximum(t_merge - t, 1e-3)
    f = f0 * tau ** (-3 / 8)
    phase = -2 * pi * f0 * (8 / 5) * tau ** (5 / 8)
    h = (f / f0) ** (2 / 3) * np.cos(phase)
    ring = t > t_merge
    if np.any(ring):
        peak_f = f0 * 1e-3 ** (-3 / 8)
        dt = t[ring] - t_merge
        h[ring] = (peak_f / f0) ** (2 / 3) * np.exp(-dt / 0.012) * np.cos(phase[ring][0] + 2 * pi * peak_f * 0.6 * dt)
    return h, f


# ---------------------------------------------------------------------------
# Chapter 12 — the quantum frontier
# ---------------------------------------------------------------------------


def planck_length() -> float:
    """ℓ_P = sqrt(ħG/c³)."""
    return sqrt(HBAR * G_NEWTON / C_LIGHT ** 3)


def planck_orders_below_proton() -> float:
    return log10(2 * PROTON_RADIUS_M / planck_length())


# ---------------------------------------------------------------------------
# The opening black hole (r_s = 1): a lensed thin disk
# ---------------------------------------------------------------------------


def keplerian_omega(r: np.ndarray) -> np.ndarray:
    r = np.asarray(r, dtype=float)
    return np.sqrt(0.5 / r ** 3)


def beloborodov_alpha(psi: np.ndarray, r: np.ndarray) -> np.ndarray:
    """Emission angle α for a photon reaching infinity after bending through ψ: 1 − cos α = (1 − cos ψ)(1 − 1/r)."""
    c = 1 - (1 - np.cos(psi)) * (1 - 1 / np.asarray(r, dtype=float))
    return np.arccos(np.clip(c, -1, 1))


def disk_image(r: np.ndarray, phi: np.ndarray, inclination: float, spin_sense: float = 1.0):
    """Apparent sky position (r_s) and relative brightness of thin-disk points (r, φ): primary image,
    Beloborodov bending, g⁴ × emissivity with Keplerian Doppler and gravitational redshift."""
    r = np.asarray(r, dtype=float)
    phi = np.asarray(phi, dtype=float)
    si, ci = np.sin(inclination), np.cos(inclination)
    cos_psi = -si * np.sin(phi)
    psi = np.arccos(np.clip(cos_psi, -1, 1))
    alpha = beloborodov_alpha(psi, r)
    b = r * np.sin(alpha) / np.sqrt(1 - 1 / r)
    dx = np.cos(phi)
    dup = np.sin(phi) * ci
    norm = np.sqrt(dx * dx + dup * dup) + 1e-9
    X, Y = b * dx / norm, b * dup / norm
    beta = np.minimum(np.sqrt(0.5 / np.maximum(r - 1, 1e-3)), 0.95)
    gam = 1 / np.sqrt(1 - beta * beta)
    beta_los = spin_sense * beta * (-si * np.cos(phi)) * (np.sin(alpha) / np.maximum(np.sin(psi), 1e-3)).clip(0, 1.5)
    g = np.sqrt(1 - 1 / r) / (gam * (1 - np.clip(beta_los, -0.95, 0.95)))
    emissivity = r ** -3 * np.clip(1 - np.sqrt(ISCO / r), 0, None)
    return X, Y, g ** 4 * emissivity, g


def potential_well(r: np.ndarray, depth: float = 1.0, soft: float = 0.6) -> np.ndarray:
    """The rubber-sheet analogy's dip: a softened −1/r profile (a picture, not spacetime)."""
    r = np.asarray(r, dtype=float)
    return -depth / np.sqrt(r * r + soft * soft)


# ---------------------------------------------------------------------------
# Self-check
# ---------------------------------------------------------------------------


def verify() -> list[str]:
    failures: list[str] = []

    def check(ok: bool, message: str) -> None:
        if not ok:
            failures.append(message)

    check(inverse_square_ratio(2) == 0.25 and abs(inverse_square_ratio(3) - 1 / 9) < 1e-15, "inverse square")
    check(abs(surface_gravity(GM_EARTH, R_EARTH) - 9.82) < 0.01, "g at Earth's surface")
    check(0.87 < iss_gravity_fraction() < 0.92, f"ISS gravity {iss_gravity_fraction():.3f}")
    check(abs(sunlight_delay_s() - 499.0) < 0.1, f"sunlight delay {sunlight_delay_s():.1f}")
    check(abs(mercury_arcsec_per_century() - 42.98) < 0.05, f"Mercury {mercury_arcsec_per_century():.3f}")
    check(abs(sun_deflection_arcsec() - 1.75) < 0.01, f"Sun deflection {sun_deflection_arcsec():.3f}")
    check(0.008 < quark_mass_fraction() < 0.012, f"quark mass fraction {quark_mass_fraction():.4f}")
    today = float(np.arcsinh(np.sqrt(OMEGA_LAMBDA / OMEGA_MATTER)) / (1.5 * np.sqrt(OMEGA_LAMBDA)))
    check(abs(lcdm_scale_factor(today) - 1) < 1e-9 and lcdm_turnaround() < today, "ΛCDM a(today) = 1, turn before today")
    check(abs(kappa_cgs() / kappa() - 1e-5) < 1e-18, "κ unit change")
    check(abs(tick_ratio(DILATION_SPEED) - 0.6) < 1e-12, "0.8 c ticks 3 for 5")
    t2, x2 = boost(*INTERVAL_EVENT, BOOST_SPEED)
    check(abs(t2 - 4) < 1e-12 and abs(x2) < 1e-12, "boosted event pair: same place, 4 s apart")
    check(abs(interval(*INTERVAL_EVENT) - interval(t2, x2)) < 1e-12, "the interval is invariant")
    check(abs(proper_time(*INTERVAL_EVENT) - 4) < 1e-12, "proper time 4")
    path = light_clock(0.6, ticks=1, samples=1001)
    check(abs(path[-1, 0] - 0.6 * 2 * gamma(0.6)) < 1e-9 and abs(path[500, 1] - 1) < 0.01, "light clock legs")
    check(all(abs(a - 90) < 1e-9 for a in octant_angles()), f"octant angles {octant_angles()}")
    check(abs(sphere_circle_ratio(pi / 2) - 2 / pi) < 1e-12, "equator circle ratio 2/π")
    check(hyperbolic_circle_ratio(1.0) > 1 > sphere_circle_ratio(1.0), "circle ratios straddle flat")
    grid = np.column_stack([np.linspace(0, 1, 50), np.zeros(50), np.zeros(50)])
    rolled = roll_sheet(grid, 1.0, 0.5)
    check(abs(np.sum(np.linalg.norm(np.diff(rolled, axis=0), axis=1)) - 1.0) < 1e-3, "rolling keeps lengths")
    check(abs(rhumb_km((0, 0), (0, 90)) - np.pi * R_EARTH / 2000) < 1e-6,
          "Mercator rhumb at equator")
    check(abs(rhumb_km((0, 0), (45, 0)) - np.pi * R_EARTH / 4000) < 1e-6,
          "Mercator meridian rhumb")
    check(abs(rhumb_km((20, 179), (20, -179)) - rhumb_km((20, -1), (20, 1))) < 1e-6,
          "rhumb follows shortest longitude across dateline")
    gc = great_circle(CITIES["London"], CITIES["Tokyo"])
    check(gc[:, 0].max() > 60 and great_circle_km(CITIES["London"], CITIES["Tokyo"]) < rhumb_km(CITIES["London"], CITIES["Tokyo"]),
          "the great circle bows north and is shorter than the map's straight line")
    check(16 < helix_width_light_minutes() < 17.5 and 30_000 < helix_stretch() < 33_000, "Earth's helix proportions")
    check(abs(mountain_gain_ns_per_day() - 28.3) < 0.2, f"mountain {mountain_gain_ns_per_day():.2f} ns/day")
    check(abs(height_shift(POUND_REBKA_HEIGHT) / 2.46e-15 - 1) < 0.01, "Pound–Rebka shift")
    rates = surface_rates()
    check(rates["Earth"] < 1e-9 < rates["Sun"] < rates["white dwarf"] < rates["neutron star"], "surface rate ladder")
    check(0.79 < neutron_star_rate() < 0.83, f"neutron star clock {neutron_star_rate():.3f}")
    hs = np.linspace(0, 0.3, 3001)
    check(abs(hs[np.argmax(proper_time_excess(hs))] - best_height()) < 1e-3, "free fall maximises proper time")
    check(abs(1 / hydrogen_binding_fraction() / 1e6 - 69) < 1, "hydrogen binding one part in ~70 million")
    check(abs(mass_from_energy(HEAT_ENERGY) / 1.11e-11 - 1) < 0.01, "a million joules weighs 1.1e-11 kg")
    check(abs(pressure_boost() - 0.40) < 0.01, f"pressure boost {pressure_boost():.3f}")
    check(np.isinf(uniform_star_pressure(BUCHDAHL)) and np.isfinite(uniform_star_pressure(0.88)), "Buchdahl limit")
    check(abs(kappa() / 2.077e-43 - 1) < 0.002, f"kappa {kappa():.4g}")
    check(abs(gradient_acceleration(2.0) + 0.25) < 1e-6, "a = −∇Φ recovers GM/r² (inward)")
    check(abs(laplacian_of_potential_outside(2.0)) < 1e-5, "∇²Φ = 0 outside the mass")
    ball = np.random.default_rng(1).normal(size=(500, 3))
    check(abs(tidal_trace("vacuum")) < 1e-12 and tidal_trace("matter") < 0, "vacuum tides traceless, matter shrinks")
    vac = tidal_ball(ball, 0.01, "vacuum")
    check(abs(np.linalg.det(np.eye(3) + 0.01 * np.diag([2.0, -1.0, -1.0])) - 1) < 1e-3, "vacuum keeps volume to first order")
    check(np.ptp(vac[:, 0]) > np.ptp(ball[:, 0]) and np.ptp(vac[:, 1]) < np.ptp(ball[:, 1]), "stretched one way, squeezed the other")
    side = tidal_pair((0.6, 0.0))
    stack = tidal_pair((0.0, 0.6))
    check(np.linalg.norm(side[-1, 0] - side[-1, 1]) < 1.2 < np.linalg.norm(stack[-1, 0] - stack[-1, 1]), "tides: converge sideways, separate vertically")
    shot = cannon_path(1.0)
    radii = np.hypot(shot[:, 0], shot[:, 1])
    check(np.ptp(radii) < 1e-3, "circular speed gives a circle")
    check(np.hypot(*cannon_path(0.5)[-1]) <= 1.0 + 1e-9, "a slow shot lands")
    check(abs(gps_gravity_gain_us_per_day() - 45.7) < 0.3, f"GPS gravity {gps_gravity_gain_us_per_day():.2f}")
    check(abs(gps_speed_loss_us_per_day() - 7.2) < 0.2, f"GPS speed {gps_speed_loss_us_per_day():.2f}")
    check(11 < gps_drift_km_per_day() < 12, f"GPS drift {gps_drift_km_per_day():.2f} km")
    check(0.001 < ligo_change_in_protons() < 0.005, f"LIGO {ligo_change_in_protons():.4f} protons")
    check(abs(planck_length() / 1.616e-35 - 1) < 0.001, "Planck length")
    rp = null_geodesic(CRITICAL_IMPACT * 0.95)
    check(np.hypot(*rp[-1]) < 1.05, "rays inside the critical impact parameter are captured")
    check(abs(deflection_angle(200.0) / (2 / 200.0) - 1) < 0.05, "weak-field bending 2r_s/b = 4GM/(bc²)")
    imgs = lens_images(np.array([[0.0, 0.0001]]), 1.0)
    check(abs(np.linalg.norm(imgs[0]) - 1) < 1e-3, "an aligned source makes an Einstein ring")
    orbit = precessing_orbit(2.0, shift_per_orbit=0.0, samples=721)
    check(np.allclose(orbit[0], orbit[360], atol=1e-6), "no shift → a closed ellipse")
    X, Y, I, g = disk_image(np.array([6.0, 6.0]), np.array([0.0, np.pi]), np.radians(80))
    check(I[0] != I[1], "Doppler beaming makes one side brighter")
    return failures


if __name__ == "__main__":
    problems = verify()
    if problems:
        print("Physics check FAILED:")
        for problem in problems:
            print("  -", problem)
        raise SystemExit(1)
    print("Physics check passed: Newton, Mercury, light bending, Lorentz boosts, interval, light clock, "
          "spherical geometry, rolled sheet, great circle, helix, clocks, Pound–Rebka, wristwatch principle, "
          "binding mass, uniform-density star, kappa, Poisson, tides, GPS, LIGO, Planck length, lensing.")
