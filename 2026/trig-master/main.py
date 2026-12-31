"""Command-line entry point for 'Trigonometry — The Complete Master Class'.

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
    "scene_01": ("manim_scenes.scene_01_hook", "Scene01Hook", "3D rotor → sine wave → triangle; small-angle pendulum and heartbeat ECG exhibits; Data Alchemist welcome"),
    "scene_02": ("manim_scenes.scene_02_angles", "Scene02Angles", "Angle = turn; 90/180/270/360°; one radian ≈ 57.3°; 360° = 2π rad"),
    "scene_03": ("manim_scenes.scene_03_radian_measure", "Scene03RadianMeasure", "π rad = 180°; 40°20′ = 121π/540 ≈ 0.704 rad; 6 rad ≈ 343.8°; l = rθ: 1.5 cm × 4π/3 = 2π cm; degree trap 360 cm"),
    "scene_04": ("manim_scenes.scene_04_coordinates_pythagoras", "Scene04CoordinatesPythagoras", "Point (3, 2) through four quadrants; 9 + 16 = 25; a² + b² = c²"),
    "scene_05": ("manim_scenes.scene_05_ratios", "Scene05Ratios", "3-4-5 ratios 3/5, 4/5, 3/4; ×1.35 keeps them; sin, cos, tan; live angle"),
    "scene_06": ("manim_scenes.scene_06_six_functions", "Scene06SixFunctions", "SOH-CAH-TOA; reciprocal pairs csc, sec, cot; built from sin and cos"),
    "scene_07": ("manim_scenes.scene_07_special_angles", "Scene07SpecialAngles", "Square → 45°; equilateral → 30°, 60°; exact-value table; first-quadrant points"),
    "scene_08": ("manim_scenes.scene_08_unit_circle", "Scene08UnitCircle", "Hypotenuse 1 → (cos θ, sin θ); signs in four quadrants; cos² + sin² = 1"),
    "scene_09": ("manim_scenes.scene_09_allied_angles", "Scene09AlliedAngles", "ASTC; reflections of 30° → 150°, 210°, −30°, 60°; cos 210° = −√3/2; sin 765° = √2/2"),
    "scene_10": ("manim_scenes.scene_10_unrolling", "Scene10Unrolling", "The circle draws sin θ stop by stop; cos θ a quarter turn ahead; period 2π"),
    "scene_11": ("manim_scenes.scene_11_other_graphs", "Scene11OtherGraphs", "Tangent line construction; tan graph, period π; cosec, sec; domain and range table"),
    "scene_12": ("manim_scenes.scene_12_wave_controls", "Scene12WaveControls", "y = A sin(Bθ + C) + D: amplitude, period 2π/|B|, phase C/B, shift"),
    "scene_13": ("manim_scenes.scene_13_inverse_trig", "Scene13InverseTrig", "arcsin(1/2) = 30°; sin⁻¹ ≠ 1/sin; principal branch; arccos, arctan"),
    "scene_14": ("manim_scenes.scene_14_principal_values", "Scene14PrincipalValues", "sin⁻¹ graph = mirror in y = x; sin⁻¹(−1/2) = −π/6; cos⁻¹(−1/2) = 2π/3; sin⁻¹(sin 3π/5) = 2π/5"),
    "scene_15": ("manim_scenes.scene_15_general_solutions", "Scene15GeneralSolutions", "sin x = 1/2 → nπ + (−1)ⁿπ/6; general forms; 2cos²x + 3 sin x = 0 → nπ + (−1)ⁿ(−π/6)"),
    "scene_16": ("manim_scenes.scene_16_identities", "Scene16Identities", "Resize, combine, reuse/reverse: Pythagorean, addition, double and half angles"),
    "scene_17": ("manim_scenes.scene_17_identities_at_work", "Scene17IdentitiesAtWork", "sin(A+B) ≠ sin A + sin B (1 vs 1.366); sin 15° = (√6−√2)/4 ≈ 0.2588; tan 15° = 2 − √3; sin 3x"),
    "scene_18": ("manim_scenes.scene_18_harmonic_form", "Scene18HarmonicForm", "Max of 3 sin x + 4 cos x: not 7 but 5; arrows 3 ⊥ 4 → 5; α ≈ 53.13°; x ≈ 36.87°"),
    "scene_19": ("manim_scenes.scene_19_non_right_triangles", "Scene19NonRightTriangles", "Altitude → law of sines; Pythagoras twice → law of cosines; area ½ab sin C"),
    "scene_20": ("manim_scenes.scene_20_solving_triangle", "Scene20SolvingTriangle", "b = 5, c = 8, A = 60° → a = 7, B ≈ 38.2°, C ≈ 81.8°, area 10√3 ≈ 17.3"),
    "scene_21": ("manim_scenes.scene_21_real_sound", "Scene21RealSound", "Speaker cone and pure tone; three harmonics add to a new timbre"),
    "scene_22": ("manim_scenes.scene_22_beats", "Scene22Beats", "Two close tones → beats; sin x + sin y = 2 sin((x+y)/2) cos((x−y)/2); 440 & 442 Hz → 2 beats/s"),
    "scene_23": ("manim_scenes.scene_23_fourier", "Scene23Fourier", "Components 1, 2, 3, 5; spectrum; square wave from odd harmonics; Gibbs"),
    "scene_24": ("manim_scenes.scene_24_euler", "Scene24Euler", "cos θ + i sin θ = e^{iθ}; multiply adds angles; e^{iπ} + 1 = 0"),
    "scene_25": ("manim_scenes.scene_25_synthesis", "Scene25Synthesis", "The course map, row by row; one moving idea"),
    "scene_26": ("manim_scenes.scene_26_subscribe", "Scene26Subscribe", "Subscribe card"),
}

LEGACY_SCENES = ("02", "04", "05", "06", "07", "08", "10", "12", "13", "16", "19", "21", "23", "24", "25", "26")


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
        sys.executable, "-m", "manim", f"-q{quality}",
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
        ["-m", "utils.trig_models"],
        ["-m", "utils.trig_data"],
        ["-m", "utils.visual_contract_audit"],
        ["-m", "utils.transform_cleanup_audit"],
        ["-m", "utils.narration_audit"],
        ["-m", "utils.legacy_measure", "--check"],
        ["-m", "utils.timing_audit"],
        ["-m", "utils.timing_audit", "--fps", "30"],
        ["-m", "utils.timing_audit", "--full"],
        ["-m", "utils.layout_audit", "--motion"],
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
