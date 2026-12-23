"""Part 2's models (*Where Does Voltage Come From?*), kept unchanged for the shared props.

Part 3 imports this module only because ``manim_scenes/echem_props.py`` (Beaker,
bead, chips, bar meters, …) is shared with Parts 1–2. Every Part 3 number lives in
``utils/conduct_models.py``; nothing a Part 3 scene shows comes from here.

No Manim import. Each worked example and each real-world example is a small
frozen dataclass: the givens are fields, everything the screen shows is a
property. ``python -m utils.echem_models`` runs ``verify()``: the textbook
results (NCERT Class 12, Unit 2: electrode potential, SHE, Nernst equation,
equilibrium constant, ΔG = −nFE) and the brief's answers.

Sources
-------
* Standard reduction potentials at 298 K: NCERT Chemistry Part I (Class 12),
  Table 2.1 — Mg²⁺/Mg −2.37, Zn²⁺/Zn −0.76, Fe²⁺/Fe −0.44, H⁺/H₂ 0.00,
  Cu²⁺/Cu +0.34, Ag⁺/Ag +0.80, O₂/H₂O +1.23 V (the same values as Part 1).
* SI defining constants: e = 1.602 176 634 × 10⁻¹⁹ C, N_A = 6.022 140 76 × 10²³
  mol⁻¹, so F = e·N_A = 96 485.33 C mol⁻¹; R = 8.314 J K⁻¹ mol⁻¹.
* ΔfG°(H₂O, l) = −237.1 kJ mol⁻¹ (NBS tables): a cross-check on the fuel cell.
* Everest 8 849 m (China–Nepal survey, 2020).
* Nerve-cell potassium (typical mammalian values, e.g. Guyton & Hall):
  about 140 mmol/L inside, 5 mmol/L outside, at 37 °C.
* Glass pH electrode: ideal (Nernstian) slope 59.16 mV per pH unit at 25 °C.
* Double layer: compact (Helmholtz) layer a few tenths of a nanometre; a
  potential step of order 0.1 V across it gives fields of order 10⁸–10⁹ V/m
  (Bard & Faulkner, *Electrochemical Methods*, ch. 13).

Everything drawn at the atomic scale (lattice spacing, waters, layer widths,
ion counts, the exchange rates, the Gibbs curve's shape) is **illustrative**,
and the scenes say so on screen. Concentrations stand in for activities
(ideal dilute solutions), as the brief says.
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
AVOGADRO = 6.02214076e23         # mol⁻¹ (exact, SI 2019)
FARADAY_EXACT = E_CHARGE * AVOGADRO   # 96 485.33 C/mol
FARADAY = 96485.0                # C per mole of electrons, as the lesson rounds it
R_GAS = 8.314                    # J K⁻¹ mol⁻¹
T_STD = 298.15                   # K (25 °C)
T_BODY = 310.15                  # K (37 °C)
LN10 = math.log(10.0)

# Standard reduction potentials, volts (NCERT Table 2.1).
E_STD: dict[str, float] = {
    "Mg": -2.37,
    "Zn": -0.76,
    "Fe": -0.44,
    "H": 0.00,
    "Cu": 0.34,
    "Ag": 0.80,
    "O2": 1.23,
}

# Picometres: metallic radius of the atom, six-coordinate radius of the 2+ ion.
RADIUS_PM: dict[str, tuple[float, float]] = {"Zn": (134.0, 74.0), "Cu": (128.0, 73.0)}
HYDRATION_NUMBER = 6
DFG_WATER = -237.1               # kJ/mol, liquid water, 298 K


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(b))


def thermal_voltage(t_kelvin: float = T_STD) -> float:
    """RT/F in volts."""
    return R_GAS * t_kelvin / FARADAY


NERNST_SLOPE = thermal_voltage(T_STD) * LN10      # 0.05916 V per decade, n = 1, 25 °C
NERNST_SHOWN = 0.05916                             # as written on screen


# ---------------------------------------------------------------------------
# Scene 02 — voltage is energy per charge
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class EnergyPerCharge:
    """A charge q falling through ΔU on the analogy hill; a 1.5 V battery."""

    q: float = 2.0                  # C
    du: float = 3.0                 # J released
    battery: float = 1.5            # V (an AA cell's nominal voltage)

    @property
    def dv(self) -> float:
        return self.du / self.q

    def energy(self, coulombs: float) -> float:
        """J delivered by ``coulombs`` passing through the battery."""
        return self.battery * coulombs


VOLTAGE = EnergyPerCharge()


# ---------------------------------------------------------------------------
# Cells
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Cell:
    anode: str = "Zn"
    cathode: str = "Cu"
    n: int = 2                     # moles of electrons per mole of reaction as written

    @property
    def e_anode(self) -> float:
        return E_STD[self.anode]

    @property
    def e_cathode(self) -> float:
        return E_STD[self.cathode]

    @property
    def e_cell(self) -> float:
        """E°cell = E°cathode − E°anode (rounded to the table's two decimals)."""
        return round(self.e_cathode - self.e_anode, 2)

    @property
    def dg_joules(self) -> float:
        """ΔrG° = −nFE°, J per mole of reaction."""
        return -self.n * FARADAY * self.e_cell

    @property
    def dg(self) -> float:
        return self.dg_joules / 1000

    @property
    def log_k(self) -> float:
        """log₁₀ K = nE°/0.05916 at 25 °C (the screen's rounded slope)."""
        return self.n * self.e_cell / NERNST_SHOWN

    @property
    def k_mantissa(self) -> float:
        return 10 ** (self.log_k - math.floor(self.log_k))

    @property
    def k_exponent(self) -> int:
        return int(math.floor(self.log_k))

    def nernst(self, q: float, t_kelvin: float = T_STD) -> float:
        """E = E° − (RT/nF) ln Q."""
        return self.e_cell - thermal_voltage(t_kelvin) / self.n * math.log(q)

    def nernst_shortcut(self, q: float) -> float:
        """E = E° − (0.05916/n) log₁₀ Q (25 °C only)."""
        return self.e_cell - NERNST_SHOWN / self.n * math.log10(q)


DANIELL = Cell()
CU_AG = Cell(anode="Cu", cathode="Ag", n=2)        # Cu + 2Ag⁺ → Cu²⁺ + 2Ag
FUEL_CELL = Cell(anode="H", cathode="O2", n=2)     # H₂ + ½O₂ → H₂O, per mole of water


@dataclass(frozen=True)
class Doubling:
    """Double the reaction: energy and charge both double, their ratio does not."""

    cell: Cell = DANIELL
    factor: int = 2

    @property
    def energy(self) -> tuple[float, float]:
        return -self.cell.dg, -self.factor * self.cell.dg

    @property
    def charge(self) -> tuple[float, float]:
        """Charge per mole of reaction as written, in units of F."""
        return float(self.cell.n), float(self.factor * self.cell.n)

    @property
    def voltage(self) -> tuple[float, float]:
        (e1, e2), (q1, q2) = self.energy, self.charge
        return e1 * 1000 / (q1 * FARADAY), e2 * 1000 / (q2 * FARADAY)


DOUBLING = Doubling()

# The silver trap: doubling silver's E° would give a wrong cell voltage.
SILVER_TRAP_WRONG = round(2 * E_STD["Ag"] - E_STD["Cu"], 2)       # 1.26 V, wrong
BATTERY_SIZES = ("AA", "D")                                         # both 1.5 V (VOLTAGE.battery)


# ---------------------------------------------------------------------------
# Scene 01 / 15 — the copper concentration cell
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ConcCell:
    """Cu | Cu²⁺(dilute) ‖ Cu²⁺(concentrated) | Cu at 25 °C, ideal activities.

    The dilute side is the anode (copper dissolves), the concentrated side
    the cathode (copper plates out). ``e(c_dil, c_conc)`` is the reversible
    (open-circuit) voltage."""

    dilute: float = 0.001          # mol/L
    concentrated: float = 0.10     # mol/L
    n: int = 2

    @property
    def ratio(self) -> float:
        return self.concentrated / self.dilute

    def e(self, c_dilute: float | None = None, c_conc: float | None = None) -> float:
        a = self.dilute if c_dilute is None else c_dilute
        b = self.concentrated if c_conc is None else c_conc
        return thermal_voltage() / self.n * math.log(b / a)

    @property
    def e_shortcut(self) -> float:
        return NERNST_SHOWN / self.n * math.log10(self.ratio)

    @property
    def e_shown(self) -> float:
        """Three decimals, as the meter shows it: 0.059 V."""
        return round(self.e(), 3)

    def run_down(self, x: float) -> tuple[float, float]:
        """Concentrations after a fraction x (0 … 1) of the way to equal."""
        x = float(np.clip(x, 0.0, 1.0))
        mid = (self.dilute + self.concentrated) / 2
        return self.dilute + (mid - self.dilute) * x, self.concentrated - (self.concentrated - mid) * x

    def dilution(self, f: float) -> float:
        """The left side diluted from ``concentrated`` toward ``dilute`` (log-linear in f)."""
        f = float(np.clip(f, 0.0, 1.0))
        return self.concentrated * (self.dilute / self.concentrated) ** f


CONC = ConcCell()


@dataclass(frozen=True)
class ConcPicture:
    """The drawn ions (schematic counts): 25 per beaker to start, the left diluted to 3,
    then 11 events (one Cu dissolves on the left, one Cu²⁺ plates on the right)
    bring both to 14."""

    full: int = 25
    dilute: int = 3
    events: int = 11

    @property
    def total(self) -> int:
        return self.full + self.dilute

    def finished(self, p: float) -> int:
        return int(math.floor(float(np.clip(p, 0.0, 1.0)) * self.events + 1e-9))

    def left(self, p: float) -> int:
        return self.dilute + self.finished(p)

    def right(self, p: float) -> int:
        return self.full - self.finished(p)


CONC_PIC = ConcPicture()


# ---------------------------------------------------------------------------
# A running cell: ions appear and plate out, electrons and bridge ions flow
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CellRun:
    """The illustrative bookkeeping of one run of a cell, on a reaction-extent knob p (0 … 1).

    ``events`` anode atoms dissolve and as many cathode ions plate out, one
    pair per event, spread evenly over p. Each event moves ``n`` electrons
    through the wire and, with the bridge in, brings ``n`` anions into the
    anode side and ``n`` cations into the cathode side — so both solutions
    stay neutral at every event. (Field names keep Part 1's Zn | Cu words:
    ``zn_*`` is the anode side, ``cu_*`` the cathode side.)"""

    events: int = 6
    n: int = 2
    zn_start: int = 8              # ions already in the left (anode) solution
    cu_start: int = 12             # ions in the right (cathode) solution
    travel: float = 0.14           # fraction of p an ion spends moving
    thin: float = 0.32             # anode plate loses this fraction of thickness at p = 1
    thicken: float = 0.30          # cathode plate gains this fraction

    def done(self, p: float) -> float:
        return float(np.clip(p, 0.0, 1.0)) * self.events

    def finished(self, p: float) -> int:
        return int(math.floor(self.done(p) + 1e-9))

    def event_window(self, k: int) -> tuple[float, float]:
        end = (k + 1) / self.events
        return end - self.travel, end

    def phase(self, k: int, p: float) -> float:
        a, b = self.event_window(k)
        return float(np.clip((p - a) / (b - a), 0.0, 1.0))

    def electrons_moved(self, p: float) -> int:
        return self.n * self.finished(p)

    def zinc_ions(self, p: float) -> int:
        return self.zn_start + self.finished(p)

    def copper_ions(self, p: float) -> int:
        return self.cu_start - self.finished(p)

    def nitrate_in(self, p: float) -> int:
        return self.n * self.finished(p)

    def potassium_in(self, p: float) -> int:
        return self.n * self.finished(p)

    def neutral_left(self, p: float) -> bool:
        return 2 * self.finished(p) - self.nitrate_in(p) == 0

    def neutral_right(self, p: float) -> bool:
        return -2 * self.finished(p) + self.potassium_in(p) == 0

    def zn_thickness(self, p: float) -> float:
        return 1.0 - self.thin * float(np.clip(p, 0, 1))

    def cu_thickness(self, p: float) -> float:
        return 1.0 + self.thicken * float(np.clip(p, 0, 1))


RUN = CellRun()
# The concentration cell as a CellRun (for the shared cell prop): 3 → 14 on the
# left, 25 → 14 on the right; the copper plates barely change.
CONC_RUN = CellRun(events=CONC_PIC.events, zn_start=CONC_PIC.dilute, cu_start=CONC_PIC.full, travel=0.08,
                   thin=0.12, thicken=0.10)


@dataclass(frozen=True)
class Composition:
    """The Daniell cell running from standard conditions: x mol/L of Cu²⁺ turned into Zn²⁺."""

    zn0: float = 1.0
    cu0: float = 1.0
    x_end: float = 0.9

    def conc(self, p: float) -> tuple[float, float]:
        x = self.x_end * float(np.clip(p, 0.0, 1.0))
        return self.zn0 + x, self.cu0 - x

    def q(self, p: float) -> float:
        zn, cu = self.conc(p)
        return zn / cu

    def e(self, p: float) -> float:
        return DANIELL.nernst(self.q(p))


COMPOSITION = Composition()


# ---------------------------------------------------------------------------
# Scenes 03 / 04 — the interface (schematic)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Exchange:
    """Atoms leaving and ions returning at a freshly dipped zinc surface (illustrative).

    Dissolution starts fast and slows as the metal charges up; deposition
    starts slow and speeds up; both settle at the exchange rate, so the net
    (faradaic) current decays to zero while exchange continues."""

    equilibrium: float = 1.0
    start_out: float = 2.6
    start_in: float = 0.25
    tau: float = 1.1
    duration: float = 6.6          # the drawn time axis

    def leaving(self, t: float) -> float:
        return self.equilibrium + (self.start_out - self.equilibrium) * math.exp(-t / self.tau)

    def returning(self, t: float) -> float:
        return self.equilibrium + (self.start_in - self.equilibrium) * math.exp(-t / self.tau)

    def net(self, t: float) -> float:
        return self.leaving(t) - self.returning(t)

    @property
    def settled_by(self) -> float:
        return 6 * self.tau


EXCHANGE = Exchange()


@dataclass(frozen=True)
class DoubleLayer:
    """Potential against distance from the metal (illustrative units; x in nm).

    Metal at x < 0 sits at ``phi_metal`` relative to the bulk solution. Across
    the compact layer (0 … ``compact``) the potential falls linearly; through
    the diffuse layer it decays exponentially (length ``debye``) to the bulk
    (zero). The counter-ion excess decays with the same length."""

    phi_metal: float = 1.0
    phi_compact: float = 0.35      # left at the outer edge of the compact layer
    compact: float = 0.3           # nm
    debye: float = 0.96            # nm, a 0.1 mol/L 1:1 electrolyte at 25 °C
    step_volts: float = 0.1        # a typical drop across the compact layer, V

    def phi(self, x: float) -> float:
        if x <= 0:
            return self.phi_metal
        if x <= self.compact:
            return self.phi_metal + (self.phi_compact - self.phi_metal) * x / self.compact
        return self.phi_compact * math.exp(-(x - self.compact) / self.debye)

    def excess(self, x: float) -> float:
        """Counter-ion excess over the bulk (1 at the compact edge → 0 in the bulk)."""
        if x < self.compact:
            return 1.0
        return math.exp(-(x - self.compact) / self.debye)

    @property
    def field(self) -> float:
        """V/m across the compact layer."""
        return self.step_volts / (self.compact * 1e-9)

    @property
    def debye_check(self) -> float:
        """Debye length of a 1:1 electrolyte, 0.304/√c nm (c in mol/L, 25 °C), at 0.1 mol/L."""
        return 0.304 / math.sqrt(0.1)


DOUBLE_LAYER = DoubleLayer()
# Copper's interface (schematic): a different balance, a different potential step.
DOUBLE_LAYER_CU = DoubleLayer(phi_metal=0.55, phi_compact=0.2)


@dataclass(frozen=True)
class Interface:
    """A schematic metal crystal whose surface is the plane x = 0 (metal at x < 0).

    Atoms drawn at the metallic radius, ions at the ionic radius (``scale``
    units per 100 pm). A water molecule binds to a cation through its oxygen
    (the negative end), so the shell's oxygens sit closer to the ion than its
    hydrogens."""

    cols: int = 3
    rows: int = 5
    layers: int = 2
    spacing: float = 0.66
    scale: float = 0.235
    shell: float = 0.55
    oh: float = 0.19
    hoh: float = 104.5

    def sites(self) -> np.ndarray:
        xs = -self.spacing * (np.arange(self.cols) + 0.5)
        ys = self.spacing * (np.arange(self.rows) - (self.rows - 1) / 2)
        zs = self.spacing * (np.arange(self.layers) - (self.layers - 1) / 2)
        return np.array([[x, y, z] for x in xs for y in ys for z in zs])

    def surface(self) -> np.ndarray:
        s = self.sites()
        return s[np.isclose(s[:, 0], s[:, 0].max())]

    def radius(self, metal: str, ion: bool) -> float:
        atom, cation = RADIUS_PM[metal]
        return (cation if ion else atom) / 100 * self.scale

    @staticmethod
    def octahedron() -> np.ndarray:
        return np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], dtype=float)

    def water(self, centre, direction) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        c = np.asarray(centre, dtype=float)
        d = np.asarray(direction, dtype=float)
        d = d / np.linalg.norm(d)
        o = c + d * self.shell
        side = np.cross(d, [0.0, 0.0, 1.0])
        if np.linalg.norm(side) < 1e-6:
            side = np.cross(d, [1.0, 0.0, 0.0])
        side /= np.linalg.norm(side)
        half = math.radians(self.hoh / 2)
        h1 = o + self.oh * (math.cos(half) * d + math.sin(half) * side)
        h2 = o + self.oh * (math.cos(half) * d - math.sin(half) * side)
        return o, h1, h2


