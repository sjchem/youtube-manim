"""Every number the film shows or speaks, and every computed picture, from physical constants.

Nothing here imports Manim, so ``python -m utils.physics_models`` checks the
models with plain numbers. Scenes and narration never type a value that this
module can compute; ``python -m utils.bh_data`` confirms that every number the
narrator says still matches what is computed here.

Units. SI throughout for quoted quantities. The geometric pictures use
**r_s = 1** (lengths in Schwarzschild radii, c = 1) unless a function says
otherwise; Kerr geometry uses **GM/c² = 1**, the convention of the Kerr metric.

Models, and the simplification each one makes (named again in the README):

* ``flamm_depth`` / ``star_embedding`` — exact embedding diagrams of the
  equatorial *space* slice: Flamm's paraboloid outside a mass and the
  spherical cap inside a uniform-density star. They show spatial curvature
  only; time curvature is not in the picture (the narration says so).
* ``ef_cone`` / ``outgoing_ray`` — exact light cones and outgoing radial light
  rays of Schwarzschild spacetime in ingoing Eddington–Finkelstein
  coordinates (t* = v - r), where the horizon is regular.
* ``infall`` — radial free fall from rest at infinity, closed form; the
  arrival times and redshift of the astronaut's once-a-second flashes.
* ``infall_ef_time`` / ``penrose_infall`` — the same fall written in coordinates
  that stay smooth through the horizon, for the EF and Penrose diagrams.
* ``vertical_throw`` — a ball thrown straight up under inverse-square gravity.
* ``lane_emden`` — an n = 3 polytrope: the pressure profile of a star in balance.
* ``null_geodesic`` — exact photon orbits u'' + u = (3/2) r_s u² (RK4).
* ``disk_image`` — a thin accretion disk seen through Schwarzschild lensing
  with Beloborodov's (2002) light-bending approximation (primary image only),
  Keplerian Doppler beaming and gravitational redshift. A faithful *sketch*,
  not a general-relativistic ray tracer.
* ``point_lens`` — weak-field lens equation for background stars.
* ``kerr_*`` — Kerr horizon, ergosphere and equatorial frame-dragging rate.
* ``kepler_orbit`` — S2's ellipse from its period and eccentricity.
* ``chirp`` — leading-order (Newtonian) inspiral waveform shape.
* ``page_curve`` — the simplest schematic Page curve, min(S_rad, S_BH)
  during evaporation M(t) = M0 (1 - t)^(1/3). Shape, not a prediction.
* ``cat_map`` — Arnold's cat map, a reversible scrambler (a metaphor for
  unitary evolution, not a model of a black hole).
* ``binding_per_nucleon`` — the liquid-drop (Bethe–Weizsäcker) formula; its
  peak in the iron group is why fusion stops at iron.
"""

from __future__ import annotations

from math import asin, atan, log, log10, pi, sqrt

import numpy as np

# ---------------------------------------------------------------------------
# CODATA 2018 constants (exact where SI defines them) and astronomical values
# ---------------------------------------------------------------------------

C_LIGHT = 299_792_458.0           # m/s (exact)
H_PLANCK = 6.62607015e-34         # J s (exact)
HBAR = H_PLANCK / (2 * pi)        # J s
K_B = 1.380649e-23                # J/K (exact)
G_NEWTON = 6.67430e-11            # m^3 kg^-1 s^-2
G_EARTH = 9.81                    # m/s^2, one "g"

M_SUN = 1.98847e30                # kg
R_SUN = 6.957e8                   # m (IAU nominal)
M_EARTH = 5.9722e24               # kg
R_EARTH = 6.371e6                 # m (mean)
M_HUMAN = 70.0                    # kg, the brief's person
AU = 1.495978707e11               # m (exact, IAU 2012)
LIGHT_YEAR = 9.4607304725808e15   # m
YEAR = 365.25 * 86400.0           # s (Julian year)
DAY = 86400.0                     # s

SGR_A_MSUN = 4.0e6                # "about four million Suns" (brief); GRAVITY finds ≈ 4.3e6
M87_MSUN = 6.5e9                  # EHT 2019
SGR_A_DISTANCE_LY = 27_000        # brief, rounded
M87_DISTANCE_LY = 55e6            # brief, rounded
CMB_K = 2.725                     # K (FIRAS)
AGE_UNIVERSE_YR = 13.8e9
PROTON_RADIUS_M = 0.84e-15        # charge radius, ~0.84 fm

HISTORY = {
    "newton": 1687, "michell": 1783, "laplace": 1796, "einstein_gr": 1915, "schwarzschild": 1916,
    "oppenheimer_snyder": 1939, "kerr": 1963, "penrose": 1965, "wheeler": 1967, "penrose_process": 1969,
    "hawking": 1974, "page": 1993, "gravity_probe_b": 2011, "ligo": 2015, "eht_m87": 2019,
    "islands": 2019, "islands_2": 2020, "eht_sgra": 2022, "neptune": 1846, "eclipse": 1919,
}
LIGO_DATE = ("September", 14, 2015)
EHT_M87_DATE = ("April", 10, 2019)
EHT_SGRA_DATE = ("May", 12, 2022)


# ---------------------------------------------------------------------------
# Chapter 2–3 — Newton, escape speed, the Schwarzschild radius
# ---------------------------------------------------------------------------


