"""Public scene 21 — Vacuum stability and Higgs factories.

Plays authored sequence(s) 35, 36 (Is our vacuum stable?; Higgs factories) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene21VacuumAndFuture(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "21")
