"""Measure the authored length of every narration block of the published scenes.

Each published scene (``main.LEGACY_SCENES``) is split into blocks by
``legacy.mark(scene, i)``. This tool constructs the scene once without
rendering, with pacing switched off, and records per block the authored
seconds of plays and of narration holds. ``manim_scenes.legacy`` scales each
block to its beat window from these numbers. Results go to
``utils/legacy_blocks.json`` with a hash of the scene file, so a later edit
is re-measured automatically.

    python -m utils.legacy_measure            # all published scenes
    python -m utils.legacy_measure 05 07      # some of them
    python -m utils.legacy_measure --check    # verify hashes and print pace factors
"""

from __future__ import annotations

import argparse
import importlib
import json
import os

from manim import config as manim_config

import config as cfg
from main import LEGACY_SCENES, SCENE_MAP


def measure(key: str) -> dict:
    os.environ["TRIG_LEGACY_MEASURE"] = "1"
    from utils.timing_audit import TimingRenderer, camera_class_for

    module_name, class_name, _ = SCENE_MAP[f"scene_{key}"]
    module = importlib.import_module(module_name)
    scene_class = getattr(module, class_name)
    renderer = TimingRenderer(camera_class=camera_class_for(scene_class))
    scene = scene_class(renderer=renderer)
    scene.construct()
    from manim_scenes.legacy import file_hash

    record = scene._legacy_record
    return {"sha": file_hash(module.__file__), "blocks": [[round(p, 4), round(w, 4)] for p, w in record]}


def factors(key: str, blocks: list[list[float]]) -> list[tuple[float, float, float]]:
    from narration import SCRIPT

    beats = SCRIPT[key]
    end = cfg.SCENE_DURATIONS[key] - cfg.TIMING["transition"]
    out = []
    for i, (plays, waits) in enumerate(blocks):
        stop = beats[i + 1][0] if i + 1 < len(beats) else end
        window = stop - beats[i][0]
        out.append((window, plays + waits, window / max(plays + waits, 1e-9)))
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenes", nargs="*")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    manim_config.progress_bar = "none"
    from manim import logger

    logger.setLevel("WARNING")
    from manim_scenes.legacy import BLOCKS_FILE, file_hash, load_blocks
    from narration import SCRIPT

    keys = [f"{int(k):02d}" for k in args.scenes] or list(LEGACY_SCENES)
    data = load_blocks()
    failed = False
    if not args.check:
        for key in keys:
            data[key] = measure(key)
            print(f"scene_{key}: {len(data[key]['blocks'])} blocks measured")
        BLOCKS_FILE.write_text(json.dumps(dict(sorted(data.items())), indent=1) + "\n")
    for key in keys:
        entry = data.get(key)
        module = importlib.import_module(SCENE_MAP[f"scene_{key}"][0])
        if not entry or entry["sha"] != file_hash(module.__file__):
            print(f"scene_{key}: STALE measurement")
            failed = True
            continue
        if len(entry["blocks"]) != len(SCRIPT[key]):
            print(f"scene_{key}: {len(entry['blocks'])} blocks vs {len(SCRIPT[key])} beats")
            failed = True
            continue
        row = factors(key, entry["blocks"])
        worst = min(f for _, _, f in row)
        slowest = max(f for _, _, f in row)
        flag = "  <-- rushed" if worst < 0.55 else ""
        print(f"scene_{key}: pace factors " + " ".join(f"{f:.2f}" for _, _, f in row) + flag)
        failed |= worst < 0.55
        del slowest
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
