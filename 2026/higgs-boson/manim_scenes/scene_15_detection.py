"""Public scene 15 — Catching the debris.

Plays authored sequence(s) 25, 26 (Catching the debris; The bump at 125) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene15Detection(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "15")
