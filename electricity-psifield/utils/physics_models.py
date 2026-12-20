"""Every number the film shows or speaks, computed from physical constants.

Nothing here imports Manim, so ``python -m utils.physics_models`` checks the
models with plain numbers. Scenes and narration never type a value that this
module can compute; ``python -m utils.electricity_data`` confirms that every
number the narrator says still matches what is computed here.

Models, and the simplifications each one makes (named again in the README):

* ``WIRE``      — drift speed from I = n e A v_d, one conduction electron per
  copper atom (the free-electron count, not copper's full band structure).
* ``FERMI``     — the ideal three-dimensional free-electron gas.
* ``fcc_*``     — copper's face-centred cubic lattice; n = 4 / a^3 agrees with
  the density-based n, which is the film's cross-check.
* ``chain_levels`` — tight-binding levels of N atoms in a row, one orbital each.
* ``nearly_free_bands`` — a 1D electron in a weak cosine potential, solved in
  a plane-wave basis; the gap at the zone edge is 2|V1|.
* ``DRUDE``     — relaxation time and mean free path from copper's measured
  resistivity, with the Fermi velocity (Sommerfeld's correction to Drude).
* ``bloch_gruneisen`` — phonon resistivity of copper plus a residual term
  (shape only: the residual value is illustrative).
* ``COAX`` / ``RESISTOR`` — Poynting flux through an ideal coaxial cable and
  into a resistive wire, integrated numerically to recover P = V I.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from math import exp, log10, pi, sqrt

import numpy as np

# ---------------------------------------------------------------------------
# CODATA constants (exact where SI defines them)
# ---------------------------------------------------------------------------

E_CHARGE = 1.602176634e-19        # C
M_E = 9.1093837015e-31            # kg
HBAR = 1.054571817e-34            # J s
H_PLANCK = 6.62607015e-34         # J s
K_B = 1.380649e-23                # J/K
N_A = 6.02214076e23               # 1/mol
MU0 = 1.25663706212e-6            # N/A^2
EPS0 = 8.8541878128e-12           # F/m
C_LIGHT = 299_792_458.0           # m/s (exact)
EV = E_CHARGE                     # J per eV
M_P = 1.67262192369e-27           # kg

ROOM_T = 300.0                    # K, "room temperature" throughout the film


def c_from_maxwell() -> float:
    """Maxwell's prediction: c = 1 / sqrt(mu0 eps0)."""
    return 1.0 / sqrt(MU0 * EPS0)


def kT_eV(T: float = ROOM_T) -> float:
    return K_B * T / EV


# ---------------------------------------------------------------------------
# Copper
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Copper:
    Z: int = 29
    density: float = 8960.0          # kg/m^3
    molar_mass: float = 63.546e-3    # kg/mol
    lattice_a: float = 0.3615e-9     # m, FCC lattice constant
    resistivity: float = 1.68e-8     # ohm m at 20 C
    debye_T: float = 343.0           # K
    configuration: str = r"[\mathrm{Ar}]\,3d^{10}\,4s^{1}"

    @property
    def n_from_density(self) -> float:
        """Atoms per m^3 = conduction electrons per m^3 (one per atom)."""
        return self.density / self.molar_mass * N_A

    @property
    def n_from_lattice(self) -> float:
        """Four atoms per FCC cube of side a."""
        return 4.0 / self.lattice_a ** 3

    @property
    def nearest_distance(self) -> float:
        return self.lattice_a / sqrt(2)

    @property
    def atoms_per_cm3(self) -> float:
        return self.n_from_density * 1e-6


CU = Copper()
N_CU = 8.5e28    # the rounded value the film quotes and uses (both n estimates round to it)


def fcc_points(cells: int = 1) -> np.ndarray:
    """FCC lattice points (in units of a) of a cells^3 block, corners and face centres."""
    pts = set()
    basis = [(0, 0, 0), (0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5)]
    for i in range(cells + 1):
        for j in range(cells + 1):
            for k in range(cells + 1):
                for b in basis:
                    p = (i + b[0], j + b[1], k + b[2])
                    if all(0 <= x <= cells + 1e-9 for x in p):
                        pts.add(p)
    return np.array(sorted(pts), dtype=float)


