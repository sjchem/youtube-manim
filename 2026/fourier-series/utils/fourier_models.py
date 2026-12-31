"""The mathematics behind every picture and every spoken number in the lesson.

No Manim here. Each worked example and each real-world example is a small
frozen dataclass: its givens are fields, everything the screen shows is a
property, and ``verify()`` re-derives the textbook results. Scenes, the
spoken-number checker (``utils.fourier_data``) and the visual-contract audit
all read from this one module, so the picture, the voice and the model cannot
disagree.

Conventions used everywhere:

* time is measured in **cycles**: one full repeat of a pattern is t ∈ [0, 1),
  so a clock with speed n turns n times per cycle and ω₀ = 2π per cycle;
* a **clock** is the complex number c·e^{2πi n t}: its length |c| is the size,
  its angle arg c the starting angle, and n (an integer) the speed; negative
  n turns clockwise;
* a real wave is the **height** (imaginary part) of a clock chain, so
  a·sin(2π n t) is the shadow of a clock of size a starting at angle 0.

Run ``python -m utils.fourier_models`` to execute every check.
"""

from __future__ import annotations

import cmath
import math
from dataclasses import dataclass, field
from fractions import Fraction
from functools import cached_property
from pathlib import Path

import numpy as np

TAU = 2.0 * math.pi
PROJECT_ROOT = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------------------
# Clocks
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Clock:
    """One rotating arrow: speed n (turns per cycle), size and starting angle."""

    n: int
    size: float
    phase: float = 0.0

    @property
    def c(self) -> complex:
        """The clock's coefficient: its arrow at t = 0."""
        return self.size * cmath.exp(1j * self.phase)

    def at(self, t):
        """Arrow at time t (cycles); works on numpy arrays."""
        return self.c * np.exp(1j * TAU * self.n * np.asarray(t, dtype=float))


def chain(clocks, t: float) -> list[complex]:
    """Joints of the clocks placed tip to tail at time t: [0, c₁, c₁+c₂, …]."""
    joints = [0j]
    for clock in clocks:
        joints.append(joints[-1] + complex(clock.at(t)))
    return joints


def tip(clocks, t):
    """Where the last tip is at time(s) t."""
    t = np.asarray(t, dtype=float)
    return sum(clock.at(t) for clock in clocks)


def in_camera(z, t, m: float):
    """A position z seen by a camera turning m times per cycle (counterclockwise)."""
    return np.asarray(z) * np.exp(-1j * TAU * m * np.asarray(t, dtype=float))


def lock_average(clocks, m: int, samples: int) -> complex:
    """Average of the tip's snapshots in the camera turning m times per cycle."""
    t = np.arange(samples) / samples
    return complex(np.mean(in_camera(tip(clocks, t), t, m)))


# ---------------------------------------------------------------------------
# The opening chord: three tones that are secretly 1×, 3×, 5× clocks
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Chord:
    """The mystery sound of scenes 01, 04, 06–09 and 16.

    Three sine tones at 1×, 3× and 5× a 220 Hz fundamental (A3), with sizes
    1, 1/3 and 1/5 and no head start. Those sizes are the first three terms of
    the square-wave recipe that scene 10 completes."""

    f0: float = 220.0
    harmonics: tuple[int, ...] = (1, 3, 5)
    sizes: tuple[Fraction, ...] = (Fraction(1), Fraction(1, 3), Fraction(1, 5))
    samples: int = 24          # snapshots per cycle in the averaging of scene 07
    locks: tuple[int, ...] = (1, 2, 3, 5)   # camera speeds tried in scene 06

    @property
    def clocks(self) -> tuple[Clock, ...]:
        return tuple(Clock(n, float(a)) for n, a in zip(self.harmonics, self.sizes))

    def hz(self, index: int) -> float:
        return self.f0 * self.harmonics[index]

    def part(self, index: int, t):
        n, a = self.harmonics[index], float(self.sizes[index])
        return a * np.sin(TAU * n * np.asarray(t, dtype=float))

    def wave(self, t):
        return sum(self.part(k, t) for k in range(len(self.harmonics)))

    def size_of(self, n: int) -> float:
        return float(self.sizes[self.harmonics.index(n)]) if n in self.harmonics else 0.0

    def relative_speed(self, n: int, m: int) -> int:
        """How many turns per cycle clock n makes in the camera turning m times."""
        return n - m

    def lock(self, m: int) -> complex:
        return lock_average(self.clocks, m, self.samples)

    def spinner_average(self, n: int, m: int) -> complex:
        """Average of one clock's snapshots in the m-camera (0 unless n = m)."""
        clock = next(c for c in self.clocks if c.n == n)
        t = np.arange(self.samples) / self.samples
        return complex(np.mean(in_camera(clock.at(t), t, m)))

    def project(self, m: int, samples: int = 4096) -> float:
        """Average of (sound × sin(2π m t)) over one cycle (scene 08)."""
        t = (np.arange(samples) + 0.5) / samples
        return float(np.mean(self.wave(t) * np.sin(TAU * m * t)))

    def b(self, m: int, samples: int = 4096) -> float:
        """Textbook sine coefficient: multiply by the matching sine, average, double."""
        return 2.0 * self.project(m, samples)


