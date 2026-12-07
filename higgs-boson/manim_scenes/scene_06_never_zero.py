"""Public scene 06 — The field that never switches off.

Plays authored sequence(s) 10 (The field that never switches off) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene06NeverZero(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "06")
