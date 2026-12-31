"""Every number the film shows or speaks, computed from physical constants.

Nothing here imports Manim, so ``python -m utils.physics_models`` checks the
models with plain numbers. Scenes and narration never type a value that this
module can compute; ``python -m utils.qft_data`` confirms that every number
the narrator says still matches what is computed here.

Models, and the simplification each one makes (named again in the README):

* ``oscillator_*``  — the quantum harmonic oscillator (ħ = m = ω = 1 units).
* ``chain_modes``   — N masses joined by springs, fixed ends: exact normal
  modes from the dynamical matrix. Drives the chain and guitar-string shots.
* ``LatticeField``  — a free massive scalar field on a periodic 1D lattice.
  Its vacuum is a Gaussian with covariance G_ij = (1/N) Σ_k cos(k r)/(2 ω_k);
  the film's "vacuum snapshots" are seeded samples of that distribution and
  the correlation-vs-distance curve is G itself (an honest toy model, not
  the Standard Model vacuum).
* ``double_slit``   — far-field two-slit intensity with a single-slit
  envelope; detection dots are seeded samples from it.
* ``casimir_pressure`` — ideal parallel plates, perfect conductors, T = 0.
* ``unruh_temperature`` / ``hawking_temperature`` — textbook formulas.
* ``alpha_s_one_loop`` — the one-loop QCD coupling with five flavours,
  Λ chosen so that α_s(M_Z) ≈ 0.118 (shape of asymptotic freedom only).
* ``mexican_hat`` / ``false_vacuum`` — schematic potentials (shapes, not data).
"""

from __future__ import annotations

from dataclasses import dataclass
from math import log, pi, sqrt

import numpy as np

# ---------------------------------------------------------------------------
# CODATA 2018 constants (exact where SI defines them)
# ---------------------------------------------------------------------------

C_LIGHT = 299_792_458.0           # m/s (exact)
H_PLANCK = 6.62607015e-34         # J s (exact)
HBAR = H_PLANCK / (2 * pi)        # J s
E_CHARGE = 1.602176634e-19        # C (exact)
K_B = 1.380649e-23                # J/K (exact)
M_E = 9.1093837015e-31            # kg
MU0 = 1.25663706212e-6            # N/A^2
EPS0 = 8.8541878128e-12           # F/m
G_NEWTON = 6.67430e-11            # m^3 kg^-1 s^-2
EV = E_CHARGE                     # J per eV
M_SUN = 1.98847e30                # kg
AU = 1.495978707e11               # m (exact, IAU 2012)
G_EARTH = 9.81                    # m/s^2, rounded as spoken

ME_C2_MEV = M_E * C_LIGHT ** 2 / EV / 1e6       # 0.511 MeV


def c_from_maxwell() -> float:
    """Maxwell's prediction: c = 1 / sqrt(mu0 eps0)."""
    return 1.0 / sqrt(MU0 * EPS0)


def fine_structure() -> float:
    """alpha = e^2 / (4 pi eps0 hbar c)."""
    return E_CHARGE ** 2 / (4 * pi * EPS0 * HBAR * C_LIGHT)


def sunlight_minutes() -> float:
    return AU / C_LIGHT / 60.0


# ---------------------------------------------------------------------------
# Chapter 2 — classical fields
# ---------------------------------------------------------------------------

ROOM = {"window": 18.0, "middle": 22.0, "heater": 26.0}   # °C, the brief's illustrative room


def room_temperature(x: np.ndarray, z: np.ndarray) -> np.ndarray:
    """A smooth temperature map: a cold window at x = -1, a heater at x = +1.

    Built so that it reads exactly 18 °C at the window, 26 °C at the heater
    and 22 °C midway, with a gentle bump across the room."""
    x = np.asarray(x, dtype=float)
    z = np.asarray(z, dtype=float)
    base = ROOM["middle"] + (ROOM["heater"] - ROOM["window"]) / 2 * np.tanh(1.6 * x) / np.tanh(1.6)
    # Away from the centre line the air is a little cooler; on it (z = 0) the three readings are exact.
    return base - 0.8 * (1 - np.cos(np.pi * z / 2)) * (1 - x * x)


