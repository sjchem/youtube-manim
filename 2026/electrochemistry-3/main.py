"""Command-line entry point for 'Electrochemistry — How Does Electricity Move Through Water?' (Part 3).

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
    "scene_01": ("manim_scenes.scene_01_glasses", "Scene01Glasses", "3D glasses: ultrapure water, salt, sugar; same probes; predict; log meters low / high / low; dilute salt water: κ ↓, Λm ↑; the question; title"),
    "scene_02": ("manim_scenes.scene_02_carriers", "Scene02Carriers", "Water dipole; proton hand-off → H₃O⁺ + OH⁻, 10⁻⁷ M each (1 per 5.6 × 10⁸ waters); 3D NaCl lattice, waters orient, ions leave hydrated; sugar stays whole; electrolyte vs non-electrolyte"),
    "scene_03": ("manim_scenes.scene_03_drift", "Scene03Drift", "Seeded random walk of 9 Na⁺ + 9 Cl⁻: tracer tangle, mean shift ≈ 0; field on: F = qE arrows, drift +x / −x; both conventional currents point with the field"),
    "scene_04": ("manim_scenes.scene_04_mobility", "Scene04Mobility", "v_d = u|E| line (double E, double v); K⁺ at 1 V/cm drifts 7.6 µm/s ≈ a hair every 10 s; copper lattice vs ions; hand-over at the electrode; current = number × ease"),
    "scene_05": ("manim_scenes.scene_05_baggage", "Scene05Baggage", "Li⁺ 76 pm vs K⁺ 138 pm bare; predict the race; K⁺ ×1.9 faster (λ° 73.5 vs 38.7); hydration shells; moving size (ion + shell) Li⁺ ≈ 1.9 × K⁺ (Stokes, relative); K⁺ waters exchange"),
    "scene_06": ("manim_scenes.scene_06_relay", "Scene06Relay", "λ° bars H⁺ 349.6 vs Na⁺ 50.1 (×7); 6-water chain, 5 proton hand-offs: charge hops O–O while each proton shifts a little; Grotthuss; hydrated Na⁺ crawls"),
    "scene_07": ("manim_scenes.scene_07_resistance", "Scene07Resistance", "3D column of 0.01 M KCl, 1 cm × 1 cm²: V = IR, ≈ 710 Ω; predict ×2 length → 1420 Ω; ×2 area → 355 Ω; R = ρl/A"),
    "scene_08": ("manim_scenes.scene_08_conductivity", "Scene08Conductivity", "Flip: G = 1/R (siemens), κ = 1/ρ; G = κA/l ⇒ κ = Gl/A; three columns 710 / 1420 / 355 Ω, one κ = 1.408 mS/cm; units R Ω, G S, ρ Ω cm, κ S/cm"),
    "scene_09": ("manim_scenes.scene_09_measure", "Scene09Measure", "Probe; K_cell = l/A, κ = K_cell/R; KCl standard 1.408 mS/cm × 710 Ω → 1.00 cm⁻¹; sample 500 Ω → 0.00200 S/cm; DC creeps vs AC; ~2 %/°C; log ladder ultrapure 0.055 µS/cm … seawater ×10⁶"),
    "scene_10": ("manim_scenes.scene_10_per_mole", "Scene10PerMole", "Two windows, ×2 ions: κ ×2, κ/c equal; Λm = κ/c; 3D litre cube 10 cm → 1000 cm³; Λm = 1000κ/c in S cm² mol⁻¹; the 1000 is a unit"),
    "scene_11": ("manim_scenes.scene_11_paradox", "Scene11Paradox", "KCl diluted ×10 (30 → 3 pairs in the probe window); predict; κ 12.85 → 1.408 mS/cm (−89 %); Λm 128.5 → 140.8 (+9.6 %); ion atmospheres thin; no contradiction"),
    "scene_12": ("manim_scenes.scene_12_weak", "Scene12Weak", "HCl all ions vs acetic acid 200 molecules; α at 0.10 / 0.010 / 0.0010 M: 3, 8, 25 of 200 (1 %, 4 %, 12.5 %); ions per litre still fall; vinegar 1 in 200"),
    "scene_13": ("manim_scenes.scene_13_curves", "Scene13Curves", "Λm vs √c: HCl line 426.2 − 157.8√c extrapolated to 426.2; Λm = Λm° − B√c; acetic acid (Ka 1.8 × 10⁻⁵) hugs the floor, rises to 390.7 only at 0"),
    "scene_14": ("manim_scenes.scene_14_kohlrausch", "Scene14Kohlrausch", "Tiles ∝ λ°: NaCl = Na⁺ + Cl⁻; CaCl₂ = Ca²⁺ + 2Cl⁻; HCl + NaAc − NaCl: Na⁺, Cl⁻ cancel → H⁺ + Ac⁻; 426.2 + 91.0 − 126.5 = 390.7"),
    "scene_15": ("manim_scenes.scene_15_alpha", "Scene15Alpha", "0.0010 M acetic acid, Λm 49.0; α = 49.0/390.7 ≈ 0.125: 25 of 200 molecules; c(1 − α), cα, cα; Ka ≈ cα²/(1 − α) ≈ 1.8 × 10⁻⁵"),
    "scene_16": ("manim_scenes.scene_16_matters", "Scene16Matters", "Same voltage, different current; water plant, fuel cell, nerve; three factor chips → κ = FΣ|z|uc; 1.50 vs measured 1.408 mS/cm (+6 %, ion atmosphere); recap; copper plating tease; Part 4"),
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
        ["-m", "utils.conduct_data"],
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
