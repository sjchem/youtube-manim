"""Command-line entry point for 'The Hidden Energy Map' (Thermodynamics, Part 2).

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
    "scene_01": ("manim_scenes.scene_01_puzzle", "Scene01Puzzle", "3D graphite flame: CO and CO₂ rise together (illustrative mix); the question; two measurable burns; the energy building teaser; title"),
    "scene_02": ("manim_scenes.scene_02_room", "Scene02Room", "Cylinder under the air: gas 30 → 60 molecules lifts the piston 1 → 2 L (V ∝ n); heat out + work out; q_p = ΔU + pΔV"),
    "scene_03": ("manim_scenes.scene_03_enthalpy", "Scene03Enthalpy", "H = U + pV as a gold U bar plus a periwinkle 'room' block; q_p = ΔH (conditions); state function; trap 'stored heat'; open beaker"),
    "scene_04": ("manim_scenes.scene_04_dh_du", "Scene04DhDu", "q_p −100 kJ, w −5 kJ → ΔU −105 kJ, ΔH −100 kJ; Δn_g = 2 → 2RT ≈ 5 kJ; ΔH = ΔU + Δn_g RT"),
    "scene_05": ("manim_scenes.scene_05_calorimetry", "Scene05Calorimetry", "3D coffee-cup calorimeter warms 25.0 → 26.5 °C; q_rxn = −q_cal; C 8 kJ/K × 1.5 K = 12 kJ"),
    "scene_06": ("manim_scenes.scene_06_mc_dt", "Scene06McDt", "q = mcΔT: 4.18 kJ into 1 kg water (+1 K) and 1 kg iron (+9.3 K); c ratio ≈ 9"),
    "scene_07": ("manim_scenes.scene_07_bomb_cup", "Scene07BombCup", "3D bomb (rigid: q_V = ΔU) and coffee cup (open: q_p = ΔH); CO burns: −281.8 vs −283.0 kJ, ≈ 1 kJ apart"),
    "scene_08": ("manim_scenes.scene_08_ice", "Scene08Ice", "Computed heating curve of 1 mol water −20 → 120 °C with a melting/boiling molecule box; fusion 6.01, vaporisation 40.79 kJ/mol (≈ 7×)"),
    "scene_09": ("manim_scenes.scene_09_states", "Scene09States", "H₂O(l) −285.8 vs H₂O(g) −241.8: 44 kJ apart; rigid box vs piston: C_v 12.5, C_p 20.8 J, extra R = 8.3 J"),
    "scene_10": ("manim_scenes.scene_10_staircase", "Scene10Staircase", "3D energy building: lift 0 → 3 and detour 0 → 5 → 3 both rise 3 floors; Hess's law"),
    "scene_11": ("manim_scenes.scene_11_solved", "Scene11Solved", "3D energy map: C → CO₂ −393.5; CO → CO₂ −283.0; missing step −110.5 kJ/mol (the central question answered)"),
    "scene_12": ("manim_scenes.scene_12_formation", "Scene12Formation", "Sea level; elements at 0, diamond +1.9; Δ_rH° = Σ products − Σ reactants; methane −890.3 kJ; reverse +890.3, double −1780.6"),
    "scene_13": ("manim_scenes.scene_13_bonds", "Scene13Bonds", "H–H Morse valley 436 kJ/mol; H₂ + Cl₂ → 2HCl: 679 in, 864 out → ≈ −185 kJ (measured −184.6)"),
    "scene_14": ("manim_scenes.scene_14_born_haber", "Scene14BornHaber", "3D NaCl crystal; Born–Haber ladder +108.4 +121 +496 −348.6, lattice −788 inferred, Δ_fH −411.2"),
    "scene_15": ("manim_scenes.scene_15_your_turn", "Scene15YourTurn", "Challenge: CO burns −283.0 → 2CO₂ → 2CO + O₂: reverse +283.0, double +566.0 kJ"),
    "scene_16": ("manim_scenes.scene_16_synthesis", "Scene16Synthesis", "Recap table; ice melts though endothermic; diamond above graphite (−1.9) yet stable; entropy and Gibbs next; subscribe"),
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
        ["-m", "utils.enthalpy_models"],
        ["-m", "utils.enthalpy_data"],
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
