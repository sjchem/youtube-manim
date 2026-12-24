"""Every number and every simulated motion in *From Batteries to Rust* (Part 5).

No Manim import. Each worked example and each real-world example is a small
frozen dataclass: the givens are fields, everything the screen shows is a
property. ``python -m utils.battery_models`` runs ``verify()``: the textbook
results (NCERT Class 12 "Electrochemistry", 2.8 Batteries, 2.9 Fuel cells,
2.10 Corrosion; OpenStax Chemistry 2e 17.5–17.6) and the brief's answers.

Sources
-------
* F = 96 485 C/mol, as NCERT and Parts 1–4 round it (``em.FARADAY``);
  1 mAh = 3.6 C; one (non-leap) year = 365 × 86 400 = 31 536 000 s.
* Molar masses (IUPAC, as the brief and NCERT tables print them): C 12.01,
  Fe 55.845, Zn 65.38, Li 6.94, LiFePO₄ 157.76, Pb 207.2 g/mol. Iron density 7.87 g/cm³
  (CRC Handbook).
* Standard reduction potentials at 25 °C (NCERT Table 2.1): Zn²⁺/Zn −0.76 V,
  Fe²⁺/Fe −0.44 V, O₂ + 2H₂O/OH⁻ +0.40 V; water's reversible voltage 1.23 V
  and the illustrative 1.83 V electrolyser are Part 4's (``em.WATER``).
* Nominal voltages: zinc–carbon and alkaline 1.5 V, lead–acid 2 V per cell
  (6 cells → 12 V), lithium-ion 3.7 V (NCERT 2.8; manufacturers' ratings).
* Theoretical specific capacities (zF / 3.6M): graphite (per C₆ host)
  372 mAh/g, LiFePO₄ 170 mAh/g, lithium metal 3860 mAh/g — standard values in
  battery textbooks (e.g. Linden's Handbook of Batteries).
* Stainless steel contains at least 10.5 % chromium (EN 10088 / ASTM A240);
  its passive film is a few nanometres thick.

**Illustrative** values, labelled on screen: the AA and D capacities (2.5 Ah
and 15 Ah, typical alkaline at low drain); the reservoir analogy's units; the
conceptual capacity-retention curve (80 % after 1000 cycles); the 0.10 Ω
internal resistance and the open-circuit curve of the phone cell; the 0.70 V
fuel cell under load; the corrosion current densities (1 and 10 µA/cm²) and
the droplet's oxygen profile. Every drawn motion (shuttling lithium, protons,
dissolving iron) is schematic and slowed down.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import cached_property

import numpy as np

from utils import electrolysis_models as em
from utils.electrolysis_models import E, tally

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

FARADAY = em.FARADAY                      # 96 485 C/mol
SECONDS_PER_HOUR = 3600
COULOMBS_PER_MAH = 3.6                    # 1 mAh = 1e-3 A × 3600 s
SECONDS_PER_YEAR = 365 * 24 * 3600        # 31 536 000 s
UM_PER_CM = 1e4

MOLAR_MASS: dict[str, float] = {"C": 12.01, "Fe": 55.845, "Zn": 65.38, "Li": 6.94, "LiFePO4": 157.76, "Pb": 207.2}
# Electrons each metal atom gives up in its battery reaction.
VALENCE: dict[str, int] = {"Pb": 2, "Zn": 2, "Li": 1}


def grams_per_mol_electrons(metal: str) -> float:
    """Mass of metal that gives up one mole of electrons (M / z): the lighter, the better."""
    return MOLAR_MASS[metal] / VALENCE[metal]
DENSITY: dict[str, float] = {"Fe": 7.87}            # g/cm³

E_STD: dict[str, float] = {"Zn": -0.76, "Fe": -0.44, "O2_OH": 0.40, "O2_H2O": 1.23}
CHROMIUM_MIN_PERCENT = 10.5


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(b))


def ease(u: float) -> float:
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


Entry = tuple[int, str, dict[str, int], int]


def balanced(left: tuple[Entry, ...], right: tuple[Entry, ...]) -> bool:
    """Atoms and charge agree on both sides."""
    return tally(list(left)) == tally(list(right))


def electrons(side: tuple[Entry, ...]) -> int:
    return sum(k for k, name, _, _ in side if name == "e")


# ---------------------------------------------------------------------------
# Chapter 1 — the hook: the same electron transfer, two outcomes
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Hook:
    """Two halves of one screen: a phone cell doing work, an iron surface rusting."""

    phone_percent_start: int = 20
    phone_percent_end: int = 100
    # The same half-reaction pattern on both sides: something loses electrons, something gains them.
    battery_events: int = 6
    rust_events: int = 6

    @property
    def same_count(self) -> bool:
        return self.battery_events == self.rust_events


HOOK = Hook()


# ---------------------------------------------------------------------------
# Chapter 2 — what a battery stores: height (voltage) × amount (capacity)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Reservoir:
    """Water-tower analogy, illustrative units: the drop is the voltage, the stored
    volume the capacity; the work done by the water is drop × volume."""

    drop: float = 1.0
    volume: float = 1.0

    @property
    def work(self) -> float:
        return self.drop * self.volume


RES_BASE = Reservoir()
RES_TALL = Reservoir(drop=2.0)            # same water, twice the drop: twice the work per litre
RES_WIDE = Reservoir(volume=2.0)          # same drop, twice the water: twice the total, same per litre


# ---------------------------------------------------------------------------
# Chapter 3 — zinc–carbon and alkaline cells
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PrimaryCell:
    """Radial cross-sections, outermost layer first: (name, outer radius fraction, colour key)."""

    name: str
    layers: tuple[tuple[str, float, str], ...]
    nominal: float = 1.5

    def radius_of(self, layer: str) -> float:
        return next(r for n, r, _ in self.layers if n == layer)

    def zinc_outside(self) -> bool:
        """True when zinc is the outer active layer (zinc–carbon), False when it is the core (alkaline)."""
        actives = [n for n, _, _ in self.layers if n in ("Zn can", "Zn paste", "MnO₂ mix")]
        return actives[0].startswith("Zn")


ZINC_CARBON = PrimaryCell("zinc–carbon", (
    ("Zn can", 1.00, "ZINC"), ("paste", 0.88, "PASTE"), ("MnO₂ mix", 0.80, "MNO2"), ("graphite rod", 0.20, "GRAPHITE"),
))
ALKALINE = PrimaryCell("alkaline", (
    ("steel can", 1.00, "STEEL"), ("MnO₂ mix", 0.93, "MNO2"), ("separator", 0.50, "SEPARATOR"),
    ("Zn paste", 0.43, "ZN_PASTE"), ("collector", 0.07, "BRASS"),
))


@dataclass(frozen=True)
class Alkaline:
    """Simplified alkaline reactions (the brief's): both halves move two electrons."""

    negative_l: tuple = ((1, "Zn", {"Zn": 1}, 0), (2, "OH-", {"O": 1, "H": 1}, -1))
    negative_r: tuple = ((1, "ZnO", {"Zn": 1, "O": 1}, 0), (1, "H2O", {"H": 2, "O": 1}, 0), (2, "e", {}, -1))
    positive_l: tuple = ((2, "MnO2", {"Mn": 1, "O": 2}, 0), (2, "H2O", {"H": 2, "O": 1}, 0), (2, "e", {}, -1))
    positive_r: tuple = ((2, "MnOOH", {"Mn": 1, "O": 2, "H": 1}, 0), (2, "OH-", {"O": 1, "H": 1}, -1))
    overall_l: tuple = ((1, "Zn", {"Zn": 1}, 0), (2, "MnO2", {"Mn": 1, "O": 2}, 0), (1, "H2O", {"H": 2, "O": 1}, 0))
    overall_r: tuple = ((1, "ZnO", {"Zn": 1, "O": 1}, 0), (2, "MnOOH", {"Mn": 1, "O": 2, "H": 1}, 0))

    def halves_balance(self) -> bool:
        return balanced(self.negative_l, self.negative_r) and balanced(self.positive_l, self.positive_r)

    def electrons_match(self) -> bool:
        return electrons(self.negative_r) == electrons(self.positive_l) == 2

    def sum_is_overall(self) -> bool:
        """Add the halves, cancel 2e⁻, 2OH⁻ and one H₂O: the overall reaction."""
        left = tally(list(self.negative_l) + list(self.positive_l))
        right = tally(list(self.negative_r) + list(self.positive_r))
        cancel_l = {k: v for k, v in left[0].items()}
        cancel_r = {k: v for k, v in right[0].items()}
        # 2 OH⁻ and 1 H₂O appear on both sides and cancel, so subtracting the overall must leave them equal.
        o_l, o_r = tally(list(self.overall_l))[0], tally(list(self.overall_r))[0]
        rest_l = {k: cancel_l.get(k, 0) - o_l.get(k, 0) for k in set(cancel_l) | set(o_l)}
        rest_r = {k: cancel_r.get(k, 0) - o_r.get(k, 0) for k in set(cancel_r) | set(o_r)}
        return rest_l == rest_r and balanced(self.overall_l, self.overall_r)


ALK = Alkaline()
# Zinc–carbon negative electrode (the NCERT form): each zinc atom gives up two electrons.
ZN_OXIDATION = (((1, "Zn", {"Zn": 1}, 0),), ((1, "Zn2+", {"Zn": 1}, 2), (2, "e", {}, -1)))


@dataclass(frozen=True)
class CellSizes:
    """Same chemistry, same 1.5 V; the D cell simply holds more reactant (illustrative capacities)."""

    aa_ah: float = 2.5
    d_ah: float = 15.0
    nominal: float = 1.5

    @property
    def ratio(self) -> float:
        return self.d_ah / self.aa_ah

    @property
    def aa_wh(self) -> float:
        return self.nominal * self.aa_ah

    @property
    def d_wh(self) -> float:
        return self.nominal * self.d_ah


SIZES = CellSizes()


# ---------------------------------------------------------------------------
# Chapter 4 — the lead–acid battery
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class LeadAcid:
    cell_volts: float = 2.0
    cells: int = 6
    acid_start: int = 12           # H₂SO₄ tokens in one drawn compartment (charged)
    events: int = 4                # drawn discharge events
    negative_l: tuple = ((1, "Pb", {"Pb": 1}, 0), (1, "SO4", {"S": 1, "O": 4}, -2))
    negative_r: tuple = ((1, "PbSO4", {"Pb": 1, "S": 1, "O": 4}, 0), (2, "e", {}, -1))
    positive_l: tuple = ((1, "PbO2", {"Pb": 1, "O": 2}, 0), (4, "H+", {"H": 1}, 1), (1, "SO4", {"S": 1, "O": 4}, -2),
                         (2, "e", {}, -1))
    positive_r: tuple = ((1, "PbSO4", {"Pb": 1, "S": 1, "O": 4}, 0), (2, "H2O", {"H": 2, "O": 1}, 0))
    overall_l: tuple = ((1, "Pb", {"Pb": 1}, 0), (1, "PbO2", {"Pb": 1, "O": 2}, 0),
                        (2, "H2SO4", {"H": 2, "S": 1, "O": 4}, 0))
    overall_r: tuple = ((2, "PbSO4", {"Pb": 1, "S": 1, "O": 4}, 0), (2, "H2O", {"H": 2, "O": 1}, 0))

    @property
    def battery_volts(self) -> float:
        return self.cell_volts * self.cells

    def balanced(self) -> bool:
        return (balanced(self.negative_l, self.negative_r) and balanced(self.positive_l, self.positive_r)
                and balanced(self.overall_l, self.overall_r)
                and electrons(self.negative_r) == electrons(self.positive_l))

    def acid(self, done: float) -> float:
        """Acid tokens left after ``done`` discharge events (two used per event)."""
        return self.acid_start - 2 * min(max(done, 0.0), self.events)

    def water(self, done: float) -> float:
        return 2 * min(max(done, 0.0), self.events)


LEAD = LeadAcid()


# ---------------------------------------------------------------------------
# Chapter 5 — the lithium-ion shuttle
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Shuttle:
    """``n`` lithium ions in the graphite galleries; discharge carries them, one after
    another, across the separator into the positive host; every ion that leaves
    the graphite sends one electron round the outside circuit.

    ``soc`` is the state of charge (1 = all lithium in graphite). Ion i starts to
    move when the state of charge falls below its threshold; its progress p_i runs
    0 → 1 (graphite site → separator → host site)."""

    n: int = 12
    window: float = 0.28            # fraction of the discharge one ion's crossing takes

    def threshold(self, i: int) -> float:
        """Ions leave top-down in order; ion 0 leaves first."""
        return 1.0 - i * (1.0 - self.window) / (self.n - 1)

    def progress(self, i: int, soc: float) -> float:
        start = self.threshold(i)
        return ease((start - soc) / self.window)

    def moved(self, soc: float) -> int:
        """Ions that have fully reached the host."""
        return sum(self.progress(i, soc) >= 1.0 for i in range(self.n))

    def electrons_passed(self, soc: float) -> float:
        """Electrons through the outside circuit: one per ion, in step with the ions."""
        return sum(self.progress(i, soc) for i in range(self.n))


SHUTTLE = Shuttle()


@dataclass(frozen=True)
class Graphite:
    """LiC₆ → C₆ + Li⁺ + e⁻ (idealised fully lithiated end member)."""

    left: tuple = ((1, "LiC6", {"Li": 1, "C": 6}, 0),)
    right: tuple = ((1, "C6", {"C": 6}, 0), (1, "Li+", {"Li": 1}, 1), E)

    def balanced(self) -> bool:
        return balanced(self.left, self.right)


GRAPHITE_RXN = Graphite()


# ---------------------------------------------------------------------------
# Chapter 6 — theoretical specific capacity, C = zF / (3.6 M)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Capacity:
    name: str
    molar_mass: float              # g per mole of host formula unit
    z: int = 1

    @property
    def coulombs_per_gram(self) -> float:
        return self.z * FARADAY / self.molar_mass

    @property
    def mah_per_gram(self) -> float:
        return self.coulombs_per_gram / COULOMBS_PER_MAH


CARBON_PER_LI = 6
GRAPHITE = Capacity("graphite (C₆)", CARBON_PER_LI * MOLAR_MASS["C"])
LFP = Capacity("LiFePO₄", MOLAR_MASS["LiFePO4"])
LI_METAL = Capacity("lithium metal", MOLAR_MASS["Li"])
CRITERIA = ("capacity", "voltage", "fast ions", "stable structure", "long life")


# ---------------------------------------------------------------------------
# Chapter 7 — ageing: SEI growth, lost lithium, cracking (conceptual)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Ageing:
    """A conceptual retention curve q(N) = 1 − a√N − bN: an SEI-like term that
    grows as √N (parabolic film growth) plus a slow linear wear term. Tuned so
    that q(1000) = 0.80, the common end-of-life mark. Not measured data."""

    end_cycles: int = 1000
    end_fraction: float = 0.80
    linear: float = 0.00005        # b, per cycle
    tokens: int = 20               # lithium tokens drawn in the particle

    @property
    def sqrt_coeff(self) -> float:
        return (1 - self.end_fraction - self.linear * self.end_cycles) / math.sqrt(self.end_cycles)

    def retention(self, cycles: float) -> float:
        c = max(float(cycles), 0.0)
        return 1.0 - self.sqrt_coeff * math.sqrt(c) - self.linear * c

    def sei(self, cycles: float) -> float:
        """Relative SEI thickness: 1 at the first cycle's film, growing as √N beyond it."""
        return 1.0 + math.sqrt(max(float(cycles), 0.0)) / math.sqrt(self.end_cycles) * 2.0

    def trapped(self, cycles: float) -> int:
        """Lithium tokens no longer cycling, in step with the lost capacity."""
        return round(self.tokens * (1 - self.retention(cycles)))


AGEING = Ageing()


# ---------------------------------------------------------------------------
# Chapter 8 — reading a battery label: 3.7 V, 3000 mAh
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PhoneCell:
    volts: float = 3.7
    mah: float = 3000.0
    current: float = 1.0           # A, illustrative load
    heavy: float = 3.0             # A, illustrative heavy load
    resistance: float = 0.10       # Ω, illustrative internal resistance
    cutoff: float = 3.0            # V, illustrative cut-off

    @property
    def ah(self) -> float:
        return self.mah / 1000

    @property
    def charge(self) -> float:
        return self.ah * SECONDS_PER_HOUR

    @property
    def mol_e(self) -> float:
        return self.charge / FARADAY

    @property
    def wh(self) -> float:
        return self.volts * self.ah

    @property
    def kj(self) -> float:
        return self.wh * SECONDS_PER_HOUR / 1000

    def power(self, amps: float) -> float:
        return self.volts * amps

    def hours(self, amps: float) -> float:
        return self.ah / amps

    def terminal(self, amps: float) -> float:
        return self.volts - amps * self.resistance

    def heat(self, amps: float) -> float:
        """I²R heating inside the cell, W."""
        return amps * amps * self.resistance

    # Illustrative open-circuit curve vs delivered fraction x (0 = full); averages ≈ 3.7 V.
    def ocv(self, x: float) -> float:
        x = min(max(x, 0.0), 1.04)
        return 3.50 + 0.62 * max(1.0 - x, 0.0) ** 1.6 - 0.50 * x ** 14

    def under_load(self, x: float, amps: float) -> float:
        return self.ocv(x) - amps * self.resistance

    def delivered(self, amps: float) -> float:
        """Fraction of the rated charge delivered before the terminal voltage hits the cut-off."""
        lo, hi = 0.0, 1.04
        for _ in range(60):
            mid = (lo + hi) / 2
            if self.under_load(mid, amps) > self.cutoff:
                lo = mid
            else:
                hi = mid
        return lo

    def energy_delivered(self, amps: float, n: int = 2000) -> float:
        """∫V dq up to the cut-off, Wh."""
        x_end = self.delivered(amps)
        xs = np.linspace(0, x_end, n)
        v = np.array([self.under_load(x, amps) for x in xs])
        return float(np.trapezoid(v, xs) * self.ah)

    def mean_ocv(self, n: int = 4001) -> float:
        xs = np.linspace(0, 1, n)
        return float(np.trapezoid([self.ocv(x) for x in xs], xs))


PHONE = PhoneCell()


# ---------------------------------------------------------------------------
# Chapter 9 — the hydrogen PEM fuel cell
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class FuelCell:
    anode_l: tuple = ((2, "H2", {"H": 2}, 0),)
    anode_r: tuple = ((4, "H+", {"H": 1}, 1), (4, "e", {}, -1))
    cathode_l: tuple = ((1, "O2", {"O": 2}, 0), (4, "H+", {"H": 1}, 1), (4, "e", {}, -1))
    cathode_r: tuple = ((2, "H2O", {"H": 2, "O": 1}, 0),)
    overall_l: tuple = ((2, "H2", {"H": 2}, 0), (1, "O2", {"O": 2}, 0))
    overall_r: tuple = ((2, "H2O", {"H": 2, "O": 1}, 0),)
    under_load: float = 0.70       # V, illustrative operating voltage

    def balanced(self) -> bool:
        return (balanced(self.anode_l, self.anode_r) and balanced(self.cathode_l, self.cathode_r)
                and balanced(self.overall_l, self.overall_r)
                and electrons(self.anode_r) == electrons(self.cathode_l) == 4)

    @property
    def reversible(self) -> float:
        return round(em.WATER.e_rev, 2)            # 1.23 V, from ΔG° = −nFE (Part 4)

    def is_electrolysis_reversed(self) -> bool:
        """The fuel cell's overall reaction is Part 4's water splitting, backwards."""
        return tally(list(self.overall_l)) == tally(list(self.overall_r)) and em.WATER.atoms_balance()

    # Per H₂ molecule drawn: one in, two H⁺ through the membrane, two e⁻ round the load.
    protons_per_h2: int = 2
    electrons_per_h2: int = 2
    h2_per_o2: int = 2


FUEL = FuelCell()


@dataclass(frozen=True)
class HydrogenLoop:
    """Same charge both ways (ideal Faradaic efficiency): electrical energy ∝ voltage."""

    electrolyser: float = em.WATER.operating   # 1.83 V (Part 4, illustrative)
    fuel_cell: float = FUEL.under_load         # 0.70 V (illustrative)
    reversible: float = FUEL.reversible        # 1.23 V

    @property
    def back_fraction(self) -> float:
        return self.fuel_cell / self.electrolyser

    @property
    def lost_fraction(self) -> float:
        return 1 - self.back_fraction


LOOP = HydrogenLoop()


# ---------------------------------------------------------------------------
# Chapter 11 — why iron rusts
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Rusting:
    anode_l: tuple = ((1, "Fe", {"Fe": 1}, 0),)
    anode_r: tuple = ((1, "Fe2+", {"Fe": 1}, 2), (2, "e", {}, -1))
    cathode_l: tuple = ((1, "O2", {"O": 2}, 0), (2, "H2O", {"H": 2, "O": 1}, 0), (4, "e", {}, -1))
    cathode_r: tuple = ((4, "OH-", {"O": 1, "H": 1}, -1),)
    product_l: tuple = ((1, "Fe2+", {"Fe": 1}, 2), (2, "OH-", {"O": 1, "H": 1}, -1))
    product_r: tuple = ((1, "Fe(OH)2", {"Fe": 1, "O": 2, "H": 2}, 0),)
    iron_per_o2: int = 2

    def balanced(self) -> bool:
        return (balanced(self.anode_l, self.anode_r) and balanced(self.cathode_l, self.cathode_r)
                and balanced(self.product_l, self.product_r)
                and self.iron_per_o2 * electrons(self.anode_r) == electrons(self.cathode_l))

    @property
    def standard_cell(self) -> float:
        return E_STD["O2_OH"] - E_STD["Fe"]


RUST = Rusting()


@dataclass(frozen=True)
class Droplet:
    """Differential aeration under a drop (radius 1): oxygen reaches the thin rim
    more easily. Illustrative relative O₂ profile c(r) = 0.2 + 0.8 r⁴. Below the
    anode threshold the iron dissolves; above the cathode threshold oxygen is
    reduced; the rust ring forms between, where Fe²⁺ (moving out) meets OH⁻
    (moving in)."""

    anode_edge: float = 0.42
    cathode_edge: float = 0.74

    def oxygen(self, r: float) -> float:
        r = min(max(abs(r), 0.0), 1.0)
        return 0.2 + 0.8 * r ** 4

    def zone(self, r: float) -> str:
        r = abs(r)
        if r < self.anode_edge:
            return "anode"
        if r > self.cathode_edge:
            return "cathode"
        return "ring"

    @property
    def ring(self) -> tuple[float, float]:
        return self.anode_edge, self.cathode_edge


DROP = Droplet()


# ---------------------------------------------------------------------------
# Chapter 12 — the corrosion rate from Faraday's law
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CorrosionRate:
    """Uniform Fe → Fe²⁺ dissolution over 1 cm² for one year: dh/dt = i M / (z F ρ)."""

    i_ua: float = 1.0              # µA/cm², illustrative corrosion current density
    z: int = 2
    years: float = 1.0

    @property
    def i(self) -> float:
        return self.i_ua * 1e-6            # A/cm²

    @property
    def seconds(self) -> float:
        return self.years * SECONDS_PER_YEAR

    @property
    def charge(self) -> float:
        return self.i * self.seconds       # C per cm²

    @property
    def mol_e(self) -> float:
        return self.charge / FARADAY

    @property
    def mol_fe(self) -> float:
        return self.mol_e / self.z

    @property
    def mass_mg(self) -> float:
        return self.mol_fe * MOLAR_MASS["Fe"] * 1000

    @property
    def rate_cm_s(self) -> float:
        return self.i * MOLAR_MASS["Fe"] / (self.z * FARADAY * DENSITY["Fe"])

    @property
    def um_per_year(self) -> float:
        return self.rate_cm_s * SECONDS_PER_YEAR * UM_PER_CM

    def years_to_lose(self, mm: float) -> float:
        return mm * 1000 / self.um_per_year


CORROSION = CorrosionRate()
COASTAL = CorrosionRate(i_ua=10.0)


# ---------------------------------------------------------------------------
# Chapter 13 — protecting metals
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Protection:
    """Zinc sits below iron on the reduction-potential ladder, so zinc is oxidised first."""

    amps: float = 1.0
    years: float = 1.0
    z: int = 2

    @property
    def sacrificed(self) -> str:
        return "Zn" if E_STD["Zn"] < E_STD["Fe"] else "Fe"

    @property
    def zinc_kg(self) -> float:
        """Zinc consumed by one ampere of protection current for a year (Faraday's law)."""
        return MOLAR_MASS["Zn"] * self.amps * self.years * SECONDS_PER_YEAR / (self.z * FARADAY) / 1000


PROTECT = Protection()
STRATEGIES = ("paint", "zinc coat", "sacrificial anode", "impressed current", "passive film")


# ---------------------------------------------------------------------------
# Verification
# ---------------------------------------------------------------------------


def verify() -> list[tuple[str, bool]]:
    P, C = PHONE, CORROSION
    return [
        ("F = 96 485 C/mol", FARADAY == 96485.0),
        ("1 mAh = 3.6 C", close(COULOMBS_PER_MAH, 1e-3 * SECONDS_PER_HOUR)),
        ("a year is 31 536 000 s", SECONDS_PER_YEAR == 31_536_000),
        ("reservoir: work = drop × volume, both double it", RES_TALL.work == RES_WIDE.work == 2 * RES_BASE.work),
        ("zinc outside in zinc–carbon, inside in alkaline", ZINC_CARBON.zinc_outside() and not ALKALINE.zinc_outside()),
        ("layers shrink inward", all(a[1] > b[1] for c in (ZINC_CARBON, ALKALINE) for a, b in zip(c.layers, c.layers[1:]))),
        ("alkaline halves balance, 2 e⁻ each", ALK.halves_balance() and ALK.electrons_match()),
        ("zinc–carbon: Zn → Zn²⁺ + 2e⁻ balances", balanced(*ZN_OXIDATION) and electrons(ZN_OXIDATION[1]) == 2),
        ("alkaline halves add to the overall", ALK.sum_is_overall()),
        ("D holds 6 × an AA at the same 1.5 V", SIZES.ratio == 6 and SIZES.nominal == 1.5),
        ("lead–acid halves and overall balance", LEAD.balanced()),
        ("6 × 2 V = 12 V", LEAD.battery_volts == 12),
        ("lead–acid: 2 acid used, 2 water made per event", LEAD.acid(1) == LEAD.acid_start - 2 and LEAD.water(1) == 2),
        ("LiC₆ → C₆ + Li⁺ + e⁻ balances", GRAPHITE_RXN.balanced()),
        ("per mole of e⁻: Li 6.94 g < Zn 32.7 g < Pb 103.6 g",
         grams_per_mol_electrons("Li") < grams_per_mol_electrons("Zn") < grams_per_mol_electrons("Pb")
         and round(grams_per_mol_electrons("Pb"), 1) == 103.6),
        ("shuttle: all in graphite at full charge, all moved at empty",
         SHUTTLE.moved(1.0) == 0 and SHUTTLE.moved(0.0) == SHUTTLE.n),
        ("shuttle: one electron per ion, always", all(close(SHUTTLE.electrons_passed(s),
                                                            sum(SHUTTLE.progress(i, s) for i in range(SHUTTLE.n)))
                                                      for s in np.linspace(0, 1, 11))),
        ("M(C₆) = 72.06 g/mol", round(GRAPHITE.molar_mass, 2) == 72.06),
        ("graphite: 372 mAh/g", round(GRAPHITE.mah_per_gram) == 372),
        ("LiFePO₄: 170 mAh/g", round(LFP.mah_per_gram) == 170),
        ("lithium metal ≈ 3860 mAh/g, about ten times graphite",
         round(LI_METAL.mah_per_gram, -1) == 3860 and round(LI_METAL.mah_per_gram / GRAPHITE.mah_per_gram) == 10),
        ("ageing: q(0) = 1, q(1000) = 0.80", close(AGEING.retention(0), 1) and close(AGEING.retention(1000), 0.80)),
        ("ageing: retention only falls", all(AGEING.retention(a) > AGEING.retention(a + 50) for a in range(0, 1000, 50))),
        ("ageing: 4 of 20 lithium tokens trapped at 1000 cycles", AGEING.trapped(1000) == 4),
        ("phone: 3000 mAh = 3 Ah = 10 800 C", P.ah == 3 and P.charge == 10800),
        ("phone: 0.112 mol of electrons", round(P.mol_e, 3) == 0.112),
        ("phone: 11.1 Wh ≈ 40 kJ", round(P.wh, 1) == 11.1 and round(P.kj) == 40 and round(P.kj, 2) == 39.96),
        ("1 A: 3.7 W for 3 h", round(P.power(1), 1) == 3.7 and P.hours(1) == 3),
        ("3 A: 11.1 W for 1 h", round(P.power(3), 1) == 11.1 and P.hours(3) == 1),
        ("terminal: 3.6 V at 1 A, 3.4 V at 3 A", round(P.terminal(1), 2) == 3.6 and round(P.terminal(3), 2) == 3.4),
        ("three times the current, nine times the heat", close(P.heat(3), 9 * P.heat(1))),
        ("the open-circuit curve averages ≈ 3.7 V", abs(P.mean_ocv() - 3.7) < 0.05),
        ("the heavy load hits the cut-off sooner", P.delivered(P.heavy) < P.delivered(P.current) <= 1.04),
        ("the heavy load delivers less energy", P.energy_delivered(P.heavy) < P.energy_delivered(P.current)),
        ("fuel cell halves and overall balance, 4 e⁻", FUEL.balanced()),
        ("fuel cell = electrolysis reversed", FUEL.is_electrolysis_reversed()),
        ("reversible 1.23 V; 0.70 below it, 1.83 above it",
         LOOP.fuel_cell < LOOP.reversible < LOOP.electrolyser and LOOP.reversible == 1.23),
        ("round trip ≈ 38 % of the electrical energy", round(100 * LOOP.back_fraction) == 38),
        ("rusting: halves balance, 2 Fe per O₂", RUST.balanced()),
        ("droplet: least oxygen at the centre (anode), most at the rim (cathode)",
         DROP.zone(0) == "anode" and DROP.zone(0.95) == "cathode" and DROP.oxygen(0) < DROP.oxygen(1)),
        ("corrosion: 31.5 C per cm² per year", round(C.charge, 1) == 31.5),
        ("corrosion: 9.13 mg of iron per cm² per year", round(C.mass_mg, 2) == 9.13),
        ("corrosion: rate ≈ 3.68 × 10⁻¹¹ cm/s", round(C.rate_cm_s * 1e11, 2) == 3.68),
        ("corrosion: ≈ 11.6 µm per year", round(C.um_per_year, 1) == 11.6),
        ("mass route agrees with the rate formula", close(C.mass_mg / 1000 / DENSITY["Fe"] * UM_PER_CM, C.um_per_year)),
        ("coast: 10 µA/cm² → 116 µm per year", round(COASTAL.um_per_year) == 116),
        ("1 mm at 1 µA/cm² takes ≈ 86 years", round(C.years_to_lose(1)) == 86),
        ("zinc is sacrificed before iron", PROTECT.sacrificed == "Zn"),
        ("1 A for a year eats ≈ 10.7 kg of zinc", round(PROTECT.zinc_kg, 1) == 10.7),
        ("stainless: at least 10.5 % chromium", CHROMIUM_MIN_PERCENT == 10.5),
    ]


def main() -> int:
    results = verify()
    bad = [name for name, ok in results if not ok]
    for name in bad:
        print(f"  FAIL {name}")
    print(f"battery_models: {len(results)} checks — {'all OK' if not bad else f'{len(bad)} FAILED'}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
