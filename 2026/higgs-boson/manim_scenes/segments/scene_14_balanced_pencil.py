"""Sequence 14 — the balanced pencil. A pencil stands on its tip on a grey
floor grid, in 3D. Symmetric: an amber gravity arrow points straight down and
eight faint rays around the tip show that every direction looks the same while
the camera circles. A breath of air (pale wisps) and the pencil falls: its tilt
comes from the equation of a rod toppling about its tip (computed), and it lands
along one ray, which lights up: "gravity did not prefer this direction". It
stands again and falls a different way; a few more falls leave faint marks in
other directions: every direction possible, one chosen. Closing card:
"spontaneous symmetry breaking", "the laws: symmetric ✓", "the outcome: not".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene14BalancedPencil(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "14")

    # --- 0. Balance a pencil on its tip --------------------------------------------------------------------------------------
    stage = Stage(DOWN * 1.2, zoom=1.15, yaw=0.5, pitch=0.32, sway=0.02, distance=22)
    floor = Grid((0.0, 0.0, 0.0), (1, 0, 0), (0, 0, 1), (-4.0, 4.0), (-4.0, 4.0), step=1.0, major=0, color=cfg.MUTED,
                 opacity=0.35, width=1.4)
    stage.add_body(floor)
    tilt, azimuth = Knob(0.0), Knob(0.6)
    pencil = pencil_body(stage, lambda: tilt.value, lambda: azimuth.value, length=2.8)
    show(scene, stage, 1.4)
    play_in(scene, t, 1, *stage.turn(yaw=0.2), run_time=2.0)

    # --- 1. Perfectly symmetric ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    angles = [0.6 + k * PI / 4 for k in range(8)]
    rays = [Segment(np.array([0.35 * np.cos(a), 0.01, 0.35 * np.sin(a)]), np.array([3.4 * np.cos(a), 0.01, 3.4 * np.sin(a)]),
                    cfg.MUTED, width=3, opacity=0.6, dashed=True) for a in angles]
    stage.add_body(*rays)
    hidden(*rays)
    down = VecArrow(RIGHT * 1.6 + UP * 2.4, RIGHT * 1.6 + UP * 0.6, cfg.FORCE, width=0.12)
    g_tag = txt("gravity: straight down", cfg.FONT["label"], cfg.FORCE).next_to(down, RIGHT, buff=0.3)
    fit_width(g_tag, 4.8)
    scene.add(down)
    scene.play(down.grow_in(), FadeIn(g_tag), run_time=0.9)
    same = chip("every direction looks the same", cfg.WHITE, cfg.FONT["label"]).move_to(DOWN * 3.3)
    scene.play(*[stage.fade(r, 1.0) for r in rays], FadeIn(same, shift=UP * 0.1), run_time=1.0)
    play_in(scene, t, 2, *stage.turn(yaw=1.3), run_time=4.0, rate_func=smooth)

    # --- 2. Unstable: a breath of air -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    unstable = chip("but unstable", cfg.RED, cfg.FONT["label"]).move_to(DOWN * 3.3)
    scene.play(fade_through(same, unstable), down.fade_to(0.0), FadeOut(g_tag), run_time=0.8)
    scene.remove(same)
    wisps = VGroup(*[wave_curve(lambda x, k=k: 0.08 * np.sin(5 * x + k), -6.6 + 0.3 * k, -4.4 + 0.3 * k, cfg.STEEL,
                                y0=1.0 - 0.35 * k, width=3) for k in range(3)])
    decorative(wisps)
    scene.play(LaggedStart(*[Create(w) for w in wisps], lag_ratio=0.2), run_time=1.0)
    fall = pm.pencil_fall(0.02, 1.0)
    azimuth.value = angles[2]
    clock = Knob(0.0)
    tilt_driver = VGroup()
    tilt_driver.add_updater(lambda m: setattr(tilt, "value", pm.sample(fall, clock.value)))
    scene.add(tilt_driver)
    scene.play(clock.to(tilt_driver, 1.0, rate_func=linear), FadeOut(wisps), run_time=1.6)
    play_in(scene, t, 3, *stage.turn(yaw=1.0, pitch=0.5), run_time=2.0)

    # --- 3. It lands in one direction -----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    chosen = Segment(np.array([0.35 * np.cos(angles[2]), 0.012, 0.35 * np.sin(angles[2])]),
                     np.array([3.4 * np.cos(angles[2]), 0.012, 3.4 * np.sin(angles[2])]), cfg.GOLD, width=6, opacity=1.0)
    stage.add_body(chosen)
    hidden(chosen)
    one = chip("one direction", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 3.3)
    scene.play(stage.fade(chosen, 1.0), fade_through(unstable, one), run_time=1.0)
    scene.remove(unstable)
    cue(scene, t, beat_time(scene, 3) + 4.0)
    law = txt("gravity did not prefer it", cfg.FONT["label"], cfg.WHITE).move_to(UP * 3.0)
    play_in(scene, t, 4, FadeIn(law, shift=DOWN * 0.1), *stage.turn(yaw=1.4), run_time=3.0)

    # --- 4. Again: a different way ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    tilt_driver.clear_updaters()
    scene.play(tilt.to(tilt_driver, 0.0, rate_func=smooth), stage.fade(chosen, 0.25), FadeOut(law), run_time=1.0)
    marks = [chosen]
    for k, (index, run) in enumerate(((5, 1.4), (7, 0.9), (3, 0.9))):
        azimuth.value = angles[index]
        clock.value = 0.0
        tilt_driver.add_updater(lambda m: setattr(tilt, "value", pm.sample(fall, clock.value)))
        scene.play(clock.to(tilt_driver, 1.0, rate_func=linear), run_time=run)
        tilt_driver.clear_updaters()
        mark = Segment(np.array([0.35 * np.cos(angles[index]), 0.012, 0.35 * np.sin(angles[index])]),
                       np.array([3.4 * np.cos(angles[index]), 0.012, 3.4 * np.sin(angles[index])]), cfg.GOLD, width=5,
                       opacity=1.0)
        stage.add_body(mark)
        hidden(mark)
        scene.play(stage.fade(mark, 0.5), tilt.to(tilt_driver, 0.0, rate_func=smooth), run_time=0.7)
        marks.append(mark)
        if k == 0:
            possible = chip("every direction possible", cfg.WHITE, cfg.FONT["label"]).move_to(DOWN * 3.3)
            scene.play(fade_through(one, possible), run_time=0.7)
            scene.remove(one)
    chosen_tag = chip("only one chosen", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 3.3)
    azimuth.value = angles[1]
    clock.value = 0.0
    tilt_driver.add_updater(lambda m: setattr(tilt, "value", pm.sample(fall, clock.value)))
    play_in(scene, t, 5, clock.to(tilt_driver, 1.0, rate_func=linear), fade_through(possible, chosen_tag), run_time=1.2)
    scene.remove(possible)

    # --- 5. Spontaneous symmetry breaking -------------------------------------------------------------------------------------
    beat(scene, t, 5)
    tilt_driver.clear_updaters()
    name = result_label("spontaneous symmetry breaking", cfg.GOLD, cfg.FONT["section"]).move_to(UP * 3.0)
    fit_width(name, 13.0)
    scene.play(FadeIn(name, shift=DOWN * 0.1), FadeOut(chosen_tag), run_time=0.9)
    laws = VGroup(txt("the laws: symmetric", cfg.FONT["label"], cfg.WHITE), check_mark(0.26)).arrange(RIGHT, buff=0.25)
    outcome = VGroup(txt("the outcome: not", cfg.FONT["label"], cfg.GOLD), cross_mark(0.26)).arrange(RIGHT, buff=0.25)
    pair = VGroup(laws, outcome).arrange(RIGHT, buff=1.0).move_to(DOWN * 3.3)
    cue(scene, t, beat_time(scene, 5) + 2.6)
    scene.play(FadeIn(laws, shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(outcome, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, stage, drift=0.4)
