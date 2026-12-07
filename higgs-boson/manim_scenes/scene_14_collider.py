"""Public scene 14 — Racing protons, making matter.

Plays authored sequence(s) 23, 24 (Racing protons; Turning energy into matter) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene14Collider(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "14")
