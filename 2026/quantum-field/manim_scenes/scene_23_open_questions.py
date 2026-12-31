"""Scene 37 — is there something beneath quantum fields? Three green
chips (matter, the vacuum, interactions) and a purple "the final theory?".
A schematic tilted double-well potential (from the model) draws itself; a
ball rests in the higher valley — the false vacuum — jiggles, then fades
through the barrier along a dashed tunnelling arrow and reappears in the
lower, true vacuum. Chips: metastable depending on masses and high-energy
physics; lifetime vastly longer than the universe; not a threat. Then the
cosmological constant on a powers-of-ten axis: the observed dark-energy
density (~10⁻⁹ J/m³, green) and a naive Planck-cutoff estimate (red),
computed ≈ 10¹¹⁴, with a brace of "~120 orders of magnitude". Einstein's
field equation over a 3D gravity-well mesh; the Planck length √(ħG/c³)
computed ≈ 1.6×10⁻³⁵ m on a length ladder (1 m, atom, proton, Planck).
The Yang–Mills mass gap: an energy spectrum with a gap above the vacuum and
a Clay Millennium Prize chip. Five research directions orbit a purple "?";
"none yet established by experiment"; "Modern physics doesn't yet know."
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene23OpenQuestions(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "23")
