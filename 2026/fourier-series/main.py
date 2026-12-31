"""Command-line entry point for 'Fourier Series'.

Examples:
    python main.py list                 # scene list with timestamps
    python main.py chapters             # YouTube chapter markers
    python main.py preview 11           # fast 480p15 preview of one scene
    python main.py scene 11             # one scene at full quality (1080p30)
    python main.py preview all          # every scene as separate previews
    python main.py preview full         # the whole film at preview quality
    python main.py render               # the whole film at 1080p30
    python main.py check                # model + spoken numbers + narration + timing + layout audits
    python main.py export [--beats]     # narration scripts, ElevenLabs text and cue sheets
    python main.py audio-check          # recorded narration clips vs scene lengths
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
REPO_ROOT = PROJECT_ROOT.parents[1]
for _path in (str(PROJECT_ROOT), str(REPO_ROOT)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import config as cfg  # noqa: E402

SCENE_MAP: dict[str, tuple[str, str, str]] = {
    "scene_01": ("manim_scenes.scene_01_three_sounds", "Scene01ThreeSounds", "♫ drawn by 60 clocks; tones 220, 660, 1100 Hz (sizes 1, ⅓, ⅕) merge into one wave; the question; title"),
    "scene_02": ("manim_scenes.scene_02_fourier_claim", "Scene02FourierClaim", "Fourier 1807, heat in metal; the bold claim; Taylor (one instant) vs Fourier (one whole cycle); road map"),
    "scene_03": ("manim_scenes.scene_03_clock_shadow", "Scene03ClockShadow", "Clock → sine shadow; 3D spring seen side-on; London Eye 60 m, 30 min; size, speed ×2, quarter-turn phase"),
    "scene_04": ("manim_scenes.scene_04_clocks_on_clocks", "Scene04ClocksOnClocks", "Chain 1×, 3×, 5× (sizes 1, ⅓, ⅕) draws the opening sound; flute vs clarinet at 220 Hz (illustrative)"),
    "scene_05": ("manim_scenes.scene_05_freezing_fan", "Scene05FreezingFan", "Fan 10 turns/s; strobe 10/s freezes, 9.5/s creeps ½ turn/s; turning camera freezes it: rotating frame"),
    "scene_06": ("manim_scenes.scene_06_frequency_lock", "Scene06FrequencyLock", "Camera dial 1, 2, 3, 5: clock n freezes when the camera turns n times; at 2 nothing locks"),
    "scene_07": ("manim_scenes.scene_07_average", "Scene07Average", "Camera at 3, 24 snapshots; spinning clocks average to 0; survivor ⅓ at angle 0; camera at 2 → 0"),
    "scene_08": ("manim_scenes.scene_08_waves_arrows", "Scene08WavesArrows", "Arrow (3, 2) projects to 3; sin·sin3 averages 0, sin3² → ½; sound × sin2 → 0, × sin3 → ⅙"),
    "scene_09": ("manim_scenes.scene_09_equations", "Scene09Equations", "c_n = (1/T)∫f e^{−inω₀t}dt named piece by piece; f = Σc_n e^{inω₀t}; mirror pairs → a_n, b_n; b = 1, 0, ⅓, 0, ⅕"),
    "scene_10": ("manim_scenes.scene_10_square_wave", "Scene10SquareWave", "Odd harmonics 1/n: 1, 5, 20, 100 terms → square of height π/4; midpoint at the jump; 1 − ⅓ + ⅕ − … = π/4"),
    "scene_11": ("manim_scenes.scene_11_gibbs", "Scene11Gibbs", "Zoom on the jump: overshoot ≈ 9 % for 5, 20, 100 waves, ever narrower; ringing beside edges; Taylor flat vs Fourier whole cycle"),
    "scene_12": ("manim_scenes.scene_12_drawing", "Scene12Drawing", "♫ outline as z = x + iy; clocks both ways; 1, 5, 25, 100 clocks; the 100-clock hero drawing"),
    "scene_13": ("manim_scenes.scene_13_layers", "Scene13Layers", "Slow |n| ≤ 3, middle 4–15, fast 16–50; detail switch; biggest 20 of 1024 clocks carry 99 %; the answer"),
    "scene_14": ("manim_scenes.scene_14_heat_ring", "Scene14HeatRing", "Ring 100 °C / 0 °C = square wave; harmonics fade as n²: 3× nine times, 5× twenty-five times faster; → 50 °C"),
    "scene_15": ("manim_scenes.scene_15_pictures_particles", "Scene15PicturesParticles", "64-px planet keeps ¼, 1/16, 1/64 of its cosine waves (DCT, 8×8 JPEG tiles); 1, 5, 25 waves → a packet"),
    "scene_16": ("manim_scenes.scene_16_revealed", "Scene16Revealed", "Frequency X-ray in 3D: 1× size 1, 3× ⅓, 5× ⅕ behind the sound; synthesis; perspective; transform teaser; subscribe"),
}


def _resolve_scene(value: str) -> tuple[str, str, str] | None:
    if value.isdigit():
        value = f"scene_{int(value):02d}"
    normalized = value if value.startswith("scene_") else f"scene_{value[:2]}"
    for key, details in SCENE_MAP.items():
        if normalized == key or value.startswith(key):
            return details
    return None


def _run_manim(module: str, class_name: str, quality: str, *, preview: bool = False) -> int:
    cmd = [
        sys.executable, "-m", "manim", "--disable_caching", f"-q{quality}",
        "--fps", str(cfg.RENDER["preview_fps"] if preview else cfg.RENDER["fps"]),
        "-r", str(cfg.RENDER["preview_resolution"] if preview else cfg.RENDER["resolution"]),
        f"{module.replace('.', '/')}.py", class_name,
    ]
    print("▶", " ".join(cmd))
    return subprocess.run(cmd, cwd=PROJECT_ROOT, check=False).returncode


def _stamp(seconds: float) -> str:
    minutes, rest = divmod(int(seconds), 60)
    return f"{minutes:02d}:{rest:02d}"


def scene_starts() -> dict[str, float]:
    starts, elapsed = {}, 0.0
    for key, duration in cfg.SCENE_DURATIONS.items():
        starts[key] = elapsed
        elapsed += duration
    return starts


def list_scenes() -> None:
    print(f"\n{cfg.PROJECT_TITLE} — {cfg.PROJECT_PART}")
    print("─" * 118)
    starts = scene_starts()
    for key, (_, class_name, title) in SCENE_MAP.items():
        number = key[-2:]
        print(f"{key:<10} {_stamp(starts[number]):>6}  {class_name:<28} {cfg.SCENE_DURATIONS[number]:>5.0f}s  {title}")
    total = sum(cfg.SCENE_DURATIONS.values())
    print("─" * 118)
    print(f"{'FullVideo':<10} {'':>6}  {'FullVideo':<28} {total:>5.0f}s  ({_stamp(total)})\n")


def list_chapters() -> None:
    starts = scene_starts()
    for first, title in cfg.YOUTUBE_CHAPTERS:
        print(f"{_stamp(starts[first])} {title}")


def run_checks() -> int:
    steps = [
        ["-m", "utils.math_utils"],
        ["-m", "utils.fourier_models"],
        ["-m", "utils.fourier_data"],
        ["-m", "utils.visual_contract_audit"],
        ["-m", "utils.transform_cleanup_audit"],
        ["-m", "utils.narration_audit"],
        ["-m", "utils.timing_audit"],
        ["-m", "utils.timing_audit", "--fps", "30"],
        ["-m", "utils.timing_audit", "--full"],
        ["-m", "utils.layout_audit", "--motion", "--safe-area"],
    ]
    for step in steps:
        print("▶ python", " ".join(step), flush=True)
        code = subprocess.run([sys.executable, *step], cwd=PROJECT_ROOT, check=False).returncode
        if code:
            return code
    return 0


def main() -> int:
    args = sys.argv[1:]
    command = args[0] if args else "list"
    if command in {"list", "ls"}:
        list_scenes()
        return 0
    if command == "chapters":
        list_chapters()
        return 0
    if command == "check":
        return run_checks()
    if command == "export":
        return subprocess.run([sys.executable, "-m", "utils.narration_export", *args[1:]], cwd=PROJECT_ROOT,
                              check=False).returncode
    if command == "audio-check":
        from utils.voiceover import main as audit_audio

        return audit_audio()
    if command == "render":
        return _run_manim("manim_scenes.full_video", "FullVideo", str(cfg.RENDER["youtube_quality"]))
    if command in {"preview", "scene"}:
        if len(args) < 2:
            print(f"Usage: python main.py {command} <scene number or name | all | full>")
            return 2
        preview = command == "preview"
        quality = str(cfg.RENDER["preview_quality"] if preview else cfg.RENDER["youtube_quality"])
        if args[1] == "all":
            for module, class_name, _ in SCENE_MAP.values():
                result = _run_manim(module, class_name, quality, preview=preview)
                if result:
                    return result
            return 0
        if args[1] == "full":
            return _run_manim("manim_scenes.full_video", "FullVideo", quality, preview=preview)
        scene = _resolve_scene(args[1])
        if scene is None:
            print(f"Unknown scene: {args[1]}")
            list_scenes()
            return 2
        module, class_name, _ = scene
        return _run_manim(module, class_name, quality, preview=preview)
    print(f"Unknown command: {command}")
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
