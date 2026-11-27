"""Scene 22 — particles are ripples in fields. A recap strip: a ball, a wave,
a band. Then a 3D field sheet fills the stage, a mesh of lines that gently
breathes. A single localised ripple (a wave packet) runs across it: a
particle as a quantized excitation. Two sheets, one above the other: the
electron field (blue) and the electromagnetic field (gold), each carrying
its own ripple — an electron and a photon. Three identical ripples cross the
electron sheet: every electron is an excitation of the same field. Paul
Dirac's portrait closes the scene. quantum electrodynamics. Three ingredient chips merge into QED.
Schwinger and Tomonaga's portraits with a medallion for Feynman (the 1940s).
What QED explains, as chips. E = hf beside a travelling photon packet. An
atom's electron drops a level and a photon wriggles away with the
difference. A Feynman diagram builds: two electron lines come in, a wavy
virtual-photon line joins them, they leave deflected; a dashed outline and a
chip insist it is a term in a calculation, not a path. A wire with photons
racing through it is struck out: classical fields emerge from QED in the
appropriate limits.

Combines original shots 35, 36 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "22")


class Scene22QuantumFieldsAndQed(Scene):
    def construct(self) -> None:
        play_scene(self)