def fcc_neighbours() -> np.ndarray:
    """The twelve nearest neighbours of an FCC site (units of a): a cuboctahedron."""
    out = []
    for a in (-0.5, 0.5):
        for b in (-0.5, 0.5):
            out += [(a, b, 0.0), (a, 0.0, b), (0.0, a, b)]
    return np.array(out)


def count_nearest(cells: int = 3) -> int:
    """Count neighbours at the shortest distance from a central site, by brute force."""
    pts = fcc_points(cells)
    centre = np.array([cells / 2] * 3)
    centre = pts[np.argmin(np.linalg.norm(pts - centre, axis=1))]
    d = np.linalg.norm(pts - centre, axis=1)
    d = d[d > 1e-9]
    return int(np.sum(np.isclose(d, d.min())))


def diamond_points() -> tuple[np.ndarray, list[tuple[int, int]]]:
    """Atoms of one diamond cubic cell (units of a) and its tetrahedral bonds."""
    fcc = fcc_points(1)
    shifted = fcc[np.all(fcc + 0.25 <= 1.0 + 1e-9, axis=1)] + 0.25
    atoms = np.vstack([fcc, shifted])
    bonds = []
    for i, p in enumerate(atoms):
        for j in range(i + 1, len(atoms)):
            if abs(np.linalg.norm(atoms[j] - p) - sqrt(3) / 4) < 1e-6:
                bonds.append((i, j))
    return atoms, bonds


def graphite_layer(rings: int = 2, bond: float = 1.0) -> tuple[np.ndarray, list[tuple[int, int]]]:
    """A flat honeycomb patch (units of the C-C bond): atoms and bonds."""
    a1 = np.array([1.5, sqrt(3) / 2]) * bond
    a2 = np.array([1.5, -sqrt(3) / 2]) * bond
    pts = []
    for i in range(-rings, rings + 1):
        for j in range(-rings, rings + 1):
            if abs(i + j) > rings:
                continue
            base = i * a1 + j * a2
            pts.append(base)
            pts.append(base + np.array([bond, 0.0]))
    pts = np.unique(np.round(np.array(pts), 6), axis=0)
    keep = np.linalg.norm(pts, axis=1) <= (rings + 0.6) * bond * 1.5
    pts = pts[keep]
    bonds = [(i, j) for i in range(len(pts)) for j in range(i + 1, len(pts))
             if abs(np.linalg.norm(pts[i] - pts[j]) - bond) < 1e-4]
    return pts, bonds


# ---------------------------------------------------------------------------
# Current, charge count and drift speed
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Wire:
    area: float = 1.0e-6        # m^2 (one square millimetre)
    current: float = 1.0        # A
    n: float = N_CU             # m^-3

    @property
    def electrons_per_second(self) -> float:
        return self.current / E_CHARGE

    @property
    def drift_speed(self) -> float:
        return self.current / (self.n * E_CHARGE * self.area)

    @property
    def drift_mm_per_s(self) -> float:
        return self.drift_speed * 1e3

    @property
    def hours_per_metre(self) -> float:
        return 1.0 / self.drift_speed / 3600.0


WIRE = Wire()


@dataclass(frozen=True)
class AlternatingCurrent:
    frequency: float = 50.0
    peak_current: float = 1.0
    wire: Wire = WIRE

    @property
    def reversals_per_second(self) -> int:
        return int(round(2 * self.frequency))

    @property
    def omega(self) -> float:
        return 2 * pi * self.frequency

    @property
    def peak_drift(self) -> float:
        return self.peak_current / (self.wire.n * E_CHARGE * self.wire.area)

    @property
    def amplitude(self) -> float:
        """x(t) = -(v0/omega) cos(omega t): the amplitude of the average displacement."""
        return self.peak_drift / self.omega

    @property
    def amplitude_um(self) -> float:
        return self.amplitude * 1e6

    def drift(self, t: float) -> float:
        return self.peak_drift * np.sin(self.omega * t)

    def displacement(self, t: float) -> float:
        return -self.amplitude * np.cos(self.omega * t)


AC = AlternatingCurrent()
BACTERIUM_UM = 2.0   # a typical rod-shaped bacterium is a few micrometres long


