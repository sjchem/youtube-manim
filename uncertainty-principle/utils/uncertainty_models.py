"""The mathematics and physics of the lesson, with no Manim in sight.

Every number the screen shows or the narrator says is a property here. Two
kinds of values live in this module:

* **real values** with sources: CODATA 2018 constants, the NCERT de Broglie
  example (100 V), the electron and proton in a 0.1 nm region, a 160 g
  cricket ball, the Parker Solar Probe's record speed;
* **illustrative values in scaled units** (labelled so on screen): the wave
  packets (ħ = 1, lengths in "units"), the beats, the slit, the detector piles.

Waves use the physics convention ψ(x) = A(x) e^{i k x}; a Gaussian packet's
|ψ|² has standard deviation σ (= Δx) and its wavenumber density |φ(k)|² has
standard deviation 1/(2σ) (= Δk), so Δx Δk = ½ exactly.

    python -m utils.uncertainty_models     # verify(): textbook results and the brief's answers
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

TAU = 2 * math.pi

# ---------------------------------------------------------------------------
# Constants (CODATA 2018; h and e are exact by definition of the SI)
# ---------------------------------------------------------------------------

H = 6.62607015e-34            # Planck's constant, J s
HBAR = H / TAU                # 1.054571817e-34 J s
E_CHARGE = 1.602176634e-19    # C
M_E = 9.1093837015e-31        # electron mass, kg
M_P = 1.67262192369e-27       # proton mass, kg
YEAR = 365.25 * 24 * 3600     # Julian year, s


def gaussian(x, centre: float = 0.0, sigma: float = 1.0):
    return np.exp(-((np.asarray(x, dtype=float) - centre) ** 2) / (4 * sigma ** 2))


def spreads(psi: np.ndarray, x: np.ndarray) -> tuple[float, float]:
    """(Δx, Δk): standard deviations of |ψ(x)|² and of |φ(k)|², φ = Fourier transform of ψ."""
    dx = x[1] - x[0]
    p = np.abs(psi) ** 2
    p = p / (p.sum() * dx)
    mx = (x * p).sum() * dx
    sx = math.sqrt(((x - mx) ** 2 * p).sum() * dx)
    phi = np.fft.fftshift(np.fft.fft(psi))
    k = np.fft.fftshift(np.fft.fftfreq(len(x), dx)) * TAU
    dk = k[1] - k[0]
    q = np.abs(phi) ** 2
    q = q / (q.sum() * dk)
    mk = (k * q).sum() * dk
    sk = math.sqrt(((k - mk) ** 2 * q).sum() * dk)
    return sx, sk


_X = np.linspace(-60, 60, 2 ** 16)


# ---------------------------------------------------------------------------
# One Gaussian packet (scaled units) — scenes 01, 07, 08, 10, 11, 13, 15
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Packet:
    """ψ(x) = exp(−(x−x0)²/4σ²) e^{i k0 (x−x0)}; Δx = σ, Δk = 1/(2σ)."""
    sigma: float = 1.0
    k0: float = 6.0
    x0: float = 0.0

    @property
    def dx(self) -> float:
        return self.sigma

    @property
    def dk(self) -> float:
        return 1.0 / (2.0 * self.sigma)

    @property
    def product(self) -> float:
        return self.dx * self.dk

    def envelope(self, x):
        return gaussian(x, self.x0, self.sigma)

    def wave(self, x):
        """Re ψ: the wave drawn on screen."""
        x = np.asarray(x, dtype=float)
        return self.envelope(x) * np.cos(self.k0 * (x - self.x0))

    def partner(self, x):
        """Im ψ: the wave a quarter turn behind (the helix seen from above)."""
        x = np.asarray(x, dtype=float)
        return self.envelope(x) * np.sin(self.k0 * (x - self.x0))

    def psi(self, x):
        x = np.asarray(x, dtype=float)
        return self.envelope(x) * np.exp(1j * self.k0 * (x - self.x0))

    def density(self, x):
        """|ψ|², normalised so its peak is 1 (the shape the screen draws)."""
        return self.envelope(x) ** 2

    def density_pdf(self, x):
        """|ψ|² as a true probability density (area 1)."""
        x = np.asarray(x, dtype=float)
        return np.exp(-((x - self.x0) ** 2) / (2 * self.sigma ** 2)) / (self.sigma * math.sqrt(TAU))

    def spectrum(self, k):
        """|φ(k)| normalised to peak 1: a Gaussian in k of width parameter Δk."""
        k = np.asarray(k, dtype=float)
        return np.exp(-((k - self.k0) ** 2) / (4 * self.dk ** 2))

    def spectrum_density(self, k):
        return self.spectrum(k) ** 2

    def numeric_spreads(self) -> tuple[float, float]:
        return spreads(self.psi(_X + self.x0), _X + self.x0)


# ---------------------------------------------------------------------------
# Scene 01 / 02 / 03 recap and the perfect wave
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Square:
    """The Fourier lesson's square wave: odd harmonics with sizes 1/n (scene 01's recap)."""
    stages: tuple[int, ...] = (1, 2, 3, 5, 12)     # number of odd harmonics used, one stage at a time

    def partial(self, terms: int, t):
        t = np.asarray(t, dtype=float)
        return sum(np.sin(TAU * (2 * j + 1) * t) / (2 * j + 1) for j in range(terms))

    @property
    def height(self) -> float:
        return math.pi / 4


SQUARE = Square()


@dataclass(frozen=True)
class Note:
    """Scene 02: a piano-like note as three simple waves (illustrative recipe)."""
    f0: float = 262.0                               # middle C, Hz (rounded)
    harmonics: tuple[int, ...] = (1, 2, 3)
    sizes: tuple[float, ...] = (1.0, 0.5, 0.3)
    phases: tuple[float, ...] = (0.0, 0.9, 2.1)     # radians

    def part(self, k: int, t):
        n, a, ph = self.harmonics[k], self.sizes[k], self.phases[k]
        return a * np.sin(TAU * n * np.asarray(t, dtype=float) + ph)

    def wave(self, t):
        return sum(self.part(k, t) for k in range(len(self.harmonics)))


NOTE = Note()


@dataclass(frozen=True)
class PerfectWave:
    """Scene 03: one sine wave; every peak is the same distance λ from the next."""
    wavelength: float = 1.6       # screen-scale units

    def at(self, x):
        return np.cos(TAU * np.asarray(x, dtype=float) / self.wavelength)

    def peaks(self, x0: float, x1: float) -> list[float]:
        n0, n1 = math.ceil(x0 / self.wavelength), math.floor(x1 / self.wavelength)
        return [n * self.wavelength for n in range(n0, n1 + 1)]

    def gaps(self, x0: float, x1: float) -> list[float]:
        p = self.peaks(x0, x1)
        return [b - a for a, b in zip(p, p[1:])]


PERFECT = PerfectWave()


# ---------------------------------------------------------------------------
# Scene 04 — de Broglie
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class DeBroglie:
    """λ = h/p. The NCERT example: an electron accelerated through 100 V."""
    year: int = 1924
    volts: float = 100.0
    lam_base: float = 1.6          # schematic: on-screen wavelength at momentum 1 (any units)
    momenta: tuple[float, ...] = (1.0, 2.0)

    @property
    def momentum(self) -> float:   # kg m/s, non-relativistic p = √(2 m e V)
        return math.sqrt(2 * M_E * E_CHARGE * self.volts)

    @property
    def wavelength_m(self) -> float:
        return H / self.momentum

    @property
    def wavelength_nm(self) -> float:
        return self.wavelength_m * 1e9

    def schematic_wavelength(self, p: float) -> float:
        return self.lam_base / p


DEBROGLIE = DeBroglie()


# ---------------------------------------------------------------------------
# Scene 05 — two waves, beats
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Beats:
    """Two waves k0 ± Δk/2. Lumps of |sum| repeat every 2π/Δk (scaled units)."""
    k0: float = 6.0
    gaps: tuple[float, ...] = (1.0, 0.5)            # Δk before and after "bring them closer"
    tone_f: float = 220.0                           # Hz: two strings slightly out of tune
    tone_gaps: tuple[float, ...] = (6.0, 2.0)       # beats per second, before and after tuning

    def waves(self, gap: float, x):
        x = np.asarray(x, dtype=float)
        return np.cos((self.k0 - gap / 2) * x), np.cos((self.k0 + gap / 2) * x)

    def total(self, gap: float, x):
        a, b = self.waves(gap, x)
        return a + b

    def envelope(self, gap: float, x):
        return 2 * np.abs(np.cos(gap * np.asarray(x, dtype=float) / 2))

    def lump(self, gap: float) -> float:
        return TAU / gap


BEATS = Beats()


# ---------------------------------------------------------------------------
# Scene 06 — many waves make a packet
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Build:
    """Scene 06. The first stages add equal waves spread evenly across k0 ± 2Δk:
    their lumps repeat every 2π/δk. The last stage is a smooth bell of sizes
    (tallest in the middle) across k0 ± 3.5Δk, so the far lumps vanish."""
    k0: float = 6.0
    sigma: float = 1.0
    stages: tuple[int, ...] = (3, 4, 10, 40)
    half_view: float = 12.0
    band_even: float = 2.0          # in units of Δk
    band_bell: float = 3.5

    @property
    def dk(self) -> float:
        return 1.0 / (2 * self.sigma)

    @property
    def bell(self) -> int:
        return self.stages[-1]

    def band(self, n: int) -> float:
        return (self.band_bell if n == self.bell else self.band_even) * self.dk

    def ks(self, n: int) -> np.ndarray:
        return np.linspace(self.k0 - self.band(n), self.k0 + self.band(n), n)

    def sizes(self, n: int) -> np.ndarray:
        """Sizes summing to 1, so every stage's sum peaks at 1 in the middle."""
        k = self.ks(n)
        w = np.exp(-((k - self.k0) ** 2) / (4 * self.dk ** 2)) if n == self.bell else np.ones(n)
        return w / w.sum()

    def spacing(self, n: int) -> float:
        return 2 * self.band(n) / (n - 1)

    def repeat(self, n: int) -> float:
        return TAU / self.spacing(n)

    def part(self, n: int, j: int, x):
        return self.sizes(n)[j] * np.cos(self.ks(n)[j] * np.asarray(x, dtype=float))

    def total(self, n: int, x):
        x = np.asarray(x, dtype=float)
        return sum(self.part(n, j, x) for j in range(n))

    def far_ratio(self, n: int) -> float:
        """Largest |sum| beyond 4σ (past the packet's own tail) divided by the central peak, within the view."""
        x = np.linspace(4 * self.sigma, self.half_view, 3000)
        return float(np.max(np.abs(self.total(n, x))) / abs(self.total(n, 0.0)))

    def packet_match(self) -> float:
        """Largest gap between the bell stage's sum and the Gaussian packet's wave (same peak)."""
        x = np.linspace(-self.half_view, self.half_view, 4000)
        target = Packet(sigma=self.sigma, k0=self.k0).wave(x)
        return float(np.max(np.abs(self.total(self.bell, x) - target)))


