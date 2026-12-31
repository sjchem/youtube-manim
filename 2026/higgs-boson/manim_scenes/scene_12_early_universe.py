"""Public scene 12 — When the universe acquired masses.

Plays authored sequence(s) 19, 20 (The universe cools; Masses switch on) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene12EarlyUniverse(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "12")
