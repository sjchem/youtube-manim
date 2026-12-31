"""Scene 14 — semiconductors. Silicon's bands at absolute zero: a full
valence band, an empty conduction band, beside a faint copy of diamond's much
wider gap. Silicon's 1.12 eV gap is braced. Thermal kicks lift a few electrons
across (glowing arcs); each leaves a rose hole. A neighbour slides into the
hole, then another, so the hole marches the other way like a positive
carrier. Under a field, electrons drift one way in the conduction band and
holes the other way in the valence band. A bar chart of computed gaps
(Cu 0, Ge 0.66, Si 1.12, GaAs 1.42, diamond 5.5 eV) with brackets: metal,
semiconductor, insulator. doping. A flat silicon lattice: every atom bonded to four
neighbours by electron pairs (blue dots on the bonds). One atom becomes
phosphorus: four bonds plus a fifth electron that loosens and drifts off into
the crystal — n-type. Another becomes boron: one bond is an electron short,
a rose hole that a neighbouring electron hops into, so the hole moves — p-type.
σ = e(nμn + pμp) with its terms coloured; a doping dial swings conductivity
across orders of magnitude; a gold field arrow hints at control.

Combines original shots 22, 23 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "14")


class Scene14SemiconductorsAndDoping(Scene):
    def construct(self) -> None:
        play_scene(self)
