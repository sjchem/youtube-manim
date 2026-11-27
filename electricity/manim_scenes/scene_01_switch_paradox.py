"""Scene 01 — the light-switch paradox. A 3D circuit turns slowly on its stage:
battery, copper loop, lever switch, bulb. The lever drops and the bulb
blooms at once. The word ELECTRICITY rises over it. The school picture, a
pipe of blue drops flowing like water, is labelled as a metaphor. Then the
camera dives into a translucent copper wire: a swarm of electrons jitters
furiously while one marked electron's average position barely creeps; a live
readout keeps its drift under a millimetre per second and a clock says one
metre takes hours. The bulb returns, lit instantly, beside a large "How?". three clues and the title. A short, cut copper wire on a 3D
stage: electrons fly through it in straight lines at enormous speed, each
with a velocity arrow, in matched opposite pairs, so the net-velocity arrow at
the centre stays at zero. Then two wires with coral energy streaming through
the space between them, outside the copper. Four question chips (electrons?
energy? a wave? deeper?). A glowing journey path lights five stations from
amber to quantum fields. A last look at a slowly turning copper wire, then
the title card.

Combines original shots 01, 02 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "01")


class Scene01SwitchParadox(Scene):
    def construct(self) -> None:
        play_scene(self)
