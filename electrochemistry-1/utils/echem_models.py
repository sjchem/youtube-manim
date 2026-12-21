"""Every number and every simulated motion in *How Chemistry Creates Electricity*.

No Manim import. Each worked example and each real-world example is a small
frozen dataclass: the givens are fields, everything the screen shows is a
property. ``python -m utils.echem_models`` runs ``verify()``: the textbook
results (NCERT Class 12, Unit 2; Class 11, Unit 8) and the brief's answers.

Sources
-------
* Standard electrode potentials at 298 K: NCERT Chemistry Part I (Class 12),
  Table 2.1 — Cu²⁺/Cu +0.34 V, Zn²⁺/Zn −0.76 V, Ag⁺/Ag +0.80 V,
  Mg²⁺/Mg −2.37 V. The Daniell cell's E° = 1.10 V and ΔrG° = −212.27 kJ mol⁻¹
  are NCERT's worked values.
* Faraday constant F = 96 485 C mol⁻¹ (CODATA 2018: 96 485.332).
* Molar masses (IUPAC): Zn 65.38, Cu 63.55 g mol⁻¹.
* Radii (Shannon, six-coordinate ions; metallic radii, CRC Handbook):
  Zn 134 pm → Zn²⁺ 74 pm; Cu 128 pm → Cu²⁺ 73 pm.
* ΔfG° (aq, 298 K, NBS tables): Zn²⁺ −147.1, Cu²⁺ +65.5 kJ mol⁻¹ — a cross-check
  on −nFE.
* Hexaaqua ions: Zn²⁺ and Cu²⁺ are both six-coordinated by water in solution.

Everything drawn at the atomic scale (lattice spacing, water sizes, event
timings, the decay of current without a bridge, the drift simulation) is
**illustrative**, and the scenes say so on screen.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from functools import cached_property

import numpy as np

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

FARADAY = 96485.0          # C per mole of electrons
AVOGADRO = 6.022e23
R_GAS = 8.314               # J K⁻¹ mol⁻¹
T_STD = 298.15              # K

# Standard reduction potentials, volts (NCERT Table 2.1).
E_STD: dict[str, float] = {
    "Cu": 0.34,
    "Zn": -0.76,
    "Ag": 0.80,
    "Mg": -2.37,
}

MOLAR_MASS: dict[str, float] = {"Zn": 65.38, "Cu": 63.55}

# Picometres: metallic radius of the atom, six-coordinate radius of the 2+ ion.
RADIUS_PM: dict[str, tuple[float, float]] = {"Zn": (134.0, 74.0), "Cu": (128.0, 73.0)}

DFG_ION = {"Zn2+": -147.1, "Cu2+": 65.5}     # kJ/mol, aqueous, 298 K
HYDRATION_NUMBER = 6


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(b))


# ---------------------------------------------------------------------------
# Scene 02 — two atoms trade two electrons
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Swap:
    """Zn → Zn²⁺ + 2e⁻ and Cu²⁺ + 2e⁻ → Cu, drawn at ``scale`` screen units per 100 pm."""

    electrons: int = 2
    scale: float = 0.62           # 134 pm → 0.83 units on the big atoms

    @property
    def zn_atom(self) -> float:
        return RADIUS_PM["Zn"][0] / 100 * self.scale

    @property
    def zn_ion(self) -> float:
        return RADIUS_PM["Zn"][1] / 100 * self.scale

    @property
    def cu_atom(self) -> float:
        return RADIUS_PM["Cu"][0] / 100 * self.scale

    @property
    def cu_ion(self) -> float:
        return RADIUS_PM["Cu"][1] / 100 * self.scale

    @property
    def zn_charge_after(self) -> int:
        return 0 + self.electrons     # neutral atom minus two electrons

    @property
    def cu_charge_after(self) -> int:
        return 2 - self.electrons


SWAP = Swap()


# ---------------------------------------------------------------------------
# The Daniell cell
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
    def work_per_mol_e(self) -> float:
        """kJ released per mole of electrons falling through E°cell: F·E."""
        return FARADAY * self.e_cell / 1000

    @property
    def dg(self) -> float:
        """ΔrG° = −nFE°, kJ per mole of reaction."""
        return -self.n * FARADAY * self.e_cell / 1000

    @property
    def dg_tables(self) -> float:
        """ΔrG° from formation Gibbs energies (Zn and Cu metals are zero)."""
        return DFG_ION["Zn2+"] - DFG_ION["Cu2+"]


DANIELL = Cell()
CHALLENGE = Cell(anode="Mg", cathode="Ag", n=2)   # Mg + 2Ag⁺ → Mg²⁺ + 2Ag


@dataclass(frozen=True)
class Stack:
    """Volta's idea: identical cells in series add their voltages."""

    cells: int = 3
    unit: Cell = DANIELL

    @property
    def voltage(self) -> float:
        return round(self.cells * self.unit.e_cell, 2)


