"""Original sequence 32 — the singularity. A recap row of the film's icons lights up in
turn — an apple, a curved grid, a star, a horizon, a clock, a ψ — then gives
way to a single glowing purple point. Rings of curvature brighten toward the
centre while a speck spirals in. K = R_μνρσR^μνρσ, and for Schwarzschild
K = 48G²M²/c⁴r⁶ boxed. A computed plot of log K against r/r_s: a finite
green point at the horizon, a red climb without limit as r → 0. Then a
computed Penrose diagram: the exterior diamond and the black-hole interior,
with the singularity as a horizontal purple zig-zag across the top — a moment,
not a place. Infalling worldlines (computed through the horizon) all end on
it, each with a small red mark: geodesic incompleteness. Two chips close the
scene: infinite density? or the edge of our mathematics?
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene19Singularities(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "19")
