"""Every number and every motion of the lesson, with no Manim import.

Units: lengths in nanometres (nm), energies in electron volts (eV), times in
femtoseconds (fs). In these units ħ²/2m = 0.0381 eV·nm² and ħ = 0.658 eV·fs.

* ``rgb`` / ``colour``       an on-screen colour for a wavelength;
* ``Dot`` / ``DOTS``         the five bottles: a measured size and its colour
                             (Yu et al., Chem. Mater. 15, 2854 (2003));
* ``Lattice``                atoms of a round cadmium selenide crystal;
* ``HILLS``                  a ball on a landscape, with its energy kept;
* ``Box``                    particle in a box: waves, energies, jumps;
* ``shoot``                  the equation used as a machine: start at the left
                             wall, choose an energy, follow the bending;
* ``Step``                   one wave over a low and a high landscape;
* ``RINGS``                  electron diffraction rings of a thin metal film;
* ``BALL`` / ``rungs``      a cricket ball's wave; steps that close up;
* ``GROWTH``                 crystal size against time in a hot flask;
* ``HYDROGEN``               levels, the red line, and real orbitals;
* ``Slosh``                  two steps mixed: the chance rocks at ΔE/h;
* ``TUNNEL``                 a wave packet at a thin wall (split-step solver);
* ``STM``                    the current of a needle above a row of atoms.

``python -m utils.sch_models`` runs ``verify()``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import cached_property, lru_cache

import numpy as np

SEED = 20261231

# CODATA 2018
H = 6.62607015e-34           # J s
E_CHARGE = 1.602176634e-19   # C
M_E = 9.1093837015e-31       # kg
C = 2.99792458e8             # m/s
HBAR_FS = H / (2 * math.pi) / E_CHARGE * 1e15        # eV fs
K0 = (H / (2 * math.pi)) ** 2 / (2 * M_E) / E_CHARGE * 1e18   # ħ²/2m, eV nm²
BOX_1NM = H ** 2 / (8 * M_E) / E_CHARGE * 1e18       # h²/8m, eV nm²: first step of a 1 nm box
HC = 1240.0                  # eV nm: the classroom rule (exact 1239.84)
RYDBERG = 13.605693          # eV


# ---------------------------------------------------------------------------
# Light
# ---------------------------------------------------------------------------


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
# Cadmium selenide dots
# ---------------------------------------------------------------------------

BULK_GAP = 1.74              # eV, bulk CdSe at room temperature
MASS_E, MASS_H, EPS = 0.13, 0.45, 10.6     # effective masses and permittivity (Brus model)
CDSE_A = 0.605               # nm, zinc-blende lattice constant
CDSE_DENSITY, CDSE_MOLAR = 5.816, 191.37   # g/cm³, g/mol
HAIR = 80e3                  # nm, a typical human hair


def dot_size(nm: float) -> float:
    """Diameter (nm) of a CdSe dot whose first absorption peak lies at ``nm`` (Yu et al. 2003)."""
    return 1.6122e-9 * nm ** 4 - 2.6575e-6 * nm ** 3 + 1.6242e-3 * nm ** 2 - 0.4277 * nm + 41.57


_NM = np.linspace(440, 690, 1001)
_SIZE = dot_size(_NM)


def dot_wavelength(size: float) -> float:
    """The same measured curve, read the other way."""
    return float(np.interp(size, _SIZE, _NM))


def dot_gap(size: float) -> float:
    """Size of the fall, eV, from the measured curve."""
    return HC / dot_wavelength(size)


def squeeze(size: float) -> float:
    """What the squeezing adds to the bulk fall, eV."""
    return dot_gap(size) - BULK_GAP


def brus(size: float) -> float:
    """The simple box (electron + hole in a sphere with perfect walls) plus their attraction, eV."""
    r = size / 2
    return BULK_GAP + BOX_1NM / r ** 2 * (1 / MASS_E + 1 / MASS_H) - 1.786 * 1.43996 / (EPS * r)


@dataclass(frozen=True)
class Dot:
    name: str
    nm: float

    @property
    def size(self) -> float:
        return dot_size(self.nm)

    @property
    def gap(self) -> float:
        return HC / self.nm

    @property
    def atoms(self) -> float:
        volume = 4 / 3 * math.pi * (self.size / 2) ** 3
        return 2 * volume * CDSE_DENSITY / CDSE_MOLAR * 6.02214076e23 / 1e21


BLUE, GREEN, YELLOW, ORANGE, RED = (Dot("blue", 470), Dot("green", 520), Dot("yellow", 575), Dot("orange", 600),
                                    Dot("red", 630))
DOTS = (BLUE, GREEN, YELLOW, ORANGE, RED)


@lru_cache(maxsize=1)
def _master_lattice() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(points, kind, distance from the centre) of a crystal larger than any dot in the lesson."""
    size = 7.2
    n = int(size / CDSE_A) + 2
    r = np.arange(-n, n + 1)
    cells = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3)
    fcc = np.array([[0, 0, 0], [0, .5, .5], [.5, 0, .5], [.5, .5, 0]])
    pts, kind = [], []
    for k, shift in enumerate((0.0, 0.25)):
        p = (cells[:, None, :] + fcc[None] + shift - 0.125).reshape(-1, 3) * CDSE_A
        p = p[np.linalg.norm(p, axis=1) <= size / 2]
        pts.append(p)
        kind.append(np.full(len(p), k))
    pts = np.vstack(pts)
    return pts, np.concatenate(kind), np.linalg.norm(pts, axis=1)