CHORD = Chord()

# Scene 09: an illustrative coefficient c_n (size 1, starting angle 0.65 rad), and
# a mirror pair of clocks turning opposite ways whose sum only moves up and down:
# ½e^{2πit} − ½e^{−2πit} = i sin 2πt.
EXAMPLE_CLOCK = Clock(1, 1.0, 0.65)
MIRROR = (Clock(1, 0.5, 0.0), Clock(-1, 0.5, math.pi))
# Scene 09's radio (illustrative): three stations' waves, in turns per drawn window; the set tunes to one.
RADIO_STATIONS = (5, 8, 12)
RADIO_TUNED = 8


def product_average(n: int, m: int, samples: int = 4096) -> float:
    """Average of sin(2π n t)·sin(2π m t) over a cycle: 0 if n ≠ m, ½ if n = m."""
    t = (np.arange(samples) + 0.5) / samples
    return float(np.mean(np.sin(TAU * n * t) * np.sin(TAU * m * t)))


# ---------------------------------------------------------------------------
# Scene 02: a jagged repeating pattern built from smooth waves
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Sawtooth:
    """sin 2πt + sin 4πt/2 + sin 6πt/3 + … = (π/2)(1 − 2t) on 0 < t < 1: a falling sawtooth."""

    terms: int = 14

    def target(self, t):
        t = np.mod(np.asarray(t, dtype=float), 1.0)
        return np.where(t > 1e-12, math.pi / 2 * (1 - 2 * t), 0.0)

    def partial(self, terms: int, t):
        t = np.asarray(t, dtype=float)
        return sum(np.sin(TAU * n * t) / n for n in range(1, terms + 1))


SAW = Sawtooth()


# ---------------------------------------------------------------------------
# Scene 03: a clock and its shadow
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Shadow:
    """The three settings of one clock, and a real wheel.

    The London Eye: a 120 m diameter wheel (135 m to the top) that turns once
    in about 30 minutes (londoneye.com). Its capsule's height is a sine wave in
    time (radius rounded to the wheel's, the capsules hang slightly outside)."""

    sizes: tuple[float, float] = (1.0, 1.6)           # amplitude knob
    speeds: tuple[int, int] = (1, 2)                  # frequency knob
    head_start: float = math.pi / 2                   # phase knob: a quarter turn
    eye_radius_m: int = 60
    eye_turn_min: int = 30
    helix_turns: int = 3                              # turns shown along the time axis in 3D

    @property
    def quarter_turn_fraction(self) -> float:
        return self.head_start / TAU

    def height(self, t, size: float = 1.0, speed: int = 1, phase: float = 0.0):
        return size * np.sin(TAU * speed * np.asarray(t, dtype=float) + phase)

    def eye_height(self, minutes):
        """Capsule height above the hub (m), starting level with the hub, going up."""
        return self.eye_radius_m * np.sin(TAU * np.asarray(minutes, dtype=float) / self.eye_turn_min)


SHADOW = Shadow()


# ---------------------------------------------------------------------------
# Scene 04: superposition and timbre (illustrative recipes)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Timbre:
    """Two illustrative instrument-like recipes on the same 220 Hz note.

    A flute's tone is close to a pure sine with weak upper harmonics; a
    clarinet's low register is rich in odd harmonics. The sizes are
    illustrative, not measurements."""

    f0: float = 220.0
    flute: tuple[tuple[int, float], ...] = ((1, 1.0), (2, 0.22), (3, 0.08))
    clarinet: tuple[tuple[int, float], ...] = ((1, 1.0), (3, 0.62), (5, 0.38), (7, 0.2))

    def wave(self, recipe, t):
        t = np.asarray(t, dtype=float)
        return sum(a * np.sin(TAU * n * t) for n, a in recipe)

    def period_s(self) -> float:
        return 1.0 / self.f0


TIMBRE = Timbre()


