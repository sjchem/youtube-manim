"""Scene 05 — The snail in the wire. A glowing 3D copper wire full of
jittering electrons, with a thin gold ring around it: a counting gate (chip
"1 mm² · 1 A"). Electrons stream through the ring (count chip: six billion
billion every second). The camera closes in: each one only shuffles. Pull
back to the whole crowd, then one gold electron and its average speed (Ψ
note: about 0.07 mm per second). A side-view race: a garden snail glides past
the electron to the finish line, and a clock spins through almost four
hours for one metre of wire.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene05Snail(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05")
    W = pm.WIRE

    # --- 0. A wire and a counting gate -----------------------------------------------------------------
    stage = Stage((0.0, -0.1, 0.0), zoom=1.15, yaw=-0.75, pitch=0.3, sway=0.03)
    swarm = WireSwarm(stage, radius=1.2, length=9.1, count=115, seed=5, jiggle=0.15, dot_radius=0.06)
    gate = Hoop((0.0, 0.0, 0.0), 1.32, cfg.GOLD, axis=(1, 0, 0), width=7, stripes=0)
    stage.add_body(gate)
    swarm.run(1.0)
    show(scene, stage, 1.2)
    spec = chip(f"{fx(W.area * 1e6)} mm²  ·  {fx(W.current)} A", cfg.COPPER).move_to(UP * 3.4)
    play_in(scene, t, 1, FadeIn(spec, shift=DOWN * 0.1), *stage.turn(yaw=-0.45), run_time=1.0)
    play_in(scene, t, 1, *stage.turn(yaw=-0.3, pitch=0.34), run_time=5.0)

    # --- 1. Six billion billion per second ----------------------------------------------------------------
    beat(scene, t, 1)
    stream = drive(stage, swarm.drift, 1.4)
    count = chip(f"{fx(W.electrons_per_second // 1e18)} billion billion every second", cfg.WHITE)
    count.move_to(DOWN * 3.1)
    scene.play(FadeIn(count, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 2, *stage.turn(yaw=-0.1), stage.zoom_to(1.25), run_time=8.0)

    # --- 2. Each one shuffles a tiny bit --------------------------------------------------------------------
    beat(scene, t, 2)
    stage.remove_updater(stream)
    scene.play(FadeOut(count), FadeOut(spec), stage.zoom_to(1.48), stage.glide((0.32, -0.4, 0.0)), run_time=2.5)
    drive(stage, swarm.drift, 0.06)
    play_in(scene, t, 3, *stage.turn(yaw=0.05, pitch=0.22), run_time=6.5)

    # --- 3. So many, all together: a strong current -------------------------------------------------------
    beat(scene, t, 3)
    play_in(scene, t, 4, stage.zoom_to(1.05), stage.glide((0.0, -0.1, 0.0)), *stage.turn(yaw=-0.55, pitch=0.4),
            run_time=6.0)

    # --- 4. The average speed ------------------------------------------------------------------------------
    beat(scene, t, 4)
    marked = Ball(lambda: swarm.where()[3], 0.15, cfg.GOLD, layers=14)
    marked.bias = 60
    ring = Halo(marked, cfg.GOLD, reach=4.2, peak=0.4)
    marked.presence = ring.presence = 0.0
    stage.add_body(ring, marked)
    note = psi_note(f"average drift ≈ {fx(W.drift_mm_per_s, 2)} mm per second")
    scene.play(stage.fade(marked, 1.0), stage.fade(ring, 1.0), stage.fade(gate, 0.0), stage.zoom_to(1.35),
               run_time=1.2)
    play_in(scene, t, 5, FadeIn(note, shift=UP * 0.1), *stage.turn(yaw=-0.3), run_time=4.0)

    # --- 5. The race -------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.7, FadeOut(note))
    track = Line(LEFT * 6.6, RIGHT * 6.6, stroke_color=cfg.MUTED, stroke_width=3, stroke_opacity=0.5)
    finish_line = DashedLine(UP * 2.0, DOWN * 0.6, dash_length=0.15, stroke_color=cfg.WHITE).move_to(RIGHT * 5.8 + UP * 0.7)
    lane_y = (1.55, -0.35)
    racer = snail(1.5).move_to([-5.6, lane_y[0], 0])
    electron = electron_dot([-5.6, lane_y[1] + 0.2, 0], 0.16)
    group = VGroup(track.copy().move_to(UP * (lane_y[0] - 0.55)), track.move_to(UP * (lane_y[1] - 0.15)))
    scene.play(FadeIn(group), FadeIn(finish_line), FadeIn(racer), FadeIn(electron), run_time=0.8)
    ratio = pm.SNAIL_MM_S / W.drift_mm_per_s
    span = 11.2
    scene.play(racer.animate(rate_func=linear).shift(RIGHT * span),
               electron.animate(rate_func=linear).shift(RIGHT * span / ratio), run_time=5.0)
    clock = VGroup(Circle(radius=0.75, stroke_color=cfg.WHITE, stroke_width=4),
                   *[Line(UP * 0.62, UP * 0.72, stroke_color=cfg.WHITE, stroke_width=3).rotate(a, about_point=ORIGIN)
                     for a in np.linspace(0, 2 * PI, 12, endpoint=False)])
    hand = Line(ORIGIN, UP * 0.6, stroke_color=cfg.GOLD, stroke_width=5)
    clock.add(hand).move_to(DOWN * 2.55 + LEFT * 2.2)
    hours = chip(f"1 metre ≈ {fx(np.ceil(W.hours_per_metre))} hours", cfg.GOLD).next_to(clock, RIGHT, buff=0.5)
    scene.play(FadeIn(clock), FadeIn(hours, shift=LEFT * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Rotate(hand, -2 * PI * W.hours_per_metre / 2, about_point=clock[0].get_center(),
                                            rate_func=linear),
                                     electron.animate(rate_func=linear).shift(RIGHT * 0.25)])
