"""Scene 11 — The switch wakes the field. The hero circuit, dark. The lever
drops; a thin film of charge gathers on the wire surfaces: rose on the wire
from the battery's + end, blue on the other. Purple electric-field arrows
reach across the space between the wires, spreading out from the switch;
teal magnetic rings curl around both wires. The whole pattern is reset and
replayed: it races outward from the switch and reaches the bulb, which
lights as it arrives.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene11Field(Scene):
    def construct(self) -> None:
        play_scene(self)


def surface_film(sign: int, count: int = 28) -> np.ndarray:
    """Points just above a wire's surface: + on the back wire, - on the front wire (schematic)."""
    z = -LOOP_D if sign > 0 else LOOP_D
    xs = np.linspace(-LOOP_W + 0.4, LOOP_W - 0.4, count)
    if sign < 0:
        xs = xs[np.abs(xs - SWITCH_X) > 0.5]
    return np.column_stack([xs, np.full_like(xs, 0.2), np.full_like(xs, z)])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11")

    # --- 0. The moment the switch closes -------------------------------------------------------------------
    stage = Stage((0.0, -0.25, 0.0), zoom=1.23, yaw=-0.35, pitch=0.55, sway=0.03)
    floor(stage, -0.6, reach=6.5, opacity=0.12)
    circuit = Circuit3D(stage)
    fields = CircuitFields(stage, e_count=4, b_count=3)
    plus = GlowDots(surface_film(+1), cfg.POSITIVE, radius=0.05, reach=2.4)
    minus = GlowDots(surface_film(-1), cfg.ELECTRON, radius=0.05, reach=2.4)
    plus.presence = minus.presence = 0.0
    stage.add_body(plus, minus)
    show(scene, stage, 1.0)
    play_in(scene, t, 1, *stage.turn(yaw=-0.25), run_time=2.5)

    # --- 1. A thin film of surface charge ---------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(circuit.close(rate_func=rate_functions.ease_in_quad), run_time=0.5)
    scene.play(stage.fade(plus, 1.0), stage.fade(minus, 1.0), run_time=2.5)
    play_in(scene, t, 2, *stage.turn(yaw=0.1, pitch=0.6), stage.zoom_to(1.24), run_time=10.0)

    # --- 2. The electric field fills the space ----------------------------------------------------------------
    beat(scene, t, 2)
    fields.show_b.value = 0.0
    scene.play(*fields.spread(rate_func=linear), run_time=2.5)
    play_in(scene, t, 3, *stage.turn(yaw=0.3, pitch=0.5), run_time=6.0)

    # --- 3. The magnetic field curls round each wire -------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(fields.show_b.to(stage, 1.0), fields.show_e.to(stage, 0.4), run_time=1.5)
    play_in(scene, t, 4, *stage.turn(yaw=0.55, pitch=0.42), run_time=6.5)

    # --- 4. The pattern races out from the switch -------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(fields.level.to(stage, 0.0), stage.fade(plus, 0.0), stage.fade(minus, 0.0),
               *circuit.light(0.0), run_time=0.8)
    fields.front.value = 0.0
    front = Ball(lambda: along_loop(SWITCH_S + fields.front.value / LOOP_P), 0.12, cfg.E_FIELD, layers=10)
    back = Ball(lambda: along_loop(SWITCH_S - fields.front.value / LOOP_P), 0.12, cfg.E_FIELD, layers=10)
    glows = [Halo(front, cfg.E_FIELD, reach=5.0, peak=0.5), Halo(back, cfg.E_FIELD, reach=5.0, peak=0.5)]
    stage.add_body(*glows, front, back)
    fields.level.value = 1.0
    replay = chip("field change · slowed down", cfg.E_FIELD).move_to(UP * 3.45)
    scene.play(FadeIn(replay), run_time=0.5)
    scene.play(fields.front.to(stage, LOOP_P / 2 + 2.0, rate_func=linear),
               stage.fade(plus, 1.0), stage.fade(minus, 1.0), run_time=2.0)
    scene.play(*circuit.light(1.0, rate_func=rate_functions.ease_out_expo), stage.fade(front, 0.0), stage.fade(back, 0.0),
               *[stage.fade(g, 0.0) for g in glows], run_time=0.8)
    finish(scene, t, stage, drift=0.5)
