"""Scene 06 — Why the light seems instant. The 3D circuit, every wire already
packed with electrons. An analogy (chip): a glass tube filled with marbles;
push one in and one pops out at the far end at once. Back on the circuit a
purple pulse, the push, races from the switch round the loop to the bulb
while the electrons barely stir (chip: the push ≈ 200,000 km/s). In the
mains the push reverses: one electron rocks back and forth by about a
quarter of a micrometre. The gold electron at the switch stays put while the
bulb shines.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene06Instant(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06")

    # --- 0. The wire is already full -------------------------------------------------------------------
    stage = Stage((0.0, -0.3, 0.0), zoom=1.3, yaw=-0.5, pitch=0.5, sway=0.03)
    floor(stage, -0.6, reach=6.5, opacity=0.12)
    circuit = Circuit3D(stage, electrons=78)
    show(scene, stage, 1.2)
    play_in(scene, t, 1, *stage.turn(yaw=-0.1, pitch=0.55), run_time=7.5)

    # --- 1. Marbles in a tube (analogy) --------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.7)
    tube = RoundedRectangle(width=11.6, height=0.95, corner_radius=0.47, stroke_color=cfg.GLASS, stroke_width=3,
                            fill_color=cfg.GLASS, fill_opacity=0.06)
    r = 0.4
    xs = np.arange(-5.4, 5.41, 2 * r)
    marbles = VGroup(*[Circle(radius=r * 0.96, stroke_width=0, fill_color=cfg.ELECTRON, fill_opacity=0.9)
                       .set_sheen(-0.4, UL).move_to([x, 0, 0]) for x in xs])
    tag = chip("analogy", cfg.MUTED).move_to(UP * 2.4)
    scene.play(FadeIn(tube), FadeIn(marbles), FadeIn(tag), run_time=1.0)
    newcomer = Circle(radius=r * 0.96, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.95).move_to([-7.0, 0, 0])
    scene.play(FadeIn(newcomer), run_time=0.5)
    scene.play(newcomer.animate.move_to([-6.2, 0, 0]), run_time=0.6)
    scene.play(newcomer.animate(rate_func=rate_functions.ease_out_cubic).move_to([xs[0], 0, 0]),
               marbles.animate(rate_func=rate_functions.ease_out_cubic).shift(RIGHT * 2 * r), run_time=0.5)
    scene.play(marbles[-1].animate.set_fill(cfg.GOLD), run_time=0.4)
    for _ in range(2):
        scene.wait(1.1)
        scene.play(VGroup(newcomer, marbles).animate(rate_func=there_and_back).shift(RIGHT * 0.12), run_time=0.6)
    play_in(scene, t, 2, Indicate(marbles[-1], scale_factor=1.15, color=cfg.GOLD), run_time=1.0)

    # --- 2. The push races round the circuit ----------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.7)
    stage = Stage((0.0, -0.3, 0.0), zoom=1.3, yaw=-0.1, pitch=0.55, sway=0.03)
    floor(stage, -0.6, reach=6.5, opacity=0.12)
    circuit = Circuit3D(stage, electrons=78)
    wave = Knob(0.0)
    pulses = []
    for sign in (1, -1):
        p = Ball(lambda s=sign: along_loop(SWITCH_S + s * wave.value * 0.5), 0.13, cfg.E_FIELD, layers=12)
        p.bias = 10
        g = Halo(p, cfg.E_FIELD, reach=5.0, peak=0.45)
        p.presence = g.presence = 0.0
        pulses += [g, p]
    stage.add_body(*pulses)
    show(scene, stage, 0.8)
    scene.play(circuit.close(), *[stage.fade(b, 1.0) for b in pulses], run_time=0.5)
    scene.play(wave.to(stage, 1.0, rate_func=linear), run_time=1.6)
    scene.play(*circuit.light(1.0, rate_func=rate_functions.ease_out_expo), *[stage.fade(b, 0.0) for b in pulses],
               run_time=0.6)
    speed = chip(f"the push: ≈ {fx(pm.SIGNAL_SPEED / 1e6)},000 km/s", cfg.E_FIELD).move_to(UP * 3.4)
    scene.play(FadeIn(speed, shift=DOWN * 0.1), run_time=0.8)
    play_in(scene, t, 3, *stage.turn(yaw=0.25, pitch=0.45), run_time=6.0)

    # --- 3. Alternating current: they only rock ----------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.7, FadeOut(speed))
    close = Stage((0.0, 0.0, 0.0), zoom=1.25, yaw=-0.45, pitch=0.25, sway=0.02)
    swarm = WireSwarm(close, radius=1.2, length=9.0, count=105, seed=6, jiggle=0.12, dot_radius=0.06)
    clock = Knob(0.0)
    drive(close, clock, 1.0)

    def rock(_m, dt):
        swarm.drift.value = 0.55 * np.sin(2 * np.pi * 0.8 * clock.value)
    close.add_updater(rock)
    marked = Ball(lambda: swarm.where()[0], 0.16, cfg.GOLD, layers=14)
    marked.bias = 60
    close.add_body(Halo(marked, cfg.GOLD, reach=4.2, peak=0.4), marked)
    swarm.run(1.0)
    show(scene, close, 0.9)
    rocknote = chip("≈ ¼ µm  ·  motion magnified", cfg.ELECTRON).move_to(DOWN * 3.1)
    scene.play(FadeIn(rocknote, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 4, *close.turn(yaw=-0.2), close.zoom_to(1.36), run_time=11.0)

    # --- 4. The light arrives before any electron could ------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, close, 0.7, FadeOut(rocknote))
    stage = Stage((0.0, -0.3, 0.0), zoom=1.3, yaw=0.25, pitch=0.45, sway=0.03)
    floor(stage, -0.6, reach=6.5, opacity=0.12)
    circuit = Circuit3D(stage, electrons=78)
    circuit.closed.value = 1.0
    stay = Ball((SWITCH_X - 0.9, 0.0, LOOP_D), 0.13, cfg.GOLD, layers=12)
    stay.bias = 12
    stage.add_body(Halo(stay, cfg.GOLD, reach=4.0, peak=0.4), stay)
    show(scene, stage, 0.8)
    scene.play(*circuit.light(1.0), run_time=0.8)
    finish(scene, t, stage, drift=0.4)
