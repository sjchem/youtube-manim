"""Every number and every simulated growth in *How Electricity Transforms Matter* (Part 4).

No Manim import. Each worked example and each real-world example is a small
frozen dataclass: the givens are fields, everything the screen shows is a
property. ``python -m utils.electrolysis_models`` runs ``verify()``: the
textbook results (NCERT Class 12, Unit 2.7: electrolytic cells, Faraday's
first and second laws, products of electrolysis and overpotential) and the
brief's answers.

Sources
-------
* e = 1.602176634 × 10⁻¹⁹ C and N_A = 6.02214076 × 10²³ mol⁻¹, exact in the
  2019 SI; F = N_A e = 96 485.33 C/mol, rounded to 96 485 as NCERT and
  Parts 1–3 do.
* Molar masses (IUPAC, rounded as NCERT tables print them): Cu 63.55,
  Ag 107.87, Al 26.98, Na 22.99 g/mol.
* Standard reduction potentials at 25 °C (NCERT Table 2.1): Na⁺/Na −2.71 V,
  2H₂O/H₂,OH⁻ −0.83 V, O₂,H⁺/H₂O +1.23 V, Cl₂/Cl⁻ +1.36 V, Zn −0.76 V,
  Cu +0.34 V, Ag +0.80 V.
* Water at 25 °C: ΔfG° = −237.1 kJ/mol, ΔfH° = −285.8 kJ/mol (NCERT/NIST), so
  for 2H₂O(l) → 2H₂ + O₂: ΔG° = 474.2 kJ, ΔH° = 571.6 kJ, n = 4.
* NaCl melts at 801 °C; copper density 8.96 g/cm³ (CRC Handbook).
* The 1908 International Conference on Electrical Units defined the
  international ampere by silver deposition: 1.118 mg of silver per second.
* Hall–Héroult cells run at roughly 300–500 kA (modern potlines); a drink can
  holds about 13–15 g of aluminium. The lesson uses 300 kA and 15 g and labels
  both "typical".
* Hard chromium plating from hexavalent baths runs at roughly 10–25 %
  cathode current efficiency (plating handbooks); "about a fifth".
* A human hair is about 50–100 µm wide; the lesson compares with 70 µm,
  labelled illustrative.

The electrolyser's losses (0.35 V of combined overpotential, 0.25 V of I R),
the oxygen overpotential in brine, the 90 % Faradaic efficiency of the copper
bath and every drawn growth sequence are **illustrative**, and the scenes say
so on screen.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from functools import cached_property, lru_cache

import numpy as np

from utils import echem_models as pm

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

E_CHARGE = 1.602176634e-19       # C (exact, SI 2019)
AVOGADRO = 6.02214076e23         # mol⁻¹ (exact)
FARADAY_EXACT = E_CHARGE * AVOGADRO   # 96 485.33 C/mol
FARADAY = 96485.0                # C/mol, as the lesson rounds it
SECONDS_PER_MINUTE = 60

MOLAR_MASS: dict[str, float] = {"Cu": 63.55, "Ag": 107.87, "Al": 26.98, "Na": 22.99}
ELECTRONS: dict[str, int] = {"Ag": 1, "Cu": 2, "Al": 3, "Na": 1}
DENSITY: dict[str, float] = {"Cu": 8.96}          # g/cm³

E_STD: dict[str, float] = {
    "Na": -2.71, "water_red": -0.83, "Zn": -0.76, "H": 0.00, "Cu": 0.34, "Ag": 0.80, "O2": 1.23, "Cl2": 1.36,
}
NACL_MELT_C = 801
FARADAY_LAWS_YEAR = 1833          # Faraday's laws of electrolysis (published 1833–34)

DFG_WATER = -237.1               # kJ/mol, liquid water, 298 K
DFH_WATER = -285.8               # kJ/mol


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(b))


def ease(u: float) -> float:
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------------------
# Chapter 2 — running the Daniell cell backwards
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Reverse:
    cell: pm.Cell = pm.DANIELL
    supply: float = 1.50           # illustrative supply voltage, above E°cell

    @property
    def e_cell(self) -> float:
        return self.cell.e_cell                       # +1.10 V forward

    @property
    def dg_forward(self) -> float:
        return round(self.cell.dg)                     # −212 kJ

    @property
    def e_back(self) -> float:
        return -self.e_cell

    @property
    def dg_back(self) -> float:
        return -self.dg_forward

    @property
    def wins(self) -> bool:
        return self.supply > self.e_cell


REVERSE = Reverse()

# Electrode signs: the names follow the half-reaction, the signs follow the cell type.
POLARITY = {"galvanic": {"anode": "−", "cathode": "+"}, "electrolytic": {"anode": "+", "cathode": "−"}}


# ---------------------------------------------------------------------------
# Chapter 4 — molten NaCl; chapter 5 — the competition in brine
# ---------------------------------------------------------------------------

Species = dict[str, int]


def tally(side: list[tuple[int, str, Species, int]]) -> tuple[dict[str, int], int]:
    """Atoms and net charge of one side: entries are (coefficient, name, atoms, charge)."""
    atoms: dict[str, int] = {}
    charge = 0
    for k, _, comp, q in side:
        for el, n in comp.items():
            atoms[el] = atoms.get(el, 0) + k * n
        charge += k * q
    return atoms, charge


E = (1, "e", {}, -1)


def times(k: int, entry: tuple[int, str, Species, int]) -> tuple[int, str, Species, int]:
    return (k * entry[0], entry[1], entry[2], entry[3])


@dataclass(frozen=True)
class MoltenSalt:
    melt_c: int = NACL_MELT_C
    cathode_l: tuple = ((1, "Na+", {"Na": 1}, 1), E)
    cathode_r: tuple = ((1, "Na", {"Na": 1}, 0),)
    anode_l: tuple = ((2, "Cl-", {"Cl": 1}, -1),)
    anode_r: tuple = ((1, "Cl2", {"Cl": 2}, 0), (2, "e", {}, -1))
    factor: int = 2                # double the sodium step to balance two electrons

    def balanced(self) -> bool:
        ok = all(tally(list(l)) == tally(list(r)) for l, r in ((self.cathode_l, self.cathode_r),
                                                                 (self.anode_l, self.anode_r)))
        given = sum(k for k, n, _, _ in self.anode_r if n == "e")
        taken = self.factor * sum(k for k, n, _, _ in self.cathode_l if n == "e")
        return ok and given == taken

    def overall(self) -> tuple[dict[str, int], dict[str, int]]:
        """2NaCl → 2Na + Cl₂ as element counts (formula units, both sides)."""
        return {"Na": 2, "Cl": 2}, {"Na": self.factor * 1, "Cl": 2}


MOLTEN = MoltenSalt()


@dataclass(frozen=True)
class Competition:
    """Which reaction wins at each electrode of aqueous NaCl (NCERT 2.7)."""

    o2_overpotential: float = 0.60  # illustrative extra push oxygen needs on a typical anode

    @property
    def cathode_winner(self) -> str:
        """The higher (less negative) reduction potential is reduced first."""
        return "water" if E_STD["water_red"] > E_STD["Na"] else "Na"

    @property
    def anode_on_potential(self) -> str:
        """The lower reduction potential is oxidised first: on E° alone, O₂."""
        return "O2" if E_STD["O2"] < E_STD["Cl2"] else "Cl2"

    @property
    def oxygen_effective(self) -> float:
        return E_STD["O2"] + self.o2_overpotential

    @property
    def anode_in_brine(self) -> str:
        return "O2" if self.oxygen_effective < E_STD["Cl2"] else "Cl2"


COMPETITION = Competition()


# ---------------------------------------------------------------------------
# Chapter 6 — water splitting: atoms, electrons, gas volumes, voltages
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class WaterSplit:
    waters: int = 2
    electrons: int = 4
    h2: int = 2
    o2: int = 1
    overpotential: float = 0.35    # illustrative, both electrodes together
    ohmic: float = 0.25            # illustrative I R loss

    @property
    def dg(self) -> float:          # kJ for 2H₂O(l) → 2H₂ + O₂
        return -self.waters * DFG_WATER

    @property
    def dh(self) -> float:
        return -self.waters * DFH_WATER

    @property
    def e_rev(self) -> float:
        return self.dg * 1000 / (self.electrons * FARADAY)

    @property
    def e_tn(self) -> float:
        return self.dh * 1000 / (self.electrons * FARADAY)

    @property
    def operating(self) -> float:
        return round(round(self.e_rev, 2) + self.overpotential + self.ohmic, 2)

    @property
    def voltage_efficiency(self) -> float:
        """Share of the electrical energy stored as Gibbs energy at 100 % Faradaic efficiency."""
        return round(self.e_rev, 2) / self.operating

    @property
    def volume_ratio(self) -> float:
        return self.h2 / self.o2

    def atoms_balance(self) -> bool:
        left = {"H": 2 * self.waters, "O": self.waters}
        right = {"H": 2 * self.h2, "O": 2 * self.o2}
        return left == right

    def electrons_balance(self) -> bool:
        """Cathode 4H⁺ + 4e⁻ → 2H₂ and anode 2H₂O → O₂ + 4H⁺ + 4e⁻ share the four electrons."""
        cathode = tally([(4, "H+", {"H": 1}, 1), (4, "e", {}, -1)]) == tally([(2, "H2", {"H": 2}, 0)])
        anode = tally([(2, "H2O", {"H": 2, "O": 1}, 0)]) == tally([(1, "O2", {"O": 2}, 0), (4, "H+", {"H": 1}, 1),
                                                                  (4, "e", {}, -1)])
        return cathode and anode and self.electrons == 2 * self.h2 == 4 * self.o2

    def gas(self, t: float, rate: float = 1.0) -> tuple[float, float]:
        """Ideal gas volumes (arbitrary units) after ``t``: H₂ twice O₂ at equal T and p."""
        moles_e = rate * max(t, 0.0)
        return moles_e / 2, moles_e / 4


WATER = WaterSplit()


# ---------------------------------------------------------------------------
# Chapter 7 — counting electrons
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ElectronCount:
    phone_current: float = 1.0     # A
    phone_seconds: int = 3600

    @property
    def faraday(self) -> float:
        return AVOGADRO * E_CHARGE

    @property
    def per_second(self) -> float:
        """Electrons per second in one ampere: 1 / e."""
        return 1.0 / E_CHARGE

    @property
    def phone_charge(self) -> float:
        return self.phone_current * self.phone_seconds

    @property
    def phone_moles(self) -> float:
        return self.phone_charge / FARADAY


COUNT = ElectronCount()


# ---------------------------------------------------------------------------
# Chapters 8–10 — Faraday's laws and the worked copper example
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Deposit:
    metal: str = "Cu"
    current: float = 2.00          # A
    minutes: float = 20

    @property
    def z(self) -> int:
        return ELECTRONS[self.metal]

    @property
    def molar_mass(self) -> float:
        return MOLAR_MASS[self.metal]

    @property
    def seconds(self) -> float:
        return self.minutes * SECONDS_PER_MINUTE

    @property
    def charge(self) -> float:
        return self.current * self.seconds

    @property
    def mol_e(self) -> float:
        return self.charge / FARADAY

    @property
    def mol_metal(self) -> float:
        return self.mol_e / self.z

    @property
    def mass(self) -> float:
        """m = M I t / (z F), from unrounded steps."""
        return self.molar_mass * self.charge / (self.z * FARADAY)

    @property
    def rate_g_per_min(self) -> float:
        return self.molar_mass * self.current * SECONDS_PER_MINUTE / (self.z * FARADAY)

    def mass_at(self, minutes: float) -> float:
        return self.rate_g_per_min * minutes


PLATING = Deposit()
CHALLENGE = Deposit(current=4.0, minutes=10)
SLOW = Deposit(current=1.0, minutes=40)
RATE_CURRENTS = (1.0, 2.0, 4.0)


@dataclass(frozen=True)
class FirstLaw:
    """Cu²⁺ + 2e⁻ → Cu: electrons sent and atoms made rise in lockstep."""

    z: int = ELECTRONS["Cu"]
    steps: tuple[int, ...] = (2, 4, 6, 8)

    def atoms(self, electrons: int) -> int:
        return electrons // self.z


FIRST = FirstLaw()


@dataclass(frozen=True)
class SecondLaw:
    metals: tuple[str, ...] = ("Ag", "Cu", "Al")
    electrons_sent: int = 6

    def atoms(self, metal: str) -> int:
        return self.electrons_sent // ELECTRONS[metal]

    def per_faraday(self, metal: str) -> float:
        """Grams deposited by one mole of electrons: M / z."""
        return MOLAR_MASS[metal] / ELECTRONS[metal]

    def shown(self, metal: str) -> float:
        return round(self.per_faraday(metal), 1)

    @property
    def heaviest(self) -> str:
        return max(self.metals, key=self.per_faraday)


SECOND = SecondLaw()


@dataclass(frozen=True)
class SilverAmpere:
    year: int = 1908

    @property
    def mg_per_coulomb(self) -> float:
        return MOLAR_MASS["Ag"] / FARADAY * 1000


SILVER_AMPERE = SilverAmpere()


# ---------------------------------------------------------------------------
# Chapter 11 — film thickness
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Film:
    deposit: Deposit = PLATING
    area: float = 50.0             # cm², total coated area
    hair_um: float = 70.0          # illustrative hair width

    @property
    def density(self) -> float:
        return DENSITY[self.deposit.metal]

    @property
    def thickness_cm(self) -> float:
        return self.deposit.mass / (self.density * self.area)

    @property
    def thickness_um(self) -> float:
        return self.thickness_cm * 1e4

    @property
    def hair_fraction(self) -> float:
        return self.thickness_um / self.hair_um


FILM = Film()


# ---------------------------------------------------------------------------
# Chapter 12 — Faradaic efficiency
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Efficiency:
    eta: float = 0.90              # assumed for this example
    units: int = 100
    chrome: float = 0.20           # hard chrome: "about a fifth" (typical 10–25 %)
    chrome_range: tuple[float, float] = (0.10, 0.25)   # typical hard-chrome cathode efficiency

    @property
    def to_copper(self) -> int:
        return round(self.eta * self.units)

    @property
    def to_hydrogen(self) -> int:
        return self.units - self.to_copper

    @property
    def ideal(self) -> float:
        return PLATING.mass

    @property
    def actual(self) -> float:
        return self.eta * PLATING.mass


EFFICIENCY = Efficiency()


# ---------------------------------------------------------------------------
# Chapter 13 — industry
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Can:
    grams: float = 15.0            # typical drink can (13–15 g)
    smelter_amps: float = 300_000  # typical Hall–Héroult cell

    @property
    def charge(self) -> float:
        return self.grams * ELECTRONS["Al"] * FARADAY / MOLAR_MASS["Al"]

    @property
    def seconds(self) -> float:
        return self.charge / self.smelter_amps

    @property
    def charge_rounded(self) -> int:
        return int(round(self.charge, -4))


CAN = Can()


# ---------------------------------------------------------------------------
# Chapter 11 — growth pictures (schematic, seeded)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Nucleation:
    """Top-down: islands nucleate, spread and merge (a seeded Eden-type growth).

    Each step fills one empty site: a new nucleus (not touching any island)
    while fewer than ``nuclei`` exist and the dice say so, otherwise a site
    next to an existing island. ``order`` is the fill order of every site."""

    nx: int = 26
    ny: int = 14
    nuclei: int = 9
    p_new: float = 0.35
    seed: int = 41

    @cached_property
    def order(self) -> tuple[tuple[int, int], ...]:
        rng = np.random.default_rng(self.seed)
        filled = np.zeros((self.nx, self.ny), dtype=bool)
        out: list[tuple[int, int]] = []
        made = 0

        def neighbours(i, j):
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                a, b = i + di, j + dj
                if 0 <= a < self.nx and 0 <= b < self.ny:
                    yield a, b

        while len(out) < self.nx * self.ny:
            empty = np.argwhere(~filled)
            touching = [tuple(c) for c in empty if any(filled[a, b] for a, b in neighbours(*c))]
            lonely = [tuple(c) for c in empty if not any(filled[a, b] for a, b in neighbours(*c))]
            new = made < self.nuclei and lonely and (made == 0 or rng.random() < self.p_new or not touching)
            pool = lonely if new else touching
            i, j = pool[int(rng.integers(len(pool)))]
            made += bool(new)
            filled[i, j] = True
            out.append((int(i), int(j)))
        return tuple(out)

    def filled(self, frac: float) -> list[tuple[int, int]]:
        k = int(round(np.clip(frac, 0, 1) * len(self.order)))
        return list(self.order[:k])

    def islands(self, frac: float) -> int:
        cells = set(self.filled(frac))
        seen, count = set(), 0
        for c in cells:
            if c in seen:
                continue
            count += 1
            stack = [c]
            while stack:
                i, j = stack.pop()
                if (i, j) in seen:
                    continue
                seen.add((i, j))
                stack += [n for n in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)) if n in cells and n not in seen]
        return count


NUCLEATION = Nucleation()


@dataclass(frozen=True)
class Growth:
    """Side view: the same number of atoms deposited two ways (seeded, schematic).

    * compact: each atom lands in a random column and settles into the lowest
      neighbouring column (surface diffusion) — a flat, dense film;
    * branching: each atom random-walks in from above and sticks where it
      first touches the deposit (diffusion-limited aggregation) — dendrites.
    Positions are lattice cells (column, row), in deposition order."""

    width: int = 44
    atoms: int = 300
    seed: int = 7

    @cached_property
    def compact(self) -> tuple[tuple[int, int], ...]:
        rng = np.random.default_rng(self.seed)
        h = np.zeros(self.width, dtype=int)
        out = []
        for _ in range(self.atoms):
            c = int(rng.integers(self.width))
            for _hop in range(3):
                nbrs = [(h[(c + d) % self.width], (c + d) % self.width) for d in (-1, 0, 1)]
                low = min(nbrs)[0]
                options = [n for hh, n in nbrs if hh == low]
                c = options[int(rng.integers(len(options)))] if h[c] > low else c
            out.append((c, int(h[c])))
            h[c] += 1
        return tuple(out)

    @cached_property
    def branching(self) -> tuple[tuple[int, int], ...]:
        return _dla(self.width, self.atoms, self.seed)

    @staticmethod
    def heights(cells) -> np.ndarray:
        cols = {}
        for c, r in cells:
            cols[c] = max(cols.get(c, -1), r)
        return np.array(list(cols.values()), dtype=float)

    def roughness(self, which: str) -> float:
        cells = getattr(self, which)
        h = np.full(self.width, -1.0)
        for c, r in cells:
            h[c] = max(h[c], r)
        return float(np.std(h + 1))


@lru_cache(maxsize=4)
def _dla(width: int, atoms: int, seed: int) -> tuple[tuple[int, int], ...]:
    rng = np.random.default_rng(seed)
    height = 80
    occ = np.zeros((width, height), dtype=bool)
    out: list[tuple[int, int]] = []
    top = -1
    steps = ((1, 0), (-1, 0), (0, 1), (0, -1))
    while len(out) < atoms:
        x, y = int(rng.integers(width)), top + 6
        while True:
            dx, dy = steps[int(rng.integers(4))]
            x, y = (x + dx) % width, max(y + dy, 0)
            if y > top + 12:
                x, y = int(rng.integers(width)), top + 6
                continue
            touching = y == 0 or occ[(x + 1) % width, y] or occ[(x - 1) % width, y] or occ[x, y - 1] or \
                (y + 1 < height and occ[x, y + 1])
            if touching and not occ[x, y]:
                occ[x, y] = True
                out.append((x, y))
                top = max(top, y)
                break
    return tuple(out)


GROWTH = Growth()


# ---------------------------------------------------------------------------
# Verification
# ---------------------------------------------------------------------------


def verify() -> list[tuple[str, bool]]:
    P, W, S, F = PLATING, WATER, SECOND, FILM
    return [
        ("F = N_A e = 96 485.33 C/mol", abs(FARADAY_EXACT - 96485.33) < 0.01),
        ("F rounds to 96 485", round(FARADAY_EXACT) == FARADAY),
        ("one ampere moves 6.24 × 10¹⁸ electrons a second", abs(COUNT.per_second / 1e18 - 6.2415) < 1e-3),
        ("phone: 3600 C ≈ 0.037 mol of electrons", round(COUNT.phone_moles, 3) == 0.037),
        ("Daniell: +1.10 V, ΔG° = −212 kJ", REVERSE.e_cell == 1.10 and REVERSE.dg_forward == -212),
        ("reversed: −1.10 V, +212 kJ", REVERSE.e_back == -1.10 and REVERSE.dg_back == 212),
        ("the 1.50 V supply beats the cell", REVERSE.wins),
        ("polarity flips, names do not", POLARITY["galvanic"]["anode"] != POLARITY["electrolytic"]["anode"]),
        ("molten NaCl half-reactions balance (×2)", MOLTEN.balanced()),
        ("2NaCl → 2Na + Cl₂ conserves atoms", MOLTEN.overall()[0] == MOLTEN.overall()[1]),
        ("brine cathode: water beats Na⁺", COMPETITION.cathode_winner == "water"),
        ("on E° alone, O₂ beats Cl₂ at the anode", COMPETITION.anode_on_potential == "O2"),
        ("with overpotential, Cl₂ wins in brine", COMPETITION.anode_in_brine == "Cl2"),
        ("water: ΔG° 474 kJ, ΔH° 572 kJ", round(W.dg) == 474 and round(W.dh) == 572),
        ("E_rev = 1.23 V", round(W.e_rev, 2) == 1.23),
        ("E_tn = 1.48 V", round(W.e_tn, 2) == 1.48),
        ("1.23 + 0.35 + 0.25 = 1.83 V", W.operating == 1.83),
        ("voltage efficiency ≈ 67 %", round(100 * W.voltage_efficiency) == 67),
        ("water atoms balance", W.atoms_balance()),
        ("four electrons: 2 H₂ + 1 O₂", W.electrons_balance()),
        ("gas volumes 2 : 1", W.gas(3.0)[0] == 2 * W.gas(3.0)[1]),
        ("worked example: 1200 s, 2400 C", P.seconds == 1200 and P.charge == 2400),
        ("n_e ≈ 0.02487 mol", round(P.mol_e, 5) == 0.02487),
        ("n_Cu ≈ 0.01244 mol", round(P.mol_metal, 5) == 0.01244),
        ("m ≈ 0.790 g", round(P.mass, 3) == 0.790),
        ("the rounded chain gives the same 0.790 g", round(round(P.mol_metal, 6) * P.molar_mass, 3) == 0.790),
        ("4 A × 10 min and 1 A × 40 min give the same mass",
         close(CHALLENGE.mass, P.mass) and close(SLOW.mass, P.mass)),
        ("mass ∝ current at fixed time", close(Deposit(current=4.0).mass, 2 * P.mass)),
        ("first law: 2, 4, 6, 8 electrons → 1, 2, 3, 4 atoms", [FIRST.atoms(e) for e in FIRST.steps] == [1, 2, 3, 4]),
        ("second law: six electrons → 6 Ag, 3 Cu, 2 Al", [S.atoms(m) for m in S.metals] == [6, 3, 2]),
        ("per faraday: 107.9 g Ag, 31.8 g Cu, 9.0 g Al", [S.shown(m) for m in S.metals] == [107.9, 31.8, 9.0]),
        ("silver deposits most per faraday", S.heaviest == "Ag"),
        ("silver ampere: 1.118 mg/C", round(SILVER_AMPERE.mg_per_coulomb, 3) == 1.118),
        ("film: 17.6 µm over 50 cm²", round(F.thickness_um, 1) == 17.6),
        ("film ≈ a quarter of a 70 µm hair", abs(F.hair_fraction - 0.25) < 0.01),
        ("90 % efficiency: 0.711 g", round(EFFICIENCY.actual, 3) == 0.711),
        ("hard chrome's fifth lies in its typical range",
         EFFICIENCY.chrome_range[0] <= EFFICIENCY.chrome <= EFFICIENCY.chrome_range[1]),
        ("100 units: 90 copper, 10 hydrogen", (EFFICIENCY.to_copper, EFFICIENCY.to_hydrogen) == (90, 10)),
        ("can: ≈ 160 000 C", CAN.charge_rounded == 160_000),
        ("can at 300 kA: ≈ half a second", abs(CAN.seconds - 0.5) < 0.05),
        ("nucleation: every site filled once", len(set(NUCLEATION.order)) == NUCLEATION.nx * NUCLEATION.ny),
        ("nucleation: several islands at 10 %, one film at 100 %",
         NUCLEATION.islands(0.1) >= 6 and NUCLEATION.islands(1.0) == 1),
        ("growth: equal atoms both ways", len(GROWTH.compact) == len(GROWTH.branching) == GROWTH.atoms),
        ("growth: branching is far rougher", GROWTH.roughness("branching") > 3 * GROWTH.roughness("compact")),
    ]


def main() -> int:
    results = verify()
    bad = [name for name, ok in results if not ok]
    for name in bad:
        print(f"  FAIL {name}")
    print(f"electrolysis_models: {len(results)} checks — {'all OK' if not bad else f'{len(bad)} FAILED'}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
