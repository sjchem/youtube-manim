"""Command-line entry point for 'Coordinate Geometry, Part 1: How Equations Become Shapes'.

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
    "scene_01": ("manim_scenes.scene_01_hidden_shapes", "Scene01HiddenShapes", "670 points asked 'height = distance across?'; a scan leaves y = x; the same points run to x² + y² = 9; r² 9 → 16 → 9; centre slides to (3, 0); title"),
    "scene_02": ("manim_scenes.scene_02_address", "Scene02Address", "Fly on a ceiling (a legend); origin, axes, grid; (3, 2), (−4, 1), (−2, −2); 1637 Descartes and Fermat"),
    "scene_03": ("manim_scenes.scene_03_rule_picks", "Scene03RulePicks", "Lattice of points; x = 3 lights a vertical line, y = 2 a horizontal one; locus = every point that obeys the rule"),
    "scene_04": ("manim_scenes.scene_04_distance", "Scene04Distance", "City (1, 1) → (5, 4): taxi 4 + 3 = 7 blocks, drone 5; 16 + 9 tiles fly into the 25 square; distance formula"),
    "scene_05": ("manim_scenes.scene_05_midpoint", "Scene05Midpoint", "Sliding triangle keeps d = 5; backwards (−4)² + (−3)² = 25; two friends meet at (3, 2.5)"),
    "scene_06": ("manim_scenes.scene_06_slope", "Scene06Slope", "Three roads; rise over run; (2, 2) → (6, 4): m = ½; triangles 1/2, 2/4, 5/10; 10 % road sign drawn to scale"),
    "scene_07": ("manim_scenes.scene_07_turning_line", "Scene07TurningLine", "Line turns 0°, 45°, 60°, 90°, 135°; the rise at run 1 is m: 0, 1, √3, undefined, −1; m = tan θ"),
    "scene_08": ("manim_scenes.scene_08_line_equation", "Scene08LineEquation", "Parallel roads; y/x = m → y = mx; lift by c; m and c knobs; taxi fare y = 20x + 50, 5 km → 150"),
    "scene_09": ("manim_scenes.scene_09_three_names", "Scene09ThreeNames", "Anchor (2, 2), m = ½; y − 2 = ½(x − 2), y = ½x + 1, x − 2y + 2 = 0; vertical x − 3 = 0"),
    "scene_10": ("manim_scenes.scene_10_lines_meet", "Scene10LinesMeet", "Railway in perspective, then from above; y = ½x + 1 meets y = −2x + 6 at (2, 2) ✓✓; two taxis break even at 5 km"),
    "scene_11": ("manim_scenes.scene_11_right_angle", "Scene11RightAngle", "Step (2, 1) turns 90° into (−1, 2); ½ × (−2) = −1; live perpendicular pair; flat × vertical exception"),
    "scene_12": ("manim_scenes.scene_12_shortest_path", "Scene12ShortestPath", "Sliding target on 3x + 4y − 12 = 0 from (4, 3); foot; normal step (3, 4); 12/5 = 2.4; walk across the road"),
    "scene_13": ("manim_scenes.scene_13_circle_rule", "Scene13CircleRule", "Pin, string, pencil; x² + y² = r²; live squares always total 9; direction fixed → line, distance fixed → circle"),
    "scene_14": ("manim_scenes.scene_14_inside_outside", "Scene14InsideOutside", "(3, 0) → 9 on, (2, 2) → 8 inside, (3, 2) → 13 outside; healing circle with 26 players; spinning circle vs line"),
    "scene_15": ("manim_scenes.scene_15_moving_circle", "Scene15MovingCircle", "Centre (h, k); x − h, y − k; knobs h, k, r; (x − 2)² + (y + 1)² = 9 → centre (2, −1), r = 3"),
    "scene_16": ("manim_scenes.scene_16_disguise", "Scene16Disguise", "x² + y² − 4x + 2y − 4 = 0; algebra tiles: y² + 2y + 1; 4 + 4 + 1 = 9; the circle appears"),
    "scene_17": ("manim_scenes.scene_17_vanishing", "Scene17Vanishing", "3D bowl z = x² + y²; water at 9, 4, 1, 0, below 0: r = 3, 2, 1, a point, nothing"),
    "scene_18": ("manim_scenes.scene_18_line_circle", "Scene18LineCircle", "Sunset; y = 2 → x² = 5, two points; y = 3 → tangent; y = 4 → x² = −7, none"),
    "scene_19": ("manim_scenes.scene_19_tangents", "Scene19Tangents", "d < r, d = r, d > r; road 3x + 4y − 12 = 0 at d = 2.4 < 3; tangent rolls round the circle; stone on a string"),
    "scene_20": ("manim_scenes.scene_20_robot", "Scene20Robot", "Path 3x − 4y + C = 0 past a pillar r = 2: d = 1 hits; slide to d = 2.6, clear"),
    "scene_21": ("manim_scenes.scene_21_earthquake", "Scene21Earthquake", "Three stations at 120, 100, 80 km; two circles → two places, three → the epicentre; satellites and spheres"),
    "scene_22": ("manim_scenes.scene_22_cone", "Scene22Cone", "Two pins and a string (total 6) draw an ellipse; 3D double cone cut at 0°, 28°, 58°, 80°: four curves"),
    "scene_23": ("manim_scenes.scene_23_synthesis", "Scene23Synthesis", "Line, circle, both; the opening cloud: y = x glows blue, x² + y² = 9 gold; subscribe card"),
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
        ["-m", "utils.coord_models"],
        ["-m", "utils.coord_data"],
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
