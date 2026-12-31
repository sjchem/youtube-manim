"""Command-line entry point for 'What Is Electricity, Really?' (PsiField documentary).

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
    "scene_01": ("manim_scenes.scene_01_switch", "Scene01Switch", "Cold open: 3D circuit in the dark; click, the bulb blooms; dive into the copper: one marked electron jitters but barely creeps; the question"),
    "scene_02": ("manim_scenes.scene_02_psifield", "Scene02PsiField", "Three 3D tokens introduce the copper, electrons and the space around the wires; PsiField title"),
    "scene_03": ("manim_scenes.scene_03_amber", "Scene03Amber", "3D amber bead rubbed, straw lifts; lightning; Franklin 1747 + and −; conventional arrow vs electron flow; Volta's 1800 pile in 3D"),
    "scene_04": ("manim_scenes.scene_04_electron", "Scene04Electron", "3D Thomson tube: beam bends between plates and coil; electron ≈ 1/1836 of a proton (Ψ note)"),
    "scene_05": ("manim_scenes.scene_05_snail", "Scene05Snail", "Glowing copper wire; counting gate; 6 billion billion per second; drift 0.07 mm/s; race: snail beats electron; almost 4 h per metre"),
    "scene_06": ("manim_scenes.scene_06_instant", "Scene06Instant", "Marble tube (analogy); typical cable signal speed; magnified AC rocking; bulb lights before charges travel far"),
    "scene_07": ("manim_scenes.scene_07_copper", "Scene07Copper", "Zoom ×10⁹ into a 3D FCC copper crystal (12 neighbours); ions lock, electrons roam; electron as a spreading wave (de Broglie 1924)"),
    "scene_08": ("manim_scenes.scene_08_crowd", "Scene08Crowd", "Pauli 1925; stadium of energy levels filling up; 3D sphere of electron velocities (Fermi sea) ~1600 km/s; the tilt is the current"),
    "scene_09": ("manim_scenes.scene_09_materials", "Scene09Materials", "Energy 'floors': metal, diamond 5.5 eV, silicon 1.1 eV; doping; transistor 1947"),
    "scene_10": ("manim_scenes.scene_10_heat", "Scene10Heat", "Electron wave glides through a perfect 3D lattice (Bloch 1928); heat-shaking lattice scatters it; filament glows; the puzzle"),
    "scene_11": ("manim_scenes.scene_11_field", "Scene11Field", "3D circuit: switch closes; surface charges; purple E field fills the space; teal B rings; the field pattern races round at ~c"),
    "scene_12": ("manim_scenes.scene_12_energy", "Scene12Energy", "Poynting 1884; 3D two-wire close-up with three direction arrows; gold paths from battery to bulb"),
    "scene_13": ("manim_scenes.scene_13_bulb", "Scene13Bulb", "Gold arrows into a 3D filament; charge remains in the loop; rail analogy, power lines and Maxwell"),
    "scene_14": ("manim_scenes.scene_14_cold", "Scene14Cold", "Resistance falls as the lattice calms; Onnes 1911 mercury 4.2 K: R vanishes; persistent current in a 3D ring; MRI; open question since 1986"),
    "scene_15": ("manim_scenes.scene_15_quantum", "Scene15Quantum", "Quantum field sheets: electron field and electromagnetic field ripples; E = hf photons; QED; a current is not a stream of photons"),
    "scene_16": ("manim_scenes.scene_16_synthesis", "Scene16Synthesis", "The opening circuit returns; three layers get one clear caption each; PsiField closing card"),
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
        ["-m", "utils.physics_models"],
        ["-m", "utils.electricity_data"],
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