# ---------------------------------------------------------------------------
# The free-electron (Sommerfeld) gas
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class FermiGas:
    n: float = N_CU

    @property
    def k_F(self) -> float:
        return (3 * pi ** 2 * self.n) ** (1 / 3)

    @property
    def E_F(self) -> float:
        return HBAR ** 2 * self.k_F ** 2 / (2 * M_E)

    @property
    def E_F_eV(self) -> float:
        return self.E_F / EV

    @property
    def v_F(self) -> float:
        return sqrt(2 * self.E_F / M_E)

    @property
    def v_F_km_s(self) -> float:
        return self.v_F / 1e3

    @property
    def fermi_temperature(self) -> float:
        return self.E_F / K_B


FERMI = FermiGas()


def fermi_dirac(E, mu: float, T: float):
    """Occupation probability; a sharp step at T = 0."""
    E = np.asarray(E, dtype=float)
    if T <= 0:
        return np.where(E < mu, 1.0, np.where(E > mu, 0.0, 0.5))
    x = np.clip((E - mu) / (K_B * T / EV), -700, 700)
    return 1.0 / (np.exp(x) + 1.0)


def electronic_heat_ratio(T: float = ROOM_T, gas: FermiGas = FERMI) -> float:
    """Sommerfeld C_el / classical (3/2) n k_B = (pi^2 / 3) (k_B T / E_F)."""
    return pi ** 2 / 3 * (K_B * T) / gas.E_F


def fermi_sphere_points(radius: float, step: float = 1.0) -> np.ndarray:
    """Integer k-grid points (scaled by ``step``) inside a sphere: the occupied states."""
    m = int(np.ceil(radius / step))
    r = np.arange(-m, m + 1) * step
    X, Y, Z = np.meshgrid(r, r, r, indexing="ij")
    pts = np.column_stack([X.ravel(), Y.ravel(), Z.ravel()])
    return pts[np.linalg.norm(pts, axis=1) <= radius + 1e-9]


def mean_velocity(points: np.ndarray) -> np.ndarray:
    """Free electrons: v is proportional to k, so <v> is the mean k-point."""
    return np.asarray(points, dtype=float).mean(axis=0)


def drude_walk(count: int, duration: float, *, speed: float = 2.4, tau: float = 0.45, accel=(0.0, 0.0),
               box: tuple[float, float] = (6.0, 2.6), seed: int = 0, dt: float = 1 / 60):
    """Drude's picture as a seeded simulation: straight (or field-bent) flights
    between collisions that randomise the direction; exponential free times
    with mean ``tau``; wrap-around box of half-size ``box``. Returns
    ``(times, positions)`` with positions shaped (steps, count, 2)."""
    rng = np.random.default_rng(seed)
    steps = int(np.ceil(duration / dt)) + 1
    a = np.asarray(accel, dtype=float)
    half = np.asarray(box, dtype=float)
    pos = rng.uniform(-1, 1, (count, 2)) * half
    angle = rng.uniform(0, 2 * pi, count)
    vel = speed * np.column_stack([np.cos(angle), np.sin(angle)])
    clock = rng.exponential(tau, count)
    out = np.empty((steps, count, 2))
    unwrapped = pos.copy()
    for i in range(steps):
        out[i] = (unwrapped + half) % (2 * half) - half
        vel = vel + a * dt
        unwrapped = unwrapped + vel * dt
        clock -= dt
        hit = clock <= 0
        if hit.any():
            angle = rng.uniform(0, 2 * pi, hit.sum())
            vel[hit] = speed * np.column_stack([np.cos(angle), np.sin(angle)])
            clock[hit] = rng.exponential(tau, hit.sum())
    return np.arange(steps) * dt, out


# ---------------------------------------------------------------------------
# Orbitals to bands
# ---------------------------------------------------------------------------


def chain_levels(N: int, alpha: float = 0.0, beta: float = -1.0) -> np.ndarray:
    """Eigenvalues of N identical orbitals in a row with nearest-neighbour coupling beta."""
    if N == 1:
        return np.array([alpha])
    H = np.diag([alpha] * N) + np.diag([beta] * (N - 1), 1) + np.diag([beta] * (N - 1), -1)
    return np.linalg.eigvalsh(H)


def chain_levels_exact(N: int, alpha: float = 0.0, beta: float = -1.0) -> np.ndarray:
    j = np.arange(1, N + 1)
    return np.sort(alpha + 2 * beta * np.cos(j * pi / (N + 1)))