INTERFACE = Interface()


def ease(u: float) -> float:
    u = float(np.clip(u, 0.0, 1.0))
    return u * u * (3 - 2 * u)


@dataclass(frozen=True)
class Departure:
    """A surface metal atom leaves as a hydrated ion; its two electrons stay in the metal."""

    site: tuple[float, float, float] = (-0.33, 0.66, 0.33)
    out: tuple[float, float, float] = (1.75, 0.55, 0.25)

    def ion(self, u: float) -> np.ndarray:
        s, o = np.asarray(self.site), np.asarray(self.out)
        k = ease((u - 0.2) / 0.6)
        lift = np.array([0.0, 0.35 * math.sin(math.pi * k), 0.0])
        return s + (o - s) * k + lift

    def shrink(self, u: float) -> float:
        return ease((u - 0.12) / 0.3)

    def gather(self, u: float) -> float:
        return ease((u - 0.45) / 0.5)

    def electron(self, j: int, u: float, sink=(-1.2, -1.1, 0.0)) -> np.ndarray:
        s = np.asarray(self.site)
        start = s + np.array([0.12, 0.18 if j == 0 else -0.18, 0.12])
        end = np.asarray(sink) + np.array([0.0, 0.3 * j, 0.0])
        k = ease((u - 0.05) / 0.3)
        return start + (end - start) * k