def dipole_field(x: np.ndarray, y: np.ndarray, half: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """Field of a bar magnet modelled as two opposite poles at (±half, 0)."""
    fx = np.zeros_like(x, dtype=float)
    fy = np.zeros_like(y, dtype=float)
    for px, q in ((half, 1.0), (-half, -1.0)):   # N on the right, S on the left
        dx, dy = x - px, y
        r3 = np.maximum((dx * dx + dy * dy) ** 1.5, 1e-3)
        fx += q * dx / r3
        fy += q * dy / r3
    return fx, fy


def field_line(start: np.ndarray, half: float = 1.0, step: float = 0.03, steps: int = 600,
               bound: tuple[float, float] = (7.0, 3.6)) -> np.ndarray:
    """Trace a magnet field line (RK2) from ``start`` until it leaves the box or reaches a pole."""
    pts = [np.asarray(start, dtype=float)]
    for _ in range(steps):
        p = pts[-1]
        fx, fy = dipole_field(np.array(p[0]), np.array(p[1]), half)
        d = np.array([fx, fy]) / max(float(np.hypot(fx, fy)), 1e-9)
        mid = p + 0.5 * step * d
        fx, fy = dipole_field(np.array(mid[0]), np.array(mid[1]), half)
        d = np.array([fx, fy]) / max(float(np.hypot(fx, fy)), 1e-9)
        q = p + step * d
        pts.append(q)
        if abs(q[0]) > bound[0] or abs(q[1]) > bound[1]:
            break
        if min(np.hypot(q[0] - half, q[1]), np.hypot(q[0] + half, q[1])) < 0.12:
            break
    return np.array(pts)


@dataclass(frozen=True)
class EMWave:
    """A plane wave in vacuum: E along y, B along z, travelling along x."""

    wavelength: float = 2.4      # scene units
    amplitude: float = 1.2

    @property
    def k(self) -> float:
        return 2 * pi / self.wavelength


def em_energy_density(E: float, B: float) -> float:
    """u = eps0 E^2 / 2 + B^2 / (2 mu0)."""
    return EPS0 * E * E / 2 + B * B / (2 * MU0)


# ---------------------------------------------------------------------------
# Chapter 3 — quanta, relativity, antimatter
# ---------------------------------------------------------------------------

POTASSIUM_WORK_FUNCTION_EV = 2.3


def photon_energy_ev(wavelength_nm: float) -> float:
    return H_PLANCK * C_LIGHT / (wavelength_nm * 1e-9) / EV


BLUE_NM, RED_NM = 450.0, 700.0


def ejects(wavelength_nm: float) -> bool:
    return photon_energy_ev(wavelength_nm) > POTASSIUM_WORK_FUNCTION_EV


def relativistic_energy(p: float, m: float, c: float = 1.0) -> float:
    return sqrt((p * c) ** 2 + (m * c * c) ** 2)


PAIR_THRESHOLD_MEV = 2 * ME_C2_MEV


# ---------------------------------------------------------------------------
# Chapter 4 — oscillators and field modes (natural units: hbar = m = omega = 1)
# ---------------------------------------------------------------------------


def oscillator_level(n: int) -> float:
    """E_n / (hbar omega) = n + 1/2."""
    return n + 0.5


def hermite_function(n: int, x: np.ndarray) -> np.ndarray:
    """Normalised oscillator eigenfunction psi_n(x) (hbar = m = omega = 1)."""
    x = np.asarray(x, dtype=float)
    h_prev, h = np.zeros_like(x), np.ones_like(x)
    for k in range(n):
        h_prev, h = h, 2 * x * h - 2 * k * h_prev
    norm = 1.0 / sqrt(2 ** n * float(np.prod(np.arange(1, n + 1))) * sqrt(pi))
    return norm * h * np.exp(-x * x / 2)


def ladder_up(n: int) -> float:
    """a† |n> = sqrt(n + 1) |n + 1>."""
    return sqrt(n + 1)


def ladder_down(n: int) -> float:
    """a |n> = sqrt(n) |n - 1>."""
    return sqrt(n)


def number_operator_matrix(dim: int) -> np.ndarray:
    a = np.diag(np.sqrt(np.arange(1, dim)), k=1)
    return a.T @ a


def chain_modes(n: int) -> tuple[np.ndarray, np.ndarray]:
    """Normal modes of n equal masses with equal springs and fixed ends.

    Returns (omegas, shapes) with shapes[:, j] the j-th mode (unit norm).
    Exact: omega_j = 2 sin(j pi / (2 (n + 1))), shape_j(i) ∝ sin(i j pi / (n + 1))."""
    K = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    w2, shapes = np.linalg.eigh(K)
    return np.sqrt(np.maximum(w2, 0)), shapes


def string_mode(j: int, x: np.ndarray, length: float = 1.0) -> np.ndarray:
    return np.sin(j * pi * np.asarray(x, dtype=float) / length)


def cavity_frequency(n: int) -> float:
    """Standing-wave modes of an ideal 1D cavity: omega_n = n omega_1."""
    return float(n)


# ---------------------------------------------------------------------------
# Chapter 5 — identical particles, statistics, the double slit
# ---------------------------------------------------------------------------

ELECTRON = {"mass_kg": M_E, "charge_C": -E_CHARGE, "spin": 0.5}


def fermion_creation_squared() -> np.ndarray:
    """(b†)^2 for one fermionic mode in the basis {|0>, |1>}: the zero matrix."""
    b_dag = np.array([[0.0, 0.0], [1.0, 0.0]])
    return b_dag @ b_dag


def fermion_anticommutator() -> np.ndarray:
    b = np.array([[0.0, 1.0], [0.0, 0.0]])
    return b @ b.T + b.T @ b


def boson_commutator(dim: int = 8) -> np.ndarray:
    a = np.diag(np.sqrt(np.arange(1, dim)), k=1)
    return a @ a.T - a.T @ a


def double_slit(x: np.ndarray, fringe: float = 1.7, envelope: float = 6.5) -> np.ndarray:
    """Far-field intensity: cos^2 fringes (spacing ``fringe``) under a sinc^2 single-slit envelope."""
    x = np.asarray(x, dtype=float)
    return np.cos(pi * x / fringe) ** 2 * np.sinc(x / envelope) ** 2


def double_slit_samples(count: int, seed: int, span: float = 6.0) -> np.ndarray:
    """Positions of ``count`` single detections, sampled from ``double_slit``."""
    rng = np.random.default_rng(seed)
    out = []
    while len(out) < count:
        x = rng.uniform(-span, span, 4 * count)
        keep = rng.uniform(0, 1, x.size) < double_slit(x)
        out.extend(x[keep].tolist())
    return np.array(out[:count])


# ---------------------------------------------------------------------------
# Chapter 6 — the Standard Model and the Higgs
# ---------------------------------------------------------------------------

FERMI_CONSTANT = 1.1663787e-5     # GeV^-2
HIGGS_MASS_GEV = 125.25


def higgs_vev() -> float:
    """v = (sqrt(2) G_F)^(-1/2) ≈ 246 GeV."""
    return (sqrt(2) * FERMI_CONSTANT) ** -0.5


# Pole / MSbar masses in GeV (PDG, rounded): the input to the Yukawa bars.
FERMION_MASSES_GEV = {
    "electron": 0.000511, "up": 0.0022, "down": 0.0047, "muon": 0.1057,
    "bottom": 4.18, "tau": 1.777, "top": 172.7,
}


def yukawa(mass_gev: float) -> float:
    """y_f = sqrt(2) m_f / v."""
    return sqrt(2) * mass_gev / higgs_vev()


def mexican_hat(r: np.ndarray, v: float = 1.0, depth: float = 1.0) -> np.ndarray:
    """V(|H|) with minimum at r = v: depth * ((r/v)^2 - 1)^2 - depth (schematic shape)."""
    r = np.asarray(r, dtype=float)
    return depth * ((r / v) ** 2 - 1) ** 2 - depth


def diphoton_spectrum(m: np.ndarray) -> np.ndarray:
    """ILLUSTRATIVE ONLY: a falling background with a small bump at the Higgs mass."""
    m = np.asarray(m, dtype=float)
    background = np.exp(-(m - 100) / 28)
    bump = 0.18 * np.exp(-((m - HIGGS_MASS_GEV) ** 2) / (2 * 1.8 ** 2))
    return background + bump


# ---------------------------------------------------------------------------
# Chapter 7 — the vacuum: zero-point sums, a lattice field, Lamb, Casimir
# ---------------------------------------------------------------------------


@dataclass
class LatticeField:
    """A free scalar field of mass ``mass`` on a periodic chain of ``n`` sites.

    omega_k^2 = mass^2 + 4 sin^2(k / 2) (lattice spacing 1). The vacuum is a
    Gaussian over field configurations with covariance ``covariance()``."""

    n: int = 96
    mass: float = 0.22

    def omegas(self) -> np.ndarray:
        k = 2 * pi * np.arange(self.n) / self.n
        return np.sqrt(self.mass ** 2 + 4 * np.sin(k / 2) ** 2)

    def correlation(self, r: np.ndarray) -> np.ndarray:
        """G(r) = <0|phi(x) phi(x + r)|0> = (1/N) Σ_k cos(k r) / (2 omega_k)."""
        k = 2 * pi * np.arange(self.n) / self.n
        w = self.omegas()
        r = np.atleast_1d(np.asarray(r, dtype=float))
        return (np.cos(np.outer(r, k)) / (2 * w)).sum(axis=1) / self.n

    def covariance(self) -> np.ndarray:
        idx = np.arange(self.n)
        r = np.abs(idx[:, None] - idx[None, :])
        g = self.correlation(np.arange(self.n))
        return g[r]

    def samples(self, count: int, seed: int) -> np.ndarray:
        """Seeded vacuum configurations: ``count`` draws of phi_1..phi_n."""
        rng = np.random.default_rng(seed)
        L = np.linalg.cholesky(self.covariance() + 1e-12 * np.eye(self.n))
        return (L @ rng.standard_normal((self.n, count))).T

    def zero_point_sum(self, modes: int) -> float:
        """Σ ω_k / 2 over the lowest ``modes`` modes (grows without bound in the continuum)."""
        return float(np.sort(self.omegas())[:modes].sum() / 2)


VACUUM_FIELD = LatticeField()


def continuum_zero_point(cutoff: float) -> float:
    """∫_0^Λ k^3 dk ∝ Λ^4 / 4 — the formal vacuum sum diverges as the cutoff grows."""
    return cutoff ** 4 / 4


LAMB_SHIFT_MHZ = 1057.8


def lamb_shift_ev() -> float:
    return H_PLANCK * LAMB_SHIFT_MHZ * 1e6 / EV


def casimir_pressure(a: float) -> float:
    """|F/A| = pi^2 hbar c / (240 a^4), in pascals, for a gap a in metres."""
    return pi ** 2 * HBAR * C_LIGHT / (240 * a ** 4)


def casimir_ratio_halving() -> float:
    return casimir_pressure(0.5e-6) / casimir_pressure(1e-6)


def casimir_modes_between(n_max: int = 3) -> list[int]:
    """Only whole half-wavelengths fit between ideal plates: n = 1, 2, 3, ..."""
    return list(range(1, n_max + 1))


# ---------------------------------------------------------------------------
# Chapter 8 — entanglement and causality
# ---------------------------------------------------------------------------

SINGLET_SIGN = -1      # measured along the same axis, the spins always disagree
VACUUM_EXPERIMENT_2022 = {"pulse_fs": 195, "light_time_fs": 470}


def singlet_outcomes(count: int, seed: int) -> np.ndarray:
    """Seeded (A, B) outcomes for the singlet measured along one axis: random A, B = -A."""
    rng = np.random.default_rng(seed)
    a = rng.choice([1, -1], size=count)
    return np.column_stack([a, SINGLET_SIGN * a])


def spacelike(dr: float, dt: float, c: float = 1.0) -> bool:
    return abs(dr) > c * abs(dt)


# ---------------------------------------------------------------------------
# Chapter 9 — Unruh and Hawking
# ---------------------------------------------------------------------------


def unruh_temperature(a: float) -> float:
    """T_U = hbar a / (2 pi c k_B), kelvin."""
    return HBAR * a / (2 * pi * C_LIGHT * K_B)


def unruh_acceleration_for(T: float) -> float:
    return T * 2 * pi * C_LIGHT * K_B / HBAR


UNRUH_TABLE = (G_EARTH, 1e6, 1e15)


def hawking_temperature(mass_kg: float) -> float:
    """T_H = hbar c^3 / (8 pi G M k_B), kelvin."""
    return HBAR * C_LIGHT ** 3 / (8 * pi * G_NEWTON * mass_kg * K_B)


def rindler_worldline(tau: np.ndarray, a: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """Uniformly accelerated worldline (c = 1): x = cosh(a tau)/a, t = sinh(a tau)/a."""
    tau = np.asarray(tau, dtype=float)
    return np.cosh(a * tau) / a, np.sinh(a * tau) / a


# ---------------------------------------------------------------------------
# Chapter 10 — QED processes
# ---------------------------------------------------------------------------

ANNIHILATION_PHOTON_KEV = ME_C2_MEV * 1000


# ---------------------------------------------------------------------------
# Chapter 11 — couplings and g - 2
# ---------------------------------------------------------------------------

ALPHA_MZ_INVERSE = 128.0       # roughly 1/128 near the Z mass (measured; quoted, not computed)
M_Z_GEV = 91.1876
LAMBDA_QCD_5 = 0.0885          # GeV: one-loop, five flavours, tuned to alpha_s(M_Z) ≈ 0.118


def alpha_s_one_loop(Q: np.ndarray, nf: int = 5, lam: float = LAMBDA_QCD_5) -> np.ndarray:
    """alpha_s(Q) = 12 pi / ((33 - 2 nf) ln(Q^2 / Lambda^2))."""
    Q = np.asarray(Q, dtype=float)
    return 12 * pi / ((33 - 2 * nf) * np.log(Q * Q / (lam * lam)))


def schwinger_term() -> float:
    """Leading QED anomaly a_e = alpha / (2 pi)."""
    return fine_structure() / (2 * pi)


G_HALF_2023 = "1.00115965218059"     # Fan et al. (2023), uncertainty 13 in the last digits
G_HALF_2023_UNCERTAINTY = 13e-14
G_HALF_PPT = 0.13


def g_half_relative_ppt() -> float:
    return G_HALF_2023_UNCERTAINTY / float(G_HALF_2023) * 1e12


# ---------------------------------------------------------------------------
# Chapter 12 — the proton's mass, lattices, ions
# ---------------------------------------------------------------------------

PROTON_MEV = 938.27
UP_MEV = 2.2
DOWN_MEV = 4.7


def valence_quark_sum() -> float:
    return 2 * UP_MEV + DOWN_MEV


def valence_fraction() -> float:
    return valence_quark_sum() / PROTON_MEV


# Experimental light-hadron masses (MeV, PDG, rounded) shown beside the 2008 lattice result.
HADRON_MASSES_MEV = {"N": 939, "Λ": 1116, "Δ": 1232, "Ω": 1672}
TRAPPED_IONS_2016 = 4


# ---------------------------------------------------------------------------
# Chapter 13 — open questions
# ---------------------------------------------------------------------------


def planck_length() -> float:
    return sqrt(HBAR * G_NEWTON / C_LIGHT ** 3)


def planck_energy_density() -> float:
    """c^7 / (hbar G^2): the naive vacuum energy density with a Planck cutoff, J/m^3."""
    return C_LIGHT ** 7 / (HBAR * G_NEWTON ** 2)


DARK_ENERGY_J_M3 = 1e-9            # order of magnitude, as quoted (≈ 5e-10 J/m^3 measured)


def cosmological_mismatch_orders() -> float:
    return np.log10(planck_energy_density() / DARK_ENERGY_J_M3)


def false_vacuum(phi: np.ndarray) -> np.ndarray:
    """A tilted double well: a higher (false) minimum near -1, a lower (true) one near +1.3 (schematic)."""
    phi = np.asarray(phi, dtype=float)
    return 0.55 * (phi * phi - 1.0) ** 2 - 0.32 * phi + 0.04 * phi ** 3


# ---------------------------------------------------------------------------
# History (years as spoken)
# ---------------------------------------------------------------------------

HISTORY = {
    "faraday": 1830, "maxwell": 1865, "michelson_morley": 1887, "planck": 1900, "einstein": 1905,
    "noether": 1918, "de_broglie": 1924, "heisenberg": 1925, "schrodinger": 1926, "dirac": 1928,
    "anderson": 1932, "lamb": 1947, "casimir": 1948, "schwinger_g2": 1948, "reeh_schlieder": 1961,
    "higgs": 1964, "nobel_qed": 1965, "asymptotic_freedom": 1973, "hawking": 1974, "wilson_lattice": 1974,
    "unruh": 1976, "lamoreaux": 1997, "lattice_masses": 2008, "higgs_discovery": 2012, "konstanz": 2015,
    "innsbruck": 2016, "correlations": 2022, "g_factor": 2023,
}


# ---------------------------------------------------------------------------
# Self-check
# ---------------------------------------------------------------------------


def verify() -> list[str]:
    failures: list[str] = []

    def check(ok: bool, message: str) -> None:
        if not ok:
            failures.append(message)

    check(abs(c_from_maxwell() - C_LIGHT) < 1.0, "1/sqrt(mu0 eps0) = c")
    check(abs(1 / fine_structure() - 137.036) < 0.001, "alpha = 1/137.036")
    check(abs(ME_C2_MEV - 0.511) < 0.001, "electron rest energy 0.511 MeV")
    check(ejects(BLUE_NM) and not ejects(RED_NM), "blue ejects from potassium, red does not")
    check(abs(relativistic_energy(0, 2) - 2) < 1e-12, "E = mc^2 at rest")
    check(all(abs(oscillator_level(n + 1) - oscillator_level(n) - 1) < 1e-12 for n in range(5)), "equal rungs")
    xs = np.linspace(-8, 8, 4001)
    for n in range(4):
        norm = float(np.trapezoid(hermite_function(n, xs) ** 2, xs))
        check(abs(norm - 1) < 1e-6, f"psi_{n} normalised")
    N = number_operator_matrix(6)
    check(np.allclose(np.diag(N), np.arange(6)), "a†a counts quanta")
    w, shapes = chain_modes(12)
    check(np.allclose(w, 2 * np.sin(np.arange(1, 13) * pi / 26)), "chain modes match 2 sin(j pi / 2(n+1))")
    check(np.allclose(fermion_creation_squared(), 0), "(b†)^2 = 0")
    check(np.allclose(fermion_anticommutator(), np.eye(2)), "{b, b†} = 1")
    comm = boson_commutator(8)
    check(np.allclose(np.diag(comm)[:-1], 1), "[a, a†] = 1 (away from truncation)")
    check(abs(higgs_vev() - 246.22) < 0.05, "v = 246 GeV")
    check(0.9 < yukawa(FERMION_MASSES_GEV["top"]) < 1.05, "top Yukawa ≈ 1")
    check(yukawa(FERMION_MASSES_GEV["electron"]) < 1e-5, "electron Yukawa tiny")
    check(abs(lamb_shift_ev() - 4.37e-6) < 0.01e-6, "Lamb shift 4.37e-6 eV")
    check(abs(casimir_ratio_halving() - 16) < 1e-9, "halving the gap gives x16")
    f = VACUUM_FIELD
    g = f.correlation(np.arange(0, 30))
    check(np.all(np.diff(g) < 0) and g[-1] > 0, "vacuum correlation positive and decreasing")
    samples = f.samples(4000, 7)
    check(abs(samples.mean()) < 0.05, "vacuum <phi> ≈ 0")
    check(abs(samples.var() - g[0]) / g[0] < 0.05, "sample variance = G(0)")
    check(f.zero_point_sum(96) > f.zero_point_sum(48) > 0, "zero-point sum grows with modes")
    check(abs(unruh_temperature(G_EARTH) - 3.98e-20) < 0.01e-20, "Unruh at g: 3.98e-20 K")
    check(abs(unruh_temperature(1e6) - 4.05e-15) < 0.01e-15, "Unruh at 1e6: 4.05e-15 K")
    check(abs(unruh_temperature(1e15) - 4.05e-6) < 0.01e-6, "Unruh at 1e15: 4.05e-6 K")
    check(abs(unruh_acceleration_for(1.0) - 2.47e20) < 0.01e20, "1 K needs 2.47e20 m/s^2")
    check(hawking_temperature(M_SUN) < 1e-7, "solar-mass black hole colder than 0.1 microkelvin")
    check(hawking_temperature(10 * M_SUN) < hawking_temperature(M_SUN), "heavier is colder")
    check(abs(PAIR_THRESHOLD_MEV - 1.022) < 0.001, "pair threshold 1.022 MeV")
    check(abs(float(alpha_s_one_loop(M_Z_GEV)) - 0.118) < 0.003, "alpha_s(M_Z) ≈ 0.118")
    check(float(alpha_s_one_loop(1000.0)) < float(alpha_s_one_loop(10.0)), "asymptotic freedom")
    check(abs(schwinger_term() - 0.0011614) < 1e-6, "alpha/2pi = 0.0011614")
    check(abs(g_half_relative_ppt() - G_HALF_PPT) < 0.005, "0.13 ppt")
    check(abs(valence_quark_sum() - 9.1) < 1e-9, "2u + d = 9.1 MeV")
    check(0.009 < valence_fraction() < 0.011, "about one percent")
    check(abs(planck_length() - 1.616e-35) < 0.001e-35, "Planck length")
    check(118 < cosmological_mismatch_orders() < 125, "~120 orders of magnitude")
    phi = np.linspace(-2, 2, 4001)
    V = false_vacuum(phi)
    left, right = V[phi < 0].min(), V[phi > 0].min()
    check(left > right, "false vacuum sits above the true one")
    check(abs(sunlight_minutes() - 8.3) < 0.05, "sunlight takes about eight minutes")
    T = room_temperature(np.array([-1.0, 0.0, 1.0]), np.zeros(3))
    check(np.allclose(T, [ROOM["window"], ROOM["middle"], ROOM["heater"]]), "room reads 18 / 22 / 26")
    check(spacelike(2.0, 1.0) and not spacelike(1.0, 2.0), "spacelike test")
    out = singlet_outcomes(50, 3)
    check(np.all(out[:, 0] == -out[:, 1]), "singlet always opposite")
    return failures


if __name__ == "__main__":
    problems = verify()
    if problems:
        print("Model check FAILED:")
        for problem in problems:
            print("  -", problem)
        raise SystemExit(1)
    print("Model check passed: constants, oscillators, modes, statistics, Higgs, vacuum lattice, "
          "Lamb, Casimir, Unruh, Hawking, couplings, g-2, proton mass, Planck scale.")
