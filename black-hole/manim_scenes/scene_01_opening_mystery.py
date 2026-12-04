"""Original sequence 01 — nothing escapes. A lensed starfield fades up and the film's black
hole materialises: a void shadow, a thin golden photon ring and an accretion
disk whose far side is lifted over the top by gravity. Two computed light rays
arrive from the left: one passes outside the critical impact parameter and is
bent away, the other passes inside it and spirals into the shadow; a particle
falls straight in. A small rocket fires its engine and still slides into the
dark. The hole glides aside and two identical clocks start together; the one
deep in the well (purple) falls behind. A row of exact Eddington–Finkelstein
light cones marches toward the horizon and tips over until every future
points inward. The hole returns, larger, as the camera tilts; three red-crossed
chips dismiss the dark star, the cosmic vacuum cleaner and "just strong
gravity"; the image dissolves into a deepening 3D well of spacetime.

Original sequence 02 — four pillars, one mystery. A two-armed spiral galaxy turns on a
3D stage with differential rotation; the camera dives into its bright bulge
until the galaxy dissolves and a small lensed black hole is left at the
centre: Sagittarius A*, about four million Suns (computed label). Two dark
spheres spiral together over a wireframe sheet and send out a quadrupole
gravitational-wave pattern (computed from a leading-order inspiral) before
merging. Four short questions — time, light, inside, information — replace each other
in one inset lower caption over a small hole. Einstein, Schwarzschild, Penrose and
Hawking appear in turn as the narration names them. Four glowing pillars rise
(gravity, quantum mechanics, thermodynamics, information) and lean in to meet
at a black hole. The title card fades in over the dimmed hole, then an apple
falls: gravity.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene01OpeningMystery(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "01")
