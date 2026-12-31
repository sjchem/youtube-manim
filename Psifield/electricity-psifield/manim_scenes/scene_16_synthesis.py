"""Scene 16 — Back to the switch. The opening shot returns: the hero circuit
in the dark, the lever drops, the bulb blooms. Layer by layer the film's
answer is rebuilt on it: blue electrons crawling inside the copper; purple
field arrows and teal rings spreading from the switch; gold energy streaming
through the space between the wires into the bulb. One caption at a time names each layer. Three gold paths lead the eye
toward the bulb as the earlier layers quiet down for the last camera turn. The
PsiField closing card ends the film.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene16Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    add_background(scene, drift=True)
    t, _ = start(scene, "16")

    # --- 0. Flip the switch one more time -------------------------------------------------------------------------
    stage = Stage((0.0, -0.18, 0.0), zoom=1.24, yaw=-0.45, pitch=0.42, sway=0.03)
    floor(stage, -0.6, reach=6.5, opacity=0.12)
    circuit = Circuit3D(stage, electrons=54)
    circuit.electrons.presence = 0.0
    fields = CircuitFields(stage, e_count=4, b_count=3)
    show(scene, stage, 1.0)
    scene.play(circuit.close(rate_func=rate_functions.ease_in_quad), run_time=0.45)
    scene.play(*circuit.light(1.0, rate_func=rate_functions.ease_out_expo), run_time=0.5)
    play_in(scene, t, 1, *stage.turn(yaw=-0.3), run_time=3.0)

    # --- 1. Inside: the crawl ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    drive(stage, circuit.flow, 0.004)
    caption_at = UP * 3.42
    crawl = chip("charge drifts inside the wire", cfg.ELECTRON).move_to(caption_at)
    messenger = chip("the field change spreads", cfg.E_FIELD).move_to(caption_at)
    river = chip("energy flows into the bulb", cfg.ENERGY).move_to(caption_at)
    scene.play(stage.fade(circuit.electrons, 1.0), FadeIn(crawl), run_time=1.5)
    play_in(scene, t, 2, *stage.turn(yaw=-0.1, pitch=0.5), run_time=6.5)

    beat(scene, t, 2)
    scene.play(FadeOut(crawl), stage.fade(circuit.electrons, 0.32), run_time=0.45)
    scene.play(*fields.spread(rate_func=linear), FadeIn(messenger), run_time=1.5)
    play_in(scene, t, 3, *stage.turn(yaw=0.1), run_time=3.5)

    beat(scene, t, 3)
    flow = Knob(0.0)
    lanes = energy_lanes(stage, flow)
    drive(stage, flow, 0.22)
    scene.play(FadeOut(messenger), fields.level.to(stage, 0.16), run_time=0.45)
    scene.play(*[stage.fade(lane, 1.0) for lane in lanes], FadeIn(river), run_time=1.2)
    play_in(scene, t, 4, *stage.turn(yaw=0.3, pitch=0.48), run_time=3.5)

    beat(scene, t, 4)
    play_in(scene, t, 5, *stage.turn(yaw=0.55, pitch=0.53), run_time=5.0)

    beat(scene, t, 5)
    scene.play(FadeOut(river), run_time=0.8)
    play_in(scene, t, 6, *stage.turn(yaw=0.75, pitch=0.49), stage.zoom_to(1.17),
            stage.glide((0.0, -0.05, 0.0)), run_time=8.0)

    # --- 6. This was PsiField ----------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, stage, 1.0)
    card = subscribe_card()
    scene.play(FadeIn(card, shift=UP * 0.15), run_time=1.2)
    finish(scene, t, fill=lambda s: [card.animate(rate_func=linear).scale(1.02)])