@dataclass(frozen=True)
class Arrival:
    """A hydrated ion drifts in, sheds its water, takes two electrons and joins the surface."""

    start: tuple[float, float, float] = (2.1, -0.75, 0.3)
    site: tuple[float, float, float] = (0.33, -0.66, 0.0)

    def ion(self, u: float) -> np.ndarray:
        a, b = np.asarray(self.start), np.asarray(self.site)
        k = ease(u / 0.6)
        return a + (b - a) * k + np.array([0.0, 0.25 * math.sin(math.pi * k), 0.0])

    def shed(self, u: float) -> float:
        return ease((u - 0.35) / 0.35)

    def become(self, u: float) -> float:
        return ease((u - 0.7) / 0.25)

    def electron(self, j: int, u: float, source=(-1.2, -1.1, 0.0)) -> np.ndarray:
        a = np.asarray(source) + np.array([0.0, 0.3 * j, 0.0])
        b = np.asarray(self.site) + np.array([-0.05, 0.16 if j == 0 else -0.16, 0.12])
        k = ease((u - 0.45) / 0.3)
        return a + (b - a) * k


# ---------------------------------------------------------------------------
# Scene 05 — the standard hydrogen electrode, and heights from sea level
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Hydrogen:
    """SHE: a(H⁺) = 1, p(H₂) = 1 bar (unit fugacity), E° ≡ 0 by convention; 25 °C."""

    activity: float = 1.0
    pressure_bar: float = 1.0
    e: float = E_STD["H"]
    celsius: int = 25

    def reading(self, metal: str) -> float:
        """What a voltmeter reads with the metal on + and the SHE on −."""
        return E_STD[metal] - self.e


