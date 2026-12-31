"""Command-line entry point for 'Heat Transfer — How Heat Really Moves'.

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
    "scene_01": ("manim_scenes.scene_01_hook", "Scene01Hook", "3D exchanger fouls by 1 mm; U 484 → 142, −71 %; three questions; title card"),
    "scene_02": ("manim_scenes.scene_02_collaboration", "Scene02Collaboration", "Data Alchemist × eduX; Episode 1 recap pillar; momentum → heat → mass, heat is Episode 2"),
    "scene_03": ("manim_scenes.scene_03_tea_bath", "Scene03TeaBath", "tea cup 80 °C in a 40 °C bath: cup 0.25 kg vs bath 150 kg, both end ≈ 40 °C; heat ≠ temperature"),
    "scene_04": ("manim_scenes.scene_04_molecules", "Scene04Molecules", "seeded hot/cold gas: 186 vs 176 crossings, energy drifts cold-ward; lattice + electrons → conduction"),
    "scene_05": ("manim_scenes.scene_05_three_ways", "Scene05ThreeWays", "campfire: conduction rod, convection plumes, radiation rays; one example each"),
    "scene_06": ("manim_scenes.scene_06_spoons", "Scene06Spoons", "steel vs wood spoon in 80 °C tea, 10 min (erfc): handle 48 °C vs 20 °C"),
    "scene_07": ("manim_scenes.scene_07_fourier", "Scene07Fourier", "Fourier q'' = −k dT/dy; 1 mm slab, 2 K: steel 30 000 vs wood 300 W/m²; k ladder"),
    "scene_08": ("manim_scenes.scene_08_diffusivity", "Scene08Diffusivity", "bucket-chain analogy; α = k/ρc_p; steel 4e-6 vs wood 1e-7 m²/s (×40); ν and α both m²/s"),
    "scene_09": ("manim_scenes.scene_09_coffee", "Scene09Coffee", "blowing on coffee: no-slip film 2.6 → 0.65 mm, gradient ×4; conduction across the film"),
    "scene_10": ("manim_scenes.scene_10_newton_cooling", "Scene10NewtonCooling", "q'' = h ΔT: still air 10 × 60 = 600, blowing 40 × 60 = 2 400 W/m² (×4); h not a property; h ranges"),
    "scene_11": ("manim_scenes.scene_11_boundary_layers", "Scene11BoundaryLayers", "Blasius velocity layer + Pohlhausen thermal layer, air Pr 0.7: δ_t ≈ 1.15 δ; wall gradient ∝ 1/√x"),
    "scene_12": ("manim_scenes.scene_12_prandtl", "Scene12Prandtl", "momentum vs heat race in water: 2.64× deeper (√Pr); Pr = ν/α; Na 7.7δ, air 1.15δ, water 0.50δ, oil 0.08δ"),
    "scene_13": ("manim_scenes.scene_13_nusselt", "Scene13Nusselt", "Nu = hL/k: water, D 2.4 cm, h 1 000 → Nu 40; film k/h = 0.6 mm (1/40); doubling speed h ×1.7"),
    "scene_14": ("manim_scenes.scene_14_resistance", "Scene14Resistance", "I = ΔV/R ↔ Q̇ = ΔT/R; R = L/k, R = 1/h; series add; biggest controls (hose)"),
    "scene_15": ("manim_scenes.scene_15_clean_wall", "Scene15CleanWall", "1 m² clean wall: films 1 + 1, steel 0.07 → 2.07 m²K/kW, U ≈ 484; staircase 29/1.9/29 K"),
    "scene_16": ("manim_scenes.scene_16_mystery", "Scene16Mystery", "deposit k 0.2 (75× below steel) → 5 units; total 7.07, U 142, −71 %; 42 K = 71 % of the drop"),
    "scene_17": ("manim_scenes.scene_17_fixes", "Scene17Fixes", "challenge: copper 143, double cold h 152, clean 484; kettle limescale runs the element hotter"),
    "scene_18": ("manim_scenes.scene_18_exchanger", "Scene18Exchanger", "Q̇ = UAFΔT_lm: 100→45 / 20→40, gaps 60/25, LMTD ≈ 40 K; 50 m² → 967 kW; fouled 3.4× area; four levers"),
    "scene_19": ("manim_scenes.scene_19_balance", "Scene19Balance", "baffles zig-zag the shell flow; double velocity: h ×1.7, ΔP ×3.4, power ×6.7; balance; eduX"),
    "scene_20": ("manim_scenes.scene_20_synthesis", "Scene20Synthesis", "recap: molecules → Fourier → film h → series R; Newton/Fourier/Fick; next: mass transfer"),
    "scene_21": ("manim_scenes.scene_21_subscribe", "Scene21Subscribe", "closing card: subscribe, Data Alchemist × eduX, next: Mass Transfer"),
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
        ["-m", "utils.heat_models"],
        ["-m", "utils.heat_data"],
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
