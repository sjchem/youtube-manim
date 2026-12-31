"""Public scene 18 — Where your mass really comes from.

Plays authored sequence(s) 30 (Where your mass really comes from) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene18RealOrigin(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "18")
