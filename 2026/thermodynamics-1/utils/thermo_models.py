"""Every number the lesson shows or says, computed — no Manim import.

*Thermodynamics, Part 1 — How Energy Actually Moves* (NCERT Class 11
Chemistry, unit "Thermodynamics", sections on the system and surroundings,
internal energy, work, heat and the first law, isothermal and free
expansion). The chemistry (IUPAC) sign convention is used throughout:

    ΔU = q + w        q > 0: heat into the system;  w > 0: work done ON the system.

Each worked example is a small frozen dataclass whose givens are the brief's
numbers and whose properties are every intermediate the screen shows. The
gas the lesson keeps returning to is one ideal gas that starts at
3 bar, 1 L and 300 K, so the reversible and the sudden isothermal
expansions, the insulated expansion and the free expansion all begin from
the same state and can be compared honestly.

Simulated motion (the molecules in the cylinder and in the vacuum box) is a
seeded straight-line integrator with exact reflection at the walls
(``GasSim``); its speeds scale as sqrt(T / T0), the kinetic picture of
temperature.

    python -m utils.thermo_models     # runs verify()
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

# ---------------------------------------------------------------------------
# Constants (with sources)
# ---------------------------------------------------------------------------

#: 1 bar = 1e5 Pa and 1 L = 1e-3 m³ (SI definitions), so 1 bar·L = 100 J exactly.
BAR_LITRE_J = 1e5 * 1e-3
#: Molar gas constant, CODATA 2018 exact value, J mol⁻¹ K⁻¹.
R_GAS = 8.314462618
#: Specific heat capacity of liquid water near 60 °C, J g⁻¹ K⁻¹ (≈ 4.18; CRC Handbook).
C_WATER = 4.18
SEED = 20261218


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# ---------------------------------------------------------------------------
# The first law as an account
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class FirstLaw:
    """One process in the chemistry sign convention: ΔU = q + w (joules)."""

    q: float          # heat INTO the system (negative: heat lost)
    w: float          # work done ON the system (negative: the system does work)
    label: str = ""

    @property
    def du(self) -> float:
        return self.q + self.w

    @property
    def work_out(self) -> float:
        """Work the system delivers to the surroundings (−w), for 'does forty joules of work'."""
        return -self.w

    @property
    def heat_out(self) -> float:
        return -self.q


#: Scene 08: "absorbs 100 J as heat, does 40 J of work while expanding" → ΔU = +60 J.
ABSORB = FirstLaw(q=100.0, w=-40.0, label="heated while expanding")
#: Scene 08: insulated compression, 60 J of work done on the gas → ΔU = +60 J.
ADIABATIC_PUSH = FirstLaw(q=0.0, w=60.0, label="insulated compression")
#: Scene 09: two routes between the same two states.
ROUTE_A = FirstLaw(q=100.0, w=-40.0, label="route 1")
ROUTE_B = FirstLaw(q=80.0, w=-20.0, label="route 2")
#: Scene 14 challenge: 150 J of work done on the gas while it releases 50 J of heat.
CHALLENGE = FirstLaw(q=-50.0, w=150.0, label="your turn")
#: Scene 14: a full cycle returns to its starting state, so ΔU = 0 and q_net = −w_net.
CYCLE_WORK_OUT = 100.0     # illustrative: a machine delivers 100 J of net work per cycle


# ---------------------------------------------------------------------------
# Kinds of system (scene 03)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SystemKind:
    name: str
    matter: bool       # can matter cross the boundary?
    energy: bool       # can energy cross the boundary?
    example: str


SYSTEM_KINDS = (
    SystemKind("open", True, True, "boiling pot, no lid"),
    SystemKind("closed", False, True, "sealed cylinder + piston"),
    SystemKind("isolated", False, False, "ideal vacuum flask"),
)


@dataclass(frozen=True)
class InsulatedPiston:
    """The scene 03 trap: insulation blocks heat, but a moving piston still does work."""

    heat_can_cross: bool = False
    work_can_cross: bool = True

    @property
    def isolated(self) -> bool:
        return not (self.heat_can_cross or self.work_can_cross)


INSULATED_PISTON = InsulatedPiston()


# ---------------------------------------------------------------------------
# Temperature is not internal energy (scene 05)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CupAndTank:
    """Same temperature, very different amounts: internal energy scales with the amount.

    Internal energy is extensive: at the same temperature and state, twice the
    water has twice the U (measured from any common reference state)."""

    temperature_c: float = 60.0
    cup_litres: float = 0.25
    tank_litres: float = 250.0

    @property
    def ratio(self) -> float:
        return self.tank_litres / self.cup_litres

    def energy_above(self, litres: float, room_c: float = 20.0) -> float:
        """Energy (J) each could give up cooling to room temperature: m c ΔT (1 L ≈ 1000 g)."""
        return litres * 1000.0 * C_WATER * (self.temperature_c - room_c)


CUP_TANK = CupAndTank()


# ---------------------------------------------------------------------------
# The bicycle pump and one molecule on a moving piston (scenes 01, 07, 12)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PumpStroke:
    """Illustrative quick (adiabatic) compression of air: T V^(γ−1) = constant.

    A real pump warms less (heat leaks, partial stroke); the lesson only uses
    the direction and shape of the rise, labelled illustrative."""

    t0: float = 300.0
    volume_ratio: float = 1.5      # V_start / V_end
    gamma: float = 1.4             # air, diatomic

    def temperature(self, squeeze: float) -> float:
        """Temperature when the volume has fallen by fraction ``squeeze`` of the stroke (0..1)."""
        v = 1.0 - squeeze * (1.0 - 1.0 / self.volume_ratio)
        return self.t0 * v ** (1.0 - self.gamma)

    @property
    def t_end(self) -> float:
        return self.temperature(1.0)


PUMP = PumpStroke()


def bounce_speed(speed: float, piston_speed: float) -> float:
    """Speed of a molecule after an elastic hit on a massive piston.

    ``piston_speed`` > 0: the piston moves toward the molecule (compression);
    < 0: it retreats (expansion). In the piston's frame the molecule reverses,
    so in the lab frame its speed changes by twice the piston speed."""
    return speed + 2.0 * piston_speed


@dataclass(frozen=True)
class PistonHit:
    """Scene 07 / 12 close-up, illustrative units."""

    speed: float = 3.0
    piston: float = 1.0

    @property
    def still(self) -> float:
        return bounce_speed(self.speed, 0.0)

    @property
    def pushed(self) -> float:
        return bounce_speed(self.speed, self.piston)

    @property
    def retreating(self) -> float:
        return bounce_speed(self.speed, -self.piston)


PISTON_HIT = PistonHit()


# ---------------------------------------------------------------------------
# Expansion work against a steady external pressure (scene 10)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SteadyExpansion:
    """w = −p_ext ΔV: one litre to three litres against one bar."""

    p_ext_bar: float = 1.0
    v1: float = 1.0
    v2: float = 3.0

    @property
    def dv(self) -> float:
        return self.v2 - self.v1

    @property
    def work_bar_litre(self) -> float:
        return -self.p_ext_bar * self.dv

    @property
    def w(self) -> float:
        return self.work_bar_litre * BAR_LITRE_J

    @property
    def work_out(self) -> float:
        return -self.w


STEADY = SteadyExpansion()
COMPRESSION = SteadyExpansion(p_ext_bar=1.0, v1=3.0, v2=1.0)      # the sign check: ΔV < 0 → w > 0


# ---------------------------------------------------------------------------
# One gas, four expansions (scenes 11–13)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class IdealGasState:
    p: float      # bar
    v: float      # litres
    t: float      # kelvin

    @property
    def pv(self) -> float:
        return self.p * self.v

    @property
    def moles(self) -> float:
        return self.pv * BAR_LITRE_J / (R_GAS * self.t)


START = IdealGasState(p=3.0, v=1.0, t=300.0)


@dataclass(frozen=True)
class IsothermalExpansion:
    """Ideal gas at constant T from ``start`` to ``v2``, by one sudden drop or by grains of sand.

    The sand picture removes equal pressure steps: after grain k the outside
    pressure is p_k and the gas expands, at constant T, until its own
    pressure equals p_k. Each step's work is −p_k (V_k − V_{k−1}); the total
    climbs toward the reversible −nRT ln(V2/V1)."""

    start: IdealGasState = START
    v2: float = 3.0

    def pressure(self, v: float) -> float:
        return self.start.pv / v

    @property
    def p2(self) -> float:
        return self.pressure(self.v2)

    def steps(self, n: int) -> list[tuple[float, float]]:
        """(p_ext, V after the step) for n equal pressure drops from p1 to p2."""
        p1, p2 = self.start.p, self.p2
        out = []
        for k in range(1, n + 1):
            p = p1 - (p1 - p2) * k / n
            out.append((p, self.start.pv / p))
        return out

    def work_out(self, n: int) -> float:
        """Work the gas delivers (J) with n equal pressure steps."""
        total, v_prev = 0.0, self.start.v
        for p, v in self.steps(n):
            total += p * (v - v_prev)
            v_prev = v
        return total * BAR_LITRE_J

    def w(self, n: int) -> float:
        return -self.work_out(n)

    @property
    def reversible_work_out(self) -> float:
        return self.start.pv * math.log(self.v2 / self.start.v) * BAR_LITRE_J

    @property
    def w_rev(self) -> float:
        return -self.reversible_work_out

    @property
    def du(self) -> float:
        return 0.0                      # ideal gas, constant T

    def q(self, n: int | None = None) -> float:
        """Heat absorbed from the reservoir: q = ΔU − w = −w."""
        return self.reversible_work_out if n is None else self.work_out(n)


ISOTHERMAL = IsothermalExpansion()
STEP_COUNTS = (1, 2, 4, 16)          # the sand experiment, one case at a time


@dataclass(frozen=True)
class InsulatedExpansion:
    """Insulated (q = 0) expansion lifting a load: p_ext = 1 bar until the gas pressure is 1 bar.

    Monatomic ideal gas (e.g. argon): U = 3/2 nRT = 3/2 pV. Energy balance:
    3/2 p2 V2 = 3/2 p1 V1 − p_ext (V2 − V1), with p2 = p_ext."""

    start: IdealGasState = START
    p_ext: float = 1.0
    cv_over_r: float = 1.5

    @property
    def v2(self) -> float:
        c = self.cv_over_r
        return (c * self.start.pv + self.p_ext * self.start.v) / (c * self.p_ext + self.p_ext)

    @property
    def w(self) -> float:
        return -self.p_ext * (self.v2 - self.start.v) * BAR_LITRE_J

    @property
    def q(self) -> float:
        return 0.0

    @property
    def du(self) -> float:
        return self.q + self.w

    @property
    def t2(self) -> float:
        return self.start.t * (self.p_ext * self.v2) / self.start.pv

    def temperature_at(self, v: float) -> float:
        """T part-way through the expansion: U(V) = U1 − p_ext (V − V1), U = (Cv/R) pV-equivalent nRT."""
        u1 = self.cv_over_r * self.start.pv
        return self.start.t * (u1 - self.p_ext * (v - self.start.v)) / u1


INSULATED = InsulatedExpansion()


@dataclass(frozen=True)
class FreeExpansion:
    """Rigid insulated box, the gas in one part, a vacuum in the rest: p_ext = 0."""

    start: IdealGasState = START
    v_total: float = 3.0
    p_ext: float = 0.0

    @property
    def w(self) -> float:
        return -self.p_ext * (self.v_total - self.start.v) * BAR_LITRE_J

    @property
    def q(self) -> float:
        return 0.0                      # insulated

    @property
    def du(self) -> float:
        return self.q + self.w

    @property
    def t2(self) -> float:
        return self.start.t             # ideal gas: U depends on T only, ΔU = 0

    @property
    def p2(self) -> float:
        return self.start.pv / self.v_total

    @property
    def volume_factor(self) -> float:
        return self.v_total / self.start.v

    @property
    def gas_fraction(self) -> float:
        """Share of the box the gas starts in (the partition's position)."""
        return self.start.v / self.v_total


FREE = FreeExpansion()


# ---------------------------------------------------------------------------
# Two hikers: height is a state function, distance is not (scene 09)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Mountain:
    """A smooth hill h = H exp(−r²/s²) in world units; metres are fixed by the climb."""

    peak: float = 2.0
    spread: float = 2.1
    start_r: float = 4.0
    start_angle: float = -2.2           # where the valley trailhead sits (radians, about the vertical)
    turns: float = 1.0                  # the winding trail's laps around the hill
    climb_m: float = 800.0
    samples: int = 400

    def height(self, x, z):
        return self.peak * np.exp(-(np.asarray(x) ** 2 + np.asarray(z) ** 2) / self.spread ** 2)

    def _path(self, angle) -> np.ndarray:
        s = np.linspace(0.0, 1.0, self.samples)
        r = self.start_r * (1.0 - s)
        a = self.start_angle + angle(s)
        x, z = r * np.cos(a), r * np.sin(a)
        return np.column_stack([x, self.height(x, z), z])

    def steep(self) -> np.ndarray:
        return self._path(lambda s: 0.0 * s)

    def winding(self) -> np.ndarray:
        return self._path(lambda s: 2 * np.pi * self.turns * s)

    @property
    def metres_per_unit(self) -> float:
        p = self.steep()
        return self.climb_m / float(p[-1, 1] - p[0, 1])

    @staticmethod
    def length(points: np.ndarray) -> float:
        return float(np.linalg.norm(np.diff(points, axis=0), axis=1).sum())

    def gain_m(self, points: np.ndarray) -> float:
        return float(points[-1, 1] - points[0, 1]) * self.metres_per_unit

    def length_km(self, points: np.ndarray) -> float:
        return self.length(points) * self.metres_per_unit / 1000.0

    @property
    def ratio(self) -> float:
        return self.length(self.winding()) / self.length(self.steep())


MOUNTAIN = Mountain()


# ---------------------------------------------------------------------------
# A seeded gas: straight lines, exact reflections, speeds ∝ √T
# ---------------------------------------------------------------------------


@dataclass
class GasSim:
    """Molecules in an axis-aligned box ``[lo, hi]`` (any units), stepped with exact reflection.

    ``step(dt, lo, hi, scale)`` moves every molecule by ``v · scale · dt``
    and folds any that left the box back inside by mirror reflection
    (repeatedly, so even a large storyboard step stays inside). ``scale`` is
    the kinetic temperature factor sqrt(T / T0). Bounds may change between
    steps (a moving piston, a removed partition); a molecule a moving wall
    has overtaken is reflected off the wall's new position."""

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


#: Speed bins for colouring molecules: below SLOW is cool blue, above FAST is hot.
SPEED_BINS = (0.72, 1.18)


def speed_bin_counts(speeds: np.ndarray) -> tuple[int, int, int]:
    slow, fast = SPEED_BINS
    return (int((speeds < slow).sum()), int(((speeds >= slow) & (speeds < fast)).sum()), int((speeds >= fast).sum()))


# ---------------------------------------------------------------------------
# The synthesis table (scene 15)
# ---------------------------------------------------------------------------

SYNTHESIS = (
    ("choose what you watch", r"\text{system}\,|\,\text{boundary}"),
    ("heat: hot to cold", r"q"),
    ("work: boundary moves", r"w"),
    ("the account's change", r"\Delta U=q+w"),
    ("endpoints only", r"U:\ \text{state function}"),
    ("the route matters", r"q,\ w:\ \text{path}"),
)


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def verify() -> int:
    checks: list[tuple[bool, str]] = []

    def check(ok: bool, message: str) -> None:
        checks.append((bool(ok), message))

    check(close(BAR_LITRE_J, 100.0), "1 bar·L = 100 J")
    check(close(ABSORB.du, 60.0), "100 J in, 40 J out as work → ΔU = +60 J")
    check(close(ADIABATIC_PUSH.du, 60.0) and ADIABATIC_PUSH.q == 0, "insulated 60 J push → ΔU = +60 J, q = 0")
    check(close(ROUTE_A.du, ROUTE_B.du) and ROUTE_A.q != ROUTE_B.q and ROUTE_A.w != ROUTE_B.w,
          "two routes: same ΔU, different q and w")
    check(close(CHALLENGE.du, 100.0), "challenge: +150 J work, −50 J heat → ΔU = +100 J")
    check([k.name for k in SYSTEM_KINDS] == ["open", "closed", "isolated"], "three kinds in order")
    check(SYSTEM_KINDS[0].matter and SYSTEM_KINDS[0].energy, "open: matter and energy")
    check(not SYSTEM_KINDS[1].matter and SYSTEM_KINDS[1].energy, "closed: energy only")
    check(not SYSTEM_KINDS[2].matter and not SYSTEM_KINDS[2].energy, "isolated: neither")
    check(not INSULATED_PISTON.isolated, "an insulated cylinder with a moving piston is not isolated")
    check(close(CUP_TANK.ratio, 1000.0), "tank holds 1000× the cup's water")
    check(close(CUP_TANK.energy_above(CUP_TANK.tank_litres) / CUP_TANK.energy_above(CUP_TANK.cup_litres), 1000.0),
          "…and 1000× the energy at the same temperature")
    check(PUMP.t_end > PUMP.t0 and all(PUMP.temperature(a) < PUMP.temperature(b) for a, b in ((0, .3), (.3, .7), (.7, 1))),
          "a quick compression warms the gas, steadily")
    check(close(PISTON_HIT.still, 3.0) and close(PISTON_HIT.pushed, 5.0) and close(PISTON_HIT.retreating, 1.0),
          "molecule speed 3 → 3 (still), 5 (pushed), 1 (retreating)")
    check(close(STEADY.dv, 2.0) and close(STEADY.w, -200.0), "1 L → 3 L at 1 bar: w = −200 J")
    check(COMPRESSION.w > 0, "compression against 1 bar: w > 0")
    iso = ISOTHERMAL
    check(close(iso.p2, 1.0), "isothermal: 3 bar·L → 1 bar at 3 L")
    check(close(iso.work_out(1), 200.0), "one sudden drop: 200 J (equals scene 10)")
    check(close(iso.work_out(2), 250.0), "two steps: 250 J")
    check(close(iso.work_out(4), 285.0), "four steps: 285 J")
    check(round(iso.work_out(16)) == 317, "sixteen steps: 317 J")
    check(round(iso.reversible_work_out) == 330, "reversible: 3 ln 3 bar·L ≈ 330 J")
    seq = [iso.work_out(n) for n in (1, 2, 4, 16, 64, 1024)]
    check(all(a < b for a, b in zip(seq, seq[1:])) and seq[-1] < iso.reversible_work_out,
          "more grains → more work, always below the reversible limit")
    check(close(iso.q(), iso.reversible_work_out) and close(iso.q(1), 200.0), "isothermal: q = −w (330 J vs 200 J)")
    check(close(INSULATED.v2, 2.2) and close(INSULATED.t2, 220.0) and close(INSULATED.w, -120.0),
          "insulated expansion against 1 bar: 2.2 L, 220 K, w = −120 J")
    check(close(INSULATED.du, INSULATED.w) and INSULATED.du < 0, "insulated: ΔU = w < 0, the gas cools")
    check(close(INSULATED.temperature_at(INSULATED.v2), INSULATED.t2) and close(INSULATED.temperature_at(1.0), 300.0),
          "insulated: the temperature path ends on 220 K")
    check(FREE.w == 0 and FREE.q == 0 and FREE.du == 0 and close(FREE.t2, 300.0), "free expansion: q = w = ΔU = 0, T stays 300 K")
    check(close(FREE.volume_factor, 3.0) and close(FREE.p2, 1.0), "free expansion: volume ×3, 1 bar")
    m = MOUNTAIN
    s, wd = m.steep(), m.winding()
    check(np.allclose(s[0], wd[0]) and np.allclose(s[-1], wd[-1]), "hikers share start and summit")
    check(close(m.gain_m(s), 800.0) and close(m.gain_m(wd), 800.0, 1e-9), "both climb 800 m")
    check(round(m.ratio) == 3, f"winding trail ≈ 3× as long (ratio {m.ratio:.2f})")
    gas = GasSim(60, [0, 0, 0], [1, 1, 1], seed=SEED)
    for _ in range(50):
        gas.step(0.37, [0, 0, 0], [1, 1, 1])
    check(bool((gas.pos >= 0).all() and (gas.pos <= 1).all()), "gas stays inside after big steps")
    sp0 = gas.speeds().copy()
    gas.step(0.5, [0, 0, 0], [3, 1, 1])
    check(np.allclose(gas.speeds(), sp0), "reflections keep speeds (free expansion keeps T)")
    check(close(kinetic_scale(4 * 300.0), 2.0), "speed ∝ √T")
    failed = [m for ok, m in checks if not ok]
    for ok, message in checks:
        print(("  ok   " if ok else "  FAIL ") + message)
    print(f"thermo_models: {len(checks) - len(failed)}/{len(checks)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(verify())