# ---------------------------------------------------------------------------
# Scene 05: the strobe and the fan
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Fan:
    turns_per_s: float = 10.0
    flashes_matched: float = 10.0
    flashes_slow: float = 9.5
    blades: int = 3
    slow_motion: float = 10.0   # the screen shows the fan ten times slower than life (labelled)

    def angle(self, seconds) -> np.ndarray:
        """True blade angle (radians, counterclockwise)."""
        return TAU * self.turns_per_s * np.asarray(seconds, dtype=float)

    def seen(self, seconds: float, flashes: float) -> float:
        """Angle shown under a strobe: the blades as caught by the latest flash."""
        last = math.floor(seconds * flashes + 1e-9) / flashes
        return float(self.angle(last))

    def creep(self, flashes: float) -> float:
        """Apparent forward turns per second under a strobe of ``flashes`` per second."""
        per_flash = self.turns_per_s / flashes
        return (per_flash - round(per_flash)) * flashes

    def in_camera(self, seconds, camera_turns_per_s: float):
        return TAU * (self.turns_per_s - camera_turns_per_s) * np.asarray(seconds, dtype=float)


FAN = Fan()


# ---------------------------------------------------------------------------
# Scene 08: a wave is an arrow
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Arrow2D:
    across: int = 3
    up: int = 2

    @property
    def vector(self) -> np.ndarray:
        return np.array([self.across, self.up], dtype=float)

    def project(self, direction) -> float:
        d = np.asarray(direction, dtype=float)
        return float(self.vector @ d / np.linalg.norm(d))


ARROW = Arrow2D()


# ---------------------------------------------------------------------------
# Scenes 10–11: the square wave and Gibbs
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Square:
    """sin t + sin 3t/3 + sin 5t/5 + … (t in cycles): a square wave of height π/4.

    Its top step (0 < t < ½) sits at π/4, its bottom at −π/4, so the jump is
    π/2. Scaling by 4/π gives the textbook square wave of height 1."""

    cases: tuple[int, ...] = (1, 5, 20, 100)         # odd harmonics used, scene 10
    gibbs_cases: tuple[int, ...] = (5, 20, 100)      # scene 11
    middle: float = 0.25                             # the middle of the top step
    challenge_terms: int = 6                         # partial sums shown at the middle

    @property
    def height(self) -> float:
        return math.pi / 4

    @property
    def jump(self) -> float:
        return 2 * self.height

    def target(self, t):
        t = np.mod(np.asarray(t, dtype=float), 1.0)
        return np.where(t < 0.5, self.height, -self.height) * (np.abs(np.sin(TAU * t)) > 1e-12)

    @staticmethod
    def harmonic(k: int) -> int:
        """The k-th odd harmonic (k = 0 → 1, k = 1 → 3, …)."""
        return 2 * k + 1

    def term(self, k: int, t):
        n = self.harmonic(k)
        return np.sin(TAU * n * np.asarray(t, dtype=float)) / n

    def partial(self, terms: int, t):
        t = np.asarray(t, dtype=float)
        out = np.zeros_like(t)
        for k in range(terms):
            out = out + self.term(k, t)
        return out

    def at_middle(self, terms: int) -> float:
        """1 − 1/3 + 1/5 − … with ``terms`` terms (the value at t = ¼)."""
        return float(sum((-1) ** k / (2 * k + 1) for k in range(terms)))

    def at_jump(self, terms: int) -> float:
        return float(self.partial(terms, 0.0))

    def peak_time(self, terms: int) -> float:
        """First maximum after the jump: S′ = sin(4πNt)/(2 sin 2πt) first vanishes at t = 1/(4N)."""
        return 1.0 / (4 * terms)

    def peak(self, terms: int) -> float:
        return float(self.partial(terms, self.peak_time(terms)))

    def overshoot(self, terms: int) -> float:
        """Peak above the step, as a fraction of the jump."""
        return (self.peak(terms) - self.height) / self.jump

    @property
    def gibbs_limit(self) -> float:
        """(Si(π)/2 − π/4)/(π/2): the overshoot as the number of terms grows without bound."""
        si_pi = _sine_integral(math.pi)
        return (si_pi / 2 - self.height) / self.jump

    def overshoot_percent(self, terms: int) -> int:
        return round(100 * self.overshoot(terms))


def _sine_integral(x: float, steps: int = 20000) -> float:
    s = np.linspace(0.0, x, steps + 1)
    f = np.sinc(s / math.pi)            # sin(s)/s with the limit 1 at 0
    return float(np.trapezoid(f, s))


SQUARE = Square()


