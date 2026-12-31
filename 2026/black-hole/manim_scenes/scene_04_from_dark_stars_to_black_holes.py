"""Original sequence 07 — dark stars. A golden star sheds light in every direction. Over
the curved limb of a planet, three balls are thrown straight up at 0.6, 0.85
and 1.08 times the escape speed (computed trajectories under inverse-square
gravity): the first falls back, the second climbs higher and falls back, the
third never returns. v_e = √(2GM/R) is written large with M and R lit, then
computed escape speeds for the Earth (11 km/s) and the Sun (618 km/s). John
Michell (1783, medallion) imagines a star so compact that v_e > c: Newtonian
light corpuscles rise from its surface and fall back, and the star goes dark.
Laplace (1796). But a nearby ship still catches light that climbed partway
up, so a dark star is not a black hole: a purple chip says a true black hole
needs a new picture of space and time.

Original sequence 08 — from Schwarzschild to Wheeler. Karl Schwarzschild's portrait
(1916) beside Einstein's field equations and an arrow to "first exact
solution". A single round mass sits among faint curvature rings; then
r_s = 2GM/c² is boxed in gold and a purple dashed circle marks that radius
around the mass. Two orange question chips ask whether it is a mathematical
curiosity or something real. A glowing timeline grows along the bottom with
four milestones, each with its own animated icon above it: 1939 Oppenheimer
& Snyder — a ball of dust collapses inside a purple horizon ring; 1963 Kerr —
a wireframe spinning body; 1965 Penrose — converging light rays focus to a
purple point; 1967 Wheeler — the words BLACK HOLE in glowing gold. The
timeline clears and a lone star waits: how does nature build one?
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene04FromDarkStarsToBlackHoles(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "04")