STACK = Stack()
VOLTA_YEAR = 1800
DANIELL_YEAR = 1836


# ---------------------------------------------------------------------------
# Scene 07 — the scales
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Scales:
    moles: float = 0.1             # a tenth of a mole of reaction

    @property
    def zn_lost(self) -> float:
        return self.moles * MOLAR_MASS["Zn"]

    @property
    def cu_gained(self) -> float:
        return self.moles * MOLAR_MASS["Cu"]

    @property
    def electrons_mol(self) -> float:
        return DANIELL.n * self.moles

    @property
    def charge(self) -> float:
        return self.electrons_mol * FARADAY


SCALES = Scales()


# ---------------------------------------------------------------------------
# A running cell: ions appear, ions plate out, electrons and bridge ions flow
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CellRun:
    """The illustrative bookkeeping of one run of the cell, on a reaction-extent knob p (0 … 1).

    ``events`` zinc atoms dissolve and as many copper ions plate out, one pair
    per event, spread evenly over p. Each event moves ``n`` electrons through
    the wire and, with the bridge in, brings ``n`` nitrate ions into the zinc
    side and ``n`` potassium ions into the copper side — so both solutions stay
    neutral at every event (``neutral_*``)."""

    events: int = 6
    n: int = 2
    zn_start: int = 8              # Zn²⁺ already in the left solution
    cu_start: int = 12             # Cu²⁺ in the right solution
    travel: float = 0.14           # fraction of p an ion spends moving
    thin: float = 0.32             # zinc plate loses this fraction of thickness at p = 1
    thicken: float = 0.30          # copper plate gains this fraction

    def done(self, p: float) -> float:
        """Events completed by extent p (continuous)."""
        return float(np.clip(p, 0.0, 1.0)) * self.events

    def finished(self, p: float) -> int:
        return int(math.floor(self.done(p) + 1e-9))

    def event_window(self, k: int) -> tuple[float, float]:
        """p-interval in which event k (0-based) happens."""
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
        """Charge added on the zinc side: +2 per Zn²⁺, −1 per NO₃⁻."""
        return 2 * self.finished(p) - self.nitrate_in(p) == 0

    def neutral_right(self, p: float) -> bool:
        """Charge removed on the copper side: −2 per Cu²⁺ gone, +1 per K⁺ in."""
        return -2 * self.finished(p) + self.potassium_in(p) == 0

    def zn_thickness(self, p: float) -> float:
        return 1.0 - self.thin * float(np.clip(p, 0, 1))

    def cu_thickness(self, p: float) -> float:
        return 1.0 + self.thicken * float(np.clip(p, 0, 1))


RUN = CellRun()


# ---------------------------------------------------------------------------
# Scene 08 — no bridge: the current dies
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class NoBridge:
    """Illustrative: an opposing voltage builds as charge separates, I = I₀·e^(−t/τ).

    The opposing voltage is E(1 − e^(−t/τ)), so the net drive E − V_opp and the
    current fall together. Times are slowed for the eye (real: far below a second)."""

    tau: float = 0.9               # film seconds (slowed)
    e: float = DANIELL.e_cell

    def current(self, t: float) -> float:
        return math.exp(-max(t, 0.0) / self.tau)

    def opposing(self, t: float) -> float:
        return self.e * (1 - self.current(t))

    def imbalance(self, t: float) -> float:
        """Fraction of the final (tiny) charge separation reached."""
        return 1 - self.current(t)

    @property
    def dead_by(self) -> float:
        return 5 * self.tau        # < 1 % current left


NO_BRIDGE = NoBridge()


# ---------------------------------------------------------------------------
# Scene 10 — drift: random motion with a small net push
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Drift:
    """Seeded random walks with a steady drift, recorded at fixed steps.

    ``charges`` gives each walker's sign; with a field pointing +x, positive
    walkers drift +x and negative ones −x (drift velocity ∝ charge × field).
    Positions are stored unwrapped (for the contract) and wrapped into the
    box for drawing."""

    count: int = 28
    charges: tuple[int, ...] = ()
    width: float = 5.0
    height: float = 2.6
    speed: float = 1.6             # thermal speed, units per film second (illustrative)
    drift: float = 0.22            # drift speed, much slower than the thermal speed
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
            # Bounce off the top and bottom (exact reflection); x wraps when drawn.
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
        """Mean x displacement per sign group: (positives, negatives)."""
        d = self.unwrapped(t)[:, 0] - self.track[0][:, 0]
        s = self.signs()
        pos = float(d[s > 0].mean()) if np.any(s > 0) else 0.0
        neg = float(d[s < 0].mean()) if np.any(s < 0) else 0.0
        return np.array([pos, neg])


