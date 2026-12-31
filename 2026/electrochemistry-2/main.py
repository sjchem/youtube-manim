"""Command-line entry point for 'Electrochemistry — Where Does Voltage Come From?' (Part 2).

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
    "scene_01": ("manim_scenes.scene_01_identical", "Scene01Identical", "3D copper | copper cell, equal blue: predict the meter, 0.000 V; dilute the left 100×: 0.000 → 0.059 V; a load, electrons dilute → concentrated; Part 1 recap; title"),
    "scene_02": ("manim_scenes.scene_02_voltage", "Scene02Voltage", "Analogy hill: 2 C fall, 3 J released, ΔV = ΔU/q = 1.5 V; 1 V = 1 J/C; AA cell 1 C → 1.5 J; open circuit reads 1.50 V at 0 A; switch closes, current flows"),
    "scene_03": ("manim_scenes.scene_03_boundary", "Scene03Boundary", "Zinc in Zn²⁺: 3D interface, a Zn atom leaves (oxidation), a hydrated Zn²⁺ returns (reduction); predict; leaving and returning rates meet, net current → 0: dynamic equilibrium"),
    "scene_04": ("manim_scenes.scene_04_double_layer", "Scene04DoubleLayer", "Cross-section: surface electrons, waters turn, cations form the compact layer, diffuse cloud thins; φ(x) falls 0.1 V over 0.3 nm ≈ 3 × 10⁸ V/m; zinc vs copper steps; supercapacitor"),
    "scene_05": ("manim_scenes.scene_05_zero", "Scene05Zero", "Voltmeter with one lead: no reading; Everest 8 849 m above sea level; 3D SHE builds (acid, Pt, H₂ bubbles), 2H⁺ + 2e⁻ ⇌ H₂, E° = 0.00 V; Zn vs SHE −0.76 V, Cu vs SHE +0.34 V"),
    "scene_06": ("manim_scenes.scene_06_series", "Scene06Series", "Horizontal E° scale Mg −2.37, Zn −0.76, H 0, Cu +0.34, Ag +0.80; reductions; oxidizing/reducing ends; Zn–Cu rings (Cu cathode); predict Cu–Ag (Cu anode); zinc blocks on a hull, Fe −0.44"),
    "scene_07": ("manim_scenes.scene_07_one_ten", "Scene07OneTen", "Daniell cell reads 1.10 V; vertical ladder with gold span 0.34 − (−0.76) = 1.10 V; trap: Cu + 2Ag⁺, energy ×2 and charge ×2, ratio 1.10 V unchanged; 0.80 − 0.34 = 0.46 V (not 1.26); AA vs D both 1.5 V"),
    "scene_08": ("manim_scenes.scene_08_energy", "Scene08Energy", "One electron 1.602 × 10⁻¹⁹ C; zoom out to a mole (6.022 × 10²³): F ≈ 96 485 C/mol; (C/mol)(J/C) = J/mol; ΔG = −nFE; three sign states; −2(96 485)(1.10) ≈ −212.3 kJ; fuel cell 1.23 V → 237 kJ"),
    "scene_09": ("manim_scenes.scene_09_quotient", "Scene09Quotient", "3D Daniell cell runs: Zn²⁺ 1.0 → 1.9, Cu²⁺ 1.0 → 0.1 M; Q = [Zn²⁺]/[Cu²⁺] (solids = 1, c/c°); Q 1 → 19 while E 1.100 → 1.062 V; flashlight dims (illustrative)"),
    "scene_10": ("manim_scenes.scene_10_nernst", "Scene10Nernst", "ΔG = ΔG° + RT ln Q (standard drive + mixture correction bars); substitute ΔG = −nFE, ΔG° = −nFE°; divide by −nF; E = E° − (RT/nF) ln Q boxed; teal ΔG, rose E, periwinkle Q"),
    "scene_11": ("manim_scenes.scene_11_shortcut", "Scene11Shortcut", "RT/F × ln 10 at 298 K = 0.05916 V; E = E° − (0.05916/n) log Q; Daniell line E vs log Q, intercept 1.10 V at log Q = 0, slope ≈ −30 mV per decade; 25 °C only"),
    "scene_12": ("manim_scenes.scene_12_example", "Scene12Example", "Beakers Zn²⁺ 0.10 M, Cu²⁺ 0.001 M; predict; Q = 100, n = 2, E = 1.10 − 0.05916 ≈ 1.041 V; swapped Q = 0.01 → 1.159 V; points on the line; Part 1 teaser 1.16 V; pH meter 59 mV per unit"),
    "scene_13": ("manim_scenes.scene_13_equilibrium", "Scene13Equilibrium", "Gibbs curve G(ξ) (illustrative) with a rolling marker and tangent; voltmeter bar ∝ −slope; predict; at the minimum slope 0: ΔG = 0, E = 0, Q = K; 0 = E° − (RT/nF) ln K → E° = (RT/nF) ln K; flat phone ≠ equilibrium"),
    "scene_14": ("manim_scenes.scene_14_triangle", "Scene14Triangle", "log K = 2(1.10)/0.05916 ≈ 37.2; log ruler of 37 decades; K ≈ 1.5 × 10³⁷; zinc ions outnumber copper ions; triangle ΔG° — E° — K with ΔG° = −nFE° = −RT ln K, E° = (RT/nF) ln K"),
    "scene_15": ("manim_scenes.scene_15_solved", "Scene15Solved", "Copper cell returns (dilute | concentrated); predict the anode; dilute side dissolves (anode −), concentrated plates (cathode +); E = (0.05916/2) log(0.10/0.001) = 0.059 V; run-down 3/25 → 14/14, meter → 0; nerve K⁺ 28× → −89 mV"),
    "scene_16": ("manim_scenes.scene_16_connection", "Scene16Connection", "Recap cards (double layer, SHE scale, ΔG = −nFE, Nernst); ions jiggle and drift through water; three Part 3 questions; next: Part 3; subscribe"),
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
        ["-m", "utils.echem_data"],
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