SHE = Hydrogen()
EVEREST_M = 8849


# ---------------------------------------------------------------------------
# Scene 06 — the series, and ships
# ---------------------------------------------------------------------------

SERIES = ("Mg", "Zn", "H", "Cu", "Ag")             # left → right, increasing E°


def cathode_of(a: str, b: str) -> str:
    """The couple with the higher reduction potential is reduced (the cathode)."""
    return a if E_STD[a] > E_STD[b] else b


def anode_of(a: str, b: str) -> str:
    return b if cathode_of(a, b) == a else a


# ---------------------------------------------------------------------------
# Scene 11 / 12 — the Nernst line and the worked example
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class NernstExample:
    zn: float = 0.10               # mol/L
    cu: float = 0.001

    @property
    def q(self) -> float:
        return self.zn / self.cu

    @property
    def log_q(self) -> float:
        return math.log10(self.q)

    @property
    def e(self) -> float:
        return DANIELL.nernst_shortcut(self.q)

    @property
    def e_exact(self) -> float:
        return DANIELL.nernst(self.q)


EXAMPLE = NernstExample()
EXAMPLE_SWAPPED = NernstExample(zn=0.001, cu=0.10)


@dataclass(frozen=True)
class Part1Teaser:
    """Part 1's closing teaser: Zn²⁺ diluted to 0.01 M against 1 M Cu²⁺ read 1.16 V."""

    zn: float = 0.01
    cu: float = 1.0

    @property
    def q(self) -> float:
        return self.zn / self.cu

    @property
    def e(self) -> float:
        return DANIELL.nernst(self.q)