@dataclass(frozen=True)
class Ringing:
    """Scene 11's cousin of the overshoot (illustrative): a bright square on a
    dark ground, rebuilt from only its lowest 2D frequencies. Ripples appear
    beside every edge — the 'ringing' of heavily compressed pictures."""

    size: int = 72
    half: int = 17          # half-width of the bright square, pixels
    keep: int = 9           # frequencies kept along each axis: |k| ≤ keep

    @property
    def original(self) -> np.ndarray:
        y, x = np.mgrid[:self.size, :self.size] - self.size / 2
        return ((np.abs(x) <= self.half) & (np.abs(y) <= self.half)).astype(float)

    @property
    def rebuilt(self) -> np.ndarray:
        spectrum = np.fft.fft2(self.original)
        k = np.fft.fftfreq(self.size) * self.size
        mask = (np.abs(k)[:, None] <= self.keep) & (np.abs(k)[None, :] <= self.keep)
        return np.real(np.fft.ifft2(spectrum * mask))

    def shown(self, image: np.ndarray) -> np.ndarray:
        """Brightness for the screen: 0 → 0.12, 1 → 0.78, so overshoots stay visible."""
        return np.clip(0.12 + 0.66 * image, 0, 1)

    @property
    def overshoot(self) -> float:
        return float(self.rebuilt.max() - 1.0)

    @property
    def undershoot(self) -> float:
        return float(-self.rebuilt.min())


RINGING = Ringing()


# ---------------------------------------------------------------------------
# Scenes 01, 12, 13: drawing a music symbol with clocks
# ---------------------------------------------------------------------------


def _glyph_outline(char: str, family: str) -> np.ndarray:
    """The single closed outline of a font glyph, curves flattened finely."""
    from matplotlib.font_manager import FontProperties
    from matplotlib.path import Path as MPath
    from matplotlib.textpath import TextPath

    path = TextPath((0, 0), char, size=10, prop=FontProperties(family=family))
    pts: list[np.ndarray] = []
    current = None
    for verts, code in path.iter_segments(curves=True, simplify=False):
        verts = np.asarray(verts, dtype=float).reshape(-1, 2)
        if code == MPath.MOVETO:
            if pts:
                break                           # only the first contour
            current = verts[-1]
            pts.append(current)
        elif code == MPath.LINETO:
            for s in np.linspace(0, 1, 9)[1:]:
                pts.append(current + (verts[-1] - current) * s)
            current = verts[-1]
        elif code == MPath.CURVE3:
            c, e = verts
            for s in np.linspace(0, 1, 13)[1:]:
                pts.append((1 - s) ** 2 * current + 2 * (1 - s) * s * c + s ** 2 * e)
            current = e
        elif code == MPath.CURVE4:
            c1, c2, e = verts
            for s in np.linspace(0, 1, 17)[1:]:
                pts.append((1 - s) ** 3 * current + 3 * (1 - s) ** 2 * s * c1 + 3 * (1 - s) * s ** 2 * c2 + s ** 3 * e)
            current = e
        elif code == MPath.CLOSEPOLY:
            break
    return np.array(pts)


