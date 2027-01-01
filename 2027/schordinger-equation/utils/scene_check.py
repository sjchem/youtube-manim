"""Timing, storyboard and layout checks for many scenes at once, in one command.

Manim is imported once; then one niced child process is forked per job (one
scene × one check), at most ``--jobs`` at a time. Every child has its own
Manim media folder, so jobs never race on the TeX cache:

    python -m utils.scene_check 01 02 03                    # timing + storyboard + layout
    python -m utils.scene_check 07 --only layout
    python -m utils.scene_check all --only timing --fps 30
"""

from __future__ import annotations

import argparse
import os
import sys
import tempfile
import time
from pathlib import Path

from manim import config as manim_config  # noqa: E402

from main import SCENE_MAP  # noqa: E402
from utils import contact_sheet, layout_audit, storyboard, timing_audit  # noqa: E402

ROOT = Path(tempfile.gettempdir()) / "schrodinger_scene_check"


def job(scene: str, check: str, args) -> int:
    # Timing and layout read positions, never pixels, so their live pictures can be tiny.
    os.environ["SCH_PICTURE_WIDTH"] = "260" if check == "storyboard" else "40"
    if check == "timing":
        sys.argv = ["timing", scene, "--fps", str(args.fps)]
        return timing_audit.main()
    if check == "layout":
        sys.argv = ["layout", scene, "--motion", "--safe-area"]
        return layout_audit.main()
    sys.argv = ["storyboard", scene, "--every", str(args.every), "--width", str(args.width)]
    code = storyboard.main()
    sys.argv = ["sheet", f"scene_{scene}", "--cols", str(args.cols), "--width", "430"]
    contact_sheet.main()
    return code


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenes", nargs="+")
    parser.add_argument("--only", nargs="*", default=["timing", "storyboard", "layout"])
    parser.add_argument("--every", type=int, default=2)
    parser.add_argument("--width", type=int, default=640)
    parser.add_argument("--cols", type=int, default=4)
    parser.add_argument("--fps", type=int, default=15)
    parser.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1))
    args = parser.parse_args()
    scenes = [k[-2:] for k in SCENE_MAP] if args.scenes == ["all"] else [f"{int(s):02d}" for s in args.scenes]
    for module, _, _ in (SCENE_MAP[f"scene_{s}"] for s in scenes):
        __import__(module)                             # once, before forking
    waiting = [(s, c) for c in ("layout", "storyboard", "timing") if c in args.only for s in scenes]
    running: dict[int, tuple] = {}
    done: dict[tuple, tuple] = {}
    sys.stdout.flush()
    while waiting or running:
        while waiting and len(running) < args.jobs:
            scene, check = waiting.pop(0)
            slot = ROOT / f"{scene}_{check}"
            slot.mkdir(parents=True, exist_ok=True)
            log = slot / "log.txt"
            pid = os.fork()
            if pid == 0:
                code = 1
                try:
                    os.nice(5)
                    out = os.open(log, os.O_WRONLY | os.O_CREAT | os.O_TRUNC)
                    os.dup2(out, 1)
                    os.dup2(out, 2)
                    manim_config.media_dir = str(slot)
                    code = int(job(scene, check, args) or 0)
                except BaseException:                  # noqa: BLE001 - the parent prints the log
                    import traceback

                    traceback.print_exc()
                finally:
                    sys.stdout.flush()
                    sys.stderr.flush()
                    os._exit(code)
            running[pid] = (scene, check, log, time.time())
        pid, status = os.wait()
        scene, check, log, began = running.pop(pid)
        done[(scene, check)] = (os.waitstatus_to_exitcode(status), log, time.time() - began)
    worst = 0
    for (scene, check), (code, log, took) in sorted(done.items()):
        print(f"{scene} {check:<10} {'OK' if not code else 'FAILED'}  ({took:.0f} s)")
        lines = [ln.rstrip() for ln in log.read_text(errors="replace").splitlines()]
        squeezed = [ln for ln in lines if "before beat" in ln]
        if code:
            print("   " + "\n   ".join([ln for ln in lines if ln and "play" not in ln[-14:]][-14:]))
        elif squeezed:
            print("   " + "\n   ".join(squeezed))
        worst = max(worst, abs(code))
    return 1 if worst else 0


if __name__ == "__main__":
    raise SystemExit(main())