BUILD = Build()


# ---------------------------------------------------------------------------
# Scene 07 — detections follow |ψ|²
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Detect:
    count: int = 320
    seed_offset: int = 7
    bins: int = 15
    half_range: float = 3.75

    @property
    def packet(self) -> Packet:
        return Packet(sigma=1.0, k0=6.0)

    def hits(self, seed: int) -> np.ndarray:
        rng = np.random.default_rng(seed + self.seed_offset)
        out = []
        while len(out) < self.count:
            v = rng.normal(0.0, self.packet.sigma)
            if abs(v) < self.half_range:
                out.append(v)
        return np.array(out)

    def histogram(self, seed: int) -> tuple[np.ndarray, np.ndarray]:
        edges = np.linspace(-self.half_range, self.half_range, self.bins + 1)
        counts, _ = np.histogram(self.hits(seed), bins=edges)
        return counts, edges


DETECT = Detect()


# ---------------------------------------------------------------------------
# Scene 08 — the trade-off machine
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class TradeOff:
    sigmas: tuple[float, ...] = (2.0, 1.0, 0.5)
    k0: float = 6.0

    def packet(self, sigma: float) -> Packet:
        return Packet(sigma=sigma, k0=self.k0)

    @property
    def cases(self) -> list[Packet]:
        return [self.packet(s) for s in self.sigmas]


