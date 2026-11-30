"""Scene 35 — where your mass comes from. Two chips: electromagnetism is
weak enough to compute step by step (green), the strong interaction is hard
(red); a glowing hand asks where its mass comes from. "The Higgs gives
everything its mass" is stamped INCOMPLETE. A 3D proton (three colour-
charged quarks, live gluon tubes, a teal sea) turns beside a card: 938.27
MeV, with valence quark masses 2.2, 2.2 and 4.7 MeV. A bar comparison
(computed): the whole proton against the valence sum 9.1 MeV, ≈ 1 %.
"m = E/c²" and "energy bound inside a system adds to its mass". Two green
chips split the credit: Higgs for elementary masses, strong dynamics for
most of ordinary mass. Finally QCD: photons do not couple to each other,
gluons do (a three-gluon vertex); with the coupling near one, a perturbative
series' terms stop shrinking.

Scene 36 — computing the proton. Wilson (1974): lattice gauge theory. A
3D cubic lattice turns slowly: apricot quark sites at the nodes, teal gluon
links between them, the links flickering through seeded sampled values.
The lattice is rebuilt with half the spacing, then half again, and a
caption reads a → 0: the continuum limit. A struck chip denies that space
is a grid. Imaginary time t → −iτ, "statistical sampling" and
"supercomputers" chips, then 2008: experimental masses of the nucleon, Λ,
Δ and Ω drawn as bars, each ticked green — computed from quarks and gluons,
consistent with experiment. Innsbruck 2016: four trapped ions in a line,
laser beams on them, ions flipping between blue and rose as
particle–antiparticle pairs appear in the Schwinger model, beside a rising
(schematic) entanglement curve. Closing chips: not our universe's vacuum;
a controllable system mimicking a field theory; quantum computers may help.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene22ProtonMassAndLattice(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "22")
