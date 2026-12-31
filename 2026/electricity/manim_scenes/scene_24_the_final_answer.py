"""Scene 24 — the answer hidden in a light switch. The opening 3D circuit
one last time: the switch drops, the bulb blooms. Inside the wire, electrons
sit in extended purple states, filled by Pauli's rule; a band with its Fermi
level and a tiny drift arrow; then coral energy streams through the space
from battery to bulb. The journey path from the opening lights station by
station — amber, electrons, electromagnetic waves, quantum mechanics,
semiconductors, quantum fields — ending in a chip, "from lighting a room to
powering AI". The closing two lines over a glowing switch. the channel's closing card: thank you, subscribe, stay curious.

Combines original shots 38, 39 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "24")


class Scene24TheFinalAnswer(Scene):
    def construct(self) -> None:
        play_scene(self)
