"""Sequence 43 — stay curious. The channel's closing card: thank you for
watching, subscribe, and "Stay curious." over a faint starfield.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene43Subscribe(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "43")
    stars = Starfield(presence=0.0, drift=0.03)
    scene.add(stars)
    card = subscribe_card()
    scene.play(stars.tween("presence", 0.45), FadeIn(card.thank_you, shift=DOWN * 0.15), run_time=1.0)
    scene.play(FadeIn(card.subscribe, scale=1.06), Create(card.rule), run_time=1.0)
    scene.play(FadeIn(card.tagline, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(card.subscribe, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
