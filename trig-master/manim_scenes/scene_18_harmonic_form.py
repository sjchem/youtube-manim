"""Scene 18 — the maximum of a sin x + b cos x (NCERT Class 11, 3.4 applications).
The question "max of 3 sin x + 4 cos x?" with a three-second countdown. The
tempting 7 = 3 + 4 in red; on the right, 3 sin x (cyan) and 4 cos x (green)
are drawn on shared axes: where 3 sin x peaks (90°) the cosine curve crosses
zero, so 7 is struck out. Then rotating arrows on the left: a cyan arrow of
length 3 at angle x (height 3 sin x) and, head to tail, a green arrow of
length 4 a quarter turn ahead (height 4 cos x); a right-angle mark and the gold
total arrow of length √(3² + 4²) = 5. As x turns through a full circle a
dashed level line carries the total arrow's height across to the graph,
where the gold curve 3 sin x + 4 cos x is traced live; dashed lines at ±5.
Algebra on the left: R sin(x + α) expanded, R cos α = 3, R sin α = 4, R = 5,
tan α = 4/3, α ≈ 53.13°; boxed 5 sin(x + α) with the maximum marked on the
curve at x ≈ 36.87° and the minimum −5. Closing: the general bound
±√(a² + b²) and "same period → one wave". Values from ``trig_models.HARMONIC``.
"""

from manim_scenes.trig_props import *

H = pm.HARMONIC
K = 0.5                                     # screen units per unit of value (phasor and graph share it)
PH_C = np.array([-4.2, -0.5, 0.0])          # phasor centre
G_AT = np.array([3.3, -0.5, 0.0])


class Scene18HarmonicForm(Scene):
    def construct(self) -> None:
        play_scene(self)


def phasor_tips(x: float) -> tuple[np.ndarray, np.ndarray]:
    """Tip of the a-arrow and of the b-arrow (head to tail) at angle x — read by the contract audit."""
    a_tip = PH_C + K * H.a * np.array([np.cos(x), np.sin(x), 0.0])
    b_tip = a_tip + K * H.b * np.array([np.cos(x + PI / 2), np.sin(x + PI / 2), 0.0])
    return a_tip, b_tip


