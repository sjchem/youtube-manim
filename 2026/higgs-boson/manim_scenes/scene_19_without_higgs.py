"""Public scene 19 — A universe without the Higgs.

Plays authored sequence(s) 31, 32 (Switch the field off; Why the Higgs matters) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene19WithoutHiggs(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "19")
