"""Scene 23 — Stay curious. The channel's closing card (thank you, SUBSCRIBE,
stay curious) over a faint unit circle, on which a gold arrow keeps turning
by quarter turns at 30 % opacity: × i, again and again. Values from ``complex_models.HOOK``.
"""

from manim_scenes.complex_props import *

QUARTER = pm.arg_deg(1j)


class Scene23Subscribe(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "23", None)
    plane = ComplexPlane(ORIGIN, 3.2, (-1.3, 1.3), (-1.3, 1.3), grid=False, names=False)
    ring = plane.circle(1.0, cfg.UNIT, 3, 0.35)
    turn = ValueTracker(0.0)
    arrow = plane.arrow(lambda: cmath.rect(1.0, turn.get_value() * pm.DEG), cfg.ZVEC)
    arrow.alpha = 0.3                          # faint: the card stays on top and readable
    plane.group.set_stroke(opacity=0.25)       # stroke only: set_opacity would fill the ring
    backdrop = VGroup(plane.group, ring)
    card = subscribe_card()
    card.tagline[1].become(txt("Keep following the mathematics.", 36, cfg.CYAN).move_to(card.tagline[1]))
    scene.add(backdrop, arrow)
    scene.play(FadeIn(backdrop), arrow.grow_in(), FadeIn(card.thank_you, shift=DOWN * 0.15), run_time=0.8)
    scene.play(FadeIn(card.subscribe, scale=1.12), Create(card.rule), turn.animate.set_value(QUARTER), run_time=1.0)
    scene.play(FadeIn(card.tagline, shift=UP * 0.15), run_time=0.7)
    finish(scene, t, fill=lambda s: [turn.animate(rate_func=linear).set_value(QUARTER * (1 + max(1, round(s / 2)))),
                                     Indicate(card.subscribe, color=cfg.WHITE, scale_factor=1.04)])