def newton_force(M: float, m: float, r: float) -> float:
    return G_NEWTON * M * m / r ** 2


def escape_velocity(M: float, R: float) -> float:
    """v_e = sqrt(2GM/R)."""
    return sqrt(2 * G_NEWTON * M / R)


def schwarzschild_radius(M: float) -> float:
    """r_s = 2GM/c^2 (metres)."""
    return 2 * G_NEWTON * M / C_LIGHT ** 2


def radius_for_escape_speed(M: float, v: float) -> float:
    """Newton: the radius at which v_e = v (equals r_s when v = c)."""
    return 2 * G_NEWTON * M / v ** 2


RS_TABLE = {   # label -> mass in kg (the brief's table)
    "human": M_HUMAN, "earth": M_EARTH, "sun": M_SUN, "ten_suns": 10 * M_SUN,
    "sgr_a": SGR_A_MSUN * M_SUN, "m87": M87_MSUN * M_SUN,
}


def rs_table() -> dict[str, float]:
    return {name: schwarzschild_radius(mass) for name, mass in RS_TABLE.items()}


def vertical_throw(v_over_escape: float, duration: float, steps: int = 400, R: float = 1.0) -> np.ndarray:
    """Height r(t) of a ball thrown straight up from a planet of radius R (GM = 1), speed in units of v_e.

    Returns (steps, 2) samples of (t, r); the ball stops on landing."""
    v = v_over_escape * sqrt(2.0 / R)
    r, t = R, 0.0
    dt = duration / (steps - 1)
    out = [(0.0, R)]
    for _ in range(steps - 1):
        # velocity Verlet for r'' = -1/r²
        a = -1.0 / r ** 2
        r_new = r + v * dt + 0.5 * a * dt * dt
        v = v + 0.5 * (a - 1.0 / r_new ** 2) * dt
        r, t = max(r_new, R), t + dt
        if r <= R and v < 0:
            v = 0.0
        out.append((t, r))
    return np.array(out)


def lane_emden(n: float = 3.0, steps: int = 4000) -> tuple[np.ndarray, np.ndarray]:
    """Solve θ'' + (2/ξ) θ' + θⁿ = 0 (a polytropic star). Returns (ξ, θ) up to the surface θ = 0.

    Pressure follows P ∝ θ^(n+1): the profile behind dP/dr = -G M(r) ρ(r) / r²."""
    xi = np.linspace(1e-6, 12.0, steps)
    h = xi[1] - xi[0]
    theta, dtheta = 1.0, 0.0
    th = [theta]
    for k in range(1, steps):
        x = xi[k - 1]

        def f(x_, y_):
            return np.array([y_[1], -max(y_[0], 0.0) ** n - 2 * y_[1] / x_])
        y = np.array([theta, dtheta])
        k1 = f(x, y)
        k2 = f(x + h / 2, y + h / 2 * k1)
        k3 = f(x + h / 2, y + h / 2 * k2)
        k4 = f(x + h, y + h * k3)
        y = y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        theta, dtheta = y
        if theta <= 0:
            th.append(0.0)
            return xi[:len(th)], np.array(th)
        th.append(theta)
    return xi, np.array(th)


# ---------------------------------------------------------------------------
# Embedding diagrams (spatial geometry only), in units of r_s
# ---------------------------------------------------------------------------


def flamm_depth(r: np.ndarray) -> np.ndarray:
    """Flamm's paraboloid w(r) = 2 sqrt(r_s (r - r_s)), r_s = 1 (the exterior space slice)."""
    r = np.asarray(r, dtype=float)
    return 2.0 * np.sqrt(np.maximum(r - 1.0, 0.0))


def star_embedding(r: np.ndarray, R: float) -> np.ndarray:
    """Embedding height of the equatorial space slice of a uniform-density star of radius R (r_s = 1).

    Inside: the spatial metric is dl² = dr² / (1 - r² / R³), a spherical cap of radius
    sqrt(R³); outside: Flamm's paraboloid. The two meet with matching height and slope."""
    r = np.asarray(r, dtype=float)
    if R <= 1.0:
        raise ValueError("a static star needs R > r_s (and in fact R > 9/8 r_s)")
    a = sqrt(R ** 3)
    inside = a * (1 - np.sqrt(np.maximum(1 - (np.minimum(r, R) / a) ** 2, 0)))
    surface = a * (1 - sqrt(1 - (R / a) ** 2))
    outside = surface + flamm_depth(np.maximum(r, R)) - flamm_depth(R)
    return np.where(r <= R, inside, outside)


def potential_well(r: np.ndarray, depth: float = 1.0, soft: float = 0.6) -> np.ndarray:
    """A softened -1/r dip for the 'stretched sheet' analogy of Newtonian gravity (shape only)."""
    r = np.asarray(r, dtype=float)
    return -depth / np.sqrt(r * r + soft * soft)


# ---------------------------------------------------------------------------
# Chapter 4 — stars, fusion and remnants
# ---------------------------------------------------------------------------