@lru_cache(maxsize=512)
def lattice(size: float) -> tuple[np.ndarray, np.ndarray]:
    """(points, kind) of a round zinc-blende CdSe crystal of diameter ``size`` nm; kind 0 = Cd, 1 = Se."""
    pts, kind, far = _master_lattice()
    if size > 7.2:
        raise ValueError(f"no crystal of {size} nm in this lesson")
    keep = far <= size / 2
    return pts[keep], kind[keep]


# ---------------------------------------------------------------------------
# Matter waves
# ---------------------------------------------------------------------------


def wavelength(kinetic: float) -> float:
    """de Broglie wavelength (nm) of an electron with ``kinetic`` eV (slow electrons)."""
    return 2 * math.pi * math.sqrt(K0 / kinetic)


def kinetic(lam: float) -> float:
    return K0 * (2 * math.pi / lam) ** 2


def bend_radius(amplitude: float, lam: float) -> float:
    """Radius of the circle that hugs a crest of A sin(2πx/λ): 1 / (A k²)."""
    return 1 / (amplitude * (2 * math.pi / lam) ** 2)


@dataclass(frozen=True)
class Rings:
    """Powder rings of an fcc metal film: radii in proportion to √(h² + k² + l²)."""

    planes: tuple = ((1, 1, 1), (2, 0, 0), (2, 2, 0), (3, 1, 1))
    weights: tuple = (0.42, 0.24, 0.18, 0.16)
    blur: float = 0.028

    @property
    def radii(self) -> np.ndarray:
        r = np.array([math.sqrt(sum(i * i for i in p)) for p in self.planes])
        return r / r[0]

    def hits(self, count: int) -> np.ndarray:
        """(count, 2) landing points, in units of the first ring."""
        rng = np.random.default_rng(SEED + 1)
        which = rng.choice(len(self.planes), count, p=self.weights)
        r = self.radii[which] + rng.normal(0, self.blur, count)
        a = rng.uniform(0, 2 * math.pi, count)
        return np.column_stack([r * np.cos(a), r * np.sin(a)])

    def smear(self, count: int) -> np.ndarray:
        """What little balls would do: one soft spot."""
        rng = np.random.default_rng(SEED + 2)
        return rng.normal(0, 0.62, (count, 2))


RINGS = Rings()