PART1_TEASER = Part1Teaser()

PH_SLOPE_MV = NERNST_SLOPE * 1000                  # per pH unit, n = 1, 25 °C


# ---------------------------------------------------------------------------
# Scene 13 — Gibbs energy against reaction extent (illustrative shape)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class GibbsCurve:
    """G(ξ) = a ξ + b [ξ ln ξ + (1 − ξ) ln (1 − ξ)]: a straight standard drop plus mixing.

    Its slope dG/dξ = a + b ln(ξ/(1 − ξ)) is ΔG of the mixture, zero at the
    minimum ξ_eq = 1/(1 + e^(a/b)). The cell's reversible voltage is
    E = −(dG/dξ)/(nF): here drawn as −slope / |slope at ``xi_show``|
    (illustrative units). The real Daniell minimum sits at ξ ≈ 1 − 10⁻³⁷;
    this shape moves it left so the bottom is visible."""

    a: float = -2.2
    b: float = 1.0
    xi_show: float = 0.12

    def g(self, xi: float) -> float:
        x = float(np.clip(xi, 1e-6, 1 - 1e-6))
        return self.a * x + self.b * (x * math.log(x) + (1 - x) * math.log(1 - x))

    def slope(self, xi: float) -> float:
        x = float(np.clip(xi, 1e-6, 1 - 1e-6))
        return self.a + self.b * math.log(x / (1 - x))

    @property
    def xi_eq(self) -> float:
        return 1 / (1 + math.exp(self.a / self.b))

    def voltage(self, xi: float) -> float:
        """Relative reversible voltage: 1 at ``xi_show``, 0 at the minimum."""
        return -self.slope(xi) / abs(self.slope(self.xi_show))