SUN_AGE_GYR = 4.57                 # "about four and a half billion years"
# Burn times of each core stage for a 25-solar-mass star (Woosley, Heger & Weaver 2002), quoted.
BURN_TIMES_YR = {"H": 7e6, "He": 5e5, "C": 600.0, "Ne": 1.0, "O": 0.5, "Si": 1 / 365.25}
CORE_COLLAPSE_S = 0.25             # "less than a second"
CHANDRASEKHAR_MSUN = 1.4
TOV_RANGE_MSUN = (2.0, 3.0)        # "probably around two to three solar masses"; uncertain
NEUTRON_STAR_KM = 12.0             # radius; ~25 km across, "the size of a city"

BH_CLASSES = {   # name -> (low, high) in solar masses (the brief's table)
    "stellar": (3.0, 100.0),
    "intermediate": (1e2, 1e5),
    "supermassive": (1e5, 1e10),
}


def binding_per_nucleon(A: np.ndarray) -> np.ndarray:
    """Liquid-drop binding energy per nucleon (MeV) for the most stable Z at each A."""
    A = np.asarray(A, dtype=float)
    aV, aS, aC, aA = 15.75, 17.8, 0.711, 23.7
    Z = A / (2 + 0.0154 * A ** (2 / 3))
    B = aV * A - aS * A ** (2 / 3) - aC * Z * (Z - 1) / A ** (1 / 3) - aA * (A - 2 * Z) ** 2 / A
    return B / A


def most_bound_mass_number() -> int:
    A = np.arange(20, 120)
    return int(A[np.argmax(binding_per_nucleon(A))])


# ---------------------------------------------------------------------------
# Chapter 5 — horizon geometry: Eddington–Finkelstein cones and rays (r_s = 1, c = 1)
# ---------------------------------------------------------------------------


def ef_cone(r: float, samples: int = 48) -> np.ndarray:
    """The future light cone at radius r after one unit of t* = v - r, as (radial, transverse) pairs.

    In ingoing Eddington–Finkelstein coordinates a null step (dt* = 1, dr = a, r dΩ = b)
    satisfies b² = (1 + a)((1 - u) - (1 + u) a), u = r_s / r: an ellipse from the ingoing
    edge a = -1 to the outgoing edge a = (1 - u) / (1 + u). Returns (samples, 2) points."""
    u = 1.0 / r
    a_out = (1 - u) / (1 + u)
    a = np.linspace(-1.0, a_out, samples)
    b = np.sqrt(np.maximum((1 + a) * ((1 - u) - (1 + u) * a), 0.0))
    upper = np.column_stack([a, b])
    lower = np.column_stack([a[::-1], -b[::-1]])
    return np.vstack([upper, lower])


def ef_slopes(r: float) -> tuple[float, float]:
    """dr/dt* of the ingoing and outgoing radial light rays at radius r."""
    u = 1.0 / r
    return -1.0, (1 - u) / (1 + u)


def outgoing_ray(r0: float, t_span: float, steps: int = 400) -> np.ndarray:
    """An outgoing radial light ray dr/dt* = (r - 1)/(r + 1) from r0, as (t*, r) samples."""
    t = np.linspace(0.0, t_span, steps)
    r = np.empty_like(t)
    r[0] = r0
    dt = t[1] - t[0]
    for k in range(1, steps):
        def f(x):
            return (x - 1.0) / (x + 1.0)
        x = r[k - 1]
        k1 = f(x)
        k2 = f(x + 0.5 * dt * k1)
        k3 = f(x + 0.5 * dt * k2)
        k4 = f(x + dt * k3)
        r[k] = max(x + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6, 0.0)
    return np.column_stack([t, r])


# ---------------------------------------------------------------------------
# Chapter 6 — time: hovering clocks, infall, GPS
# ---------------------------------------------------------------------------

DILATION_TABLE = (10.0, 3.0, 2.0, 1.1, 1.01, 1.0001)


def clock_rate(x: float) -> float:
    """dτ/dt for a clock hovering at r = x r_s."""
    return sqrt(1 - 1 / x)


def hover_acceleration(x: np.ndarray, M: float = M_SUN) -> np.ndarray:
    """Proper acceleration to hover at r = x r_s: GM / (r² sqrt(1 - r_s/r)) (m/s²)."""
    x = np.asarray(x, dtype=float)
    r = x * schwarzschild_radius(M)
    return G_NEWTON * M / (r ** 2 * np.sqrt(1 - 1 / x))


def _infall_t(r: np.ndarray) -> np.ndarray:
    """Schwarzschild time of radial free fall from rest at infinity (r_s = c = 1, up to a constant)."""
    s = np.sqrt(r)
    return -2 / 3 * r ** 1.5 - 2 * s + np.log((s + 1) / (s - 1))


def tortoise(r: np.ndarray) -> np.ndarray:
    """r* = r + r_s ln(r/r_s - 1), r_s = 1."""
    return r + np.log(r - 1)