# ---------------------------------------------------------------------------
# A ball on a landscape (scene 05)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Hills:
    """A valley with a low hill in its middle; a frictionless ball rolls in it with energy ``total``."""

    total: float = 1.55
    dt: float = 0.004
    seconds: float = 40.0

    def height(self, x):
        x = np.asarray(x, dtype=float)
        return 0.021 * x ** 4 - 0.27 * x ** 2 + 0.95

    def slope(self, x):
        return 0.084 * x ** 3 - 0.54 * x

    @cached_property
    def path(self) -> np.ndarray:
        """x(t) at steps of ``dt`` (velocity Verlet), starting at rest on the left slope."""
        lo, hi = -6.0, -2.6
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if self.height(mid) > self.total else (lo, mid)
        x, v = (lo + hi) / 2, 0.0
        out = []
        for _ in range(int(self.seconds / self.dt)):
            out.append(x)
            v -= self.slope(x) * self.dt / 2
            x += v * self.dt
            v -= self.slope(x) * self.dt / 2
        return np.array(out)

    def at(self, t: float) -> float:
        return float(self.path[int(t / self.dt) % len(self.path)])

    def motion(self, t: float) -> float:
        """Energy of motion left at time ``t``."""
        return max(self.total - float(self.height(self.at(t))), 0.0)


HILLS = Hills()


# ---------------------------------------------------------------------------
# Particle in a box
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Box:
    length: float = 1.0      # nm

    def energy(self, n: int) -> float:
        return BOX_1NM * n * n / self.length ** 2

    def wave(self, n: int, x) -> np.ndarray:
        """ψₙ, normalised, nm^(-1/2)."""
        x = np.asarray(x, dtype=float)
        inside = (x >= 0) & (x <= self.length)
        return np.where(inside, math.sqrt(2 / self.length) * np.sin(n * math.pi * x / self.length), 0.0)

    def jump(self, hi: int, lo: int) -> float:
        return self.energy(hi) - self.energy(lo)

    def hits(self, n: int, count: int) -> np.ndarray:
        """``count`` seeded places where the electron is found, drawn from |ψₙ|²."""
        rng = np.random.default_rng(SEED + 10 + n)
        x = np.linspace(0, self.length, 4001)
        cdf = np.cumsum(self.wave(n, x) ** 2)
        return np.interp(rng.uniform(0, 1, count), cdf / cdf[-1], x)


BOX = Box(1.0)
HALF_BOX = Box(0.5)


def shoot(energy: float, length: float = 1.0, samples: int = 240) -> tuple[np.ndarray, np.ndarray]:
    """Solve ψ'' = −(E / (ħ²/2m)) ψ step by step (RK4) from the left wall: ψ = 0, slope fixed.

    The slope is scaled so that the first crest has height 1."""
    k = math.sqrt(max(energy, 1e-9) / K0)
    x = np.linspace(0, length, samples)
    dx = x[1] - x[0]
    y, v = 0.0, k
    out = [0.0]
    f = lambda u: -k * k * u
    for _ in range(samples - 1):
        a1, b1 = v, f(y)
        a2, b2 = v + dx / 2 * b1, f(y + dx / 2 * a1)
        a3, b3 = v + dx / 2 * b2, f(y + dx / 2 * a2)
        a4, b4 = v + dx * b3, f(y + dx * a3)
        y += dx / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        v += dx / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        out.append(y)
    return x, np.array(out)


@dataclass(frozen=True)
class Step:
    """One wave with a fixed total energy over a low floor and a floor of adjustable height.

    Hard walls at x = 0 and x = ``length``; the floor changes at ``edge``."""

    total: float = 4.0       # eV
    length: float = 3.6      # nm
    edge: float = 1.8        # nm

    def wave(self, high: float, x) -> np.ndarray:
        """ψ with the crests over the low floor scaled to 1; the right side starts at its wall."""
        x = np.asarray(x, dtype=float)
        gap = self.total - high
        d = self.length - self.edge
        s = self.length - x
        if gap > 1e-9:
            q = math.sqrt(gap / K0)
            right, y, dy = np.sin(q * s) / q, math.sin(q * d) / q, -math.cos(q * d)
        elif gap < -1e-9:
            q = math.sqrt(-gap / K0)
            right, y, dy = np.sinh(q * np.clip(s, 0, d)) / q, math.sinh(q * d) / q, -math.cosh(q * d)
        else:
            right, y, dy = s, d, -1.0
        k = math.sqrt(self.total / K0)
        left = y * np.cos(k * (x - self.edge)) + dy / k * np.sin(k * (x - self.edge))
        size = math.hypot(y, dy / k)
        return np.where(x < self.edge, left, right) / size


