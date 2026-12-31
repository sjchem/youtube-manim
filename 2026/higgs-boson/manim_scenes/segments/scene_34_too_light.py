"""Sequence 34 — two open questions. An energy ladder pictures the hierarchy between the Higgs scale and a much higher theoretical scale. Narration frames naturalness as a puzzle, not proof of new particles. A balanced pencil is an analogy. A Higgs self-interaction vertex sits beside a changing hat profile, explained with words instead of a Greek-parameter formula. Producing Higgs pairs offers a way to test this self-interaction; the collision is shown schematically.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene34TooLight(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "34")
    mH = pm.MASS_MEV["higgs"] / 1000
    orders = pm.hierarchy_orders()

    # --- 0. The hierarchy problem --------------------------------------------------------------------------------------------------
    head = chip("4 · the hierarchy problem", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.1)
    lo, hi = 0, int(np.ceil(np.log10(pm.PLANCK_GEV)))
    ladder = NumberLine(x_range=[lo, hi, 1], length=5.0, rotation=PI / 2, color=cfg.MUTED, include_ticks=True,
                        tick_size=0.06, stroke_width=4).move_to(LEFT * 3.6 + DOWN * 0.75)
    marks = VGroup(*[eq(rf"10^{{{k}}}", cfg.FONT["small"], cfg.MUTED).next_to(ladder.n2p(k), LEFT, buff=0.25)
                     for k in range(lo, hi + 1, 5)])
    unit = txt("GeV", cfg.FONT["small"], cfg.MUTED).next_to(marks[-1], LEFT, buff=0.2)
    y_h, y_p = ladder.n2p(np.log10(mH)), ladder.n2p(np.log10(pm.PLANCK_GEV))
    h = token("H", 0.32, glow=0.8).move_to(y_h + RIGHT * 0.65)
    planck = VGroup(Dot(y_p, radius=0.12, color=cfg.GOLD),
                    txt("Planck energy", cfg.FONT["label"], cfg.GOLD).next_to(y_p, RIGHT, buff=0.35))
    h_tag = txt(f"Higgs: {fx(mH, 0)} GeV", cfg.FONT["label"], cfg.HIGGS).next_to(h, RIGHT, buff=0.3)
    scene.play(FadeIn(head, shift=DOWN * 0.1), Create(ladder), FadeIn(marks), FadeIn(unit), run_time=1.2)
    scene.play(FadeIn(h, scale=0.7), FadeIn(h_tag), FadeIn(planck), run_time=0.9)
    pulls = VGroup(*[Arrow(y_h + RIGHT * (1.9 + 0.7 * k) + UP * 0.3, y_h + RIGHT * (1.9 + 0.7 * k) + UP * (2.4 + 0.5 * k),
                           buff=0, color=cfg.GOLD, stroke_width=6) for k in range(3)])
    quantum = txt("sensitivity to higher energies", cfg.FONT["label"], cfg.GOLD).move_to(RIGHT * 3.4 + UP * 0.9)
    cue(scene, t, 4.0)
    scene.play(LaggedStart(*[GrowArrow(a) for a in pulls], lag_ratio=0.2), FadeIn(quantum), run_time=1.2)
    scene.play(h.animate.shift(UP * 0.5), rate_func=there_and_back, run_time=1.0)
    brace = BraceBetweenPoints(y_p + LEFT * 1.25, y_h + LEFT * 1.25, direction=LEFT, color=cfg.WHITE)
    gap = eq(rf"10^{{{orders}}}\times", cfg.FONT["section"], cfg.WHITE).next_to(brace, LEFT, buff=0.15)
    cue(scene, t, 9.0)
    scene.play(FadeOut(marks), GrowFromCenter(brace), FadeIn(gap), run_time=1.0)
    stays = result_label(f"yet it stays at {fx(mH, 0)} GeV: why?", cfg.HIGGS, cfg.FONT["label"]).move_to(RIGHT * 3.4 + DOWN * 0.8)
    fit_width(stays, 6.4)
    cue(scene, t, beat_time(scene, 1) - 3.2)
    play_in(scene, t, 1, FadeIn(stays, shift=UP * 0.1), Indicate(h, color=cfg.WHITE), run_time=1.0)

    # --- 1. A pencil standing on its tip for the age of the universe --------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(head, ladder, unit, h, h_tag, planck, pulls, quantum, brace, gap, stays)), run_time=0.6)
    stage = Stage(DOWN * 1.6, zoom=1.0, yaw=0.5, pitch=0.3, sway=0.02, distance=22)
    floor = Grid((0.0, 0.0, 0.0), (1, 0, 0), (0, 0, 1), (-3.5, 3.5), (-3.5, 3.5), step=1.0, major=0, color=cfg.MUTED,
                 opacity=0.35, width=1.4)
    stage.add_body(floor)
    wobble = Knob(0.0)
    pencil = pencil_body(stage, lambda: 0.012 * np.sin(wobble.value), lambda: 0.6, length=2.8)
    show(scene, stage, 1.0)
    years = Knob(0.0)
    clock = always_redraw(lambda: VGroup(txt(f"{fx(years.value, 1)}", cfg.FONT["section"], cfg.GOLD),
                                         txt("billion years", cfg.FONT["label"], cfg.WHITE)).arrange(DOWN, buff=0.12)
                          .move_to(RIGHT * 4.6 + UP * 1.4))
    scene.add(clock)
    scene.play(years.to(clock, pm.AGE_UNIVERSE_GYR, rate_func=smooth), wobble.to(clock, 6 * PI, rate_func=linear),
               *stage.turn(yaw=0.9), run_time=5.0)
    clock.clear_updaters()
    still = txt("still balanced", cfg.FONT["label"], cfg.GOLD).next_to(clock, DOWN, buff=0.35)
    scene.play(FadeIn(still), run_time=0.6)
    options = VGroup(chip("something holding it up?", cfg.WHITE, cfg.FONT["label"]),
                     chip("a missing piece of the story?", cfg.WHITE, cfg.FONT["label"])).arrange(DOWN, buff=0.25)
    options.move_to(LEFT * 3.4 + UP * 2.5)
    cue(scene, t, beat_time(scene, 1) + 7.2)
    play_in(scene, t, 2, LaggedStart(*[FadeIn(o, shift=UP * 0.1) for o in options], lag_ratio=0.4), run_time=1.2)

    # --- 2. The field talks to itself: lambda sets the hat ------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.7, FadeOut(VGroup(clock, still, options)))
    head5 = chip("5 · the field talks to itself", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.1)
    vertex = LEFT * 4.2 + DOWN * 0.1
    legs = VGroup()
    for k in range(3):
        a = PI / 2 + k * 2 * PI / 3
        end = vertex + 1.5 * np.array([np.cos(a), np.sin(a), 0])
        legs.add(VGroup(DashedLine(vertex, end, color=cfg.HIGGS, stroke_width=5, dash_length=0.14),
                        token("H", 0.32, glow=0.6).move_to(end + 0.3 * np.array([np.cos(a), np.sin(a), 0]))))
    knot = Dot(vertex, radius=0.12, color=cfg.WHITE)
    scene.play(FadeIn(head5, shift=DOWN * 0.1), LaggedStart(*[Create(l[0]) for l in legs], lag_ratio=0.2), run_time=1.0)
    scene.play(FadeIn(knot, scale=2), LaggedStart(*[FadeIn(l[1], scale=0.7) for l in legs], lag_ratio=0.2), run_time=0.8)
    lam = Knob(1.0)
    axes = plot_axes([-1.6, 1.6, 1], [-0.2, 3.0, 1], x_length=6.0, y_length=3.6, at=RIGHT * 2.6 + DOWN * 0.4,
                     x_label=r"\text{field}", y_label=r"\text{energy}")
    hat_curve = always_redraw(lambda: landscape_curve(axes, lambda x: lam.value * float(pm.hat(x)), -1.5, 1.5))
    shape = txt("self-interaction", cfg.FONT["small"], cfg.HIGGS).move_to(RIGHT * 4.6 + UP * 0.85)
    scene.play(FadeIn(axes), run_time=0.6)
    scene.add(hat_curve)
    cue(scene, t, beat_time(scene, 2) + 6.4)
    scene.play(FadeIn(shape, shift=DOWN * 0.1), lam.to(hat_curve, 0.45, rate_func=smooth), run_time=1.6)
    scene.play(lam.to(hat_curve, 1.25, rate_func=smooth), run_time=1.6)
    measure = chip("measure it: test the hat directly", cfg.WHITE, cfg.FONT["label"]).move_to(DOWN * 3.0)
    fit_width(measure, 9.0)
    play_in(scene, t, 3, FadeIn(measure, shift=UP * 0.1), lam.to(hat_curve, 1.0, rate_func=smooth), run_time=1.0)

    # --- 3. Two Higgs bosons at once -------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hat_curve.clear_updaters()
    scene.play(FadeOut(VGroup(head5, legs, knot, axes, hat_curve, shape, measure)), run_time=0.6)
    p1, p2 = token("p", 0.42).move_to(LEFT * 6.0 + UP * 0.2), token("p", 0.42).move_to(RIGHT * 6.0 + UP * 0.2)
    scene.add(p1, p2)
    scene.play(p1.animate.move_to(LEFT * 0.3 + UP * 0.2), p2.animate.move_to(RIGHT * 0.3 + UP * 0.2), rate_func=rush_into,
               run_time=1.0)
    flash = halo(1.4, cfg.WHITE, layers=8, peak_opacity=0.35).move_to(UP * 0.2)
    decorative(flash)
    hh = VGroup(token("H", 0.5, glow=0.9), token("H", 0.5, glow=0.9)).move_to(UP * 0.2)
    scene.play(FadeOut(VGroup(p1, p2), scale=0.3), FadeIn(flash, scale=0.4), run_time=0.4)
    scene.play(FadeOut(flash, scale=1.6), hh[0].animate.move_to(LEFT * 2.6 + UP * 1.3),
               hh[1].animate.move_to(RIGHT * 2.6 + DOWN * 0.9), run_time=1.2)
    rare = result_label("two at once: far rarer still", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 3.0)
    fit_width(rare, 13.0)
    scene.play(FadeIn(rare, shift=DOWN * 0.1), run_time=0.8)
    goal = chip("a main goal of the coming years", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 2.8)
    cue(scene, t, beat_time(scene, 3) + 7.0)
    scene.play(FadeIn(goal, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Rotate(hh, angle=0.35, about_point=UP * 0.2, run_time=s)])
