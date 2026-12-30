"""Every number and every motion of the lesson, with no Manim import.

Units: energies in electron volts (eV), wavelengths in nanometres (nm),
frequencies in units of 10¹⁴ Hz, voltages in volts, times in seconds. Work
functions are the values printed in the NCERT Class 12 table.

* ``Metal`` / ``Light`` — a work function, a colour, and what one photon can do;
* ``WAIT`` — how long a smooth wave would need to pay one electron's price;
* ``FIELD`` — a patch of surface atoms and the energy each one has collected,
  for a smooth wave and for photons (the lesson's hero picture);
* ``Escape`` — electrons leaving a lit surface (a seeded, ballistic picture);
* ``TUBE`` — the photocell: which electrons cross at a voltage, the current,
  and motion between the plates (also the climb up the voltage hill);
* ``CLOCK`` — the time ruler; ``MILLIKAN`` — the straight lines;
* ``CASCADE``, ``CHIP``, ``CAMERA``, ``SPLITTER``, ``SLITS`` — counting single photons.

``python -m utils.photo_models`` runs ``verify()``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from functools import cached_property

import numpy as np

SEED = 20261229

# CODATA 2018 (exact in the SI)
H = 6.62607015e-34          # J s
E_CHARGE = 1.602176634e-19  # C
C = 2.99792458e8            # m/s
H_EV = H / E_CHARGE         # eV s
HC = 1240.0                 # eV nm: the classroom rule (exact 1239.84)
YEAR = 365.25 * 86400.0


# ---------------------------------------------------------------------------
# Metals and light
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Metal:
    name: str
    phi: float          # work function, eV (NCERT Class 12, Dual Nature)

    @property
    def edge(self) -> float:
        """Threshold wavelength, nm: longer than this, no electrons."""
        return HC / self.phi

    @property
    def threshold(self) -> float:
        """Threshold frequency in 10¹⁴ Hz."""
        return self.phi / H_EV / 1e14


CAESIUM = Metal("caesium", 2.14)
SODIUM = Metal("sodium", 2.75)
COPPER = Metal("copper", 4.65)
PLATINUM = Metal("platinum", 5.65)
METALS = (CAESIUM, SODIUM, COPPER, PLATINUM)


@dataclass(frozen=True)
class Light:
    name: str
    nm: float

    @property
    def photon(self) -> float:
        return HC / self.nm

    @property
    def frequency(self) -> float:
        """10¹⁴ Hz, from the same rule."""
        return self.photon / H_EV / 1e14


RED = Light("red", 650.0)
GREEN = Light("green", 500.0)
VIOLET = Light("violet", 400.0)


def photon_energy(nm: float) -> float:
    return HC / nm


def k_max(nm: float, metal: Metal = CAESIUM) -> float:
    """Largest kinetic energy, eV (zero if the photon cannot pay)."""
    return max(photon_energy(nm) - metal.phi, 0.0)


def frees(nm: float, metal: Metal = CAESIUM) -> bool:
    return photon_energy(nm) > metal.phi


def rgb(nm: float) -> tuple[float, float, float]:
    """An on-screen colour for a wavelength (the usual piecewise approximation)."""
    w = float(np.clip(nm, 380, 700))
    if w < 440:
        r, g, b = 0.62 * (440 - w) / 60, 0.0, 1.0
    elif w < 490:
        r, g, b = 0.0, (w - 440) / 50, 1.0
    elif w < 510:
        r, g, b = 0.0, 1.0, (510 - w) / 20
    elif w < 575:
        r, g, b = (w - 510) / 65, 1.0, 0.0
    elif w < 630:
        r, g, b = 1.0, (630 - w) / 55, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    # lifted toward white, so that every colour glows on the dark ground
    lift = 0.30 if w < 450 else 0.18
    return tuple(lift + (1 - lift) * v ** 0.8 for v in (r, g, b))


def colour(nm: float) -> str:
    return "#" + "".join(f"{round(255 * v):02X}" for v in rgb(nm))


# ---------------------------------------------------------------------------
# The wave's waiting time (the estimate asked for in older NCERT editions)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Wait:
    """Light of 10⁻⁵ W/m² on 2 cm² of metal; the top five layers of atoms
    (10⁻²⁰ m² each) share it equally; one electron per atom is waiting."""

    metal: Metal = CAESIUM
    intensity: float = 1e-5      # W/m²
    area: float = 2e-4           # m²
    atom: float = 1e-20          # m²
    layers: int = 5
    full_moon: float = 1e-3      # W/m², order of magnitude of full moonlight

    @property
    def sharers(self) -> float:
        return self.layers * self.area / self.atom

    @property
    def per_electron(self) -> float:
        """W"""
        return self.intensity * self.area / self.sharers

    @property
    def seconds(self) -> float:
        return self.metal.phi * E_CHARGE / self.per_electron

    @property
    def years(self) -> float:
        return self.seconds / YEAR

    @property
    def days(self) -> float:
        return self.seconds / 86400

    @property
    def photons_per_second(self) -> float:
        """How many violet photons that same faint light delivers."""
        return self.intensity * self.area / (VIOLET.photon * E_CHARGE)


WAIT = Wait()


# ---------------------------------------------------------------------------
# The energy field: what each surface atom has collected
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class EnergyField:
    n: int = 9
    lucky: tuple[int, int] = (5, 4)      # the atom that catches the first photon
    metal: Metal = CAESIUM

    def wave(self, share: float) -> np.ndarray:
        """A smooth wave: everybody holds the same ``share`` of the price."""
        return np.full((self.n, self.n), share * self.metal.phi)

    def photon(self, nm: float, rise: float, at: tuple[int, int] | None = None) -> np.ndarray:
        """One photon: one atom's electron gets everything (``rise`` animates 0 → 1)."""
        out = np.zeros((self.n, self.n))
        out[at or self.lucky] = photon_energy(nm) * rise
        return out

    def rain(self, nm: float, t: float, rate: float = 5.0, life: float = 0.9, seed: int = 1) -> np.ndarray:
        """Photons landing at random: each lifts one column to hν, which then drains."""
        rng = np.random.default_rng(SEED + seed)
        count = int(max(t, 0) * rate) + 1
        cells = rng.integers(0, self.n, size=(max(count, 1), 2))
        starts = (np.arange(count) + rng.uniform(0, 0.6, count)) / rate
        out = np.zeros((self.n, self.n))
        for (i, j), s in zip(cells, starts):
            age = (t - s) / life
            if 0 < age < 1:
                pulse = min(age / 0.12, 1.0) * (1 - max((age - 0.45) / 0.55, 0.0) ** 2)
                out[i, j] = max(out[i, j], photon_energy(nm) * pulse)
        return out


