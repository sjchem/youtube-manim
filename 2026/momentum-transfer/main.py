"""Command-line entry point for 'Momentum Transfer — The Hidden Physics of Fluid Flow'.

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
    "scene_01": ("manim_scenes.scene_01_hook", "Scene01Hook", "3D pump cutaway and flowing pipe; halve D at the same Q; countdown and ×16 reveal; three questions; title"),
    "scene_02": ("manim_scenes.scene_02_collaboration", "Scene02Collaboration", "Data Alchemist and eduX logos; pipe cutaway and process flowsheet; three transport demonstrations; Heat Transfer teaser"),
    "scene_03": ("manim_scenes.scene_03_momentum", "Scene03Momentum", "p = mv lump; convective river; two trains 12 and 4 m/s swap sandbags; speeds meet, average 8 m/s; molecular transport"),
    "scene_04": ("manim_scenes.scene_04_honey", "Scene04Honey", "3D race down matching ramps; water spreads, honey creeps; layers shear; drag is momentum transfer"),
    "scene_05": ("manim_scenes.scene_05_molecules", "Scene05Molecules", "Gas shear: crossing counts, speed comparison, and downward momentum transfer; liquid tugs; temperature examples"),
    "scene_06": ("manim_scenes.scene_06_plate", "Scene06Plate", "Sliding plate: start-up profile diffuses down (exact series, slow motion); straight line du/dy; τ = F/A"),
    "scene_07": ("manim_scenes.scene_07_newton", "Scene07Newton", "Double V → 2F, halve h → 2F; τ = μ du/dy; 0.1 Pa·s, 2 mm, 0.4 m/s → 200 /s, 20 Pa, 10 N; τ_yx = −μ du/dy flux"),
    "scene_08": ("manim_scenes.scene_08_diffusivity", "Scene08Diffusivity", "ν = μ/ρ in m²/s; 1 cm race: water ≈ 100 s, honey ≈ 0.02 s (5000×); Newtonian vs non-Newtonian curves"),
    "scene_09": ("manim_scenes.scene_09_no_slip", "Scene09NoSlip", "No slip; molecules jiggle with zero mean; slug balance: ends ∝ r², side ∝ r → τ = (ΔP/2L) r, straight line"),
    "scene_10": ("manim_scenes.scene_10_parabola", "Scene10Parabola", "Slope ∝ r → parabola; 3D dye disc stretches into a paraboloid; u(r) formula; half the cylinder; 0.5 → 1 m/s"),
    "scene_11": ("manim_scenes.scene_11_reynolds_dye", "Scene11ReynoldsDye", "Reynolds 1883: dye thread laminar, waving (transition), bursting into eddies (turbulent)"),
    "scene_12": ("manim_scenes.scene_12_reynolds_number", "Scene12ReynoldsNumber", "Two clocks D/U vs D²/ν; Re = ρUD/μ; process liquid 0.2 s vs 100 s → 500; water 0.1 s vs 10 000 s → 100 000; Re line 2300 / 4000"),
    "scene_13": ("manim_scenes.scene_13_eddies", "Scene13Eddies", "Eddies swirl across the pipe; predict; parabola flattens to the 1/7 profile: mean 82 % vs 50 %; thin wall layer → larger ΔP"),
    "scene_14": ("manim_scenes.scene_14_pressure_drop", "Scene14PressureDrop", "Falling gauges; 3D pressure push and wall drag; ΔP = 4Lτw/D; 16 kPa → 4 Pa; +0.008 °C"),
    "scene_15": ("manim_scenes.scene_15_mystery", "Scene15Mystery", "Flowing tracers; shrinking area and growing speed; animated wall stress and 3D pipe geometry; ×16 reveal; Re 500 → 1000"),
    "scene_16": ("manim_scenes.scene_16_turbulent", "Scene16Turbulent", "Darcy–Weisbach; 1/D⁵ → 32× if f fixed; computed Moody chart; water: smooth ≈ 28×, steel ≈ 33×; Q·ΔP 63 W → 1 kW"),
    "scene_17": ("manim_scenes.scene_17_unity", "Scene17Unity", "Newton, Fourier and Fick in words; three spreading profiles; diffusivities in water"),
    "scene_18": ("manim_scenes.scene_18_synthesis", "Scene18Synthesis", "The ×16 question returns; three recap cards; eduX HYSYS tutorial; hot-wall lattice teaser: heat transfer"),
    "scene_19": ("manim_scenes.scene_19_subscribe", "Scene19Subscribe", "Subscribe card for Data Alchemist and eduX; next episode is Heat Transfer"),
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
        ["-m", "utils.momentum_models"],
        ["-m", "utils.momentum_data"],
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
