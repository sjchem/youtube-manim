"""Scene 09 — Dirac and antimatter. Dirac's portrait (1928) and his
equation, with green chips for relativity and spin. The relativistic energy
E = ±√(p²c² + m²c⁴) is plotted: a blue positive branch and a mirror-image
negative branch separated by a gap of 2mc², the lower one tagged
"negative energy?" and then "antimatter". A cloud chamber in a magnetic
field (⊙ markers, a lead plate) fills the frame; a seeded droplet track
curls the "wrong" way beside a dashed electron track. Anderson 1932; the
positron chip: same mass, positive charge, confirmed. Then the lesson: a
field sheet whose ripples appear and vanish — quantize the fields — and a
small spring with a mass and a question mark for what comes next.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene05DiracAndAntimatter(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "05")
