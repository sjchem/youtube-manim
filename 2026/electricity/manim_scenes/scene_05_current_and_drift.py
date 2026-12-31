"""Scene 05 — what a current really is. A translucent 3D copper wire with its
electrons drifting; a glowing gold cross-section stands in its middle and
flashes as charge crosses it, while a counter of crossings runs. I = dQ/dt
writes itself beside it; one ampere is one coulomb per second. The electron's
charge (exact SI value) and its reciprocal: 6.24×10^18 electrons per second,
then written out in full. Are they racing? A red "no". deriving the drift speed. The 3D wire's electrons jiggle with no
preference; a gold field arrow appears along the wire and the whole swarm
picks up a slow drift (a blue v_d arrow). A gold cross-section and the
translucent slab of length v_d dt behind it light up: every carrier in the
slab crosses in dt. The derivation builds step by step: volume A v_d dt,
charge n e A v_d dt, I = n e A v_d (boxed), v_d = I/(neA). The numbers go in
(1 mm², 1 A, n ≈ 8.5×10^28 m^-3) and the answer lands: 7.3×10^-5 m/s =
0.073 mm/s. A metre ruler with a crawling dot and a clock sweeping 3.8 hours.
Finally n grows huge while v_d shrinks: huge × tiny = a real current.

Combines original shots 07, 08 without dropping their topics.
"""

from manim import Scene
from manim_scenes.common import end_scene
from manim_scenes.assembly import play_group


def play_scene(scene: Scene) -> None:
    play_group(scene, "05")


class Scene05CurrentAndDrift(Scene):
    def construct(self) -> None:
        play_scene(self)
