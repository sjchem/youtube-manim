"""Scene 30 — horizons and Hawking. Two phasors turn in opposite senses:
positive frequency (cyan) and negative frequency (purple), and a chip says
the split depends on whose clock you use. Two clocks tick, one steadily
(inertial), one at a changing rate (accelerating). The Bogoliubov relation
b̂ = αâ + βâ† is boxed with β glowing: one observer's vacuum contains the
other's particles, shown as a |0⟩ box whose b̂†b̂ counter reads more than
zero. A spacetime diagram returns with the Rindler horizon: the region the
accelerating observer can never see is shaded, dashed entanglement links
cross the horizon, and the visible side reads "thermal". Hawking (1974): a
3D black hole — a dark sphere, a glowing photon ring and a tilted accretion
disc — with faint gold quanta streaming outward; T_H = ħc³/8πGMk_B and
computed temperatures for 1, 10 and 100 solar masses, heavier is colder.
Final chips: not directly measured; analogues explored; particle content
can depend on the observer.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene18HorizonsAndHawking(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "18")
