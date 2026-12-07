"""Public scene 20 — The mysteries the Higgs left behind.

Plays authored sequence(s) 33, 34 (A finished map with blank spaces; Too light, and talking to itself) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene20Mysteries(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "20")
