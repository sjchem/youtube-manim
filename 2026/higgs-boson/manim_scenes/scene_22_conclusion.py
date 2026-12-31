"""Public scene 22 — The structure of nothing.

Plays authored sequence(s) 37, 38 (The structure of nothing; Stay curious) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene22Conclusion(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "22")
