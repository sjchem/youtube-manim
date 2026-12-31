"""Command-line entry point for 'What Is the Higgs Boson, Really?' (PsiField documentary).

Examples:
    python main.py list                 # scene list with timestamps
    python main.py chapters             # YouTube chapter markers
    python main.py preview 11           # fast 480p15 preview of one scene
    python main.py scene 11             # one scene at full quality (1080p30)
    python main.py preview all          # every scene as separate previews
    python main.py preview full         # the whole film at preview quality
    python main.py render               # the whole film at 1080p30
    python main.py check [quick|timing|layout]  # model + spoken numbers + narration + timing + layout audits
    python main.py export [--beats]     # narration scripts, ElevenLabs text and cue sheets
    python main.py audio-check          # recorded narration clips vs scene lengths
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
REPO_ROOT = PROJECT_ROOT.parents[1]
for _path in (str(PROJECT_ROOT), str(REPO_ROOT)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import config as cfg  # noqa: E402

SCENE_MAP: dict[str, tuple[str, str, str]] = {
    "scene_01": ("manim_scenes.scene_01_switch", "Scene01Switch", "A person of light on a violet ocean; the switch flips, the electrons stream away; something answers"),
    "scene_02": ("manim_scenes.scene_02_psifield", "Scene02PsiField", "Three quick glimpses of what is coming, then the PsiField title"),
    "scene_03": ("manim_scenes.scene_03_mass", "Scene03Mass", "Two balls and one push in deep space; a dive to the electron; light always wins the race"),
    "scene_04": ("manim_scenes.scene_04_theory", "Scene04Theory", "Four massless messengers; two turn out heavy; the equations break; 1964"),
    "scene_05": ("manim_scenes.scene_05_always_on", "Scene05AlwaysOn", "Ordinary field sheets settle to zero; one stays high above it, everywhere"),
    "scene_06": ("manim_scenes.scene_06_party", "Scene06Party", "A 3D crowd ignores a photon and swarms a star; then the honey myth is corrected"),
    "scene_07": ("manim_scenes.scene_07_grip", "Scene07Grip", "Particles tied to the field by threads; a grape and a car; mass equals grip times field"),
    "scene_08": ("manim_scenes.scene_08_valley", "Scene08Valley", "A pencil falls; a bowl becomes the Mexican hat; the field rolls into the valley"),
    "scene_09": ("manim_scenes.scene_09_cooling", "Scene09Cooling", "Back to the fireball; the hill rises as the universe cools; masses switch on"),
    "scene_10": ("manim_scenes.scene_10_collider", "Scene10Collider", "A fish in still water; the 27 km ring; two protons crash; energy becomes matter"),
    "scene_11": ("manim_scenes.scene_11_detector", "Scene11Detector", "One in three billion; a 3D detector like an onion; two flashes of light"),
    "scene_12": ("manim_scenes.scene_12_bump", "Scene12Bump", "Pairs sorted by mass; the bump grows; five sigma; Peter Higgs wipes his eyes"),
    "scene_13": ("manim_scenes.scene_13_answer", "Scene13Answer", "The violet ocean struck: the ripple is the boson; the ball rocks in the valley; the bell"),
    "scene_14": ("manim_scenes.scene_14_weight", "Scene14Weight", "A scale, a kilogram out of seventy, a proton full of energy, atoms that swell and fail"),
    "scene_15": ("manim_scenes.scene_15_unknown", "Scene15Unknown", "Unexplained grips, dark matter, a deeper valley far away, two Higgs bosons at once"),
    "scene_16": ("manim_scenes.scene_16_home", "Scene16Home", "The person on the violet ocean again, and the switch left on"),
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


def _run_check(slot: int, step: list[str]) -> tuple[list[str], int, str, float]:
    """One audit in its own process and media folder, so parallel audits never share a TeX cache."""
    media = Path(tempfile.gettempdir()) / "psifield_checks" / f"job_{slot:02d}"
    media.mkdir(parents=True, exist_ok=True)
    began = time.monotonic()
    done = subprocess.run([sys.executable, *step], cwd=PROJECT_ROOT, check=False, capture_output=True, text=True,
                          env={**os.environ, "PSIFIELD_MEDIA_DIR": str(media)})
    return step, done.returncode, done.stdout + done.stderr, time.monotonic() - began


def run_checks(only: list[str] | None = None) -> int:
    """Every audit, up to four at a time. ``python main.py check quick|timing|layout`` runs one group."""
    numbers = [key.removeprefix("scene_") for key in SCENE_MAP]
    groups = {
        "quick": [["-m", f"utils.{name}"] for name in ("math_utils", "physics_models", "higgs_data", "transform_cleanup_audit",
                                                        "narration_audit")],
        "timing": [["-m", "utils.timing_audit", *numbers[k::4], *fps] for fps in ([], ["--fps", "30"]) for k in range(4)]
                  + [["-m", "utils.timing_audit", "--full"]],
        "layout": [["-m", "utils.layout_audit", number, "--motion", "--safe-area"] for number in numbers],
    }
    steps = [step for name, group in groups.items() if not only or name in only for step in group]
    failed = 0
    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        for step, code, output, seconds in pool.map(lambda job: _run_check(*job), enumerate(steps)):
            print(f"{'ok    ' if not code else 'FAILED'} {seconds:6.1f}s  python {' '.join(step)}", flush=True)
            if code:
                failed += 1
                print(output[-4000:], flush=True)
    print(f"{len(steps) - failed} of {len(steps)} checks passed")
    return 1 if failed else 0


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
        return run_checks(sys.argv[2:])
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
