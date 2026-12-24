"""Every number the film shows or speaks, computed from physical constants.

Nothing here imports Manim, so ``python -m utils.physics_models`` checks the
models with plain numbers. Scenes and narration never type a value that this
module can compute; ``python -m utils.field_data`` confirms that every number
the narrator says still matches what is computed here.

Models, and the simplification each one makes (named again in the README):

* ``dipole_field`` / ``field_line`` — a bar magnet as two opposite poles.
* ``double_slit``    — far-field two-slit intensity under a single-slit
  envelope; detection dots are seeded samples from it.
* ``VacuumField``    — a free scalar field on a small 2D patch: independent
  modes with zero-point variance 1/(2ω) (ħ = 1), finite cutoff. Each seed is
  one sample of the ground-state distribution of field values; the slow motion
  between them is classical mode evolution, for display.
* ``mexican_hat``    — schematic Higgs potential (shape, not data).
* ``casimir_pressure`` — ideal parallel plates, perfect conductors, T = 0.
* ``chain_displacement`` — a lattice wave in a crystal (a phonon mode).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from math import pi, sqrt

import numpy as np

# ---------------------------------------------------------------------------
# Constants: CODATA 2018 (exact where SI defines them), PDG 2024 masses
# ---------------------------------------------------------------------------

C_LIGHT = 299_792_458.0           # m/s (exact)
H_PLANCK = 6.62607015e-34         # J s (exact)
HBAR = H_PLANCK / (2 * pi)        # J s
E_CHARGE = 1.602176634e-19        # C (exact)
M_E = 9.1093837015e-31            # kg
AMU = 1.66053906660e-27           # kg
MU0 = 1.25663706212e-6            # N/A^2
EPS0 = 8.8541878128e-12           # F/m
G_NEWTON = 6.67430e-11            # m^3 kg^-1 s^-2
SECONDS_PER_DAY = 86_400.0

ME_C2_KEV = M_E * C_LIGHT ** 2 / E_CHARGE / 1e3      # 511 keV
PROTON_MEV = 938.272
UP_MEV, DOWN_MEV = 2.16, 4.70                         # MS-bar at 2 GeV (PDG)
HIGGS_GEV = 125.2
HIGGS_LIFETIME_S = 1.6e-22                            # Standard Model prediction


def c_from_maxwell() -> float:
    """Maxwell's prediction: c = 1 / sqrt(mu0 eps0)."""
    return 1.0 / sqrt(MU0 * EPS0)


# ---------------------------------------------------------------------------
# The apple
# ---------------------------------------------------------------------------

APPLE_KG = 0.15                   # a medium apple
WATER_Z_OVER_A = 10 / 18.015      # an apple is mostly water (sugars are close to this, 0.533)
APPLE_K_MG_PER_100G = 107.0       # potassium, USDA FoodData Central (raw apple with skin)
K40_BQ_PER_G = 31.0               # activity of natural potassium
K40_BETA_PLUS = 1.0e-5            # beta-plus branch of potassium-40 (about 0.001 %)


def apple_electrons() -> float:
    return APPLE_KG * WATER_Z_OVER_A / AMU


def apple_positrons_per_day() -> float:
    grams = APPLE_K_MG_PER_100G * APPLE_KG * 1000 / 100 / 1000
    return grams * K40_BQ_PER_G * K40_BETA_PLUS * SECONDS_PER_DAY


# ---------------------------------------------------------------------------
# Classical fields
# ---------------------------------------------------------------------------


def room_temperature(x: np.ndarray, z: np.ndarray) -> np.ndarray:
    """0 (cold window, x = -1) to 1 (warm heater, x = +1), with a gentle bend across the room."""
    x, z = np.asarray(x, dtype=float), np.asarray(z, dtype=float)
    return np.clip(0.5 + 0.5 * np.tanh(1.6 * x) / np.tanh(1.6) - 0.10 * (1 - np.cos(pi * z / 2)) * (1 - x * x), 0, 1)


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
# Quanta
# ---------------------------------------------------------------------------

BLUE_NM, RED_NM, GREEN_NM = 450.0, 700.0, 550.0


def photon_energy_j(wavelength_nm: float) -> float:
    return H_PLANCK * C_LIGHT / (wavelength_nm * 1e-9)