def make_axes() -> Axes:
    span = H.R + 0.5
    return trig_axes([0, TAU], [-span, span], 6.4, 2 * span * K, at=G_AT)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "18", "The maximum of a sin x + b cos x")
    expr = rf"{fx(H.a)}\sin x + {fx(H.b)}\cos x"

    # --- 0. the question ------------------------------------------------------------------------------------------------
    question = eq(rf"\text{{max of }}\ {expr} = \ ?", cfg.FONT["section"], cfg.WHITE).move_to([0, 1.2, 0])
    scene.play(Write(question), run_time=1.6)
    play_in(scene, t, 1, Indicate(question, color=cfg.GOLD, scale_factor=1.04), run_time=1.0)

    # --- 1. think ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    countdown(scene, [0, -1.2, 0], 3)

    # --- 2. the tempting 7 ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    axes = make_axes()
    deg_marks = VGroup(*[eq(deg_tex(d), cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(d * DEGREES, 0), DOWN, buff=0.12)
                         .shift(LEFT * 0.3) for d in (90, 180, 270, 360)])
    # Tick labels carry information and must be included in layout checks.
    s_curve = curve_on(axes, lambda u: H.a * np.sin(u), 0, TAU, cfg.SIN, 5, samples=140)
    c_curve = curve_on(axes, lambda u: H.b * np.cos(u), 0, TAU, cfg.COS, 5, samples=140)
    s_name = eq(rf"{fx(H.a)}\sin x", cfg.FONT["small"], cfg.SIN).move_to(axes.c2p(PI / 2, H.a + 0.9)).shift(RIGHT * 0.9)
    c_name = eq(rf"{fx(H.b)}\cos x", cfg.FONT["small"], cfg.COS).move_to(axes.c2p(0, H.b + 0.6)).shift(RIGHT * 0.9)
    wrong = eq(rf"{fx(H.naive_max)} = {fx(H.a)} + {fx(H.b)}\ ?", cfg.FONT["section"], cfg.RED).move_to([-3.6, 0.4, 0])
    peak = glow_dot(axes.c2p(PI / 2, H.a), cfg.SIN, 0.11)
    zero = glow_dot(axes.c2p(PI / 2, 0), cfg.COS, 0.11)
    peak_line = DashedLine(axes.c2p(PI / 2, H.a), axes.c2p(PI / 2, 0), stroke_color=cfg.WHITE, stroke_width=3,
                           dash_length=0.1)
    note = txt("never both at the top", cfg.FONT["small"], cfg.RED).move_to([-3.6, -1.0, 0])
    scene.play(question.animate.scale(0.8).move_to([0, 2.65, 0]), FadeIn(wrong), run_time=0.9)
    scene.play(Create(axes), FadeIn(deg_marks), run_time=0.8)
    scene.play(Create(s_curve), FadeIn(s_name), Create(c_curve), FadeIn(c_name), run_time=1.6)
    scene.play(FadeIn(peak, scale=1.4), FadeIn(zero, scale=1.4), Create(peak_line), run_time=0.9)
    cut = strike(wrong)
    play_in(scene, t, 3, Create(cut), FadeIn(note), run_time=0.9)

    # --- 3. rotating arrows ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    x = ValueTracker(0.35)
    a_arrow = VecArrow(PH_C, lambda: phasor_tips(x.get_value())[0], cfg.SIN, width=0.09, tip_len=0.28)
    b_arrow = VecArrow(lambda: phasor_tips(x.get_value())[0], lambda: phasor_tips(x.get_value())[1], cfg.COS,
                       width=0.09, tip_len=0.28)
    ring = DashedVMobject(Circle(radius=K * H.R, stroke_color=cfg.MUTED, stroke_width=2).move_to(PH_C), num_dashes=48)
    cross = VGroup(Line(PH_C + LEFT * 2.8, PH_C + RIGHT * 2.8), Line(PH_C + DOWN * 2.8, PH_C + UP * 2.8))
    cross.set_stroke(cfg.MUTED, width=2, opacity=0.6)
    a_lab = live(VMobject(), lambda: label_at(eq(fx(H.a), cfg.FONT["small"], cfg.SIN), a_arrow, side=DOWN))
    b_lab = live(VMobject(), lambda: label_at(eq(fx(H.b), cfg.FONT["small"], cfg.COS), b_arrow, side=RIGHT))
    scene.play(FadeOut(VGroup(wrong, cut, note, peak, zero, peak_line)),
               s_curve.animate.set_stroke(opacity=0.3), c_curve.animate.set_stroke(opacity=0.3), run_time=0.8)
    scene.play(Create(cross), run_time=0.6)
    scene.add(a_arrow)
    scene.play(a_arrow.grow_in(), FadeIn(a_lab), run_time=1.0)
    scene.add(b_arrow)
    scene.play(b_arrow.grow_in(), FadeIn(b_lab), run_time=1.0)
    play_in(scene, t, 4, x.animate.set_value(0.65), run_time=1.6)

    # --- 4. head to tail: the total arrow -------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    total = VecArrow(PH_C, lambda: phasor_tips(x.get_value())[1], cfg.GOLD, width=0.11, tip_len=0.32)

    def corner() -> VMobject:
        a_tip = phasor_tips(x.get_value())[0]
        u = np.array([np.cos(x.get_value()), np.sin(x.get_value()), 0.0])
        v = np.array([-u[1], u[0], 0.0])
        s = 0.22
        return VMobject(stroke_color=cfg.WHITE, stroke_width=3).set_points_as_corners(
            [a_tip - u * s, a_tip - u * s + v * s, a_tip + v * s])
    square = live(VMobject(), corner)
    t_lab = live(VMobject(), lambda: label_at(eq(fx(H.R), cfg.FONT["label"], cfg.GOLD), total, side=UP + LEFT))
    pyth = eq(rf"\sqrt{{{fx(H.a)}^2 + {fx(H.b)}^2}} = {fx(H.R)}", cfg.FONT["body"], cfg.GOLD).move_to([-4.2, 2.65, 0])
    scene.play(question.animate.move_to([3.3, 2.65, 0]).scale(0.85), FadeIn(square), run_time=0.8)
    scene.add(total)
    scene.play(total.grow_in(), FadeIn(t_lab), Create(ring), run_time=1.2)
    play_in(scene, t, 5, Write(pyth), run_time=1.2)

    # --- 5. the height traces the sum -------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    x.set_value(0.0)
    trace = live(VMobject(), lambda: curve_on(axes, H.value, 0, max(x.get_value(), 0.01), cfg.GOLD, 7,
                                              samples=max(8, int(140 * x.get_value() / TAU)), glow=False).core)
    link = live(VMobject(), lambda: DashedLine(phasor_tips(x.get_value())[1],
                                               axes.c2p(x.get_value(), H.value(x.get_value())), stroke_color=cfg.WHITE,
                                               stroke_width=2.5, dash_length=0.1, stroke_opacity=0.7))
    g_dot = live(VGroup(), lambda: glow_dot(axes.c2p(x.get_value(), H.value(x.get_value())), cfg.GOLD, 0.1))
    bounds = VGroup(*[DashedLine(axes.c2p(0, s * H.R), axes.c2p(TAU, s * H.R), stroke_color=cfg.GOLD, stroke_width=2.5,
                                 dash_length=0.12, stroke_opacity=0.7) for s in (1, -1)])
    bound_tags = VGroup(eq(fx(H.R), cfg.FONT["small"], cfg.GOLD).next_to(bounds[0], RIGHT, buff=0.12),
                        eq(fx(-H.R), cfg.FONT["small"], cfg.GOLD).next_to(bounds[1], RIGHT, buff=0.12))
    scene.play(FadeOut(VGroup(s_name, c_name, question)), run_time=0.4)
    scene.add(trace, link, g_dot)
    scene.play(x.animate.set_value(TAU), run_time=7.5, rate_func=linear)
    for m in (trace, link, g_dot):
        m.clear_updaters()
    play_in(scene, t, 6, Create(bounds), FadeIn(bound_tags), FadeOut(link), run_time=1.0)

    # --- 6. the algebra: R sin(x + α) ----------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    for m in (a_arrow, b_arrow, total):
        m.clear_updaters()
    for m in (a_lab, b_lab, t_lab, square):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(a_arrow, b_arrow, total, a_lab, b_lab, t_lab, square, ring, cross, pyth)),
               FadeOut(VGroup(s_curve, c_curve)), run_time=0.8)
    alg = VGroup(
        eq(rf"{expr} = R\sin(x+\alpha)", cfg.FONT["body"], cfg.WHITE),
        eq(r"= R\cos\alpha\,\sin x + R\sin\alpha\,\cos x", cfg.FONT["body"], cfg.WHITE),
        eq(rf"R\cos\alpha = {fx(H.a)},\qquad R\sin\alpha = {fx(H.b)}", cfg.FONT["body"], cfg.GOLD),
    ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
    fit_width(alg, 6.6)
    alg.move_to([-3.55, 0.9, 0])
    scene.play(FadeIn(alg[0], shift=DOWN * 0.1), run_time=1.0)
    scene.play(FadeIn(alg[1], shift=DOWN * 0.1), run_time=1.0)
    play_in(scene, t, 7, FadeIn(alg[2], shift=DOWN * 0.1), run_time=1.0)

    # --- 7. R and α -----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    r_line = eq(rf"R = {fx(H.R)}", cfg.FONT["section"], cfg.GOLD)
    a_line = eq(rf"\tan\alpha = \tfrac{{{fx(H.b)}}}{{{fx(H.a)}}},\ \ \alpha \approx {deg_tex(H.alpha_deg, 2)}",
                cfg.FONT["body"], cfg.PHASE)
    VGroup(r_line, a_line).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([-3.55, -1.35, 0])
    scene.play(FadeIn(r_line, shift=UP * 0.1), run_time=0.9)
    play_in(scene, t, 8, FadeIn(a_line, shift=UP * 0.1), run_time=1.0)

    # --- 8. the compact form, max and min ---------------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    compact = boxed(eq(rf"{expr} = {fx(H.R)}\sin(x+\alpha)", cfg.FONT["body"], cfg.RESULT))
    fit_width(compact, 6.6)
    compact.move_to([-3.5, 0.6, 0])
    xm = H.x_max_deg * DEGREES
    top = glow_dot(axes.c2p(xm, H.R), cfg.GOLD, 0.13)
    low = glow_dot(axes.c2p(xm + PI, -H.R), cfg.GOLD, 0.13)
    top_tag = eq(rf"x \approx {deg_tex(H.x_max_deg, 2)}", cfg.FONT["small"], cfg.GOLD).next_to(top, RIGHT, buff=0.25).shift(UP * 0.3)
    lines = VGroup(eq(rf"\text{{max}} = {fx(H.R)}", cfg.FONT["body"], cfg.RESULT),
                   eq(rf"\text{{min}} = {fx(-H.R)}", cfg.FONT["body"], cfg.RESULT)).arrange(RIGHT, buff=0.9)
    lines.move_to([-3.55, -1.0, 0])
    scene.play(FadeOut(VGroup(alg, r_line, a_line)), run_time=0.5)
    scene.play(FadeIn(compact, scale=1.05), run_time=0.7)
    scene.play(FadeIn(top, scale=1.5), FadeIn(top_tag), FadeIn(lines[0]), run_time=1.0)
    play_in(scene, t, 9, FadeIn(low, scale=1.5), FadeIn(lines[1]), run_time=0.9)

    # --- 9. the general rule ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 9)
    general = boxed(eq(r"\left|\,a\sin x + b\cos x\,\right| \le \sqrt{a^2+b^2}", cfg.FONT["section"], cfg.RESULT))
    fit_width(general, 6.8)
    general.move_to([-3.5, 0.3, 0])
    wave = VGroup(chip("same period", cfg.SIN), txt("→", cfg.FONT["body"], cfg.WHITE), chip("one wave", cfg.GOLD))
    wave.arrange(RIGHT, buff=0.3).move_to([-3.5, -1.4, 0])
    more = txt("new amplitude, new phase", cfg.FONT["small"], cfg.MUTED).move_to([-3.5, -2.4, 0])
    scene.play(FadeOut(VGroup(compact, lines)), run_time=0.6)
    scene.play(FadeIn(general, scale=1.05), run_time=1.0)
    scene.play(FadeIn(wave, shift=UP * 0.1), FadeIn(more), run_time=1.0)
    finish(scene, t, fill=lambda s: [top.animate(rate_func=there_and_back).scale(1.3),
                                     low.animate(rate_func=there_and_back).scale(1.3)])
