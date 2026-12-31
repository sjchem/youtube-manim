"""Public scene 04 — The problem that puzzled physicists.

Plays authored sequence(s) 06, 07 (Four forces and their messengers; The heavy messengers) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene04TheProblem(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "04")
