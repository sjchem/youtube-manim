"""Command-line entry point for 'Electrochemistry — How Chemistry Creates Electricity' (Part 1).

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
    "scene_01": ("manim_scenes.scene_01_hook", "Scene01Hook", "Phone, car, flashlight light up; 3D cell turns; no turbine/flame/generator; 3D beaker of zinc in CuSO₄ warms 25 → 41 °C; same reaction in a 3D Daniell cell lights a bulb; the question; title"),
    "scene_02": ("manim_scenes.scene_02_electrons", "Scene02Electrons", "3D Zn atom (134 pm) gives 2 gold electrons → Zn²⁺ (74 pm); Cu²⁺ (73 pm) takes them → Cu (128 pm); half-equations; agents; OIL RIG; galvanized roof"),
    "scene_03": ("manim_scenes.scene_03_beaker", "Scene03Beaker", "3D beaker time-lapse: copper coat grows, blue fades; 3D interface: Zn²⁺ leaves with 6 waters, Cu²⁺ lands beside it, 2 e⁻ hop; half-equations add, e⁻ cancel"),
    "scene_04": ("manim_scenes.scene_04_wasted", "Scene04Wasted", "standard maximum work beside the cell; beaker thermometer 25 → 41 °C (illustrative); spontaneous ≠ fast/useful; the two halves pulled apart into two beakers"),
    "scene_05": ("manim_scenes.scene_05_daniell", "Scene05Daniell", "3D Daniell cell assembled piece by piece; predict the electron direction; switch closes, electrons flow Zn → Cu, bulb lights; Daniell 1836, telegraph"),
    "scene_06": ("manim_scenes.scene_06_new_path", "Scene06NewPath", "Beaker vs cell side by side: same equation; short hop vs wire detour; solution warms vs a load does work"),
    "scene_07": ("manim_scenes.scene_07_electrodes", "Scene07Electrodes", "Split 3D interfaces: Zn leaves (anode, oxidation), Cu²⁺ lands (cathode, reduction); counter 2 e⁻ per atom; scales −6.5 g / +6.4 g for 0.1 mol"),
    "scene_08": ("manim_scenes.scene_08_no_bridge", "Scene08NoBridge", "Bridge lifted out; + charge on the zinc side, − on the copper side; current decays I₀e^(−t/τ) (illustrative), opposing voltage → 1.10 V; bulb dark"),
    "scene_09": ("manim_scenes.scene_09_bridge", "Scene09Bridge", "KNO₃ → K⁺ + NO₃⁻; bridge back: NO₃⁻ to the zinc side, K⁺ to the copper side, 2 per event; neutral; no electrons in the bridge; phone separator"),
    "scene_10": ("manim_scenes.scene_10_two_currents", "Scene10TwoCurrents", "Metal: 30 electrons zigzag with a slow drift; solution: cations and anions drift opposite ways; nerves; full cell with e⁻, ion and conventional-current arrows"),
    "scene_11": ("manim_scenes.scene_11_voltage", "Scene11Voltage", "Voltmeter reads 1.10 V with no current; potential ladder +0.34 / −0.76, gap 1.10 V; 1 V = 1 J/C; Volta's pile; 3 cells → 3.30 V"),
    "scene_12": ("manim_scenes.scene_12_gibbs", "Scene12Gibbs", "Running cell; two charge packets on the wire; F × E° gives ≈106 kJ each; ×2 gives ≈212 kJ maximum work; ΔG° = −nFE° alongside the cell"),
    "scene_13": ("manim_scenes.scene_13_backward", "Scene13Backward", "Bulb → DC supply; predict the minimum (> 1.10 V); electrons reverse; zinc plates, copper dissolves; uphill ΔG +212 kJ; galvanic vs electrolytic"),
    "scene_14": ("manim_scenes.scene_14_applications", "Scene14Applications", "One at a time: copper-plating a key, refining copper with anode mud, water splitting H₂ : O₂ = 2 : 1, a phone charging 20 → 100 %"),
    "scene_15": ("manim_scenes.scene_15_signs", "Scene15Signs", "Predict the anode's sign; galvanic anode −, electrolytic anode +; oxidation stays put; table filled row by row; phone electrode switches name; 'an ox, red cat'"),
    "scene_16": ("manim_scenes.scene_16_notation", "Scene16Notation", "Cell morphs into Zn(s) | Zn²⁺(aq) ‖ Cu²⁺(aq) | Cu(s); challenge Mg | Mg²⁺ ‖ Ag⁺ | Ag: anode Mg, e⁻ Mg → Ag, 0.80 − (−2.37) = 3.17 V"),
    "scene_17": ("manim_scenes.scene_17_synthesis", "Scene17Synthesis", "Four recap cards (redox, galvanic cell, voltage ↔ ΔG, electrolysis); beaker vs cell returns; teaser voltmeter 1.10 → 1.16 V on dilution; next: Part 2; subscribe"),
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
