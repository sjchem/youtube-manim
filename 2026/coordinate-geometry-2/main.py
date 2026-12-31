"""Command-line entry point for 'Coordinate Geometry, Part 2: One Cone, Four Incredible Curves'.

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
    "scene_01": ("manim_scenes.scene_01_strangers", "Scene01Strangers", "Planet, dish, comet and pond ring become an ellipse, a parabola, a hyperbola and a circle; all four light up on one cone; title"),
    "scene_02": ("manim_scenes.scene_02_spin", "Scene02Spin", "A leaning line spins into a double cone; a level sheet of glass cuts a circle"),
    "scene_03": ("manim_scenes.scene_03_slices", "Scene03Slices", "Glass at 0°, 28°, 58.2° and 80°: circle, ellipse, parabola, hyperbola, each seen face-on; cuts through the tip"),
    "scene_04": ("manim_scenes.scene_04_torch", "Scene04Torch", "A 24° half-angle torch beam on a wall, leaning 0°, 34°, 66°, 76°"),
    "scene_05": ("manim_scenes.scene_05_fire_river", "Scene05FireRiver", "A free stroll with two live distance bars; the equal-distance walk draws a parabola; focus, directrix, e = 1"),
    "scene_06": ("manim_scenes.scene_06_knob", "Scene06Knob", "e = 0.6 → 1 → 1.4 with fire and river fixed; then e → 0 at a fixed size"),
    "scene_07": ("manim_scenes.scene_07_scoop", "Scene07Scoop", "A ball touches the cone in a ring and the glass at F; PF = PT, live"),
    "scene_08": ("manim_scenes.scene_08_tilt", "Scene08Tilt", "Ring level ∩ glass = directrix; two slides with one drop; e = cos α / cos β, live from 0 past 1"),
    "scene_09": ("manim_scenes.scene_09_parabola", "Scene09ParabolaEquation", "PF = PM; (x − p)² + y² = (x + p)² → y² = 4px; p = 2: (2, 4), 4 = 4"),
    "scene_10": ("manim_scenes.scene_10_old_friend", "Scene10OldFriend", "p knob; quarter turn to y = x²/4p; a thrown ball with vertex (h, k)"),
    "scene_11": ("manim_scenes.scene_11_dish", "Scene11Dish", "A flat wavefront folds into the focus; equal paths; 3D paraboloid"),
    "scene_12": ("manim_scenes.scene_12_string", "Scene12String", "Circle → ellipse; string 10; a = 5, c = 4, b = 3"),
    "scene_13": ("manim_scenes.scene_13_two_balls", "Scene13TwoBalls", "Two Dandelin balls: PF₁ + PF₂ = ring to ring"),
    "scene_14": ("manim_scenes.scene_14_ellipse_equation", "Scene14EllipseEquation", "Circle of radius 5 squashed to height 3; e = 4/5 = 0.8; e → 0 and e → 1 at fixed a"),
    "scene_15": ("manim_scenes.scene_15_whisper", "Scene15Whisper", "28 pulses leave one focus and meet at the other, together"),
    "scene_16": ("manim_scenes.scene_16_difference", "Scene16Difference", "|d₁ − d₂| = 6 draws two branches; a = 3, c = 5, e = 5/3"),
    "scene_17": ("manim_scenes.scene_17_one_sign", "Scene17OneSign", "x²/25 ± y²/9 = 1: a trapped point, then a free one"),
    "scene_18": ("manim_scenes.scene_18_asymptotes", "Scene18Asymptotes", "A box 6 × 8 and its diagonals; a magnifier on the shrinking gap; zoom out to two lines and a cone on its side"),
    "scene_19": ("manim_scenes.scene_19_tower", "Scene19Tower", "36 straight sticks between two rings, twisted 120°: a hyperbola outline"),
    "scene_20": ("manim_scenes.scene_20_one_equation", "Scene20OneEquation", "PF = e · PM → x² + y² = e²(x + d)² → the sign of 1 − e²: +0.64, 0, −0.96; the answer: one rule, one number"),
    "scene_21": ("manim_scenes.scene_21_name_it", "Scene21NameIt", "x² + 4y² = 9 turns and gains an xy term; B² − 4AC; challenge xy = 1"),
    "scene_22": ("manim_scenes.scene_22_cannon", "Scene22Cannon", "Newton's cannon at e = 0, 0.6, 1, 1.5 (RK4); Earth 0.02, Halley 0.97, the 2017 visitor 1.2"),
    "scene_23": ("manim_scenes.scene_23_clap", "Scene23Clap", "Two microphones, one delay, one branch; a third microphone finds the clap; ships and radio hyperbolas"),
    "scene_24": ("manim_scenes.scene_24_one_family", "Scene24OneFamily", "The glass turns through all four cuts; slice, walk, equation; the four strangers return; subscribe card"),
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
        ["-m", "utils.conic_models"],
        ["-m", "utils.conic_data"],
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
