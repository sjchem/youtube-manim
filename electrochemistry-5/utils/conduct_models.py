"""Every number and every simulated motion in *How Does Electricity Move Through Water?* (Part 3).

No Manim import. Each worked example and each real-world example is a small
frozen dataclass: the givens are fields, everything the screen shows is a
property. ``python -m utils.conduct_models`` runs ``verify()``: the textbook
results (NCERT Class 12, Unit 2.5–2.6: conductance, conductivity, molar
conductivity, Kohlrausch's law, degree of dissociation) and the brief's answers.

Sources
-------
* Limiting ionic molar conductivities λ° at 25 °C, S cm² mol⁻¹, per mole of
  the ion (CRC Handbook of Chemistry and Physics, "Ionic conductivity and
  diffusion at infinite dilution"): H⁺ 349.6, OH⁻ 199.1, Li⁺ 38.7, Na⁺ 50.1,
  K⁺ 73.5, Ca²⁺ 119.0, Cl⁻ 76.3, CH₃COO⁻ 40.9.
* Limiting molar conductivities Λm° of whole electrolytes at 25 °C, as the
  brief quotes them (S cm² mol⁻¹): HCl 426.2, NaCl 126.5, CH₃COONa 91.0,
  KCl 149.9, CaCl₂ 271.6 (NCERT Table 2.4 lists 425.9 / 126.4 / 91.0: tables
  differ in the last digit; the README notes it).
* KCl conductivity standards at 25 °C (NIST / Yokogawa guide): 0.10 mol/L
  12.85 mS/cm, 0.010 mol/L 1.408 mS/cm.
* Pure water at 25 °C: K_w = 1.0 × 10⁻¹⁴, so [H₃O⁺] = [OH⁻] = 1.0 × 10⁻⁷ mol/L;
  theoretical conductivity 0.055 µS/cm, resistivity 18.2 MΩ cm.
* Shannon ionic radii (coordination 6): Li⁺ 76 pm, Na⁺ 102 pm, K⁺ 138 pm.
* Water viscosity at 25 °C 0.89 mPa s (Stokes radii are an estimate).
* Onsager limiting slope for a 1:1 electrolyte in water at 25 °C:
  S = 60.20 + 0.2289 Λm° (S cm² mol⁻¹ per (mol/L)^½), the "B" of Λm = Λm° − B√c.
* Acetic acid K_a ≈ 1.8 × 10⁻⁵ at 25 °C (NCERT; the brief's example recovers it).
* Seawater (salinity 35, 25 °C) about 53 mS/cm; drinking water typically a few
  hundred µS/cm (illustrative, labelled on screen); vinegar 5 % acetic acid.
* Conductivity rises about 2 % per °C near 25 °C for dilute KCl (the usual
  compensation coefficient).

Everything drawn at the molecular scale (ion counts, shells, walk speeds, the
relay chain) is **illustrative**, and the scenes say so on screen. Concentrations
stand in for activities (ideal dilute solutions), as the brief says.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import cached_property

import numpy as np

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

E_CHARGE = 1.602176634e-19       # C (exact, SI 2019)
AVOGADRO = 6.02214076e23         # mol⁻¹ (exact)
FARADAY = 96485.0                # C/mol, as Parts 1–2 round it
T_STD = 298.15                   # K (25 °C)
CELSIUS = 25
VISCOSITY = 0.89e-3              # Pa s, water at 25 °C
KW = 1.0e-14
CM3_PER_LITRE = 1000

# λ° per mole of the ion, S cm² mol⁻¹, 25 °C
LAMBDA0: dict[str, float] = {
    "H": 349.6, "OH": 199.1, "Li": 38.7, "Na": 50.1, "K": 73.5, "Ca": 119.0, "Cl": 76.3, "Ac": 40.9,
}
CHARGE: dict[str, int] = {"H": 1, "OH": -1, "Li": 1, "Na": 1, "K": 1, "Ca": 2, "Cl": -1, "Ac": -1}
RADIUS_PM: dict[str, float] = {"Li": 76.0, "Na": 102.0, "K": 138.0}

# Λm° of whole electrolytes, S cm² mol⁻¹, 25 °C (the brief's values)
LIMITING: dict[str, float] = {"HCl": 426.2, "NaCl": 126.5, "NaAc": 91.0, "KCl": 149.9, "CaCl2": 271.6}
# ions per formula unit
FORMULA: dict[str, dict[str, int]] = {
    "HCl": {"H": 1, "Cl": 1}, "NaCl": {"Na": 1, "Cl": 1}, "NaAc": {"Na": 1, "Ac": 1},
    "KCl": {"K": 1, "Cl": 1}, "CaCl2": {"Ca": 1, "Cl": 2}, "HAc": {"H": 1, "Ac": 1},
}


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(b))


def ease(u: float) -> float:
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def mobility(ion: str) -> float:
    """u = λ° / (|z| F), m² V⁻¹ s⁻¹ (λ° converted to S m² mol⁻¹)."""
    return LAMBDA0[ion] * 1e-4 / (abs(CHARGE[ion]) * FARADAY)


def stokes_radius_pm(ion: str) -> float:
    """Effective (moving) radius from Stokes' law, u = |z|e / (6πηr): an estimate."""
    return abs(CHARGE[ion]) * E_CHARGE / (6 * math.pi * VISCOSITY * mobility(ion)) * 1e12


