"""Public scene 13 — What is the Higgs boson really?.

Plays authored sequence(s) 21, 22 (The ocean and the ripple; A strange particle) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene13TheBoson(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "13")
