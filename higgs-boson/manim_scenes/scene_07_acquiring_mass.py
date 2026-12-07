"""Public scene 07 — How particles acquire mass.

Plays authored sequence(s) 11, 12 (A celebrity at a party; Not friction: coupling) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene07AcquiringMass(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "07")
