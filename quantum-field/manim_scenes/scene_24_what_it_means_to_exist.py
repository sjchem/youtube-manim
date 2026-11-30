"""Scene 38 — what it means to exist. The glowing hand returns with the
opening question. The ladder of matter replays: molecules → atoms →
electrons and nuclei → quarks and gluons. Then everything dissolves into a
turning 3D tower of five field sheets — electron, electromagnetic, quark,
gluon, Higgs — each carrying its quanta. Five discoveries ring the tower
one by one (vacuum structure, correlations across space, shifted atomic
levels, energy into particles, mass from interacting fields). Three purple
questions follow. A seeded star field, a hand and a light ray share "the
same underlying laws". Finally the closing line, large and gold, holds over
a calm sheet.

Scene 39 — a separate closing subscribe card. "THANK YOU FOR WATCHING",
a large gold SUBSCRIBE with a cyan rule, and the tagline, over a faint
purple field sheet that keeps rippling; SUBSCRIBE pulses once.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene24WhatItMeansToExist(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "24")
