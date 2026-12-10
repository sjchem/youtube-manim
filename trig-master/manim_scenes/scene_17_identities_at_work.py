"""Scene 17 — the compound-angle formulas at work (NCERT Class 11, 3.4).
Misconception first: "sin(A + B) = sin A + sin B ?" tested at 30° and 60°
with height bars on the left — one cyan bar sin 90° = 1 against a stacked bar
sin 30° + sin 60° ≈ 1.366 whose part above the dashed level 1 is red; "≠" and
the chip "sine does not split over a sum". Worked example: sin 15° from
15° = 45° − 30°: the sin(A − B) formula (sin parts cyan, cos parts green), the
substitution with exact values, and the boxed (√6 − √2)/4 ≈ 0.2588. Sanity
check on a zoomed unit circle: the gold arc for 15° (≈ 0.262 rad) and the cyan
sine leg are almost the same length (sin x ≈ x). tan(A − B) gives tan 15° =
2 − √3 (boxed). Derivation of sin 3x = 3 sin x − 4 sin³x one line at a time,
then the check at 30°: 3·½ − 4·⅛ = 1 = sin 90°, and on small axes the curves
sin 3x (cyan) and 3 sin x − 4 sin³x (dashed gold) lie on top of each other.
Values from ``trig_models.IDENTITY``.
"""

from manim_scenes.trig_props import *

I = pm.IDENTITY
RX = 3.3


