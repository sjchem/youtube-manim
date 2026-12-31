"""Original sequence 18 — spaghettification. An astronaut falls feet-first toward a lensed
black hole. Blue arrows of pull at the feet are longer than at the head; a
coral double arrow shows the stretch. A ring of free-falling dust deforms
under the tidal pattern — pushed apart along the radial direction, squeezed
together sideways (quadrupole arrows) — beside Δa ≈ 2GML/r³. The astronaut
stretches into a noodle: "spaghettification". Substituting r = r_s gives
Δa ≈ c⁶L/(4G²M²) ∝ 1/M²: ten times the mass, a hundred times gentler. Two
holes compare their horizons: a small ten-solar-mass hole beside a red,
stretched astronaut (≈ 20 million g, computed) and a huge Sagittarius A*
beside an intact one (≈ 10⁻⁴ g, computed).

Original sequence 19 — crossing the horizon. A huge, quiet black hole fills the lower
frame (its disk dimmed: no hot gas) and a tiny astronaut drifts across the
shadow's edge in one piece; muted chips list what does not happen — no
surface, no flash, no frozen moment. Then a computed Eddington–Finkelstein
diagram: radius across, time up, a purple horizon line at r = r_s and the
astronaut's infall worldline (white) passing smoothly through it. Gold
messages sent outward from outside the horizon escape; messages sent from
inside bend back and fall to r = 0. Small light cones inside all point toward
r = 0: smaller r has become the future. Chips give the computed longest
proper time between horizon and singularity — about a minute for
Sagittarius A*, about 0.15 ms for ten Suns. The r = 0 line flares purple
with a question mark. Finally a small black hole begins to spin.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene10TidesAndCrossing(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "10")