TRADE = TradeOff()


# ---------------------------------------------------------------------------
# Scene 09 — a long note and a short click
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Sound:
    f: float = 440.0                    # Hz
    long_sigma: float = 0.35            # s, Gaussian envelope of the long note
    click_sigma: float = 0.0004         # s, the click
    rate: int = 44100
    f_max: float = 2000.0

    def signal(self, sigma: float, seconds: float = 2.0) -> np.ndarray:
        t = np.arange(int(seconds * self.rate)) / self.rate - seconds / 2
        return np.exp(-t ** 2 / (4 * sigma ** 2)) * np.cos(TAU * self.f * t)

    def spectrum(self, sigma: float, seconds: float = 2.0) -> tuple[np.ndarray, np.ndarray]:
        """|FFT| of the very sound that is played, normalised to peak 1, 0 … f_max Hz."""
        s = self.signal(sigma, seconds)
        mag = np.abs(np.fft.rfft(s))
        f = np.fft.rfftfreq(len(s), 1 / self.rate)
        keep = f <= self.f_max
        return f[keep], mag[keep] / mag[keep].max()

    def width(self, sigma: float) -> float:
        """Spread (standard deviation, Hz) of the power spectrum around the note."""
        f, a = self.spectrum(sigma)
        p = a ** 2
        p = p / p.sum()
        m = (f * p).sum()
        return float(math.sqrt(((f - m) ** 2 * p).sum()))


