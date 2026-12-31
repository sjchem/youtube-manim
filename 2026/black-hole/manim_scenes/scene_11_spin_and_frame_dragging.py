"""Original sequence 20 — spinning black holes. Three wireframe bodies turn on a 3D stage:
a blue planet, a golden star and a two-armed galaxy of glowing points. A
spinning disc of gas then contracts: its radius shrinks to a third and its
sector pattern whirls nine times faster (computed from a fixed angular
momentum, I ∝ r²), like a skater pulling in their arms. Roy Kerr's medallion
(1963). a* = cJ/GM² and 0 ≤ |a*| ≤ 1 appear, then the outer horizon
r₊ = (GM/c²)(1 + √(1 − a*²)). Finally a slider drives a* from 0 to 0.998: the
dark horizon sphere shrinks from the dashed Schwarzschild size toward half of
it, with live computed readouts of a* and r₊.

Original sequence 21 — frame dragging and the ergosphere. Around a spinning black hole
(a* = 0.95) a flat polar grid is dragged round: every spoke turns at the
computed zero-angular-momentum rate ω(r) = 2ar/A, so the inner rings race
ahead and the spokes wind into spirals. A small Earth with a chip for Gravity
Probe B (2011) notes the tiny terrestrial effect in a gold caption with a dark backing. A pumpkin-shaped orange
wireframe — the computed ergosphere r_E(θ) = 1 + √(1 − a² cos²θ) — wraps the
dark horizon. Glowing test particles inside it are all swept along; one
escapes outward in green. The Penrose process: a gold body enters the
ergosphere and splits; a coral fragment (E < 0, on a dark-backed badge) falls into the horizon and a
green one leaves with more energy than came in. A bar shows the computed ≈ 29 %
of the mass-energy extractable at maximal spin. Finally twin jets of glowing
plasma blast from the poles above a swirling accretion disk (Blandford–Znajek).
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene11SpinAndFrameDragging(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "11")
