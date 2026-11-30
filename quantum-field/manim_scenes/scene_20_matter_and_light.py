"""Scene 32 — matter into light, light into matter. On a 3D stage an
electron and a positron drift together, meet in a flash and vanish; two
gold photon wave trains fly out back to back, each tagged with the electron
rest energy computed by the model, ≈ 511 keV. A PET ring of 36 detector
blocks surrounds a body outline; seeded annihilation points inside emit
back-to-back photon pairs, and the two detectors struck light up together.
Then the reverse: two photon energy bars stack up to the dashed pair
threshold E_CM ≥ 2m_ec² ≈ 1.022 MeV, crossing it, and an e⁻e⁺ pair
appears. A single photon alone fails: its momentum arrow has nothing to
balance it (red cross); with a nucleus to take up the recoil it works
(green). Finally the (p, E) plane: real photons sit on the gold line
E = pc, a purple virtual photon sits off it inside a diagram; energy and
momentum are conserved throughout.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene20MatterAndLight(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "20")
