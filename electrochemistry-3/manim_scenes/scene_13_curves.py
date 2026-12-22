"""Scene 13 — The hidden shape.

A ``DilutionPlot``: Λm (amber, up) against √c (across), with "← dilution"
under the x-axis. HCl's points appear one by one (``cm.CURVES.hcl``, the
limiting law, labelled) from right to left, then a cyan line through them:
"falls gently". The dashed extrapolation runs to √c = 0 and a gold point lands
at 426.2: "Λm° = 426.2 S cm²/mol", "limiting molar conductivity: ions far
apart ignore each other". Name: Λm = Λm° − B√c, "dilute strong electrolytes".

Predict: will acetic acid make a line we can follow to zero? (3-2-1.) Its
orange curve (``cm.CURVES.acetic``, ideal α) is drawn from right to left: it
hugs the floor, then shoots up near zero. A hollow gold ring at 390.7
(``cm.ACETIC``) with a dotted gap below it: "real, but out of reach this way";
"we need a cleverer route →".
"""

from manim_scenes.lesson_flow import *


class Scene13Curves(Scene):
    def construct(self) -> None:
        play_scene(self)


def reversed_curve(curve: VGroup) -> VGroup:
    for m in curve.family_members_with_points():
        m.reverse_points()
    return curve


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "The hidden shape")
    C, A = cm.CURVES, cm.ACETIC
    lim = cm.LIMITING["HCl"]

    # --- 0. the axes: Λm up, √c across --------------------------------------------------------------------------------------
    plot = DilutionPlot(at=[-1.6, 0.35, 0], x_length=8.2, y_length=5.0)
    ax = plot.axes
    scene.play(FadeIn(ax), run_time=1.0)
    units = VGroup(txt("S cm²/mol", cfg.FONT["small"], cfg.MOLAR).next_to(ax.labels[1], RIGHT, buff=0.25),
                   txt("(mol/L)^½", cfg.FONT["small"], cfg.MUTED).next_to(ax.labels[0], RIGHT, buff=0.2))
    scene.play(FadeIn(units), run_time=0.6)
    dil = flow_arrow(ax.c2p(C.x_max * 0.75, 0) + DOWN * 0.95, ax.c2p(C.x_max * 0.3, 0) + DOWN * 0.95, cfg.WATER_O)
    dil_tag = txt("dilution", cfg.FONT["small"], cfg.WATER_O).next_to(dil, LEFT, buff=0.25)
    play_in(scene, t, 1, FadeIn(dil), FadeIn(dil_tag), run_time=0.8)

    # --- 1. HCl: an almost straight line --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    xs = (0.10, 0.08, 0.06, 0.04, 0.02)
    dots = VGroup(*[bead(plot.point(x, C.hcl(x)), cfg.CYAN, 0.1) for x in xs])
    name = chem("HCl", cfg.FONT["body"], cfg.CYAN).next_to(plot.point(C.x_max, C.hcl(C.x_max)), UP + LEFT * 0.2, buff=0.25)
    scene.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in dots], lag_ratio=0.35), FadeIn(name), run_time=2.0)
    line = plot.hcl_curve(0.012)
    scene.play(Create(line), run_time=1.2)
    gentle = txt("falls gently", cfg.FONT["body"], cfg.CYAN).move_to([4.8, 1.8, 0])
    law_note = note("values from the limiting law", cfg.MUTED, cfg.FONT["small"]).move_to([4.8, 1.0, 0])
    play_in(scene, t, 2, FadeIn(gentle), FadeIn(law_note), run_time=0.7)

    # --- 2. follow it to zero: Λm° = 426.2 ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(gentle), FadeOut(law_note), FadeOut(dil), FadeOut(dil_tag), run_time=0.4)
    ext = plot.extrapolation(0.012)
    scene.play(Create(ext), run_time=1.6)
    target = bead(plot.point(0, lim), cfg.GOLD, 0.15)
    scene.play(FadeIn(target, scale=0.5), Flash(plot.point(0, lim), color=cfg.GOLD, line_length=0.25), run_time=0.8)
    apart = lines("zero concentration:", "ions far apart", "ignore each other", color=cfg.WHITE, size=cfg.FONT["body"])
    apart.move_to([4.9, 0.4, 0])
    scene.play(FadeIn(apart), run_time=0.7)
    scene.wait(3.2)
    value = boxed(eq(rf"\Lambda_m^\circ = {lim:.1f}", cfg.FONT["section"], cfg.GOLD)).move_to([4.9, 2.4, 0])
    called = txt("limiting molar conductivity", cfg.FONT["small"], cfg.GOLD).next_to(value, DOWN, buff=0.2)
    scene.play(FadeOut(apart), run_time=0.3)
    play_in(scene, t, 3, FadeIn(value, scale=1.05), FadeIn(called), run_time=0.9)

    # --- 3. the rule for dilute strong electrolytes ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    rule = eq_chip(r"\Lambda_m = \Lambda_m^\circ - B\sqrt{c}", cfg.MOLAR, cfg.FONT["section"]).move_to([4.6, 0.3, 0])
    which = txt("dilute strong electrolytes", cfg.FONT["small"], cfg.MUTED).next_to(rule, DOWN, buff=0.25)
    scene.play(FadeIn(rule, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 4, FadeIn(which), run_time=0.5)

    # --- 4. predict: acetic acid ------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(rule), FadeOut(which), run_time=0.4)
    ask = lines("acetic acid:", "a line we can follow", "to zero?", color=cfg.GOLD, size=cfg.FONT["body"])
    ask.move_to([4.9, -0.15, 0])
    scene.play(FadeIn(ask), run_time=0.6)
    left = time_left(scene, t, 5)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [-0.6, -0.6, 0], 3)

    # --- 5. no: hugs the floor, then shoots up ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(ask), run_time=0.3)
    curve = reversed_curve(plot.acetic_curve(0.0006))
    a_name = chem("CH_3COOH", cfg.FONT["body"], cfg.ORANGE).next_to(plot.point(C.x_max, C.acetic(C.x_max)), UP,
                                                                     buff=0.3).shift(LEFT * 0.6)
    scene.play(FadeIn(a_name), run_time=0.4)
    scene.play(Create(curve), run_time=4.5, rate_func=rate_functions.ease_in_quad)
    hug = lines("hugs the floor,", "then shoots up", color=cfg.ORANGE, size=cfg.FONT["body"]).move_to([4.9, 0.05, 0])
    scene.play(FadeIn(hug), run_time=0.6)
    play_in(scene, t, 6, Indicate(curve, color=cfg.GOLD, scale_factor=1.0), run_time=0.9)

    # --- 6. a real limit, out of reach this way --------------------------------------------------------------------------------------
    beat(scene, t, 6)
    ring = Circle(radius=0.16, stroke_color=cfg.GOLD, stroke_width=5).move_to(plot.point(0, A.limiting))
    gap = DashedLine(plot.point(0.0009, C.acetic(0.0009)), plot.point(0, A.limiting), color=cfg.GOLD, stroke_width=3,
                     dash_length=0.08)
    scene.play(FadeOut(hug), FadeIn(ring, scale=0.6), Create(gap), run_time=0.8)
    value2 = eq(rf"{A.limiting:.1f}", cfg.FONT["section"], cfg.ORANGE).next_to(ring, RIGHT, buff=0.3).shift(DOWN * 0.45)
    scene.play(FadeIn(value2), run_time=0.5)
    reach = lines("real,", "but out of reach", "this way", color=cfg.WHITE, size=cfg.FONT["body"]).move_to([4.9, -0.4, 0])
    scene.play(FadeIn(reach), run_time=0.6)
    clever = chip("we need a cleverer route →", cfg.GOLD, cfg.FONT["body"]).move_to([0, -3.15, 0])
    scene.play(FadeIn(clever, shift=RIGHT * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left_s: [Indicate(ring, color=cfg.WHITE, scale_factor=1.2)])
