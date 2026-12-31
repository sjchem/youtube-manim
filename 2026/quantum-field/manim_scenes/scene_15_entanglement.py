"""Scene 27 — entanglement. Two panels, A and B, each with a spin of
undecided direction (a slowly turning grey arrow). The singlet state writes
itself, and a red ≠ shows it is not a product of separate states. Seeded
measurement rounds (from the model) fill a tally: A comes out up or down at
random, B always the opposite. Then a 3D vacuum field sheet with two
glowing patches, x and y; a dashed arc links them as G(x, y) = ⟨0|φ̂(x)φ̂(y)|0⟩
writes itself. The correlation function computed for the lattice field is
plotted against distance — high nearby, fading smoothly, never cut off —
with a chip: ⟨φ⟩ = 0 but ⟨φφ⟩ ≠ 0. The scene closes on "the vacuum's
structure reaches across space".
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene15Entanglement(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "15")