STEP = Step()


@dataclass(frozen=True)
class SoftBox:
    """A box from −1 to 1 whose walls have a finite height: the lowest wave leaks a little way into them.
    ``strength`` is √(2mV)·(half width)/ħ; perfect walls are the limit of a very large one."""

    strength: float = 3.2

    @cached_property
    def inside(self) -> float:
        """k in cos(kx): the lowest root of k tan k = √(strength² − k²)."""
        lo, hi = 1e-6, min(math.pi / 2, self.strength) - 1e-9
        for _ in range(80):
            mid = (lo + hi) / 2
            if mid * math.tan(mid) < math.sqrt(self.strength ** 2 - mid ** 2):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    @property
    def outside(self) -> float:
        """Rate of decay in the walls."""
        return math.sqrt(self.strength ** 2 - self.inside ** 2)

    def wave(self, x) -> np.ndarray:
        x = np.abs(np.asarray(x, dtype=float))
        return np.where(x < 1, np.cos(self.inside * x), math.cos(self.inside) * np.exp(-self.outside * (x - 1)))

    @property
    def relief(self) -> float:
        """Its lowest energy, compared with perfect walls."""
        return (self.inside / (math.pi / 2)) ** 2


SOFT_BOX = SoftBox()


# ---------------------------------------------------------------------------
# A cricket ball, and a hot flask
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CricketBall:
    mass: float = 0.15       # kg
    speed: float = 30.0      # m/s
    proton: float = 1.7e-15  # m, diameter of a proton

    @property
    def wavelength(self) -> float:
        """m"""
        return H / (self.mass * self.speed)

    @property
    def smaller(self) -> float:
        """How many times smaller than a proton."""
        return self.proton / self.wavelength


BALL = CricketBall()


def rungs(length: float, top: float, limit: int = 400) -> np.ndarray:
    """All allowed energies of a box up to ``top`` (both in units of the first box's first step)."""
    n = np.arange(1, limit + 1)
    e = (n / length) ** 2
    return e[e <= top]


@dataclass(frozen=True)
class Growth:
    """Crystals in a hot flask: fast at first, then slower (an illustrative curve between two real sizes)."""

    first: Dot = BLUE
    last: Dot = RED
    slow: float = 1.1

    def size(self, u: float) -> float:
        u = float(np.clip(u, 0, 1))
        done = (1 - math.exp(-self.slow * u)) / (1 - math.exp(-self.slow))
        return self.first.size + (self.last.size - self.first.size) * done


GROWTH = Growth()


# ---------------------------------------------------------------------------
# Hydrogen
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Hydrogen:
    def energy(self, n: int) -> float:
        return -RYDBERG / n ** 2

    def line(self, hi: int, lo: int) -> float:
        """Wavelength (nm) of the light of a fall, with the classroom rule."""
        return HC / round(self.energy(hi) - self.energy(lo), 2)


HYDROGEN = Hydrogen()


def orbital(name: str, x, y, z) -> np.ndarray:
    """Real hydrogen orbitals; lengths in Bohr radii, y is the vertical axis. Largest |ψ| not normalised."""
    r = np.sqrt(x * x + y * y + z * z) + 1e-9
    if name == "1s":
        return np.exp(-r)
    if name == "2s":
        return (1 - r / 2) * np.exp(-r / 2)
    if name == "2p":
        return y * np.exp(-r / 2)
    if name == "3d":
        return (3 * y * y - r * r) * np.exp(-r / 3)
    if name == "3d_xy":
        return x * y * np.exp(-r / 3)
    raise KeyError(name)


