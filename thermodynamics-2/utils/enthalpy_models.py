"""Every number the lesson shows or says, computed — no Manim import.

*Thermodynamics, Part 2 — The Hidden Energy Map* (NCERT Class 11 Chemistry,
unit "Thermodynamics": enthalpy, ΔH and ΔU, calorimetry, enthalpies of phase
change, standard enthalpy of formation, Hess's law, bond enthalpies and the
Born–Haber cycle). The chemistry (IUPAC) sign convention of Part 1 is kept:

    ΔU = q + w        q > 0: heat into the system;  w > 0: work done ON the system.

Each worked example is a small frozen dataclass: its givens are the brief's
(or the textbook's) numbers and its properties are every intermediate the
screen shows. Tabulated values are the NCERT Class 11 Chemistry Part I
values (Unit 5, Thermodynamics) unless a comment names another source; they
are standard-state values at 298.15 K unless the comment says otherwise.

Simulated motion (the reacting gas under the piston) is the seeded
straight-line integrator with exact wall reflection from Part 1 (``GasSim``);
its speeds scale as sqrt(T / T0).

    python -m utils.enthalpy_models     # runs verify()
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

# ---------------------------------------------------------------------------
# Constants (with sources)
# ---------------------------------------------------------------------------

#: Molar gas constant, CODATA 2018 exact value, J mol⁻¹ K⁻¹.
R_GAS = 8.314462618
#: The temperature most tables use (the brief: "two hundred and ninety-eight point one five kelvin").
T_STD = 298.15
#: 1 bar = 1e5 Pa and 1 L = 1e-3 m³, so 1 bar·L = 100 J exactly.
BAR_LITRE_J = 100.0
SEED = 20261218


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# ---------------------------------------------------------------------------
# Scene 01 / 11 — the carbon monoxide puzzle (Hess's law)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CarbonPuzzle:
    """C(graphite) + ½O₂ → CO cannot be run cleanly (some CO₂ always forms).

    Two measurable combustions (NCERT Unit 5, Hess's law example):
        C(graphite) + O₂ → CO₂      ΔH = −393.5 kJ mol⁻¹
        CO + ½O₂ → CO₂              ΔH = −283.0 kJ mol⁻¹
    Both end on CO₂, so ΔH(C → CO) = −393.5 − (−283.0) = −110.5 kJ mol⁻¹."""

    burn_graphite: float = -393.5
    burn_co: float = -283.0

    @property
    def missing(self) -> float:
        return self.burn_graphite - self.burn_co

    # The three floors of the energy map (kJ mol⁻¹, elements at zero).
    @property
    def floors(self) -> tuple[tuple[str, float], ...]:
        return (("C + O₂", 0.0), ("CO + ½O₂", self.missing), ("CO₂", self.burn_graphite))


CARBON = CarbonPuzzle()
#: Scene 01: a flame starved of oxygen makes a mixture (illustrative molecule counts, not a measurement).
FLAME_MIX = (("CO", 7), ("CO₂", 4))


# ---------------------------------------------------------------------------
# Scene 02 — a reaction needs room: gas moles push the piston
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class RoomForProducts:
    """A gas reaction under a free piston at constant p and T: V ∝ n (ideal gas).

    Illustrative: the reaction doubles the moles of gas, so the volume doubles
    against the steady 1 bar of the atmosphere. The work is −p_ext ΔV."""

    p_ext_bar: float = 1.0
    v1: float = 1.0                 # litres of reactant gas
    molecules_before: int = 30      # drawn molecules (each stands for many)
    molecules_after: int = 60

    @property
    def gas_ratio(self) -> float:
        return self.molecules_after / self.molecules_before

    @property
    def v2(self) -> float:
        return self.v1 * self.gas_ratio

    def litres_for(self, molecules: float) -> float:
        return self.v1 * molecules / self.molecules_before

    @property
    def w(self) -> float:
        """Work on the system, J (negative: the gas pushes the air back)."""
        return -self.p_ext_bar * (self.v2 - self.v1) * BAR_LITRE_J


ROOM = RoomForProducts()


# ---------------------------------------------------------------------------
# Scene 04 — ΔH versus ΔU
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class HeatAndWork:
    """The brief's example: 100 kJ out as heat at constant pressure, 5 kJ out as work."""

    q_p: float = -100.0      # kJ, heat into the system (negative: released)
    w: float = -5.0          # kJ, work on the system (negative: it pushes the air back)
    dn_gas: float = 2.0      # an illustrative reaction making two extra moles of gas
    t: float = T_STD

    @property
    def dh(self) -> float:
        return self.q_p

    @property
    def du(self) -> float:
        return self.q_p + self.w

    @property
    def push(self) -> float:
        """Δn_g R T in kJ: the work such a reaction does on the air (≈ 5 kJ)."""
        return self.dn_gas * R_GAS * self.t / 1000.0


DH_DU = HeatAndWork()


# ---------------------------------------------------------------------------
# Scenes 05–06 — calorimetry
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CalorimeterRun:
    """The brief's calorimeter: C = 8 kJ K⁻¹ and a 1.5 K rise → 12 kJ."""

    heat_capacity: float = 8.0     # kJ K⁻¹, the whole calorimeter
    rise: float = 1.5              # K
    t_start_c: float = 25.0        # °C, illustrative starting reading

    @property
    def q_cal(self) -> float:
        return self.heat_capacity * self.rise

    @property
    def q_reaction(self) -> float:
        return -self.q_cal

    @property
    def t_end_c(self) -> float:
        return self.t_start_c + self.rise


CALORIMETER = CalorimeterRun()


@dataclass(frozen=True)
class WaterAndIron:
    """q = m c ΔT: the same energy into 1 kg of water and 1 kg of iron.

    Specific heat capacities near 25 °C (CRC Handbook): liquid water
    4.18 J g⁻¹ K⁻¹, iron 0.449 J g⁻¹ K⁻¹."""

    energy_kj: float = 4.18
    mass_g: float = 1000.0
    c_water: float = 4.18
    c_iron: float = 0.449

    def rise(self, c: float) -> float:
        return self.energy_kj * 1000.0 / (self.mass_g * c)

    @property
    def water_rise(self) -> float:
        return self.rise(self.c_water)

    @property
    def iron_rise(self) -> float:
        return self.rise(self.c_iron)

    @property
    def ratio(self) -> float:
        return self.c_water / self.c_iron


WATER_IRON = WaterAndIron()


# ---------------------------------------------------------------------------
# Scene 07 — two calorimeters: q_V = ΔU, q_p = ΔH
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class BombAndCup:
    """CO(g) + ½O₂(g) → CO₂(g): ΔH = −283.0 kJ mol⁻¹, Δn_g = 1 − 1.5 = −½.

    ΔU = ΔH − Δn_g R T (ideal gases): the rigid bomb (constant volume) reads
    ΔU; at constant pressure the heat is ΔH. The gas shrinks, so at constant
    pressure the air does work on the system and a little more heat comes out."""

    dh: float = CARBON.burn_co
    dn_gas: float = -0.5
    t: float = T_STD
    gas_before: float = 1.5      # mol: 1 CO + ½ O₂

    @property
    def gas_after(self) -> float:
        return self.gas_before + self.dn_gas

    @property
    def volume_ratio(self) -> float:
        """V_after / V_before at the same T and p (ideal gas)."""
        return self.gas_after / self.gas_before

    @property
    def du(self) -> float:
        return self.dh - self.dn_gas * R_GAS * self.t / 1000.0

    @property
    def q_v(self) -> float:
        return self.du

    @property
    def q_p(self) -> float:
        return self.dh

    @property
    def gap(self) -> float:
        """Extra heat released at constant pressure, kJ (the air's push)."""
        return self.q_v - self.q_p


BOMB_CUP = BombAndCup()


# ---------------------------------------------------------------------------
# Scene 08 — heating ice: a computed heating curve for one mole of water
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class HeatingCurve:
    """One mole of water heated steadily at 1 atm from −20 °C to 120 °C.

    NCERT Unit 5 (table of enthalpies of fusion and vaporisation): Δ_fusH = 6.01 kJ mol⁻¹ (273 K), Δ_vapH = 40.79 kJ mol⁻¹
    (373 K). Molar heat capacities (NIST): ice ≈ 37.8, liquid 75.3, steam
    (1 bar, ~380 K) ≈ 34.4 J mol⁻¹ K⁻¹."""

    t0: float = -20.0
    t_melt: float = 0.0
    t_boil: float = 100.0
    t_end: float = 120.0
    cp_ice: float = 37.8
    cp_liquid: float = 75.3
    cp_steam: float = 34.4
    fusion: float = 6.01       # kJ mol⁻¹
    vaporisation: float = 40.79

    @property
    def stages(self) -> tuple[tuple[str, float], ...]:
        """(name, kJ) for each stretch of the curve, in order."""
        return (("warm ice", self.cp_ice * (self.t_melt - self.t0) / 1000),
                ("melt", self.fusion),
                ("warm water", self.cp_liquid * (self.t_boil - self.t_melt) / 1000),
                ("boil", self.vaporisation),
                ("warm steam", self.cp_steam * (self.t_end - self.t_boil) / 1000))

    @property
    def edges(self) -> list[float]:
        out = [0.0]
        for _, q in self.stages:
            out.append(out[-1] + q)
        return out

    @property
    def total(self) -> float:
        return self.edges[-1]

    def temperature(self, q: float) -> float:
        """°C after q kJ of heat (the curve the scene draws)."""
        e = self.edges
        q = float(np.clip(q, 0.0, e[-1]))
        if q <= e[1]:
            return self.t0 + q * 1000 / self.cp_ice
        if q <= e[2]:
            return self.t_melt
        if q <= e[3]:
            return self.t_melt + (q - e[2]) * 1000 / self.cp_liquid
        if q <= e[4]:
            return self.t_boil
        return self.t_boil + (q - e[4]) * 1000 / self.cp_steam

    def melted(self, q: float) -> float:
        e = self.edges
        return float(np.clip((q - e[1]) / (e[2] - e[1]), 0.0, 1.0))

    def boiled(self, q: float) -> float:
        e = self.edges
        return float(np.clip((q - e[3]) / (e[4] - e[3]), 0.0, 1.0))

    @property
    def ratio(self) -> float:
        return self.vaporisation / self.fusion


HEATING = HeatingCurve()


# ---------------------------------------------------------------------------
# Scene 09 — the state matters; C_p − C_v = R
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class WaterStates:
    """H₂(g) + ½O₂(g) → H₂O: Δ_fH°(l) = −285.8, Δ_fH°(g) = −241.8 kJ mol⁻¹ (298 K)."""

    liquid: float = -285.8
    vapour: float = -241.8

    @property
    def gap(self) -> float:
        return self.vapour - self.liquid


WATER_STATES = WaterStates()


@dataclass(frozen=True)
class MonatomicGas:
    """One mole of a monatomic ideal gas (argon), warmed by 1 K: C_v = 3R/2, C_p = 5R/2."""

    moles: float = 1.0
    dt: float = 1.0

    @property
    def cv(self) -> float:
        return 1.5 * R_GAS

    @property
    def cp(self) -> float:
        return 2.5 * R_GAS

    @property
    def q_rigid(self) -> float:
        return self.moles * self.cv * self.dt

    @property
    def q_piston(self) -> float:
        return self.moles * self.cp * self.dt

    @property
    def extra(self) -> float:
        return self.q_piston - self.q_rigid


ARGON = MonatomicGas()


# ---------------------------------------------------------------------------
# Scene 10 — the energy building (Hess's law as height)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Building:
    floors: int = 6            # ground (0) to fifth (5)
    start: int = 0
    finish: int = 3
    detour_top: int = 5

    @property
    def lift(self) -> tuple[int, ...]:
        return (self.start, self.finish)

    @property
    def detour(self) -> tuple[int, ...]:
        return (self.start, self.detour_top, self.finish)

    @staticmethod
    def change(route: tuple[int, ...]) -> int:
        return sum(b - a for a, b in zip(route, route[1:]))

    @staticmethod
    def walked(route: tuple[int, ...]) -> int:
        return sum(abs(b - a) for a, b in zip(route, route[1:]))


BUILDING = Building()


# ---------------------------------------------------------------------------
# Scene 12 — formation enthalpies: sea level for chemistry
# ---------------------------------------------------------------------------

#: Standard enthalpies of formation, kJ mol⁻¹ at 298.15 K (NCERT Unit 5; diamond: NIST).
FORMATION: dict[str, float] = {
    "C(graphite)": 0.0,
    "C(diamond)": 1.895,
    "O₂(g)": 0.0,
    "H₂(g)": 0.0,
    "CH₄(g)": -74.8,
    "CO₂(g)": -393.5,
    "H₂O(l)": -285.8,
    "H₂O(g)": -241.8,
    "CO(g)": -110.5,
}


@dataclass(frozen=True)
class Reaction:
    """A balanced reaction: (coefficient, species) for each side."""

    reactants: tuple[tuple[float, str], ...]
    products: tuple[tuple[float, str], ...]

    @staticmethod
    def level(side) -> float:
        return sum(nu * FORMATION[s] for nu, s in side)

    @property
    def start(self) -> float:
        return self.level(self.reactants)

    @property
    def end(self) -> float:
        return self.level(self.products)

    @property
    def dh(self) -> float:
        return self.end - self.start

    def reversed(self) -> "Reaction":
        return Reaction(self.products, self.reactants)

    def scaled(self, k: float) -> "Reaction":
        return Reaction(tuple((k * nu, s) for nu, s in self.reactants), tuple((k * nu, s) for nu, s in self.products))


#: CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(l): the kitchen stove, ΔcH° = −890.3 kJ mol⁻¹ (NCERT).
METHANE = Reaction(((1, "CH₄(g)"), (2, "O₂(g)")), ((1, "CO₂(g)"), (2, "H₂O(l)")))
#: The puzzle again, from formation enthalpies: C(graphite) + ½O₂ → CO.
CO_FROM_TABLES = Reaction(((1, "C(graphite)"), (0.5, "O₂(g)")), ((1, "CO(g)"),))
#: Scene 15 challenge: 2CO₂ → 2CO + O₂ is the CO combustion reversed and doubled.
CO_BURN = Reaction(((1, "CO(g)"), (0.5, "O₂(g)")), ((1, "CO₂(g)"),))
CHALLENGE = CO_BURN.reversed().scaled(2)
#: Scene 16: diamond → graphite is downhill yet imperceptibly slow; ice melting absorbs energy yet happens.
DIAMOND_TO_GRAPHITE = FORMATION["C(graphite)"] - FORMATION["C(diamond)"]


# ---------------------------------------------------------------------------
# Scene 13 — bonds: breaking costs, forming releases
# ---------------------------------------------------------------------------

#: Bond enthalpies, kJ mol⁻¹ (298 K; Atkins' Physical Chemistry data section).
BOND: dict[str, float] = {"H–H": 436.0, "Cl–Cl": 243.0, "H–Cl": 432.0}


@dataclass(frozen=True)
class BondEstimate:
    """H₂(g) + Cl₂(g) → 2HCl(g): break one H–H and one Cl–Cl, form two H–Cl."""

    broken: tuple[tuple[int, str], ...] = ((1, "H–H"), (1, "Cl–Cl"))
    formed: tuple[tuple[int, str], ...] = ((2, "H–Cl"),)
    measured: float = 2 * -92.3        # 2 × Δ_fH°(HCl, g) = −184.6 kJ (NCERT)

    @property
    def cost(self) -> float:
        return sum(n * BOND[b] for n, b in self.broken)

    @property
    def release(self) -> float:
        return sum(n * BOND[b] for n, b in self.formed)

    @property
    def dh(self) -> float:
        return self.cost - self.release


HCL = BondEstimate()


@dataclass(frozen=True)
class MorseWell:
    """A schematic H–H energy curve: V(r) = D(1 − e^{−a(r − r_e)})² − D, in kJ mol⁻¹ and Å.

    The depth D is drawn as the bond enthalpy (436 kJ mol⁻¹); r_e = 0.741 Å and
    a = 1.94 Å⁻¹ are spectroscopic values for H₂. Schematic: zero-point energy
    and the enthalpy/energy distinction are ignored in the picture."""

    depth: float = BOND["H–H"]
    r_e: float = 0.741
    a: float = 1.94

    def energy(self, r: float) -> float:
        return self.depth * (1 - math.exp(-self.a * (r - self.r_e))) ** 2 - self.depth

    def force_like_slope(self, r: float, h: float = 1e-5) -> float:
        return (self.energy(r + h) - self.energy(r - h)) / (2 * h)


MORSE = MorseWell()


# ---------------------------------------------------------------------------
# Scene 14 — the Born–Haber cycle for NaCl
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class BornHaber:
    """NCERT Unit 5 (lattice enthalpy of NaCl), kJ mol⁻¹:

    Na(s) → Na(g)                 +108.4   sublimation / atomisation
    ½Cl₂(g) → Cl(g)               +121     half the bond dissociation
    Na(g) → Na⁺(g) + e⁻           +496     ionisation
    Cl(g) + e⁻ → Cl⁻(g)           −348.6   electron gain
    Na(s) + ½Cl₂(g) → NaCl(s)     −411.2   formation
    The cycle closes only if Na⁺(g) + Cl⁻(g) → NaCl(s) releases 788 kJ."""

    atomise_na: float = 108.4
    atomise_cl: float = 121.0
    ionise_na: float = 496.0
    electron_gain_cl: float = -348.6
    formation: float = -411.2

    @property
    def steps(self) -> tuple[tuple[str, float], ...]:
        return (("atomise Na", self.atomise_na), ("split Cl₂", self.atomise_cl), ("ionise Na", self.ionise_na),
                ("Cl gains e⁻", self.electron_gain_cl), ("lattice forms", self.lattice_formation))

    @property
    def lattice_formation(self) -> float:
        return self.formation - (self.atomise_na + self.atomise_cl + self.ionise_na + self.electron_gain_cl)

    @property
    def lattice_dissociation(self) -> float:
        return -self.lattice_formation

    @property
    def levels(self) -> list[float]:
        """The cumulative floor after each step, starting from the elements at 0."""
        out = [0.0]
        for _, v in self.steps:
            out.append(out[-1] + v)
        return out

    @property
    def bill(self) -> float:
        """The highest point of the climb (gaseous Na⁺ + Cl atoms)."""
        return max(self.levels)


BORN_HABER = BornHaber()


def rock_salt(n: int = 3, spacing: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """An n×n×n block of the NaCl lattice: positions and charges (+1 Na⁺, −1 Cl⁻), centred."""
    idx = np.array([(i, j, k) for i in range(n) for j in range(n) for k in range(n)], dtype=float)
    charge = np.where(idx.sum(axis=1) % 2 == 0, -1, 1)
    pos = (idx - (n - 1) / 2) * spacing
    return pos, charge


# ---------------------------------------------------------------------------
# A seeded gas (from Part 1): straight lines, exact reflections, speeds ∝ √T
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class GasState:
    t: float = T_STD


START = GasState()


@dataclass
class GasSim:
    """Molecules in an axis-aligned box ``[lo, hi]``, stepped with exact reflection.

    ``step(dt, lo, hi, scale)`` moves every molecule by ``v · scale · dt`` and
    folds any that left the box back inside by mirror reflection (repeatedly,
    so even a large storyboard step stays inside). ``scale`` is sqrt(T / T0)."""

    n: int
    lo: np.ndarray
    hi: np.ndarray
    seed: int = SEED
    speed: float = 1.0
    pos: np.ndarray = field(init=False)
    vel: np.ndarray = field(init=False)

    def __post_init__(self) -> None:
        rng = np.random.default_rng(self.seed)
        self.lo, self.hi = np.asarray(self.lo, dtype=float), np.asarray(self.hi, dtype=float)
        self.pos = self.lo + rng.uniform(0.04, 0.96, (self.n, 3)) * (self.hi - self.lo)
        self.vel = rng.normal(0.0, self.speed / math.sqrt(3.0), (self.n, 3))

    def step(self, dt: float, lo=None, hi=None, scale: float = 1.0) -> np.ndarray:
        lo = self.lo if lo is None else np.asarray(lo, dtype=float)
        hi = self.hi if hi is None else np.asarray(hi, dtype=float)
        self.lo, self.hi = lo, hi
        self.pos = self.pos + self.vel * scale * dt
        for _ in range(8):
            low, high = self.pos < lo, self.pos > hi
            if not (low.any() or high.any()):
                break
            self.pos = np.where(low, 2 * lo - self.pos, self.pos)
            self.pos = np.where(high, 2 * hi - self.pos, self.pos)
            self.vel = np.where(low, np.abs(self.vel), self.vel)
            self.vel = np.where(high, -np.abs(self.vel), self.vel)
        self.pos = np.clip(self.pos, lo, hi)
        return self.pos

    def speeds(self, scale: float = 1.0) -> np.ndarray:
        return np.linalg.norm(self.vel, axis=1) * scale


def kinetic_scale(t: float, t0: float = START.t) -> float:
    """Molecular speeds scale as sqrt(T): the kinetic picture of temperature."""
    return math.sqrt(max(t, 1e-9) / t0)


#: Speed bins for colouring molecules: below SLOW is cool, above FAST is hot.
SPEED_BINS = (0.72, 1.18)


# ---------------------------------------------------------------------------
# Synthesis (scene 16)
# ---------------------------------------------------------------------------

SYNTHESIS = (
    ("the heat at constant pressure", r"q_p=\Delta H"),
    ("the heat in a rigid bomb", r"q_V=\Delta U"),
    ("thermometer → energy", r"q=C\,\Delta T"),
    ("add the steps", r"\Delta H=\textstyle\sum \Delta H_{\text{steps}}"),
    ("final floor − starting floor", r"\Delta_r H^\circ=\textstyle\sum\Delta_f H^\circ_{\text{prod}}-\sum\Delta_f H^\circ_{\text{reac}}"),
    ("bonds broken − bonds formed", r"\Delta H\approx\textstyle\sum E_{\text{broken}}-\sum E_{\text{formed}}"),
)


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def verify() -> int:
    checks: list[tuple[bool, str]] = []

    def check(ok: bool, message: str) -> None:
        checks.append((bool(ok), message))

    c = CARBON
    check(close(c.missing, -110.5), "Hess: −393.5 − (−283.0) = −110.5 kJ")
    check(close(CO_FROM_TABLES.dh, c.missing), "the formation table agrees with the Hess answer for CO")
    check(close(c.burn_co + c.missing, c.burn_graphite), "the two-step route lands on the CO₂ floor")
    check(ROOM.gas_ratio == 2 and close(ROOM.v2, 2.0), "twice the gas → twice the volume at constant p, T")
    check(ROOM.w < 0, "the expanding products do work on the air (w < 0)")
    d = DH_DU
    check(close(d.dh, -100.0) and close(d.du, -105.0), "ΔH = −100 kJ, ΔU = −100 + (−5) = −105 kJ")
    check(round(d.push) == 5 and abs(d.push - 5) < 0.1, f"two extra moles of gas: Δn_g R T = {d.push:.3f} ≈ 5 kJ")
    check(close(d.dh, d.du + d.dn_gas * R_GAS * d.t / 1000, 0.01), "ΔH ≈ ΔU + Δn_g R T for the example")
    check(close(BOMB_CUP.gas_after, 1.0) and close(BOMB_CUP.volume_ratio, 2 / 3), "CO burning: 1½ mol gas → 1 mol, volume × ⅔")
    k = CALORIMETER
    check(close(k.q_cal, 12.0) and close(k.q_reaction, -12.0), "8 kJ/K × 1.5 K = 12 kJ; reaction −12 kJ")
    wi = WATER_IRON
    check(close(wi.water_rise, 1.0) and round(wi.iron_rise) == 9, f"water +1 K, iron +{wi.iron_rise:.2f} K")
    check(round(wi.ratio) == 9, "iron's specific heat ≈ 1/9 of water's")
    b = BOMB_CUP
    check(round(b.q_v) == -282 and round(b.q_p) == -283, f"bomb {b.q_v:.2f} kJ, constant pressure {b.q_p:.1f} kJ")
    check(round(b.gap) == 1 and b.gap > 0, f"constant pressure releases ≈ 1 kJ more ({b.gap:.2f})")
    h = HEATING
    check(close(h.temperature(h.edges[1] + 1e-9), 0.0) and close(h.temperature(h.edges[2]), 0.0), "melting plateau at 0 °C")
    check(close(h.temperature(h.edges[3] + 1e-9), 100.0), "boiling plateau at 100 °C")
    check(close(h.temperature(h.total), h.t_end), "the curve ends at 120 °C")
    qs = np.linspace(0, h.total, 2001)
    ts = [h.temperature(q) for q in qs]
    check(all(b2 >= a2 - 1e-12 for a2, b2 in zip(ts, ts[1:])), "temperature never falls while heating")
    check(round(h.fusion) == 6 and round(h.vaporisation) == 41, "fusion ≈ 6, vaporisation ≈ 41 kJ/mol")
    check(round(h.ratio) == 7, f"vaporisation ≈ 7 × fusion ({h.ratio:.2f})")
    check(close(WATER_STATES.gap, 44.0), "liquid water 44 kJ/mol below vapour (298 K)")
    check(close(ARGON.extra, R_GAS) and round(ARGON.extra, 1) == 8.3, "C_p − C_v = R ≈ 8.3 J/(mol·K)")
    bd = BUILDING
    check(bd.change(bd.lift) == bd.change(bd.detour) == 3, "lift and detour both rise three floors")
    check(bd.walked(bd.detour) == 7 and bd.walked(bd.lift) == 3, "…though the detour walks seven")
    check(FORMATION["C(graphite)"] == 0 and FORMATION["O₂(g)"] == 0, "elements in reference states sit at zero")
    check(round(FORMATION["C(diamond)"]) == 2, "diamond ≈ 2 kJ/mol above graphite")
    check(close(METHANE.dh, -890.3) and round(METHANE.dh) == -890, f"methane: ΔcH = {METHANE.dh:.1f} kJ")
    check(close(METHANE.reversed().dh, -METHANE.dh) and close(METHANE.scaled(2).dh, 2 * METHANE.dh),
          "reverse flips the sign, doubling doubles")
    check(close(CHALLENGE.dh, 566.0), "challenge: 2CO₂ → 2CO + O₂ = +566.0 kJ")
    check(close(HCL.cost, 679.0) and close(HCL.release, 864.0) and close(HCL.dh, -185.0),
          "HCl: 679 in, 864 out → −185 kJ")
    check(abs(HCL.dh - HCL.measured) < 1.0, "the bond estimate is close to the measured −184.6 kJ")
    m = MORSE
    rs = np.linspace(0.4, 6.0, 4001)
    vs = np.array([m.energy(r) for r in rs])
    check(abs(rs[vs.argmin()] - m.r_e) < 0.01 and close(vs.min(), -m.depth, 1e-4), "Morse minimum −436 at 0.741 Å")
    check(abs(m.energy(20.0)) < 1e-6, "separated atoms sit at zero")
    bh = BORN_HABER
    check(close(bh.lattice_formation, -788.0), f"Born–Haber: lattice formation {bh.lattice_formation:.1f} kJ")
    check(close(bh.levels[-1], bh.formation), "the cycle closes on Δ_fH = −411.2")
    check(close(bh.bill, 108.4 + 121 + 496), "the climb peaks at +725.4 before electron gain")
    check(close(bh.lattice_dissociation, 788.0), "dissociation = +788 (opposite direction)")
    pos, charge = rock_salt(3)
    dist = np.linalg.norm(pos[:, None] - pos[None], axis=-1)
    nn = np.isclose(dist, 1.0)
    check(bool(np.all(charge[:, None] * charge[None] * nn <= 0)), "rock salt: nearest neighbours carry opposite charges")
    check(DIAMOND_TO_GRAPHITE < 0 and round(DIAMOND_TO_GRAPHITE) == -2, "diamond → graphite is downhill (≈ −1.9 kJ)")
    gas = GasSim(60, [0, 0, 0], [1, 1, 1], seed=SEED)
    for _ in range(50):
        gas.step(0.37, [0, 0, 0], [1, 1, 1])
    check(bool((gas.pos >= 0).all() and (gas.pos <= 1).all()), "gas stays inside after big steps")
    check(close(kinetic_scale(4 * T_STD), 2.0), "speed ∝ √T")
    failed = [msg for ok, msg in checks if not ok]
    for ok, message in checks:
        print(("  ok   " if ok else "  FAIL ") + message)
    print(f"enthalpy_models: {len(checks) - len(failed)}/{len(checks)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(verify())
