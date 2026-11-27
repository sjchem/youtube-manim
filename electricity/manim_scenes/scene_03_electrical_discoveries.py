"""Scene 03 — from sparks to a steady current. A timeline runs along the
bottom (1800 → 1900) with a glowing marker that walks to each discovery.
Portraits come in on the left; each discovery plays on the right:
Volta's pile builds disc by disc on a 3D stage (zinc, brine felt, copper);
a spark spike gives way to a steady current trace; Ørsted's compass needle
swings when the wire carries current; Ohm's V = IR; Faraday's magnet plunges
into a coil and a meter needle kicks only while it moves; Maxwell's
electromagnetic wave travels on a 3D stage, then his own 1865 sentence;
Poynting's name glows as a promise. The scene ends on the open question.

Combines original shots 05 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "03")


class Scene03ElectricalDiscoveries(Scene):
    def construct(self) -> None:
        play_scene(self)
