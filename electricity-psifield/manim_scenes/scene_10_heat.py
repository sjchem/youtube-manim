"""Scene 10 — Where the heat comes from. A 3D sheet of copper ions, perfectly
ordered; an electron wave glides across it untouched (Bloch, 1928; chip:
average between scatters). Then imperfection: one ion missing, one odd
impurity, and the lattice starts to shake with heat; the wave breaks into a
ragged ripple and the ions glow orange. The camera cuts to a bulb filament
blazing white-hot. Last, the puzzle: the bulb shines while the electrons
crawl.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene10Heat(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10")

    # --- 0. A perfect lattice: the wave glides --------------------------------------------------------------------
    stage = Stage((0.0, -0.4, 0.0), zoom=1.05, yaw=-0.35, pitch=0.5, sway=0.03)
    plane = IonPlane(stage, n=7, spacing=1.15, radius=0.2, missing=None, impurity=None)
    phase, scatter = Knob(0.0), Knob(0.0)
    drive(stage, phase, 2.6)
    wave = Curve(wave_path(-4.6, 4.6, lambda: phase.value, y=0.55, amp=0.32, k=2.6,
                           scatter=lambda: scatter.value), cfg.ELECTRON, width=5, glow=True)
    wave.bias = 30
    stage.add_body(wave)
    show(scene, stage, 1.2)
    play_in(scene, t, 1, *stage.turn(yaw=0.0, pitch=0.42), run_time=8.0)

    # --- 1. Like light through glass ------------------------------------------------------------------------------
    beat(scene, t, 1)
    past = chip("average distance between scatters", cfg.ELECTRON).move_to(DOWN * 3.1)
    scene.play(FadeIn(past, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 2, *stage.turn(yaw=0.3, pitch=0.38), stage.zoom_to(1.15), run_time=10.0)

    # --- 2. Imperfection and heat scatter it ----------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6, FadeOut(past))
    stage = Stage((0.0, -0.4, 0.0), zoom=1.15, yaw=0.3, pitch=0.38, sway=0.03)
    plane = IonPlane(stage, n=7, spacing=1.15, radius=0.2, missing=(2, 4), impurity=(4, 2))
    glows = [Halo(b, cfg.HEAT, reach=2.4, peak=0.4) for b in plane.balls]
    for g in glows:
        g.presence = 0.0
    stage.add_body(*glows)

    def warm(_m, dt):
        for g in glows:
            g.presence = plane.heat.value
    stage.add_updater(warm)
    drive(stage, phase, 2.6)
    wave = Curve(wave_path(-4.6, 4.6, lambda: phase.value, y=0.55, amp=0.32, k=2.6,
                           scatter=lambda: scatter.value), cfg.ELECTRON, width=5, glow=True)
    wave.bias = 30
    stage.add_body(wave)
    show(scene, stage, 0.6)
    play_in(scene, t, 3, plane.heat.to(stage, 0.5), scatter.to(stage, 0.7), *stage.turn(yaw=0.55), run_time=6.5)

    # --- 3. Shaking makes heat; a filament glows -------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(plane.heat.to(stage, 1.0), scatter.to(stage, 1.0), run_time=3.0)
    hide(scene, stage, 0.6)
    bulb_stage = Stage((0.0, -1.65, 0.0), zoom=3.0, yaw=0.2, pitch=0.15, sway=0.02)
    bulb = Bulb3D(bulb_stage)
    show(scene, bulb_stage, 0.6)
    play_in(scene, t, 4, *bulb.light(1.0, rate_func=rate_functions.ease_in_quad), *bulb_stage.turn(yaw=0.5),
            run_time=4.0)

    # --- 4. The puzzle -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    puzzle = title_card("Where does the\nenergy come from?", "back to the switch")
    fit_width(puzzle, 7.4)
    puzzle.move_to(RIGHT * 3.45 + UP * 0.6)
    scene.play(bulb_stage.glide((-3.75, -1.72, 0.0)), bulb_stage.zoom_to(2.75), run_time=1.15)
    scene.play(FadeIn(puzzle, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, bulb_stage, drift=0.4)
