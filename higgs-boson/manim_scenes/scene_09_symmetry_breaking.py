"""Public scene 09 — Spontaneous symmetry breaking.

Plays authored sequence(s) 14, 15 (The balanced pencil; Symmetric laws, lopsided worlds) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene09SymmetryBreaking(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "09")
