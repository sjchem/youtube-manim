"""Play related authored shots as one public scene with one narration track."""
from __future__ import annotations
import importlib
from scene_structure import GROUPS, SEGMENTS


def play_group(scene, key: str) -> None:
    if getattr(scene, "_active_group", None) is not None:
        raise RuntimeError("Scene groups cannot be nested")
    scene._active_group = key
    scene._group_started = float(scene.time)
    try:
        for index, segment in enumerate(GROUPS[key]["segments"]):
            scene._group_part = index
            module, _, _ = SEGMENTS[segment]
            importlib.import_module(module).play_scene(scene)
    finally:
        scene._active_group = None