def infall(r0: float = 6.0, flashes: int = 12, every: float = 0.6) -> dict[str, np.ndarray]:
    """An astronaut falling from rest at infinity passes r0 and flashes every ``every`` units of proper time.

    Returns proper times, radii, distant arrival times (relative to the first) and
    the received/emitted frequency ratio of each flash (r_s = c = 1)."""
    tau0 = 0.0
    taus = tau0 + every * np.arange(flashes)
    # r^(3/2) = r0^(3/2) - (3/2) tau  for dr/dtau = -sqrt(1/r)
    r = (r0 ** 1.5 - 1.5 * taus) ** (2 / 3)
    keep = r > 1.0 + 1e-9
    taus, r = taus[keep], r[keep]
    arrive = _infall_t(r) - tortoise(r)
    arrive = arrive - arrive[0]
    # frequency ratio = dτ / d(arrival)
    dr = 1e-6
    d_arrive = (_infall_t(r + dr) - tortoise(r + dr) - _infall_t(r - dr) + tortoise(r - dr)) / (2 * dr)
    dtau_dr = -np.sqrt(r)
    ratio = dtau_dr / d_arrive
    return {"tau": taus, "r": r, "arrive": arrive, "ratio": ratio}


def infall_ef_time(r: np.ndarray) -> np.ndarray:
    """Ingoing Eddington–Finkelstein time t* = v - r along free fall from rest at infinity (r_s = c = 1).

    t* = t + ln|r - 1|, which is smooth through the horizon: -2/3 r^(3/2) - 2 sqrt(r) + 2 ln(sqrt(r) + 1)."""
    r = np.asarray(r, dtype=float)
    s = np.sqrt(r)
    return -2 / 3 * r ** 1.5 - 2 * s + 2 * np.log(s + 1)


GPS_ORBIT_RADIUS = 26_560e3        # m
GM_EARTH = 3.986004418e14          # m^3/s^2


def gps_gravity_gain_us_per_day() -> float:
    """Clock gain from weaker gravity in orbit, microseconds per day (weak field)."""
    return GM_EARTH * (1 / R_EARTH - 1 / GPS_ORBIT_RADIUS) / C_LIGHT ** 2 * DAY * 1e6


def gps_speed_loss_us_per_day() -> float:
    """Clock loss from orbital speed v²/2c², microseconds per day."""
    v2 = GM_EARTH / GPS_ORBIT_RADIUS
    return v2 / (2 * C_LIGHT ** 2) * DAY * 1e6


def gps_net_us_per_day() -> float:
    return gps_gravity_gain_us_per_day() - gps_speed_loss_us_per_day()


def gps_drift_km_per_day() -> float:
    return gps_net_us_per_day() * 1e-6 * C_LIGHT / 1e3


# ---------------------------------------------------------------------------
# Chapter 7 — tides and the inside
# ---------------------------------------------------------------------------

BODY_LENGTH = 2.0     # m, the falling person


def tidal_stretch(M: float, r: float, L: float = BODY_LENGTH) -> float:
    """Radial tidal acceleration difference across length L: 2GML/r³ (m/s²)."""
    return 2 * G_NEWTON * M * L / r ** 3


def horizon_tidal(M: float, L: float = BODY_LENGTH) -> float:
    """At r = r_s: c⁶ L / (4 G² M²)."""
    return C_LIGHT ** 6 * L / (4 * G_NEWTON ** 2 * M ** 2)


def max_proper_time_inside(M: float) -> float:
    """The longest proper time from horizon to singularity: π G M / c³ (seconds)."""
    return pi * G_NEWTON * M / C_LIGHT ** 3


def tidal_shape(points: np.ndarray, strain: float) -> np.ndarray:
    """Deform a ball of test particles: stretch along x by (1 + strain), squeeze y, z by (1 - strain/2)."""
    p = np.asarray(points, dtype=float).copy()
    p[:, 0] *= 1 + strain
    p[:, 1:] *= 1 - strain / 2
    return p


# ---------------------------------------------------------------------------
# Chapter 8 — Kerr (units GM/c² = 1)
# ---------------------------------------------------------------------------


def kerr_horizon(a: float) -> float:
    """Outer horizon r+ = 1 + sqrt(1 - a²) (Boyer–Lindquist, GM/c² = 1)."""
    return 1 + sqrt(max(1 - a * a, 0.0))


def kerr_ergosphere(theta: np.ndarray, a: float) -> np.ndarray:
    """Outer edge of the ergosphere r_E = 1 + sqrt(1 - a² cos²θ)."""
    theta = np.asarray(theta, dtype=float)
    return 1 + np.sqrt(1 - (a * np.cos(theta)) ** 2)


def frame_drag_rate(r: np.ndarray, a: float) -> np.ndarray:
    """Equatorial angular velocity of the zero-angular-momentum observers, ω = 2 a r / A."""
    r = np.asarray(r, dtype=float)
    delta = r * r - 2 * r + a * a
    A = (r * r + a * a) ** 2 - a * a * delta
    return 2 * a * r / A


def extractable_fraction(a: float) -> float:
    """1 - M_irr / M with M_irr = sqrt(r+² + a²) / 2 (GM/c² = 1)."""
    rp = kerr_horizon(a)
    return 1 - sqrt(rp * rp + a * a) / 2


def skater_spin(radius_ratio: np.ndarray) -> np.ndarray:
    """Spin rate after pulling in: ω/ω0 = (r0/r)² for a fixed angular momentum and I ∝ r²."""
    return 1 / np.asarray(radius_ratio, dtype=float) ** 2


# ---------------------------------------------------------------------------
# Chapter 9 — what we observe
# ---------------------------------------------------------------------------

S2_PERIOD_YR = 16.05
S2_ECCENTRICITY = 0.886
S2_SEMI_MAJOR_AU = 1020.0


