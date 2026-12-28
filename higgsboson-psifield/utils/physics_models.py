"""Every number in *What Is the Higgs Boson, Really?*, computed in one place.

Nothing here imports Manim. Scenes draw what these functions return and the
narration checker (``utils.higgs_data``) turns the same values into the words
the narrator says, so the picture, the voice and the physics cannot disagree.

Sources: particle masses, widths and branching ratios are PDG 2024 (Review of
Particle Physics, Phys. Rev. D 110, 030001) and the LHC Higgs Cross Section
Working Group (CERN Yellow Report 4, 2016); constants are CODATA 2018. The
electroweak crossover temperature is D'Onofrio & Rummukainen, Phys. Rev. D 93,
025003 (2016). LHC numbers are from CERN's LHC facts pages; the 2012 run had
4 TeV per beam.

``python -m utils.physics_models`` runs ``verify()``.
"""

from __future__ import annotations

from collections.abc import Callable
from math import erfc, exp, log, log2, log10, pi, sqrt

import numpy as np

# ---------------------------------------------------------------------------
# Constants (CODATA 2018 unless stated)
# ---------------------------------------------------------------------------

C = 299_792_458.0                  # m/s
HBAR_MEV_S = 6.582_119_569e-22     # MeV s
HBARC_MEV_FM = 197.326_980_4       # MeV fm
K_B_GEV = 8.617_333_262e-14        # GeV per kelvin
G_FERMI = 1.166_378_8e-5           # GeV^-2
U_MEV = 931.494_102_42             # atomic mass unit, MeV/c^2
PLANCK_GEV = 1.220_890e19          # Planck energy, GeV
PROTON_RADIUS_FM = 0.8409          # charge radius (PDG 2024)

# ---------------------------------------------------------------------------
# Particle masses, MeV/c^2 (PDG 2024)
# ---------------------------------------------------------------------------

MASS_MEV = {
    "electron": 0.510_998_95,
    "muon": 105.658_375_5,
    "tau": 1776.86,
    "up": 2.16,
    "down": 4.70,
    "bottom": 4180.0,
    "top": 172_570.0,
    "W": 80_369.2,
    "Z": 91_187.6,
    "higgs": 125_200.0,
    "proton": 938.272_088,
    "neutron": 939.565_421,
    "photon": 0.0,
    "gluon": 0.0,
}
HIGGS_WIDTH_MEV = 4.1              # Standard Model total width at 125 GeV (LHCHXSWG)
HIGGS_SPIN = 0
HIGGS_CHARGE = 0

# What the film shows on the logarithmic ladder (rounded as on screen).
LADDER = ("electron", "muon", "tau", "bottom", "top")

# ---------------------------------------------------------------------------
# History
# ---------------------------------------------------------------------------

HISTORY = {
    "papers": 1964,              # Englert & Brout; Higgs; Guralnik, Hagen & Kibble
    "announcement": ("July", 4, 2012),
    "nobel": 2013,               # Englert and Higgs
    "lederman_book": 1993,       # "The God Particle", Lederman with Teresi
    "higgs_born": ("May", 29, 1929),
    "party": 1993,               # David Miller's one-page analogy
    "hl_lhc": 2030,              # High-Luminosity LHC, planned start (June 2030)
}


def years_waited() -> int:
    return HISTORY["announcement"][2] - HISTORY["papers"]


# ---------------------------------------------------------------------------
# The LHC
# ---------------------------------------------------------------------------

LHC_CIRCUMFERENCE_M = 26_659.0
BEAM_ENERGY_2012_GEV = 4000.0       # 8 TeV collisions in 2012
PEAK_LUMI_2012 = 7.7e33             # cm^-2 s^-1
SIGMA_INELASTIC_8TEV_MB = 74.7      # TOTEM
SIGMA_HIGGS_8TEV_PB = 22.1          # all production modes, LHCHXSWG YR4 (125 GeV)
BR_GAMMA_GAMMA = 2.27e-3


def gamma_factor(energy_gev: float, mass_mev: float = MASS_MEV["proton"]) -> float:
    return energy_gev * 1000 / mass_mev


def speed_shortfall_m_s(energy_gev: float = BEAM_ENERGY_2012_GEV) -> float:
    """How much slower than light a proton of this energy travels, in m/s."""
    g = gamma_factor(energy_gev)
    return C * (1 - sqrt(1 - 1 / g**2))


