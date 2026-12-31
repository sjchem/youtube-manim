"""Scene 13 — metal, diamond, graphite. Three chips (copper, silicon,
diamond): all made of electron-rich atoms. A metal's band column: the Fermi
level inside an allowed band, empty states just above; a field nudges the top
electrons up into them (green). A 3D diamond cell turns on its stage: every
carbon bonded to four neighbours in tetrahedra (computed diamond-cubic
geometry). Its band column: a full valence band, an empty conduction band
5.5 eV higher, and a thermal kick of 0.026 eV drawn to the same scale (a
sliver). Then 3D graphite: flat honeycomb sheets stacked in layers, with
electrons gliding along the sheets. Same element, different structure.

Combines original shots 21 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "13")


class Scene13MetalDiamondGraphite(Scene):
    def construct(self) -> None:
        play_scene(self)