def kepler_mass_msun(a_au: float, period_yr: float) -> float:
    """Kepler's third law in AU / years / solar masses: M = a³ / P²."""
    return a_au ** 3 / period_yr ** 2


def s2_mass_msun() -> float:
    return kepler_mass_msun(S2_SEMI_MAJOR_AU, S2_PERIOD_YR)


def s2_pericentre_speed_km_s() -> float:
    gm = G_NEWTON * s2_mass_msun() * M_SUN
    a = S2_SEMI_MAJOR_AU * AU
    e = S2_ECCENTRICITY
    return sqrt(gm * (1 + e) / (a * (1 - e))) / 1e3


def kepler_orbit(phase: np.ndarray, e: float = S2_ECCENTRICITY, a: float = 1.0) -> np.ndarray:
    """Position on an ellipse (focus at origin, pericentre on +x) at mean-anomaly fraction ``phase``.

    Solves Kepler's equation M = E - e sin E by Newton iteration, so the body
    sweeps quickly through pericentre and slowly at apocentre."""
    M = 2 * pi * (np.asarray(phase, dtype=float) % 1.0)
    E = M.copy() if np.ndim(M) else float(M)
    for _ in range(30):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    x = a * (np.cos(E) - e)
    y = a * sqrt(1 - e * e) * np.sin(E)
    return np.stack([x, y], axis=-1)


def keplerian_omega(r: np.ndarray) -> np.ndarray:
    """Disk angular speed ∝ r^(-3/2) (r_s = c = 1): Ω = sqrt(1/(2 r³))."""
    r = np.asarray(r, dtype=float)
    return np.sqrt(0.5 / r ** 3)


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
    u, du = 1 / r0, None
    # dr/dφ from the incoming direction (moving +x): u' = -dr/dφ / r²
    # For a straight line y = b: r sin φ = b -> u = sin φ / b -> u' = cos φ / b
    du = np.cos(phi0) / b
    sign = -1.0          # φ decreases as the ray moves to the right along y = b > 0
    h = sign * max_phi / steps
    pts = []
    phi = phi0
    for _ in range(steps):
        r = 1 / u if u > 1e-9 else 1e9
        pts.append((r * np.cos(phi), r * np.sin(phi)))
        if r < 1.0 or (len(pts) > 20 and r > abs(x_start) * 1.05):
            break

        def f(state):
            uu, vv = state
            return np.array([vv, -uu + 1.5 * uu * uu])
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


def chirp(t: np.ndarray, t_merge: float = 1.0, f0: float = 3.0) -> tuple[np.ndarray, np.ndarray]:
    """Leading-order inspiral: f ∝ (t_c - t)^(-3/8), amplitude ∝ f^(2/3). Returns (strain, frequency).

    Dimensionless shape only; after the merger time the ringdown is a decaying tone."""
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


GW150914 = {"m1": 36.0, "m2": 29.0, "final": 62.0, "distance_bly": 1.3, "duration_s": 0.2}
NEPTUNE_ORBIT_AU = 30.07


def gw150914_radiated_msun() -> float:
    return GW150914["m1"] + GW150914["m2"] - GW150914["final"]


def beloborodov_alpha(psi: np.ndarray, r: np.ndarray) -> np.ndarray:
    """Emission angle α for a photon reaching infinity after bending through ψ: 1 - cos α = (1 - cos ψ)(1 - 1/r)."""
    c = 1 - (1 - np.cos(psi)) * (1 - 1 / np.asarray(r, dtype=float))
    return np.arccos(np.clip(c, -1, 1))


def disk_image(r: np.ndarray, phi: np.ndarray, inclination: float, spin_sense: float = 1.0):
    """Apparent sky position (in r_s) and relative brightness of thin-disk points (r, φ).

    The disk lies in the x-y plane; the observer looks along n = (0, -sin i, cos i) from far
    away; screen 'up' is the projection of the disk normal. Primary image only (Beloborodov
    approximation); brightness = g⁴ × emissivity, with g the redshift factor of a
    Keplerian emitter (gravitational × Doppler). Returns (X, Y, brightness, g)."""
    r = np.asarray(r, dtype=float)
    phi = np.asarray(phi, dtype=float)
    si, ci = np.sin(inclination), np.cos(inclination)
    cos_psi = -si * np.sin(phi)
    psi = np.arccos(np.clip(cos_psi, -1, 1))
    alpha = beloborodov_alpha(psi, r)
    b = r * np.sin(alpha) / np.sqrt(1 - 1 / r)
    # direction on the sky: the point's direction with the line-of-sight part removed
    dx = np.cos(phi)
    dup = np.sin(phi) * ci
    norm = np.sqrt(dx * dx + dup * dup) + 1e-9
    X, Y = b * dx / norm, b * dup / norm
    # Keplerian speed seen by a static observer, and its line-of-sight part
    beta = np.sqrt(0.5 / np.maximum(r - 1, 1e-3))
    beta = np.minimum(beta, 0.95)
    gamma = 1 / np.sqrt(1 - beta * beta)
    beta_los = spin_sense * beta * (-si * np.cos(phi)) * (np.sin(alpha) / np.maximum(np.sin(psi), 1e-3)).clip(0, 1.5)
    g = np.sqrt(1 - 1 / r) / (gamma * (1 - np.clip(beta_los, -0.95, 0.95)))
    emissivity = r ** -3 * np.clip(1 - np.sqrt(ISCO / r), 0, None)
    return X, Y, g ** 4 * emissivity, g


