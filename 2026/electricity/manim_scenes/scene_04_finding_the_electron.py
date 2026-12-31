"""Scene 04 — Thomson finds the electron. J. J. Thomson's portrait, then a
3D cathode-ray tube on a turning stage: a glass tube, the cathode, a pair of
deflecting plates and a fluorescent screen. A glowing blue beam crosses it.
Charge the plates and the beam bends (a parabola between the plates, a
straight line after); switch on a magnetic field and it bends back. The
charge-to-mass ratio of the electron towers over the hydrogen ion's
(computed: about 1836 times). Thomson's 1897 sentence; the word "electron".
Charge carrier ≠ energy transport. Then: how fast do they move?

Combines original shots 06 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "04")


class Scene04FindingTheElectron(Scene):
    def construct(self) -> None:
        play_scene(self)