@dataclass(frozen=True)
class Drawing:
    """A closed outline (the beamed-quavers symbol ♫ from DejaVu Sans) as a
    periodic complex function z(t) = x(t) + i y(t), its clocks computed by the
    discrete version of the lock machine (an FFT of ``samples`` points taken
    evenly along the outline).

    Clocks are ordered by speed, slowest first: n = 1, −1, 2, −2, … (n = 0 is
    the fixed centre). ``stages`` are the clock counts of scene 12; layers
    split the clocks by |n| for scene 13."""

    char: str = "♫"
    family: str = "DejaVu Sans"
    samples: int = 1024
    height: float = 2.0                       # model units: the outline spans −1 … 1 vertically
    stages: tuple[int, ...] = (1, 5, 25, 100)
    low: int = 3                              # |n| ≤ 3: the slow layer
    mid: int = 15                             # 4 ≤ |n| ≤ 15: the middle layer
    fast: int = 50                            # 16 ≤ |n| ≤ 50: the fast layer
    keep_fraction: float = 0.99               # "almost all of it" for the compression line

    @cached_property
    def outline(self) -> np.ndarray:
        """Evenly spaced complex points round the outline, centred, counterclockwise."""
        raw = _glyph_outline(self.char, self.family)
        z = raw[:, 0] + 1j * raw[:, 1]
        if abs(z[0] - z[-1]) < 1e-9:
            z = z[:-1]
        seg = np.abs(np.diff(np.append(z, z[0])))
        s = np.concatenate([[0.0], np.cumsum(seg)])
        even = np.linspace(0.0, s[-1], self.samples, endpoint=False)
        closed = np.append(z, z[0])
        out = np.interp(even, s, closed.real) + 1j * np.interp(even, s, closed.imag)
        # Counterclockwise orientation (positive signed area).
        area = 0.5 * np.sum(out.real * np.roll(out.imag, -1) - np.roll(out.real, -1) * out.imag)
        if area < 0:
            out = out[::-1]
        span = out.imag.max() - out.imag.min()
        out = (out - complex((out.real.max() + out.real.min()) / 2, (out.imag.max() + out.imag.min()) / 2))
        return out * (self.height / span)

    @cached_property
    def coefficients(self) -> dict[int, complex]:
        """c_n = average of z(t)·e^{−2πi n t} over the samples (the lock machine, discretely)."""
        z = self.outline
        fft = np.fft.fft(z) / len(z)
        freqs = np.fft.fftfreq(len(z), d=1.0 / len(z)).astype(int)
        return {int(n): complex(c) for n, c in zip(freqs, fft)}

    @property
    def centre(self) -> complex:
        return self.coefficients[0]

    def order(self, count: int) -> list[int]:
        """The first ``count`` clock speeds, slowest first: 1, −1, 2, −2, …"""
        out = []
        k = 1
        while len(out) < count:
            out.append(k)
            if len(out) < count:
                out.append(-k)
            k += 1
        return out

    def clocks(self, count: int) -> list[Clock]:
        return [Clock(n, abs(self.coefficients[n]), cmath.phase(self.coefficients[n])) for n in self.order(count)]

    def band(self, lo: int, hi: int) -> list[Clock]:
        """Clocks with lo ≤ |n| ≤ hi, slowest first."""
        return [c for c in self.clocks(2 * hi) if lo <= abs(c.n) <= hi]

    @property
    def layers(self) -> dict[str, list[Clock]]:
        return {"slow": self.band(1, self.low), "middle": self.band(self.low + 1, self.mid),
                "fast": self.band(self.mid + 1, self.fast)}

    def rebuild(self, clocks, t, with_centre: bool = True):
        return (self.centre if with_centre else 0) + tip(clocks, t)

    def error(self, count: int) -> float:
        """Mean distance between the outline and its rebuild from ``count`` clocks (model units)."""
        t = np.arange(self.samples) / self.samples
        return float(np.mean(np.abs(self.rebuild(self.clocks(count), t) - self.outline)))

    @cached_property
    def energy_order(self) -> list[int]:
        """All non-centre clocks, biggest first."""
        ns = [n for n in self.coefficients if n != 0]
        return sorted(ns, key=lambda n: -abs(self.coefficients[n]))

    def energy_share(self, count: int) -> float:
        """Share of the drawing's wiggle (squared sizes, Parseval) held by the biggest ``count`` clocks."""
        total = sum(abs(self.coefficients[n]) ** 2 for n in self.energy_order)
        kept = sum(abs(self.coefficients[n]) ** 2 for n in self.energy_order[:count])
        return kept / total

    @property
    def keep_count(self) -> int:
        """The fewest biggest clocks holding ``keep_fraction`` of the wiggle, rounded up to a ten."""
        for count in range(1, len(self.energy_order) + 1):
            if self.energy_share(count) >= self.keep_fraction:
                return int(math.ceil(count / 10) * 10)
        return len(self.energy_order)

    @property
    def total_clocks(self) -> int:
        return self.samples


DRAWING = Drawing()


# ---------------------------------------------------------------------------
# Scene 14: heat in a ring (Fourier's own problem)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class HeatRing:
    """A thin insulated metal ring, top half at 100 °C and bottom half at 0 °C.

    Around the ring the temperature is 50 °C plus a square wave of height 50.
    Each odd harmonic n of it fades as e^{−n² s}, where s = κt/R² is the
    dimensionless time; the picture uses illustrative times."""

    hot: int = 100
    cold: int = 0
    terms: int = 60
    snapshots: tuple[float, ...] = (0.0, 0.004, 0.03, 0.25, 4.0)
    shown_harmonics: tuple[int, ...] = (1, 3, 5, 7)

    @property
    def mean(self) -> float:
        return (self.hot + self.cold) / 2

    @property
    def swing(self) -> float:
        return (self.hot - self.cold) / 2

    def amplitude(self, n: int, s: float = 0.0) -> float:
        """Size of harmonic n of the temperature (°C) at time s: (4/π)(swing/n)·e^{−n² s}."""
        if n % 2 == 0:
            return 0.0
        return 4 / math.pi * self.swing / n * math.exp(-n * n * s)

    def fade_rate(self, n: int) -> int:
        """How many times faster harmonic n fades than the first."""
        return n * n

    def temperature(self, angle, s: float):
        """°C at an angle round the ring (radians, 0 at the right, counterclockwise)."""
        angle = np.asarray(angle, dtype=float)
        out = np.full_like(angle, self.mean)
        for k in range(self.terms):
            n = 2 * k + 1
            out = out + self.amplitude(n, s) * np.sin(n * angle)
        return out