def point_lens(beta: np.ndarray, theta_e: float) -> tuple[np.ndarray, np.ndarray]:
    """Weak-field lens: image radii θ± = (β ± sqrt(β² + 4θ_E²)) / 2 for source offset β."""
    beta = np.asarray(beta, dtype=float)
    root = np.sqrt(beta * beta + 4 * theta_e * theta_e)
    return (beta + root) / 2, (beta - root) / 2


def shadow_over_horizon() -> float:
    """Shadow diameter / horizon diameter for Schwarzschild: (3√3/2) ≈ 2.6."""
    return SHADOW_RADIUS


# ---------------------------------------------------------------------------
# Chapter 10 — thermodynamics and Hawking radiation
# ---------------------------------------------------------------------------


def planck_length() -> float:
    """ℓ_P = sqrt(ħG/c³)."""
    return sqrt(HBAR * G_NEWTON / C_LIGHT ** 3)


def horizon_area(M: float) -> float:
    return 4 * pi * schwarzschild_radius(M) ** 2


def bh_entropy(M: float) -> float:
    """S/k_B = A / (4 ℓ_P²) = k_B c³ A / (4 G ħ) / k_B."""
    return horizon_area(M) / (4 * planck_length() ** 2)


def bh_entropy_two_forms_agree(M: float = M_SUN) -> bool:
    a = C_LIGHT ** 3 * horizon_area(M) / (4 * G_NEWTON * HBAR)
    return abs(a / bh_entropy(M) - 1) < 1e-12


def hawking_temperature(M: float) -> float:
    """T_H = ħ c³ / (8 π G M k_B) (kelvin)."""
    return HBAR * C_LIGHT ** 3 / (8 * pi * G_NEWTON * M * K_B)


HAWKING_TABLE = {   # label -> mass in kg (the brief's table)
    "m87": M87_MSUN * M_SUN, "sgr_a": SGR_A_MSUN * M_SUN, "ten_suns": 10 * M_SUN, "sun": M_SUN,
    "earth": M_EARTH, "mountain": 1e12,
}


def evaporation_time(M: float) -> float:
    """t_evap ≈ 5120 π G² M³ / (ħ c⁴) (seconds; photons only, no greybody factors)."""
    return 5120 * pi * G_NEWTON ** 2 * M ** 3 / (HBAR * C_LIGHT ** 4)


def evaporation_years(M: float) -> float:
    return evaporation_time(M) / YEAR


def evaporating_mass(t: np.ndarray) -> np.ndarray:
    """M(t)/M0 = (1 - t/t_evap)^(1/3)."""
    t = np.clip(np.asarray(t, dtype=float), 0, 1)
    return (1 - t) ** (1 / 3)


