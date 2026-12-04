"""Original sequence 29 — black holes have no hair. Two identical lensed black holes side
by side. Golden books stream into the left one and grey rocks into the right,
spiralling in and vanishing. Both settle: beneath each, the same three glowing
dials — M, J, Q — at identical settings, joined by a green equals sign. "M, J, Q"
is written large: three numbers describe a settled black hole. Faint ghosts of
the books fade from the left hole's side and a teal question mark remains:
where did the information go?

Original sequence 30 — can information be destroyed? A golden book catches fire:
flames rise, the book chars and crumbles into falling ash and rising smoke.
The scattered particles are joined by faint teal correlation lines: the
details survive in their positions and correlations — hopeless to recover in
practice, possible in principle. A toy: a pixel picture of a book on a
41 × 41 grid is scrambled by Arnold's cat map, an exactly reversible rule,
into noise; running the rule backwards restores it pixel for pixel (a
metaphor for reversible evolution, not a model of a black hole). Unitarity:
|ψ(t)⟩ = U(t)|ψ(0)⟩ and a boxed U†U = I. But two different books thrown into
two black holes leave the same thermal glow (identical computed Planck
curves, a red equals sign). |ψ⟩⟨ψ| → ρ_thermal: pure to mixed. A red chip:
the information paradox, with U†U = I struck through.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene17InformationParadox(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "17")