METAL_DRIFT = Drift(count=30, seed=11)
ION_DRIFT = Drift(count=20, charges=tuple([1] * 10 + [-1] * 10), speed=0.9, drift=0.2, mean_free_time=0.3, seed=23)


# ---------------------------------------------------------------------------
# Scenes 03 / 07 — the atomic interface (schematic)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Interface:
    """A schematic metal crystal whose surface is the plane x = 0 (metal at x < 0).

    Sites are a cols × rows × layers block; atoms drawn at the metallic
    radius, ions at the ionic radius (same ``scale`` as ``Swap``, in units per
    100 pm). A water molecule binds to a cation through its oxygen (the
    negative end), so the shell's oxygens sit closer to the ion than its
    hydrogens."""

    cols: int = 3
    rows: int = 5
    layers: int = 2
    spacing: float = 0.66
    scale: float = 0.235          # screen units per 100 pm (134 pm → 0.31)
    shell: float = 0.55            # ion centre → water oxygen
    oh: float = 0.19               # O–H bond, drawn
    hoh: float = 104.5             # degrees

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
        """Oxygen and both hydrogens of a water bound to an ion at ``centre`` along ``direction``."""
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
    """A surface metal atom leaves as a hydrated ion; its two electrons stay in the metal.

    Phases on the event clock u (0 … 1): electrons slip into the metal
    (0.05 – 0.35), the ion shrinks and leaves (0.2 – 0.8), water gathers
    round it (0.45 – 1)."""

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
    """A hydrated Cu²⁺ ion drifts in, sheds its water, takes two electrons and joins the surface.

    Phases on u: approach (0 – 0.5), water leaves (0.35 – 0.7), electrons
    arrive from inside the metal (0.45 – 0.75), the ion becomes an atom and
    grows to the metallic radius (0.7 – 0.95)."""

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
# Scenes 01 / 03 / 04 — the direct reaction in a beaker (illustrative time-lapse)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Beaker:
    """Zinc in copper sulfate: the copper coat grows, the blue fades, the solution warms.

    ``clock`` runs 0 … 1 over the time-lapse. Illustrative: a 1 mol/L solution
    with excess zinc warms by tens of degrees; the drawn rise is 25 → 41 °C."""

    t_start: float = 25.0
    t_end: float = 41.0

    def coat(self, clock: float) -> float:
        """Fraction of the final copper coat: fast at first, complete at clock = 1."""
        c = float(np.clip(clock, 0.0, 1.0))
        return (1 - math.exp(-3.2 * c)) / (1 - math.exp(-3.2))

    def blue(self, clock: float) -> float:
        """Remaining copper-ion fraction (the depth of the blue)."""
        return 1 - 0.8 * self.coat(clock)

    def temperature(self, clock: float) -> float:
        return self.t_start + (self.t_end - self.t_start) * self.coat(clock)


BEAKER = Beaker()


# ---------------------------------------------------------------------------
# Scene 13 / 14 — electrolysis
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Supply:
    """A power supply pushing against the cell: it wins only above E°cell."""

    volts: float = 1.5             # illustrative supply voltage
    cell: Cell = DANIELL

    @property
    def minimum(self) -> float:
        return self.cell.e_cell

    @property
    def wins(self) -> bool:
        return self.volts > self.minimum

    @property
    def dg_driven(self) -> float:
        """ΔG of the driven (reverse) reaction, kJ/mol: uphill."""
        return -self.cell.dg


SUPPLY = Supply()


@dataclass(frozen=True)
class WaterSplit:
    """2H₂O → 2H₂ + O₂: four electrons make two H₂ at the cathode and one O₂ at the anode."""

    electrons: int = 4
    h2: int = 2
    o2: int = 1

    @property
    def ratio(self) -> float:
        return self.h2 / self.o2

    def volumes(self, charge: float) -> tuple[float, float]:
        """Gas volumes (arbitrary units ∝ moles) after ``charge`` moles of electrons."""
        return charge * self.h2 / self.electrons, charge * self.o2 / self.electrons


WATER = WaterSplit()


@dataclass(frozen=True)
class Phone:
    """Charging: illustrative 20 % → 100 %; nominal Li-ion cell 3.7 V (real, typical)."""

    start: float = 0.2
    end: float = 1.0
    nominal: float = 3.7


PHONE = Phone()


# ---------------------------------------------------------------------------
# Scene 17 — the teaser for Part 2 (shown, not spoken)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Teaser:
    """Nernst preview: dilute the zinc ions a hundredfold and the voltmeter climbs."""

    zn: float = 0.01               # mol/L
    cu: float = 1.0

    @property
    def e(self) -> float:
        q = self.zn / self.cu
        return DANIELL.e_cell - R_GAS * T_STD / (DANIELL.n * FARADAY) * math.log(q)


TEASER = Teaser()


# ---------------------------------------------------------------------------
# Scene 15 — the sign table
# ---------------------------------------------------------------------------