def dot_cloud(x, y, z, radius: float) -> np.ndarray:
    """Lowest wave of an electron in a round box: sin(πr/R)/r."""
    r = np.sqrt(x * x + y * y + z * z) + 1e-9
    return np.where(r < radius, np.sinc(r / radius), 0.0)


# ---------------------------------------------------------------------------
# Time
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Slosh:
    """Equal parts of steps 1 and 2 of a box."""

    box: Box = BOX

    @property
    def period(self) -> float:
        """fs; the chance rocks once in h / (E₂ − E₁)."""
        return 2 * math.pi * HBAR_FS / self.box.jump(2, 1)

    def wave(self, x, turn: float) -> np.ndarray:
        """Complex ψ after ``turn`` full rocks."""
        x = np.asarray(x, dtype=float)
        t = turn * self.period
        parts = [self.box.wave(n, x) * np.exp(-1j * self.box.energy(n) * t / HBAR_FS) for n in (1, 2)]
        return (parts[0] + parts[1]) / math.sqrt(2)

    def chance(self, x, turn: float) -> np.ndarray:
        return np.abs(self.wave(x, turn)) ** 2

    def middle(self, turn: float) -> float:
        """Average position (nm)."""
        x = np.linspace(0, self.box.length, 401)
        p = self.chance(x, turn)
        return float((x * p).sum() / p.sum())


SLOSH = Slosh()


@dataclass(frozen=True)
class Tunnel:
    """A packet of energy ``energy`` meets a wall of height ``wall`` and thickness ``thick``."""

    energy: float = 0.55
    wall: float = 1.0
    thick: float = 0.45
    start: float = -9.0
    spread: float = 2.0
    half: float = 40.0
    points: int = 2048
    span: float = 44.0        # fs
    frames: int = 221

    @property
    def x(self) -> np.ndarray:
        return np.linspace(-self.half, self.half, self.points, endpoint=False)

    @cached_property
    def movie(self) -> np.ndarray:
        """(frames, points) complex ψ, solved with the split-step Fourier method."""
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

    def at(self, u: float, x) -> np.ndarray:
        """Complex ψ at fraction ``u`` of the film, at positions ``x`` (nm)."""
        s = float(np.clip(u, 0, 1)) * (self.frames - 1)
        i = min(int(s), self.frames - 2)
        psi = self.movie[i] * (1 - (s - i)) + self.movie[i + 1] * (s - i)
        return np.interp(x, self.x, psi.real) + 1j * np.interp(x, self.x, psi.imag)

    def passed(self, u: float = 1.0) -> float:
        """Chance of finding the electron beyond the wall."""
        x = self.x
        p = np.abs(self.at(u, x)) ** 2
        return float(p[x > self.thick].sum() / p.sum())


TUNNEL = Tunnel()


@dataclass(frozen=True)
class Stm:
    """A needle at height ``gap`` above a row of atoms; work function 4.5 eV (illustrative metal)."""

    work: float = 4.5        # eV
    gap: float = 0.6         # nm
    spacing: float = 0.29    # nm between atoms
    bump: float = 0.03       # nm, how far each atom stands out

    @property
    def kappa(self) -> float:
        return math.sqrt(self.work / K0)

    def factor(self, extra: float = 0.1) -> float:
        """How many times smaller the current gets when the needle rises by ``extra`` nm."""
        return math.exp(2 * self.kappa * extra)

    def current(self, x, rise: float = 0.0) -> np.ndarray:
        """Relative current above position ``x`` (nm); 1 straight above an atom."""
        x = np.asarray(x, dtype=float)
        sink = self.bump * (1 - np.cos(2 * math.pi * x / self.spacing)) / 2
        return np.exp(-2 * self.kappa * (sink + rise))


