"""Scene 02 — Spin a line, get a cone. An upright axis and one leaning white line
through a glowing tip. The line turns once and leaves a grey surface behind
it; both ends sweep, so two cones grow tip to tip: a double cone. A sheet of
glass slides in, level, and the shared curve lights up gold. A radius turns
inside it, always the same length: the circle of Part 1. Last, the glass tips
gently while the cone stands still: only the tilt will change.
"""

from manim_scenes.conic_props import *

C = pm.CONE
SIDE = 4.6


class Scene02Spin(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "Spin a line, get a cone")
    stage = Stage(at=[-2.6, -0.35, 0], zoom=1.2, yaw=0.5, pitch=0.34, distance=26, sway=0.05)
    turn, tilt, lift = Knob(0.0), Knob(0.0), Knob(3.2)

    def end(sign: float) -> np.ndarray:
        a = TAU * turn()
        r = C.k * C.height
        return sign * np.array([r * np.cos(a), C.height, r * np.sin(a)])
    parts = cone_stage(stage, C, tilt, sheet_reach, cfg.CIRC, sweep=turn)
    axis = stage.add_body(on_top(Segment((0, -3.05, 0), (0, 3.05, 0), cfg.PERIWINKLE, 4, 0.9, dashed=True), -30))
    line = stage.add_body(on_top(Segment(lambda: end(-1) * 1.08, lambda: end(1) * 1.08, cfg.WHITE, 8, 1.0), 10))
    tip = stage.add_overlay(spot((0, 0, 0), cfg.WHITE, 0.11))
    hidden(axis, line, tip)
    show(scene, stage, 0.4)

    # --- 0. lean a line, spin it ---------------------------------------------------------------------------------------
    scene.play(stage.fade(axis, 1.0), stage.fade(tip, 1.0), run_time=0.7)
    scene.play(stage.fade(line, 1.0), run_time=0.7)
    cue(scene, t, beat_time(scene, 0) + 4.9)
    play_in(scene, t, 1, turn.to(stage, 1.0, rate_func=smooth), run_time=5.0)

    # --- 1. two cones, tip to tip ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    word = txt("cone", cfg.FONT["title"], cfg.WHITE).move_to([SIDE, 1.6, 0])
    scene.play(FadeIn(word), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 4.6)
    scene.play(turn.to(stage, 1.5), run_time=1.6)                 # the line goes on turning on the finished surface
    double = txt("double cone", cfg.FONT["title"], cfg.WHITE).move_to([SIDE, 1.6, 0])
    cue(scene, t, beat_time(scene, 2) - 3.0)
    scene.play(FadeOut(word), run_time=0.3)
    play_in(scene, t, 2, FadeIn(double), Flash(stage.screen_point((0, 0, 0)), color=cfg.WHITE), run_time=0.8)

    # --- 2. a sheet of glass ---------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    turn.value = 1.0
    moving = lambda: (lambda lo, hi: (lo - lift(), hi - lift()))(*sheet_reach(tilt()))
    parts.glass.reach = lambda _tilt: moving()
    scene.play(FadeOut(double), stage.fade(line, 0.0), stage.fade(axis, 0.5), stage.fade(parts.glass, 1.0), run_time=0.6)
    scene.play(lift.to(stage, 0.0), run_time=1.7)
    scene.play(stage.fade(parts.cut, 1.0), run_time=0.9)
    both = VGroup(txt("on the cone", cfg.FONT["section"], cfg.WHITE), txt("and on the glass", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([SIDE, 1.4, 0])
    play_in(scene, t, 3, FadeIn(both), run_time=0.6)

    # --- 3. level: a circle -------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(both), run_time=0.3)
    q = Knob(0.6)
    y = C.pivot[1]
    r = C.k * y
    rim = lambda: np.array([r * np.cos(q()), y, r * np.sin(q())])
    arm = hidden(on_top(Segment((0, y, 0), rim, cfg.WHITE, 6, 1.0)))
    stage.add_body(arm)
    ends = hidden(spot((0, y, 0), cfg.CIRC, 0.09), spot(rim, cfg.WHITE, 0.09))
    stage.add_overlay(*ends)
    same = txt("same distance", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 2.1, 0])
    scene.play(stage.fade(arm, 1.0), *[stage.fade(p, 1.0) for p in ends], *stage.turn(pitch=0.62), run_time=0.9)
    scene.play(q.to(stage, 0.6 + TAU), FadeIn(same, rate_func=early(0.2)), run_time=3.4)
    circle = curve_name("circle", [SIDE, 0.7, 0])
    scene.play(FadeIn(circle), run_time=0.5)
    play_in(scene, t, 4, q.to(stage, 0.6 + 1.5 * TAU), run_time=2.0)

    # --- 4. only the tilt ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(same), FadeOut(circle), stage.fade(arm, 0.0), *[stage.fade(p, 0.0) for p in ends], *stage.turn(pitch=0.34), run_time=0.8)
    only = VGroup(txt("same cone", cfg.FONT["section"], cfg.MUTED), txt("new tilt", cfg.FONT["title"], cfg.WHITE)).arrange(DOWN, buff=0.3).move_to([SIDE, 1.2, 0])
    parts.cut.tint = lambda: hue(C.e(tilt()))
    cue(scene, t, beat_time(scene, 4) + 2.4)
    scene.play(FadeIn(only), run_time=0.6)
    finish(scene, t, fill=lambda left: [tilt.to(stage, 11.0, rate_func=there_and_back)])
