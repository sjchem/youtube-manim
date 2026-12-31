"""Command-line entry point for 'Complex Numbers Visualized'.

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
    "scene_01": ("manim_scenes.scene_01_hook", "Scene01Hook", "Arrow 2 + i: ×2 stretches, ×(−1) flips, ×i turns 90°; four turns home; question; title"),
    "scene_02": ("manim_scenes.scene_02_number_line", "Scene02NumberLine", "x + 3 = 1 → −2; 2x = 1 → 1/2; x² = 2 → ±√2 ≈ ±1.414; y = x² never meets y = −1"),
    "scene_03": ("manim_scenes.scene_03_inventing_i", "Scene03InventingI", "Define i² = −1; opposite imaginary pieces cancel to 4; root-product prediction"),
    "scene_04": ("manim_scenes.scene_04_powers_of_i", "Scene04PowersOfI", "i⁰…i⁴ cycle; i³⁵ = i³ = −i; challenge i²⁰²⁶ = i² = −1; preview: ×i is a quarter turn"),
    "scene_05": ("manim_scenes.scene_05_complex_plane", "Scene05ComplexPlane", "Imaginary axis rises ⟂ the real line; z = a + bi; 3 + 2i: Re 3, Im 2 (a real number)"),
    "scene_06": ("manim_scenes.scene_06_quadrants", "Scene06Quadrants", "3 + 2i, −2 + 3i, −3 − 2i, 2 − 3i in quadrants 1–4; equality = two real equations"),
    "scene_07": ("manim_scenes.scene_07_addition", "Scene07Addition", "(2 + i) + (1 + 2i) = 3 + 3i tip-to-tail and parallelogram; (3 + 2i) − (1 + i) = 2 + i; addition = translation"),
    "scene_08": ("manim_scenes.scene_08_multiplication", "Scene08Multiplication", "Predict the product; a four-cell grid; then watch 2+i turn and stretch to 1+3i"),
    "scene_09": ("manim_scenes.scene_09_conjugate", "Scene09Conjugate", "z̄ = 3 − 2i mirror in the real axis; z + z̄ = 6; z z̄ = 9 + 4 = 13"),
    "scene_10": ("manim_scenes.scene_10_division", "Scene10Division", "Division reverses a turn and stretch; multiply back to check; short conjugate calculation"),
    "scene_11": ("manim_scenes.scene_11_modulus", "Scene11Modulus", "|3 + 4i| = √25 = 5; z z̄ = |z|²; circle |z| = 5 holds 5, 4 + 3i, −3 + 4i, −5i; no ordering"),
    "scene_12": ("manim_scenes.scene_12_argument", "Scene12Argument", "Heading sweep; same ratio but opposite rays; clockwise heading and zero without direction"),
    "scene_13": ("manim_scenes.scene_13_times_i", "Scene13TimesI", "iz = −b + ai, (a, b) → (−b, a); 2 + i → −1 + 2i (⟂, length √5); house turns 90°; i·i = half turn = −1"),
    "scene_14": ("manim_scenes.scene_14_stretch_turn", "Scene14StretchTurn", "Scale, flip and complete a square; one-plus-i turns 45° and stretches √2"),
    "scene_15": ("manim_scenes.scene_15_two_dials", "Scene15TwoDials", "Dials for |w| and arg w act on the house and the grid: 60° only, 1.5 only, 1.3 at 135°; lengths multiply, angles add; i = 1 at 90°"),
    "scene_16": ("manim_scenes.scene_16_polar_form", "Scene16PolarForm", "Across/up versus distance/heading; shadows named cosine/sine; polar formula last"),
    "scene_17": ("manim_scenes.scene_17_angles_add", "Scene17AnglesAdd", "Turn 30°, add 60°, stretch by 3; 6i; division reverses the action"),
    "scene_18": ("manim_scenes.scene_18_de_moivre", "Scene18DeMoivre", "Repeat 30° turns; 12 steps home; outward spiral; six-step prediction gives 64"),
    "scene_19": ("manim_scenes.scene_19_small_turns", "Scene19SmallTurns", "Compare 4, 8, 16, 64 tiny-turn walks; circle approached; Euler notation introduced afterward"),
    "scene_20": ("manim_scenes.scene_20_euler_identity", "Scene20EulerIdentity", "Circle → 3D helix → sine/cosine; half turn to −1, then +1 returns to zero"),
    "scene_21": ("manim_scenes.scene_21_applications", "Scene21Applications", "One application at a time: waves, signal synthesis, 36%/64% quantum outcomes, rigid sprite turn"),
    "scene_22": ("manim_scenes.scene_22_synthesis", "Scene22Synthesis", "Algebra ↔ geometry table, row by row; the opening arrow turns again; closing words"),
    "scene_23": ("manim_scenes.scene_23_subscribe", "Scene23Subscribe", "Subscribe card over a faint arrow turning by quarter turns (× i)"),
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
        ["-m", "utils.complex_models"],
        ["-m", "utils.complex_data"],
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