class Scene17IdentitiesAtWork(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "17", "Identities at work")
    A, B = I.trap_a, I.trap_b

    # --- 0. the tempting identity -----------------------------------------------------------------------------------
    trap = eq(r"\sin(A+B) \overset{?}{=} \sin A + \sin B", cfg.FONT["section"], cfg.WHITE).move_to([0, 2.55, 0])
    given = eq(rf"A = {deg_tex(A)},\quad B = {deg_tex(B)}", cfg.FONT["body"], cfg.GOLD).move_to([RX, 1.45, 0])
    scene.play(Write(trap), run_time=1.6)
    play_in(scene, t, 1, FadeIn(given, shift=UP * 0.1), run_time=0.9)

    # --- 1. bars: 1 against 1.366 ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    base, unit, w = -3.0, 2.5, 1.0
    x1, x2 = -4.7, -2.3
    def bar(x, y0, h, color):
        return Rectangle(width=w, height=h * unit, stroke_width=0, fill_color=color, fill_opacity=0.85).move_to(
            [x, base + (y0 + h / 2) * unit, 0])
    s_a, s_b = np.sin(A * DEGREES), np.sin(B * DEGREES)
    left_bar = bar(x1, 0, I.trap_left, cfg.SIN)
    low = bar(x2, 0, s_a, cfg.SIN)
    mid = bar(x2, s_a, 1 - s_a, cfg.SIN).set_fill(opacity=0.6)
    over = bar(x2, 1, I.trap_right - 1, cfg.RED)
    level = DashedLine([x1 - 1.0, base + unit, 0], [x2 + 1.0, base + unit, 0], stroke_color=cfg.WHITE, stroke_width=3,
                       dash_length=0.12)
    level_tag = eq("1", cfg.FONT["small"], cfg.WHITE).next_to(level, LEFT, buff=0.15)
    ground = Line([x1 - 1.0, base, 0], [x2 + 1.0, base, 0], stroke_color=cfg.MUTED, stroke_width=3)
    names = VGroup(eq(r"\sin 90^\circ", cfg.FONT["small"], cfg.SIN).next_to([x1, base, 0], DOWN, buff=0.2),
                   eq(rf"\sin {deg_tex(A)} + \sin {deg_tex(B)}", cfg.FONT["small"], cfg.SIN).next_to([x2, base, 0], DOWN,
                                                                                                   buff=0.2))
    names[1].shift(RIGHT * 0.5)
    lhs = eq(rf"\sin(A+B) = \sin {deg_tex(A + B)} = 1", cfg.FONT["body"], cfg.SIN).move_to([RX, 0.45, 0])
    rhs = eq(rf"\tfrac12 + \tfrac{{\sqrt3}}{{2}} \approx {fx(I.trap_right, 3)}", cfg.FONT["body"], cfg.RED).move_to([RX, -0.6, 0])
    verdict = chip("sine does not split over a sum", cfg.RED).move_to([RX, -1.9, 0])
    scene.play(Create(ground), FadeIn(names), run_time=0.7)
    scene.play(GrowFromEdge(left_bar, DOWN), FadeIn(lhs), run_time=1.0)
    scene.play(GrowFromEdge(low, DOWN), run_time=0.6)
    scene.play(GrowFromEdge(VGroup(mid, over), DOWN), FadeIn(rhs), run_time=0.9)
    scene.play(Create(level), FadeIn(level_tag), Indicate(over, color=cfg.RED), run_time=1.0)
    play_in(scene, t, 2, FadeIn(verdict, scale=1.05), run_time=0.8)

    # --- 2. sin 15° from 45° − 30° --------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(*[FadeOut(m) for m in (trap, given, left_bar, low, mid, over, level, level_tag, ground, names, lhs, rhs,
                                      verdict)], run_time=0.8)
    goal = eq(rf"\sin {deg_tex(I.target)} = \ ?", cfg.FONT["section"], cfg.WHITE).move_to([-3.4, 2.55, 0])
    split = eq(rf"{deg_tex(I.target)} = {deg_tex(I.big)} - {deg_tex(I.small)}", cfg.FONT["section"], cfg.GOLD)
    split.move_to([3.2, 2.55, 0])
    scene.play(Write(goal), run_time=1.0)
    play_in(scene, t, 3, FadeIn(split, shift=LEFT * 0.15), run_time=1.0)

    # --- 3. the formula, then substitution ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    formula = eq([r"\sin(A-B) =", r"\sin A", r"\cos B", "-", r"\cos A", r"\sin B"], cfg.FONT["section"])
    paint(formula, {1: cfg.SIN, 2: cfg.COS, 4: cfg.COS, 5: cfg.SIN})
    formula.move_to([0, 1.25, 0])
    sub = eq([r"=", r"\tfrac{\sqrt2}{2}", r"\cdot", r"\tfrac{\sqrt3}{2}", "-", r"\tfrac{\sqrt2}{2}", r"\cdot", r"\tfrac12"],
             cfg.FONT["section"])
    paint(sub, {1: cfg.SIN, 3: cfg.COS, 5: cfg.COS, 7: cfg.SIN})
    sub.move_to([0, -0.15, 0])
    scene.play(Write(formula), run_time=1.6)
    play_in(scene, t, 4, FadeIn(sub, shift=DOWN * 0.1), run_time=1.2)

    # --- 4. simplify --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    result = boxed(eq(rf"\sin {deg_tex(I.target)} = \frac{{\sqrt6 - \sqrt2}}{{4}} \approx {fx(I.sin_target, 4)}",
                      cfg.FONT["section"], cfg.RESULT)).move_to([0, -1.85, 0])
    play_in(scene, t, 5, FadeIn(result, scale=1.05), run_time=1.2)

    # --- 5. sanity check: sin x ≈ x ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(goal, split, formula, sub)), run_time=0.5)
    scene.play(result.animate.scale(0.8).move_to([RX, 2.5, 0]), run_time=0.6)
    c0, R = np.array([-6.7, -2.7, 0]), 5.0
    x = I.target_rad
    tip = c0 + R * np.array([np.cos(x), np.sin(x), 0])
    axis = Line(c0, c0 + RIGHT * (R + 1.6), stroke_color=cfg.MUTED, stroke_width=3)
    rim = Arc(radius=R, start_angle=-0.05, angle=0.6, arc_center=c0, stroke_color=cfg.WHITE, stroke_width=4)
    ray = Line(c0, tip, stroke_color=cfg.WHITE, stroke_width=4)
    arc = Arc(radius=R, start_angle=0, angle=x, arc_center=c0, stroke_color=cfg.GOLD, stroke_width=11)
    leg = Line([tip[0], c0[1], 0], tip, stroke_color=cfg.SIN, stroke_width=11)
    straight_x = c0[0] + R + 1.0
    straight = Line([straight_x, c0[1], 0], [straight_x, c0[1] + R * x, 0], stroke_color=cfg.GOLD, stroke_width=11)
    zoom_note = txt("unit circle, zoomed in", cfg.FONT["tiny"], cfg.MUTED).move_to([-4.6, -3.3, 0])
    readings = VGroup(eq(rf"x \approx {fx(x, 3)}\ \text{{rad}}", cfg.FONT["body"], cfg.GOLD),
                      eq(rf"\sin x \approx {fx(I.sin_target, 4)}", cfg.FONT["body"], cfg.SIN)).arrange(DOWN, buff=0.35)
    readings.move_to([RX + 0.4, 0.8, 0])
    rule = eq(r"\text{small } x:\ \ \sin x \approx x", cfg.FONT["body"], cfg.WHITE).move_to([RX + 0.4, -1.0, 0])
    scene.play(Create(axis), Create(rim), Create(ray), FadeIn(zoom_note), run_time=1.0)
    scene.play(Create(arc), FadeIn(readings[0]), run_time=1.0)
    scene.play(TransformFromCopy(arc, straight), run_time=1.2)
    scene.play(Create(leg), FadeIn(readings[1]), run_time=1.0)
    ok = check_mark(0.34).next_to(rule, RIGHT, buff=0.35)
    play_in(scene, t, 6, FadeIn(rule), FadeIn(ok), run_time=1.0)

    # --- 6. tan 15° ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(axis, rim, ray, arc, leg, straight, readings, zoom_note, rule, ok, result)), run_time=0.8)
    tan_f = eq(r"\tan(A-B) = \frac{\tan A - \tan B}{1 + \tan A\,\tan B}", cfg.FONT["section"], cfg.TAN).move_to([0, 2.1, 0])
    tan_sub = eq(rf"\tan {deg_tex(I.target)} = \frac{{1 - \frac{{1}}{{\sqrt3}}}}{{1 + \frac{{1}}{{\sqrt3}}}} "
                 r"= \frac{\sqrt3 - 1}{\sqrt3 + 1}", cfg.FONT["section"], cfg.WHITE).move_to([0, 0.0, 0])
    tan_res = boxed(eq(rf"\tan {deg_tex(I.target)} = 2 - \sqrt3", cfg.FONT["section"], cfg.RESULT)).move_to([0, -2.0, 0])
    scene.play(Write(tan_f), run_time=1.6)
    scene.play(FadeIn(tan_sub, shift=DOWN * 0.1), run_time=1.4)
    play_in(scene, t, 7, FadeIn(tan_res, scale=1.05), run_time=1.0)

    # --- 7. derive sin 3x -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(FadeOut(VGroup(tan_f, tan_sub, tan_res)), run_time=0.7)
    lines = VGroup(
        eq(r"\sin 3x = \sin(2x + x)", cfg.FONT["body"]),
        eq(r"= \sin 2x\cos x + \cos 2x\sin x", cfg.FONT["body"]),
        eq(r"= 2\sin x\cos^2 x + (1 - 2\sin^2 x)\sin x", cfg.FONT["body"]),
        eq(r"= 2\sin x\,(1 - \sin^2 x) + \sin x - 2\sin^3 x", cfg.FONT["body"]),
    ).arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to([0, 0.75, 0])
    swap_note = eq_chip(r"\cos^2 x = 1 - \sin^2 x", cfg.COS, cfg.FONT["small"]).move_to([3.9, -1.45, 0])
    for k in range(3):
        scene.play(FadeIn(lines[k], shift=DOWN * 0.08), run_time=0.9)
    play_in(scene, t, 8, FadeIn(swap_note), FadeIn(lines[3], shift=DOWN * 0.08), run_time=0.9)

    # --- 8. collect -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    triple = boxed(eq(r"\sin 3x = 3\sin x - 4\sin^3 x", cfg.FONT["section"], cfg.RESULT)).move_to([0, -2.45, 0])
    scene.play(FadeOut(swap_note), run_time=0.5)
    play_in(scene, t, 9, FadeIn(triple, scale=1.05), run_time=1.2)

    # --- 9. test at 30°, and on a graph -----------------------------------------------------------------------------------------------
    beat(scene, t, 9)
    xc = I.triple_check
    test = eq(rf"3\cdot\tfrac12 - 4\cdot\tfrac18 = 1 = \sin {deg_tex(3 * xc)}", cfg.FONT["body"], cfg.WHITE)
    test.move_to([RX + 0.2, 0.9, 0])
    axes = trig_axes([0, PI], [-1.2, 1.2], 6.6, 4.2, at=[-3.2, -0.6, 0])
    deg_marks = VGroup()
    for d, side in ((60, LEFT), (120, RIGHT), (180, LEFT)):
        deg_marks.add(eq(deg_tex(d), cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(d * DEGREES, 0), DOWN, buff=0.15)
                      .shift(side * 0.3))
    # Tick labels carry information and must be included in layout checks.
    curve_a = curve_on(axes, lambda u: np.sin(3 * u), 0, PI, cfg.SIN, 7, samples=150)
    curve_b = DashedVMobject(curve_on(axes, lambda u: I.sin3(u / DEGREES), 0, PI, cfg.GOLD, 4, samples=150,
                                      glow=False).core, num_dashes=40)
    probe = glow_dot(axes.c2p(xc * DEGREES, I.sin3(xc)), cfg.GOLD, 0.11)
    legend = VGroup(eq(r"\sin 3x", cfg.FONT["small"], cfg.SIN), eq(r"3\sin x - 4\sin^3 x", cfg.FONT["small"], cfg.GOLD))
    legend.arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([RX + 0.2, -0.9, 0])
    scene.play(FadeOut(lines), run_time=0.5)
    scene.play(triple.animate.move_to([RX + 0.2, 2.35, 0]), run_time=0.6)
    scene.play(FadeIn(test, shift=UP * 0.1), run_time=1.0)
    scene.play(Create(axes), FadeIn(deg_marks), FadeIn(legend), run_time=0.8)
    scene.play(Create(curve_a), run_time=1.2)
    scene.play(Create(curve_b), FadeIn(probe), run_time=1.2)
    passes = chip("the identity passes", cfg.COS).move_to([RX + 0.2, -2.6, 0])
    scene.play(FadeIn(passes, scale=1.05), run_time=0.7)
    finish(scene, t, fill=lambda s: [probe.animate(rate_func=there_and_back).scale(1.35)])
