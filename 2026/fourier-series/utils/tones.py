"""Synthesize the lesson's tones from the model into ``assets/sounds/*.wav``.

Every tone is built from ``utils.fourier_models`` (the chord's 220 Hz
fundamental and its 1×, 3×, 5× harmonics; the illustrative flute and clarinet
recipes), so what the viewer hears is the same recipe the screen draws.
Scenes add them with ``fourier_props.play_tone`` during real renders only.

    python -m utils.tones          # writes the WAV files (deterministic)
"""

from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

from utils import fourier_models as fm

RATE = 44100
OUT = Path(__file__).resolve().parent.parent / "assets" / "sounds"


def _envelope(n: int, attack: float = 0.04, release: float = 0.25) -> np.ndarray:
    env = np.ones(n)
    a, r = int(attack * RATE), int(release * RATE)
    env[:a] = np.linspace(0, 1, a)
    env[-r:] = np.linspace(1, 0, r) ** 1.5
    return env


def _write(name: str, signal: np.ndarray, peak: float = 0.5) -> Path:
    signal = signal / np.max(np.abs(signal)) * peak
    data = (signal * 32767).astype("<i2")
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{name}.wav"
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(data.tobytes())
    return path


def recipe_signal(f0: float, recipe, seconds: float) -> np.ndarray:
    t = np.arange(int(seconds * RATE)) / RATE
    s = sum(float(a) * np.sin(fm.TAU * n * f0 * t) for n, a in recipe)
    return s * _envelope(len(t))


def build() -> list[Path]:
    C, T = fm.CHORD, fm.TIMBRE
    paths = []
    for n in C.harmonics:
        # The single tones are played at equal loudness so each can be heard.
        paths.append(_write(f"tone_{n}", recipe_signal(C.f0, [(n, 1.0)], 2.0), peak=0.42))
    paths.append(_write("mix", recipe_signal(C.f0, list(zip(C.harmonics, C.sizes)), 3.0), peak=0.5))
    paths.append(_write("flute", recipe_signal(T.f0, T.flute, 2.2), peak=0.5))
    paths.append(_write("clarinet", recipe_signal(T.f0, T.clarinet, 2.2), peak=0.5))
    return paths


def main() -> int:
    for path in build():
        print("wrote", path.relative_to(OUT.parent.parent))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
