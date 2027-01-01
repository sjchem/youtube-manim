"""Command-line entry point for 'The Sun Shouldn't Shine' (PsiField documentary).

Examples:
    python main.py list                 # scene list with timestamps
    python main.py chapters             # YouTube chapter markers
    python main.py preview 11           # fast 480p15 preview of one scene
    python main.py scene 11             # one scene at full quality (1080p30)
    python main.py preview all          # every scene as separate previews
    python main.py preview full         # the whole film at preview quality
    python main.py render               # the whole film at 1080p30: scenes side by side, then joined
    python main.py render --preview --workers 2  # the same at 480p15
    python main.py render --single      # the whole film as one Manim scene (slower)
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
    "scene_01": ("manim_scenes.scene_01_sun", "Scene01Sun", "Dive into the Sun; two protons turn back; the Sun goes dark; a corkscrew gets through a wall"),
    "scene_02": ("manim_scenes.scene_02_psifield", "Scene02PsiField", "The title over a turning corkscrew; four glimpses of what is coming"),
    "scene_03": ("manim_scenes.scene_03_hill", "Scene03Hill", "The push between protons as a hill like Everest: a climb of 21 m; Eddington's reply; 1926"),
    "scene_04": ("manim_scenes.scene_04_atom", "Scene04Atom", "Into a block of atoms; an electron spirals in; de Broglie; 3, 4 and 3½ waves round a nucleus"),
    "scene_05": ("manim_scenes.scene_05_alps", "Scene05Alps", "Schrödinger and an empty equation; a moonlit flight over the Alps; a guitar string; four papers"),
    "scene_06": ("manim_scenes.scene_06_equation", "Scene06Equation", "The line, part by part: curls, land, change; what came of it; only the i is left"),
    "scene_07": ("manim_scenes.scene_07_why_i", "Scene07WhyI", "A wave goes flat; the camera swings round: a turning rope and its two shadows; the corkscrew"),
    "scene_08": ("manim_scenes.scene_08_turn", "Scene08Turn", "i as a quarter turn; Descartes; the letter to Lorentz; slow and fast corkscrews"),
    "scene_09": ("manim_scenes.scene_09_atom_rebuilt", "Scene09AtomRebuilt", "A corkscrew wraps a nucleus; pull against bending; hydrogen's shapes; one red line"),
    "scene_10": ("manim_scenes.scene_10_wave_of_what", "Scene10WaveOfWhat", "Water, air, and what? The charge cloud, one second of spreading beside the Earth, one dot"),
    "scene_11": ("manim_scenes.scene_11_one_dot", "Scene11OneDot", "Two openings; electrons land one by one, 100, 1,000, 16,000: stripes"),
    "scene_12": ("manim_scenes.scene_12_footnote", "Scene12Footnote", "Born's footnote: chance is the wave squared; possibility; the total stays 100 %; dice"),
    "scene_13": ("manim_scenes.scene_13_through", "Scene13Through", "A ball bounces, a wave leaks; 89 % and 11 %; back ×4, through; a memory cell; a thick wall; a door"),
    "scene_14": ("manim_scenes.scene_14_sun_on", "Scene14SunOn", "Atkinson and Houtermans; the leak into the hill; 1 in 6 million; flashes; the Sun lights; 0.3 W against 1.4 W"),
    "scene_15": ("manim_scenes.scene_15_open", "Scene15Open", "A torn wave, one dot, the cat, three answers, the i still argued over, the line again"),
    "scene_16": ("manim_scenes.scene_16_morning", "Scene16Morning", "Two protons, a leak, a flash; eight minutes; sunrise; the channel card"),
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


def _render_job(job: tuple[str, str, str, bool]) -> tuple[str, int, str, float]:
    """One scene in its own process, with its own TeX and partial-movie folders."""
    key, module, class_name, preview = job
    media = PROJECT_ROOT / "media" / "parallel" / ("preview" if preview else "final") / key
    media.mkdir(parents=True, exist_ok=True)
    look = cfg.RENDER
    cmd = [sys.executable, "-m", "manim", "--disable_caching", "--progress_bar", "none", f"-q{look['preview_quality'] if preview else look['youtube_quality']}",
           "--fps", str(look["preview_fps"] if preview else look["fps"]), "-r", str(look["preview_resolution"] if preview else look["resolution"]),
           "--media_dir", str(media), "-o", key, f"{module.replace('.', '/')}.py", class_name]
    began = time.monotonic()
    done = subprocess.run(cmd, cwd=PROJECT_ROOT, check=False, capture_output=True, text=True,
                          env={**os.environ, "PSIFIELD_MEDIA_DIR": str(media), "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1"})
    film = next(iter(sorted(media.glob(f"videos/**/{key}.mp4"), key=lambda p: -p.stat().st_mtime)), None)
    return key, done.returncode or (film is None), str(film) if film and not done.returncode else done.stdout + done.stderr, time.monotonic() - began


def render_parallel(numbers: list[str], workers: int, preview: bool) -> int:
    """Render scenes side by side and join them without re-encoding. Longest scenes start first."""
    keys = [f"scene_{int(n):02d}" for n in numbers] or list(SCENE_MAP)
    jobs = sorted([(k, *SCENE_MAP[k][:2], preview) for k in keys], key=lambda j: -cfg.SCENE_DURATIONS[j[0][-2:]])
    films: dict[str, str] = {}
    with ThreadPoolExecutor(max_workers=max(workers, 1)) as pool:
        for key, code, result, seconds in pool.map(_render_job, jobs):
            print(f"{'ok    ' if not code else 'FAILED'} {key}  {seconds / 60:5.1f} min", flush=True)
            if code:
                print(result[-3000:])
            else:
                films[key] = result
    if len(films) < len(jobs):
        return 1
    out = PROJECT_ROOT / "output"
    out.mkdir(exist_ok=True)
    playlist = out / "parts.txt"
    playlist.write_text("".join(f"file '{films[k]}'\n" for k in keys), encoding="utf-8")
    target = out / f"{cfg.PROJECT_SLUG}{'-preview' if preview else ''}{'' if len(keys) == len(SCENE_MAP) else '-part'}.mp4"
    code = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(playlist), "-c", "copy", str(target)], check=False).returncode
    print(f"{'joined' if not code else 'could not join'}: {target}")
    return code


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
        "quick": [["-m", f"utils.{name}"] for name in ("math_utils", "physics_models", "wave_data", "visual_contract_audit", "transform_cleanup_audit",
                                                        "narration_audit")] + [["-m", "utils.visual_contract_audit", "--negative"]],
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
    if command == "render" and "--single" not in args:
        workers = int(args[args.index("--workers") + 1]) if "--workers" in args else 3
        skip = {args.index("--workers") + 1} if "--workers" in args else set()
        return render_parallel([a for i, a in enumerate(args[1:], 1) if a.isdigit() and i not in skip], workers, "--preview" in args)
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