FIELD = EnergyField()


# ---------------------------------------------------------------------------
# Electrons leaving a lit surface
# ---------------------------------------------------------------------------


class Escape:
    """A seeded stream of electrons from the plane y = 0, moving in straight
    lines. Speeds follow √K; K is spread below K_max (some start deeper)."""

    def __init__(self, nm: float, rate: float, *, metal: Metal = CAESIUM, spread: float = 1.2, speed: float = 2.4,
                 life: float = 2.6, seed: int = 3, count: int = 400) -> None:
        rng = np.random.default_rng(SEED + seed)
        self.k_max = k_max(nm, metal)
        self.rate, self.life = rate, life
        self.start = (np.arange(count) + rng.uniform(0, 0.7, count)) / max(rate, 1e-9)
        self.home = np.column_stack([rng.uniform(-spread, spread, count), np.zeros(count), rng.uniform(-spread, spread, count)])
        self.k = self.k_max * (1 - 0.85 * rng.uniform(0, 1, count) ** 1.6)
        lean, turn = 0.75 * np.sqrt(rng.uniform(0, 1, count)), rng.uniform(0, 2 * np.pi, count)
        self.way = np.column_stack([np.sin(lean) * np.cos(turn), np.cos(lean), np.sin(lean) * np.sin(turn)])
        self.v = speed * np.sqrt(np.maximum(self.k, 0))

    def at(self, t: float) -> np.ndarray:
        if self.k_max <= 0:
            return np.zeros((0, 3))
        age = t - self.start
        on = (age > 0) & (age < self.life)
        return self.home[on] + self.way[on] * (self.v[on] * age[on])[:, None]