GIBBS = GibbsCurve()


@dataclass(frozen=True)
class Nerve:
    """Potassium across a nerve-cell membrane at 37 °C (typical values)."""

    inside: float = 140.0          # mmol/L
    outside: float = 5.0
    celsius: int = 37

    @property
    def ratio(self) -> float:
        return self.inside / self.outside

    @property
    def e_mv(self) -> float:
        """E_K = (RT/F) ln(out/in), inside relative to outside, mV."""
        return thermal_voltage(T_BODY) * math.log(self.outside / self.inside) * 1000


NERVE = Nerve()


# ---------------------------------------------------------------------------
# Scene 16 — ions drifting through water (Part 3 teaser)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Drift:
    """Seeded random walks with a steady drift, recorded at fixed steps.

    ``charges`` gives each walker's sign; with a field pointing +x, positive
    walkers drift +x and negative ones −x."""

    count: int = 28
    charges: tuple[int, ...] = ()
    width: float = 5.0
    height: float = 2.6
    speed: float = 1.6
    drift: float = 0.22
    mean_free_time: float = 0.18
    duration: float = 24.0
    step: float = 1 / 60
    seed: int = 11

    def signs(self) -> np.ndarray:
        if self.charges:
            return np.asarray(self.charges, dtype=float)
        return -np.ones(self.count)

    @cached_property
    def track(self) -> np.ndarray:
        rng = np.random.default_rng(self.seed)
        n = len(self.signs())
        steps = int(self.duration / self.step) + 1
        pos = np.column_stack([rng.uniform(0, self.width, n), rng.uniform(0, self.height, n)])
        angle = rng.uniform(0, 2 * np.pi, n)
        out = np.zeros((steps, n, 2))
        drift = np.column_stack([self.signs() * self.drift, np.zeros(n)])
        p_turn = self.step / self.mean_free_time
        for i in range(steps):
            out[i] = pos
            turn = rng.random(n) < p_turn
            angle[turn] = rng.uniform(0, 2 * np.pi, int(turn.sum()))
            vel = self.speed * np.column_stack([np.cos(angle), np.sin(angle)]) + drift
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

    def net_shift(self, t: float) -> np.ndarray:
        d = self.unwrapped(t)[:, 0] - self.track[0][:, 0]
        s = self.signs()
        pos = float(d[s > 0].mean()) if np.any(s > 0) else 0.0
        neg = float(d[s < 0].mean()) if np.any(s < 0) else 0.0
        return np.array([pos, neg])


ION_DRIFT = Drift(count=20, charges=tuple([1] * 10 + [-1] * 10), speed=0.9, drift=0.2, mean_free_time=0.3, seed=23)


# ---------------------------------------------------------------------------
# Verification
# ---------------------------------------------------------------------------