SOUND = Sound()


@dataclass(frozen=True)
class WiFi:
    """Two real IEEE 802.11 channel widths (MHz). The pulse picture is schematic:
    a symbol lasting τ needs a band of order 1/τ, so pulses shorten by the same ratio."""
    widths_mhz: tuple[float, float] = (20.0, 160.0)
    pulses: tuple[int, int] = (3, 24)          # drawn per row (same time window)

    @property
    def ratio(self) -> float:
        return self.widths_mhz[1] / self.widths_mhz[0]

    def pulse_sigma(self, row: int, window: float = 1.0) -> float:
        """Envelope σ (in window units) of the drawn pulses: ∝ 1 / channel width."""
        return 0.11 * window * self.widths_mhz[0] / self.widths_mhz[row]


WIFI = WiFi()


# ---------------------------------------------------------------------------
# Scene 10 — the inequality and its floor
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Shapes:
    """Δx Δk for three packet shapes, computed numerically (FFT)."""
    names: tuple[str, ...] = ("bell", "tent", "two bumps")
    floor: float = 0.5

    def shape(self, name: str, x):
        x = np.asarray(x, dtype=float)
        if name == "bell":
            return gaussian(x, 0.0, 1.0)
        if name == "tent":
            return np.clip(1 - np.abs(x) / 2, 0, None)
        if name == "two bumps":
            return gaussian(x, -3.0, 1.0) + gaussian(x, 3.0, 1.0)
        raise KeyError(name)

    def product(self, name: str) -> float:
        sx, sk = spreads(self.shape(name, _X), _X)
        return sx * sk

    @property
    def products(self) -> list[float]:
        return [self.product(n) for n in self.names]


SHAPES = Shapes()


# ---------------------------------------------------------------------------
# Scene 11 — the helix
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Helix:
    sigma: float = 1.2
    squeezed: float = 0.6
    k0: float = 3.2
    half: float = 5.0

    def packet(self, sigma: float) -> Packet:
        return Packet(sigma=sigma, k0=self.k0)


HELIX = Helix()


# ---------------------------------------------------------------------------
# Scene 12 — the single slit (illustrative units: wavelength 1)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Slit:
    year: int = 1961                     # Claus Jönsson, Tübingen: electron single- and multi-slit diffraction
    wavelength: float = 1.0
    widths: tuple[float, ...] = (5.0, 2.0)   # wide, narrow (in wavelengths)
    distance: float = 6.0                # slit → screen (world units)
    screen_half: float = 4.6
    hits_per_case: int = 420
    beam_half_height: float = 0.9

    def first_zero(self, a: float) -> float:
        """sin θ₁ = λ / a."""
        return self.wavelength / a

    def angle(self, a: float) -> float:
        return math.asin(self.first_zero(a))

    def spot(self, a: float) -> float:
        """Where the first dark band sits on the screen: y = D tan θ₁."""
        return self.distance * math.tan(self.angle(a))

    def intensity(self, a: float, theta):
        b = math.pi * a * np.sin(np.asarray(theta, dtype=float)) / self.wavelength
        return np.sinc(b / math.pi) ** 2

    def hits(self, a: float, seed: int) -> np.ndarray:
        """Seeded (n, 2) array of (y across, h along the slit) on the screen, sampled from the pattern."""
        rng = np.random.default_rng(seed + int(a * 10))
        out = []
        limit = math.atan(self.screen_half / self.distance)
        while len(out) < self.hits_per_case:
            th = rng.uniform(-limit, limit)
            if rng.uniform() < self.intensity(a, th):
                out.append((self.distance * math.tan(th), rng.uniform(-self.beam_half_height, self.beam_half_height)))
        return np.array(out)

    def spread(self, a: float, seed: int) -> float:
        return float(np.std(self.hits(a, seed)[:, 0]))


