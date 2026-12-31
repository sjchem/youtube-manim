"""Scene 12 — counting photons. A 3D cavity: a wireframe box closed by two
mirror walls, with three gold standing waves breathing inside at
frequencies ω, 2ω and 3ω. The quantized Hamiltonian Ĥ = Σ ħω_k(N̂ + ½)
writes itself, and three chips decode k, λ and N̂. Then three cavity modes
become three ladders side by side. Mode 1 starts in its ground state; one
photon drops onto its first rung and a live energy readout climbs by one
ħω; a second photon climbs it again. Finally a struck-out "a little object
inside a wave" gives way to a boxed "one quantum of excitation of the field".

Scene 13 — creation and annihilation. A purple ladder with one glowing
quantum on it. A curved "a†" arrow lifts the quantum a rung; a curved "a"
arrow lowers it. The two ladder rules write themselves, and the √(n+1)
and √n factors (computed) flash beside each move. N̂ = a†a counts: a live
counter reads the rung. From the vacuum |0⟩ two applications of a† build
|1⟩ and |2⟩. Then the big question: a classical field φ(x) is a curve of
numbers, a quantum field φ̂(x) is an operator at every point (a row of
purple hats); a smooth bump smears it into a well-defined φ̂(f). Finally two
panels: the field operators (what can be measured and excited) and the
state |Ψ⟩ (what the system is doing).
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene07CountingQuanta(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "07")
