"""Timing, storyboard and layout checks for one or more scenes, in a private media folder.

Each process gets its own Manim media directory, so several can run side by
side without racing on the TeX cache:

    python -m utils.scene_check 01 --every 2 & python -m utils.scene_check 02 --every 2 & wait
    python -m utils.scene_check 03 --only layout
"""

from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

from manim import config as manim_config


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenes", nargs="+")
    parser.add_argument("--every", default="2")
    parser.add_argument("--width", default="640")
    parser.add_argument("--only", nargs="*", default=["timing", "storyboard", "layout"])
    args = parser.parse_args()
    slot = Path(tempfile.gettempdir()) / "psifield_scene_check" / "_".join([*args.scenes, *args.only])
    slot.mkdir(parents=True, exist_ok=True)
    manim_config.media_dir = str(slot)

    from utils import contact_sheet, layout_audit, storyboard, timing_audit

    jobs = {
        "timing": (timing_audit, ["timing", *args.scenes]),
        "storyboard": (storyboard, ["storyboard", *args.scenes, "--every", args.every, "--width", args.width]),
        "layout": (layout_audit, ["layout", *args.scenes, "--motion", "--safe-area"]),
    }
    worst = 0
    for name in args.only:
        module, argv = jobs[name]
        sys.argv = argv
        code = module.main()
        print(f"[{name}] {' '.join(args.scenes)}: {'OK' if not code else 'FAILED'}", flush=True)
        worst = max(worst, int(code or 0))
        if name == "storyboard":
            for scene in args.scenes:
                sys.argv = ["sheet", f"scene_{int(scene):02d}", "--cols", "4", "--width", "430"]
                contact_sheet.main()
    return worst


if __name__ == "__main__":
    raise SystemExit(main())