def photons_per_second(watts: float, wavelength_nm: float = GREEN_NM) -> float:
    return watts / photon_energy_j(wavelength_nm)


def oscillator_level(n: int) -> float:
    """E_n / (hbar omega) = n + 1/2: equal steps above a floor that is not zero."""
    return n + 0.5


def oscillator_amplitude(n: int) -> float:
    """Turning point of the n-th level, x = sqrt(2n + 1) (hbar = m = omega = 1)."""
    return sqrt(2 * n + 1)


def double_slit(x: np.ndarray, fringe: float = 1.2, envelope: float = 5.2) -> np.ndarray:
    """Far-field intensity: cos^2 fringes under a sinc^2 single-slit envelope."""
    x = np.asarray(x, dtype=float)
    return np.cos(pi * x / fringe) ** 2 * np.sinc(x / envelope) ** 2


def double_slit_samples(count: int, seed: int, span: float = 3.4) -> np.ndarray:
    """Positions of ``count`` single detections, sampled from ``double_slit``."""
    rng = np.random.default_rng(seed)
    out: list[float] = []
    while len(out) < count:
        x = rng.uniform(-span, span, 4 * count)
        out.extend(x[rng.uniform(0, 1, x.size) < double_slit(x)].tolist())
    return np.array(out[:count])


def pauli_filling(electrons: int) -> list[int]:
    """Electrons per layer when each state takes one: 2, 8, 8, ... (the first shells)."""
    layers = []
    for capacity in (2, 8, 8):
        take = min(electrons, capacity)
        if take:
            layers.append(take)
        electrons -= take
    return layers


# ---------------------------------------------------------------------------
# The Standard Model
# ---------------------------------------------------------------------------

STANDARD_MODEL = {
    "quarks": ("u", "d", "s", "c", "b", "t"),
    "leptons": ("e", "\\mu", "\\tau", "\\nu_e", "\\nu_\\mu", "\\nu_\\tau"),
    "forces": ("\\gamma", "g", "W", "Z"),
    "higgs": ("H",),
}


def particle_kinds() -> int:
    return sum(len(group) for group in STANDARD_MODEL.values())


def higgs_in_protons() -> float:
    return HIGGS_GEV * 1000 / PROTON_MEV


def mexican_hat(r: np.ndarray) -> np.ndarray:
    """Schematic V(|H|): a hill of height 1 at zero, a round valley of height 0 at r = 1."""
    return (np.asarray(r, dtype=float) ** 2 - 1) ** 2


def quark_mass_percent() -> float:
    return 100 * (2 * UP_MEV + DOWN_MEV) / PROTON_MEV


# ---------------------------------------------------------------------------
# The vacuum
# ---------------------------------------------------------------------------


@dataclass
class VacuumField:
    """One seeded sample of the lowest-energy state of a free scalar field on an Lx × Lz patch."""

    seed: int
    lx: float = 13.0
    lz: float = 5.4
    mass: float = 0.8
    cutoff: float = 5.0
    kx: np.ndarray = field(init=False)
    kz: np.ndarray = field(init=False)
    omega: np.ndarray = field(init=False)
    a: np.ndarray = field(init=False)
    b: np.ndarray = field(init=False)

    def __post_init__(self) -> None:
        nx, nz = np.meshgrid(np.arange(-10, 11), np.arange(-4, 5))
        kx, kz = 2 * pi * nx.ravel() / self.lx, 2 * pi * nz.ravel() / self.lz
        keep = np.hypot(kx, kz) <= self.cutoff
        self.kx, self.kz = kx[keep], kz[keep]
        self.omega = np.sqrt(self.mass ** 2 + self.kx ** 2 + self.kz ** 2)
        rng = np.random.default_rng(self.seed)
        sigma = np.sqrt(1 / (2 * self.omega) / len(self.omega))
        self.a = rng.standard_normal(len(self.omega)) * sigma
        self.b = rng.standard_normal(len(self.omega)) * sigma

    def value(self, X: np.ndarray, Z: np.ndarray, t: float = 0.0) -> np.ndarray:
        phase = np.multiply.outer(X, self.kx) + np.multiply.outer(Z, self.kz) - self.omega * t
        return np.cos(phase) @ self.a + np.sin(phase) @ self.b

    def variance(self) -> float:
        """Zero-point variance of the field value at any point, in the drawn units."""
        return float(np.mean(1 / (2 * self.omega)))


