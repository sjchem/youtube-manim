"""Public scene 03 — What actually is mass?.

Plays authored sequence(s) 04, 05 (Mass is not weight; Mass is frozen energy) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene03WhatIsMass(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "03")
