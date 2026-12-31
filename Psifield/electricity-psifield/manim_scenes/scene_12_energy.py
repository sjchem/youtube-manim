"""Scene 12 — Follow the energy. Between two copper wires, purple and teal
arrows show the local electric and magnetic fields. A gold arrow points
along the wires toward the load. The film pulls back to the full 3D circuit,
where three schematic paths carry the eye from the battery to the bulb.
The field layers dim to give the energy flow a clear foreground.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene12Energy(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12")

    poynting = portrait("poynting", "John Henry Poynting", pm.HISTORY["poynting"], height=3.6)
    scene.play(FadeIn(poynting, shift=UP * 0.15), run_time=1.2)
    play_in(scene, t, 1, poynting.animate(rate_func=linear).scale(1.04), run_time=6.5)

    beat(scene, t, 1)
    scene.play(FadeOut(poynting), run_time=0.55)
    detail = Stage((0.0, 0.56, 0.0), zoom=1.4, yaw=-0.82, pitch=-0.58, sway=0.02)
    for z in (-1.6, 1.6):
        wire = Tube([(-3.35, 0.0, z), (3.35, 0.0, z)], cfg.COPPER, width=19)
        wire.keep_in_frame = True
        detail.add_body(wire)

    # At the midpoint, E points from the positive wire to the negative wire.
    # Conventional currents along +x and -x both contribute B along -y here.
    arrows = [
        Vector(ORIGIN, (0, 0, 1.32), cfg.E_FIELD, width=0.12, tip=0.34),
        Vector(ORIGIN, (0, -1.10, 0), cfg.B_FIELD, width=0.12, tip=0.34),
        Vector(ORIGIN, (2.65, 0, 0), cfg.ENERGY, width=0.16, tip=0.42),
    ]
    detail.add_overlay(*arrows)
    for arrow in arrows:
        arrow.presence = 0.0
    labels = [
        chip("electric field", cfg.E_FIELD).move_to(LEFT * 4.65 + DOWN * 2.85),
        chip("magnetic field", cfg.B_FIELD).move_to(DOWN * 2.85),
        chip("energy toward bulb", cfg.ENERGY).move_to(RIGHT * 4.75 + DOWN * 2.85),
    ]
    show(scene, detail, 0.6)
    scene.play(detail.fade(arrows[0], 1.0), FadeIn(labels[0]), run_time=1.0)
    scene.wait(1.0)
    scene.play(detail.fade(arrows[1], 1.0), FadeIn(labels[1]), run_time=1.0)
    play_in(scene, t, 2, *detail.turn(yaw=-0.74, pitch=-0.62), run_time=3.0)

    beat(scene, t, 2)
    play_in(scene, t, 3, *detail.turn(yaw=-0.68, pitch=-0.66), run_time=1.1)
    scene.play(detail.fade(arrows[2], 1.0), FadeIn(labels[2]), run_time=1.2)
    play_in(scene, t, 3, *detail.turn(yaw=-0.59, pitch=-0.66), run_time=4.0)

    beat(scene, t, 3)
    hide(scene, detail, 0.7, *[FadeOut(label) for label in labels])
    stage = Stage((0.0, -0.3, 0.0), zoom=1.25, yaw=-0.45, pitch=0.56, sway=0.03)
    floor(stage, -0.6, reach=6.5, opacity=0.10)
    circuit = Circuit3D(stage)
    circuit.closed.value = 1.0
    circuit.bulb.glow_ball.presence = circuit.bulb.halo.presence = 0.8
    fields = CircuitFields(stage, e_count=4, b_count=3)
    fields.front.value = LOOP_P
    show(scene, stage, 0.9)
    scene.play(fields.level.to(stage, 0.9), run_time=1.5)
    play_in(scene, t, 4, *stage.turn(yaw=-0.2, pitch=0.6), run_time=5.0)

    beat(scene, t, 4)
    flow = Knob(0.0)
    lanes = energy_lanes(stage, flow)
    drive(stage, flow, 0.22)
    key = chip("gold paths show energy flow", cfg.ENERGY).move_to(UP * 3.48)
    scene.play(*[stage.fade(lane, 1.0) for lane in lanes],
               fields.level.to(stage, 0.18), FadeIn(key), run_time=1.5)
    play_in(scene, t, 5, *stage.turn(yaw=0.30, pitch=0.61), run_time=6.0)

    beat(scene, t, 5)
    play_in(scene, t, 6, *stage.turn(yaw=0.63, pitch=0.47), stage.zoom_to(1.23), run_time=6.0)

    beat(scene, t, 6)
    answer = chip("battery → fields around the wires → bulb", cfg.ENERGY).move_to(UP * 3.48)
    scene.play(FadeOut(key), run_time=0.4)
    scene.play(FadeIn(answer), *stage.turn(yaw=-0.05, pitch=0.54), stage.zoom_to(1.25), run_time=2.5)
    finish(scene, t, stage, drift=0.15)