HEAT = HeatRing()


# ---------------------------------------------------------------------------
# Scene 15: a picture and its waves; a quantum wave packet
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Picture:
    """A 64 × 64 grey picture: a ringed planet, a crescent shadow and pin-point
    stars. Its 2D cosine-wave ingredients (a DCT, JPEG's cousin of the Fourier
    series) are kept in a k × k block of the slowest waves.

    Fractions kept: (k/64)² = 1/4, 1/16, 1/64."""

    size: int = 64
    keeps: tuple[int, ...] = (32, 16, 8)
    seed: int = 20261217
    stars: int = 26

    @cached_property
    def stars_at(self) -> np.ndarray:
        rng = np.random.default_rng(self.seed)
        pts = []
        while len(pts) < self.stars:
            r, c = rng.integers(2, self.size - 2, size=2)
            y, x = (r - 30) / 20, (c - 34) / 20
            if (x * x + y * y) > 1.25 and abs(y - 0.3 * x) > 0.3:
                pts.append((int(r), int(c)))
        return np.array(pts)

    @cached_property
    def image(self) -> np.ndarray:
        n = self.size
        yy, xx = np.mgrid[0:n, 0:n].astype(float)
        cx, cy, r = 34.0, 30.0, 14.0
        d = np.hypot(xx - cx, yy - cy)
        img = np.full((n, n), 0.06)
        planet = d < r
        shade = np.clip(0.95 - 0.6 * ((xx - cx + 6) ** 2 + (yy - cy + 6) ** 2) ** 0.5 / (2 * r), 0.25, 0.95)
        img[planet] = shade[planet]
        # A tilted ring: an ellipse band, drawn in front of the planet's lower half only.
        u = (xx - cx) * math.cos(0.32) + (yy - cy) * math.sin(0.32)
        v = -(xx - cx) * math.sin(0.32) + (yy - cy) * math.cos(0.32)
        e = (u / 25.0) ** 2 + (v / 6.5) ** 2
        band = (e > 0.72) & (e < 1.0)
        front = (v > 0) | ~planet
        img[band & front] = 0.78
        for r_, c_ in self.stars_at:
            img[r_, c_] = 1.0
        return img

    def coefficients(self) -> np.ndarray:
        from scipy.fft import dctn
        return dctn(self.image, norm="ortho")

    def keep(self, k: int) -> np.ndarray:
        from scipy.fft import idctn
        coeff = self.coefficients().copy()
        coeff[k:, :] = 0
        coeff[:, k:] = 0
        return np.clip(idctn(coeff, norm="ortho"), 0, 1)

    def fraction(self, k: int) -> Fraction:
        return Fraction(k * k, self.size * self.size)

    def star_brightness(self, k: int) -> float:
        img = self.keep(k)
        return float(np.mean([img[r, c] for r, c in self.stars_at]))

    def planet_match(self, k: int) -> float:
        """Correlation of the planet region with the original."""
        img = self.keep(k)
        n = self.size
        yy, xx = np.mgrid[0:n, 0:n]
        mask = np.hypot(xx - 34, yy - 30) < 14
        return float(np.corrcoef(img[mask], self.image[mask])[0, 1])

    @property
    def tile(self) -> int:
        return 8

    # Four of the 64 cosine patterns of an 8 × 8 tile, slowest to fastest (scene 15).
    basis_examples: tuple[tuple[int, int], ...] = ((0, 1), (1, 1), (2, 3), (7, 7))
    scan_row: int = 25          # the row whose brightness scene 15 plots (through the planet and a star)

    def basis(self, u: int, v: int) -> np.ndarray:
        """The (u, v) cosine pattern of an 8 × 8 tile, scaled to 0 … 1 for the screen."""
        k = np.arange(self.tile)
        cu = np.cos((2 * k + 1) * u * math.pi / (2 * self.tile))
        cv = np.cos((2 * k + 1) * v * math.pi / (2 * self.tile))
        return 0.5 + 0.5 * np.outer(cu, cv)


PICTURE = Picture()


