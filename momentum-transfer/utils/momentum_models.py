"""The physics model behind *Momentum Transfer — The Hidden Physics of Fluid Flow*.

Nothing here imports Manim. Every number the lesson shows or says is a field
or a property of one small frozen dataclass below, and ``verify()`` checks the
textbook results (Newton's law, the Hagen–Poiseuille profile, the force
balance, the Reynolds number, Darcy–Weisbach with Colebrook) against
independent numerical recomputations.

    python -m utils.momentum_models

Units are SI throughout: metres, seconds, kilograms, pascals.

Sources for the real fluid data
-------------------------------
* Water, 0–100 °C: the Vogel equation μ = A·10^(B/(T − C)) with A = 2.414e-5
  Pa·s, B = 247.8 K, C = 140 K (fits the CRC Handbook table: 1.002 mPa·s at
  20 °C, 0.355 mPa·s at 80 °C). Density rounded to 1000 kg/m³.
* Air: Sutherland's law with μ₀ = 1.716e-5 Pa·s at 273.15 K, S = 110.4 K
  (White, *Viscous Fluid Flow*; 18.1 µPa·s at 20 °C, 21.7 µPa·s at 100 °C).
* Honey: typical 2–10 Pa·s at 20 °C (varies with water content); the lesson
  uses 7 Pa·s and 1400 kg/m³ and labels it "typical".
* Water thermal diffusivity at 20 °C: 1.43e-7 m²/s (Incropera, Table A.6).
* NaCl in water at 25 °C: D ≈ 1.5e-9 m²/s (Cussler, *Diffusion*, Table 5.2-1).
* Commercial steel roughness ε = 0.045 mm (Moody 1944; standard tables).
* The **process liquid** (μ = 0.1 Pa·s, ρ = 1000 kg/m³, c_p = 2000 J/(kg·K))
  is illustrative: a light-oil-like liquid chosen so every worked number is
  clean, and so the hook's flow stays laminar after the diameter is halved.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

SEED = 20261214

# ---------------------------------------------------------------------------
# Fluids
# ---------------------------------------------------------------------------


def water_mu(celsius: float) -> float:
    """Dynamic viscosity of liquid water (Vogel fit to CRC data), Pa·s."""
    return 2.414e-5 * 10 ** (247.8 / (celsius + 273.15 - 140.0))


def air_mu(celsius: float) -> float:
    """Dynamic viscosity of air (Sutherland's law), Pa·s."""
    t, t0, s = celsius + 273.15, 273.15, 110.4
    return 1.716e-5 * (t / t0) ** 1.5 * (t0 + s) / (t + s)


@dataclass(frozen=True)
class Fluid:
    name: str
    rho: float          # kg/m³
    mu: float           # Pa·s
    note: str = ""

    @property
    def nu(self) -> float:
        """Kinematic viscosity, the momentum diffusivity (m²/s)."""
        return self.mu / self.rho


WATER = Fluid("water", 1000.0, 1.0e-3, "20 °C, rounded from 998 kg/m³ and 1.002 mPa·s (CRC)")
HONEY = Fluid("honey", 1400.0, 7.0, "typical, 20 °C (2–10 Pa·s depending on water content)")
LIQUID = Fluid("process liquid", 1000.0, 0.1, "illustrative light-oil-like liquid")


# ---------------------------------------------------------------------------
# Scene 03 — two trains swap sandbags: momentum moves sideways
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Trains:
    v_fast: float = 12.0     # m/s
    v_slow: float = 4.0      # m/s
    bag_ratio: float = 0.06  # bag mass / train mass
    rounds: int = 16

    def speeds(self) -> list[tuple[float, float]]:
        """Speeds after each round: one bag each way, each landing with its sender's speed."""
        f, s = self.v_fast, self.v_slow
        out = [(f, s)]
        for _ in range(self.rounds):
            f, s = f - self.bag_ratio * (f - s), s + self.bag_ratio * (f - s)
            out.append((f, s))
        return out

    @property
    def average(self) -> float:
        return (self.v_fast + self.v_slow) / 2


TRAINS = Trains()


# ---------------------------------------------------------------------------
# Scene 04 — honey versus water down a slope (gravity film flow)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Slope:
    angle_deg: float = 20.0
    film: float = 0.003      # m, film thickness

    def mean_speed(self, fluid: Fluid) -> float:
        """Mean speed of a thin film on an incline: ρ g sinθ h² / (3μ)."""
        return fluid.rho * 9.81 * math.sin(math.radians(self.angle_deg)) * self.film ** 2 / (3 * fluid.mu)

    @property
    def viscosity_ratio(self) -> float:
        return HONEY.mu / WATER.mu


SLOPE = Slope()


# ---------------------------------------------------------------------------
# Scene 05 — molecules carry momentum across a gas shear flow (seeded toy model)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class GasShear:
    """A 2D toy gas in a shear flow, in screen-free units (channel height 1).

    Each molecule moves with a thermal speed in a random direction; its forward
    velocity relaxes toward the local flow speed u(y) = top·y (collisions with
    neighbours). Crossings of the mid-line y = ½ are logged: downward travellers
    arrive with more forward velocity than upward ones, so forward momentum
    flows downward with no net flow of molecules. Illustrative, not to scale."""

    n: int = 54
    steps: int = 900
    dt: float = 0.02
    thermal: float = 0.55
    top: float = 1.0
    relax: float = 0.35      # collision time
    width: float = 2.0
    seed: int = SEED + 5

    def flow(self, y):
        return self.top * np.asarray(y)

    def run(self) -> dict[str, np.ndarray]:
        rng = np.random.default_rng(self.seed)
        x = rng.uniform(0, self.width, self.n)
        y = rng.uniform(0.04, 0.96, self.n)
        ang = rng.uniform(0, 2 * np.pi, self.n)
        vx = self.flow(y) + self.thermal * np.cos(ang)
        vy = self.thermal * np.sin(ang)
        xs, ys, vxs = [x.copy()], [y.copy()], [vx.copy()]
        down, up = [], []
        for _ in range(self.steps):
            y_old = y.copy()
            vx = vx + (self.flow(y) - vx) * self.dt / self.relax
            x = (x + vx * self.dt) % self.width
            y = y + vy * self.dt
            low, high = y < 0.02, y > 0.98
            y = np.where(low, 0.04 - y, np.where(high, 1.96 - y, y))
            vy = np.where(low | high, -vy, vy)
            # an occasional collision redirects the thermal motion
            hit = rng.random(self.n) < self.dt / self.relax
            new = rng.uniform(0, 2 * np.pi, self.n)
            vy = np.where(hit, self.thermal * np.sin(new), vy)
            crossed_down = (y_old >= 0.5) & (y < 0.5)
            crossed_up = (y_old < 0.5) & (y >= 0.5)
            down.extend(vx[crossed_down].tolist())
            up.extend(vx[crossed_up].tolist())
            xs.append(x.copy())
            ys.append(y.copy())
            vxs.append(vx.copy())
        return {"x": np.array(xs), "y": np.array(ys), "vx": np.array(vxs), "down": np.array(down), "up": np.array(up)}

    @property
    def crossings(self) -> tuple[int, int]:
        r = self.run()
        return len(r["down"]), len(r["up"])

    @property
    def mean_down(self) -> float:
        return float(np.mean(self.run()["down"]))

    @property
    def mean_up(self) -> float:
        return float(np.mean(self.run()["up"]))


GAS = GasShear()


@dataclass(frozen=True)
class Temperature:
    """Viscosity against temperature: liquids thin, gases thicken."""

    cold: float = 20.0
    hot_water: float = 80.0
    hot_air: float = 100.0

    @property
    def water_ratio(self) -> float:
        return water_mu(self.hot_water) / water_mu(self.cold)

    @property
    def air_ratio(self) -> float:
        return air_mu(self.hot_air) / air_mu(self.cold)

    @property
    def air_percent(self) -> int:
        return int(round((self.air_ratio - 1) * 100))


TEMPS = Temperature()


# ---------------------------------------------------------------------------
# Scenes 06–07 — the sliding plate (plane Couette flow and its start-up)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Plate:
    fluid: Fluid = LIQUID
    speed: float = 0.4        # m/s, top plate
    gap: float = 0.002        # m
    area: float = 0.5         # m²

    @property
    def gradient(self) -> float:
        """du/dy of the steady straight-line profile (1/s)."""
        return self.speed / self.gap

    @property
    def stress(self) -> float:
        return self.fluid.mu * self.gradient

    @property
    def force(self) -> float:
        return self.stress * self.area

    @property
    def gap_mm(self) -> float:
        return self.gap * 1000

    @property
    def diffusion_time(self) -> float:
        return self.gap ** 2 / self.fluid.nu

    def u(self, y: float, t: float, terms: int = 80) -> float:
        """Start-up flow: plate at y = gap starts moving at t = 0 (exact series)."""
        h, v, nu = self.gap, self.speed, self.fluid.nu
        if t <= 0:
            return v if y >= h else 0.0
        out = v * y / h
        for n in range(1, terms + 1):
            out -= 2 * v * (-1) ** (n + 1) / (n * math.pi) * math.sin(n * math.pi * y / h) * math.exp(
                -(n * math.pi) ** 2 * nu * t / h ** 2)
        return out

    def u_frac(self, eta: float, tau: float) -> float:
        """Dimensionless start-up profile: u/V at y/h = eta after tau = νt/h²."""
        if tau <= 0:
            return 1.0 if eta >= 1 else 0.0
        out = eta
        for n in range(1, 81):
            out -= 2 * (-1) ** (n + 1) / (n * math.pi) * math.sin(n * math.pi * eta) * math.exp(-(n * math.pi) ** 2 * tau)
        return out


PLATE = Plate()


# ---------------------------------------------------------------------------
# Scene 08 — momentum diffusivity: water versus honey across a 1 cm gap
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Race:
    gap: float = 0.01   # m

    @property
    def water_time(self) -> float:
        return self.gap ** 2 / WATER.nu

    @property
    def honey_time(self) -> float:
        return self.gap ** 2 / HONEY.nu

    @property
    def ratio(self) -> float:
        return self.water_time / self.honey_time

    @property
    def gap_cm(self) -> float:
        return self.gap * 100


RACE = Race()


@dataclass(frozen=True)
class PowerLaw:
    """τ = K·γ̇ⁿ: shear-thinning n < 1, Newtonian n = 1, shear-thickening n > 1 (illustrative K = 1)."""

    thinning: float = 0.45
    thickening: float = 1.7

    @staticmethod
    def stress(rate, n: float):
        return np.power(np.asarray(rate, dtype=float), n)


POWER = PowerLaw()


# ---------------------------------------------------------------------------
# Scenes 01, 09, 10, 14, 15 — the process pipe (laminar, Hagen–Poiseuille)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Pipe:
    fluid: Fluid = LIQUID
    diameter: float = 0.10     # m
    length: float = 100.0      # m
    mean_speed: float = 0.5    # m/s
    cp: float = 2000.0         # J/(kg·K), illustrative for an oil-like liquid

    @property
    def radius(self) -> float:
        return self.diameter / 2

    @property
    def area(self) -> float:
        return math.pi * self.radius ** 2

    @property
    def flow_rate(self) -> float:
        return self.mean_speed * self.area

    @property
    def reynolds(self) -> float:
        return self.fluid.rho * self.mean_speed * self.diameter / self.fluid.mu

    @property
    def pressure_drop(self) -> float:
        """Hagen–Poiseuille, written with the mean speed: ΔP = 32 μ L U / D²."""
        return 32 * self.fluid.mu * self.length * self.mean_speed / self.diameter ** 2

    @property
    def pressure_drop_q(self) -> float:
        """The same law with the flow rate: ΔP = 128 μ L Q / (π D⁴)."""
        return 128 * self.fluid.mu * self.length * self.flow_rate / (math.pi * self.diameter ** 4)

    @property
    def kpa(self) -> float:
        return self.pressure_drop / 1000

    @property
    def gradient(self) -> float:
        """Pressure drop per metre (Pa/m)."""
        return self.pressure_drop / self.length

    @property
    def u_max(self) -> float:
        return self.pressure_drop * self.radius ** 2 / (4 * self.fluid.mu * self.length)

    def u(self, r):
        """u(r) = ΔP/(4μL) (R² − r²)."""
        r = np.asarray(r, dtype=float)
        return self.pressure_drop / (4 * self.fluid.mu * self.length) * (self.radius ** 2 - r ** 2)

    def shear(self, r):
        """Magnitude of the shear stress at radius r: τ = (ΔP/L) r / 2, straight from the force balance."""
        return self.gradient * np.asarray(r, dtype=float) / 2

    @property
    def wall_stress(self) -> float:
        """τ_w = ΔP D / (4 L)."""
        return self.pressure_drop * self.diameter / (4 * self.length)

    def dissipation(self, r):
        """Viscous heating per volume, μ (du/dr)² (W/m³): zero at the centre, largest at the wall."""
        dudr = -2 * self.pressure_drop / (4 * self.fluid.mu * self.length) * np.asarray(r, dtype=float)
        return self.fluid.mu * dudr ** 2

    @property
    def power(self) -> float:
        """Hydraulic power to overcome the pipe loss, Q ΔP (W)."""
        return self.flow_rate * self.pressure_drop

    @property
    def warming(self) -> float:
        """Temperature rise if all of that work stays in the liquid: ΔP / (ρ c_p)."""
        return self.pressure_drop / (self.fluid.rho * self.cp)

    @property
    def diffusion_time(self) -> float:
        return self.diameter ** 2 / self.fluid.nu

    @property
    def travel_time(self) -> float:
        return self.diameter / self.mean_speed

    @property
    def entrance_length(self) -> float:
        """Laminar development length ≈ 0.05 Re D (well under the pipe length)."""
        return 0.05 * self.reynolds * self.diameter

    def halved(self) -> "Pipe":
        """Same flow rate through half the diameter."""
        d = self.diameter / 2
        return Pipe(self.fluid, d, self.length, self.flow_rate / (math.pi * (d / 2) ** 2), self.cp)


PIPE = Pipe()
SMALL = PIPE.halved()


@dataclass(frozen=True)
class Mystery:
    """Scene 15: three visible factors multiply to 2⁴ = 16."""

    big: Pipe = PIPE
    small: Pipe = SMALL

    @property
    def speed_factor(self) -> float:
        return self.small.mean_speed / self.big.mean_speed

    @property
    def stress_factor(self) -> float:
        return self.small.wall_stress / self.big.wall_stress

    @property
    def gradient_factor(self) -> float:
        """The wall gradient's extra factor beyond the speed: the same speed drop across half the radius."""
        return self.stress_factor / self.speed_factor

    @property
    def geometry_factor(self) -> float:
        """ΔP = 4Lτ_w/D: (wall area / end area) doubles."""
        return (self.small.pressure_drop / self.small.wall_stress) / (self.big.pressure_drop / self.big.wall_stress)

    @property
    def ratio(self) -> float:
        return self.small.pressure_drop / self.big.pressure_drop

    @property
    def reynolds_factor(self) -> float:
        return self.small.reynolds / self.big.reynolds


MYSTERY = Mystery()


# ---------------------------------------------------------------------------
# Scenes 11–13 — flow regimes
# ---------------------------------------------------------------------------

LAMINAR_LIMIT = 2300
TURBULENT_LIMIT = 4000
REYNOLDS_YEAR = 1883


def regime(re: float) -> str:
    if re < LAMINAR_LIMIT:
        return "laminar"
    if re < TURBULENT_LIMIT:
        return "transitional"
    return "turbulent"


WATER_PIPE = Pipe(WATER, 0.10, 100.0, 1.0)


@dataclass(frozen=True)
class SeventhLaw:
    """Time-averaged turbulent profile u/u_max = (1 − r/R)^(1/n), n = 7 (schematic)."""

    n: int = 7

    def profile(self, s):
        s = np.clip(np.asarray(s, dtype=float), 0, 1)
        return (1 - s) ** (1 / self.n)

    @property
    def mean_over_max(self) -> float:
        n = self.n
        return 2 * n * n / ((n + 1) * (2 * n + 1))

    @property
    def percent(self) -> int:
        return int(round(100 * self.mean_over_max))


SEVENTH = SeventhLaw()
LAMINAR_MEAN_PERCENT = 50


@dataclass(frozen=True)
class DyeStreak:
    """Reynolds' dye thread as a picture (illustrative, seeded): a straight
    thread, a growing wave, then a cloud stirred by random eddies."""

    seed: int = SEED + 11
    eddies: int = 26

    def eddy_field(self):
        rng = np.random.default_rng(self.seed)
        cx = rng.uniform(0.0, 1.0, self.eddies)
        cy = rng.uniform(-0.8, 0.8, self.eddies)
        strength = rng.choice([-1, 1], self.eddies) * rng.uniform(0.6, 1.2, self.eddies)
        size = rng.uniform(0.06, 0.16, self.eddies)
        return cx, cy, strength, size


DYE = DyeStreak()


# ---------------------------------------------------------------------------
# Scene 16 — turbulent pipes: Darcy–Weisbach with Colebrook
# ---------------------------------------------------------------------------


def colebrook(re: float, rel_rough: float) -> float:
    """Darcy friction factor from the Colebrook–White equation (fixed-point iteration)."""
    if re < LAMINAR_LIMIT:
        return 64.0 / re
    f = 0.02
    for _ in range(80):
        f = (-2.0 * math.log10(rel_rough / 3.7 + 2.51 / (re * math.sqrt(f)))) ** -2
    return f


STEEL_ROUGHNESS = 0.045e-3   # m


@dataclass(frozen=True)
class Turbulent:
    big: Pipe = WATER_PIPE
    roughness: float = STEEL_ROUGHNESS

    @property
    def small(self) -> Pipe:
        return self.big.halved()

    def darcy(self, pipe: Pipe, f: float) -> float:
        return f * pipe.length / pipe.diameter * pipe.fluid.rho * pipe.mean_speed ** 2 / 2

    def factor(self, roughness: float) -> float:
        b, s = self.big, self.small
        fb = colebrook(b.reynolds, roughness / b.diameter)
        fs = colebrook(s.reynolds, roughness / s.diameter)
        return self.darcy(s, fs) / self.darcy(b, fb)

    @property
    def constant_f(self) -> float:
        return self.darcy(self.small, 0.02) / self.darcy(self.big, 0.02)

    @property
    def smooth(self) -> float:
        return self.factor(0.0)

    @property
    def steel(self) -> float:
        return self.factor(self.roughness)

    @property
    def smooth_round(self) -> int:
        return int(round(self.smooth))

    @property
    def steel_round(self) -> int:
        return int(round(self.steel))


TURB = Turbulent()


@dataclass(frozen=True)
class Power:
    pipe: Pipe = PIPE

    @property
    def before(self) -> float:
        return self.pipe.power

    @property
    def after(self) -> float:
        return self.pipe.halved().power

    @property
    def before_round(self) -> int:
        return int(round(self.before))

    @property
    def after_kw(self) -> float:
        return self.after / 1000


POWER_USE = Power()


# ---------------------------------------------------------------------------
# Scene 17 — one pattern: momentum, heat and mass diffuse alike
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Diffusivities:
    momentum: float = WATER.nu      # ν, m²/s
    heat: float = 1.43e-7           # α of water at 20 °C
    mass: float = 1.5e-9            # NaCl in water

    @property
    def prandtl(self) -> float:
        return self.momentum / self.heat

    @property
    def schmidt(self) -> float:
        return self.momentum / self.mass

    @property
    def prandtl_round(self) -> int:
        return int(round(self.prandtl))

    @staticmethod
    def profile(eta):
        """Spreading from a wall into a still medium: erfc(η), η = y / (2√(D t))."""
        return np.vectorize(math.erfc)(np.asarray(eta, dtype=float))


DIFF = Diffusivities()


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def _close(a: float, b: float, rel: float = 1e-9) -> bool:
    return abs(a - b) <= rel * max(abs(a), abs(b), 1e-300)


def verify() -> list[str]:
    failures: list[str] = []

    def check(ok: bool, message: str) -> None:
        if not ok:
            failures.append(message)

    # Fluids and temperature
    check(_close(water_mu(20), 1.002e-3, 2e-3), "Vogel water at 20 °C ≈ 1.002 mPa·s")
    check(_close(water_mu(80), 0.355e-3, 2e-2), "Vogel water at 80 °C ≈ 0.355 mPa·s")
    check(_close(air_mu(20), 1.81e-5, 1e-2) and _close(air_mu(100), 2.17e-5, 1e-2), "Sutherland air")
    check(0.3 < TEMPS.water_ratio < 0.37, "hot water is about a third as viscous")
    check(TEMPS.air_percent == 20, "hot air is about twenty percent more viscous")
    check(HONEY.mu / WATER.mu >= 2000, "honey is several thousand times more viscous than water")
    check(_close(LIQUID.mu / WATER.mu, 100), "the process liquid is a hundred times water")

    # Trains: momentum conserved, speeds converge
    sp = TRAINS.speeds()
    check(all(_close(f + s, TRAINS.v_fast + TRAINS.v_slow) for f, s in sp), "trains: total momentum conserved")
    check(all((a[0] - a[1]) > (b[0] - b[1]) > 0 for a, b in zip(sp, sp[1:])), "trains: speeds creep together")
    check(_close(TRAINS.average, 8.0), "trains: the average is 8 m/s")

    # Slope
    check(SLOPE.mean_speed(WATER) / SLOPE.mean_speed(HONEY) > 1000, "water runs far faster down the slope")

    # Gas toy model
    run = GAS.run()
    check(len(run["down"]) > 40 and len(run["up"]) > 40, "gas: enough crossings to average")
    check(float(np.mean(run["down"])) > float(np.mean(run["up"])) + 0.05,
          "gas: downward crossers carry more forward momentum")
    check(abs(len(run["down"]) - len(run["up"])) <= 0.05 * (len(run["down"]) + len(run["up"])),
          "gas: no net flow of molecules across the mid-line")

    # Plate
    P = PLATE
    check(_close(P.gradient, 200.0) and _close(P.stress, 20.0) and _close(P.force, 10.0), "plate: 200 /s, 20 Pa, 10 N")
    check(_close(P.gap_mm, 2.0), "plate gap 2 mm")
    check(abs(P.u(P.gap * 0.5, 50 * P.diffusion_time) - P.speed / 2) < 1e-9, "plate: settles to the straight line")
    check(P.u(P.gap * 0.2, 0.002 * P.diffusion_time) < 1e-4, "plate: the bottom layer starts at rest")
    check(P.u(P.gap * 0.95, 0.002 * P.diffusion_time) > 0.3 * P.speed, "plate: the top layer moves first")
    h = 1e-7
    g_num = (P.u(P.gap * 0.5 + h, 1e3) - P.u(P.gap * 0.5 - h, 1e3)) / (2 * h)
    check(_close(g_num, P.gradient, 1e-5), "plate: numerical gradient equals V/h")
    # momentum diffusion: profile at a given τ is the same at any scale
    check(abs(P.u_frac(0.5, 0.05) - P.u(P.gap / 2, 0.05 * P.diffusion_time) / P.speed) < 1e-12, "plate: scaling")

    # Race
    check(_close(RACE.water_time, 100.0) and _close(RACE.honey_time, 0.02) and _close(RACE.ratio, 5000.0),
          "race: 100 s, 0.02 s, 5000×")
    check(_close(HONEY.nu, 5e-3), "honey ν = 5e-3 m²/s")

    # Pipe
    Pp = PIPE
    check(_close(Pp.reynolds, 500.0), "pipe: Re = 500")
    check(_close(Pp.pressure_drop, 16000.0), "pipe: ΔP = 16 kPa")
    check(_close(Pp.pressure_drop_q, Pp.pressure_drop), "pipe: 128μLQ/(πD⁴) = 32μLU/D²")
    check(_close(Pp.u_max, 1.0) and _close(Pp.u_max, 2 * Pp.mean_speed), "pipe: u_max = 2 u_avg = 1 m/s")
    rr = np.linspace(0, Pp.radius, 20001)
    q_num = np.trapezoid(Pp.u(rr) * 2 * np.pi * rr, rr)
    check(_close(q_num, Pp.flow_rate, 1e-6), "pipe: the paraboloid carries Q (mean = half the peak)")
    check(abs(float(Pp.u(Pp.radius))) < 1e-12, "pipe: no slip at the wall")
    check(_close(Pp.wall_stress, 4.0), "pipe: wall stress 4 Pa")
    dudr = (float(Pp.u(Pp.radius)) - float(Pp.u(Pp.radius - 1e-7))) / 1e-7
    check(_close(Pp.fluid.mu * abs(dudr), Pp.wall_stress, 1e-4), "pipe: μ|du/dr| at the wall = τ_w")
    check(_close(float(Pp.shear(Pp.radius)), Pp.wall_stress), "pipe: τ(r) reaches τ_w at the wall")
    for r in (0.01, 0.02, 0.04):
        d = (float(Pp.u(r + 1e-8)) - float(Pp.u(r - 1e-8))) / 2e-8
        check(_close(Pp.fluid.mu * abs(d), float(Pp.shear(r)), 1e-5), f"pipe: Newton's law holds at r = {r}")
    # force balance on the whole plug
    check(_close(Pp.pressure_drop * Pp.area, Pp.wall_stress * 2 * math.pi * Pp.radius * Pp.length),
          "pipe: ΔP πR² = τ_w 2πRL")
    # energy: total viscous heating equals Q ΔP
    heat = np.trapezoid(Pp.dissipation(rr) * 2 * np.pi * rr, rr) * Pp.length
    check(_close(heat, Pp.power, 1e-6), "pipe: viscous heating equals Q ΔP")
    check(_close(Pp.warming, 0.008), "pipe: warming 0.008 K")
    check(Pp.entrance_length < 0.05 * Pp.length and SMALL.entrance_length < 0.05 * SMALL.length,
          "pipe: entrance length is small: fully developed is fair")
    check(_close(Pp.diffusion_time, 100.0) and _close(Pp.travel_time, 0.2), "pipe: 100 s vs 0.2 s")
    check(_close(Pp.diffusion_time / Pp.travel_time, Pp.reynolds), "pipe: Re is the ratio of the clocks")

    # Mystery
    M = MYSTERY
    check(_close(SMALL.flow_rate, PIPE.flow_rate), "halved pipe: same flow rate")
    check(_close(M.speed_factor, 4) and _close(M.gradient_factor, 2) and _close(M.geometry_factor, 2),
          "mystery: 4 × 2 × 2")
    check(_close(M.ratio, 16) and _close(M.speed_factor * M.gradient_factor * M.geometry_factor, M.ratio),
          "mystery: 16")
    check(_close(SMALL.pressure_drop, 256000.0), "halved pipe: 256 kPa")
    check(_close(M.reynolds_factor, 2) and _close(SMALL.reynolds, 1000) and regime(SMALL.reynolds) == "laminar",
          "halved pipe: Re 1000, still laminar")
    check(_close(SMALL.mean_speed, 2.0), "halved pipe: 2 m/s")

    # Regimes
    W = WATER_PIPE
    check(_close(W.reynolds, 1e5) and regime(W.reynolds) == "turbulent", "water pipe: Re 100 000")
    check(_close(W.diffusion_time, 1e4) and _close(W.travel_time, 0.1), "water pipe: 10 000 s vs 0.1 s")
    check(2.5 < W.diffusion_time / 3600 < 3.0, "ten thousand seconds is nearly three hours")
    check(regime(PIPE.reynolds) == "laminar", "process pipe laminar")
    s = np.linspace(0, 1, 200001)
    mean7 = np.trapezoid(SEVENTH.profile(s) * 2 * s, s)
    check(_close(mean7, SEVENTH.mean_over_max, 1e-4), "1/7 law: mean/max = 98/120")
    check(SEVENTH.percent == 82, "turbulent mean ≈ 82 % of the peak")

    # Turbulent pipes
    T = TURB
    check(_close(T.constant_f, 32), "Darcy with constant f: 32×")
    check(T.smooth_round == 28 and T.steel_round == 33, "Colebrook: smooth ≈ 28×, steel ≈ 33×")
    check(T.smooth < 32 < T.steel, "the 32× estimate is conditional, not universal")
    lam = Pipe(WATER, 0.1, 1.0, 0.01)
    check(_close(T.darcy(lam, colebrook(lam.reynolds, 0)), lam.pressure_drop), "laminar f = 64/Re matches Poiseuille")
    check(_close(colebrook(1e5, 0), 0.018, 0.01), "Colebrook smooth at 1e5 ≈ 0.018 (Moody chart)")

    # Power
    check(POWER_USE.before_round == 63 and _close(POWER_USE.after_kw, 1.0, 0.01), "power: 63 W → about 1 kW")
    check(_close(POWER_USE.after / POWER_USE.before, 16), "power grows by the same 16×")

    # Diffusivities
    check(DIFF.prandtl_round == 7, "water: momentum ≈ 7× faster than heat")
    check(100 < DIFF.schmidt < 1000, "water: momentum hundreds of times faster than dissolved salt")
    return failures


def main() -> int:
    failures = verify()
    for f in failures:
        print("FAIL:", f)
    print(f"momentum_models: {'OK' if not failures else f'{len(failures)} FAILED'}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
