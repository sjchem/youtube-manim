"""Scene 21 — how energy enters a resistor. A 3D resistive wire turns
slowly: gold E arrows run along its surface, teal B rings circle it. E × B
points inward: coral arrows converge on the wire from all round, coral energy
streams in through its surface and the wire warms to an orange glow.
Poynting's theorem keeps the books, term by term. In a steady state the
field energy does not change, so the inflow through the surface is exactly
I²R (computed for a 6 V, 2 A wire: 12 W both ways). The fields are steady:
a crossed-out radiating wave makes the point. the paradox, solved. A two-column table fills row by row:
charge transport (electric current, carried by charges, amperes, slow
drift) beside energy transport (electromagnetic energy flux, carried by
fields, watts, fast changes). Then the opening 3D circuit, lit: coral energy
streams leave the battery and flow through the space between and around the
wires toward the bulb, while blue electrons in the wires barely creep. At
the filament the energy enters the material and the bulb blooms. Electrons
are essential, but not packages of energy. Then the next question.

Combines original shots 33, 34 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "21")


class Scene21EnergyIntoMatter(Scene):
    def construct(self) -> None:
        play_scene(self)
