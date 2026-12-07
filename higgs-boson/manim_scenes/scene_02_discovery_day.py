"""Public scene 02 — The day physics changed forever.

Plays authored sequence(s) 02, 03 (July fourth, twenty twelve; Forty-eight years of waiting) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene02DiscoveryDay(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "02")
