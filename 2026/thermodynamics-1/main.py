"""Command-line entry point for 'Thermodynamics, Part 1'.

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
    "scene_01": ("manim_scenes.scene_01_pump", "Scene01Pump", "3D pump pushed: gas warms (illustrative 300 → 353 K); loaded piston lifts; gas into a vacuum; the question; First Law reveal; title"),
    "scene_02": ("manim_scenes.scene_02_boundary", "Scene02Boundary", "Gas = system (teal boundary), surroundings dimmed; fixed walls vs moving piston boundary"),
    "scene_03": ("manim_scenes.scene_03_kinds", "Scene03Kinds", "Open pot (steam out, heat in), closed cylinder (energy only), flask (neither); trap: insulated piston still takes work"),
    "scene_04": ("manim_scenes.scene_04_inside", "Scene04Inside", "Zoom inside: molecules fly, spin, vibrate → internal energy U; sliding / lifting the cylinder leaves U unchanged"),
    "scene_05": ("manim_scenes.scene_05_temperature", "Scene05Temperature", "Cup 0.25 L vs tank 250 L at 60 °C: same T, 1000× the U; ideal gas U(T) there and back; ΔU account"),
    "scene_06": ("manim_scenes.scene_06_heat_work", "Scene06HeatWork", "Hot plate → q (orange) warms the gas; insulated push → w (blue) warms it; U is held, q and w only cross; bank analogy"),
    "scene_07": ("manim_scenes.scene_07_pump_explained", "Scene07PumpExplained", "One molecule, speed 3: still piston → 3, inward piston (1) → 5; the 3D gas warms with q = 0"),
    "scene_08": ("manim_scenes.scene_08_first_law", "Scene08FirstLaw", "ΔU = q + w, signs in +/out −; q +100, w −40 → ΔU +60; insulated w +60 → ΔU +60"),
    "scene_09": ("manim_scenes.scene_09_state_function", "Scene09StateFunction", "3D hill: steep vs winding trail (≈3× as long), both climb 800 m; two routes q 100/w −40 and q 80/w −20 → ΔU 60"),
    "scene_10": ("manim_scenes.scene_10_pv_work", "Scene10PVWork", "Weights = p_ext; w = −p_ext ΔV; 1 L → 3 L at 1 bar: ΔV 2 L, 1 bar·L = 100 J, w = −200 J; the area"),
    "scene_11": ("manim_scenes.scene_11_sand", "Scene11Sand", "Isothermal 3 bar, 1 L → 3 L: one drop 200 J; sand 2, 4, 16 steps 250, 285, 317 J → reversible ≈ 330 J"),
    "scene_12": ("manim_scenes.scene_12_where_from", "Scene12WhereFrom", "Isothermal ΔU = 0 so q = −w: ≈330 J vs 200 J of heat; insulated: retreating piston slows molecules, gas cools"),
    "scene_13": ("manim_scenes.scene_13_free_expansion", "Scene13FreeExpansion", "Vacuum box: partition lifts, gas fills 3× volume; p_ext 0 → w 0, q 0, ΔU 0, 300 K stays; loaded piston → 220 K"),
    "scene_14": ("manim_scenes.scene_14_your_turn", "Scene14YourTurn", "Challenge w +150, q −50 → ΔU +100 J; a cycle has ΔU = 0, so net work must be paid for"),
    "scene_15": ("manim_scenes.scene_15_synthesis", "Scene15Synthesis", "No direction from the first law (hot → cold, gas never re-gathers): entropy later; two recap screens; enthalpy next; subscribe"),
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
        ["-m", "utils.thermo_models"],
        ["-m", "utils.thermo_data"],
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