def kohlrausch(name: str) -> float:
    """Λm° as the sum of ν λ° (Kohlrausch's law)."""
    return sum(nu * LAMBDA0[ion] for ion, nu in FORMULA[name].items())


def onsager_slope(limiting: float) -> float:
    """B in Λm = Λm° − B√c for a 1:1 electrolyte in water at 25 °C."""
    return 60.20 + 0.2289 * limiting


# ---------------------------------------------------------------------------
# Scene 01 / 02 — pure water, salt water, sugar water (qualitative meter)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PureWater:
    """Self-ionisation: 2H₂O ⇌ H₃O⁺ + OH⁻, at 25 °C."""

    kw: float = KW

    @property
    def c_ion(self) -> float:            # mol/L each
        return math.sqrt(self.kw)

    @property
    def kappa_us(self) -> float:         # µS/cm, from Λ = λ(H⁺) + λ(OH⁻)
        lam = LAMBDA0["H"] + LAMBDA0["OH"]
        return lam * self.c_ion / CM3_PER_LITRE * 1e6

    @property
    def resistivity_mohm_cm(self) -> float:
        return 1.0 / (self.kappa_us * 1e-6) / 1e6

    @property
    def molecules_per_ion(self) -> float:
        """Water molecules per H₃O⁺ (55.5 mol/L of water)."""
        return 1000 / 18.015 / self.c_ion


WATER = PureWater()


@dataclass(frozen=True)
class Hook:
    """The opening three beakers, as conductivities in µS/cm (meter is a log dial).

    Salt: a pinch, 0.01 mol/L NaCl (Λm ≈ 118.5 at that concentration). Sugar
    leaves the water's own ions (plus traces): illustrative, the scene says so."""

    water: float = WATER.kappa_us
    salt: float = 0.01 * 118.5 / CM3_PER_LITRE * 1e6       # ≈ 1185 µS/cm
    sugar: float = 0.2                                     # trace impurities, illustrative
    lo: float = 0.01                                       # dial ends, µS/cm
    hi: float = 1.0e5

    def dial(self, kappa_us: float) -> float:
        """Needle fraction 0 … 1 on a log scale."""
        return float(np.clip(math.log10(kappa_us / self.lo) / math.log10(self.hi / self.lo), 0, 1))


HOOK = Hook()


@dataclass(frozen=True)
class WaterLadder:
    """Real waters on a log scale (sc 09), µS/cm at 25 °C."""

    entries: tuple[tuple[str, float, bool], ...] = (
        ("ultrapure water", WATER.kappa_us, False),
        ("drinking water", 500.0, True),            # typical, illustrative
        ("KCl standard", 1408.0, False),
        ("seawater", 53000.0, False),
    )

    @property
    def span(self) -> float:
        return self.entries[-1][1] / self.entries[0][1]


LADDER = WaterLadder()


# ---------------------------------------------------------------------------
# Scene 03 / 04 — thermal jiggle plus drift (a seeded random walk)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Swarm:
    """Ions doing seeded random walks in a box, with a field switched on at ``t_on``.

    x is the field direction. Each ion's drift velocity is ``sign × mob × E(t)``
    (``E`` ramps 0 → 1 over ``ramp`` seconds); the box wraps in x and reflects
    in y. Speeds are screen units per second: thermal speed ≫ drift, as in water
    (where it is a million times larger: here it is slowed and labelled)."""

    signs: tuple[int, ...] = tuple([1] * 9 + [-1] * 9)
    mobs: tuple[float, ...] = ()               # per ion; default 1
    width: float = 6.4
    height: float = 3.0
    speed: float = 1.15
    drift: float = 0.34
    mean_free_time: float = 0.22
    t_on: float = 1.0e9                        # field off unless set
    ramp: float = 1.2
    duration: float = 40.0
    step: float = 1 / 60
    seed: int = 31

    def mob(self) -> np.ndarray:
        return np.asarray(self.mobs, dtype=float) if self.mobs else np.ones(len(self.signs))

    def field(self, t: float) -> float:
        return ease((t - self.t_on) / self.ramp)

    @cached_property
    def track(self) -> np.ndarray:
        rng = np.random.default_rng(self.seed)
        s = np.asarray(self.signs, dtype=float)
        n = len(s)
        steps = int(self.duration / self.step) + 1
        pos = np.column_stack([rng.uniform(0, self.width, n), rng.uniform(0.15, self.height - 0.15, n)])
        angle = rng.uniform(0, 2 * np.pi, n)
        out = np.zeros((steps, n, 2))
        p_turn = self.step / self.mean_free_time
        k = s * self.mob() * self.drift
        for i in range(steps):
            out[i] = pos
            turn = rng.random(n) < p_turn
            angle[turn] = rng.uniform(0, 2 * np.pi, int(turn.sum()))
            vel = self.speed * np.column_stack([np.cos(angle), np.sin(angle)])
            vel[:, 0] += k * self.field(i * self.step)
            pos = pos + vel * self.step
            low, high = pos[:, 1] < 0, pos[:, 1] > self.height
            pos[low, 1] = -pos[low, 1]
            pos[high, 1] = 2 * self.height - pos[high, 1]
            angle[low | high] = -angle[low | high]
        return out

    def unwrapped(self, t: float) -> np.ndarray:
        i = float(np.clip(t / self.step, 0, len(self.track) - 1))
        a = int(min(math.floor(i), len(self.track) - 2))
        f = i - a
        return self.track[a] * (1 - f) + self.track[a + 1] * f

    def at(self, t: float) -> np.ndarray:
        p = self.unwrapped(t)
        return np.column_stack([np.mod(p[:, 0], self.width), p[:, 1]])

    def mean_shift(self, t0: float, t1: float) -> tuple[float, float]:
        """Average x displacement of cations and of anions between t0 and t1."""
        d = self.unwrapped(t1)[:, 0] - self.unwrapped(t0)[:, 0]
        s = np.asarray(self.signs)
        pos = float(d[s > 0].mean()) if np.any(s > 0) else 0.0
        neg = float(d[s < 0].mean()) if np.any(s < 0) else 0.0
        return pos, neg

    def current(self, t0: float, t1: float) -> tuple[float, float]:
        """Charge × displacement per ion, cations and anions (conventional current contributions)."""
        pos, neg = self.mean_shift(t0, t1)
        return pos * 1.0, neg * -1.0


