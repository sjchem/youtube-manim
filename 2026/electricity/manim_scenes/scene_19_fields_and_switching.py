"""Scene 19 — fields. The 3D circuit from the opening returns, switch
closed, bulb lit. Circuit theory names a potential difference and a current
but not where the energy goes (a question mark hangs in the space around the
wires). Maxwell's two stars: a charge with radial gold E arrows and a wire
seen end-on with teal B loops; a jiggled charge sends out expanding ripples
at a finite speed. c = 1/√(μ0ε0) is computed from the two constants and
lands on the speed of light. Radio, light and circuit signals share one
strip of waves. when the switch closes. A flat circuit diagram with an open
switch. It closes: tiny surface charges appear along the wires, rose "+" on
the wire joined to the battery's positive terminal and blue "−" on the wire
joined to its negative terminal, with the steep change across the bulb where
the potential drops (schematic surface-charge picture). Gold arrows inside the
wire follow it round: the field that drives the current. A gold front
spreads from the switch along both wires while faint arcs expand into the
surrounding space. When it reaches the bulb, the filament's own electrons
start to drift and the bulb blooms; an electron marked at the battery stays
where it is.

Combines original shots 30, 31 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "19")


class Scene19FieldsAndSwitching(Scene):
    def construct(self) -> None:
        play_scene(self)