@dataclass(frozen=True)
class Packet:
    """Waves of nearby speeds (around n₀ per cycle) with bell-shaped sizes.

    One wave fills the whole cycle; adding more speeds makes them cancel away
    from one place. A finite series repeats every cycle, so the screen shows
    one cycle; a single lonely packet needs the Fourier transform."""

    centre: int = 24
    spread: float = 4.0
    cases: tuple[int, ...] = (1, 5, 25)

    def speeds(self, count: int) -> list[int]:
        half = count // 2
        return list(range(self.centre - half, self.centre + half + 1))

    def weights(self, count: int) -> list[float]:
        return [math.exp(-0.5 * ((n - self.centre) / self.spread) ** 2) for n in self.speeds(count)]

    def wave(self, count: int, t):
        t = np.asarray(t, dtype=float)
        ws = self.weights(count)
        total = sum(w * np.cos(TAU * n * (t - 0.5)) for n, w in zip(self.speeds(count), ws))
        return total / sum(ws)

    def envelope(self, count: int, t):
        t = np.asarray(t, dtype=float)
        ws = self.weights(count)
        z = sum(w * np.exp(1j * TAU * (n - self.centre) * (t - 0.5)) for n, w in zip(self.speeds(count), ws))
        return np.abs(z) / sum(ws)

    def width(self, count: int) -> float:
        """Share of the cycle where the envelope is above one half."""
        t = np.linspace(0, 1, 4001)
        return float(np.mean(self.envelope(count, t) > 0.5))


PACKET = Packet()


# ---------------------------------------------------------------------------
# Scene 16: the synthesis table
# ---------------------------------------------------------------------------

