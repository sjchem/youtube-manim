"""Every number and every motion of the film, with no Manim import.

* ``SUN``        why two protons in the Sun cannot touch, and how often a wave leaks through;
* ``ATOM``       how fast a circling electron would crash, and its path;
* ``RING``       a wave bent round a nucleus;
* ``ROPE``       a trapped wave: flat shadow, turning rope;
* ``WALL``       a wave packet at a thin wall (split-step solver of the real equation);
* ``FREE``       a packet let go in empty space;
* ``HYDROGEN``   orbitals as clouds of sample points with a phase, energies, the red line;
* ``SLITS``      a wave behind two openings, and dots drawn from it;
* ``HILL``       the leaking wave of two protons (WKB);
* ``HISTORY``    the dates.

Lengths in nanometres, energies in electron volts and times in femtoseconds for the wall, where
ħ²/2m = 0.0381 eV·nm² and ħ = 0.658 eV·fs. ``python -m utils.physics_models`` runs ``verify()``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import cached_property, lru_cache

import numpy as np

SEED = 20270101

# CODATA 2018
H = 6.62607015e-34           # J s
HBAR = H / (2 * math.pi)
E_CHARGE = 1.602176634e-19   # C
M_E = 9.1093837015e-31       # kg
C = 2.99792458e8             # m/s
K_B = 1.380649e-23           # J/K
ALPHA = 7.2973525693e-3
BOHR = 5.29177210903e-11     # m
R_E = 2.8179403262e-15       # m, classical electron radius
MP_C2 = 938.27208816e6       # eV
COULOMB = 1.43996448e-9      # eV m, e²/4πε₀
HBAR_FS = HBAR / E_CHARGE * 1e15
K0 = HBAR ** 2 / (2 * M_E) / E_CHARGE * 1e18   # ħ²/2m, eV nm²
RYDBERG = 13.605693          # eV
HC = 1239.84198              # eV nm


# ---------------------------------------------------------------------------
# The Sun
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Sun:
    core: float = 15.7e6            # K, standard solar model
    luminosity: float = 3.828e26    # W, IAU nominal
    mass: float = 1.989e30          # kg
    hydrogen: float = 0.735         # mass fraction, outer layers (an upper bound for counting protons)
    proton_radius: float = 0.8414e-15   # m, charge radius
    core_power: float = 276.5       # W/m³ at the centre (standard solar model)
    helium_yield: float = 0.00712   # share of hydrogen's mass turned into energy in 4 H → He
    everest: float = 8849.0         # m
    body_power: float = 100.0       # W, a resting adult, rounded
    body_volume: float = 70e-3      # m³
    au: float = 1.495978707e11      # m

    @property
    def kt(self) -> float:
        """eV"""
        return K_B * self.core / E_CHARGE

    @property
    def typical(self) -> float:
        """Average energy of a pair of protons, eV."""
        return 1.5 * self.kt

    @property
    def touch(self) -> float:
        """m: two protons side by side."""
        return 2 * self.proton_radius

    @property
    def barrier(self) -> float:
        """Energy needed to push them together, eV."""
        return COULOMB / self.touch

    @property
    def climb(self) -> float:
        """Height reached on a hill as tall as Everest, m."""
        return self.everest * self.typical / self.barrier

    @property
    def closest(self) -> float:
        """Where a typical pair turns back, in proton widths."""
        return COULOMB / self.typical / self.touch

    @property
    def log_over(self) -> float:
        """log₁₀ of the share of pairs with enough energy to go over the top (Maxwell's tail)."""
        x = self.barrier / self.kt
        return (math.log(2 * math.sqrt(x / math.pi)) - x) / math.log(10)

    @property
    def log_protons(self) -> float:
        return math.log10(self.mass * self.hydrogen / 1.67262192e-27)

    def leak(self, energy: float | None = None) -> float:
        """Chance that the wave leaks through the whole hill: Gamow's e^(−√(E_G/E))."""
        gamow = 2 * (MP_C2 / 2) * (math.pi * ALPHA) ** 2
        return math.exp(-math.sqrt(gamow / (energy or self.typical)))

    @property
    def burn(self) -> float:
        """Million tonnes of hydrogen fused every second."""
        return self.luminosity / (self.helium_yield * C ** 2) / 1e9

    @property
    def light_minutes(self) -> float:
        return self.au / C / 60


SUN = Sun()


# ---------------------------------------------------------------------------
# The atom that should die
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class DyingAtom:
    @property
    def lifetime(self) -> float:
        """s: a classical electron spiralling in from the Bohr radius."""
        return BOHR ** 3 / (4 * R_E ** 2 * C)

    def radius(self, u) -> np.ndarray:
        """r / r₀ at the fraction ``u`` of its life."""
        return np.cbrt(np.clip(1 - np.asarray(u, dtype=float), 0, 1))

    def path(self, u: float, turns: float = 7.0, samples: int = 900) -> np.ndarray:
        """(n, 2) path so far. The number of turns is illustrative; the radius follows the real law,
        and the angular speed grows as r^(−3/2), as it must."""
        s = np.linspace(0, max(u, 1e-4), samples)
        r = self.radius(s)
        angle = 2 * math.pi * turns * (1 - np.sqrt(r ** 3))      # ∫ r^(−3/2) du ∝ 1 − r^(3/2)
        return np.column_stack([r * np.cos(angle), r * np.sin(angle)])


ATOM = DyingAtom()


def ring_gap(waves: float) -> float:
    """How badly a wave with this many crests misses itself after one trip round (0 = it fits)."""
    return abs(1 - complex(math.cos(2 * math.pi * waves), math.sin(2 * math.pi * waves))) / 2


# ---------------------------------------------------------------------------
# A trapped wave: the shadow goes flat, the rope never does
# ---------------------------------------------------------------------------


def rope(x, turn: float, n: int = 2) -> np.ndarray:
    """Complex ψ of step ``n`` between walls at 0 and 1, after ``turn`` turns."""
    return np.sin(n * math.pi * np.asarray(x, dtype=float)) * np.exp(-2j * math.pi * turn)


def runner(x, turn: float, waves: float, edge: float = 0.0) -> np.ndarray:
    """A travelling wave with ``waves`` curls over 0..1, after ``turn`` turns; ``edge`` softens its ends."""
    x = np.asarray(x, dtype=float)
    size = np.ones_like(x)
    if edge:
        u = np.clip(np.minimum(x, 1 - x) / edge, 0, 1)
        size = u * u * (3 - 2 * u)
    return size * np.exp(2j * math.pi * (waves * x - turn))


# ---------------------------------------------------------------------------
# A wave at a wall
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Wall:
    """A packet of energy ``energy`` eV meets a wall ``wall`` eV high and ``thick`` nm thick."""

    energy: float = 0.55
    wall: float = 1.0
    thick: float = 0.50
    start: float = -8.5
    spread: float = 1.9
    half: float = 44.0
    points: int = 2048
    span: float = 42.0        # fs
    frames: int = 241

    @property
    def x(self) -> np.ndarray:
        return np.linspace(-self.half, self.half, self.points, endpoint=False)

    @cached_property
    def movie(self) -> np.ndarray:
        """(frames, points) complex ψ: the split-step Fourier method."""
        x = self.x
        dx = x[1] - x[0]
        k = 2 * math.pi * np.fft.fftfreq(self.points, dx)
        k0 = math.sqrt(self.energy / K0)
        psi = np.exp(-((x - self.start) / (2 * self.spread)) ** 2 + 1j * k0 * x)
        psi /= math.sqrt((np.abs(psi) ** 2).sum() * dx)
        V = np.where((x >= 0) & (x < self.thick), self.wall, 0.0)
        inner = 20
        dt = self.span / (self.frames - 1) / inner
        half_v, full_t = np.exp(-0.5j * V * dt / HBAR_FS), np.exp(-1j * K0 * k * k * dt / HBAR_FS)
        out = [psi.copy()]
        for _ in range(self.frames - 1):
            for _ in range(inner):
                psi = half_v * np.fft.ifft(full_t * np.fft.fft(half_v * psi))
            out.append(psi.copy())
        return np.array(out)

    @property
    def peak(self) -> float:
        return float(np.abs(self.movie[0]).max())

    def at(self, u: float, x) -> np.ndarray:
        """ψ / (its first peak) at the fraction ``u`` of the film and positions ``x`` nm."""
        s = float(np.clip(u, 0, 1)) * (self.frames - 1)
        i = min(int(s), self.frames - 2)
        # blend size and turning apart, so that the curls stay full between two frames
        a, b = self.movie[i], self.movie[i + 1]
        f = s - i
        turn = np.exp(1j * f * np.angle(b * np.conj(a)))
        size = np.abs(a) * (1 - f) + np.abs(b) * f
        psi = size * np.exp(1j * np.angle(a)) * turn / self.peak
        return np.interp(x, self.x, psi.real) + 1j * np.interp(x, self.x, psi.imag)

    def passed(self, u: float = 1.0) -> float:
        p = np.abs(self.at(u, self.x)) ** 2
        return float(p[self.x > self.thick].sum() / p.sum())

    @property
    def exact(self) -> float:
        """Textbook chance for one sharp energy."""
        k, q = math.sqrt(self.energy / K0), math.sqrt((self.wall - self.energy) / K0)
        return 1 / (1 + ((k * k + q * q) * math.sinh(q * self.thick) / (2 * k * q)) ** 2)

    def tries(self, count: int, first: int = 5) -> list[bool]:
        """Seeded attempts, one electron each: the first success is number ``first`` (a chosen run)."""
        for seed in range(4000):
            hits = np.random.default_rng(SEED + seed).random(count) < self.passed()
            if hits.any() and int(np.argmax(hits)) == first - 1:
                return [bool(v) for v in hits]
        raise RuntimeError("no such run")

    def finds(self, u: float, count: int, seed: int = 0) -> np.ndarray:
        """Seeded places where the electron would be found."""
        p = np.abs(self.at(u, self.x)) ** 2
        cdf = np.cumsum(p)
        return np.interp(np.random.default_rng(SEED + 50 + seed).random(count), cdf / cdf[-1], self.x)


WALL = Wall()
THICK_WALL = Wall(thick=1.6)


@dataclass(frozen=True)
class Free:
    """An electron that starts the size of an atom, in empty space."""

    start: float = 0.5e-10     # m, spread of the position

    def width(self, seconds: float) -> float:
        """Full width (twice the spread) in metres."""
        return 2 * self.start * math.hypot(1, HBAR * seconds / (2 * M_E * self.start ** 2))

    @property
    def one_second(self) -> float:
        """km"""
        return self.width(1.0) / 1000


FREE = Free()


# ---------------------------------------------------------------------------
# Hydrogen
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Hydrogen:
    def energy(self, n: int) -> float:
        return -RYDBERG / n ** 2

    def line(self, hi: int, lo: int) -> float:
        """nm"""
        return HC / (self.energy(hi) - self.energy(lo))

    def squeezed(self, size):
        """Energy (eV) of a 1s-shaped wave of radius ``size`` Bohr radii: bending + pull."""
        size = np.asarray(size, dtype=float)
        return RYDBERG * (1 / size ** 2 - 2 / size)

    def bending(self, size):
        return RYDBERG / np.asarray(size, dtype=float) ** 2


HYDROGEN = Hydrogen()

# name: (n, size of the sampling ball in Bohr radii)
SHAPES = {"1s": (1, 6.0), "2s": (2, 15.0), "2p1": (2, 15.0), "3d1": (3, 26.0), "3d2": (3, 26.0), "4f2": (4, 42.0)}


def orbital(name: str, x, y, z) -> np.ndarray:
    """Complex hydrogen waves (Bohr radii; y is the vertical axis; not normalised)."""
    r = np.sqrt(x * x + y * y + z * z) + 1e-9
    w = x + 1j * z                                   # r sinθ e^{iφ}
    if name == "1s":
        return np.exp(-r) + 0j
    if name == "2s":
        return (1 - r / 2) * np.exp(-r / 2) + 0j
    if name == "2p1":
        return w * np.exp(-r / 2)
    if name == "3d1":
        return w * y * np.exp(-r / 3)
    if name == "3d2":
        return w * w * np.exp(-r / 3)
    if name == "4f2":
        return w * w * y * np.exp(-r / 4)
    raise KeyError(name)


@lru_cache(maxsize=12)
def cloud(name: str, count: int = 60000) -> tuple[np.ndarray, np.ndarray]:
    """(points in Bohr radii, phase) drawn from |ψ|² by rejection: where the electron would be found."""
    rng = np.random.default_rng(SEED + sum(map(ord, name)))
    reach = SHAPES[name][1]
    probe = rng.uniform(-reach, reach, (400000, 3))
    top = (np.abs(orbital(name, *probe.T)) ** 2).max() * (1.0 if name != "1s" else 1.0)
    got, phases, have = [], [], 0
    while have < count:
        # sample the radius roughly evenly, so that the centre is not starved
        r = reach * rng.random(400000)
        v = rng.normal(size=(400000, 3))
        p = v / np.linalg.norm(v, axis=1, keepdims=True) * r[:, None]
        psi = orbital(name, *p.T)
        weight = np.abs(psi) ** 2 * r ** 2
        keep = rng.random(len(r)) < weight / weight.max()
        got.append(p[keep])
        phases.append(np.angle(psi[keep]))
        have += int(keep.sum())
    del top
    return np.concatenate(got)[:count], np.concatenate(phases)[:count]


# ---------------------------------------------------------------------------
# Two openings
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Slits:
    """A wave of length ``lam`` passes two openings ``gap`` apart (any one unit); screen at ``far``."""

    lam: float = 0.42
    gap: float = 2.0
    open: float = 0.34
    far: float = 7.0

    def behind(self, x, z) -> np.ndarray:
        """Complex ψ in the plane behind the plate (Huygens wavelets from both openings)."""
        x, z = np.asarray(x, dtype=float), np.asarray(z, dtype=float)
        k = 2 * math.pi / self.lam
        total = 0
        for side in (-1, 1):
            for s in np.linspace(-0.5, 0.5, 5) * self.open:
                r = np.sqrt(x * x + (z - side * self.gap / 2 - s) ** 2) + 0.12
                total = total + np.exp(1j * k * r) / np.sqrt(r) * (0.25 + 0.75 * np.clip(x / r, 0, 1))
        return total / 10

    def screen(self, z) -> np.ndarray:
        """Chance density on the screen, largest value 1."""
        grid = np.linspace(-4.2, 4.2, 1401)
        p = np.abs(self.behind(self.far, grid)) ** 2
        return np.interp(z, grid, p / p.max())

    @lru_cache(maxsize=4)
    def dots(self, count: int, half: float = 3.4, tall: float = 1.55) -> np.ndarray:
        """(count, 2): seeded landing places (z across the stripes, y along them)."""
        rng = np.random.default_rng(SEED + 7)
        grid = np.linspace(-half, half, 2801)
        cdf = np.cumsum(self.screen(grid))
        z = np.interp(rng.random(count), cdf / cdf[-1], grid)
        return np.column_stack([z, rng.uniform(-tall, tall, count)])


SLITS = Slits()


# ---------------------------------------------------------------------------
# Two protons, one hill
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Hill:
    """The 1/r push between two protons, in units of the typical turning distance (screen picture).

    ``lam`` is chosen so that the leak is visible; the spoken chance comes from ``SUN.leak``."""

    lam: float = 1.3

    def height(self, r):
        return 1 / np.maximum(np.asarray(r, dtype=float), 0.02)

    def wave(self, r) -> np.ndarray:
        """Size of the WKB wave: full outside r = 1, fading inside the hill."""
        r = np.asarray(r, dtype=float)
        inside = np.clip(r, 1e-3, 1)
        decay = (math.pi / 2 - np.arcsin(np.sqrt(inside)) - np.sqrt(inside * (1 - inside))) * 2 * math.pi / self.lam / 2.4
        return np.where(r >= 1, 1.0, np.exp(-decay))


HILL = Hill()


# ---------------------------------------------------------------------------
# History
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class History:
    descartes: int = 1637
    de_broglie: int = 1924           # thesis, November 1924
    schrodinger_born: tuple = (1887, 8, 12)
    christmas: tuple = (1925, 12, 25)
    first_paper: tuple = (1926, 1, 27)     # received by Annalen der Physik
    papers: tuple = ((1, 27), (2, 23), (5, 10), (6, 21))   # 1926: the four parts, as received
    lorentz_letter: tuple = (1926, 6, 6)
    last_paper: tuple = (1926, 6, 21)      # fourth communication, received
    born_paper: tuple = (1926, 6, 25)      # received by Zeitschrift für Physik
    eddington: int = 1926
    born_nobel: int = 1954
    stars: int = 1929                # Atkinson & Houtermans
    italy: int = 1974                # Merli, Missiroli, Pozzi
    japan: int = 1989                # Tonomura et al.
    real_test: int = 2021            # Renou et al.
    flash_wall_nm: float = 8.0       # tunnel oxide of flash memory, about 7–9 nm

    @property
    def age(self) -> int:
        a, b = self.schrodinger_born, self.christmas
        return b[0] - a[0] - ((b[1], b[2]) < (a[1], a[2]))


HISTORY = History()


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def verify() -> tuple[int, list[str]]:
    bad: list[str] = []
    count = 0

    def close(got: float, want: float, tol: float, name: str) -> None:
        nonlocal count
        count += 1
        if abs(got - want) > tol:
            bad.append(f"{name}: {got} is not {want} ± {tol}")

    def true(ok: bool, name: str) -> None:
        nonlocal count
        count += 1
        if not ok:
            bad.append(name)

    close(K0, 0.0381, 1e-4, "ħ²/2m")
    close(HBAR_FS, 0.6582, 1e-4, "ħ")
    close(SUN.kt, 1353, 2, "kT in the core, eV")
    close(SUN.barrier / 1e3, 856, 2, "hill, keV")
    close(SUN.climb, 21, 1, "climb on Everest")
    true(SUN.log_over + SUN.log_protons < -200, "not one proton goes over the top")
    close(SUN.leak(6000) * 1e4, 1.15, 0.2, "Gamow factor at the Gamow peak, 6 keV")
    close(1 / SUN.leak() / 1e6, 6, 0.6, "one in six million")
    close(SUN.burn, 600, 15, "million tonnes a second")
    close(SUN.light_minutes, 8.3, 0.05, "light time")
    true(SUN.core_power < SUN.body_power / SUN.body_volume / 3, "the body makes more heat per litre")
    close(ATOM.lifetime * 1e12, 15.6, 0.1, "classical collapse, ps")
    close(float(ATOM.radius(0.875)), 0.5, 1e-9, "r³ falls evenly")
    for n in (3, 4, 5):
        close(ring_gap(n), 0, 1e-9, f"{n} waves fit")
    close(ring_gap(3.5), 1, 1e-9, "three and a half do not")
    x = np.linspace(0, 1, 501)
    close(float(np.abs(rope(x, 0.25).real).max()), 0, 1e-9, "the shadow goes flat")
    for turn in (0, 0.1, 0.25, 0.6):
        close(float(np.abs(rope(x, turn)).max()), 1, 1e-4, "the rope never does")
        close(float((np.abs(rope(x, turn)) ** 2).mean()), float((np.abs(rope(x, 0)) ** 2).mean()), 1e-9, "total chance kept")
    norms = (np.abs(WALL.movie) ** 2).sum(axis=1)
    close(norms.min() / norms.max(), 1, 1e-9, "no electron is lost")
    close(WALL.passed(), WALL.exact, 0.03, "tunnelling against the exact formula")
    true(0.04 < WALL.passed() < 0.25, "a small part comes through")
    true(THICK_WALL.passed() < WALL.passed() / 200, "a thicker wall all but stops it")
    close(WALL.at(0.5, WALL.x)[1024], WALL.at(0.5 + 1e-9, WALL.x)[1024], 1e-6, "the film is continuous")
    close(FREE.one_second, 2315, 5, "width after one second, km")
    close(HYDROGEN.line(3, 2), 656.3, 0.3, "the red line")
    sizes = np.linspace(0.4, 4, 1801)
    close(float(sizes[np.argmin(HYDROGEN.squeezed(sizes))]), 1, 0.01, "the balance is at one Bohr radius")
    close(float(HYDROGEN.squeezed(1.0)), -13.6, 0.01, "…with hydrogen's energy")
    p, _ = cloud("1s")
    close(float(np.linalg.norm(p, axis=1).mean()), 1.5, 0.02, "⟨r⟩ of 1s")
    p, _ = cloud("2p1")
    close(float(np.linalg.norm(p, axis=1).mean()), 5.0, 0.06, "⟨r⟩ of 2p")
    p, _ = cloud("3d2")
    close(float(np.linalg.norm(p, axis=1).mean()), 10.5, 0.1, "⟨r⟩ of 3d")
    z = SLITS.dots(60000)[:, 0]
    hist = np.histogram(z, 60, (-3.4, 3.4), density=True)[0]
    mid = (np.arange(60) + 0.5) / 60 * 6.8 - 3.4
    want = SLITS.screen(mid)
    close(float(np.corrcoef(hist, want)[0, 1]), 1, 0.01, "dots follow the wave, squared")
    peaks = ((want[1:-1] > want[:-2]) & (want[1:-1] > want[2:]) & (want[1:-1] > 0.2)).sum()
    true(peaks >= 3, "several stripes")
    w = HILL.wave(np.array([0.05, 0.5, 0.99, 1.5]))
    true(bool(np.all(np.diff(w) >= 0)) and 0.01 < w[0] < 0.3, "the wave fades into the hill")
    close(HISTORY.age, 38, 0, "Schrödinger's age")
    return count, bad


if __name__ == "__main__":
    n, problems = verify()
    print(f"physics_models: {n} checks — {'OK' if not problems else f'{len(problems)} FAILED'}")
    for p in problems:
        print("  FAIL", p)
    print(f"climb {SUN.climb:.1f} m, closest {SUN.closest:.0f} widths, over 1e{SUN.log_over:.0f}, protons 1e{SUN.log_protons:.0f}, "
          f"leak 1 in {1 / SUN.leak():.3g}, burn {SUN.burn:.0f} Mt/s, wall {WALL.passed():.3f} ({WALL.exact:.3f}), free {FREE.one_second:.0f} km")
    raise SystemExit(1 if problems else 0)
