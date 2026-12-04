"""Original sequence 11 — what the collapse leaves behind. A glowing axis of leftover
core mass (in Suns) runs across the frame. Above the light end, a white dwarf
sits beside the Earth at the same size (electron pressure). Past the 1.4 mark,
a tiny blue-white neutron star sits on a 25 km scale bar — city-sized —
(neutron pressure and nuclear forces). An orange translucent band from 2 to 3
Suns marks the uncertain Tolman–Oppenheimer–Volkoff limit. Beyond it, a star
collapses and a small lensed black hole forms; a second star simply fades
into it with no explosion. Then the Earth and a person appear with their
computed Schwarzschild radii: about 9 mm and about 10⁻²⁵ m.

Original sequence 12 — a zoo of black holes. A logarithmic mass axis from a hundredth of
a Sun to ten billion Suns. Glowing bands rise in turn: stellar-mass (a few to
about a hundred Suns, gold), intermediate-mass (hundreds to hundreds of
thousands, cyan) and supermassive (hundreds of thousands to billions, purple),
each crowned by its own small lensed black hole, bigger for heavier classes.
An orange chip asks how supermassive ones grew so big so early. A dashed teal
band labelled "primordial — hypothetical" spans a wide range. Finally every
icon swells together under one purple chip: an event horizon.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene06RemnantsAndBlackHoleFamilies(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "06")
