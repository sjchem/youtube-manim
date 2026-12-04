"""Original sequence 22 — glowing whirlpools and an unseen mass. The lensed black hole
glows in its starfield. On a 3D stage, gas in Keplerian orbit (inner rings
faster) swirls into a flat accretion disk and creeps inward, hottest and
whitest at the inner edge, where bright blue-white X-ray flecks flicker; chips
note turbulence and magnetic stresses, millions of degrees, X-rays. A blue
supergiant companion appears beside it and a stream of gas arcs from the star
onto the disk: Cygnus X-1. Then the centre of the Milky Way: stars on
Keplerian ellipses around an empty point. One orbit lights up — S2, e = 0.886,
moving with the computed Kepler timing, slow far out and whipping through
pericentre; chips give ≈ 16 years and thousands of km/s. Kepler's law
M = a³/P² gives ≈ 4 million Suns (computed), and a small lensed black hole
appears at the focus: Sagittarius A*.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene12AccretionAndStellarOrbits(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "12")