def chain_orbital(N: int, index: int) -> np.ndarray:
    """Coefficients of eigenstate ``index`` (0 = lowest) on each site of an N-atom chain."""
    j = index + 1
    c = np.sin(np.arange(1, N + 1) * j * pi / (N + 1))
    return c / np.linalg.norm(c)


def dimer_levels(separation: float, alpha: float = 0.0, beta0: float = -1.4, decay: float = 1.6) -> tuple[float, float]:
    """Bonding / antibonding energies of two atoms whose coupling decays with distance."""
    beta = beta0 * exp(-decay * max(separation - 1.0, 0.0))
    return alpha + beta, alpha - beta


def nearly_free_bands(k: np.ndarray, V1: float = 0.18, n_g: int = 7, bands: int = 3) -> np.ndarray:
    """1D electron (hbar^2/2m = 1, lattice spacing 1 -> G = 2 pi) in V(x) = 2 V1 cos(2 pi x).

    Plane-wave central equation; returns an array (len(k), bands) of energies
    in units where the free-electron energy is k^2."""
    G = 2 * pi * np.arange(-n_g, n_g + 1)
    size = len(G)
    out = np.empty((len(k), bands))
    off = np.diag(np.full(size - 1, V1), 1) + np.diag(np.full(size - 1, V1), -1)
    for i, kk in enumerate(np.asarray(k, dtype=float)):
        H = np.diag((kk + G) ** 2) + off
        out[i] = np.linalg.eigvalsh(H)[:bands]
    return out


def zone_edge_gap(V1: float = 0.18) -> float:
    e = nearly_free_bands(np.array([pi]), V1)[0]
    return float(e[1] - e[0])


