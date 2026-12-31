"""Command-line entry point for 'The Electron That Left Too Early' (PsiField documentary).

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
    "scene_01": ("manim_scenes.scene_01_dust", "Scene01Dust", "A robot on the Moon after sunset; a line of glowing dust; one grain, one electron, already gone"),
    "scene_02": ("manim_scenes.scene_02_psifield", "Scene02PsiField", "Dust drifts into the PsiField title; three glimpses of what is coming"),
    "scene_03": ("manim_scenes.scene_03_price", "Scene03Price", "A coin becomes atoms and a sea of electrons; one jumps and falls back; walls of different height"),
    "scene_04": ("manim_scenes.scene_04_spark", "Scene04Spark", "Hertz's two sparks; a dark box, a pane of glass, a pane of quartz; a crack in the wave"),
    "scene_05": ("manim_scenes.scene_05_wave", "Scene05Wave", "Sea waves wash over pebbles; 81 columns rise together toward a sheet of glass; half a year"),
    "scene_06": ("manim_scenes.scene_06_brighter", "Scene06Brighter", "The photocell; more light, more electrons; two crowds race and their leaders tie"),
    "scene_07": ("manim_scenes.scene_07_colour", "Scene07Colour", "Blinding red does nothing, faint violet works; a rainbow floor from which electrons leap"),
    "scene_08": ("manim_scenes.scene_08_too_early", "Scene08TooEarly", "Flashes and electrons; a flight down a road of time from half a year to three billionths of a second"),
    "scene_09": ("manim_scenes.scene_09_reckless", "Scene09Reckless", "Einstein in 1905; a stream of light breaks into drops; red and violet photons; E = h nu"),
    "scene_10": ("manim_scenes.scene_10_machine_shop", "Scene10MachineShop", "Millikan's bulb: a wheel with three metals, a magnetic knife, a fresh shaving, a beam of light"),
    "scene_11": ("manim_scenes.scene_11_line", "Scene11Line", "A hill of voltage; five hills for five colours; their tops lie on one straight line"),
    "scene_12": ("manim_scenes.scene_12_answer", "Scene12Answer", "Wave and photon side by side; one column breaks through the sheet: the answer; Einstein's equation"),
    "scene_13": ("manim_scenes.scene_13_prizes", "Scene13Prizes", "Two gold medals; Lenard's bitterness; a memory rewritten in 1950"),
    "scene_14": ("manim_scenes.scene_14_light", "Scene14Light", "Single dots become stripes; one photon at a half mirror, one click"),
    "scene_15": ("manim_scenes.scene_15_moon", "Scene15Moon", "A camera chip counts electrons; a solar panel; the eye; dust jumps under ultraviolet; an open question"),
    "scene_16": ("manim_scenes.scene_16_last_clock", "Scene16LastClock", "Forty attoseconds; the Moon's horizon again; the electron was never too early"),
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
                          env={**os.environ, "PSIFIELD_MEDIA_DIR": str(media), "PSIFIELD_PICTURE_WIDTH": "64"})
    return step, done.returncode, done.stdout + done.stderr, time.monotonic() - began


def run_checks(only: list[str] | None = None) -> int:
    """Every audit, up to four at a time. ``python main.py check quick|timing|layout`` runs one group."""
    numbers = [key.removeprefix("scene_") for key in SCENE_MAP]
    groups = {
        "quick": [["-m", f"utils.{name}"] for name in ("math_utils", "physics_models", "photo_data", "moon_render", "visual_contract_audit", "transform_cleanup_audit",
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
