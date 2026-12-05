"""Render the complete film as one deterministic sequence.

Every scene is a ``play_scene(scene)`` function that themes the scene, lands
on its configured duration, and fades out everything except the faint shared
bubble layer. All 3D is drawn by projected stages and live computed images
inside an ordinary Scene, so there is no camera state to reset between
scenes. Every random sample (stars, gas, test particles) is seeded from
``config.SEED``, so two renders are frame-for-frame equal.
"""

from __future__ import annotations

import importlib

from manim import Scene

import config as cfg
from scene_structure import SCENE_MAP

CHAPTERS = tuple(importlib.import_module(module).play_scene for module, _, _ in SCENE_MAP.values())


class FullVideo(Scene):
    """How Does Matter Actually Curve Spacetime? — complete."""

    def construct(self) -> None:
        cfg.apply_project_theme(self, bubbles=False)
        for play in CHAPTERS:
            play(self)
