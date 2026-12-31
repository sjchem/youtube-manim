"""Command-line entry point for 'The Photoelectric Effect: The Electron That Left Too Early'.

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
    "scene_01": ("manim_scenes.scene_01_too_early", "Scene01TooEarly", "Bright red and faint violet on the same caesium photocell; violet frees an electron; the stopwatch compares prompt emission with the 198-day estimate"),
    "scene_02": ("manim_scenes.scene_02_price", "Scene02PriceOfLeaving", "Atoms and a sea of electrons; one electron leaves and is pulled back; φ = 2.14 / 2.75 / 4.65 / 5.65 eV as walls"),
    "scene_03": ("manim_scenes.scene_03_spark", "Scene03SparkInTheDark", "Hertz's two spark gaps and a sheet of glass; Hallwachs's zinc plate losing its charge"),
    "scene_04": ("manim_scenes.scene_04_promises", "Scene04ThreePromises", "A wave rolls over 81 atoms and lifts 81 equal columns toward a coral sheet; three promises"),
    "scene_05": ("manim_scenes.scene_05_machine", "Scene05TheMachine", "The photocell in 3D with its circuit, meter and three knobs"),
    "scene_06": ("manim_scenes.scene_06_brightness", "Scene06KnobBrightness", "Brightness × 2: twice the electrons, same top speed; current against brightness"),
    "scene_07": ("manim_scenes.scene_07_colour", "Scene07KnobColour", "Red × 100: nothing; the colour slides from red to violet; the border at 579 nm"),
    "scene_08": ("manim_scenes.scene_08_hill", "Scene08TheHill", "A 3D voltage hill rises to 0.96 V; I–V curves with one stopping voltage"),
    "scene_09": ("manim_scenes.scene_09_stopwatch", "Scene09TheStopwatch", "1928: < 3 × 10⁻⁹ s; a logarithmic ruler of time; three broken promises"),
    "scene_10": ("manim_scenes.scene_10_lumps", "Scene10LightInLumps", "Photons; E = hν; wave field against photon field; the answer; red falls short"),
    "scene_11": ("manim_scenes.scene_11_equation", "Scene11EinsteinsEquation", "3.10 − 2.14 = 0.96; K_max = hν − φ; why the largest; what each knob does"),
    "scene_12": ("manim_scenes.scene_12_millikan", "Scene12MillikansLine", "V₀ against ν for caesium and sodium: parallel lines of slope h/e"),
    "scene_13": ("manim_scenes.scene_13_your_turn", "Scene13YourTurn", "Sodium 2.75 eV: 500 nm → 2.48 eV, none; 400 nm → 0.35 V"),
    "scene_14": ("manim_scenes.scene_14_counting", "Scene14CountingPhotons", "One electron becomes 1, 3, 9, 27, 81; a night photo built photon by photon"),
    "scene_15": ("manim_scenes.scene_15_dust", "Scene15SunAndDust", "A solar panel lights a lamp; charged dust hovers on the Moon"),
    "scene_16": ("manim_scenes.scene_16_duality", "Scene16WaveOrParticle", "Twelve single photons at a half-silvered mirror; 2,600 dots draw two-slit stripes"),
    "scene_17": ("manim_scenes.scene_17_last_clock", "Scene17TheLastClock", "40 attoseconds on the ruler; the opening returns with photons; subscribe card"),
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
        ["-m", "utils.photo_models"],
        ["-m", "utils.photo_data"],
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