def laps_per_second() -> float:
    return C / LHC_CIRCUMFERENCE_M


def collisions_per_second_2012() -> float:
    return PEAK_LUMI_2012 * SIGMA_INELASTIC_8TEV_MB * 1e-27


def collisions_per_higgs() -> float:
    """Inelastic proton collisions per Higgs boson produced at 8 TeV."""
    return SIGMA_INELASTIC_8TEV_MB * 1e-3 / (SIGMA_HIGGS_8TEV_PB * 1e-12)


def higgs_in_proton_masses() -> float:
    return MASS_MEV["higgs"] / MASS_MEV["proton"]


# ---------------------------------------------------------------------------
# The Higgs field: vacuum value, couplings, potential
# ---------------------------------------------------------------------------


def vev_gev() -> float:
    """v = (sqrt(2) G_F)^(-1/2) ≈ 246 GeV."""
    return 1 / sqrt(sqrt(2) * G_FERMI)


def yukawa(particle: str) -> float:
    """y_f = sqrt(2) m_f / v."""
    return sqrt(2) * MASS_MEV[particle] / 1000 / vev_gev()


def mass_from_yukawa(y: float) -> float:
    """m_f = y_f v / sqrt(2), in GeV."""
    return y * vev_gev() / sqrt(2)


def hat(r: np.ndarray | float, depth: float = 1.0) -> np.ndarray | float:
    """The Mexican hat in units of v, scaled so the rim height at r = 0 is ``depth``:
    V = depth (r^2 - 1)^2. Minimum ring at r = 1 (the vacuum value)."""
    r = np.asarray(r, dtype=float)
    return depth * (r * r - 1) ** 2


CROSSOVER_T_GEV = 159.5              # D'Onofrio & Rummukainen 2016
G_STAR_EW = 106.75                   # relativistic degrees of freedom in the Standard Model


def warm_hat(r: np.ndarray | float, temperature: float, depth: float = 1.0) -> np.ndarray | float:
    """Schematic finite-temperature potential: V = depth[(t^2 - 1) 2 r^2 + r^4] with t = T / T_c.
    A bowl above T_c, the hat below it (shape only: the real Standard Model change is a smooth crossover)."""
    r = np.asarray(r, dtype=float)
    return depth * (2 * (temperature**2 - 1) * r * r + r**4)


def vacuum_value(temperature: float, smooth: float = 0.06) -> float:
    """Field value at the bottom of ``warm_hat`` (units of v), softened into a smooth crossover.
    Schematic: the lattice result is a crossover, not a sharp transition."""
    x = (1 - temperature**2) / smooth
    soft = smooth * (log(1 + exp(-abs(x))) + max(x, 0.0))
    return sqrt(soft)


def crossover_time_s() -> float:
    """Radiation-era age at the crossover: t = 0.301 g*^(-1/2) M_Pl / T^2 (natural units)."""
    t_inv_gev = 0.301 / sqrt(G_STAR_EW) * PLANCK_GEV / CROSSOVER_T_GEV**2
    return t_inv_gev * HBAR_MEV_S / 1000


def crossover_kelvin() -> float:
    return CROSSOVER_T_GEV / K_B_GEV


# ---------------------------------------------------------------------------
# The Higgs boson
# ---------------------------------------------------------------------------


def higgs_lifetime_s() -> float:
    return HBAR_MEV_S / HIGGS_WIDTH_MEV


def higgs_light_distance_fm() -> float:
    return C * higgs_lifetime_s() * 1e15


def nucleus_diameter_fm(mass_number: int) -> float:
    return 2 * 1.2 * mass_number ** (1 / 3)


# ---------------------------------------------------------------------------
# Forces
# ---------------------------------------------------------------------------


def weak_range_fm() -> float:
    """Reach of a force carried by the W: hbar c / (m_W c^2)."""
    return HBARC_MEV_FM / MASS_MEV["W"]


def weak_range_in_protons() -> float:
    return weak_range_fm() / (2 * PROTON_RADIUS_FM)


# ---------------------------------------------------------------------------
# Everyday mass
# ---------------------------------------------------------------------------

