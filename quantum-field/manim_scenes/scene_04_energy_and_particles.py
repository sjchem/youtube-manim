"""Scene 07 — energy comes in lumps. Three red problems of classical physics
(glowing hot objects, stable atoms, light meeting matter). Planck (1900)
turns a smooth energy ramp into a staircase; Einstein (1905) makes light
itself come in quanta, and E = hf writes itself beside a travelling photon.
Then a potassium plate: a few blue photons knock electrons free; a storm of
bright red photons knocks out none. The photon energies computed by the
model (blue above, red below the 2.3 eV work function) label each side.
De Broglie, Heisenberg and Schrödinger line up for the 1920s, Schrödinger's
equation and Hamiltonian write themselves over an evolving purple ψ, and two
green chips are followed by a red one: not compatible with relativity.

Scene 08 — energy becomes matter. E² = p²c² + m²c⁴ is drawn as a live
right triangle: a gold momentum leg pc, an apricot rest-energy leg mc², a
white hypotenuse E. The momentum leg shrinks to nothing and the triangle
collapses onto E = mc², boxed. An arrow turns it around: energy into rest
mass, with a green "conservation laws respected". On a 3D stage two gold
photon wave trains race in from opposite sides, meet in a flash, and an
electron (blue) and a positron (rose) fly apart: γ + γ → e⁻ + e⁺. Then the
reverse: the pair meets and two photons leave back to back. Finally a
"particles: N = 2" counter flickers 2 → 0 → 2 while a fixed-N wavefunction
ψ(x₁, x₂) is struck red, and a purple chip asks for a framework in which
the number of particles can change.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene04EnergyAndParticles(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "04")
