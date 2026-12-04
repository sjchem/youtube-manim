"""Original sequence 13 — the radius of no return. v_e = √(2GM/R) returns, and a gold
"v_e = c?" asks the question. The derivation steps down line by line —
c = √(2GM/R), c² = 2GM/R, R = 2GM/c² — and the result is boxed as r_s.
An orange chip calls the Newtonian route a lucky coincidence; a purple chip
says the real horizon needs general relativity. A glowing Sun shrinks to a
pinpoint inside a purple ring labelled ≈ 3 km; the Earth shrinks to a glass
marble labelled ≈ 9 mm (both computed). Then scale: the Sun sits among the
planets' orbits out to Neptune, and M87*'s horizon (≈ 19 billion km, purple)
swallows the whole system; Sagittarius A* (≈ 12 million km) is a dot inside
Mercury's orbit. Finally a straight line r_s ∝ M: doubling the mass doubles
the radius.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene07RadiusOfNoReturn(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "07")