THERMAL = Swarm(t_on=31.0, duration=75.0, seed=21)            # sc 03: random first, the field later
SPEEDS = Swarm(signs=(1, 1, 1, 1, 1, 1, 1, 1), mobs=(1, 1, 1, 1, 1.9, 1.9, 1.9, 1.9), t_on=0.0, seed=7,
               speed=0.9, drift=0.30)           # sc 05 cartoon: Li (1) vs K (1.9) under the same field


@dataclass(frozen=True)
class DriftSpeed:
    """v_d = u|E| for K⁺ in a field of 1 V/cm (100 V/m), and the hair-width comparison."""

    ion: str = "K"
    field_v_per_m: float = 100.0
    seconds: float = 10.0
    hair_um: float = 75.0           # a typical human hair, illustrative

    @property
    def u(self) -> float:
        return mobility(self.ion)

    @property
    def v_um_s(self) -> float:
        return self.u * self.field_v_per_m * 1e6

    @property
    def distance_um(self) -> float:
        return self.v_um_s * self.seconds

    @staticmethod
    def v_at(ion: str, field_v_per_cm: float) -> float:
        """Drift speed in µm/s, v = u|E| (the sc 04 graph)."""
        return mobility(ion) * field_v_per_cm * 100.0 * 1e6

    fields: tuple[float, float] = (1.0, 2.0)          # V/cm: the field, then the field doubled
    graph_ions: tuple[str, str] = ("K", "Li")


DRIFT = DriftSpeed()

# sc 04: a metal (electrons stream past fixed atoms) next to salt water (the ions travel)
METAL = Swarm(signs=tuple([-1] * 16), t_on=0.0, ramp=0.01, speed=1.5, drift=0.55, width=4.6, height=2.6,
              duration=20.0, seed=5)
SOLUTION = Swarm(signs=tuple([1, -1] * 7), t_on=0.0, ramp=0.01, speed=0.9, drift=0.3, width=4.6, height=2.6,
                 duration=20.0, seed=8)


# ---------------------------------------------------------------------------
# Scene 05 — the baggage: Li⁺ vs K⁺
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Baggage:
    small: str = "Li"
    big: str = "K"

    @property
    def bare(self) -> tuple[float, float]:
        return RADIUS_PM[self.small], RADIUS_PM[self.big]

    @property
    def moving(self) -> tuple[float, float]:
        return stokes_radius_pm(self.small), stokes_radius_pm(self.big)

    @property
    def speed_ratio(self) -> float:
        return LAMBDA0[self.big] / LAMBDA0[self.small]


BAGGAGE = Baggage()


