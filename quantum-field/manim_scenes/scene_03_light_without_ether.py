"""Scene 05 — light is a wave of fields. Maxwell's portrait; three chips
(electricity, magnetism, light) slide together under one brace. The vacuum
wave equation writes itself in white. Then c = 1/√(μ0ε0): the two measured
constants drop in and the value computed by the model appears, ≈ 3×10⁸ m/s,
boxed in gold and confirmed green as the speed of light. Finally a 3D
electromagnetic wave runs along a turning axis: a gold electric field in
one plane, a teal magnetic field at right angles, both drawn with live
arrows, regenerating each other.

Scene 06 — no ether required. Three panels: a sound wave of air
molecules, a water wave, and a gold light wave over a purple "?" — what is
light waving in? A haze labelled "luminiferous ether" fills the frame. Then a
Michelson–Morley interferometer (1887) draws itself: source, half-silvered
splitter, two perpendicular arms, mirrors, detector; gold beams travel out
and back while an "ether wind?" arrow sweeps past. The fringes are compared
with a dashed expected shift; the observed fringes do not move, and a red
cross lands on the ether wind. Einstein 1905. Finally the Sun and the Earth
150 million km apart, a light packet crossing in about eight minutes, and
the field's energy density u = ε0|E|²/2 + |B|²/2μ0.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene03LightWithoutEther(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "03")