def casimir_pressure(a: float) -> float:
    """|F/A| = pi^2 hbar c / (240 a^4), in pascals, for a gap a in metres."""
    return pi ** 2 * HBAR * C_LIGHT / (240 * a ** 4)


# ---------------------------------------------------------------------------
# The bottom, and below
# ---------------------------------------------------------------------------

G_TEST_RELATIVE = 1e-12           # Fan et al., PRL 130, 071801 (2023): theory vs experiment, 1 part in 10^12
MOON_M = 3.844e8                  # mean Earth-Moon distance
ATOM_M = 1.0e-10                  # typical atomic diameter (order of magnitude)
UNIVERSE_M = 8.8e26               # diameter of the observable universe


def planck_length() -> float:
    return sqrt(HBAR * G_NEWTON / C_LIGHT ** 3)


def moon_error_mm() -> float:
    return MOON_M * G_TEST_RELATIVE * 1000


def string_if_atom_were_universe() -> float:
    """Height in metres of a Planck-length string if an atom were blown up to the observable universe."""
    return planck_length() * UNIVERSE_M / ATOM_M


def chain_displacement(x: np.ndarray, t: float, *, k: float = 0.9, amp: float = 0.32, spacing: float = 0.55) -> np.ndarray:
    """Transverse displacement of a travelling lattice wave, omega = 2 sin(k a / 2) / a (nearest-neighbour springs)."""
    omega = 2 * np.sin(k * spacing / 2) / spacing
    return amp * np.sin(k * np.asarray(x, dtype=float) - omega * t)


# ---------------------------------------------------------------------------
# History (years as spoken)
# ---------------------------------------------------------------------------

HISTORY = {
    "maxwell": 1865, "michelson_morley": 1887, "planck": 1900, "einstein": 1905, "pauli": 1925,
    "anderson": 1932, "casimir": 1948, "tonomura": 1989, "lamoreaux": 1997, "higgs": 2012,
}


def verify() -> list[str]:
    failures: list[str] = []

    def check(ok, message: str) -> None:
        if not ok:
            failures.append(message)

    check(abs(c_from_maxwell() - C_LIGHT) < 1.0, "1/sqrt(mu0 eps0) = c")
    check(abs(ME_C2_KEV - 511) < 0.1, "electron rest energy 511 keV")
    check(photon_energy_j(BLUE_NM) > photon_energy_j(RED_NM), "blue photons carry more energy than red")
    steps = np.diff([oscillator_level(n) for n in range(6)])
    check(np.allclose(steps, 1) and oscillator_level(0) > 0, "equal steps above a non-zero floor")
    s = double_slit_samples(4000, 3)
    check((np.abs(s) < 0.25).sum() > 6 * ((s > 0.5) & (s < 0.7)).sum(), "samples avoid the dark fringe")
    check(pauli_filling(6) == [2, 4] and pauli_filling(11) == [2, 8, 1], "carbon 2,4; sodium 2,8,1")
    check(particle_kinds() == 17, "seventeen kinds of particle")
    check(mexican_hat(0) == 1 and mexican_hat(1) == 0, "hat: hill at zero, valley at one")
    values = np.array([VacuumField(seed).value(np.array([1.0, -2.0]), np.array([0.3, 1.1])) for seed in range(3000)])
    v = VacuumField(0)
    check(abs(values.mean()) < 0.03, "vacuum mean value is zero")
    check(abs(values.var() / v.variance() - 1) < 0.08, "vacuum variance = mean of 1/(2 omega)")
    check(abs(casimir_pressure(1e-7) - 13.0) < 0.1, "Casimir pressure 13 Pa at 100 nm")
    check(abs(planck_length() - 1.616e-35) < 0.001e-35, "Planck length")
    line = field_line(1.2)
    check(np.hypot(line[-1][0] + 1, line[-1][1]) < 0.2, "field lines run from N to S")
    return failures


if __name__ == "__main__":
    problems = verify()
    if problems:
        print("Model check FAILED:")
        for problem in problems:
            print("  -", problem)
        raise SystemExit(1)
    print("Model check passed: constants, magnet, quanta, double slit, Pauli filling, Standard Model count, Higgs hat, "
          "vacuum statistics, Casimir, Planck scale.")