# ---------------------------------------------------------------------------
# Scene 06 — the proton relay (Grotthuss), schematic
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Relay:
    """A row of ``waters`` oxygens; the excess proton's *identity* hops one oxygen per event.

    Event k (k = 0 … hops−1) runs over [k, k+1) of the clock: the hydronium on
    oxygen k hands one proton to oxygen k+1 (a hydrogen bond becomes a covalent
    bond), while each proton moves only a fraction of the O–O distance."""

    waters: int = 6
    spacing: float = 1.55
    oh: float = 0.42                   # O–H covalent length (screen units, schematic)

    @property
    def hops(self) -> int:
        return self.waters - 1

    def oxygen(self, k: int) -> np.ndarray:
        return np.array([k * self.spacing, 0.0])

    def holder(self, clock: float) -> int:
        """Index of the oxygen that is the hydronium at this clock (after a finished hop)."""
        return int(np.clip(math.floor(clock + 1e-9), 0, self.hops))

    def hop_fraction(self, clock: float) -> float:
        if clock >= self.hops:
            return 1.0
        return ease((clock - math.floor(clock) - 0.2) / 0.6)

    def protons(self, clock: float) -> np.ndarray:
        """All hydrogens, 2·waters + 1 points: the hydronium's back H on oxygen 0, then for each oxygen k
        its off-chain H and its forward H. In event k the forward H of oxygen k crosses to oxygen k+1
        (its hydrogen bond becomes a covalent bond), so every proton moves once, and only a little."""
        pts = [self.oxygen(0) + self.oh * np.array([-1.0, 0.0])]
        for k in range(self.waters):
            o = self.oxygen(k)
            pts.append(o + self.oh * np.array([-0.3, 0.95]))
            if k < self.hops:
                f = ease((float(np.clip(clock - k, 0, 1)) - 0.2) / 0.6)
                a = o + np.array([self.oh, 0.0])
                b = self.oxygen(k + 1) - np.array([self.oh, 0.0])
                pts.append(a + (b - a) * f)
            else:
                pts.append(o + self.oh * np.array([0.6, -0.8]))
        return np.array(pts)

    def owners(self, clock: float) -> np.ndarray:
        """Index of the oxygen each hydrogen is bonded to (nearest within 1.35 O–H)."""
        os_ = np.array([self.oxygen(k) for k in range(self.waters)])
        d = np.linalg.norm(self.protons(clock)[:, None, :] - os_[None, :, :], axis=2)
        near = d.min(axis=1) < 1.35 * self.oh
        return np.where(near, d.argmin(axis=1), -1)

    def charge_x(self, clock: float) -> float:
        """Where the positive charge (the hydronium's oxygen) is: jumps a whole O–O per hop."""
        h = self.holder(clock)
        f = self.hop_fraction(clock) if h < self.hops else 0.0
        return float(self.oxygen(h)[0] + self.spacing * f)

    def proton_travel(self, clock: float) -> float:
        """How far the moving proton itself travels in one hop (a fraction of the O–O distance)."""
        return self.spacing - 2 * self.oh


RELAY = Relay()


@dataclass(frozen=True)
class FastIons:
    """λ° comparisons: the proton relay beats ordinary ions."""

    @property
    def h_over_na(self) -> float:
        return LAMBDA0["H"] / LAMBDA0["Na"]

    @property
    def h_over_k(self) -> float:
        return LAMBDA0["H"] / LAMBDA0["K"]

    @property
    def oh_over_cl(self) -> float:
        return LAMBDA0["OH"] / LAMBDA0["Cl"]


FAST = FastIons()
GROTTHUSS_YEAR = 1806


# ---------------------------------------------------------------------------
# Scene 07 / 08 — a column of electrolyte (0.010 mol/L KCl)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Column:
    """R = ρ l / A for a column of 0.010 mol/L KCl at 25 °C (κ = 1.408 mS/cm)."""

    kappa: float = 1.408e-3      # S/cm
    length: float = 1.0          # cm
    area: float = 1.0            # cm²
    conc: float = 0.010          # mol/L KCl

    @property
    def rho(self) -> float:      # Ω cm
        return 1.0 / self.kappa

    @property
    def r(self) -> float:        # Ω
        return self.rho * self.length / self.area

    @property
    def g(self) -> float:        # S
        return 1.0 / self.r

    @property
    def r_shown(self) -> int:
        return int(round(self.r / 10) * 10)

    def resized(self, length: float | None = None, area: float | None = None) -> "Column":
        return Column(self.kappa, self.length if length is None else length, self.area if area is None else area)


COLUMN = Column()
LONG = COLUMN.resized(length=2.0)
WIDE = COLUMN.resized(area=2.0)
BIG = COLUMN.resized(length=2.0, area=2.0)


# ---------------------------------------------------------------------------
# Scene 09 — the conductivity cell and its cell constant
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Calibration:
    """K_cell = κ_standard × R_standard, then κ = K_cell / R for the sample."""

    kappa_std: float = 1.408e-3      # S/cm, 0.010 mol/L KCl at 25 °C
    r_std: float = 710.0             # Ω, illustrative reading
    r_sample: float = 500.0          # Ω, the brief's example

    @property
    def k_cell(self) -> float:       # cm⁻¹
        return self.kappa_std * self.r_std

    @property
    def k_shown(self) -> float:
        return round(self.k_cell, 2)

    @property
    def kappa(self) -> float:        # S/cm, from the rounded cell constant (as the screen shows)
        return self.k_shown / self.r_sample

    @property
    def kappa_ms(self) -> float:
        return self.kappa * 1e3


CAL = Calibration()


