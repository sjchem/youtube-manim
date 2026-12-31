"""Command-line entry point for 'Electrochemistry — How Electricity Transforms Matter' (Part 4).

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
    "scene_01": ("manim_scenes.scene_01_hook", "Scene01Hook", "3D bath: grey key → copper (copper from the solution and the bar); surface close-up Cu²⁺ + 2e⁻ → Cu; water splitter, aluminium cell; challenge 2.00 A × 20 min → ? g; title"),
    "scene_02": ("manim_scenes.scene_02_backwards", "Scene02Backwards", "3D Daniell cell, bulb lit; predict; supply 1.50 V > 1.10 V: electrons reverse, Zn plates, Cu dissolves; slope down/up; ΔG = −nFE: +1.10 V / −212 kJ ↔ −1.10 V / +212 kJ"),
    "scene_03": ("manim_scenes.scene_03_inside", "Scene03Inside", "Cutaway cell: DC supply, cathode (−) gains e⁻ (reduction), anode (+) loses e⁻ (oxidation); ions drift; predict: no electron crosses the liquid; polarity table: names fixed, signs flip"),
    "scene_04": ("manim_scenes.scene_04_molten", "Scene04Molten", "3D NaCl lattice melts above 801 °C; molten cell: Na⁺ + e⁻ → Na (silver pool), 2Cl⁻ → Cl₂ + 2e⁻ (bubbles); ×2, cancel 2e⁻ → 2NaCl → 2Na + Cl₂; Downs cell"),
    "scene_05": ("manim_scenes.scene_05_competition", "Scene05Competition", "Molten vs aqueous NaCl; predict; H₂ bubbles; ladder Na⁺ −2.71 V vs H₂O −0.83 V; anode O₂ 1.23 vs Cl₂ 1.36 + O₂ overpotential → Cl₂; four factors; chlor-alkali"),
    "scene_06": ("manim_scenes.scene_06_water", "Scene06Water", "2H₂O → 2H₂ + O₂ atoms regroup (4 H, 2 O); acid for ions; half-reactions; 4 e⁻ → 2 H₂ + 1 O₂; predict; voltameter tubes fill 2 : 1"),
    "scene_07": ("manim_scenes.scene_07_voltage", "Scene07Voltage", "ΔG° 474 kJ / (4 × 96 485) → E_rev 1.23 V; predict; stack 1.23 + 0.35 + 0.25 = 1.83 V (illustrative); catalyst lowers the hump, endpoints fixed; 1.48 V thermoneutral"),
    "scene_08": ("manim_scenes.scene_08_counting", "Scene08Counting", "One electron: −e, e = 1.602 × 10⁻¹⁹ C; zoom out; N_A = 6.022 × 10²³; F = N_A e ≈ 96 485 C/mol; wire counter 1 A = 1 C/s = 6.24 × 10¹⁸ e⁻/s; Q = It; phone 3600 C ≈ 0.037 mol"),
    "scene_09": ("manim_scenes.scene_09_first_law", "Scene09FirstLaw", "Faraday 1833; close-up Cu²⁺ + 2e⁻ → Cu with live counters 2 e⁻ → 1 atom … 8 → 4; m ∝ Q; chain Q ÷F → n_e ÷z → n ×M → m; m = MIt/(zF)"),
    "scene_10": ("manim_scenes.scene_10_second_law", "Scene10SecondLaw", "Three cells in series (Ag, Cu, Al); predict; 6 e⁻ → 6 Ag, 3 Cu, 2 Al atoms; per faraday bars 107.9 / 31.8 / 9.0 g; m ∝ M/z; 1908 silver ampere 1.118 mg/C"),
    "scene_11": ("manim_scenes.scene_11_answer", "Scene11Answer", "The answer: 3D bath, ammeter 2.00 A, clock 20 min; t = 1200 s, Q = 2400 C, n_e = 0.02487 mol, n_Cu = 0.01244 mol, m = 0.790 g (boxed), units check, balance 0.790 g"),
    "scene_12": ("manim_scenes.scene_12_rate", "Scene12Rate", "m vs t lines for 1, 2, 4 A (slope MI/zF); 0.790 g at 20 min on the 2 A line; challenge 4 A → 10 min; 1 A → 40 min; same Q, same copper"),
    "scene_13": ("manim_scenes.scene_13_growth", "Scene13Growth", "3D surface: nuclei → islands → one film, live island count; compact vs branching deposits, same 300 atoms; dendrites in lithium; d = m/(ρA) = 17.6 µm ≈ ¼ hair"),
    "scene_14": ("manim_scenes.scene_14_efficiency", "Scene14Efficiency", "Cathode with H₂ side reaction; 100 charge units → 90 Cu, 10 H₂; hard chrome ≈ a fifth; η_F = 90 %; 0.90 × 0.790 = 0.711 g; Faradaic vs energy efficiency: 1.23 / 1.83 ≈ 67 %"),
    "scene_15": ("manim_scenes.scene_15_industry", "Scene15Industry", "One at a time: chrome tap + circuit board; electrorefining (anode shrinks, cathode grows, slime); Hall–Héroult cell, 15 g can = 160 000 C ≈ 0.5 s at 300 kA; hydrogen electrolyser; same rule"),
    "scene_16": ("manim_scenes.scene_16_insight", "Scene16Insight", "Two questions ticked; synthesis cell + three rules; bath with Q → n(e⁻) → n → m, m = MIt/(zF), 2.00 A × 20 min → 0.790 g; electron → key → smelter; Part 5: dry cell, phone, rusting girder; subscribe"),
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
        ["-m", "utils.electrolysis_data"],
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
