"""Original sequence 33 — the quantum nature of spacetime. Two panels hold live perspective-projected
3D surfaces: a curved cyan geometry and a purple quantum wave packet.
A question mark separates the two models. ℓ_P = √(ħG/c³) ≈ 1.6×10⁻³⁵ m
(computed). A powers-of-ten ruler from 1 m down to 10⁻³⁶ m places a person,
an atom, a proton and the Planck length, with a brace spanning the computed
≈ 20 orders of magnitude between proton and Planck length. A purple
wireframe of "spacetime foam" seethes with random fluctuations (a cartoon of
fluctuating geometry). Then four candidate pictures, each with a glyph: a
vibrating closed string (string theory, black-hole entropy from microstate
counting); a turning 3D spin network with shaded nodes and a ladder of discrete areas (loop
quantum gravity); a sphere that collapses and bounces (a finite core);
a disk whose boundary glows teal (holography). Three orange question chips
end it — and "no confirmed theory yet".
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene20QuantumSpacetime(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "20")