@dataclass(frozen=True)
class Polarization:
    """Apparent resistance under DC creeps up as charge piles at the plates; AC stays put.

    R_app(t) = R (1 + rise (1 − e^{−t/τ})) for DC (illustrative); AC averages out."""

    rise: float = 0.6
    tau: float = 2.0

    def dc(self, t: float) -> float:
        return 1 + self.rise * (1 - math.exp(-max(t, 0.0) / self.tau))

    def ac(self, t: float) -> float:
        return 1.0

    def pileup(self, t: float) -> float:
        """Fraction of the drawn ions parked at the plates under DC."""
        return 1 - math.exp(-max(t, 0.0) / self.tau)


POLAR = Polarization()
TEMP_COEFF = 0.02         # per °C, dilute KCl near 25 °C


# ---------------------------------------------------------------------------
# Scene 10 — per mole: a litre is a thousand cubic centimetres
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class LitreCube:
    side_cm: int = 10

    @property
    def cubes(self) -> int:
        return self.side_cm ** 3

    @property
    def factor(self) -> int:
        """(S/cm) / (mol/L) = 1000 S cm² / mol: the 1000 is cm³ per litre."""
        return self.cubes

    @property
    def si_to_chem(self) -> float:
        """1 S m² mol⁻¹ in S cm² mol⁻¹."""
        return 1e4


CUBE = LitreCube()


@dataclass(frozen=True)
class PerMole:
    """Two solutions, one with twice the ions: if every mole worked equally, κ doubles but κ/c does not."""

    c: tuple[float, float] = (1.0, 2.0)      # relative

    def kappa(self, lam: float = 1.0) -> tuple[float, float]:
        return self.c[0] * lam, self.c[1] * lam

    def molar(self) -> tuple[float, float]:
        k = self.kappa()
        return k[0] / self.c[0], k[1] / self.c[1]


PER_MOLE = PerMole()


# ---------------------------------------------------------------------------
# Scene 11 — the dilution paradox, KCl at 25 °C
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class KClSolution:
    c: float              # mol/L
    kappa: float          # S/cm

    @property
    def kappa_ms(self) -> float:
        return self.kappa * 1e3

    @property
    def molar(self) -> float:     # S cm²/mol
        return CM3_PER_LITRE * self.kappa / self.c

    @property
    def debye_nm(self) -> float:
        """Ion-atmosphere thickness (Debye length) for a 1:1 salt in water at 25 °C."""
        return 0.304 / math.sqrt(self.c)


KCL_STRONG = KClSolution(0.10, 0.01285)
KCL_WEAK = KClSolution(0.01, 0.001408)


@dataclass(frozen=True)
class Paradox:
    a: KClSolution = KCL_STRONG
    b: KClSolution = KCL_WEAK
    drawn_pairs: int = 30            # ion pairs inside the probe window before dilution (schematic)

    @property
    def dilution(self) -> float:
        return self.a.c / self.b.c

    @property
    def kappa_drop(self) -> float:   # fraction lost
        return 1 - self.b.kappa / self.a.kappa

    @property
    def molar_rise(self) -> float:   # fraction gained
        return self.b.molar / self.a.molar - 1

    @property
    def pairs_after(self) -> int:
        return int(round(self.drawn_pairs / self.dilution))


PARADOX = Paradox()


# ---------------------------------------------------------------------------
# Scene 12 / 13 / 15 — strong and weak electrolytes
# ---------------------------------------------------------------------------

KA_ACETIC = 1.8e-5


def alpha_weak(c: float, ka: float = KA_ACETIC) -> float:
    """Degree of dissociation of a weak monoprotic acid (ideal; Ostwald's quadratic)."""
    return (-ka + math.sqrt(ka * ka + 4 * ka * c)) / (2 * c)


@dataclass(frozen=True)
class Population:
    """``total`` drawn acid molecules; how many are shown ionised at concentration ``c``."""

    total: int = 200

    def ionised(self, c: float) -> int:
        return int(round(alpha_weak(c) * self.total))


POP = Population()
WEAK_STEPS = (0.10, 0.010, 0.0010)      # tenfold dilutions, mol/L


@dataclass(frozen=True)
class Vinegar:
    percent: float = 5.0                 # g per 100 mL
    molar_mass: float = 60.05

    @property
    def c(self) -> float:
        return self.percent * 10 / self.molar_mass

    @property
    def alpha(self) -> float:
        return alpha_weak(self.c)

    @property
    def one_in(self) -> float:
        return 1 / self.alpha


VINEGAR = Vinegar()


@dataclass(frozen=True)
class DilutionCurves:
    """Λm against √c (sc 13): HCl's limiting-law line and acetic acid's ideal curve."""

    x_max: float = 0.10                  # √(mol/L)

    @property
    def b_hcl(self) -> float:
        return onsager_slope(LIMITING["HCl"])

    def hcl(self, root_c: float) -> float:
        return LIMITING["HCl"] - self.b_hcl * root_c

    def acetic(self, root_c: float) -> float:
        if root_c <= 0:
            return ACETIC.limiting
        return alpha_weak(root_c ** 2) * ACETIC.limiting

    @property
    def kcl_check(self) -> float:
        """The limiting law for KCl at 0.010 mol/L, against the measured 140.8."""
        return LIMITING["KCl"] - onsager_slope(LIMITING["KCl"]) * math.sqrt(KCL_WEAK.c)


