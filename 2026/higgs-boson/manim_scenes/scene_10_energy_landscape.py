"""Public scene 10 — The energy landscape.

Plays authored sequence(s) 16, 17 (An energy landscape; A hump in the middle) as one render and
one narration recording. The visual design lives in each sequence's docstring
under ``manim_scenes/segments/``.
"""

from manim import Scene

from manim_scenes.assembly import play_group


class Scene10EnergyLandscape(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    play_group(scene, "10")