SYNTHESIS: tuple[tuple[str, str], ...] = (
    ("a turning clock", r"a\sin(n\omega_0 t+\varphi)"),
    ("lock, then average", r"c_n=\tfrac{1}{T}\int_0^T f\,e^{-in\omega_0 t}\,dt"),
    ("add the clocks back", r"f(t)=\sum c_n e^{in\omega_0 t}"),
    ("odd sizes 1, 1/3, 1/5 …", r"\text{square wave, Gibbs }\approx 9\%"),
    ("slow vs fast clocks", r"\text{shape vs detail}"),
)


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def verify() -> list[str]:
    failures: list[str] = []

    def check(ok: bool, message: str) -> None:
        if not ok:
            failures.append(message)

    C = CHORD
    check([C.hz(k) for k in range(3)] == [220.0, 660.0, 1100.0], "chord pitches 220, 660, 1100 Hz")
    t = np.linspace(0, 1, 2001)
    check(np.allclose(np.imag(tip(C.clocks, t)), C.wave(t)), "the sound is the height of the clock chain")
    for m in (1, 2, 3, 4, 5, 6):
        check(abs(C.lock(m) - C.size_of(m)) < 1e-12, f"lock at {m} returns the hidden size")
        for n in C.harmonics:
            avg = C.spinner_average(n, m)
            want = float(C.size_of(n)) if n == m else 0.0
            check(abs(avg - want) < 1e-12, f"clock {n} in camera {m} averages to {want}")
    for m in range(1, 8):
        check(abs(C.b(m) - C.size_of(m)) < 1e-6, f"b_{m} of the sound")
    check(abs(C.project(3) - 1 / 6) < 1e-9 and abs(C.project(2)) < 1e-9, "sound × sin 3 → 1/6, × sin 2 → 0")
    check(abs(product_average(1, 3)) < 1e-9 and abs(product_average(3, 3) - 0.5) < 1e-9, "orthogonality")
    # The frozen clock really stands still in its camera.
    for m in (1, 3, 5):
        clock = next(c for c in C.clocks if c.n == m)
        seen = in_camera(clock.at(t), t, m)
        check(np.allclose(seen, clock.c), f"clock {m} frozen in camera {m}")

    # Sawtooth.
    check(abs(float(SAW.partial(3000, 0.3)) - float(SAW.target(0.3))) < 2e-3, "sawtooth series settles on the ramp")

    # Fan and strobe.
    F = FAN
    check(abs(F.creep(F.flashes_matched)) < 1e-12, "matched strobe freezes the fan")
    check(abs(F.creep(F.flashes_slow) - 0.5) < 1e-9, "slower strobe: creeps forward half a turn per second")
    check(np.allclose(np.mod(F.in_camera(np.linspace(0, 1, 50), F.turns_per_s), TAU), 0), "camera freezes the fan")

    # Square wave.
    S = SQUARE
    check(abs(S.at_jump(100)) < 1e-12, "midpoint at the jump")
    check(abs(S.partial(4000, 0.25) - S.height) < 1e-3, "the series settles on π/4 at the middle")
    check(abs(S.at_middle(200000) - math.pi / 4) < 1e-5, "Madhava–Leibniz series")
    mids = [S.at_middle(k) for k in range(1, S.challenge_terms + 1)]
    check(all((a - math.pi / 4) * (b - math.pi / 4) < 0 for a, b in zip(mids, mids[1:])), "partial sums alternate about π/4")
    dense = np.linspace(1e-5, 0.5 - 1e-5, 200001)
    for N in S.gibbs_cases:
        true_peak = float(S.partial(N, dense).max())
        check(abs(true_peak - S.peak(N)) < 2e-4, f"first peak is the maximum for N = {N}")
        check(S.overshoot_percent(N) == 9, f"about nine percent for N = {N}")
    check(abs(S.gibbs_limit - 0.0895) < 5e-4, "Gibbs limit ≈ 8.95 %")
    check(abs(S.peak_time(20) / S.peak_time(100) - 5) < 1e-12, "five times narrower from 20 to 100")

    # Drawing.
    D = DRAWING
    z = D.outline
    check(len(z) == D.samples, "outline sampled evenly")
    tt = np.arange(D.samples) / D.samples
    full = D.centre + sum(Clock(n, abs(c), cmath.phase(c)).at(tt) for n, c in D.coefficients.items() if n != 0)
    check(np.allclose(full, z, atol=1e-9), "all clocks rebuild the outline exactly")
    errors = [D.error(k) for k in D.stages]
    check(all(a > b for a, b in zip(errors, errors[1:])), "more clocks, closer drawing")
    check(errors[-1] < 0.02, "a hundred clocks: close (2 % of the height)")
    layers = D.layers
    check(sum(len(v) for v in layers.values()) == 2 * D.fast, "layers cover |n| ≤ 50 once")
    check(D.keep_count < 100, "the biggest few clocks hold almost all of it")

    # Heat.
    H = HEAT
    check(H.fade_rate(3) == 9 and H.fade_rate(5) == 25, "fade rates n²")
    ang = np.linspace(0, TAU, 721)
    early = H.temperature(ang, 1e-4)
    check(abs(float(early[180]) - H.hot) < 3 and abs(float(early[540]) - H.cold) < 3, "top hot, bottom cold")
    late = H.temperature(ang, H.snapshots[-1])
    check(float(np.ptp(late)) < 0.2 * float(np.ptp(H.temperature(ang, H.snapshots[2]))), "it flattens")
    check(abs(float(np.mean(H.temperature(ang, 0.3))) - H.mean) < 1e-6, "the average stays at 50 °C")

    # Picture.
    P = PICTURE
    check(P.fraction(32) == Fraction(1, 4) and P.fraction(16) == Fraction(1, 16) and P.fraction(8) == Fraction(1, 64),
          "kept fractions a quarter, one in sixteen, one in sixty-four")
    check(P.star_brightness(64) > 0.99, "all waves: the stars are intact")
    check(P.star_brightness(16) < 0.5 * P.star_brightness(32), "the stars fade first")
    check(P.planet_match(8) > 0.6, "the planet's broad shape survives")

    # Packet.
    K = PACKET
    widths = [K.width(c) for c in K.cases]
    check(widths[0] > 0.99 and widths[0] > widths[1] > widths[2], "more speeds, narrower packet")

    # Shadow.
    Sh = SHADOW
    check(abs(Sh.quarter_turn_fraction - 0.25) < 1e-12, "a quarter turn head start")
    check(abs(float(Sh.eye_height(Sh.eye_turn_min / 4)) - Sh.eye_radius_m) < 1e-9, "the capsule tops out a quarter turn in")
    return failures


def main() -> int:
    failures = verify()
    if failures:
        print("fourier_models: FAILED")
        for f in failures:
            print("  -", f)
        return 1
    S, D = SQUARE, DRAWING
    print(f"fourier_models: OK — Gibbs {[round(100 * S.overshoot(N), 2) for N in S.gibbs_cases]} % "
          f"(limit {100 * S.gibbs_limit:.2f} %), drawing errors {[round(D.error(k), 4) for k in D.stages]}, "
          f"keep {D.keep_count} of {D.total_clocks} clocks ({100 * D.energy_share(D.keep_count):.2f} %), "
          f"stars {[round(PICTURE.star_brightness(k), 2) for k in (64,) + PICTURE.keeps]}, "
          f"planet {[round(PICTURE.planet_match(k), 2) for k in PICTURE.keeps]}, "
          f"packet widths {[round(PACKET.width(c), 3) for c in PACKET.cases]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