def planck_spectrum(x: np.ndarray) -> np.ndarray:
    """Spectral shape x³/(e^x - 1), x = hν / k T (normalised to peak 1)."""
    x = np.asarray(x, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        y = np.where(x > 1e-6, x ** 3 / np.expm1(x), 0.0)
    return y / 1.4214354727


def greybody(x: np.ndarray, cut: float = 1.6) -> np.ndarray:
    """A schematic transmission factor: low frequencies scatter back off the curved geometry."""
    x = np.asarray(x, dtype=float)
    return x ** 2 / (x ** 2 + cut ** 2)


def peeling_rays(count: int = 7, start: float = 1.0, ratio: float = 0.32) -> list[np.ndarray]:
    """Outgoing rays launched just outside the horizon, each a factor ``ratio`` closer.

    They peel away at evenly spaced later times: the exponential squeeze of Hawking modes."""
    rays = []
    for k in range(count):
        r0 = 1 + start * ratio ** k
        rays.append(outgoing_ray(r0, 26.0, 600))
    return rays


# ---------------------------------------------------------------------------
# Chapter 11 — information
# ---------------------------------------------------------------------------


def cat_map(points: np.ndarray, n: int, steps: int = 1) -> np.ndarray:
    """Arnold's cat map on an n×n grid: (x, y) -> (x + y, x + 2y) mod n. Negative steps invert it."""
    p = np.asarray(points, dtype=int).copy()
    for _ in range(abs(steps)):
        x, y = p[:, 0], p[:, 1]
        if steps > 0:
            p = np.column_stack([(x + y) % n, (x + 2 * y) % n])
        else:
            p = np.column_stack([(2 * x - y) % n, (y - x) % n])
    return p


def book_pixels(n: int = 41) -> np.ndarray:
    """Pixels of a small open-book icon on an n×n grid (the picture the cat map scrambles)."""
    pts = []
    c = n // 2
    for x in range(n):
        for y in range(n):
            dx = x - c
            # two pages, tilted slightly, with ruled lines of 'text'
            top = int(0.30 * n) + abs(dx) // 6
            bottom = -int(0.26 * n) + abs(dx) // 6
            inside = 1 <= abs(dx) <= int(0.42 * n) and bottom <= y - c <= top
            spine = dx == 0 and bottom - 1 <= y - c <= top - 1
            edge = abs(dx) in (1, int(0.42 * n)) or y - c in (top, bottom)
            line = (y - c - bottom) % 4 == 2 and 3 <= abs(dx) <= int(0.38 * n) and y - c < top - 2
            if spine or (inside and (edge or line)):
                pts.append((x, y))
    return np.array(pts)


def page_curve(t: np.ndarray, kappa: float = 1.0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Schematic entropies during evaporation (initial black hole entropy = 1).

    S_BH(t) = (1 - t)^(2/3); Hawking's radiation entropy κ(1 - S_BH); the unitary
    (Page) curve is the smaller of the two. Returns (hawking, page, s_bh)."""
    t = np.clip(np.asarray(t, dtype=float), 0, 1)
    s_bh = (1 - t) ** (2 / 3)
    hawking = kappa * (1 - s_bh)
    return hawking, np.minimum(hawking, s_bh), s_bh


def page_time(kappa: float = 1.0) -> float:
    """When the two curves cross: κ(1 - S) = S, S = (1 - t)^(2/3)."""
    s = kappa / (1 + kappa)
    return 1 - s ** 1.5


# ---------------------------------------------------------------------------
# Chapter 12 — singularity, Penrose diagram, Planck scale
# ---------------------------------------------------------------------------


def kretschmann(r: np.ndarray, M: float = 0.5) -> np.ndarray:
    """K = 48 G²M² / (c⁴ r⁶) in geometric units (G = c = 1; M = 1/2 makes r_s = 1)."""
    r = np.asarray(r, dtype=float)
    return 48 * M * M / r ** 6


def kruskal(r: float, t: float) -> tuple[float, float]:
    """Kruskal–Szekeres (T, X) for Schwarzschild (r, t), r_s = 1, both regions (r > 1 and r < 1)."""
    if r > 1:
        s = sqrt(r - 1) * np.exp(r / 2)
        return s * np.sinh(t / 2), s * np.cosh(t / 2)
    s = sqrt(1 - r) * np.exp(r / 2)
    return s * np.cosh(t / 2), s * np.sinh(t / 2)


def penrose_point(T: float, X: float) -> tuple[float, float]:
    """Compactify Kruskal (T, X): U = T - X, V = T + X -> arctan; returns (time, space) in the diagram."""
    u, v = np.arctan(T - X), np.arctan(T + X)
    return (u + v) / 2, (v - u) / 2


def penrose_constant_r(r: float, samples: int = 200, t_max: float = 12.0) -> np.ndarray:
    """A curve of constant r in the Penrose diagram (right exterior or black-hole interior)."""
    pts = []
    for t in np.linspace(-t_max, t_max, samples):
        T, X = kruskal(r, t)
        pts.append(penrose_point(T, X))
    return np.array(pts)


def penrose_infall(r_start: float = 4.0, samples: int = 300, shift: float = 0.0) -> np.ndarray:
    """Free fall from rest at infinity drawn in the Penrose diagram, smoothly through the horizon to r = 0.

    Uses ingoing Eddington–Finkelstein time: V = exp((t* + r)/2), U = (1 - r) e^r / V (so UV = (1 - r) e^r),
    then compactifies. ``shift`` slides the worldline in time (a later start). Returns (n, 2) (time, space)."""
    r = np.linspace(r_start, 1e-4, samples)
    ts = infall_ef_time(r) + shift
    V = np.exp((ts + r) / 2)
    U = (1 - r) * np.exp(r) / V
    T, X = (U + V) / 2, (V - U) / 2
    return np.array([penrose_point(a, b) for a, b in zip(T, X)])


def penrose_singularity_is_flat(samples: int = 9) -> bool:
    """UV = 1 maps to u + v = π/2: the singularity is a horizontal line (a moment, not a place)."""
    heights = []
    for X in np.linspace(-0.9, 0.9, samples):
        T = sqrt(1 + X * X)
        heights.append(penrose_point(T, X)[0])
    return float(np.ptp(heights)) < 1e-9


def planck_orders_below_proton() -> float:
    return log10(PROTON_RADIUS_M / planck_length())


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def verify() -> list[str]:
    failures: list[str] = []

    def check(ok: bool, message: str) -> None:
        if not ok:
            failures.append(message)

    rs = rs_table()
    check(abs(rs["human"] / 1.04e-25 - 1) < 0.01, f"human r_s {rs['human']:.3g}")
    check(abs(rs["earth"] * 1e3 - 8.87) < 0.01, f"Earth r_s {rs['earth']:.4g}")
    check(abs(rs["sun"] / 1e3 - 2.95) < 0.01, f"Sun r_s {rs['sun']:.4g}")
    check(abs(rs["sgr_a"] / 1e9 - 11.8) < 0.1, f"Sgr A* r_s {rs['sgr_a']:.4g}")
    check(abs(rs["m87"] / 1e12 - 19.2) < 0.1, f"M87* r_s {rs['m87']:.4g}")
    check(abs(radius_for_escape_speed(M_SUN, C_LIGHT) - rs["sun"]) < 1e-6, "v_e = c gives r_s")
    for x, want in zip(DILATION_TABLE, (94.87, 81.65, 70.71, 30.15, 9.95, 1.00)):
        check(abs(100 * clock_rate(x) - want) < 0.01, f"clock rate at {x}")
    check(abs(gps_gravity_gain_us_per_day() - 45.7) < 0.3, f"GPS gravity {gps_gravity_gain_us_per_day():.2f}")
    check(abs(gps_speed_loss_us_per_day() - 7.2) < 0.2, f"GPS speed {gps_speed_loss_us_per_day():.2f}")
    temps = {k: hawking_temperature(m) for k, m in HAWKING_TABLE.items()}
    check(abs(temps["sun"] / 6.17e-8 - 1) < 0.01, "T_H Sun")
    check(abs(temps["m87"] / 9.5e-18 - 1) < 0.01, "T_H M87*")
    check(abs(temps["sgr_a"] / 1.54e-14 - 1) < 0.01, "T_H Sgr A*")
    check(abs(temps["earth"] / 0.0205 - 1) < 0.01, "T_H Earth")
    check(abs(temps["mountain"] / 1.23e11 - 1) < 0.01, "T_H 1e12 kg")
    check(66.5 < log10(evaporation_years(M_SUN)) < 67.5, "Sun evaporates in ~1e67 yr")
    check(abs(evaporation_time(10 * M_SUN) / evaporation_time(M_SUN) - 1000) < 1e-6, "t ∝ M³")
    check(bh_entropy_two_forms_agree(), "two forms of S_BH agree")
    check(abs(planck_length() / 1.616e-35 - 1) < 0.001, "Planck length")
    check(abs(extractable_fraction(1.0) - (1 - 1 / sqrt(2))) < 1e-12, "29 percent at maximal spin")
    check(abs(kerr_horizon(0.0) - 2.0) < 1e-12 and abs(kerr_horizon(1.0) - 1.0) < 1e-12, "Kerr horizon limits")
    check(np.allclose(kerr_ergosphere(np.array([np.pi / 2]), 0.9), 2.0), "ergosphere reaches 2M at the equator")
    check(abs(s2_mass_msun() / 4.1e6 - 1) < 0.05, f"S2 mass {s2_mass_msun():.3g}")
    check(abs(gw150914_radiated_msun() - 3.0) < 1e-9, "GW150914 radiated 3 Suns")
    check(50 < most_bound_mass_number() < 70, f"binding peak at A = {most_bound_mass_number()}")
    for r in (1.2, 2.0, 5.0):
        cone = ef_cone(r)
        check(np.all(cone[:, 0] >= -1 - 1e-9) and abs(cone[:, 0].max() - ef_slopes(r)[1]) < 1e-9, "EF cone edges")
    check(ef_slopes(1.0)[1] == 0.0 and ef_slopes(0.5)[1] < 0, "cones tip over at and inside the horizon")
    ray = outgoing_ray(0.9, 3.0)
    check(ray[-1, 1] < 0.9, "outgoing light inside the horizon still falls")
    sig = infall(6.0, 12, 0.6)
    check(bool(np.all(np.diff(sig["arrive"], 2) > 0)) and bool(np.all(np.diff(sig["ratio"]) < 0)),
          "flashes arrive ever later and ever redder")
    rp = null_geodesic(CRITICAL_IMPACT * 0.95)
    check(np.hypot(*rp[-1]) < 1.05, "rays inside the critical impact parameter are captured")
    re = null_geodesic(CRITICAL_IMPACT * 1.3)
    check(np.hypot(*re[-1]) > 5, "rays outside escape")
    check(penrose_singularity_is_flat(), "the singularity is a horizontal line in the Penrose diagram")
    path = penrose_infall(4.0, 400)
    check(float(np.max(np.linalg.norm(np.diff(path, axis=0), axis=1))) < 0.05, "infall is continuous in the Penrose diagram")
    check(abs(path[-1, 0] - np.pi / 4) < 1e-3, "infall ends on the singularity (time = π/4)")
    check(abs(page_time() - (1 - 0.5 ** 1.5)) < 1e-12, "Page time model")
    pix = book_pixels(41)
    check(np.array_equal(cat_map(cat_map(pix, 41, 9), 41, -9), pix), "cat map is exactly reversible")
    check(19.5 < planck_orders_below_proton() < 20.5, "Planck length ~20 orders below a proton")
    check(abs(star_embedding(np.array([3.0]), 3.0)[0] - star_embedding(np.array([3.0 + 1e-9]), 3.0)[0]) < 1e-6,
          "star embedding continuous at the surface")
    rr = np.linspace(0.2, 3.0, 200)
    check(bool(np.all(np.isfinite(infall_ef_time(rr)))) and bool(np.all(np.diff(infall_ef_time(rr)) < 0)),
          "infall is smooth through the horizon in EF time")
    up = vertical_throw(0.7, 6.0)
    check(up[-1, 1] < 1.0001 and up[:, 1].max() > 1.1, "a slow throw falls back")
    check(vertical_throw(1.05, 6.0)[-1, 1] > 3.0, "faster than escape speed keeps going")
    xi, th = lane_emden(3.0)
    check(abs(xi[-1] - 6.8968) < 0.01, f"n = 3 polytrope surface at xi = {xi[-1]:.4f}")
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
    print("Physics check passed: radii, clocks, GPS, tides, Kerr, S2, GW150914, Hawking T, entropy, "
          "evaporation, cones, rays, geodesics, Penrose diagram, Page curve, cat map, embeddings.")
