"""Every number the lesson shows or says, computed — no Manim import.

*Thermodynamics, Part 3 — Why Nature Chooses a Direction* (NCERT Class 11
Chemistry, Unit 5 "Thermodynamics": spontaneity, entropy and the second law,
the third law, Gibbs energy, ΔG and equilibrium). The chemistry (IUPAC) sign
convention of Parts 1 and 2 is kept (ΔU = q + w; q > 0 is heat into the system).

Each worked example is a small frozen dataclass: its givens are the brief's
(or the textbook's) numbers and its properties are every intermediate the
screen shows. Tabulated values are NCERT Class 11 Chemistry Part I (Unit 5)
values, or CRC Handbook / NIST values where a comment says so; all at
298.15 K and 1 bar unless stated.

Simulated motion is seeded and deterministic:

* ``Shatter`` — a glass of 40 wall shards and a base, dropped onto a floor;
  ballistic flight with bounces (illustrative physics, not a fracture model);
* ``GasSim`` — straight-line flight with exact mirror reflection (Part 1's
  integrator); it is time-reversible, which ``verify()`` checks by running a
  free expansion forward, reversing every velocity and running it again;
* ``FlipSim`` — molecules that flip A ⇌ B at two fixed rates (a seeded
  two-state Markov process) whose ratio is the equilibrium constant.

    python -m utils.entropy_models     # runs verify()
"""

from __future__ import annotations

import itertools
import math
from dataclasses import dataclass, field
from functools import cached_property

import numpy as np

# ---------------------------------------------------------------------------
# Constants (with sources)
# ---------------------------------------------------------------------------

#: Boltzmann constant, exact SI value since 2019, J K⁻¹.
K_B = 1.380649e-23
#: Avogadro constant, exact SI value since 2019, mol⁻¹.
N_A = 6.02214076e23
#: Molar gas constant R = N_A k_B (8.314 J mol⁻¹ K⁻¹).
R_GAS = K_B * N_A
#: The temperature most tables use, and "room temperature" in this lesson.
T_STD = 298.15
#: 0 °C in kelvin (the brief: "minus two hundred and seventy-three point one five degrees Celsius").
ZERO_C = 273.15
#: Age of the universe, 13.8 billion years (Planck 2018), in seconds.
UNIVERSE_AGE_S = 13.8e9 * 365.25 * 86400
SEED = 20261219


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def celsius(kelvin: float) -> float:
    return kelvin - ZERO_C


# ---------------------------------------------------------------------------
# Scene 01 / 16 — a glass that shatters (illustrative ballistic shards)
# ---------------------------------------------------------------------------


def _rotation(axis: np.ndarray, angle: np.ndarray) -> np.ndarray:
    """Rodrigues rotation matrices for unit axes (n, 3) and angles (n,) → (n, 3, 3)."""
    x, y, z = axis[:, 0], axis[:, 1], axis[:, 2]
    c, s = np.cos(angle), np.sin(angle)
    C = 1 - c
    return np.stack([np.stack([c + x * x * C, x * y * C - z * s, x * z * C + y * s], -1),
                     np.stack([y * x * C + z * s, c + y * y * C, y * z * C - x * s], -1),
                     np.stack([z * x * C - y * s, z * y * C + x * s, c + z * z * C], -1)], -2)


