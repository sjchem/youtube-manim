"""Command-line entry point for 'The Schrödinger Equation: Why Size Makes Colour'.

Examples:
    python main.py list                 # scene list with timestamps
    python main.py chapters             # YouTube chapter markers
    python main.py preview 10           # fast 480p15 preview of one scene
    python main.py scene 10             # one scene at full quality (1080p30)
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
    "scene_01": ("manim_scenes.scene_01_bottles", "Scene01Bottles", "Five bottles of the same material on a UV lamp glow at 470, 520, 575, 600 and 630 nm; a guess about size"),
    "scene_02": ("manim_scenes.scene_02_inside", "Scene02Inside", "Quantum dots revealed: two crystals, 6.2 nm and 2.1 nm, atom by atom; an electron is lifted and falls; small fall red, big fall blue"),
    "scene_03": ("manim_scenes.scene_03_wave", "Scene03ElectronWave", "de Broglie; electrons draw rings behind a metal film; λ = h/p; the rows of atoms in a dot"),
    "scene_04": ("manim_scenes.scene_04_bending", "Scene04Bending", "A long and a short wave; circles that fit the curve; the second derivative as a turning slope"),
    "scene_05": ("manim_scenes.scene_05_building", "Scene05Building", "A ball on a 3D landscape; motion + landscape = total becomes the Schrödinger equation"),
    "scene_06": ("manim_scenes.scene_06_landscape", "Scene06Landscape", "One wave at a total energy of 4 eV while the right floor rises from 0 to 7 eV: longer, then fading"),
    "scene_07": ("manim_scenes.scene_07_psi", "Scene07WhatIsPsi", "4,000 simulated detections build the |ψ|² probability density; Max Born"),
    "scene_08": ("manim_scenes.scene_08_trapped", "Scene08Trapped", "Shooting: the equation followed from the left wall misses, overshoots and lands at 0.38, 1.50 and 3.38 eV"),
    "scene_09": ("manim_scenes.scene_09_ladder", "Scene09Ladder", "Standing waves in 3D at heights 1 : 4 : 9; E = n²h²/8mL²"),
    "scene_10": ("manim_scenes.scene_10_tiny_box", "Scene10TinyBox", "L = 1 nm: 0.38 eV, 1.50 eV, jump 1.13 eV (1,099 nm); half the box: 1.50 eV"),
    "scene_11": ("manim_scenes.scene_11_cricket", "Scene11CricketBall", "A 150 g ball at 30 m/s: λ ≈ 1.5 × 10⁻³⁴ m; a ladder that closes into a ramp"),
    "scene_12": ("manim_scenes.scene_12_squeeze", "Scene12Squeeze", "A 3D glass box shrinks from 6.2 to 2.1 nm; the gap grows from 1.97 to 2.64 eV, and E = hc/λ links red to blue"),
    "scene_13": ("manim_scenes.scene_13_real_dots", "Scene13RealDots", "Bulk gap of 1.74 eV plus confinement; the absorption sizing fit against the simple box"),
    "scene_14": ("manim_scenes.scene_14_growing", "Scene14Growing", "Crystals grow in a hot flask and the glow runs from blue to red; Nobel Prize 2023; a 3D QLED TV cutaway; a cell"),
    "scene_15": ("manim_scenes.scene_15_atom", "Scene15Atom", "The proton's pit; computed 1s, 2p and 3d clouds; the ladder −13.6/n²"),
    "scene_16": ("manim_scenes.scene_16_red_line", "Scene16RedLine", "Hydrogen 3 → 2: subtract the two level energies to find 1.89 eV, then 656 nm; the red clouds between the stars"),
    "scene_17": ("manim_scenes.scene_17_why_i", "Scene17WhyI", "The wave turns like a skipping rope; i is a quarter turn; two mixed steps rock at ΔE/h"),
    "scene_18": ("manim_scenes.scene_18_tunnel", "Scene18Tunnel", "A solved wave packet at a thin wall, 15 % comes through; a scanning needle, ×9 per 0.1 nm"),
    "scene_19": ("manim_scenes.scene_19_synthesis", "Scene19Synthesis", "The equation read aloud; box, squeeze, square; the five bottles with their waves; subscribe card"),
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
    """Every audit, at most four jobs at a time; each scene job keeps its own media folder."""
    import os

    quick = [["utils.math_utils"], ["utils.sch_models"], ["utils.sch_data"], ["utils.visual_contract_audit"],
             ["utils.visual_contract_audit", "--negative"], ["utils.transform_cleanup_audit"], ["utils.narration_audit"]]
    slow = [["utils.scene_check", "all", "--only", "timing", "layout", "--jobs", "4"],
            ["utils.scene_check", "all", "--only", "timing", "--fps", "30", "--jobs", "4"],
            ["utils.timing_audit", "--full"]]
    env = {**os.environ, "SCH_PICTURE_WIDTH": "40"}      # these audits read positions, never pixels
    failed = 0

    def launch(step, picture_env):
        return step, subprocess.Popen([sys.executable, "-m", *step], cwd=PROJECT_ROOT, env=picture_env,
                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

    def collect(jobs) -> int:
        bad = 0
        for step, job in jobs:
            out = job.communicate()[0]
            print("▶ python -m", " ".join(step), "— OK" if job.returncode == 0 else "— FAILED", flush=True)
            lines = [line for line in out.splitlines() if "sox" not in line.lower() and line.strip()]
            print("\n".join(f"   {line}" for line in (lines[-2:] if job.returncode == 0 else lines)), flush=True)
            bad += job.returncode != 0
        return bad

    for k in range(0, len(quick), 4):
        failed += collect([launch(step, dict(os.environ)) for step in quick[k:k + 4]])
    for step in slow:
        failed += collect([launch(step, env)])
    print("All checks passed." if not failed else f"{failed} check(s) FAILED")
    return 1 if failed else 0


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