# ---------------------------------------------------------------------------
# Scene 14 — Kohlrausch's law
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class AceticLimit:
    """Λm°(CH₃COOH) = Λm°(HCl) + Λm°(CH₃COONa) − Λm°(NaCl)."""

    hcl: float = LIMITING["HCl"]
    naac: float = LIMITING["NaAc"]
    nacl: float = LIMITING["NaCl"]

    @property
    def limiting(self) -> float:
        return round(self.hcl + self.naac - self.nacl, 1)

    @property
    def from_ions(self) -> float:
        return LAMBDA0["H"] + LAMBDA0["Ac"]

    @property
    def rows(self) -> tuple[tuple[str, int, tuple[str, str], float], ...]:
        """(name, sign, (cation, anion), Λm°)."""
        return (("HCl", 1, ("H", "Cl"), self.hcl), ("NaAc", 1, ("Na", "Ac"), self.naac),
                ("NaCl", -1, ("Na", "Cl"), self.nacl))

    def leftover(self) -> dict[str, int]:
        count: dict[str, int] = {}
        for _, sign, ions, _ in self.rows:
            for ion in ions:
                count[ion] = count.get(ion, 0) + sign
        return {k: v for k, v in count.items() if v}


ACETIC = AceticLimit()
CURVES = DilutionCurves()


# ---------------------------------------------------------------------------
# Scene 15 — α and K_a from one conductivity reading
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Dissociation:
    c: float = 0.0010                 # mol/L
    molar: float = 49.0               # S cm²/mol, illustrative measurement

    @property
    def limiting(self) -> float:
        return ACETIC.limiting

    @property
    def alpha(self) -> float:
        return self.molar / self.limiting

    @property
    def alpha_shown(self) -> float:
        return round(self.alpha, 3)

    @property
    def ka(self) -> float:
        a = self.alpha_shown
        return self.c * a * a / (1 - a)

    @property
    def ka_mantissa(self) -> float:
        return self.ka / 10 ** self.ka_exponent

    @property
    def ka_exponent(self) -> int:
        return int(math.floor(math.log10(self.ka)))

    @property
    def amounts(self) -> tuple[float, float, float]:
        """acid c(1−α), H₃O⁺ cα, acetate cα (mol/L)."""
        a = self.alpha_shown
        return self.c * (1 - a), self.c * a, self.c * a

    def ionised_of(self, total: int) -> float:
        return self.alpha_shown * total


DISSOC = Dissociation()


# ---------------------------------------------------------------------------
# Scene 16 — κ = F Σ |z| u c
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class MigrationSum:
    """κ for 0.010 mol/L KCl from limiting mobilities, against the measured 1.408 mS/cm."""

    c_mol_m3: float = 10.0
    ions: tuple[str, str] = ("K", "Cl")

    @property
    def kappa_s_m(self) -> float:
        return FARADAY * sum(abs(CHARGE[i]) * mobility(i) * self.c_mol_m3 for i in self.ions)

    @property
    def kappa_ms_cm(self) -> float:
        return self.kappa_s_m * 10          # 1 S/m = 10 mS/cm

    @property
    def excess(self) -> float:
        return self.kappa_ms_cm / KCL_WEAK.kappa_ms - 1


MIGRATION = MigrationSum()


@dataclass(frozen=True)
class Plating:
    """Part 4 teaser: charge passed and copper deposited are locked together (illustrative clock)."""

    current_a: float = 1.0
    seconds: float = 965.0 * 2

    @property
    def coulombs(self) -> float:
        return self.current_a * self.seconds

    @property
    def mol_cu(self) -> float:
        return self.coulombs / (2 * FARADAY)


PLATING = Plating()


# ---------------------------------------------------------------------------
# Verification
# ---------------------------------------------------------------------------