SLIT = Slit()


# ---------------------------------------------------------------------------
# Scene 13 — identical electrons, two piles of results (ħ = 1)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Piles:
    count: int = 360
    sigma: float = 1.0
    bins: int = 13
    half_range_x: float = 3.6

    @property
    def packet(self) -> Packet:
        return Packet(sigma=self.sigma)

    @property
    def dx(self) -> float:
        return self.packet.dx

    @property
    def dp(self) -> float:          # ħ = 1 in these units: Δp = ħ Δk
        return self.packet.dk

    @property
    def product(self) -> float:
        return self.dx * self.dp

    def positions(self, seed: int) -> np.ndarray:
        return np.random.default_rng(seed + 31).normal(0.0, self.dx, self.count)

    def momenta(self, seed: int) -> np.ndarray:
        return np.random.default_rng(seed + 37).normal(0.0, self.dp, self.count)


PILES = Piles()


# ---------------------------------------------------------------------------
# Scene 14 — everyday objects and the electron (real SI values)
# ---------------------------------------------------------------------------


def min_speed_spread(mass: float, dx: float) -> float:
    """Δv ≥ ħ / (2 m Δx), m/s."""
    return HBAR / (2 * mass * dx)


@dataclass(frozen=True)
class Everyday:
    ball_mass: float = 0.160          # kg: a cricket ball (Laws of Cricket: 155.9–163 g)
    ball_dx: float = 1e-6             # m: one micrometre
    atom: float = 1e-10               # m: one atom across (0.1 nm)
    electron_dx: float = 1e-10        # m: an atom-sized region
    parker: float = 191.7e3           # m/s: Parker Solar Probe, 24 Dec 2024 (NASA)

    @property
    def ball_dv(self) -> float:
        return min_speed_spread(self.ball_mass, self.ball_dx)

    @property
    def drift_years(self) -> float:
        return self.atom / self.ball_dv / YEAR

    @property
    def electron_dv(self) -> float:
        return min_speed_spread(M_E, self.electron_dx)

    @property
    def parker_ratio(self) -> float:
        return self.electron_dv / self.parker

    @property
    def mass_ratio(self) -> float:
        return M_P / M_E

    @property
    def proton_dv(self) -> float:
        return min_speed_spread(M_P, self.electron_dx)

    @property
    def textbook_form(self) -> float:
        """h / 4π is ħ / 2: the NCERT form of the bound."""
        return H / (4 * math.pi)


EVERYDAY = Everyday()


# ---------------------------------------------------------------------------
# Scene 15 — the synthesis table: (picture in words, name / formula)
# ---------------------------------------------------------------------------

