"""Scene 35 — a separate closing subscribe card. "THANK YOU FOR WATCHING", a
large gold SUBSCRIBE with a cyan rule and the tagline, over a dim, slowly
turning lensed black hole low in the frame; SUBSCRIBE pulses once.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene35Subscribe(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "35")
    hole, stars = hero(scene, DOWN * 2.65, zoom=0.27, inclination=1.47, speed=0.2)
    card = subscribe_card().move_to(UP * 1.25)
    scene.play(hole.tween("presence", 0.45), stars.tween("presence", 0.6), FadeIn(card.thank_you, shift=DOWN * 0.15),
               run_time=0.8)
    scene.play(FadeIn(card.subscribe, scale=1.12), Create(card.rule), run_time=0.8)
    scene.play(FadeIn(card.tagline, shift=UP * 0.15), run_time=0.6)
    scene.wait(1.6)
    scene.play(Indicate(card.subscribe, color=cfg.WHITE, scale_factor=1.04), run_time=0.8)
    finish(scene, t, fill=lambda s: [hole.tween("inclination", 1.38, run_time=s), hole.tween("zoom", 0.30, run_time=s)])