def verify() -> list[tuple[str, bool]]:
    W, P, Cal, Dq = WATER, PARADOX, CAL, DISSOC
    T = THERMAL
    pos_off, neg_off = T.mean_shift(0.5, T.t_on - 0.5)
    pos_on, neg_on = T.mean_shift(T.t_on + T.ramp, T.duration)
    cur = T.current(T.t_on + T.ramp, T.duration)
    checks = [
        # pure water
        ("pure water: 1.0e-7 mol/L each ion", close(W.c_ion, 1.0e-7)),
        ("pure water: κ ≈ 0.055 µS/cm", round(W.kappa_us, 3) == 0.055),
        ("pure water: ρ ≈ 18.2 MΩ cm", round(W.resistivity_mohm_cm, 1) == 18.2),
        ("about one H₃O⁺ per 555 million waters", 5.5e8 < W.molecules_per_ion < 5.6e8),
        ("salt reads far above water and sugar", HOOK.dial(HOOK.salt) > 2 * HOOK.dial(HOOK.sugar)),
        ("sugar barely above pure water", HOOK.dial(HOOK.sugar) - HOOK.dial(HOOK.water) < 0.2),
        ("seawater ≈ a million times ultrapure", 5e5 < LADDER.span < 2e6),
        # drift
        ("no field: drift averages out (< 0.4 units each)", abs(pos_off) < 0.4 and abs(neg_off) < 0.4),
        ("field on: cations move with the field", pos_on > 1.5),
        ("field on: anions move against it", neg_on < -1.5),
        ("both contribute positive conventional current", cur[0] > 0 and cur[1] > 0),
        ("drift ≪ thermal speed in the cartoon", T.drift < 0.5 * T.speed),
        ("K⁺ mobility 7.62e-8 m²/(V s)", round(mobility("K") * 1e8, 2) == 7.62),
        ("K⁺ drifts ≈ 7.6 µm/s at 1 V/cm", round(DRIFT.v_um_s, 1) == 7.6),
        ("≈ a hair's width in ten seconds", 50 < DRIFT.distance_um < 100),
        ("double the field, double the drift", close(DRIFT.v_at("K", 2.0), 2 * DRIFT.v_at("K", 1.0))),
        ("graph: Li⁺ line below K⁺ line", DRIFT.v_at("Li", 1.0) < DRIFT.v_at("K", 1.0)),
        ("metal: electrons drift against the field", METAL.mean_shift(0.5, METAL.duration)[1] < -2.0),
        ("solution: cations with, anions against the field",
         SOLUTION.mean_shift(0.5, SOLUTION.duration)[0] > 1.5 and SOLUTION.mean_shift(0.5, SOLUTION.duration)[1] < -1.5),
        # baggage
        ("Li⁺ bare radius smaller than K⁺", BAGGAGE.bare[0] < BAGGAGE.bare[1]),
        ("Li⁺ moving radius larger than K⁺", BAGGAGE.moving[0] > BAGGAGE.moving[1]),
        ("K⁺ nearly twice as fast as Li⁺", round(BAGGAGE.speed_ratio, 1) == 1.9),
        ("cartoon speeds keep the same ratio", close(SPEEDS.mob()[-1] / SPEEDS.mob()[0], round(BAGGAGE.speed_ratio, 1))),
        # relay
        ("H⁺ about seven times Na⁺", round(FAST.h_over_na) == 7),
        ("OH⁻ more than twice Cl⁻", FAST.oh_over_cl > 2),
        ("relay keeps every hydrogen (2n + 1)",
         all(len(RELAY.protons(c)) == 2 * RELAY.waters + 1 for c in np.linspace(0, RELAY.hops, 41))),
        ("charge moves a whole O–O per hop", close(RELAY.charge_x(2.0) - RELAY.charge_x(1.0), RELAY.spacing)),
        ("each proton moves less than the charge", RELAY.proton_travel(0) < RELAY.spacing),
        ("no proton moves farther than one short hop",
         float(np.linalg.norm(RELAY.protons(RELAY.hops) - RELAY.protons(0), axis=1).max()) <= RELAY.proton_travel(0) + 1e-9),
        ("between hops exactly one oxygen holds three hydrogens",
         all(sorted(np.bincount(RELAY.owners(c)[RELAY.owners(c) >= 0], minlength=RELAY.waters))[-1] == 3 and
             int(np.argmax(np.bincount(RELAY.owners(c)[RELAY.owners(c) >= 0], minlength=RELAY.waters))) == RELAY.holder(c)
             for c in np.arange(RELAY.hops + 1, dtype=float))),
        ("charge only moves forward",
         all(RELAY.charge_x(b) >= RELAY.charge_x(a) - 1e-12 for a, b in
             zip(np.linspace(0, RELAY.hops, 80)[:-1], np.linspace(0, RELAY.hops, 80)[1:]))),
        ("Grotthuss: more than two hundred years ago", 2026 - GROTTHUSS_YEAR > 200),
        # column
        ("0.010 M KCl column 1 cm, 1 cm²: R ≈ 710 Ω", COLUMN.r_shown == 710),
        ("double the length: double R", close(LONG.r, 2 * COLUMN.r)),
        ("double the area: half R", close(WIDE.r, COLUMN.r / 2)),
        ("κ = l/(RA) the same for every column",
         all(close(c.length / (c.r * c.area), COLUMN.kappa) for c in (COLUMN, LONG, WIDE, BIG))),
        ("G = κA/l", close(COLUMN.g, COLUMN.kappa * COLUMN.area / COLUMN.length)),
        # cell constant
        ("K_cell = 1.408e-3 × 710 ≈ 1.00 cm⁻¹", Cal.k_shown == 1.00),
        ("κ = 1.00 / 500 = 0.00200 S/cm", close(Cal.kappa, 0.002)),
        ("= 2.00 mS/cm", close(Cal.kappa_ms, 2.0)),
        ("DC reading creeps; AC holds", POLAR.dc(6) > 1.4 and POLAR.ac(6) == 1.0),
        # per mole
        ("a litre is 1000 cubic centimetres", CUBE.cubes == 1000 and CUBE.factor == CM3_PER_LITRE),
        ("ideal: double c, double κ, same κ/c", close(PER_MOLE.kappa()[1], 2 * PER_MOLE.kappa()[0])
         and close(*PER_MOLE.molar())),
        # dilution paradox
        ("0.10 M KCl: Λm = 128.5", round(KCL_STRONG.molar, 1) == 128.5),
        ("0.010 M KCl: Λm = 140.8", round(KCL_WEAK.molar, 1) == 140.8),
        ("tenfold dilution", close(P.dilution, 10.0)),
        ("κ drops ≈ 89 %", round(P.kappa_drop * 100) == 89),
        ("Λm rises ≈ 9.6 %", round(P.molar_rise * 100, 1) == 9.6),
        ("drawn window: 30 pairs → 3", P.pairs_after == 3),
        ("ion atmosphere spreads on dilution", KCL_WEAK.debye_nm > KCL_STRONG.debye_nm),
        # strong / weak
        ("acetic acid α rises on dilution",
         alpha_weak(WEAK_STEPS[0]) < alpha_weak(WEAK_STEPS[1]) < alpha_weak(WEAK_STEPS[2])),
        ("…while its ion concentration still falls",
         all(alpha_weak(a) * a > alpha_weak(b) * b for a, b in zip(WEAK_STEPS[:-1], WEAK_STEPS[1:]))),
        ("population of 200: 3, 8, 25 ionised", tuple(POP.ionised(c) for c in WEAK_STEPS) == (3, 8, 25)),
        ("vinegar ≈ 0.83 mol/L", round(VINEGAR.c, 2) == 0.83),
        ("vinegar: about one in two hundred ionised", 180 < VINEGAR.one_in < 240),
        # curves
        ("HCl line meets 426.2 at zero", close(CURVES.hcl(0), 426.2)),
        ("HCl falls gently (< 5 % by √c = 0.1)", CURVES.hcl(0.1) > 0.95 * 426.2),
        ("acetic curve reaches 390.7 only at zero", CURVES.acetic(0) == 390.7 and CURVES.acetic(0.01) < 0.9 * 390.7),
        ("acetic: 49.0 at 0.001 M (Ostwald, Ka 1.8e-5)", round(CURVES.acetic(math.sqrt(0.001)), 0) == 49),
        ("limiting law reproduces KCl 0.01 M within 0.5 %", abs(CURVES.kcl_check / KCL_WEAK.molar - 1) < 0.005),
        # Kohlrausch
        ("NaCl from ions ≈ 126.4 (table 126.5)", abs(kohlrausch("NaCl") - LIMITING["NaCl"]) < 0.2),
        ("CaCl₂ = 119.0 + 2(76.3) = 271.6", close(kohlrausch("CaCl2"), 271.6)),
        ("HCl from ions within 0.5 of 426.2", abs(kohlrausch("HCl") - LIMITING["HCl"]) < 0.5),
        ("NaAc from ions = 91.0", close(kohlrausch("NaAc"), 91.0)),
        ("426.2 + 91.0 − 126.5 = 390.7", ACETIC.limiting == 390.7),
        ("Na and Cl cancel, H and acetate remain", ACETIC.leftover() == {"H": 1, "Ac": 1}),
        ("ion route agrees within 0.3", abs(ACETIC.from_ions - ACETIC.limiting) < 0.3),
        # α and Ka
        ("α = 49.0/390.7 ≈ 0.125", Dq.alpha_shown == 0.125),
        ("one in eight: 25 of 200", close(Dq.ionised_of(200), 25.0)),
        ("Ka ≈ 1.8 × 10⁻⁵", round(Dq.ka_mantissa, 1) == 1.8 and Dq.ka_exponent == -5),
        ("acid left c(1−α) = 0.000875", close(Dq.amounts[0], 0.000875)),
        # migration
        ("κ = FΣ|z|uc ≈ 1.50 mS/cm for 0.01 M KCl", round(MIGRATION.kappa_ms_cm, 2) == 1.50),
        ("simple sum overshoots by about six percent", round(MIGRATION.excess * 100) == 6),
        ("λ = F u reproduces λ°(K⁺)", close(FARADAY * mobility("K") * 1e4, LAMBDA0["K"])),
        ("plating: 2 F of charge, 1 mol Cu per 2 mol e⁻", close(PLATING.mol_cu, PLATING.coulombs / (2 * FARADAY))),
    ]
    return checks


def main() -> int:
    results = verify()
    bad = [name for name, ok in results if not ok]
    for name in bad:
        print("  FAIL:", name)
    print(f"conduct_models: {len(results)} checks — {'all OK' if not bad else f'{len(bad)} FAILED'}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
