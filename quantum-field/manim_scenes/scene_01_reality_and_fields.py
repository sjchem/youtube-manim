"""Scene 01 — look at your hand. A glowing holographic hand draws itself;
three chips name what it feels like (solid, weight, space). A lens settles on
the palm and the film zooms through the ladder of matter: Voronoi skin
cells with nuclei; a turning 3D DNA double helix; a 3D atom (a nucleon
cluster inside a seeded electron cloud); a 3D nucleus of protons and
neutrons; a proton with three colour-charged quarks tied by live, wriggling
gluon tubes. The whole ladder then shrinks into a row of icons ending in a
purple question mark: what are electrons and quarks made of?

Scene 02 — ripples, not marbles. A polished electron sphere and a gold
"ball of light" turn on a 3D stage, then both are struck out. A field sheet
spreads beneath the electron: the sphere melts into the sheet and becomes a
glowing travelling ripple, a quantized excitation. Five sheets stack in 3D —
electron, electromagnetic, quark, gluon and Higgs fields — each carrying its
own ripple. Three purple questions follow, then a short journey strip, and
the title card rises over a calm sheet.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene01RealityAndFields(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "01")