# ---------------------------------------------------------------------------
# The photocell
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Tube:
    """Emitter at 0, collector at 1 (fractions of the gap). ``v_sat`` is where
    the drawn curve levels off: the shape is schematic, the stopping voltage is not."""

    metal: Metal = CAESIUM
    light: Light = VIOLET
    v_sat: float = 1.6

    @property
    def v0(self) -> float:
        return k_max(self.light.nm, self.metal)

    def share(self, volts: float, v0: float | None = None) -> float:
        """Collected share of the electrons (0 at −V₀, 1 at saturation)."""
        v0 = self.v0 if v0 is None else v0
        if v0 <= 0:
            return 0.0
        x = min(max((volts + v0) / (self.v_sat + v0), 0.0), 1.0)
        return x * x * (3 - 2 * x)

    def current(self, volts: float, brightness: float, v0: float | None = None) -> float:
        return brightness * self.share(volts, v0)

    def energies(self, count: int, v0: float | None = None) -> np.ndarray:
        """Forward energies of ``count`` electrons, chosen so that the number that
        beat a retarding voltage follows ``share`` below zero volts."""
        v0 = self.v0 if v0 is None else v0
        grid = np.linspace(0, v0, 400)
        beat = np.array([self.share(-g, v0) for g in grid]) / max(self.share(0, v0), 1e-12)
        q = 1 - (np.arange(count) + 0.5) / count
        return np.interp(1 - q, 1 - beat, grid)

    @staticmethod
    def place(age: float | np.ndarray, energy, volts: float, speed: float = 0.62) -> np.ndarray:
        """Position in the gap at ``age`` for an electron of forward ``energy`` in a
        uniform field: x = vt + at²/2 with v = s√K, a = s²V/2. (Turning point K/|V|.)"""
        return speed * np.sqrt(energy) * age + 0.25 * speed ** 2 * volts * age ** 2

    @staticmethod
    def arrival(energy: float, volts: float, speed: float = 0.62) -> float:
        """Time to reach the collector, or the time to fall back to the emitter."""
        v, a = speed * math.sqrt(max(energy, 1e-9)), 0.5 * speed ** 2 * volts
        if energy + volts >= 0:            # it gets there
            return 1 / v if abs(a) < 1e-9 else 2 / (v + math.sqrt(max(v * v + 2 * a, 0)))
        return -2 * v / a


TUBE = Tube()