def standing_waves(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """|psi|^2 of the two zone-edge standing waves: piled on the ions (x = integer) or between."""
    return 2 * np.cos(pi * x) ** 2, 2 * np.sin(pi * x) ** 2


def bloch_wave(x: np.ndarray, k: float, t: float = 0.0, omega: float = 1.0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Re of a plane wave, a lattice-periodic u(x) and their product (lattice spacing 1)."""
    plane = np.cos(k * x - omega * t)
    u = 0.65 + 0.35 * np.cos(2 * pi * x)
    return plane, u, plane * u


# ---------------------------------------------------------------------------
# Band gaps (eV, near room temperature)
# ---------------------------------------------------------------------------

BAND_GAPS: dict[str, float] = {
    "Copper": 0.0,
    "Germanium": 0.66,
    "Silicon": 1.12,
    "Gallium arsenide": 1.42,
    "Diamond": 5.5,
}


def thermal_jump_factor(gap_eV: float, T: float = ROOM_T) -> float:
    """exp(-E_g / 2 k_B T): the steep factor in an intrinsic carrier density (shape only)."""
    return exp(-gap_eV / (2 * kT_eV(T)))


# ---------------------------------------------------------------------------
# Drude, mean free path, phonon resistivity
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Drude:
    n: float = N_CU
    resistivity: float = CU.resistivity

    @property
    def conductivity(self) -> float:
        return 1.0 / self.resistivity

    @property
    def tau(self) -> float:
        """sigma = n e^2 tau / m  ->  tau = m / (n e^2 rho)."""
        return M_E / (self.n * E_CHARGE ** 2 * self.resistivity)

    @property
    def mean_free_path(self) -> float:
        return FERMI.v_F * self.tau

    @property
    def mean_free_path_nm(self) -> float:
        return self.mean_free_path * 1e9

    @property
    def lattice_spacings(self) -> float:
        return self.mean_free_path / CU.lattice_a


DRUDE = Drude()


def _bg_integral(upper: float, samples: int = 400) -> float:
    x = np.linspace(1e-6, upper, samples)
    f = x ** 5 / ((np.exp(x) - 1) * (1 - np.exp(-x)))
    return float(np.trapezoid(f, x) if hasattr(np, "trapezoid") else np.trapz(f, x))


RESIDUAL_FRACTION = 0.06   # illustrative impurity floor, as a fraction of rho(293 K)


def bloch_gruneisen(T, theta: float = CU.debye_T, rho_room: float = CU.resistivity, T_room: float = 293.0):
    """rho(T) = rho_0 + A (T/theta)^5 J5(theta/T), with A set so rho(293 K) = rho_room."""
    def phonon(t):
        t = max(float(t), 1e-3)
        return (t / theta) ** 5 * _bg_integral(theta / t)

    rho0 = RESIDUAL_FRACTION * rho_room
    A = (rho_room - rho0) / phonon(T_room)
    T = np.atleast_1d(np.asarray(T, dtype=float))
    out = np.array([rho0 + A * phonon(t) for t in T])
    return out if out.size > 1 else float(out[0])


# ---------------------------------------------------------------------------
# Superconductivity (mercury)
# ---------------------------------------------------------------------------

MERCURY_TC = 4.15   # K; "about 4.2 K" in Onnes's 1911 measurement


def mercury_resistance(T, Tc: float = MERCURY_TC, normal: float = 1.0, width: float = 0.02):
    """Normalised R(T): a gently falling normal state, then a sharp drop at Tc (schematic)."""
    T = np.asarray(T, dtype=float)
    normal_state = normal * (0.7 + 0.3 * np.clip((T - Tc) / 1.0, 0, 1))
    step = 1.0 / (1.0 + np.exp(-(T - Tc) / width))
    return normal_state * step


def meissner_line(c: float, expel: float, radius: float, xs: np.ndarray) -> np.ndarray:
    """A field line y(x) of a uniform field around a long superconducting cylinder.

    The flux function is psi = y (1 - expel a^2 / r^2): ``expel`` = 0 is the
    normal state (straight lines through the sample), 1 is full expulsion
    (lines bend round it, none inside). Solved for y by bisection in the half
    plane of ``c``; returns (len(xs), 2) points."""
    sign = 1.0 if c >= 0 else -1.0
    ys = []
    for x in np.asarray(xs, dtype=float):
        lo, hi = 0.0, abs(c) + 4 * radius + 1.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            r2 = x * x + mid * mid
            val = mid * (1 - expel * radius ** 2 / r2) if r2 > 1e-12 else -1.0
            if val < abs(c):
                lo = mid
            else:
                hi = mid
        ys.append(sign * hi)
    return np.column_stack([xs, ys])


# ---------------------------------------------------------------------------
# Fields and energy flow
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Coax:
    voltage: float = 12.0     # V between inner and outer conductor
    current: float = 2.0      # A
    a: float = 0.5e-3         # inner radius, m
    b: float = 2.0e-3         # outer radius, m

    def E(self, r):
        return self.voltage / (np.asarray(r) * np.log(self.b / self.a))

    def B(self, r):
        return MU0 * self.current / (2 * pi * np.asarray(r))

    def S(self, r):
        return self.E(r) * self.B(r) / MU0

    @property
    def power(self) -> float:
        return self.voltage * self.current

    def integrated_power(self, samples: int = 20001) -> float:
        r = np.linspace(self.a, self.b, samples)
        f = self.S(r) * 2 * pi * r
        return float(np.trapezoid(f, r) if hasattr(np, "trapezoid") else np.trapz(f, r))


COAX = Coax()


@dataclass(frozen=True)
class ResistorWire:
    voltage: float = 6.0
    current: float = 2.0
    radius: float = 0.4e-3
    length: float = 0.05

    @property
    def resistance(self) -> float:
        return self.voltage / self.current

    @property
    def surface_S(self) -> float:
        E = self.voltage / self.length
        H = self.current / (2 * pi * self.radius)
        return E * H

    @property
    def inflow(self) -> float:
        return self.surface_S * 2 * pi * self.radius * self.length

    @property
    def joule(self) -> float:
        return self.current ** 2 * self.resistance


RESISTOR = ResistorWire()


def em_wave(z: np.ndarray, t: float, wavelength: float = 4.0, speed: float = 1.0, amp: float = 1.0):
    """Transverse E (along y) and B (along x) in phase, travelling along +z: E x B is along z."""
    k = 2 * pi / wavelength
    phase = k * (z - speed * t)
    return amp * np.sin(phase), amp * np.sin(phase)


# ---------------------------------------------------------------------------
# Speeds, history
# ---------------------------------------------------------------------------

SIGNAL_SPEED = 2.0e8           # m/s, a typical cable (velocity factor about two thirds)


def speed_ladder() -> list[tuple[str, float]]:
    return [("drift", WIRE.drift_speed), ("Fermi", FERMI.v_F), ("signal", SIGNAL_SPEED), ("light", C_LIGHT)]


def orders_of_magnitude() -> float:
    return log10(C_LIGHT / WIRE.drift_speed)


def fermi_to_drift() -> float:
    return FERMI.v_F / WIRE.drift_speed


def charge_to_mass_ratio() -> float:
    """Electron e/m over the hydrogen ion's: the 'remarkably large' ratio Thomson found."""
    return M_P / M_E


# Everyday anchors used by the PsiField cut (orders of magnitude, named as such on screen).
SNAIL_MM_S = 1.0               # a garden snail crawls roughly a millimetre per second
LAMP_CORD_M = 2.0              # a short lamp cord
BULB_W = 100.0                 # an old hundred-watt bulb
QED_G_AGREEMENT = 1e-12        # electron g-factor: QED vs experiment agree to ~1e-12 (relative), CODATA 2018 / Fan et al. 2023
NOW_YEAR = 2026
AMBER_YEAR = -600              # Thales of Miletus, about 600 BCE (traditional attribution)


def cord_hours(length_m: float = LAMP_CORD_M) -> float:
    return length_m * WIRE.hours_per_metre


def count_years(per_second: float) -> float:
    """Years needed to count ``per_second`` items at one per second."""
    return per_second / (365.25 * 24 * 3600)


HISTORY: dict[str, int] = {
    "gilbert": 1600, "franklin_fluid": 1747, "volta": 1800, "oersted": 1820, "ohm": 1827, "faraday": 1831,
    "maxwell": 1865, "poynting": 1884, "thomson": 1897, "drude": 1900, "onnes": 1911, "de_broglie": 1924,
    "pauli": 1925, "schrodinger": 1926, "bloch": 1928, "meissner": 1933, "transistor": 1947, "bcs": 1957,
    "high_tc": 1986,
}


def verify() -> list[str]:
    failures: list[str] = []

    def check(ok: bool, message: str) -> None:
        if not ok:
            failures.append(message)

    check(abs(c_from_maxwell() - C_LIGHT) / C_LIGHT < 1e-8, "Maxwell's c")
    check(abs(CU.n_from_density - CU.n_from_lattice) / CU.n_from_density < 0.01, "FCC n agrees with density n")
    check(abs(CU.n_from_density - N_CU) / N_CU < 0.01, "quoted n rounds the density estimate")
    check(count_nearest(3) == 12 and len(fcc_neighbours()) == 12, "FCC has 12 nearest neighbours")
    check(np.allclose(np.linalg.norm(fcc_neighbours(), axis=1), 1 / sqrt(2)), "neighbours at a/sqrt2")
    check(abs(WIRE.drift_speed - 7.35e-5) < 0.05e-5, "drift speed ~7.3e-5 m/s")
    check(abs(WIRE.hours_per_metre - 3.78) < 0.05, "3.8 hours per metre")
    check(abs(AC.amplitude_um - 0.234) < 0.005, "AC amplitude ~0.23 um")
    check(AC.amplitude_um < BACTERIUM_UM, "AC excursion smaller than a bacterium")
    check(abs(FERMI.E_F_eV - 7.04) < 0.05, "E_F ~7.0 eV")
    check(abs(FERMI.v_F - 1.57e6) < 0.01e6, "v_F ~1.57e6 m/s")
    check(0.008 < electronic_heat_ratio() < 0.015, "electronic heat ~1% of classical")
    for N in (2, 3, 10, 57):
        check(np.allclose(chain_levels(N), chain_levels_exact(N)), f"chain levels N={N}")
    check(np.all(np.abs(chain_levels(400)) <= 2.0 + 1e-9), "band width fixed at 4|beta|")
    lo, hi = dimer_levels(1.0)
    check(lo < 0 < hi, "bonding below, antibonding above")
    check(abs(zone_edge_gap(0.18) - 0.36) < 0.01, "NFE gap = 2|V1|")
    sphere = fermi_sphere_points(6.0)
    check(np.allclose(mean_velocity(sphere), 0.0), "filled sphere: <v> = 0")
    check(np.allclose(mean_velocity(sphere + [0.3, 0, 0]), [0.3, 0, 0]), "shifted sphere carries current")
    check(abs(fermi_dirac(np.array([FERMI.E_F_eV]), FERMI.E_F_eV, ROOM_T)[0] - 0.5) < 1e-12, "f(mu) = 1/2")
    check(abs(kT_eV() - 0.0259) < 0.0005, "kT at 300 K ~0.026 eV")
    check(abs(DRUDE.tau - 2.5e-14) < 0.1e-14, "tau ~2.5e-14 s")
    check(abs(DRUDE.mean_free_path_nm - 39) < 2, "mean free path ~40 nm")
    check(DRUDE.lattice_spacings > 100, "more than a hundred lattice spacings")
    rho = bloch_gruneisen([4.0, 100.0, 293.0])
    check(rho[0] < rho[1] < rho[2] and abs(rho[2] - CU.resistivity) / CU.resistivity < 1e-6, "rho(T) rises to 1.68e-8")
    line = meissner_line(0.3, 1.0, 1.0, np.linspace(-3, 3, 61))
    check(np.all(np.hypot(line[:, 0], line[:, 1]) >= 1.0 - 1e-6), "Meissner: no field line enters the sample")
    check(np.allclose(meissner_line(0.3, 0.0, 1.0, np.array([0.0]))[:, 1], 0.3), "normal state: straight lines")
    check(abs(COAX.integrated_power() - COAX.power) / COAX.power < 1e-6, "coax: integral of S = V I")
    check(abs(RESISTOR.inflow - RESISTOR.joule) < 1e-9, "resistor: Poynting inflow = I^2 R")
    _, still = drude_walk(300, 20.0, seed=3, box=(1e6, 1e6))
    _, pushed = drude_walk(300, 20.0, seed=3, accel=(-1.0, 0.0), box=(1e6, 1e6))
    drift_still = (still[-1] - still[0]).mean(axis=0)[0]
    drift_pushed = (pushed[-1] - pushed[0]).mean(axis=0)[0]
    check(abs(drift_still) < 1.0 and drift_pushed < -4.0, "Drude walk: no field no drift; field gives drift ~ a tau t")
    check(12.5 < orders_of_magnitude() < 13.0, "nearly thirteen orders of magnitude")
    check(1.5e10 < fermi_to_drift() < 2.5e10, "Fermi / drift ~ twenty billion")
    check(1800 < charge_to_mass_ratio() < 1850, "electron e/m ~1836 times hydrogen's")
    atoms, bonds = diamond_points()
    check(len(atoms) == 18 and all(abs(np.linalg.norm(atoms[i] - atoms[j]) - sqrt(3) / 4) < 1e-9 for i, j in bonds),
          "diamond cell bonds are tetrahedral")
    check(thermal_jump_factor(5.5) < 1e-40 < thermal_jump_factor(1.12), "diamond gap blocks thermal jumps")
    return failures


if __name__ == "__main__":
    problems = verify()
    if problems:
        print("Physics model check FAILED:")
        for p in problems:
            print("  -", p)
        raise SystemExit(1)
    print("Physics model check passed:")
    print(f"  n = {CU.n_from_density:.3e} (density), {CU.n_from_lattice:.3e} (FCC) m^-3")
    print(f"  v_d = {WIRE.drift_speed:.3e} m/s = {WIRE.drift_mm_per_s:.4f} mm/s; 1 m in {WIRE.hours_per_metre:.2f} h")
    print(f"  E_F = {FERMI.E_F_eV:.2f} eV, v_F = {FERMI.v_F:.3e} m/s; C_el/C_classical = {electronic_heat_ratio():.4f}")
    print(f"  AC amplitude = {AC.amplitude_um:.3f} um; tau = {DRUDE.tau:.3e} s; mfp = {DRUDE.mean_free_path_nm:.1f} nm "
          f"= {DRUDE.lattice_spacings:.0f} a")
    print(f"  c = {c_from_maxwell():.6e} m/s; coax P = {COAX.integrated_power():.4f} W; resistor inflow = {RESISTOR.inflow:.3f} W")
    print(f"  orders of magnitude drift->c: {orders_of_magnitude():.2f}; v_F/v_d = {fermi_to_drift():.3e}")
