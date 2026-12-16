"""The physics model behind *Heat Transfer — How Heat Really Moves*.

Nothing here imports Manim. Every number the lesson shows or says is a field
or a property of one small frozen dataclass below, and ``verify()`` checks the
textbook results (Fourier's law, Newton's law of cooling, the Blasius–Pohlhausen
boundary layers, resistances in series, the log-mean temperature difference)
against independent numerical recomputations.

    python -m utils.heat_models

Units are SI throughout: metres, seconds, kelvin, watts.

Sources for the property data (rounded, room temperature unless stated)
----------------------------------------------------------------------
* Incropera, DeWitt, Bergman & Lavine, *Fundamentals of Heat and Mass
  Transfer*, 7th ed.: Table A.1 (copper 401, aluminium 237, AISI 304 stainless
  k = 14.9 W/(m·K), ρ = 7900 kg/m³, c_p = 477 J/(kg·K)); Table A.3 (glass 1.4,
  softwood ≈ 0.12–0.16); Table A.4 (air at 300 K: k = 0.0263, Pr = 0.707);
  Table A.6 (water at 300 K: k = 0.613, Pr = 5.83; at 20 °C Pr ≈ 7.0);
  Table A.7 (liquid sodium, Pr ≈ 0.01); Table 1.1 (typical h ranges).
* The heat-exchanger example (h = 1000 W/(m²·K) on each side, a 1 mm stainless
  wall with k = 15 W/(m·K), a 1 mm deposit with k = 0.2 W/(m·K)) is the brief's
  **illustrative** case, not plant data. Organic and hydrocarbon deposits
  conduct roughly 0.1–0.5 W/(m·K) (Müller-Steinhagen, *Heat Exchanger Fouling*).
* The process oil reuses Episode 1's illustrative "process liquid" (μ = 0.1
  Pa·s, ρ = 1000 kg/m³, c_p = 2000 J/(kg·K)), with k = 0.125 W/(m·K).
* Dittus–Boelter (h ∝ U^0.8) and Blasius (f ∝ Re^−0.25, so ΔP ∝ U^1.75) are the
  standard smooth-tube turbulent correlations; the lesson uses only their
  exponents, for the trend of doubling the velocity.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

SEED = 20261216
ROOM = 20.0      # °C


def erfc(x):
    return np.vectorize(math.erfc)(np.asarray(x, dtype=float))


# ---------------------------------------------------------------------------
# Materials and fluids
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Material:
    name: str
    k: float            # W/(m·K)
    rho: float = 1.0    # kg/m³
    cp: float = 1.0     # J/(kg·K)
    mu: float = 0.0     # Pa·s (fluids only)
    note: str = ""

    @property
    def alpha(self) -> float:
        """Thermal diffusivity k/(ρ c_p), m²/s: how fast a temperature change spreads."""
        return self.k / (self.rho * self.cp)

    @property
    def nu(self) -> float:
        """Momentum diffusivity μ/ρ, m²/s (Episode 1)."""
        return self.mu / self.rho

    @property
    def prandtl(self) -> float:
        return self.mu * self.cp / self.k


STEEL = Material("stainless steel", 15.0, 7900.0, 477.0, note="AISI 304, Incropera A.1 (k rounded from 14.9)")
WOOD = Material("wood", 0.15, 600.0, 2500.0, note="typical softwood, illustrative")
COPPER = Material("copper", 400.0, 8930.0, 385.0, note="Incropera A.1 (401)")
ALUMINIUM = Material("aluminium", 237.0, 2700.0, 900.0)
GLASS = Material("glass", 1.4)
DEPOSIT = Material("deposit", 0.2, note="the brief's illustrative organic fouling layer")
WATER = Material("water", 0.6, 1000.0, 4180.0, 1.0e-3, note="20 °C, rounded")
AIR = Material("air", 0.026, 1.2, 1005.0, 1.81e-5, note="20 °C, rounded")
OIL = Material("process oil", 0.125, 1000.0, 2000.0, 0.1, note="Episode 1's process liquid, illustrative")
SODIUM_PR = 0.01   # liquid sodium (Incropera A.7), quoted only as an order of magnitude

# The conductivity ladder of scene 07, best conductor first.
LADDER = (COPPER, ALUMINIUM, STEEL, GLASS, WATER, DEPOSIT, WOOD, AIR)


# ---------------------------------------------------------------------------
# Scene 03 — a cup of tea and a bath: temperature is not stored energy
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class TeaBath:
    cup_mass: float = 0.25      # kg
    cup_temp: float = 80.0      # °C
    bath_mass: float = 150.0    # kg
    bath_temp: float = 40.0     # °C
    cp: float = WATER.cp

    def stored(self, mass: float, temp: float) -> float:
        """Thermal energy above room temperature, J (illustrative bookkeeping)."""
        return mass * self.cp * (temp - ROOM)

    @property
    def cup_energy(self) -> float:
        return self.stored(self.cup_mass, self.cup_temp)

    @property
    def bath_energy(self) -> float:
        return self.stored(self.bath_mass, self.bath_temp)

    @property
    def ratio(self) -> float:
        return self.bath_energy / self.cup_energy

    @property
    def final(self) -> float:
        """Common temperature once the cup sits in the bath (no losses), °C."""
        return (self.cup_mass * self.cup_temp + self.bath_mass * self.bath_temp) / (self.cup_mass + self.bath_mass)

    @property
    def flows_from(self) -> str:
        """Heat flows from the higher temperature, whatever the stored energy."""
        return "cup" if self.cup_temp > self.bath_temp else "bath"


TEA = TeaBath()


# ---------------------------------------------------------------------------
# Scene 04 — a seeded toy gas between a hot and a cold wall
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class HotGas:
    """A 2D toy gas in a box of width 2 and height 1 (screen-free units).

    The left wall re-emits molecules with a "hot" speed, the right wall with a
    "cold" one; occasional collisions relax each molecule's speed toward its
    neighbours' (the local temperature, linear across the box) and redirect it.
    Crossings of the mid-line x = 1 are logged with the kinetic energy carried.
    Rightward travellers carry more energy than leftward ones, so energy flows
    from hot to cold with no net flow of molecules. Illustrative, not to scale."""

    n: int = 64
    steps: int = 1100
    dt: float = 0.02
    width: float = 2.0
    hot: float = 1.0        # speed scale at the hot wall
    cold: float = 0.45      # speed scale at the cold wall
    relax: float = 0.4      # collision time
    seed: int = SEED + 4

    def local_speed(self, x):
        f = np.clip(np.asarray(x, dtype=float) / self.width, 0, 1)
        return np.sqrt(self.hot ** 2 * (1 - f) + self.cold ** 2 * f)

    def run(self) -> dict[str, np.ndarray]:
        rng = np.random.default_rng(self.seed)
        x = rng.uniform(0.05, self.width - 0.05, self.n)
        y = rng.uniform(0.05, 0.95, self.n)
        ang = rng.uniform(0, 2 * np.pi, self.n)
        speed = self.local_speed(x) * rng.uniform(0.7, 1.3, self.n)
        xs, ys, es = [x.copy()], [y.copy()], [speed ** 2]
        right, left = [], []
        for _ in range(self.steps):
            x_old = x.copy()
            x = x + speed * np.cos(ang) * self.dt
            y = y + speed * np.sin(ang) * self.dt
            # top and bottom: specular reflection (exact fold-back)
            low, high = y < 0.02, y > 0.98
            y = np.where(low, 0.04 - y, np.where(high, 1.96 - y, y))
            ang = np.where(low | high, -ang, ang)
            # side walls: re-emit at the wall's own temperature
            at_hot, at_cold = x < 0.02, x > self.width - 0.02
            x = np.where(at_hot, 0.04 - x, np.where(at_cold, 2 * (self.width - 0.02) - x, x))
            ang = np.where(at_hot | at_cold, np.pi - ang, ang)
            speed = np.where(at_hot, self.hot * rng.uniform(0.8, 1.2, self.n), speed)
            speed = np.where(at_cold, self.cold * rng.uniform(0.8, 1.2, self.n), speed)
            # collisions: share energy with the neighbourhood and change direction
            hit = rng.random(self.n) < self.dt / self.relax
            target = self.local_speed(x)
            speed = np.where(hit, 0.5 * speed + 0.5 * target, speed)
            ang = np.where(hit, rng.uniform(0, 2 * np.pi, self.n), ang)
            mid = self.width / 2
            went_right = (x_old < mid) & (x >= mid)
            went_left = (x_old >= mid) & (x < mid)
            right.extend((speed[went_right] ** 2).tolist())
            left.extend((speed[went_left] ** 2).tolist())
            xs.append(x.copy())
            ys.append(y.copy())
            es.append(speed ** 2)
        return {"x": np.array(xs), "y": np.array(ys), "e": np.array(es),
                "right": np.array(right), "left": np.array(left)}


GAS = HotGas()


# ---------------------------------------------------------------------------
# Scenes 04 and 06 — a heated lattice and two spoons (transient conduction)
# ---------------------------------------------------------------------------


def spread(x, t, alpha: float):
    """Temperature fraction θ in a long rod whose end is suddenly held hot:
    θ = erfc(x / 2√(α t)). Side losses to the air are ignored (idealised)."""
    x = np.asarray(x, dtype=float)
    if t <= 0:
        return np.where(x <= 0, 1.0, 0.0)
    return erfc(x / (2 * math.sqrt(alpha * t)))


@dataclass(frozen=True)
class Spoons:
    tea: float = 80.0         # °C, the tea holds the bowl end hot
    room: float = ROOM
    handle: float = 0.05      # m from the tea to the fingers
    minutes: float = 10.0     # real time compressed into the race

    def temp(self, material: Material, x, t: float):
        return self.room + (self.tea - self.room) * spread(x, t, material.alpha)

    @property
    def seconds(self) -> float:
        return self.minutes * 60

    def handle_temp(self, material: Material) -> float:
        return float(self.temp(material, self.handle, self.seconds))

    @property
    def alpha_ratio(self) -> float:
        return STEEL.alpha / WOOD.alpha

    @property
    def k_ratio(self) -> float:
        return STEEL.k / WOOD.k


SPOONS = Spoons()


# ---------------------------------------------------------------------------
# Scene 07 — Fourier's law across a thin wall
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Slab:
    thickness: float = 0.001   # m
    delta_t: float = 2.0       # K across it

    @property
    def gradient(self) -> float:
        """dT/dy across the slab, K/m (temperature falls in +y)."""
        return -self.delta_t / self.thickness

    def flux(self, material: Material) -> float:
        """q'' = −k dT/dy, W/m²."""
        return -material.k * self.gradient

    @property
    def steel_kw(self) -> float:
        return self.flux(STEEL) / 1000

    @property
    def wood_w(self) -> float:
        return self.flux(WOOD)


SLAB = Slab()


# ---------------------------------------------------------------------------
# Scenes 08 and 11 — spreading from a wall: heat and momentum race
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SpreadRace:
    """A wall suddenly heated (or set sliding) at t = 0; both disturbances spread
    as erfc(y / 2√(D t)). The 99 % depth is 2·erfc⁻¹(0.01)·√(D t)."""

    eta99: float = 1.8213863677184496    # erfc(1.8214) = 0.01

    def depth(self, diffusivity: float, t: float) -> float:
        return 2 * self.eta99 * math.sqrt(diffusivity * t)

    def depth_ratio(self, d1: float, d2: float) -> float:
        return math.sqrt(d1 / d2)

    @property
    def water(self) -> float:
        """How much deeper momentum reaches than heat in water: √Pr."""
        return self.depth_ratio(WATER.nu, WATER.alpha)

    @property
    def air(self) -> float:
        return self.depth_ratio(AIR.nu, AIR.alpha)


RACE = SpreadRace()


def bucket_chain(n: int, rate: float, t: float) -> np.ndarray:
    """Scene 08's analogy: n buckets in a row joined by pipes, the first fed from a
    full tank (level 1), the last closed. dL/dt = rate·(L₋ − 2L + L₊): a discrete heat
    equation. 'rate' is pipe conductance over bucket size, the analogue of α.
    Solved exactly with the eigenvectors of the chain matrix."""
    a = np.zeros((n, n))
    for i in range(n):
        a[i, i] = -2.0 if i < n - 1 else -1.0
        if i > 0:
            a[i, i - 1] = 1.0
        if i < n - 1:
            a[i, i + 1] = 1.0
    b = np.zeros(n)
    b[0] = 1.0                       # the tank feeds bucket 0
    steady = np.linalg.solve(a, -b)  # = all ones
    w, v = np.linalg.eigh(a)
    c = np.linalg.solve(v, -steady)
    return steady + v @ (c * np.exp(w * rate * t))


# ---------------------------------------------------------------------------
# Scenes 09–10 — blowing on coffee: Newton's law of cooling and the film model
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Coffee:
    surface: float = 80.0       # °C
    air: float = ROOM           # °C
    h_still: float = 10.0       # W/(m²·K), free convection (illustrative)
    h_blow: float = 40.0        # W/(m²·K), gentle forced convection (illustrative)

    @property
    def delta_t(self) -> float:
        return self.surface - self.air

    def flux(self, h: float) -> float:
        return h * self.delta_t

    @property
    def still(self) -> float:
        return self.flux(self.h_still)

    @property
    def blow(self) -> float:
        return self.flux(self.h_blow)

    @property
    def ratio(self) -> float:
        return self.blow / self.still

    def film(self, h: float) -> float:
        """Film model: the still layer of air whose conduction would carry the same flux, m."""
        return AIR.k / h

    @property
    def film_still_mm(self) -> float:
        return self.film(self.h_still) * 1000

    @property
    def film_blow_mm(self) -> float:
        return self.film(self.h_blow) * 1000


COFFEE = Coffee()

# Typical convection coefficients, W/(m²·K) (Incropera Table 1.1).
H_RANGES = (
    ("still air", 2, 25),
    ("moving air", 25, 250),
    ("moving water", 100, 20000),
    ("boiling, condensing", 2500, 100000),
)


# ---------------------------------------------------------------------------
# Scenes 11–12 — the flat-plate boundary layers (Blasius–Pohlhausen, computed)
# ---------------------------------------------------------------------------


class Blasius:
    """Laminar flat-plate similarity solution, η = y √(U / ν x).

    f''' + ½ f f'' = 0 with f(0) = f'(0) = 0, f'(∞) = 1 (u/U = f');
    θ'' + ½ Pr f θ' = 0 with θ(0) = 1, θ(∞) = 0 (θ = (T − T∞)/(T_s − T∞)),
    solved here by RK4 shooting and quadrature."""

    def __init__(self, eta_max: float = 12.0, n: int = 2401) -> None:
        self.eta = np.linspace(0, eta_max, n)
        self._tables: dict[float, tuple[np.ndarray, np.ndarray]] = {}
        self.fpp0 = self._shoot()
        self.f, self.fp, self.fpp = self._integrate(self.fpp0)

    def _integrate(self, fpp0: float):
        h = self.eta[1] - self.eta[0]
        y = np.array([0.0, 0.0, fpp0])
        out = np.zeros((len(self.eta), 3))
        out[0] = y

        def rhs(v):
            return np.array([v[1], v[2], -0.5 * v[0] * v[2]])

        for i in range(1, len(self.eta)):
            k1 = rhs(y)
            k2 = rhs(y + h / 2 * k1)
            k3 = rhs(y + h / 2 * k2)
            k4 = rhs(y + h * k3)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            out[i] = y
        return out[:, 0], out[:, 1], out[:, 2]

    def _shoot(self) -> float:
        lo, hi = 0.3, 0.36
        for _ in range(34):
            mid = 0.5 * (lo + hi)
            if self._integrate(mid)[1][-1] > 1:
                hi = mid
            else:
                lo = mid
        return 0.5 * (lo + hi)

    def f_ext(self, eta):
        """f(η), continued beyond the grid by its straight asymptote f = η − β."""
        eta = np.asarray(eta, dtype=float)
        beta = self.eta[-1] - self.f[-1]
        return np.where(eta <= self.eta[-1], np.interp(eta, self.eta, self.f), eta - beta)

    def u(self, eta):
        """u/U at similarity height η."""
        eta = np.asarray(eta, dtype=float)
        return np.where(eta <= self.eta[-1], np.interp(eta, self.eta, self.fp), 1.0)

    @property
    def eta99(self) -> float:
        return float(np.interp(0.99, self.fp, self.eta))

    def theta_table(self, pr: float, n: int = 40001) -> tuple[np.ndarray, np.ndarray]:
        if pr not in self._tables:
            self._tables[pr] = self._theta_table(pr, n)
        return self._tables[pr]

    def _theta_table(self, pr: float, n: int) -> tuple[np.ndarray, np.ndarray]:
        span = max(12.0, 14.0 / math.sqrt(pr) if pr < 1 else 12.0 / pr ** (1 / 3) + 2)
        eta = np.linspace(0, span, n)
        f = self.f_ext(eta)
        # g = exp(−½ Pr ∫f), by the trapezoid rule
        integral = np.concatenate(([0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(eta))))
        g = np.exp(-0.5 * pr * integral)
        cum = np.concatenate(([0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(eta))))
        return eta, 1.0 - cum / cum[-1]

    def theta(self, pr: float, eta):
        table = self.theta_table(pr)
        return np.interp(np.asarray(eta, dtype=float), table[0], table[1], right=0.0)

    def eta_t99(self, pr: float) -> float:
        e, th = self.theta_table(pr)
        return float(np.interp(0.01, th[::-1], e[::-1]))

    def thickness_ratio(self, pr: float) -> float:
        """δ_t / δ: thermal layer over velocity layer at the same place."""
        return self.eta_t99(pr) / self.eta99


BLASIUS = Blasius()

# Prandtl numbers shown one at a time in scene 12.
PRANDTL = (
    ("liquid sodium", SODIUM_PR),
    ("air", AIR.prandtl),
    ("water", WATER.prandtl),
    ("process oil", OIL.prandtl),
)


# ---------------------------------------------------------------------------
# Scene 13 — the Nusselt number and the speed trade
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Nusselt:
    h: float = 1000.0          # W/(m²·K), the exchanger's water side
    diameter: float = 0.024    # m, tube bore
    fluid: Material = WATER

    @property
    def nu(self) -> float:
        return self.h * self.diameter / self.fluid.k

    @property
    def film_mm(self) -> float:
        return self.fluid.k / self.h * 1000


NUSSELT = Nusselt()


@dataclass(frozen=True)
class SpeedTrade:
    """Double the velocity in turbulent smooth-tube flow (exponents only)."""
    factor: float = 2.0
    h_exp: float = 0.8          # Dittus–Boelter
    dp_exp: float = 1.75        # Darcy with Blasius f ∝ Re^−¼

    @property
    def h_gain(self) -> float:
        return self.factor ** self.h_exp

    @property
    def dp_gain(self) -> float:
        return self.factor ** self.dp_exp

    @property
    def power_gain(self) -> float:
        """Pumping power Q·ΔP: Q doubles too."""
        return self.factor ** (self.dp_exp + 1)


TRADE = SpeedTrade()


# ---------------------------------------------------------------------------
# Scenes 14–17 — resistances in series and the one-millimetre deposit
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Layer:
    name: str
    resistance: float          # m²·K/W, per unit area

    @property
    def milli(self) -> float:
        """The same resistance in m²·K/kW (the lesson's display unit)."""
        return self.resistance * 1000


@dataclass(frozen=True)
class Wall:
    """A thin plane wall between two fluids (equal areas on both sides)."""
    h_hot: float = 1000.0
    h_cold: float = 1000.0
    wall: float = 0.001
    k_wall: float = STEEL.k
    deposit: float = 0.0
    k_deposit: float = DEPOSIT.k
    hot: float = 80.0          # °C, hot fluid (scene 15 staircase)
    cold: float = 20.0         # °C, cold fluid

    @property
    def layers(self) -> tuple[Layer, ...]:
        out = [Layer("hot film", 1 / self.h_hot)]
        if self.deposit:
            out.append(Layer("deposit", self.deposit / self.k_deposit))
        out.append(Layer("steel wall", self.wall / self.k_wall))
        out.append(Layer("cold film", 1 / self.h_cold))
        return tuple(out)

    def r(self, name: str) -> float:
        return {layer.name: layer.resistance for layer in self.layers}.get(name, 0.0)

    @property
    def total(self) -> float:
        return sum(layer.resistance for layer in self.layers)

    @property
    def u(self) -> float:
        """Overall coefficient: 1/U = Σ R, W/(m²·K)."""
        return 1 / self.total

    @property
    def flux(self) -> float:
        return self.u * (self.hot - self.cold)

    def drops(self) -> list[tuple[str, float]]:
        """Temperature drop across each layer: q'' R (they add to T_hot − T_cold)."""
        return [(layer.name, self.flux * layer.resistance) for layer in self.layers]

    def staircase(self) -> list[float]:
        """Temperatures at each interface, from the hot fluid to the cold fluid."""
        temps = [self.hot]
        for _, drop in self.drops():
            temps.append(temps[-1] - drop)
        return temps

    def share(self, name: str) -> float:
        return self.r(name) / self.total

    def with_(self, **changes) -> "Wall":
        fields = {k: getattr(self, k) for k in self.__dataclass_fields__}
        fields.update(changes)
        return Wall(**fields)


CLEAN = Wall()
FOULED = CLEAN.with_(deposit=0.001)


@dataclass(frozen=True)
class Mystery:
    clean: Wall = CLEAN
    fouled: Wall = FOULED

    @property
    def u_clean(self) -> int:
        return int(round(self.clean.u))

    @property
    def u_fouled(self) -> int:
        return int(round(self.fouled.u))

    @property
    def loss(self) -> float:
        return 1 - self.fouled.u / self.clean.u

    @property
    def loss_percent(self) -> int:
        return int(round(100 * self.loss))

    @property
    def deposit_vs_steel(self) -> float:
        """Same thickness, k ratio: the deposit's resistance over the wall's."""
        return self.fouled.r("deposit") / self.fouled.r("steel wall")

    @property
    def deposit_vs_rest(self) -> float:
        return self.fouled.r("deposit") / self.clean.total

    @property
    def area_factor(self) -> float:
        """Area needed for the same duty at the same temperatures."""
        return self.clean.u / self.fouled.u


MYSTERY = Mystery()

# Scene 17 challenge: three fixes for the fouled exchanger.
FIXES = (
    ("copper wall", FOULED.with_(k_wall=COPPER.k)),
    ("double the cold-side h", FOULED.with_(h_cold=2 * FOULED.h_cold)),
    ("clean the deposit", CLEAN),
)


# ---------------------------------------------------------------------------
# Scene 18 — the counterflow exchanger and the log-mean temperature difference
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Exchanger:
    hot_in: float = 100.0
    hot_out: float = 45.0
    cold_in: float = 20.0
    cold_out: float = 40.0
    area: float = 50.0          # m²
    f: float = 1.0              # pure counterflow

    @property
    def dt_hot_end(self) -> float:
        return self.hot_in - self.cold_out

    @property
    def dt_cold_end(self) -> float:
        return self.hot_out - self.cold_in

    @property
    def lmtd(self) -> float:
        a, b = self.dt_hot_end, self.dt_cold_end
        return (a - b) / math.log(a / b)

    @property
    def arithmetic(self) -> float:
        return 0.5 * (self.dt_hot_end + self.dt_cold_end)

    def gap(self, x):
        """Local temperature gap along the exchanger (x from the hot end, 0..1): exponential."""
        x = np.asarray(x, dtype=float)
        return self.dt_hot_end * (self.dt_cold_end / self.dt_hot_end) ** x

    def hot(self, x):
        drop, rise = self.hot_in - self.hot_out, self.cold_out - self.cold_in
        return self.hot_in - (self.dt_hot_end - self.gap(x)) * drop / (drop - rise)

    def cold(self, x):
        return self.hot(x) - self.gap(x)

    def duty(self, u: float) -> float:
        """Q = U A F ΔT_lm, W."""
        return u * self.area * self.f * self.lmtd

    @property
    def duty_clean_kw(self) -> float:
        return self.duty(CLEAN.u) / 1000


EXCHANGER = Exchanger()


# ---------------------------------------------------------------------------
# Scene 20 — one pattern, three transports
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Diffusivities:
    momentum: float = WATER.nu          # ν
    heat: float = WATER.alpha           # α
    mass: float = 1.5e-9                # NaCl in water, D_AB (Cussler)

    @property
    def prandtl(self) -> float:
        return self.momentum / self.heat

    @property
    def schmidt(self) -> float:
        return self.momentum / self.mass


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

    # Properties
    check(6.8 < WATER.prandtl < 7.2, "water Pr ≈ 7")
    check(0.68 < AIR.prandtl < 0.72, "air Pr ≈ 0.7")
    check(_close(OIL.prandtl, 1600), "process oil Pr = 1600")
    check(_close(STEEL.alpha, 3.98e-6, 2e-3), "steel α ≈ 4e-6 m²/s")
    check(_close(WOOD.alpha, 1.0e-7), "wood α = 1e-7 m²/s")
    check(_close(WATER.nu, 1e-6), "water ν = 1e-6 m²/s (Episode 1)")
    check(all(a.k > b.k for a, b in zip(LADDER, LADDER[1:])), "the ladder is sorted by conductivity")

    # Tea and bath
    check(_close(TEA.ratio, 200), "the bath stores 200× the cup's energy above room temperature")
    check(TEA.flows_from == "cup", "heat flows from the hotter cup")
    check(TEA.bath_temp < TEA.final < TEA.bath_temp + 0.1, "the bath barely warms; the cup cools to about 40 °C")

    # Toy gas
    run = GAS.run()
    check(len(run["right"]) > 60 and len(run["left"]) > 60, "gas: enough crossings")
    check(float(np.mean(run["right"])) > 1.15 * float(np.mean(run["left"])), "gas: rightward crossers carry more energy")
    mid = GAS.width / 2
    gained = int(np.sum(run["x"][-1] >= mid) - np.sum(run["x"][0] >= mid))
    check(len(run["right"]) - len(run["left"]) == gained, "gas: crossings balance the molecules in each half")
    check(abs(len(run["right"]) - len(run["left"])) <= 0.06 * (len(run["right"]) + len(run["left"])),
          "gas: no net flow of molecules")
    check(bool(np.all((run["x"] >= 0) & (run["x"] <= GAS.width) & (run["y"] >= 0) & (run["y"] <= 1))),
          "gas: every molecule stays in the box")

    # Spoons
    check(_close(SPOONS.k_ratio, 100), "steel conducts 100× better than wood")
    check(39 < SPOONS.alpha_ratio < 41, "steel spreads temperature about forty times faster")
    check(SPOONS.handle_temp(STEEL) > 40 and SPOONS.handle_temp(WOOD) < ROOM + 0.1,
          "after ten minutes the steel handle is warm and the wood handle is cold")
    xs = np.linspace(0, 0.1, 50)
    check(bool(np.all(np.diff(SPOONS.temp(STEEL, xs, 300)) <= 1e-12)), "spoon temperature falls along the handle")
    t1, x1, a = 200.0, 0.01, STEEL.alpha
    lhs = (spread(x1, t1 + 1e-2, a) - spread(x1, t1 - 1e-2, a)) / 2e-2
    rhs = a * (spread(x1 + 1e-5, t1, a) - 2 * spread(x1, t1, a) + spread(x1 - 1e-5, t1, a)) / 1e-10
    check(_close(float(lhs), float(rhs), 1e-3), "erfc solves the heat equation")

    # Bucket analogy
    check(np.allclose(bucket_chain(6, 1.0, 0.0), 0) and np.allclose(bucket_chain(6, 1.0, 400.0), 1, atol=1e-6),
          "buckets start empty and end full")
    lv = bucket_chain(6, 1.0, 3.0)
    check(bool(np.all(np.diff(lv) < 0)), "buckets nearer the tank fill first")
    check(bool(np.all(bucket_chain(6, 4.0, 3.0) > lv)), "small buckets (higher rate) fill faster")

    # Fourier
    check(_close(SLAB.flux(STEEL), 30000) and _close(SLAB.flux(WOOD), 300), "slab: 30 kW/m² vs 300 W/m²")
    check(SLAB.gradient < 0 < SLAB.flux(STEEL), "Fourier sign: falling T, positive flux")

    # Spread race
    check(_close(float(erfc(RACE.eta99)), 0.01, 1e-6), "erfc⁻¹(0.01)")
    check(2.6 < RACE.water < 2.7 and 0.8 < RACE.air < 0.9, "momentum reaches √Pr deeper: 2.6 in water, 0.84 in air")

    # Coffee
    check(_close(COFFEE.still, 600) and _close(COFFEE.blow, 2400) and _close(COFFEE.ratio, 4), "coffee 600 → 2400")
    check(_close(COFFEE.film_still_mm, 2.6) and _close(COFFEE.film_blow_mm, 0.65), "film 2.6 mm → 0.65 mm")
    check(H_RANGES[0][2] <= H_RANGES[1][2] <= H_RANGES[2][2] <= H_RANGES[3][2], "h ranges increase")

    # Blasius–Pohlhausen
    B = BLASIUS
    check(_close(B.fpp0, 0.33206, 1e-4), "Blasius f''(0) = 0.332")
    check(_close(B.eta99, 4.91, 2e-3), "Blasius δ99 at η ≈ 4.91")
    check(_close(B.thickness_ratio(1.0), 1.0, 2e-3), "Pr = 1: identical layers")
    for pr in (0.7, 7.0, 1600.0):
        check(abs(B.thickness_ratio(pr) / pr ** (-1 / 3) - 1) < 0.15, f"δt/δ ≈ Pr^(-1/3) at Pr = {pr}")
    check(B.thickness_ratio(SODIUM_PR) > 5, "liquid sodium: a thermal layer many times thicker")
    nu_x = -float(np.gradient(B.theta_table(0.7)[1], B.theta_table(0.7)[0])[0])
    check(_close(nu_x, 0.332 * 0.7 ** (1 / 3), 0.03), "Pohlhausen wall gradient ≈ 0.332 Pr^(1/3)")
    order = [B.thickness_ratio(pr) for _, pr in PRANDTL]
    check(all(a > b for a, b in zip(order, order[1:])), "higher Pr, thinner thermal layer")

    # Nusselt and speed trade
    check(_close(NUSSELT.nu, 40) and _close(NUSSELT.film_mm, 0.6), "Nu = 40, film 0.6 mm")
    check(_close(TRADE.h_gain, 1.741, 1e-3) and _close(TRADE.dp_gain, 3.364, 1e-3) and _close(TRADE.power_gain, 6.727, 1e-3),
          "doubling speed: h ×1.74, ΔP ×3.36, power ×6.73")

    # Resistances
    C, F, M = CLEAN, FOULED, MYSTERY
    check(M.u_clean == 484 and M.u_fouled == 142 and M.loss_percent == 71, "the brief's 484 → 142, 71 %")
    check(_close(M.deposit_vs_steel, 75), "same thickness, 75× the steel's resistance")
    check(F.r("deposit") > C.total, "the deposit outweighs the wall and both films")
    check(_close(sum(d for _, d in C.drops()), C.hot - C.cold) and _close(sum(d for _, d in F.drops()), F.hot - F.cold),
          "temperature drops add to the overall difference")
    check(_close(F.share("deposit"), M.loss), "the deposit's share of the drop equals the fractional loss")
    check(all(a > b for a, b in zip(F.staircase(), F.staircase()[1:])), "temperature falls through every layer")
    fixes = {name: wall.u for name, wall in FIXES}
    check(round(fixes["copper wall"]) == 143 and round(fixes["double the cold-side h"]) == 152,
          "fixes: copper 143, double h 152")
    check(fixes["clean the deposit"] > fixes["double the cold-side h"] > fixes["copper wall"] > F.u, "cleaning wins")
    check(round(CLEAN.with_(k_wall=COPPER.k).u) == 499, "a copper wall barely helps the clean exchanger")

    # Exchanger
    E = EXCHANGER
    check(abs(E.lmtd - 40) < 0.05, "LMTD ≈ 40 K")
    check(E.lmtd < E.arithmetic, "the log mean sits below the arithmetic mean")
    xs = np.linspace(0, 1, 2001)
    check(_close(float(np.trapezoid(E.gap(xs), xs)), E.lmtd, 1e-5), "LMTD is the average of the exponential gap")
    check(_close(float(E.hot(1.0)), E.hot_out) and _close(float(E.cold(0.0)), E.cold_out)
          and _close(float(E.cold(1.0)), E.cold_in), "profiles hit the end temperatures")
    check(_close(E.duty_clean_kw, 967.3, 1e-3), "clean duty ≈ 0.97 MW")
    check(3.4 < M.area_factor < 3.45, "fouled: 3.4× the area for the same duty")

    # Diffusivities
    check(6.9 < DIFF.prandtl < 7.1 and 600 < DIFF.schmidt < 700, "water: Pr ≈ 7, Sc ≈ 670")
    return failures


def main() -> int:
    failures = verify()
    for f in failures:
        print("FAIL:", f)
    print(f"heat_models: {'OK' if not failures else f'{len(failures)} FAILED'}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
