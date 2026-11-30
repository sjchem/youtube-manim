"""Scene 14 — one field, countless particles. A shrinking row recalls the
old picture (atom → electron, proton, neutron → quarks, gluons). Then an
electron-field sheet fills a 3D stage and a single glowing ripple runs
across it: an electron. The camera pulls back as three more sheets slide
in beneath — electromagnetic (a photon), gluon and Higgs — each with its
own quantum. Finally the electron sheet alone carries five ripples at once:
one field, many particles, and a chip says the particles emerge from the
field rather than building it.

Scene 15 — why every electron is identical. On the left a glowing hand
holds an electron; on the right a seeded spiral galaxy holds another. Three
property rows build between them — rest mass, charge, spin — each value
appearing on both sides (from the model) joined by a green "=". Then a 3D
electron sheet carries both electrons as identical ripples: one field fixes
their properties, while their states (momentum, spin direction, position)
differ. Finally the ripples carry labels "1" and "2"; they swap places and
the swapped picture is exactly the same — no hidden labels.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene08OneFieldIdenticalParticles(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "08")
