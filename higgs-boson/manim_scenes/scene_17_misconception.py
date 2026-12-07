"""Public scene 17 — The greatest misconception.

Plays authored sequence(s) 28, 29 (Seventy kilograms; The missing ninety-nine percent) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene17Misconception(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "17")