class Stream:
    """A steady stream of electrons across the gap, drawn from ``Tube``. Electron k
    leaves at k / rate; ``bright`` (0..1) keeps that share of them, so half the
    light means half the electrons, with the same speeds."""

    def __init__(self, tube: Tube = TUBE, rate: float = 16.0, count: int = 1600, radius: float = 0.8, seed: int = 21,
                 speed: float = 0.62) -> None:
        rng = np.random.default_rng(SEED + seed)
        table = tube.energies(48) / tube.v0
        self.q = np.concatenate([rng.permutation(table) for _ in range(count // 48 + 1)])[:count]
        self.keep = (np.arange(count) * 0.6180339887) % 1.0
        self.start = np.arange(count) / rate
        r, a = radius * np.sqrt(rng.uniform(0, 1, count)), rng.uniform(0, 2 * np.pi, count)
        self.spot = np.column_stack([r * np.cos(a), r * np.sin(a)])
        self.speed = speed

    def at(self, t: float, bright: float, v0: float, volts: float = 0.0) -> tuple[np.ndarray, np.ndarray]:
        """(fraction across the gap, spot on the plate) for every electron in flight at time t."""
        if v0 <= 0 or bright <= 0:
            return np.zeros(0), np.zeros((0, 2))
        age = t - self.start
        on = np.flatnonzero((age > 0) & (age < 9.0) & (self.keep < bright))
        K = self.q[on] * v0
        life = np.array([Tube.arrival(k, volts, self.speed) for k in K])
        flying = age[on] < life
        on, K = on[flying], K[flying]
        return np.clip(Tube.place(age[on], K, volts, self.speed), 0, 1), self.spot[on]


# ---------------------------------------------------------------------------
# Time
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Clock:
    wave: float = WAIT.seconds      # the estimate above
    beams: float = 3e-9             # Lawrence & Beams, Phys. Rev. 32, 478 (1928): less than this
    atto: float = 40e-18            # Ossiander et al., Nature 561, 374 (2018): tungsten, about this
    lo: int = -18
    hi: int = 8

    @property
    def factor(self) -> float:
        return self.wave / self.beams

    @staticmethod
    def decade(seconds: float) -> float:
        return math.log10(seconds)


CLOCK = Clock()


# ---------------------------------------------------------------------------
# Millikan's straight lines
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Millikan:
    """Stopping voltages from the equation, with a small seeded scatter: a
    teaching picture, not his 1916 data."""

    waves: tuple[float, ...] = (540.0, 500.0, 460.0, 430.0, 400.0, 375.0)
    sodium_waves: tuple[float, ...] = (430.0, 410.0, 390.0, 375.0, 360.0)
    scatter: float = 0.006

    @staticmethod
    def volts(f: float, metal: Metal) -> float:
        """The line itself: V₀ = (h/e)ν − φ/e, with ν in 10¹⁴ Hz."""
        return H_EV * 1e14 * f - metal.phi

    def points(self, metal: Metal) -> np.ndarray:
        waves = self.waves if metal is CAESIUM else self.sodium_waves
        f = np.array([Light("", w).frequency for w in waves])
        rng = np.random.default_rng(SEED + len(metal.name))
        return np.column_stack([f, [self.volts(x, metal) for x in f] + rng.uniform(-1, 1, len(f)) * self.scatter])

    def slope(self, metal: Metal) -> float:
        """Fitted slope in V per 10¹⁴ Hz."""
        p = self.points(metal)
        return float(np.polyfit(p[:, 0], p[:, 1], 1)[0])


MILLIKAN = Millikan()


# ---------------------------------------------------------------------------
# Counting photons
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Camera:
    rows: int = 48
    cols: int = 68

    @cached_property
    def scene(self) -> np.ndarray:
        """A night picture in brightness 0..1: a moon, two hills, a lit window."""
        y, x = np.mgrid[0:self.rows, 0:self.cols] / 2.0         # the drawing lives on a 24 × 34 board
        out = 0.10 + 0.10 * (1 - y / 24)
        out[(x - 25) ** 2 + (y - 6) ** 2 < 14] = 1.0
        out[y > 17 - 5 * np.exp(-((x - 9) / 6.0) ** 2)] = 0.34
        out[y > 19 - 4 * np.exp(-((x - 27) / 5.0) ** 2)] = 0.22
        house = (x >= 14) & (x <= 20) & (y >= 14) & (y <= 20)
        out[house] = 0.48
        roof = (y >= 10) & (y < 14) & (np.abs(x - 17) <= (y - 9))
        out[roof] = 0.62
        out[(x >= 16) & (x <= 18) & (y >= 16) & (y <= 18)] = 0.98
        return out

    @cached_property
    def arrivals(self) -> np.ndarray:
        return np.cumsum(np.random.default_rng(SEED + 11).exponential(1.0, size=(self.rows, self.cols, 130)), axis=2)

    def exposure(self, photons: float) -> np.ndarray:
        """The picture after ``photons`` counted at a white pixel on average. Each
        pixel's count is a Poisson path in the light, so it only ever grows."""
        counts = (self.arrivals < (self.scene * photons)[:, :, None]).sum(axis=2)
        return np.clip(counts / max(photons, 1e-9), 0, 1.25)

    def noise(self, photons: float) -> float:
        return float(np.sqrt(np.mean((self.exposure(photons) - self.scene) ** 2)))


CAMERA = Camera()


@dataclass(frozen=True)
class Cascade:
    """A photomultiplier: one electron from the lit window, then ``gain`` new ones for
    every electron that hits a plate. (Three each is illustrative; real tubes repeat
    this on about ten plates.)"""

    gain: int = 3
    window: tuple[float, float, float] = (-4.75, 0.0, 0.0)
    plates: tuple[tuple[float, float], ...] = ((-2.9, -0.72), (-1.0, 0.72), (0.9, -0.72), (2.8, 0.72))
    collector: tuple[float, float, float] = (4.7, 0.0, 0.0)

    @property
    def hops(self) -> int:
        return len(self.plates) + 1

    def count(self, hop: int) -> int:
        return self.gain ** hop

    @cached_property
    def landings(self) -> list[np.ndarray]:
        rng = np.random.default_rng(SEED + 51)
        out = [np.array([self.window])]
        for k in range(self.hops):
            n = self.count(k)
            if k < len(self.plates):
                x, y = self.plates[k]
                spot = np.column_stack([x + rng.uniform(-0.42, 0.42, n), np.full(n, y * 0.86), rng.uniform(-0.6, 0.6, n)])
            else:
                x, y, _ = self.collector
                spot = np.column_stack([np.full(n, x - 0.1), y + rng.uniform(-0.6, 0.6, n), rng.uniform(-0.6, 0.6, n)])
            out.append(spot)
        return out

    def points(self, u: float) -> np.ndarray:
        """Every electron in flight at ``u`` hops (0 … hops)."""
        if not 0 < u < self.hops:
            return np.zeros((0, 3))
        k = int(u)
        a = np.repeat(self.landings[k], 1 if k == 0 else self.gain, axis=0)
        b = self.landings[k + 1]
        delay = np.linspace(0, 0.25, len(b)) if len(b) > 1 else np.zeros(1)
        s = np.clip((u - k - delay) / 0.75, 0, 1)[:, None]
        return a + (b - a) * s


CASCADE = Cascade()


@dataclass(frozen=True)
class Chip:
    """A tiny camera chip: photons fall at random where the picture is bright; each one
    frees one electron inside its pixel, and the electron waits at the bottom to be counted."""

    count: int = 330
    first: float = 1.0           # the first photon, watched slowly
    begin: float = 2.4           # then the rain
    span: float = 5.0
    drop: float = 0.8            # seconds of fall for a photon, then for its electron
    settle: float = 0.5
    art: tuple[str, ...] = (".........", "..##.##..", ".#######.", ".#######.", ".#######.", "..#####..", "...###...", "....#....", ".........")

    @property
    def n(self) -> int:
        return len(self.art)

    @cached_property
    def picture(self) -> np.ndarray:
        """Brightness [column, row]."""
        return np.array([[1.0 if c == "#" else 0.05 for c in row] for row in self.art]).T

    @cached_property
    def rain(self) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """(column, row, time of absorption, depth 0..1) of every photon."""
        rng = np.random.default_rng(SEED + 61)
        p = self.picture.ravel() / self.picture.sum()
        where = rng.choice(len(p), size=self.count, p=p)
        where[0] = 4 * self.n + 4
        when = self.begin + self.span * np.sort(rng.uniform(0, 1, self.count))
        when[0] = self.first
        return where // self.n, where % self.n, when, rng.uniform(0.2, 0.6, self.count)

    def counts(self, t: float) -> np.ndarray:
        """Electrons already collected in each pixel."""
        i, j, when, _ = self.rain
        out = np.zeros((self.n, self.n), dtype=int)
        np.add.at(out, (i[when + self.settle < t], j[when + self.settle < t]), 1)
        return out


CHIP = Chip()


@dataclass(frozen=True)
class Splitter:
    """One photon at a time on a half-silvered mirror: each click is here or there."""
    count: int = 12

    @cached_property
    def through(self) -> tuple[bool, ...]:
        rng = np.random.default_rng(SEED + 5)
        return tuple(bool(v) for v in rng.permutation([True] * 6 + [False] * 6))


SPLITTER = Splitter()


@dataclass(frozen=True)
class Slits:
    """Dots drawn one by one from a two-slit pattern (screen from −1 to 1)."""
    count: int = 2600
    fringes: float = 4.0
    envelope: float = 0.62

    def bright(self, x: np.ndarray) -> np.ndarray:
        x = np.asarray(x, dtype=float)
        return np.cos(np.pi * self.fringes * x) ** 2 * np.sinc(x / self.envelope / 1.7) ** 2

    @cached_property
    def dots(self) -> np.ndarray:
        rng = np.random.default_rng(SEED + 9)
        x = rng.uniform(-1, 1, self.count * 8)
        keep = x[rng.uniform(0, 1, len(x)) < self.bright(x)][:self.count]
        return np.column_stack([keep, rng.uniform(-1, 1, len(keep))])


SLITS = Slits()


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Dust:
    """Moon dust under ultraviolet light: grains lose electrons, become positive and may
    lift. The heights are drawn, not computed: how dust lifts is still being studied."""

    count: int = 46

    @cached_property
    def grains(self) -> np.ndarray:
        """(x, z, size 0..1, height share, phase) of each grain."""
        rng = np.random.default_rng(SEED + 71)
        u = rng.uniform(0, 1, (self.count, 5))
        return np.column_stack([-4.6 + 9.2 * (np.arange(self.count) * 0.6180339887 % 1), -0.7 + 2.9 * u[:, 1], u[:, 2], u[:, 3], 2 * np.pi * u[:, 4]])

    def lift(self, t: float, share: float) -> np.ndarray:
        """Height of every grain above the ground; the small ones rise most."""
        g = self.grains
        return share * (0.35 + 1.9 * g[:, 3] * (1.15 - g[:, 2])) * (1 + 0.10 * np.sin(0.9 * t + g[:, 4]))


DUST = Dust()


def verify() -> list[str]:
    bad: list[str] = []
    done = 0

    def ok(test: bool, what: str) -> None:
        nonlocal done
        done += 1
        if not test:
            bad.append(what)

    near = lambda a, b, tol: abs(a - b) <= tol
    ok(near(H * C / E_CHARGE * 1e9, HC, 0.2), "the 1240 rule")
    ok(near(RED.photon, 1.91, 0.003), "650 nm is 1.91 eV")
    ok(near(VIOLET.photon, 3.1, 1e-9), "400 nm is 3.1 eV")
    ok(near(GREEN.photon, 2.48, 1e-9), "500 nm is 2.48 eV")
    ok(not frees(RED.nm) and frees(VIOLET.nm), "red fails, violet frees")
    ok(near(k_max(VIOLET.nm), 0.96, 1e-9), "3.10 − 2.14 = 0.96")
    ok(near(CAESIUM.edge, 579.4, 0.1), "caesium edge")
    ok(near(CAESIUM.threshold, 5.17, 0.01), "caesium threshold (NCERT 5.16, rounded constants)")
    ok(not frees(GREEN.nm, SODIUM) and near(k_max(VIOLET.nm, SODIUM), 0.35, 1e-9), "the sodium challenge")
    # NCERT Example 11.2: a stopping voltage of 0.60 V on caesium needs 454 nm
    ok(near(HC / (CAESIUM.phi + 0.60), 454, 2), "NCERT example 11.2")
    ok(near(WAIT.sharers, 1e17, 1e10), "10¹⁷ atoms share")
    ok(near(WAIT.years, 0.5, 0.06), "about half a year")
    ok(WAIT.intensity * 50 < WAIT.full_moon, "much fainter than moonlight")
    ok(WAIT.photons_per_second > 1e9, "even that light brings billions of photons a second")
    ok(CLOCK.factor > 1e15, "a thousand million million")
    f = FIELD
    ok(np.ptp(f.wave(0.3)) == 0 and f.wave(1.0)[0, 0] == CAESIUM.phi, "a wave shares equally")
    ok((f.photon(400, 1) > 0).sum() == 1, "a photon pays one electron")
    ok(f.photon(400, 1).max() > CAESIUM.phi > f.photon(RED.nm, 1).max(), "violet clears the sheet, red does not")
    for t in np.linspace(0.3, 6, 12):
        ok(f.rain(RED.nm, t).max() <= RED.photon + 1e-9, "red rain never clears the price")
    ok(max(f.rain(400, t).max() for t in np.linspace(0, 4, 60)) > CAESIUM.phi, "violet rain does")
    e = Escape(400, 10)
    ok(e.k.max() <= 0.96 + 1e-9 and e.k.min() > 0, "electron energies stay below K_max")
    ok(len(Escape(RED.nm, 100).at(3.0)) == 0, "no electrons in red light")
    ok(len(Escape(400, 20).at(2.5)) > 1.6 * len(Escape(400, 10).at(2.5)), "twice the light, twice the electrons")
    ok(Escape(400, 20).v.max() <= 2.4 * math.sqrt(0.96) + 1e-9, "brightness leaves the top speed alone")
    T = TUBE
    ok(near(T.v0, 0.96, 1e-9), "V₀ = 0.96 V")
    ok(T.share(-T.v0) == 0 and T.share(-T.v0 + 0.05) > 0 and T.share(T.v_sat) == 1, "the curve starts at −V₀ and saturates")
    ok(near(T.current(0.4, 2), 2 * T.current(0.4, 1), 1e-12), "current ∝ brightness")
    k = T.energies(40)
    ok(k.max() <= T.v0 and k.min() >= 0, "forward energies within V₀")
    for v in (0.2, 0.45, 0.7):
        ok(near((k >= v).mean(), T.share(-v) / T.share(0), 0.04), "who climbs the hill matches the curve")
    for K, v in ((0.5, -0.8), (0.3, -0.96)):
        ages = np.linspace(0, T.arrival(K, v), 400)
        ok(near(T.place(ages, K, v).max(), K / -v, 1e-3), "turning point K/|V|")
        ok(near(T.place(T.arrival(K, v), K, v), 0, 1e-9), "it rolls back to the start")
    for K, v in ((0.96, -0.5), (0.5, 1.0), (0.5, 0.0)):
        ok(near(T.place(T.arrival(K, v), K, v), 1, 1e-9), "it arrives")
    ok(near(T.place(T.arrival(0.96, -0.9599999), 0.96, -0.9599999), 1, 1e-3), "the fastest just reaches the top")
    S = Stream()
    full, half = [np.mean([len(S.at(t, b, 0.96)[0]) for t in np.linspace(4, 12, 30)]) for b in (1.0, 0.5)]
    ok(near(half / full, 0.5, 0.04), "half the light, half the stream")
    ok(S.at(6, 1, 0.96, -0.97)[0].max() < 1, "nobody crosses beyond the stopping voltage")
    ok(len(S.at(6, 1, 0.0)[0]) == 0, "no photons that pay, no stream")
    M = MILLIKAN
    ok(near(M.slope(CAESIUM), H_EV * 1e14, 0.015) and near(M.slope(SODIUM), H_EV * 1e14, 0.02), "both slopes are h/e")
    ok(near(M.volts(CAESIUM.threshold, CAESIUM), 0, 1e-9), "the line meets zero at the threshold")
    ok(near(M.volts(VIOLET.frequency, CAESIUM), 0.96, 1e-9), "the line passes through our 0.96 V")
    ok(CAMERA.noise(2) > 1.8 * CAMERA.noise(20) > 1.8 * 1.5 * CAMERA.noise(80), "more photons, less grain")
    ok(sum(SPLITTER.through) * 2 == SPLITTER.count, "half pass, half reflect")
    ok(DUST.lift(3.0, 0).max() == 0 and DUST.lift(3.0, 1).min() > 0, "dust rests, then hovers")
    A = CASCADE
    ok([len(A.points(k + 0.5)) for k in range(A.hops)] == [1, 3, 9, 27, 81], "the avalanche: 1, 3, 9, 27, 81")
    ok(np.allclose(A.points(0.999)[0], A.landings[1][0], atol=0.02), "each hop ends on its plate")
    late = CHIP.counts(1e9)
    ok(late.sum() == CHIP.count and CHIP.counts(0).sum() == 0, "one photon, one electron in the chip")
    ok(late[CHIP.picture == 1].mean() > 8 * late[CHIP.picture < 1].mean(), "the counts are the picture")
    d = SLITS.dots
    ok(len(d) == SLITS.count, "enough dots")
    dark = np.abs(d[:, 0] - 0.125) < 0.02
    bright = np.abs(d[:, 0]) < 0.02
    ok(bright.sum() > 12 * max(dark.sum(), 1), "stripes")
    ok(d.std() > 0, "dots spread")
    print(f"photo_models: {done} checks — {'OK' if not bad else 'FAILED'}")
    for b in bad:
        print("  FAIL", b)
    return bad


if __name__ == "__main__":
    raise SystemExit(1 if verify() else 0)