NEEDLE = Stm()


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

    close(K0, 0.0381, 1e-5, "ħ²/2m")
    close(HBAR_FS, 0.6582, 1e-4, "ħ")
    close(BOX_1NM, math.pi ** 2 * K0, 1e-9, "h²/8m = π²ħ²/2m")
    close(BOX_1NM, 0.376, 5e-4, "1 nm box")
    close(H * C / E_CHARGE * 1e9, HC, 0.2, "hc rule")
    # dots
    for d in DOTS:
        close(dot_wavelength(d.size), d.nm, 0.1, f"{d.name} inverse sizing")
        true(d.gap > BULK_GAP, f"{d.name}: gap above bulk")
        pts, kind = lattice(round(d.size, 2))
        close(len(pts) / d.atoms, 1, 0.12, f"{d.name}: atoms drawn against density")
        true(abs(kind.mean() - 0.5) < 0.08, f"{d.name}: as much Cd as Se")
    true(bool(np.all(np.diff(_SIZE) > 0)), "sizing curve rises everywhere it is used")
    sizes = np.linspace(1.9, 7.5, 40)
    true(all(brus(s) >= dot_gap(s) - 0.03 for s in sizes), "the simple box exaggerates")
    true(brus(2.1) - dot_gap(2.1) > 1.0 and brus(7.0) - dot_gap(7.0) < 0.06, "…for the smallest dots")
    true(all(np.diff([dot_gap(s) for s in sizes]) < 0), "smaller dot, bigger fall")
    near = np.linalg.norm(lattice(2.7)[0][:, None] - lattice(2.7)[0][None], axis=-1)
    close(near[near > 1e-6].min(), CDSE_A * math.sqrt(3) / 4, 1e-6, "Cd–Se bond 0.262 nm")
    # waves
    close(wavelength(54), 0.167, 5e-4, "Davisson–Germer: 54 eV")
    close(wavelength(100), 0.1226, 2e-4, "100 eV electron")
    close(kinetic(0.5) / kinetic(1.0), 4, 1e-9, "half the wavelength, four times the energy")
    close(bend_radius(1, 6) / bend_radius(1, 3), 4, 1e-9, "half the wavelength bends four times as hard")
    close(RINGS.radii[2], math.sqrt(8 / 3), 1e-9, "fcc ring ratio")
    # hills
    v = np.gradient(HILLS.path, HILLS.dt)
    e = (v ** 2 / 2 + HILLS.height(HILLS.path))[10:-10]
    close(float(e.min()), HILLS.total, 2e-3, "the ball keeps its energy (low)")
    close(float(e.max()), HILLS.total, 2e-3, "the ball keeps its energy (high)")
    true(HILLS.path.min() < -3 and HILLS.path.max() > 3, "the ball crosses the middle hill")
    # box
    x = np.linspace(0, 1, 2001)
    for n in (1, 2, 3, 4):
        close(np.trapezoid(BOX.wave(n, x) ** 2, x), 1, 1e-6, f"ψ{n} normalised")
        close(BOX.energy(n), kinetic(2 * BOX.length / n), 1e-9, f"E{n} from λ = 2L/n")
        xs, ys = shoot(BOX.energy(n))
        close(ys[-1], 0, 1e-4, f"shooting lands for n = {n}")
        close(np.abs(ys - np.sin(n * np.pi * xs)).max(), 0, 1e-4, f"shooting follows the sine, n = {n}")
        true(int((np.diff(np.sign(BOX.wave(n, x[1:-1]))) != 0).sum()) == n - 1, f"ψ{n} has {n - 1} crossings")
    true(shoot(0.7 * BOX.energy(1))[1][-1] > 0.2 and shoot(1.4 * BOX.energy(1))[1][-1] < -0.2, "too little / too much")
    close(HALF_BOX.energy(1), 4 * BOX.energy(1), 1e-9, "half the box, four times the energy")
    close(BOX.jump(2, 1), 1.128, 1e-3, "jump 2 → 1")
    found = BOX.hits(3, 60000)
    hist = np.histogram(found, 30, (0, 1), density=True)[0]
    mid = (np.arange(30) + 0.5) / 30
    close(np.abs(hist - BOX.wave(3, mid) ** 2).max(), 0, 0.1, "dots follow |ψ|²")
    # step
    for high in (0.0, 1.5, 3.0, 5.0, 7.0):
        e = STEP.edge
        a, b = STEP.wave(high, np.array([e - 1e-6, e + 1e-6]))
        close(a, b, 1e-4, f"ψ joins at the edge, floor {high}")
        fine = np.linspace(e - 2e-4, e + 2e-4, 5)
        s = np.diff(STEP.wave(high, fine)) / 1e-4
        close(s[0], s[-1], 0.05, f"slope joins at the edge, floor {high}")
        if high:
            for lo, hi, floor in ((0.3, 1.5, 0.0), (2.1, 3.3, high)):
                g = np.linspace(lo, hi, 4001)
                w = STEP.wave(high, g)
                lhs = -K0 * np.gradient(np.gradient(w, g), g) + floor * w
                close(np.abs(lhs - STEP.total * w)[5:-5].max(), 0, 0.02, f"the equation holds, floor {floor}")
    # soft walls
    g = np.array([1 - 2e-5, 1 - 1e-5, 1 + 1e-5, 1 + 2e-5])
    w = SOFT_BOX.wave(g)
    close((w[1] - w[0]) / 1e-5, (w[3] - w[2]) / 1e-5, 1e-3, "the leaking wave has no kink at the wall")
    true(0.4 < SOFT_BOX.relief < 0.9, "a wave that leaks bends less: a lower step")
    # ball and flask
    close(BALL.wavelength, 1.47e-34, 1e-36, "cricket ball")
    close(math.log10(BALL.smaller), 19, 0.15, "ten billion billion times smaller than a proton")
    true(len(rungs(8, 9)) == 24 and len(rungs(1, 9)) == 3, "a bigger box has closer steps")
    g = [GROWTH.size(u) for u in np.linspace(0, 1, 9)]
    true(all(np.diff(g) > 0) and abs(g[0] - BLUE.size) < 1e-9 and abs(g[-1] - RED.size) < 1e-9, "crystals only grow")
    # hydrogen
    close(HYDROGEN.energy(1), -13.6, 0.01, "ground state")
    close(HYDROGEN.energy(3) - HYDROGEN.energy(2), 1.89, 0.001, "3 → 2")
    close(HYDROGEN.line(3, 2), 656.1, 0.2, "red line")
    grid = np.linspace(-12, 12, 60)
    X, Y, Z = np.meshgrid(grid, grid, grid, indexing="ij")
    s, p, d = (orbital(k, X, Y, Z) for k in ("1s", "2p", "3d"))
    for a, b, name in ((s, p, "1s·2p"), (s, d, "1s·3d"), (p, d, "2p·3d")):
        close(float((a * b).sum() / math.sqrt((a * a).sum() * (b * b).sum())), 0, 0.02, f"{name} orthogonal")
    # time
    close(SLOSH.period, 3.67, 0.01, "slosh period, fs")
    close(SLOSH.period * C * 1e-6, 1239.84 / BOX.jump(2, 1), 0.5, "slosh rhythm = rhythm of the light")
    close(SLOSH.middle(0) + SLOSH.middle(0.5), 1, 1e-6, "rocks symmetrically")
    true(SLOSH.middle(0) < 0.35 and SLOSH.middle(0.5) > 0.65, "rocks from side to side")
    # tunnelling
    norms = (np.abs(TUNNEL.movie) ** 2).sum(axis=1)
    close(norms.min() / norms.max(), 1, 1e-9, "no electron is lost")
    k, q = math.sqrt(TUNNEL.energy / K0), math.sqrt((TUNNEL.wall - TUNNEL.energy) / K0)
    exact = 1 / (1 + ((k * k + q * q) * math.sinh(q * TUNNEL.thick) / (2 * k * q)) ** 2)
    close(TUNNEL.passed(), exact, 0.03, "tunnelling chance against the exact formula")
    true(0.05 < TUNNEL.passed() < 0.25, "a small part comes through")
    true(8 < NEEDLE.factor() < 10, "0.1 nm: nearly ten times less")
    return count, bad


if __name__ == "__main__":
    n, problems = verify()
    print(f"sch_models: {n} checks — {'OK' if not problems else f'{len(problems)} FAILED'}")
    for p in problems:
        print("  FAIL", p)
    raise SystemExit(1 if problems else 0)
