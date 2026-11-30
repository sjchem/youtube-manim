"""Scene 31 — quantum electrodynamics. Two field sheets, electron (blue)
and electromagnetic (gold), carry ripples that slide past one another
without effect; four red-crossed chips list what such a universe would lack.
Then gold coupling threads join the sheets wherever the ripples sit, and
three chips name real couplings (electron–light, quark–gluon, many fields–
Higgs). The QED Lagrangian writes itself in white; braces split it into the
free Dirac field (blue), the free electromagnetic field (gold) and the
interaction term, which glows. Feynman (late 1940s) and the one basic
vertex, drawn large. Four small diagrams — annihilation, pair production,
Compton scattering, electron–electron scattering — each built from that
vertex, with their reactions. Finally "a photograph of paths" is struck
out: a diagram is a term in a calculation, amplitude = Σ diagrams.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene19InteractingFields(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "19")
