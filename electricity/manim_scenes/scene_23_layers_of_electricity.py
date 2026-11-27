"""Scene 23 — layers of electricity. The question, large. Three ingredient
cards: the electron field, the electromagnetic field, atomic nuclei.
Electricity is a family of phenomena, not a thing: chips for current, static
charge, sparks and light, with "an electric current" singled out. Then a
tower builds from the bottom, one glowing slab per narrated layer: atom,
bands, filled states, current, energy flow, heat — on a purple foundation,
QED. The closing statement: quantum physics at the scale of everyday life.

Combines original shots 37 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "23")


class Scene23LayersOfElectricity(Scene):
    def construct(self) -> None:
        play_scene(self)
