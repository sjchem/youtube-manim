"""Synthesize the lesson's sounds from the model into ``assets/sounds/*.wav``.

Every sound is built from ``utils.uncertainty_models``: the piano-like note of
scene 02 (``NOTE``: three simple waves with a decay), the two out-of-tune
strings of scene 05 (``BEATS``: 6 beats a second, then 2 after tuning), and the
long note and short click of scene 09 (``SOUND``) — the very signals whose
spectra scene 09 draws. Scenes add them with ``uncertainty_props.play_tone``
during real renders only.

    python -m utils.tones          # writes the WAV files (deterministic)
"""

from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

from utils import uncertainty_models as um

RATE = 44100
OUT = Path(__file__).resolve().parent.parent / "assets" / "sounds"


def _envelope(n: int, attack: float = 0.02, release: float = 0.25) -> np.ndarray:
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


def piano(seconds: float = 2.6) -> np.ndarray:
    N = um.NOTE
    t = np.arange(int(seconds * RATE)) / RATE
    s = sum(N.part(k, N.f0 * t) for k in range(len(N.harmonics)))
    return s * np.exp(-1.6 * t) * _envelope(len(t), 0.005, 0.2)


def beats(gap: float, seconds: float = 3.0) -> np.ndarray:
    B = um.BEATS
    t = np.arange(int(seconds * RATE)) / RATE
    s = np.sin(um.TAU * B.tone_f * t) + np.sin(um.TAU * (B.tone_f + gap) * t)
    return s * _envelope(len(t), 0.05, 0.4)


def build() -> list[Path]:
    S, B = um.SOUND, um.BEATS
    paths = [_write("piano", piano(), peak=0.5)]
    for name, gap in zip(("beats_wide", "beats_tuned"), B.tone_gaps):
        paths.append(_write(name, beats(gap), peak=0.45))
    paths.append(_write("long_note", S.signal(S.long_sigma, 2.4), peak=0.45))
    paths.append(_write("click", S.signal(S.click_sigma, 0.4), peak=0.6))
    return paths


def main() -> int:
    for path in build():
        print("wrote", path.relative_to(OUT.parent.parent))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