def verify() -> list[tuple[str, bool]]:
    D, C = DANIELL, CONC
    ps = np.linspace(0, 1, 61)
    checks = [
        # voltage as energy per charge
        ("3 J over 2 C is 1.5 V", close(VOLTAGE.dv, 1.5)),
        ("1.5 V battery: 1.5 J per coulomb", close(VOLTAGE.energy(1.0), 1.5)),
        # the concentration cell
        ("100-fold copper cell: (0.05916/2)·2 = 0.05916 V", close(C.e_shortcut, 0.05916)),
        ("exact RT/2F ln 100 rounds to 0.059 V", C.e_shown == 0.059),
        ("equal concentrations: 0 V", close(C.e(0.05, 0.05), 0.0)),
        ("run-down ends at equal concentrations", close(C.run_down(1)[0], C.run_down(1)[1])),
        ("run-down voltage only falls",
         all(C.e(*C.run_down(a)) >= C.e(*C.run_down(b)) for a, b in zip(ps[:-1], ps[1:]))),
        ("dilution raises the voltage from 0",
         close(C.e(C.dilution(0), C.concentrated), 0.0) and close(C.e(C.dilution(1), C.concentrated), C.e())),
        ("picture: 3 + 25 ions → 14 and 14", CONC_PIC.left(1) == CONC_PIC.right(1) == 14),
        ("picture: ions conserved", all(CONC_PIC.left(p) + CONC_PIC.right(p) == CONC_PIC.total for p in ps)),
        ("conc run matches the picture", all(CONC_RUN.zinc_ions(p) == CONC_PIC.left(p) and
                                             CONC_RUN.copper_ions(p) == CONC_PIC.right(p) for p in ps)),
        # SHE and the series
        ("SHE is zero by definition", SHE.e == 0.0),
        ("zinc vs SHE reads −0.76 V", close(SHE.reading("Zn"), -0.76)),
        ("copper vs SHE reads +0.34 V", close(SHE.reading("Cu"), 0.34)),
        ("series runs in increasing E°", all(E_STD[a] < E_STD[b] for a, b in zip(SERIES[:-1], SERIES[1:]))),
        ("Zn–Cu: copper is the cathode", cathode_of("Zn", "Cu") == "Cu" and anode_of("Zn", "Cu") == "Zn"),
        ("Cu–Ag: copper is the anode", anode_of("Cu", "Ag") == "Cu"),
        ("zinc sits below iron (sacrificial anode)", E_STD["Zn"] < E_STD["Fe"]),
        # 1.10 V and intensive voltage
        ("Daniell E° = 0.34 − (−0.76) = 1.10 V", close(D.e_cell, 1.10)),
        ("Cu–Ag cell: 0.80 − 0.34 = 0.46 V", close(CU_AG.e_cell, 0.46)),
        ("doubling silver's E° would be wrong (1.26 V)", close(SILVER_TRAP_WRONG, 1.26)),
        ("doubling: energy ×2", close(DOUBLING.energy[1], 2 * DOUBLING.energy[0])),
        ("doubling: charge ×2", close(DOUBLING.charge[1], 2 * DOUBLING.charge[0])),
        ("doubling: voltage unchanged at 1.10 V",
         close(DOUBLING.voltage[0], DOUBLING.voltage[1]) and close(DOUBLING.voltage[0], 1.10)),
        # Faraday and Gibbs
        ("F = e·N_A = 96 485 C/mol", round(FARADAY_EXACT) == 96485),
        ("ΔG° = −2(96 485)(1.10) = −212 267 J", round(D.dg_joules) == -212267),
        ("ΔG° ≈ −212.3 kJ/mol", round(D.dg, 1) == -212.3),
        ("positive E ⇔ negative ΔG", D.e_cell > 0 > D.dg),
        ("fuel cell: 1.23 V → 237 kJ per mol water", round(-FUEL_CELL.dg) == 237),
        ("fuel cell agrees with ΔfG°(H₂O) within 1 kJ", abs(FUEL_CELL.dg - DFG_WATER) < 1.0),
        # composition
        ("Q starts at 1 and climbs",
         close(COMPOSITION.q(0), 1.0) and all(COMPOSITION.q(b) > COMPOSITION.q(a) for a, b in zip(ps[:-1], ps[1:]))),
        ("as Q climbs the voltage falls", all(COMPOSITION.e(b) < COMPOSITION.e(a) for a, b in zip(ps[:-1], ps[1:]))),
        ("run ends at Q = 19, E ≈ 1.062 V", close(COMPOSITION.q(1), 19.0) and round(COMPOSITION.e(1), 3) == 1.062),
        # Nernst
        ("RT/F × ln 10 = 0.05916 V at 298.15 K", round(NERNST_SLOPE, 5) == 0.05916),
        ("Q = 1 gives E°", close(D.nernst(1.0), D.e_cell)),
        ("Daniell slope ≈ 30 mV per decade", round(NERNST_SHOWN / D.n * 1000) == 30),
        ("Q = 100 from 0.10/0.001", close(EXAMPLE.q, 100.0) and close(EXAMPLE.log_q, 2.0)),
        ("Q = 100 → 1.041 V", round(EXAMPLE.e, 3) == 1.041),
        ("Q = 0.01 → 1.159 V", round(EXAMPLE_SWAPPED.e, 3) == 1.159),
        ("shortcut and exact Nernst agree to 0.1 mV", abs(EXAMPLE.e - EXAMPLE.e_exact) < 1e-4),
        ("Part 1 teaser (Q = 0.01) read 1.16 V",
         round(PART1_TEASER.e, 2) == 1.16 and close(PART1_TEASER.q, EXAMPLE_SWAPPED.q)),
        ("pH electrode: 59 mV per unit", round(PH_SLOPE_MV) == 59),
        # equilibrium
        ("Gibbs curve: slope is zero at the minimum", abs(GIBBS.slope(GIBBS.xi_eq)) < 1e-9),
        ("Gibbs curve: minimum is the lowest point",
         all(GIBBS.g(x) >= GIBBS.g(GIBBS.xi_eq) - 1e-12 for x in np.linspace(0.01, 0.99, 99))),
        ("voltage falls to zero at the minimum", GIBBS.voltage(GIBBS.xi_show) == 1.0 and abs(GIBBS.voltage(GIBBS.xi_eq)) < 1e-9),
        ("log K = 2(1.10)/0.05916 ≈ 37.2", round(D.log_k, 1) == 37.2),
        ("K ≈ 1.5 × 10³⁷", round(D.k_mantissa, 1) == 1.5 and D.k_exponent == 37),
        ("K exceeds ten trillion trillion trillion (10³⁷)", D.log_k > 37),
        ("−RT ln K = −nFE° (same 212 kJ)", abs(-R_GAS * T_STD * D.log_k * LN10 - D.dg_joules) < 0.002 * abs(D.dg_joules)),
        # the double layer
        ("double layer: potential falls from metal to bulk",
         DOUBLE_LAYER.phi(-0.1) > DOUBLE_LAYER.phi(0.2) > DOUBLE_LAYER.phi(1.0) > DOUBLE_LAYER.phi(6.0) >= 0),
        ("double layer: field of hundreds of millions V/m", 1e8 <= DOUBLE_LAYER.field < 1e9),
        ("Debye length ≈ 0.96 nm at 0.1 mol/L", round(DOUBLE_LAYER.debye_check, 2) == DOUBLE_LAYER.debye),
        ("compact + diffuse ≈ a billionth of a metre", 0.5 < DOUBLE_LAYER.compact + DOUBLE_LAYER.debye < 2.0),
        ("copper's step differs from zinc's", DOUBLE_LAYER_CU.phi_metal != DOUBLE_LAYER.phi_metal),
        # exchange at the surface
        ("leaving starts faster than returning", EXCHANGE.leaving(0) > EXCHANGE.returning(0)),
        ("net exchange current dies (< 1 %)", EXCHANGE.net(EXCHANGE.settled_by) < 0.01 * EXCHANGE.net(0)),
        ("exchange never stops", EXCHANGE.leaving(EXCHANGE.settled_by) > 0.9 * EXCHANGE.equilibrium),
        ("water's oxygen faces the cation", _oxygen_inward()),
        ("hexaaqua shell", len(Interface.octahedron()) == HYDRATION_NUMBER),
        # nerves
        ("potassium 28 times more concentrated inside", close(NERVE.ratio, 28.0)),
        ("E_K ≈ −89 mV at 37 °C", round(NERVE.e_mv) == -89),
        ("ions drift: cations with the field, anions against",
         ION_DRIFT.net_shift(ION_DRIFT.duration)[0] > 0 > ION_DRIFT.net_shift(ION_DRIFT.duration)[1]),
        ("Daniell run keeps both sides neutral", all(RUN.neutral_left(p) and RUN.neutral_right(p) for p in ps)),
    ]
    return checks


def _oxygen_inward() -> bool:
    c = np.zeros(3)
    for d in Interface.octahedron():
        o, h1, h2 = INTERFACE.water(c, d)
        if not (np.linalg.norm(o) < np.linalg.norm(h1) and np.linalg.norm(o) < np.linalg.norm(h2)):
            return False
    return True


def main() -> int:
    results = verify()
    bad = [name for name, ok in results if not ok]
    for name in bad:
        print("  FAIL:", name)
    print(f"echem_models: {len(results)} checks — {'all OK' if not bad else f'{len(bad)} FAILED'}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
