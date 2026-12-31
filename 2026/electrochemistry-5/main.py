"""Command-line entry point for 'Electrochemistry — From Batteries to Rust' (Part 5).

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
    "scene_01": ("manim_scenes.scene_01_hook", "Scene01Hook", "Phone charging 20 → 100 %; 3D Li-ion shuttle; rusting iron (Fe → Fe²⁺, e⁻ through the metal); split screen: work vs loss; question; title"),
    "scene_02": ("manim_scenes.scene_02_store", "Scene02Store", "Separate paths: e⁻ outside, ions inside; tank analogy: drop ×2 → work ×2 per litre, water ×2 → total ×2; ΔG = −nFE; volts vs ampere-hours"),
    "scene_03": ("manim_scenes.scene_03_dry_cell", "Scene03DryCell", "3D AA cell; radial zinc–carbon (Zn can, paste, MnO₂, graphite); predict; inside-out → alkaline; halves → Zn + 2MnO₂ + H₂O → ZnO + 2MnOOH; AA vs D: 1.5 V, ×6 charge"),
    "scene_04": ("manim_scenes.scene_04_lead_acid", "Scene04LeadAcid", "3D car battery explodes into 6 cells; compartment: both plates → PbSO₄, acid 12 → 4 tokens, water appears; charger reverses; 6 × 2 V = 12 V; fixed +/− labels"),
    "scene_05": ("manim_scenes.scene_05_lithium", "Scene05Lithium", "3D graphite sheets + separator + layered host; intercalation; predict; discharge: 12 Li⁺ cross, 12 e⁻ round the wire; charge reverses; LiC₆ → C₆ + Li⁺ + e⁻"),
    "scene_06": ("manim_scenes.scene_06_capacity", "Scene06Capacity", "C₆ ring + Li; 1 mol e⁻ = 96 485 C, M(C₆) = 72.06 g; ÷3.6 → 372 mAh/g; challenge LiFePO₄ 157.76 → 170 mAh/g; Li metal ×10; five criteria"),
    "scene_07": ("manim_scenes.scene_07_ageing", "Scene07Ageing", "Particle + SEI: Li⁺ through, e⁻ blocked; cycles 0 → 1000: SEI ∝ √N, 4 of 20 Li trapped; cracking particle; conceptual retention 80 % at 1000"),
    "scene_08": ("manim_scenes.scene_08_label", "Scene08Label", "Label 3.7 V / 3000 mAh; 3 Ah → 10 800 C → 0.112 mol e⁻; predict; energy = area: 3.7 V × 3 Ah = 11.1 Wh ≈ 40 kJ"),
    "scene_09": ("manim_scenes.scene_09_power", "Scene09Power", "P = VI: 1 A → 3.7 W, 3 h; challenge 3 A → 11.1 W, 1 h; V = E − IR (0.10 Ω): 3.6 / 3.4 V, heat ×9; curves to the 3.0 V cut-off, heavy load less area"),
    "scene_10": ("manim_scenes.scene_10_fuel_cell", "Scene10FuelCell", "PEM cutaway: 2H₂ → 4H⁺ + 4e⁻; predict; e⁻ round the motor, H⁺ through the membrane; O₂ + 4H⁺ + 4e⁻ → 2H₂O; overall = electrolysis reversed; 3D stack"),
    "scene_11": ("manim_scenes.scene_11_hydrogen", "Scene11Hydrogen", "Loop electrolyser → storage → fuel cell; predict; ruler 0.70 < 1.23 < 1.83 V; energy blocks same Q: 0.70 / 1.83 ≈ 38 % back; energy carrier"),
    "scene_12": ("manim_scenes.scene_12_rust", "Scene12Rust", "Iron lattice under a water film; anode Fe → Fe²⁺ + 2e⁻; predict; e⁻ through the metal; O₂ + 2H₂O + 4e⁻ → 4OH⁻; Fe(OH)₂ → porous rust; rusty nail"),
    "scene_13": ("manim_scenes.scene_13_droplet", "Scene13Droplet", "Drop on iron, O₂ denser at the rim; predict; centre anodic, rim cathodic, e⁻ outward; 3D Evans plate: blue centre, rust ring, pink rim; drop ↔ battery map; the answer"),
    "scene_14": ("manim_scenes.scene_14_rate", "Scene14Rate", "1 µA/cm² × 1 yr: 31 536 000 s → 31.5 C → 9.13 mg Fe → 11.6 µm; dh/dt = i M/(zFρ); Part 4 coat vs Part 5 loss; challenge 10 µA → 116 µm/yr"),
    "scene_15": ("manim_scenes.scene_15_protect", "Scene15Protect", "Paint barrier; scratched zinc coat: ladder Zn −0.76 < Fe −0.44, Zn sacrificed; hull anodes, 10.7 kg Zn per A·yr; impressed current; passive Cr film vs rust"),
    "scene_16": ("manim_scenes.scene_16_insight", "Scene16Insight", "Charge · energy · matter; five-part timeline; halves apart + wire = battery (bulb lit), slid together on one bar = corrosion + heat; electron → car → bridge; closing line; subscribe"),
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
        ["-m", "utils.echem_models"],
        ["-m", "utils.conduct_models"],
        ["-m", "utils.electrolysis_models"],
        ["-m", "utils.battery_models"],
        ["-m", "utils.battery_data"],
        ["-m", "utils.visual_contract_audit"],
        ["-m", "utils.visual_contract_audit", "--negative"],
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