SIGNS = {
    ("galvanic", "anode"): "-",
    ("galvanic", "cathode"): "+",
    ("electrolytic", "anode"): "+",
    ("electrolytic", "cathode"): "-",
}
REACTION = {"anode": "oxidation", "cathode": "reduction"}


# ---------------------------------------------------------------------------
# Verification
# ---------------------------------------------------------------------------


def verify() -> list[tuple[str, bool]]:
    D = DANIELL
    checks = [
        ("Daniell E° = 1.10 V", close(D.e_cell, 1.10)),
        ("ΔG° = −nFE° = −212.27 kJ (NCERT)", abs(D.dg - (-212.267)) < 0.01),
        ("ΔG° agrees with formation tables within 1 kJ", abs(D.dg - D.dg_tables) < 1.0),
        ("F·E per mole of electrons ≈ 106 kJ", round(D.work_per_mol_e) == 106),
        ("two moles of electrons: 2 × 106 = 212", round(D.n * D.work_per_mol_e) == 212),
        ("positive E ⇒ negative ΔG", D.e_cell > 0 > D.dg),
        ("three cells in series: 3.30 V", close(STACK.voltage, 3.30)),
        ("Mg | Ag challenge: 3.17 V", close(CHALLENGE.e_cell, 3.17)),
        ("a tenth of a mole of zinc ≈ 6.5 g", round(SCALES.zn_lost, 1) == 6.5),
        ("a tenth of a mole of copper ≈ 6.4 g", round(SCALES.cu_gained, 1) == 6.4),
        ("copper gains less mass than zinc loses", SCALES.cu_gained < SCALES.zn_lost),
        ("two electrons per atom", SCALES.electrons_mol == 2 * SCALES.moles),
        ("Zn²⁺ smaller than Zn", SWAP.zn_ion < SWAP.zn_atom),
        ("Cu²⁺ smaller than Cu", SWAP.cu_ion < SWAP.cu_atom),
        ("zinc left with charge +2", SWAP.zn_charge_after == 2),
        ("copper ends neutral", SWAP.cu_charge_after == 0),
        ("bridge keeps both sides neutral at every event",
         all(RUN.neutral_left(p) and RUN.neutral_right(p) for p in np.linspace(0, 1, 61))),
        ("electrons moved = 2 × zinc dissolved", all(RUN.electrons_moved(p) == 2 * (RUN.zinc_ions(p) - RUN.zn_start)
                                                     for p in np.linspace(0, 1, 61))),
        ("zinc dissolved = copper deposited", all(RUN.zinc_ions(p) - RUN.zn_start == RUN.cu_start - RUN.copper_ions(p)
                                                 for p in np.linspace(0, 1, 61))),
        ("current dies without a bridge (< 1 %)", NO_BRIDGE.current(NO_BRIDGE.dead_by) < 0.01),
        ("opposing voltage approaches E°", NO_BRIDGE.opposing(NO_BRIDGE.dead_by) > 0.99 * D.e_cell),
        ("supply must exceed 1.10 V", SUPPLY.wins and SUPPLY.minimum == D.e_cell),
        ("driven reaction is uphill: +212 kJ", round(SUPPLY.dg_driven) == 212),
        ("water: H₂ volume twice O₂", WATER.ratio == 2.0 and WATER.volumes(4) == (2.0, 1.0)),
        ("Nernst teaser: dilute Zn²⁺ raises E to 1.16 V", round(TEASER.e, 2) == 1.16),
        ("anode = oxidation in both cells", REACTION["anode"] == "oxidation"),
        ("anode sign flips between cell types", SIGNS[("galvanic", "anode")] != SIGNS[("electrolytic", "anode")]),
        ("electron drift opposes the field", METAL_DRIFT.net_shift(METAL_DRIFT.duration)[1] < 0),
        ("cations drift with the field, anions against",
         ION_DRIFT.net_shift(ION_DRIFT.duration)[0] > 0 > ION_DRIFT.net_shift(ION_DRIFT.duration)[1]),
        ("drift is slow beside thermal motion", METAL_DRIFT.drift < 0.2 * METAL_DRIFT.speed),
        ("water's oxygen faces the cation", _oxygen_inward()),
        ("hexaaqua shell", len(Interface.octahedron()) == HYDRATION_NUMBER),
        ("beaker: the time-lapse ends at 41 °C", close(BEAKER.temperature(1.0), BEAKER.t_end)),
        ("beaker: coat grows, blue fades, it warms",
         BEAKER.coat(1) > BEAKER.coat(0.3) > 0 and BEAKER.blue(1) < BEAKER.blue(0) and BEAKER.temperature(1) > BEAKER.t_start),
        ("Daniell 1836, Volta 1800", DANIELL_YEAR - VOLTA_YEAR == 36),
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
