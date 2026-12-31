"""Public scene 05 — Fields and their ripples.

Plays authored sequence(s) 08, 09 (What is a field?; Particles are ripples) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene05FieldsAndRipples(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "05")
