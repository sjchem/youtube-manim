"""Scene 09 — three very different speeds. A powers-of-ten axis spans
10^-5 to 10^9 m/s. Four glowing markers drop onto it one by one, each with a
stem and a name: the drift speed (blue), copper's Fermi velocity (cyan), a
cable signal (gold), light (white). A purple brace spans nearly thirteen
orders of magnitude. Then the 3D circuit returns, its loop already full of
electrons. The switch closes, and a gold front races away from it in both
directions along the wires; when it reaches the bulb the bulb blooms, while
the electrons have hardly moved. "fast, but never faster than light".
"""

from manim_scenes.common import *

SWITCH_S = (2 * LOOP_W * 2 + 2 * LOOP_D + (LOOP_W - SWITCH_X)) / (4 * LOOP_W + 4 * LOOP_D)
BULB_S = (2 * LOOP_W + LOOP_D) / (4 * LOOP_W + 4 * LOOP_D)


class Scene09ThreeSpeeds(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "09", "Three very different speeds")
    axis = log_axis(-5, 9, length=13.4, at=DOWN * 1.2, tick_every=2, label_size=36)
    unit = txt("speed (m/s)", cfg.FONT["small"], cfg.MUTED).next_to(axis, DOWN, buff=0.35)
    scene.play(Create(axis[0]), FadeIn(axis[1]), FadeIn(unit), run_time=1.2)

    entries = [
        (pm.WIRE.drift_speed, "drift", cfg.ELECTRON, rf"{sci(pm.WIRE.drift_speed, 0)}"),
        (pm.FERMI.v_F, "Fermi velocity", cfg.STATE, rf"{sci(pm.FERMI.v_F, 2)}"),
        (pm.SIGNAL_SPEED, "signal in a cable", cfg.GOLD, r"\sim 10^{8}"),
        (pm.C_LIGHT, "light", cfg.WHITE, r"3\times10^{8}"),
    ]
    heights = [1.6, 1.2, 2.5, 3.8]
    marks = []
    for k, ((value, name, color, tex), h) in enumerate(zip(entries, heights)):
        x = axis.x_of(value)
        base = np.array([x, axis.y, 0.0])
        stem = Line(base, base + UP * h, stroke_color=color, stroke_width=3, stroke_opacity=0.7)
        dot = glow_dot(base, color, 0.13)
        lab = VGroup(txt(name, cfg.FONT["small"], color), eq(tex, cfg.FONT["small"], color)).arrange(DOWN, buff=0.1)
        if k == 0:
            lab.next_to(stem.get_end(), UP, buff=0.12)
        else:
            lab.next_to(stem.get_end(), LEFT, buff=0.18)
        marks.append(VGroup(stem, dot, lab))

    beat_ids = [1, 2, 3, 4]
    for mark, b in zip(marks, beat_ids):
        beat(scene, t, b)
        scene.play(FadeIn(mark[1], scale=1.8), Create(mark[0]), run_time=0.7)
        scene.play(FadeIn(mark[2], shift=UP * 0.1), run_time=0.6)

    # --- 6. Thirteen orders of magnitude --------------------------------------------------------------------------
    beat(scene, t, 5)
    left_x, right_x = axis.x_of(pm.WIRE.drift_speed), axis.x_of(pm.C_LIGHT)
    span = BraceBetweenPoints([left_x, axis.y - 0.95, 0], [right_x, axis.y - 0.95, 0], DOWN, color=cfg.QUANTUM)
    orders = txt(f"nearly {round(pm.orders_of_magnitude())} orders of magnitude", cfg.FONT["body"], cfg.QUANTUM)
    orders.next_to(span, DOWN, buff=0.15)
    scene.play(FadeOut(unit), GrowFromCenter(span), run_time=0.8)
    scene.play(FadeIn(orders), run_time=0.7)

    # --- 7. The charges are already everywhere ------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.6)
    stage = Stage((0.0, -0.3, 0.0), zoom=1.22, yaw=-0.2, pitch=0.6, sway=0.02)
    circuit = Circuit3D(stage, electrons=90)
    show(scene, stage, 1.0)
    everywhere = caption("the charges are already everywhere", cfg.ELECTRON)
    scene.play(FadeIn(everywhere), *stage.turn(yaw=-0.05), run_time=1.6)

    # --- 8. Close the switch: a front races round -----------------------------------------------------------------------
    beat(scene, t, 7)
    front = Knob(0.0)
    k_pts = 8

    def front_pts():
        u = front.value
        offs = np.linspace(0, 0.03, k_pts)
        pts = [along_loop(SWITCH_S + u - o) for o in offs] + [along_loop(SWITCH_S - u + o) for o in offs]
        return np.array(pts) + np.array([0, 0.05, 0])

    wave = GlowDots(front_pts, cfg.GOLD, radius=0.09, reach=3.4)
    wave.bias = 8
    wave.presence = 0.0
    stage.add_body(wave)
    reach = SWITCH_S - BULB_S
    scene.play(circuit.close(rate_func=rate_functions.ease_in_quad), FadeOut(everywhere), run_time=0.6)
    scene.play(stage.fade(wave, 1.0), front.to(stage, 0.2, rate_func=linear), run_time=1.0)
    scene.play(front.to(stage, reach, rate_func=linear), run_time=0.6)
    drive(stage, circuit.flow, 0.004)
    scene.play(*circuit.light(1.0, rate_func=rate_functions.ease_out_expo), front.to(stage, 0.5, rate_func=linear),
               run_time=0.9)
    scene.play(stage.fade(wave, 0.0), run_time=0.5)
    respond = caption("the charges already near the bulb respond", cfg.GOLD)
    scene.play(FadeIn(respond), run_time=0.6)

    # --- 9. Fast, not instantaneous ---------------------------------------------------------------------------------------
    beat(scene, t, 8)
    limit = eq(r"v_{\text{signal}} < c", cfg.FONT["title"], cfg.WHITE).move_to(UP * 3.1)
    scene.play(fade_through(respond, caption("fast, but not instantaneous", cfg.WHITE)), FadeIn(limit), run_time=1.0)
    finish(scene, t, stage)
