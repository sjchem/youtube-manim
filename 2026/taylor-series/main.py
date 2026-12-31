"""Command-line entry point for 'Taylor Series'.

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
    "scene_01": ("manim_scenes.scene_01_hook", "Scene01Hook", "Ship in orbit; sensors go dark; four readings; central question; complex-plane recap; title; road map"),
    "scene_02": ("manim_scenes.scene_02_one_instant", "Scene02OneInstant", "Frozen ship: position, velocity ⟂ r, acceleration toward planet, jerk backwards; x = x₀ + v₀t + ½a₀t²"),
    "scene_03": ("manim_scenes.scene_03_predictions", "Scene03Predictions", "Ghost paths P0–P3 peel off the orbit; misses after 1 rad: 96 %, 49 %, 16 %, 4 % of the radius"),
    "scene_04": ("manim_scenes.scene_04_knobs", "Scene04Knobs", "eˣ near 0; polynomial knobs; c₀ = 1 (flat line), c₁ = 1 (tangent 1 + x)"),
    "scene_05": ("manim_scenes.scene_05_bend", "Scene05Bend", "x² bends at 2 → need ½; x³ → 3·2·1 = 6 → ⅙; 3! = 6, 4! = 24, 5! = 120"),
    "scene_06": ("manim_scenes.scene_06_recipe", "Scene06Recipe", "cₙ = f⁽ⁿ⁾(0)/n!; P0…P6 hug eˣ; sums at 1: 2, 2.5, 2.67, challenge x⁴/24 → 2.708; e ≈ 2.718"),
    "scene_07": ("manim_scenes.scene_07_triangle", "Scene07Triangle", "v–t areas: 4 m/s × 3 s = 12 m rectangle; 2 m/s² to 6 m/s: triangle ½·3·6 = 9 m = ½at²"),
    "scene_08": ("manim_scenes.scene_08_two_orders", "Scene08TwoOrders", "Square of moment pairs (s, u); diagonal splits the two orders; 202 of 400 random pairs; 2!"),
    "scene_09": ("manim_scenes.scene_09_cube", "Scene09Cube", "3D cube cut into 3! = 6 tetrahedra; exploded and rebuilt; 99 of 600 points in one; 4! = 24; 1/n!"),
    "scene_10": ("manim_scenes.scene_10_anchor", "Scene10Anchor", "Matching parabola slides along sin x; Three-step local recipe; Taylor polynomial and series named; Maclaurin at 0; input chips"),
    "scene_11": ("manim_scenes.scene_11_sine", "Scene11Sine", "Derivative dial sin→cos→−sin→−cos; 0, 1, 0, −1; P1…P17 wrap the wave; orbit = cos/sin series"),
    "scene_12": ("manim_scenes.scene_12_calculator", "Scene12Calculator", "sin 0.5 from four terms; digits lock in to 0.4794255; error ≈ 5 × 10⁻⁹; Madhava c. 1400, Taylor 1715"),
    "scene_13": ("manim_scenes.scene_13_bell", "Scene13Bell", "1/(1 + x²) and 1 − x² + x⁴ − …: sums settle inside |x| < 1, blow up outside; at 1: 1, 0, 1, 0"),
    "scene_14": ("manim_scenes.scene_14_towers", "Scene14Towers", "3D landscape |f(z)| over the plane; towers at ±i; disc of convergence R = 1; the answer"),
    "scene_15": ("manim_scenes.scene_15_move_anchor", "Scene15MoveAnchor", "Challenge: anchor at 1 → R = √2 ≈ 1.41, reach −0.41 … 2.41; eˣ, sin, cos: no towers, R = ∞"),
    "scene_16": ("manim_scenes.scene_16_flat", "Scene16Flat", "e^(−1/x²): three zooms stay flat; 43 zeros at x = 0.1; Taylor series 0; smooth but not analytic"),
    "scene_17": ("manim_scenes.scene_17_bridge", "Scene17Bridge", "Bridge joint: 100 m, 30 °C → 3.6 cm; two atoms; spring well ½kq²; heating keeps the average"),
    "scene_18": ("manim_scenes.scene_18_lopsided", "Scene18Lopsided", "Morse well vs parabola; cubic term; warm and hot swings; average separation shifts outward"),
    "scene_19": ("manim_scenes.scene_19_gradient", "Scene19Gradient", "Loss landscape in 3D; tangent model; gradient-descent zigzag down the bowl; small downhill steps; overshoot vs crawl"),
    "scene_20": ("manim_scenes.scene_20_newton", "Scene20Newton", "Parabola model; one Newton jump on an exact bowl; four jumps on a curved loss; 10¹⁸ Hessian entries"),
    "scene_21": ("manim_scenes.scene_21_synthesis", "Scene21Synthesis", "Two recap pages of three ideas; the orbit returns with its layers; closing words"),
    "scene_22": ("manim_scenes.scene_22_subscribe", "Scene22Subscribe", "Subscribe card over a faint orbit traced by its high-order prediction"),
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
        ["-m", "utils.taylor_models"],
        ["-m", "utils.taylor_data"],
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