@dataclass(frozen=True)
class Shatter:
    """A drinking glass (a cylinder of quads plus a base) falls and shatters.

    World units, y up. The glass falls from rest; when its base reaches the
    floor every shard leaves with a seeded outward, upward kick and a spin,
    then flies ballistically and bounces on the floor (restitution and
    friction) until it rests. Illustrative: no fracture mechanics."""

    radius: float = 0.55
    height: float = 1.25
    start_y: float = 0.75         # base height at t = 0 (the floor is at −1.6)
    floor: float = -1.6
    segments: int = 10
    rings: int = 4
    gravity: float = 9.0
    restitution: float = 0.32
    friction: float = 0.55
    flight: float = 2.6           # seconds simulated after impact
    rate: int = 120               # samples per second
    seed: int = SEED + 1

    @property
    def t_hit(self) -> float:
        return math.sqrt(2 * (self.start_y - self.floor) / self.gravity) if self.start_y > self.floor else 0.0

    @property
    def total(self) -> float:
        return self.t_hit + self.flight

    @cached_property
    def local(self) -> tuple[np.ndarray, list[np.ndarray]]:
        """Shard centroids (glass frame: base centre at the origin) and corner offsets from them."""
        cents, offs = [], []
        r, h = self.radius, self.height
        for i in range(self.segments):
            a0, a1 = 2 * math.pi * i / self.segments, 2 * math.pi * (i + 1) / self.segments
            for j in range(self.rings):
                y0, y1 = h * j / self.rings, h * (j + 1) / self.rings
                # The glass flares a little toward the rim.
                r0, r1 = r * (1 + 0.12 * y0 / h), r * (1 + 0.12 * y1 / h)
                quad = np.array([[r0 * math.cos(a0), y0, r0 * math.sin(a0)], [r0 * math.cos(a1), y0, r0 * math.sin(a1)],
                                 [r1 * math.cos(a1), y1, r1 * math.sin(a1)], [r1 * math.cos(a0), y1, r1 * math.sin(a0)]])
                c = quad.mean(axis=0)
                cents.append(c)
                offs.append(quad - c)
        base = np.array([[r * math.cos(a), 0.0, r * math.sin(a)] for a in
                         np.linspace(0, 2 * math.pi, self.segments, endpoint=False)])
        c = base.mean(axis=0)
        cents.append(c)
        offs.append(base - c)
        return np.array(cents), offs

    @property
    def n(self) -> int:
        return len(self.local[0])

    @cached_property
    def track(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """(times, centroids (F, n, 3), angles (F, n)) and the spin axes (n, 3) in ``self.axes``."""
        rng = np.random.default_rng(self.seed)
        cents, offs = self.local
        n = len(cents)
        axes = rng.normal(size=(n, 3))
        axes /= np.linalg.norm(axes, axis=1, keepdims=True)
        object.__setattr__(self, "_axes", axes)
        dt = 1.0 / self.rate
        frames = int(round(self.total * self.rate)) + 1
        times = np.arange(frames) * dt
        pos = np.zeros((frames, n, 3))
        ang = np.zeros((frames, n))
        p = cents + [0.0, self.start_y, 0.0]
        v = np.zeros((n, 3))
        w = np.zeros(n)
        a = np.zeros(n)
        broken = False
        resting = np.zeros(n, dtype=bool)
        for f in range(frames):
            t = times[f]
            if not broken and t >= self.t_hit:
                broken = True
                p = cents + [0.0, self.floor + 1e-6, 0.0]
                radial = cents * [1, 0, 1]
                radial /= np.maximum(np.linalg.norm(radial, axis=1, keepdims=True), 1e-9)
                v = radial * rng.uniform(0.9, 2.3, (n, 1)) + np.array([0, 1, 0]) * rng.uniform(1.3, 3.3, (n, 1))
                v += rng.normal(0, 0.25, (n, 3))
                w = rng.uniform(5.0, 11.0, n) * rng.choice([-1, 1], n)
            if broken:
                live = ~resting
                v[live, 1] -= self.gravity * dt
                p[live] += v[live] * dt
                a[live] += w[live] * dt
                lowest = self._lowest(p, a, offs, axes)
                hit = live & (lowest < self.floor)
                if hit.any():
                    p[hit, 1] += self.floor - lowest[hit]
                    v[hit, 1] = -self.restitution * v[hit, 1]
                    v[hit, 0] *= self.friction
                    v[hit, 2] *= self.friction
                    w[hit] *= 0.55
                    calm = hit & (np.abs(v[:, 1]) < 0.35)
                    resting |= calm
                    v[calm] = 0.0
                    w[calm] = 0.0
            else:
                drop = 0.5 * self.gravity * t * t
                p = cents + [0.0, self.start_y - drop, 0.0]
            pos[f], ang[f] = p, a
        return times, pos, ang

    @property
    def axes(self) -> np.ndarray:
        self.track
        return self._axes

    @staticmethod
    def _lowest(p, a, offs, axes) -> np.ndarray:
        R = _rotation(axes, a)
        low = np.empty(len(p))
        for k, off in enumerate(offs):
            low[k] = p[k, 1] + (off @ R[k].T)[:, 1].min()
        return low

    def corners(self, t: float) -> list[np.ndarray]:
        """World corners of every shard at time t (0 ≤ t ≤ total)."""
        times, pos, ang = self.track
        x = float(np.clip(t, 0, self.total)) * self.rate
        i = int(min(math.floor(x), len(times) - 2))
        f = x - i
        p = pos[i] * (1 - f) + pos[i + 1] * f
        a = ang[i] * (1 - f) + ang[i + 1] * f
        R = _rotation(self.axes, a)
        return [p[k] + off @ R[k].T for k, off in enumerate(self.local[1])]

    def energy_bookkeeping(self) -> float:
        """Kinetic + potential energy just before impact equals the potential energy at the start (per unit mass)."""
        v_hit = self.gravity * self.t_hit
        return 0.5 * v_hit ** 2 - self.gravity * (self.start_y - self.floor)


SHATTER = Shatter()


@dataclass(frozen=True)
class Coffee:
    """A cup of coffee cooling toward the room (Newton's law, illustrative time-lapse)."""

    t_hot: float = 80.0      # °C
    t_room: float = 22.0     # °C
    tau: float = 1.0         # time constant in film-seconds of the time-lapse

    def temperature(self, s: float) -> float:
        return self.t_room + (self.t_hot - self.t_room) * math.exp(-s / self.tau)


COFFEE = Coffee()


# ---------------------------------------------------------------------------
# Scene 02 — processes that run uphill in energy
# ---------------------------------------------------------------------------

#: Enthalpy of fusion of ice at 0 °C, kJ mol⁻¹ (NCERT Unit 5; Part 2's value).
FUSION_KJ = 6.01
#: Enthalpy of solution of ammonium nitrate (instant cold packs), kJ mol⁻¹ (CRC Handbook, 25.69).
COLD_PACK_KJ = 25.7


# ---------------------------------------------------------------------------
# Scenes 03–05 — counting arrangements
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Counting:
    """n distinguishable molecules, each on the left (1) or the right (0) half of a box."""

    n: int = 4

    @property
    def arrangements(self) -> list[tuple[int, ...]]:
        return list(itertools.product((1, 0), repeat=self.n))

    @property
    def total(self) -> int:
        return 2 ** self.n

    def ways(self, left: int) -> int:
        return math.comb(self.n, left)

    @property
    def splits(self) -> list[tuple[int, int]]:
        """(number on the left, number of arrangements), from all-left to all-right."""
        return [(k, self.ways(k)) for k in range(self.n, -1, -1)]

    def fraction(self, left: int) -> float:
        return self.ways(left) / self.total

    @property
    def p_all_left(self) -> float:
        return 1 / self.total

    @property
    def magnitude(self) -> int:
        """Power of ten of the number of arrangements (2¹⁰⁰ ≈ 1.27 × 10³⁰ → 30)."""
        return int(math.floor(math.log10(self.total)))

    def within(self, share: float) -> float:
        """Probability that the left share lies within ±share of one half."""
        lo, hi = math.ceil(self.n * (0.5 - share) - 1e-9), math.floor(self.n * (0.5 + share) + 1e-9)
        return sum(self.ways(k) for k in range(lo, hi + 1)) / self.total


FOUR = Counting(4)
TWENTY = Counting(20)
HUNDRED = Counting(100)
#: Scene 06: the macrostate "three left, one right".
MACRO_LEFT = 3


# ---------------------------------------------------------------------------
# Scene 05 — free expansion of a hundred molecules (time-reversible integrator)
# ---------------------------------------------------------------------------


@dataclass
class GasSim:
    """Molecules in an axis-aligned box ``[lo, hi]``, stepped with exact reflection."""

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
        return self.pos


@dataclass(frozen=True)
class Expansion:
    """A hundred molecules confined to the left half, then the partition lifts.

    ``frames`` holds positions sampled at ``rate`` per second: ``confined``
    seconds behind the partition, then ``free`` seconds in the whole box."""

    n: int = 100
    half: tuple[float, float, float] = (2.1, 1.15, 1.15)
    speed: float = 1.7
    confined: float = 6.0
    free: float = 12.0
    rate: int = 60
    seed: int = SEED + 5

    @property
    def lo(self) -> np.ndarray:
        return -np.asarray(self.half)

    @property
    def hi(self) -> np.ndarray:
        return np.asarray(self.half)

    @property
    def left_hi(self) -> np.ndarray:
        return np.array([0.0, self.half[1], self.half[2]])

    @cached_property
    def frames(self) -> np.ndarray:
        sim = GasSim(self.n, self.lo, self.left_hi, seed=self.seed, speed=self.speed)
        dt = 1.0 / self.rate
        out = [sim.pos.copy()]
        for _ in range(int(round(self.confined * self.rate))):
            out.append(sim.step(dt, self.lo, self.left_hi).copy())
        for _ in range(int(round(self.free * self.rate))):
            out.append(sim.step(dt, self.lo, self.hi).copy())
        object.__setattr__(self, "_end_velocity", sim.vel.copy())
        return np.array(out)

    @property
    def total(self) -> float:
        return self.confined + self.free

    def at(self, t: float) -> np.ndarray:
        x = float(np.clip(t, 0, self.total)) * self.rate
        i = int(min(math.floor(x), len(self.frames) - 2))
        f = x - i
        return self.frames[i] * (1 - f) + self.frames[i + 1] * f

    def left_count(self, t: float) -> int:
        return int((self.at(t)[:, 0] < 0).sum())

    def reversal_error(self) -> float:
        """Reverse every velocity at the end and run forward: how far from the moment the partition lifted?"""
        self.frames
        sim = GasSim(self.n, self.lo, self.hi, seed=self.seed, speed=self.speed)
        sim.pos = self.frames[-1].copy()
        sim.vel = -self._end_velocity
        dt = 1.0 / self.rate
        for _ in range(int(round(self.free * self.rate))):
            sim.step(dt, self.lo, self.hi)
        start = self.frames[int(round(self.confined * self.rate))]
        return float(np.abs(sim.pos - start).max())


EXPANSION = Expansion()


# ---------------------------------------------------------------------------
# Scenes 06–07 — Boltzmann's entropy and the logarithm
# ---------------------------------------------------------------------------


def boltzmann(omega: float) -> float:
    """S = k_B ln Ω, J K⁻¹."""
    return K_B * math.log(omega)


@dataclass(frozen=True)
class Pair:
    """Two independent systems side by side: counts multiply, logarithms add."""

    a: int = 10
    b: int = 20

    @property
    def combined(self) -> int:
        return self.a * self.b

    @property
    def ln_a(self) -> float:
        return math.log(self.a)

    @property
    def ln_b(self) -> float:
        return math.log(self.b)

    @property
    def ln_combined(self) -> float:
        return math.log(self.combined)


PAIR = Pair()


# ---------------------------------------------------------------------------
# Scenes 08 and 12 — melting and freezing water
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Fusion:
    """Ice ⇌ water at 1 atm, with ΔH and ΔS treated as constant near 0 °C.

    ΔS_fus = ΔH_fus / T_m (the textbook value, ≈ 22.0 J K⁻¹ mol⁻¹)."""

    dh: float = FUSION_KJ * 1000      # J mol⁻¹
    t_melt: float = ZERO_C

    @property
    def ds(self) -> float:
        return self.dh / self.t_melt

    @property
    def ds_spoken(self) -> float:
        """ΔS as the narration rounds it: twenty-two."""
        return round(self.ds)

    def dg(self, t: float) -> float:
        """ΔG of melting at temperature t (J mol⁻¹)."""
        return self.dh - t * self.ds

    def t_ds(self, t: float) -> float:
        return t * self.ds

    @property
    def t_balance(self) -> float:
        return self.dh / self.ds

    @property
    def t_balance_spoken(self) -> float:
        """ΔH over the spoken ΔS: 6010 / 22."""
        return self.dh / self.ds_spoken

    # Scene 08: freezing in a freezer at −10 °C.
    freezer: float = ZERO_C - 10

    @property
    def freeze_system(self) -> float:
        return -self.ds

    @property
    def freeze_surroundings(self) -> float:
        return self.dh / self.freezer

    @property
    def freeze_total(self) -> float:
        return self.freeze_system + self.freeze_surroundings

    # Scene 12: a cold room and a warm room.
    cold: float = ZERO_C - 10
    warm: float = ZERO_C + 10


FUSION = Fusion()


# ---------------------------------------------------------------------------
# Scene 09 — heat flows between two reservoirs
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Reservoirs:
    """q joules leave a hot reservoir and enter a cold one; ΔS = q / T for each."""

    q: float = 600.0
    t_hot: float = 400.0
    t_cold: float = 300.0

    @property
    def ds_hot(self) -> float:
        return -self.q / self.t_hot

    @property
    def ds_cold(self) -> float:
        return self.q / self.t_cold

    @property
    def total(self) -> float:
        return self.ds_hot + self.ds_cold

    @property
    def reversed_total(self) -> float:
        return self.q / self.t_hot - self.q / self.t_cold


RESERVOIRS = Reservoirs()


# ---------------------------------------------------------------------------
# Scene 10 — the third law
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Crystal:
    """A perfect crystal's vibration amplitude: classical part ∝ √T plus a small zero-point part."""

    amp_room: float = 0.13        # world units at room temperature (schematic)
    amp_zero: float = 0.025       # zero-point amplitude (schematic, never zero)
    t_room: float = T_STD

    def amplitude(self, t: float) -> float:
        return math.sqrt(self.amp_zero ** 2 + self.amp_room ** 2 * max(t, 0.0) / self.t_room)


CRYSTAL = Crystal()


@dataclass(frozen=True)
class AbsoluteEntropy:
    """Water warmed from 0 K: a simple heat-capacity model (approximate).

    Ice: C_p = c·T, so S = c·T (the Debye-like start makes S → 0 as T → 0);
    jumps of ΔH/T at melting and boiling; liquid C_p = 75.3 J K⁻¹ mol⁻¹."""

    c_ice: float = 0.150            # J K⁻² mol⁻¹ (C_p of ice ≈ 41 J K⁻¹ mol⁻¹ at 0 °C)
    cp_liquid: float = 75.3         # J K⁻¹ mol⁻¹ (NCERT)
    t_melt: float = ZERO_C
    t_boil: float = 373.15
    dh_fus: float = FUSION_KJ * 1000
    dh_vap: float = 40.79e3         # J mol⁻¹ at 100 °C (Part 2)
    t_end: float = 420.0

    @property
    def jump_melt(self) -> float:
        return self.dh_fus / self.t_melt

    @property
    def jump_boil(self) -> float:
        return self.dh_vap / self.t_boil

    def entropy(self, t: float, phase_fraction: float | None = None) -> float:
        """S(T) just below a transition; at the transition temperature itself use ``after``."""
        t = max(t, 0.0)
        s = self.c_ice * min(t, self.t_melt)
        if t > self.t_melt:
            s += self.jump_melt + self.cp_liquid * math.log(min(t, self.t_boil) / self.t_melt)
        if t > self.t_boil:
            s += self.jump_boil + 33.6 * math.log(t / self.t_boil)   # steam C_p ≈ 33.6 J K⁻¹ mol⁻¹
        return s

    def staircase(self, samples: int = 240) -> np.ndarray:
        """(T, S) points including both ends of each vertical jump."""
        pts = []
        for t in np.linspace(0, self.t_melt, samples // 3):
            pts.append((t, self.entropy(t)))
        pts.append((self.t_melt, self.entropy(self.t_melt) + self.jump_melt))
        for t in np.linspace(self.t_melt, self.t_boil, samples // 3)[1:]:
            pts.append((t, self.entropy(t)))
        pts.append((self.t_boil, self.entropy(self.t_boil) + self.jump_boil))
        for t in np.linspace(self.t_boil, self.t_end, samples // 6)[1:]:
            pts.append((t, self.entropy(t)))
        return np.array(pts)


ABSOLUTE = AbsoluteEntropy()


# ---------------------------------------------------------------------------
# Scenes 11–13 — Gibbs energy
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class GibbsBars:
    """Scene 11's bars: the warm-room ice, ΔS_sys and ΔS_surr = −ΔH/T, then ΔG = −T ΔS_total."""

    t: float = FUSION.warm

    @property
    def ds_sys(self) -> float:
        return FUSION.ds

    @property
    def ds_surr(self) -> float:
        return -FUSION.dh / self.t

    @property
    def ds_total(self) -> float:
        return self.ds_sys + self.ds_surr

    @property
    def dg(self) -> float:
        return -self.t * self.ds_total


GIBBS_BARS = GibbsBars()


@dataclass(frozen=True)
class Case:
    """One of the four sign cases, with a real reaction (ΔH kJ, ΔS J K⁻¹, 298 K data)."""

    name: str
    reaction: str
    dh: float
    ds: float

    def dg(self, t: float) -> float:
        """kJ."""
        return self.dh - t * self.ds / 1000

    @property
    def crossing(self) -> float | None:
        """Temperature where ΔG = 0, if it lies above 0 K."""
        if self.ds == 0:
            return None
        t = self.dh * 1000 / self.ds
        return t if t > 0 else None

    def favourable(self, t: float) -> bool:
        return self.dg(t) < 0


#: 2H₂O₂(l) → 2H₂O(l) + O₂(g): from Δ_fH (−187.8, −285.8) and S° (109.6, 69.9, 205.2) (NCERT / CRC).
PEROXIDE = Case("always", r"2H_2O_2(l) -> 2H_2O(l) + O_2(g)", -196.0, 125.8)
#: 3O₂(g) → 2O₃(g): Δ_fH(O₃) = +142.7 kJ, S°(O₃) = 238.9, S°(O₂) = 205.2 (CRC).
OZONE = Case("never", r"3O_2(g) -> 2O_3(g)", 285.4, -137.8)
MELTING = Case("hot", r"H_2O(s) -> H_2O(l)", FUSION_KJ, FUSION.ds)
FREEZING = Case("cold", r"H_2O(l) -> H_2O(s)", -FUSION_KJ, -FUSION.ds)
CASES = (PEROXIDE, OZONE, MELTING, FREEZING)


@dataclass(frozen=True)
class Kiln:
    """Scene 13 challenge: CaCO₃(s) → CaO(s) + CO₂(g), rounded data (NCERT/CRC: +178.3 kJ, +160.4 J K⁻¹)."""

    dh: float = 178.0      # kJ
    ds: float = 160.0      # J K⁻¹

    @property
    def t_switch(self) -> float:
        return self.dh * 1000 / self.ds

    @property
    def t_spoken(self) -> float:
        return round(self.t_switch, -2)

    @property
    def celsius(self) -> float:
        return celsius(self.t_switch)

    @property
    def celsius_spoken(self) -> float:
        return round(self.celsius, -1)


KILN = Kiln()


# ---------------------------------------------------------------------------
# Scene 14 — equilibrium: the Gibbs valley and molecules that keep flipping
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Equilibrium:
    """An ideal A ⇌ B mixture at 298.15 K with K = 10.

    G(ξ) per mole of molecules (G°_A = 0): ξ Δ_rG° + RT[(1−ξ)ln(1−ξ) + ξ ln ξ].
    Its slope is Δ_rG = Δ_rG° + RT ln Q with Q = ξ / (1 − ξ); the bottom is at Q = K."""

    k: float = 10.0
    t: float = T_STD

    @property
    def rt(self) -> float:
        return R_GAS * self.t

    @property
    def dg0(self) -> float:
        """J mol⁻¹."""
        return -self.rt * math.log(self.k)

    @property
    def xi_eq(self) -> float:
        return self.k / (1 + self.k)

    def g(self, xi: float) -> float:
        xi = float(np.clip(xi, 1e-12, 1 - 1e-12))
        return xi * self.dg0 + self.rt * ((1 - xi) * math.log(1 - xi) + xi * math.log(xi))

    def slope(self, xi: float) -> float:
        xi = float(np.clip(xi, 1e-12, 1 - 1e-12))
        return self.dg0 + self.rt * math.log(xi / (1 - xi))

    def k_of(self, dg0: float) -> float:
        return math.exp(-dg0 / self.rt)


EQUILIBRIUM = Equilibrium()


@dataclass(frozen=True)
class FlipSim:
    """N molecules flipping A → B at ``kf`` and B → A at ``kb`` per second (kf / kb = K), all A at t = 0."""

    n: int = 44
    kf: float = 0.5
    kb: float = 0.05
    duration: float = 40.0
    rate: int = 60
    seed: int = SEED + 14

    @cached_property
    def states(self) -> np.ndarray:
        """(frames, n) booleans, True = B."""
        rng = np.random.default_rng(self.seed)
        dt = 1.0 / self.rate
        frames = int(round(self.duration * self.rate)) + 1
        out = np.zeros((frames, self.n), dtype=bool)
        state = np.zeros(self.n, dtype=bool)
        for f in range(1, frames):
            u = rng.random(self.n)
            flip = np.where(state, u < self.kb * dt, u < self.kf * dt)
            state = state ^ flip
            out[f] = state
        return out

    def at(self, t: float) -> np.ndarray:
        f = int(np.clip(round(t * self.rate), 0, len(self.states) - 1))
        return self.states[f]

    def b_count(self, t: float) -> int:
        return int(self.at(t).sum())

    def expected_b(self, t: float) -> float:
        k = self.kf + self.kb
        return self.n * self.kf / k * (1 - math.exp(-k * t))

    def flips(self, t0: float, t1: float) -> tuple[int, int]:
        """(A → B, B → A) events between t0 and t1."""
        a, b = int(round(t0 * self.rate)), int(round(t1 * self.rate))
        s = self.states[a:b + 1].astype(int)
        d = np.diff(s, axis=0)
        return int((d == 1).sum()), int((d == -1).sum())

    @property
    def k_ratio(self) -> float:
        return self.kf / self.kb


FLIPS = FlipSim()


# ---------------------------------------------------------------------------
# Scene 15 — possible is not fast
# ---------------------------------------------------------------------------

#: C(diamond) → C(graphite), ΔG° at 298.15 K, kJ mol⁻¹ (Δ_fG°(diamond) = +2.900, CRC / NIST).
DIAMOND_DG = -2.9


@dataclass(frozen=True)
class Landscape:
    """A schematic energy landscape: a shallow valley (diamond), a high pass, a deeper valley (graphite)."""

    def height(self, x: float, z: float = 0.0) -> float:
        return (-1.0 * math.exp(-((x + 1.75) ** 2) / 0.45) - 1.75 * math.exp(-((x - 1.85) ** 2) / 0.55)
                + 2.0 * math.exp(-(x ** 2) / 0.32) + 0.16 * z * z)

    def grid(self, xs: np.ndarray, zs: np.ndarray) -> np.ndarray:
        return np.array([[[x, self.height(x, z), z] for x in xs] for z in zs])

    def minimum(self, lo: float, hi: float) -> tuple[float, float]:
        xs = np.linspace(lo, hi, 4001)
        hs = np.array([self.height(x) for x in xs])
        k = int(hs.argmin())
        return float(xs[k]), float(hs[k])

    @property
    def left(self) -> tuple[float, float]:
        return self.minimum(-3.2, -0.3)

    @property
    def right(self) -> tuple[float, float]:
        return self.minimum(0.3, 3.4)

    @property
    def pass_height(self) -> float:
        xs = np.linspace(self.left[0], self.right[0], 4001)
        return float(max(self.height(x) for x in xs))


LANDSCAPE = Landscape()


# ---------------------------------------------------------------------------
# Synthesis (scene 16)
# ---------------------------------------------------------------------------

SYNTHESIS = (
    ("energy is conserved", r"\Delta U=q+w"),
    ("total entropy never falls", r"\Delta S_{\text{total}}\geq 0"),
    ("a perfect crystal at 0 K", r"S(0\,\mathrm{K})=0"),
    ("the direction at constant T, p", r"\Delta G=\Delta H-T\Delta S"),
)


# ---------------------------------------------------------------------------
# verify()
# ---------------------------------------------------------------------------


def verify() -> int:
    checks: list[tuple[bool, str]] = []

    def check(ok: bool, message: str) -> None:
        checks.append((bool(ok), message))

    check(close(R_GAS, 8.314462618, 1e-9), "R = N_A k_B = 8.314 J/(mol K)")
    # Counting
    check(FOUR.total == 16 and [w for _, w in FOUR.splits] == [1, 4, 6, 4, 1], "four molecules: 16 = 1+4+6+4+1")
    check(len(FOUR.arrangements) == 16 and len(set(FOUR.arrangements)) == 16, "the 16 arrangements are all different")
    check(sum(1 for a in FOUR.arrangements if sum(a) == 2) == 6, "enumeration: six arrangements with two on the left")
    check(max(FOUR.splits, key=lambda s: s[1])[0] == 2, "the even split has the most arrangements")
    check(FOUR.ways(MACRO_LEFT) == 4, "macrostate 3 left / 1 right has 4 microstates")
    check(close(HUNDRED.total, 1.2676506002282294e30) and HUNDRED.magnitude == 30, "2¹⁰⁰ ≈ 1.27 × 10³⁰")
    check(close(HUNDRED.p_all_left, 7.888609052210118e-31), "P(all 100 left) ≈ 7.9 × 10⁻³¹")
    check(UNIVERSE_AGE_S * HUNDRED.p_all_left < 1e-12, "one look per second since the Big Bang: expected sightings ≪ 1")
    check(HUNDRED.within(0.1) > TWENTY.within(0.1) > FOUR.within(0.1), "more molecules → the split crowds the middle")
    check(HUNDRED.within(0.15) > 0.99, "with 100 molecules, 35–65 on the left holds > 99 %")
    check(round(N_A / 1e23) == 6, "a mole ≈ 6 × 10²³")
    # Expansion
    E = EXPANSION
    f = E.frames
    c0 = int(round(E.confined * E.rate))
    check(bool((f[:c0 + 1, :, 0] <= 1e-9).all()), "behind the partition every molecule stays left")
    late = [E.left_count(t) for t in np.linspace(E.confined + 6, E.total, 40)]
    check(all(30 <= x <= 70 for x in late) and abs(np.mean(late) - 50) < 6, f"after spreading the left count wobbles near 50 ({min(late)}–{max(late)})")
    check(bool((f >= E.lo - 1e-9).all() and (f <= E.hi + 1e-9).all()), "molecules stay inside the box")
    check(E.reversal_error() < 1e-6, f"reversing every velocity retraces the expansion (error {E.reversal_error():.1e})")
    # Logarithm
    check(PAIR.combined == 200 and close(PAIR.ln_combined, PAIR.ln_a + PAIR.ln_b), "ln 200 = ln 10 + ln 20")
    check(boltzmann(1) == 0.0, "S = k ln 1 = 0")
    check(close(boltzmann(200), boltzmann(10) + boltzmann(20)), "Boltzmann entropies add for independent systems")
    # Fusion and freezing
    F = FUSION
    check(round(F.ds) == 22 and abs(F.ds - 22.0) < 0.01, f"ΔS_fus = 6010 / 273.15 = {F.ds:.3f} ≈ 22.0")
    check(round(-F.freeze_system) == 22 and round(F.freeze_surroundings) == 23, f"freezer: −{F.ds:.2f} and +{F.freeze_surroundings:.2f}")
    check(F.freeze_total > 0, f"freezing at −10 °C: ΔS_total = +{F.freeze_total:.2f} > 0")
    check(close(F.dg(F.cold), 220.0, 1e-3) and close(F.dg(F.warm), -220.0, 1e-3), "ΔG(−10 °C) = +220, ΔG(+10 °C) = −220 J/mol")
    check(close(F.t_balance, ZERO_C) and round(F.t_balance_spoken) == 273, "T = ΔH/ΔS = 273 K")
    check(F.t_ds(F.cold) < F.dh < F.t_ds(F.warm), "TΔS < ΔH when cold, > ΔH when warm")
    # Reservoirs
    Rv = RESERVOIRS
    check(close(Rv.ds_hot, -1.5) and close(Rv.ds_cold, 2.0) and close(Rv.total, 0.5), "−600/400 + 600/300 = +0.5 J/K")
    check(close(Rv.reversed_total, -0.5), "the reverse flow would give −0.5 J/K")
    # Third law
    check(CRYSTAL.amplitude(0) > 0 and CRYSTAL.amplitude(0) < 0.3 * CRYSTAL.amplitude(T_STD), "zero-point jiggle is small but not zero")
    A = ABSOLUTE
    st = A.staircase()
    check(A.entropy(0) == 0 and bool(np.all(np.diff(st[:, 1]) >= -1e-12)), "S(0) = 0 and S never falls on warming")
    check(abs(A.entropy(T_STD) - 69.9) < 1.5, f"liquid water at 25 °C ≈ 70 J/(K mol) (model {A.entropy(T_STD):.1f})")
    check(close(A.jump_melt, FUSION.ds), "the melting jump is ΔH_fus / T_m")
    check(A.jump_boil > 4 * A.jump_melt, "the boiling jump dwarfs the melting jump")
    # Gibbs
    G = GIBBS_BARS
    check(G.ds_sys > 0 > G.ds_surr and G.ds_total > 0 and G.dg < 0, "warm room: ΔS_total > 0 and ΔG < 0")
    check(close(G.dg, FUSION.dg(G.t)), "−T ΔS_total equals ΔH − T ΔS")
    for case in CASES:
        lo, hi = case.favourable(100.0), case.favourable(2000.0)
        expect = {"always": (True, True), "never": (False, False), "hot": (False, True), "cold": (True, False)}[case.name]
        check((lo, hi) == expect, f"{case.reaction}: favourable at 100 K / 2000 K = {expect}")
    check(PEROXIDE.dh < 0 < PEROXIDE.ds and OZONE.dh > 0 > OZONE.ds, "signs of the always / never cases")
    check(round(KILN.t_spoken) == 1100 and round(KILN.celsius_spoken) == 840, f"kiln: {KILN.t_switch:.1f} K ≈ 1100 K ≈ 840 °C")
    # Equilibrium
    Q = EQUILIBRIUM
    xs = np.linspace(0.001, 0.999, 9981)
    gs = np.array([Q.g(x) for x in xs])
    check(abs(xs[gs.argmin()] - Q.xi_eq) < 2e-3, f"the valley bottom is at ξ = K/(1+K) = {Q.xi_eq:.3f}")
    check(abs(Q.slope(Q.xi_eq)) < 1e-6, "slope Δ_rG = 0 at the bottom")
    check(Q.slope(0.3) < 0 < Q.slope(0.97), "downhill before equilibrium, uphill past it")
    check(round(Q.dg0 / 1000, 1) == -5.7 and close(Q.k_of(Q.dg0), 10.0), f"Δ_rG° = {Q.dg0 / 1000:.3f} kJ ↔ K = 10")
    check(Q.k_of(2 * Q.dg0) > Q.k, "more negative Δ_rG° → larger K")
    S = FLIPS
    check(close(S.k_ratio, Q.k), "the two flip rates have ratio K")
    late = [S.b_count(t) for t in np.linspace(20, S.duration, 60)]
    check(abs(np.mean(late) - S.n * Q.xi_eq) < 3, f"B settles near {S.n * Q.xi_eq:.0f} of {S.n} (mean {np.mean(late):.1f})")
    fw, bw = S.flips(20, S.duration)
    check(fw > 5 and bw > 5 and abs(fw - bw) <= max(4, 0.35 * (fw + bw) / 2), f"at equilibrium flips both ways balance ({fw} vs {bw})")
    # Diamond
    L = LANDSCAPE
    check(DIAMOND_DG < 0 and round(DIAMOND_DG) == -3, "diamond → graphite ΔG ≈ −3 kJ/mol")
    check(L.right[1] < L.left[1] < L.pass_height, "graphite valley deeper; the pass is higher than both")
    # Shatter
    sh = SHATTER
    first = np.vstack(sh.corners(0.0))
    last_parts = sh.corners(sh.total)
    last = np.vstack(last_parts)
    check(abs(sh.energy_bookkeeping()) < 1e-9, "falling glass: kinetic energy at impact = potential energy lost")
    check(bool((last[:, 1] >= sh.floor - 1e-6).all()), "every shard rests on or above the floor")
    check(float(np.ptp(first[:, 1])) < sh.height + 1e-9, "at t = 0 the glass is whole")
    spread = np.linalg.norm(np.array([c.mean(axis=0) for c in last_parts])[:, [0, 2]], axis=1)
    check(spread.mean() > 1.2, f"the shards scatter across the floor (mean {spread.mean():.2f})")
    check(COFFEE.temperature(0) == COFFEE.t_hot and COFFEE.temperature(50) - COFFEE.t_room < 1e-6, "the coffee cools to the room")
    failed = [msg for ok, msg in checks if not ok]
    for ok, message in checks:
        print(("  ok   " if ok else "  FAIL ") + message)
    print(f"entropy_models: {len(checks) - len(failed)}/{len(checks)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(verify())
