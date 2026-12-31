"""Render the complete master class as one deterministic film."""

from __future__ import annotations

import importlib

from manim import Scene

import config as cfg
from main import SCENE_MAP

CHAPTERS = [importlib.import_module(module).play_scene for module, _, _ in SCENE_MAP.values()]


class FullVideo(Scene):
    """Every scene of the master class, in order, over one living background."""

    def construct(self) -> None:
        cfg.apply_project_theme(self, bubbles=False)
        for play in CHAPTERS:
            play(self)