BODY_KG = 70.0
BOWLING_KG = 7.0              # a heavy ten-pin ball
TABLE_TENNIS_KG = 0.0027      # ITTF: 2.7 g
GRAPE_KG = 0.005              # a typical grape
CAR_KG = (1200.0, 2100.0)     # a family car
DARK_TO_ORDINARY = 0.265 / 0.0493       # Planck 2018 density parameters
RECOMBINATION_YR = 380_000
ATLAS_HEIGHT_M = 25.0
ATOM_RADIUS_FM = 5.29e4       # Bohr radius
BODY_Z_OVER_A = 0.095 * 0.992 + 0.905 * 0.5     # hydrogen-rich body: ~9.5 % hydrogen by mass


def push_speed_ratio() -> float:
    """The same push (impulse) sends the table tennis ball this many times faster than the bowling ball."""
    return BOWLING_KG / TABLE_TENNIS_KG


def grape_scaled_top_kg() -> float:
    """If an electron weighed as much as a grape, a top quark would weigh this."""
    return GRAPE_KG * top_to_electron()


def seconds_per_higgs_2012() -> float:
    return collisions_per_higgs() / collisions_per_second_2012()


def light_crossing_of_atom() -> float:
    """Fraction of an atom's width that light crosses during one Higgs lifetime."""
    return higgs_light_distance_fm() / (2 * ATOM_RADIUS_FM)


def quark_sum_mev() -> float:
    return 2 * MASS_MEV["up"] + MASS_MEV["down"]


def proton_quark_fraction() -> float:
    return quark_sum_mev() / MASS_MEV["proton"]


def neutron_quark_fraction() -> float:
    return (MASS_MEV["up"] + 2 * MASS_MEV["down"]) / MASS_MEV["neutron"]


def body_electron_kg(mass_kg: float = BODY_KG) -> float:
    return mass_kg * BODY_Z_OVER_A * MASS_MEV["electron"] / U_MEV


def body_higgs_rest_mass_kg(mass_kg: float = BODY_KG) -> float:
    """Rest masses of electrons plus valence quarks in a body: an illustrative total."""
    protons = BODY_Z_OVER_A
    neutrons = 1 - BODY_Z_OVER_A
    quarks = mass_kg * (protons * proton_quark_fraction() + neutrons * neutron_quark_fraction())
    return quarks + body_electron_kg(mass_kg)


LIGHTER_ELECTRON = 0.1     # thought experiment: the electron made ten times lighter


def bohr_radius_scale(electron_mass_factor: float) -> float:
    """Atom size relative to today's when the electron mass is multiplied by ``factor`` (a0 ∝ 1/m_e)."""
    return 1 / electron_mass_factor


# ---------------------------------------------------------------------------
# Discovery statistics
# ---------------------------------------------------------------------------


def one_sided_p(sigma: float) -> float:
    return 0.5 * erfc(sigma / sqrt(2))


def one_in(sigma: float) -> float:
    return 1 / one_sided_p(sigma)


def coin_heads_in_a_row(sigma: float) -> float:
    return log2(one_in(sigma))


def normal_pdf(x: np.ndarray | float) -> np.ndarray | float:
    x = np.asarray(x, dtype=float)
    return np.exp(-0.5 * x * x) / sqrt(2 * pi)


def invariant_mass(e1: float, e2: float, angle: float) -> float:
    """Mass of the parent of two massless particles: m = sqrt(2 E1 E2 (1 - cos theta))."""
    return sqrt(2 * e1 * e2 * (1 - np.cos(angle)))


def partner_energy(e1: float, angle: float, mass: float = MASS_MEV["higgs"] / 1000) -> float:
    return mass**2 / (2 * e1 * (1 - np.cos(angle)))


# The film's diphoton histogram: a simulated, Asimov-calibrated sample
# (illustrative: signal and background shapes only, not ATLAS or CMS data).
HIST_RANGE = (100.0, 160.0)
HIST_BIN = 2.0
RESOLUTION_GEV = 1.7
BKG_SLOPE_GEV = 28.0
FINAL_SIGNIFICANCE = 5.0
BKG_IN_WINDOW = 2600.0               # final background events within ±2 resolutions of the peak


def _window_fraction_bkg() -> float:
    m = MASS_MEV["higgs"] / 1000
    lo, hi = HIST_RANGE
    norm = BKG_SLOPE_GEV * (1 - exp(-(hi - lo) / BKG_SLOPE_GEV))
    a, b = m - 2 * RESOLUTION_GEV - lo, m + 2 * RESOLUTION_GEV - lo
    return BKG_SLOPE_GEV * (exp(-a / BKG_SLOPE_GEV) - exp(-b / BKG_SLOPE_GEV)) / norm


