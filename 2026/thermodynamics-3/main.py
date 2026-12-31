"""Command-line entry point for 'Why Nature Chooses a Direction' (Thermodynamics, Part 3).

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
    "scene_01": ("manim_scenes.scene_01_backwards", "Scene01Backwards", "3D glass of 41 shards falls and shatters, then the same camera and shards run backwards; coffee 80 → 22 °C; energy balances both ways; the question; title"),
    "scene_02": ("manim_scenes.scene_02_energy_alone", "Scene02EnergyAlone", "Recap ΔU = q + w, q_p = ΔH; downhill examples; 3D ice cube melts (+6.01 kJ/mol); cold pack NH₄NO₃ +25.7 kJ/mol; count particles"),
    "scene_03": ("manim_scenes.scene_03_counting", "Scene03Counting", "Two-halved box, four named molecules: 2 → 4 → 16 arrangements enumerated, sorted into splits 1, 4, 6, 4, 1"),
    "scene_04": ("manim_scenes.scene_04_hundred", "Scene04Hundred", "Share bars for 4, 20, 100 molecules narrowing at 50 %; 2¹⁰⁰ ≈ 1.27 × 10³⁰; P(all left) ≈ 7.9 × 10⁻³¹; mole 6 × 10²³"),
    "scene_05": ("manim_scenes.scene_05_spread", "Scene05Spread", "3D box: 100 molecules behind a partition; wall lifts; left count settles near 50; velocities reversed → the gas gathers back (exact)"),
    "scene_06": ("manim_scenes.scene_06_micro", "Scene06Micro", "Macrostate 3 left / 1 right = 4 microstates; S = k_B ln Ω; k_B = 1.38 × 10⁻²³ J/K"),
    "scene_07": ("manim_scenes.scene_07_log", "Scene07Log", "10 × 20 = 200 pairing grid; ln 200 = ln 10 + ln 20 as added bars; three 3D chambers: expand, warm, melt"),
    "scene_08": ("manim_scenes.scene_08_second_law", "Scene08SecondLaw", "ΔS_total = ΔS_sys + ΔS_surr ≥ 0; 3D freezer: water locks into ice; bars −22.0, +22.8, total +0.8 J/(K mol)"),
    "scene_09": ("manim_scenes.scene_09_hot_cold", "Scene09HotCold", "ΔS = q_rev/T; 3D reservoirs 400 K / 300 K, 600 J: −1.5, +2.0, total +0.5 J/K; reverse −0.5 forbidden; fridge"),
    "scene_10": ("manim_scenes.scene_10_third_law", "Scene10ThirdLaw", "3D 4×4×4 crystal cools 298 → 0 K (zero-point jiggle stays); Ω = 1 → S = k ln 1 = 0; water's S(T) staircase"),
    "scene_11": ("manim_scenes.scene_11_gibbs", "Scene11Gibbs", "Warm-room ice bars: ΔS_sys +22.0, ΔS_surr −21.2, total +0.8 → × (−T) → separate energy view, ΔG −220 J; ΔG = ΔH − TΔS; criteria"),
    "scene_12": ("manim_scenes.scene_12_temperature", "Scene12Temperature", "ΔG(T) for melting: +220 J at −10 °C, −220 J at +10 °C; T = 6010/22 ≈ 273 K; 3D ice cube melts above 0 °C (the answer)"),
    "scene_13": ("manim_scenes.scene_13_four_cases", "Scene13FourCases", "Four schematic ΔG(T) lines (H₂O₂, ozone, melting, freezing); challenge lime kiln 178 kJ / 160 J/K → 1112.5 K ≈ 1100 K"),
    "scene_14": ("manim_scenes.scene_14_equilibrium", "Scene14Equilibrium", "Gibbs valley of A ⇌ B (K = 10): ball rolls to ξ = 0.909; Δ_rG° = −RT ln K = −5.7 kJ; 3D box of 44 flipping molecules"),
    "scene_15": ("manim_scenes.scene_15_possible_fast", "Scene15PossibleFast", "Diamond → graphite ΔG ≈ −2.9 kJ/mol; 3D landscape: ball jiggles in the high valley behind a huge pass"),
    "scene_16": ("manim_scenes.scene_16_synthesis", "Scene16Synthesis", "Three laws + Gibbs table; glass, coffee, ice, gas return; arrow of time; subscribe"),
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
        ["-m", "utils.entropy_models"],
        ["-m", "utils.entropy_data"],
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
