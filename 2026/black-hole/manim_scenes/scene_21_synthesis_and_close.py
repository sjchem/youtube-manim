"""Original sequence 34 — what a black hole really is. The film's black hole returns, large,
in its lensed starfield, the camera slowly tilting around it. Five short prompts
replace each other in one inset lower caption: cause & effect (gold), time (cyan),
information (teal), quantum + gravity (purple), spacetime itself (white). The last prompt fades;
the hole remains, the meeting point of our best theories. A teal network
spreads behind it and relaxes into a smooth spacetime grid — perhaps
spacetime emerges from quantum information. Finally the camera falls toward
the shadow — the glowing disk falls away — until darkness fills the frame, and
the film's title returns as the closing question.

Original sequence 35 — a separate closing subscribe card. "THANK YOU FOR WATCHING", a
large gold SUBSCRIBE with a cyan rule and the tagline, over a dim, slowly
turning lensed black hole low in the frame; SUBSCRIBE pulses once.
"""
from manim import Scene
from manim_scenes.assembly import play_group


class Scene21SynthesisAndClose(Scene):
    def construct(self):
        play_scene(self)


def play_scene(scene):
    play_group(scene, "21")
