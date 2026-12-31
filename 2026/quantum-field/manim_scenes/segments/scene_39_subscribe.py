"""Scene 39 — a separate closing subscribe card. "THANK YOU FOR WATCHING",
a large gold SUBSCRIBE with a cyan rule, and the tagline, over a faint
purple field sheet that keeps rippling; SUBSCRIBE pulses once.
"""

from manim_scenes.common import *


class Scene39Subscribe(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "39")
    clock = Knob(0.0)
    stage = Stage((0.0, -3.0, 0.0), zoom=1.0, yaw=-0.2, pitch=0.5, sway=0.02)
    field_sheet(stage, lambda x, z: calm(x, z, clock.value, 0.07) + packet(x, z, -5.0 + 1.2 * clock.value, 0.4), cfg.FIELD,
                nx=56, nz=10, opacity=0.35, glow=False)
    drive(stage, clock, 1.0)
    card = subscribe_card().move_to(UP * 0.5)
    show(scene, stage, 0.6, FadeIn(card.thank_you, shift=DOWN * 0.15))
    scene.play(FadeIn(card.subscribe, scale=1.12), Create(card.rule), run_time=0.8)
    scene.play(FadeIn(card.tagline, shift=UP * 0.15), run_time=0.6)
    scene.wait(1.5)
    scene.play(Indicate(card.subscribe, color=cfg.WHITE, scale_factor=1.04), run_time=0.8)
    finish(scene, t, stage)