def histogram_totals() -> tuple[float, float]:
    """(total background, total signal) of the final sample, chosen so S/sqrt(B) = 5 in the window."""
    background = BKG_IN_WINDOW / _window_fraction_bkg()
    signal_in_window = FINAL_SIGNIFICANCE * sqrt(BKG_IN_WINDOW)
    return background, signal_in_window / 0.9545


def significance(fraction_of_data: float) -> float:
    """Expected S/sqrt(B) grows as the square root of the data collected."""
    return FINAL_SIGNIFICANCE * sqrt(max(fraction_of_data, 0.0))


def histogram_events(seed: int, fraction: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """Simulated diphoton masses: (background masses, signal masses) for the given fraction of the data.
    The full sample is drawn once; a fraction is its first slice, so the bump grows as data arrive."""
    rng = np.random.default_rng(seed)
    background, signal = histogram_totals()
    lo, hi = HIST_RANGE
    u = rng.uniform(0, 1, int(round(background)))
    span = 1 - exp(-(hi - lo) / BKG_SLOPE_GEV)
    bkg = lo - BKG_SLOPE_GEV * np.log(1 - u * span)
    sig = rng.normal(MASS_MEV["higgs"] / 1000, RESOLUTION_GEV, int(round(signal)))
    return bkg[: int(len(bkg) * fraction)], sig[: int(len(sig) * fraction)]


def histogram_counts(seed: int, fraction: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """Bin centres and counts of the simulated sample."""
    lo, hi = HIST_RANGE
    edges = np.arange(lo, hi + HIST_BIN / 2, HIST_BIN)
    bkg, sig = histogram_events(seed, fraction)
    counts, _ = np.histogram(np.concatenate([bkg, sig]), edges)
    return (edges[:-1] + edges[1:]) / 2, counts


def background_curve(m: np.ndarray | float, fraction: float = 1.0) -> np.ndarray | float:
    """Expected background per bin."""
    background, _ = histogram_totals()
    lo, hi = HIST_RANGE
    span = 1 - exp(-(hi - lo) / BKG_SLOPE_GEV)
    density = np.exp(-(np.asarray(m, dtype=float) - lo) / BKG_SLOPE_GEV) / (BKG_SLOPE_GEV * span)
    return fraction * background * density * HIST_BIN


# ---------------------------------------------------------------------------
# Particle tracks in a solenoid (event displays)
# ---------------------------------------------------------------------------

CMS_FIELD_T = 3.8


def curvature_radius_m(pt_gev: float, field_t: float = CMS_FIELD_T) -> float:
    """r = p_T / (0.3 B) for a unit charge (r in metres, p_T in GeV)."""
    return pt_gev / (0.3 * field_t)


def helix_track(pt_gev: float, phi0: float, charge: int, length_m: float, field_t: float = CMS_FIELD_T,
                samples: int = 60) -> np.ndarray:
    """Transverse-plane path (metres) of a charged particle leaving the origin at angle ``phi0``."""
    r = curvature_radius_m(pt_gev, field_t)
    s = np.linspace(0, length_m, samples)
    turn = -charge * s / r
    # Circle through the origin, tangent to (cos phi0, sin phi0), bending clockwise for positive charge.
    cx, cy = charge * r * np.sin(phi0), -charge * r * np.cos(phi0)
    ang0 = np.arctan2(-cy, -cx)
    ang = ang0 + turn
    return np.column_stack([cx + r * np.cos(ang), cy + r * np.sin(ang)])


# ---------------------------------------------------------------------------
# Motion on a landscape (the rolling ball, the falling pencil)
# ---------------------------------------------------------------------------


def landscape(r: np.ndarray | float, s: float) -> np.ndarray | float:
    """A family from the bowl (s = 0: r^2) to the hat (s = 1: r^4 - 2 r^2 = (r^2 - 1)^2 - 1).
    The centre stays at height 0; a hump appears once s > 1/3."""
    r = np.asarray(r, dtype=float)
    return (1 - 3 * s) * r * r + s * r**4


def roll_path(slope: Callable[[float], float], x0: float, v0: float, duration: float, *, damping: float = 0.6,
              gain: float = 1.0, steps: int = 3000) -> np.ndarray:
    """Damped motion x'' = -gain V'(x) - damping x' sampled on a uniform grid (RK4). Returns x(t)."""
    dt = duration / steps
    xs = np.empty(steps + 1)
    x, v = float(x0), float(v0)
    xs[0] = x

    def acc(x_, v_):
        return -gain * slope(x_) - damping * v_

    for i in range(steps):
        k1x, k1v = v, acc(x, v)
        k2x, k2v = v + 0.5 * dt * k1v, acc(x + 0.5 * dt * k1x, v + 0.5 * dt * k1v)
        k3x, k3v = v + 0.5 * dt * k2v, acc(x + 0.5 * dt * k2x, v + 0.5 * dt * k2v)
        k4x, k4v = v + dt * k3v, acc(x + dt * k3x, v + dt * k3v)
        x += dt * (k1x + 2 * k2x + 2 * k3x + k4x) / 6
        v += dt * (k1v + 2 * k2v + 2 * k3v + k4v) / 6
        xs[i + 1] = x
    return xs


def sample(path: np.ndarray, fraction: float) -> float:
    """Linear interpolation into a uniformly sampled path, fraction in [0, 1]."""
    index = float(np.clip(fraction, 0, 1)) * (len(path) - 1)
    i = min(int(index), len(path) - 2)
    return float(path[i] * (1 - (index - i)) + path[i + 1] * (index - i))


def pencil_fall(theta0: float = 0.02, duration: float = 1.0, steps: int = 2000) -> np.ndarray:
    """Tilt angle of a pencil falling from its tip (uniform rod pivoting on the table):
    theta'' = k sin(theta), with k chosen so it lands at the end of ``duration``; stops at pi/2."""
    def land_time(k: float) -> float:
        dt, th, om, t = 1e-3, theta0, 0.0, 0.0
        while th < pi / 2 and t < 50:
            om += k * np.sin(th) * dt
            th += om * dt
            t += dt
        return t

    lo, hi = 0.1, 400.0
    for _ in range(60):
        mid = sqrt(lo * hi)
        if land_time(mid) > duration:
            lo = mid
        else:
            hi = mid
    k = hi
    dt = duration / steps
    th, om = theta0, 0.0
    out = np.empty(steps + 1)
    out[0] = th
    for i in range(steps):
        om += k * np.sin(th) * dt
        th = min(th + om * dt, pi / 2)
        out[i + 1] = th
    return out


# ---------------------------------------------------------------------------
# Mysteries
# ---------------------------------------------------------------------------


def top_to_electron() -> float:
    return MASS_MEV["top"] / MASS_MEV["electron"]


FAR_DIP_AT = 4.6     # schematic: where the deeper valley sits along the (compressed) field axis


def metastable_landscape(x: np.ndarray | float, depth: float = 1.0) -> np.ndarray | float:
    """Schematic Higgs potential extended to huge field values (compressed axis, units of v near x = 1).
    Our valley at x = 1 (height 0), a barrier, then a far dip at FAR_DIP_AT whose depth follows
    ``depth``. depth = 1: the far dip lies below our valley (metastable); a small depth: it does not
    (stable). Shape only: the real calculation runs the self-coupling up to ~10^10 GeV and beyond."""
    x = np.asarray(x, dtype=float)
    near = 0.6 * (x * x - 1) ** 2 * np.exp(-(x / 1.9) ** 2)
    far = 3.0 * depth * np.exp(-((x - FAR_DIP_AT) / 0.8) ** 2)
    return near - far


# ---------------------------------------------------------------------------
# An everyday field: a bar magnet
# ---------------------------------------------------------------------------


def dipole_field(x, y, half: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """Field of a bar magnet modelled as two opposite poles at (±half, 0); N on the right."""
    fx, fy = np.zeros_like(x, dtype=float), np.zeros_like(y, dtype=float)
    for px, q in ((half, 1.0), (-half, -1.0)):
        dx, dy = x - px, y
        r3 = np.maximum((dx * dx + dy * dy) ** 1.5, 1e-3)
        fx = fx + q * dx / r3
        fy = fy + q * dy / r3
    return fx, fy


def field_line(angle: float, half: float = 1.0, step: float = 0.03, steps: int = 900,
               bound: tuple[float, float] = (6.5, 4.5)) -> np.ndarray:
    """Trace a line that leaves the N pole at ``angle`` until it reaches the S pole or leaves the box."""
    pts = [np.array([half + 0.15 * np.cos(angle), 0.15 * np.sin(angle)])]

    def direction(p):
        f = np.array(dipole_field(np.array(p[0]), np.array(p[1]), half))
        return f / max(float(np.hypot(*f)), 1e-9)

    for _ in range(steps):
        p = pts[-1]
        q = p + step * direction(p + 0.5 * step * direction(p))
        pts.append(q)
        if abs(q[0]) > bound[0] or abs(q[1]) > bound[1] or np.hypot(q[0] + half, q[1]) < 0.15:
            break
    return np.array(pts)


# ---------------------------------------------------------------------------
# Self-check
# ---------------------------------------------------------------------------


def verify() -> list[tuple[bool, str]]:
    checks = [
        (abs(vev_gev() - 246.22) < 0.05, f"v = {vev_gev():.2f} GeV (246.22)"),
        (abs(yukawa("top") - 0.991) < 0.005, f"top Yukawa {yukawa('top'):.3f} ≈ 1"),
        (abs(mass_from_yukawa(yukawa("muon")) * 1000 - MASS_MEV["muon"]) < 1e-9, "m = y v / sqrt 2 inverts"),
        (abs(hat(1.0)) < 1e-12 and hat(0.0) == 1.0, "hat: rim height 1 at zero field, minimum ring at v"),
        (abs(metastable_landscape(1.0)) < 1e-6 and metastable_landscape(FAR_DIP_AT) < -1
         and metastable_landscape(FAR_DIP_AT, 0.15) > 0 and metastable_landscape(3.0) > 2,
         "metastable sketch: our valley at 0, a barrier, a deeper far dip that a small depth removes"),
        (vacuum_value(1.6) < 0.05 and abs(vacuum_value(0.0) - 1.0) < 0.01, "vacuum value: 0 when hot, v when cold"),
        (all(np.diff([vacuum_value(t) for t in np.linspace(1.6, 0, 50)]) >= 0), "vacuum value grows smoothly as it cools"),
        (5e-12 < crossover_time_s() < 2e-11, f"crossover at t = {crossover_time_s():.2e} s"),
        (1.5e15 < crossover_kelvin() < 2.4e15, f"crossover at {crossover_kelvin():.2e} K"),
        (1.4e-22 < higgs_lifetime_s() < 1.8e-22, f"Higgs lifetime {higgs_lifetime_s():.2e} s"),
        (abs(one_in(5) - 3.49e6) < 0.02e6, f"5 sigma: one in {one_in(5):,.0f}"),
        (abs(laps_per_second() - 11245) < 2, f"{laps_per_second():.0f} laps per second"),
        (7.5 < speed_shortfall_m_s() < 9.0, f"4 TeV protons {speed_shortfall_m_s():.2f} m/s slower than light"),
        (abs(invariant_mass(60, partner_energy(60, 2.4), 2.4) - 125.2) < 1e-9, "invariant mass reconstructs 125.2"),
        (abs(proton_quark_fraction() - 0.0096) < 0.0005, f"quarks are {100 * proton_quark_fraction():.2f}% of a proton"),
        (1200 < grape_scaled_top_kg() < 2100, f"grape electron -> {grape_scaled_top_kg():.0f} kg top quark: a car"),
        (3 < seconds_per_higgs_2012() < 9, f"one Higgs every {seconds_per_higgs_2012():.1f} s at peak 2012 rate"),
        (abs(weak_range_fm() - 2.46e-3) < 0.02e-3, f"weak range {weak_range_fm():.2e} fm"),
        (abs(histogram_totals()[1] * 0.9545 / sqrt(BKG_IN_WINDOW) - 5) < 1e-9, "histogram calibrated to 5 sigma"),
    ]
    # A track must leave the origin along phi0 and curve the right way.
    path = helix_track(20.0, 0.3, +1, 1.0)
    head = path[1] - path[0]
    checks.append((np.allclose(path[0], 0, atol=1e-9) and np.dot(mu_unit(head), [np.cos(0.3), np.sin(0.3)]) > 0.99,
                   "tracks start at the vertex along phi0"))
    checks.append((abs(np.linalg.norm(path[-1] - path[0]) - 1.0) < 0.01, "a stiff 20 GeV track is nearly straight"))
    return checks


def mu_unit(v) -> np.ndarray:
    v = np.asarray(v, dtype=float)
    return v / np.linalg.norm(v)


def main() -> int:
    failed = False
    for ok, label in verify():
        print(("ok   " if ok else "FAIL ") + label)
        failed |= not ok
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