SYNTHESIS: list[tuple[str, str]] = [
    ("a perfect wave: sharp p, nowhere", r"\lambda = \frac{h}{p}"),
    ("many waves build a packet", r"\text{Fourier transform}"),
    ("square the wave: the chances", r"|\psi(x)|^2"),
    ("narrow in x, wide in k", r"\Delta x\,\Delta k \ge \tfrac{1}{2}"),
    ("with de Broglie: Heisenberg", r"\Delta x\,\Delta p \ge \tfrac{\hbar}{2}"),
]


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def verify() -> list[str]:
    fails: list[str] = []

    def ok(cond: bool, msg: str) -> None:
        if not cond:
            fails.append(msg)

    ok(abs(HBAR - 1.054571817e-34) < 1e-42, "ħ = h / 2π")
    # A Gaussian packet reaches the floor exactly; the FFT agrees with the closed form.
    for s in (0.5, 1.0, 2.0):
        sx, sk = Packet(sigma=s).numeric_spreads()
        ok(abs(sx - s) < 1e-6 and abs(sk - 1 / (2 * s)) < 1e-4, f"Gaussian σ={s}: Δx, Δk from FFT")
    ok(all(abs(p.product - 0.5) < 1e-12 for p in TRADE.cases), "trade-off: Δx Δk = ½ for every case")
    ok([p.dk for p in TRADE.cases] == [0.25, 0.5, 1.0], "trade-off: Δk = ¼, ½, 1")
    # Other shapes sit above the floor.
    b, t, two = SHAPES.products
    ok(abs(b - 0.5) < 1e-6, "bell product 0.50")
    ok(abs(t - math.sqrt(0.3)) < 2e-3, "tent product √0.3 ≈ 0.55")
    ok(1.45 < two < 1.55, "two bumps ≈ 1.5")
    # de Broglie, NCERT: λ = 1.227/√V nm.
    ok(abs(DEBROGLIE.wavelength_nm - 1.2264 / math.sqrt(DEBROGLIE.volts)) < 1e-4, "λ(100 V) = 0.123 nm")
    ok(abs(DEBROGLIE.schematic_wavelength(2) - DEBROGLIE.schematic_wavelength(1) / 2) < 1e-12, "double p, half λ")
    # Beats: halving the gap doubles the lump.
    ok(abs(BEATS.lump(BEATS.gaps[1]) - 2 * BEATS.lump(BEATS.gaps[0])) < 1e-12, "beats: closer → longer lumps")
    # Packet build: repeats move out of the view; the 40-wave sum is clean.
    ok(BUILD.repeat(3) < BUILD.half_view and BUILD.repeat(4) < BUILD.half_view, "3 and 4 waves: repeats in view")
    ok(BUILD.repeat(10) > 2 * BUILD.half_view, "10 waves: no repeat in view")
    ok(BUILD.far_ratio(40) < 0.04 < 0.15 < BUILD.far_ratio(10), "40 waves: the far lumps vanish (10 still ripple)")
    ok(BUILD.far_ratio(3) > 0.9, "3 waves: a second lump as big as the first")
    ok(BUILD.packet_match() < 0.03, "40 waves: the sum is the Gaussian packet")
    # Everyday numbers.
    E = EVERYDAY
    ok(abs(E.electron_dv - 5.788e5) < 1e3, "electron in 0.1 nm: Δv ≈ 5.8 × 10⁵ m/s")
    ok(abs(E.ball_dv - 3.30e-28) < 1e-30, "cricket ball: Δv ≈ 3.3 × 10⁻²⁸ m/s")
    ok(9.0e9 < E.drift_years < 1.0e10, "ball drifts one atom in ≈ 10 billion years")
    ok(abs(E.parker_ratio - 3.0) < 0.1, "electron ≈ 3 × Parker Solar Probe")
    ok(abs(E.proton_dv - E.electron_dv / E.mass_ratio) < 1e-9 and abs(E.proton_dv - 315.2) < 0.5, "proton: 315 m/s")
    ok(abs(E.textbook_form - HBAR / 2) < 1e-48, "h/4π = ħ/2")
    # Slit: narrower → wider.
    S = SLIT
    ok(S.spot(S.widths[1]) > 2 * S.spot(S.widths[0]), "slit: narrow pattern more than twice as wide")
    ok(S.spot(S.widths[1]) < S.screen_half, "slit: narrow first zero still on the screen")
    ok(S.spread(S.widths[1], 1) > S.spread(S.widths[0], 1), "slit: sampled hits spread wider")
    # Sound: a short click has a far wider spectrum.
    ok(SOUND.width(SOUND.click_sigma) > 100 * SOUND.width(SOUND.long_sigma), "click spectrum ≫ note spectrum")
    ok(WIFI.ratio == WIFI.pulses[1] / WIFI.pulses[0], "Wi-Fi: pulses per window scale with channel width")
    ok(abs(WIFI.pulse_sigma(0) / WIFI.pulse_sigma(1) - WIFI.ratio) < 1e-12, "Wi-Fi: pulse length ∝ 1/width")
    # Piles: the state's product is the floor.
    ok(abs(PILES.product - 0.5) < 1e-12, "piles: Δx Δp = ħ/2")
    return fails


def main() -> int:
    fails = verify()
    for f in fails:
        print("FAIL:", f)
    print(f"uncertainty_models: {'OK' if not fails else f'{len(fails)} FAILED'}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
