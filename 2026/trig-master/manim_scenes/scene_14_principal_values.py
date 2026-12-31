"""Scene 14 — inverse graphs and principal values (NCERT Class 12, Chapter 2).
Left: square axes (equal units) with the principal piece of sine on
[−π/2, π/2] in cyan and the dashed purple mirror y = x. The curve is reflected
in the mirror (every screen point (a, b) → (b, a)); the gold image is the graph
of sin⁻¹x, and a sample point and its image are joined across the mirror. The
domain [−1, 1] lights up on the x axis and the range [−π/2, π/2] on the y axis,
then a three-row table (sin⁻¹, cos⁻¹, tan⁻¹: domain → range) on the right.
Worked example 1: sin⁻¹(−½) — the tempting 7π/6 is struck out (not in the
range), the point (−½, −π/6) is marked on the gold graph and −π/6 is boxed.
Then a unit circle: the upper half (range of cos⁻¹) glows, the vertical line
cos = −½ meets it at 2π/3 (boxed); its mirror at π/3 gives the rule
cos⁻¹(−x) = π − cos⁻¹x. The trap sin⁻¹(sin 3π/5): the point at 3π/5 turns
red because it lies outside the right half (range of sin⁻¹); a level dashed
line carries it to its mirror 2π/5, which is boxed. Closing rule chip.
Values from ``trig_models.PRINCIPAL``.
"""

from fractions import Fraction

from manim_scenes.trig_props import *

P = pm.PRINCIPAL
HALF = Fraction(1, 2)
AX_CENTER = np.array([-3.6, -0.4, 0.0])
AX_LEN = 5.6
AX_RANGE = 2.0
RIGHT_X = 3.45


class Scene14PrincipalValues(Scene):
    def construct(self) -> None:
        play_scene(self)


def sfrac(f: Fraction) -> str:
    """Signed on-screen fraction: -1/2 -> '-\\tfrac{1}{2}'."""
    sign = "-" if f < 0 else ""
    f = abs(f)
    if f.denominator == 1:
        return f"{sign}{f.numerator}"
    return rf"{sign}\tfrac{{{f.numerator}}}{{{f.denominator}}}"


def make_axes() -> Axes:
    return trig_axes([-AX_RANGE, AX_RANGE], [-AX_RANGE, AX_RANGE], AX_LEN, AX_LEN, at=AX_CENTER)


def reflect(axes: Axes, point) -> np.ndarray:
    """Mirror a screen point in the line y = x of ``axes`` (equal units, so a swap about the origin)."""
    o = axes.c2p(0, 0)
    d = np.array(point) - o
    return o + np.array([d[1], d[0], 0.0])


def mirrored_arcsin(samples: int = 60) -> list[tuple[float, float]]:
    """Model coordinates of the reflected sine piece — read by the contract audit (must lie on y = asin x)."""
    axes = make_axes()
    pts = []
    for x in np.linspace(-PI / 2, PI / 2, samples):
        q = reflect(axes, axes.c2p(x, np.sin(x)))
        pts.append(tuple(axes.p2c(q)))
    return pts


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "14", "Inverse graphs and principal values")
    axes = make_axes()
    marks = VGroup(
        eq(pi_tex(-HALF), cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(-PI / 2, 0), DOWN, buff=0.15),
        eq(pi_tex(HALF), cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(PI / 2, 0), DOWN, buff=0.15),
        eq("1", cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(0, 1), LEFT, buff=0.15),
        eq("-1", cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(0, -1), RIGHT, buff=0.15),
    )
    # Tick labels carry information and must be included in layout checks.
    sine = curve_on(axes, np.sin, -PI / 2, PI / 2, cfg.SIN, 6, samples=80)
    mirror = DashedLine(axes.c2p(-AX_RANGE, -AX_RANGE), axes.c2p(AX_RANGE, AX_RANGE), stroke_color=cfg.PHASE,
                        stroke_width=4, dash_length=0.15)
    mirror_name = eq("y = x", cfg.FONT["small"], cfg.PHASE).next_to(axes.c2p(AX_RANGE, AX_RANGE), RIGHT, buff=0.12)
    sin_name = eq(r"y = \sin x", cfg.FONT["label"], cfg.SIN).move_to([RIGHT_X, 2.4, 0])

    # --- 0. the principal piece of sine and the mirror ----------------------------------------------------------------
    scene.play(Create(axes), FadeIn(marks), run_time=1.0)
    scene.play(Create(sine), FadeIn(sin_name), run_time=1.6)
    play_in(scene, t, 1, Create(mirror), FadeIn(mirror_name), run_time=1.2)

    # --- 1. reflect: (a, b) -> (b, a) -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    image = sine.copy()
    image.apply_function(lambda p: reflect(axes, p))
    image.set_color(cfg.GOLD)
    sample_x = 1.3
    a_pt = axes.c2p(sample_x, np.sin(sample_x))
    b_pt = reflect(axes, a_pt)
    pa, pb = glow_dot(a_pt, cfg.SIN, 0.1), glow_dot(b_pt, cfg.GOLD, 0.1)
    link = DashedLine(a_pt, b_pt, stroke_color=cfg.WHITE, stroke_width=3, dash_length=0.1)
    la = eq("(a,\\,b)", cfg.FONT["small"], cfg.SIN).next_to(a_pt, DR, buff=0.1)
    lb = eq("(b,\\,a)", cfg.FONT["small"], cfg.GOLD).next_to(b_pt, UL, buff=0.1)
    arc_name = eq(r"y = \sin^{-1} x", cfg.FONT["label"], cfg.GOLD).move_to([RIGHT_X, 1.4, 0])
    scene.play(FadeIn(pa), FadeIn(la), run_time=0.7)
    scene.play(TransformFromCopy(pa, pb, path_arc=-PI / 2), Create(link), FadeIn(lb), run_time=1.2)
    scene.play(TransformFromCopy(sine, image), run_time=2.0)
    play_in(scene, t, 2, FadeIn(arc_name, shift=UP * 0.1), run_time=0.8)

    # --- 2. domain and range; the table ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    dom = Line(axes.c2p(-1, 0), axes.c2p(1, 0), stroke_color=cfg.GOLD, stroke_width=12, stroke_opacity=0.55)
    ran = Line(axes.c2p(0, -PI / 2), axes.c2p(0, PI / 2), stroke_color=cfg.GOLD, stroke_width=12, stroke_opacity=0.55)
    size = cfg.FONT["small"]
    rows_tex = (
        (r"\sin^{-1}x", r"[-1,\,1]", rf"\left[{pi_tex(-HALF)},\,{pi_tex(HALF)}\right]", cfg.SIN),
        (r"\cos^{-1}x", r"[-1,\,1]", r"[0,\,\pi]", cfg.COS),
        (r"\tan^{-1}x", r"\mathbb{R}", rf"\left({pi_tex(-HALF)},\,{pi_tex(HALF)}\right)", cfg.TAN),
    )
    header = VGroup(txt("domain", size, cfg.MUTED), txt("range", size, cfg.MUTED))
    table = VGroup()
    for f, d, r, color in rows_tex:
        table.add(VGroup(eq(f, size, color), eq(d, size, cfg.WHITE), eq(r, size, cfg.WHITE)))
    col_x = (RIGHT_X - 2.35, RIGHT_X + 0.15, RIGHT_X + 2.3)
    for k, row in enumerate(table):
        for item, x in zip(row, col_x):
            item.move_to([x, 0.15 - 1.05 * k, 0])
    header[0].move_to([col_x[1], 1.05, 0])
    header[1].move_to([col_x[2], 1.05, 0])
    scene.play(FadeOut(VGroup(pa, pb, link, la, lb)), FadeIn(dom), run_time=0.9)
    scene.play(FadeIn(ran), run_time=0.9)
    scene.play(FadeOut(sin_name), run_time=0.4)
    scene.play(arc_name.animate.move_to([RIGHT_X, 2.4, 0]), run_time=0.5)
    scene.play(FadeIn(header), FadeIn(table[0], shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 3, LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in table[1:]], lag_ratio=0.5), run_time=1.6)

    # --- 3. worked example: sin^-1(-1/2) -----------------------------------------------------------------------------------
    beat(scene, t, 3)
    q1 = eq(rf"\sin^{{-1}}\!\left({sfrac(P.sin_arg)}\right) = \ ?", cfg.FONT["body"], cfg.WHITE).move_to([RIGHT_X, 1.25, 0])
    wrong_pi = 1 - P.arcsin_pi
    tempting = eq(rf"{pi_tex(wrong_pi)}\ ?", cfg.FONT["body"], cfg.RED).move_to([RIGHT_X - 1.4, 0.0, 0])
    why = txt("not in the range", cfg.FONT["small"], cfg.RED).next_to(tempting, RIGHT, buff=0.4)
    answer = boxed(eq(rf"\sin^{{-1}}\!\left({sfrac(P.sin_arg)}\right) = {pi_tex(P.arcsin_pi)}", cfg.FONT["body"],
                      cfg.RESULT)).move_to([RIGHT_X, -1.55, 0])
    hit = axes.c2p(float(P.sin_arg), P.arcsin_value)
    guide_v = DashedLine(axes.c2p(float(P.sin_arg), 0), hit, stroke_color=cfg.WHITE, stroke_width=3, dash_length=0.1)
    guide_h = DashedLine(hit, axes.c2p(0, P.arcsin_value), stroke_color=cfg.WHITE, stroke_width=3, dash_length=0.1)
    hit_dot = glow_dot(hit, cfg.GOLD, 0.11)
    hit_label = eq(rf"\left({sfrac(P.sin_arg)},\ {pi_tex(P.arcsin_pi)}\right)", cfg.FONT["small"], cfg.GOLD)
    # Keep the coordinate callout above the plot, clear of ticks and both curves.
    hit_label.move_to([AX_CENTER[0], 3.05, 0])
    hit_bg = BackgroundRectangle(hit_label, color=cfg.BG, fill_opacity=0.75, buff=0.08)
    scene.play(FadeOut(VGroup(header, table)), run_time=0.5)
    scene.play(Write(q1), run_time=0.8)
    scene.play(FadeIn(tempting), run_time=0.7)
    cut1 = strike(tempting)
    scene.play(Create(cut1), FadeIn(why), run_time=0.8)
    scene.play(Create(guide_v), run_time=0.7)
    scene.play(FadeIn(hit_dot, scale=1.3), Create(guide_h), FadeIn(hit_bg), FadeIn(hit_label), run_time=0.9)
    play_in(scene, t, 4, FadeIn(answer, scale=1.05), run_time=0.9)

    # --- 4. cos^-1(-1/2) on the circle ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    graph_parts = [axes, marks, sine, image, mirror, mirror_name, dom, ran, guide_v, guide_h, hit_dot, hit_label, hit_bg]
    scene.play(*[FadeOut(m) for m in graph_parts], FadeOut(VGroup(q1, tempting, cut1, why, answer, arc_name)),
               run_time=0.8)
    view = CircleView(AX_CENTER, 2.15, reach=1.3)
    upper = Arc(radius=view.r, start_angle=0, angle=PI, arc_center=view.center, stroke_color=cfg.COS, stroke_width=14,
                stroke_opacity=0.45)
    upper_name = eq(r"\text{range } [0,\,\pi]", cfg.FONT["small"], cfg.COS).next_to(view.p(PI / 5), UR, buff=0.12)
    xline = DashedLine(view.xy(float(P.cos_arg), -1.25), view.xy(float(P.cos_arg), 1.25), stroke_color=cfg.COS,
                       stroke_width=4, dash_length=0.12)
    xline_name = eq(rf"\cos = {sfrac(P.cos_arg)}", cfg.FONT["small"], cfg.COS).next_to(xline.get_start(), LEFT, buff=0.15)
    xline_name.shift(UP * 0.2 + LEFT * 0.2)
    q2 = eq(rf"\cos^{{-1}}\!\left({sfrac(P.cos_arg)}\right) = \ ?", cfg.FONT["body"], cfg.WHITE).move_to([RIGHT_X, 2.2, 0])
    a2 = P.arccos_value
    p2 = glow_dot(view.p(a2), cfg.GOLD, 0.12)
    ray2 = Line(view.center, view.p(a2), stroke_color=cfg.WHITE, stroke_width=5)
    arc2 = Arc(radius=0.45, start_angle=0, angle=a2, arc_center=view.center, stroke_color=cfg.GOLD, stroke_width=5)
    arc2_label = eq(pi_tex(P.arccos_pi), cfg.FONT["small"], cfg.GOLD).move_to(view.p(a2 / 2, 0.52))
    answer2 = boxed(eq(rf"\cos^{{-1}}\!\left({sfrac(P.cos_arg)}\right) = {pi_tex(P.arccos_pi)}", cfg.FONT["body"],
                       cfg.RESULT)).move_to([RIGHT_X, 0.9, 0])
    scene.play(Create(view.group), Write(q2), run_time=1.0)
    scene.play(Create(upper), FadeIn(upper_name), run_time=1.0)
    scene.play(Create(xline), FadeIn(xline_name), run_time=0.9)
    scene.play(Create(ray2), FadeIn(p2, scale=1.3), Create(arc2), FadeIn(arc2_label), run_time=1.0)
    play_in(scene, t, 5, FadeIn(answer2, scale=1.05), run_time=0.9)

    # --- 5. the rule cos^-1(-x) = pi - cos^-1 x ----------------------------------------------------------------------------------
    beat(scene, t, 5)
    partner = 1 - P.arccos_pi
    p3 = glow_dot(view.p(float(partner) * PI), cfg.PHASE, 0.11)
    level = DashedLine(view.p(a2), view.p(float(partner) * PI), stroke_color=cfg.PHASE, stroke_width=3, dash_length=0.1)
    p3_label = eq(pi_tex(partner), cfg.FONT["small"], cfg.PHASE).next_to(view.p(float(partner) * PI), UR, buff=0.12)
    rule = eq(r"\cos^{-1}(-x) = \pi - \cos^{-1}x", cfg.FONT["body"], cfg.PHASE).move_to([RIGHT_X, -0.7, 0])
    check = eq(rf"\pi - {pi_tex(partner)} = {pi_tex(P.arccos_pi)}", cfg.FONT["body"], cfg.WHITE).move_to([RIGHT_X, -2.0, 0])
    scene.play(TransformFromCopy(p2, p3), Create(level), FadeIn(p3_label), run_time=1.2)
    scene.play(Write(rule), run_time=1.2)
    play_in(scene, t, 6, FadeIn(check, shift=UP * 0.1), run_time=0.9)

    # --- 6. the trap: sin^-1(sin 3pi/5) --------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(upper, upper_name, xline, xline_name, q2, p2, ray2, arc2, arc2_label, answer2, p3, level,
                              p3_label, rule, check)), run_time=0.8)
    trap = float(P.trap_pi) * PI
    q3 = eq(rf"\sin^{{-1}}\!\left(\sin {pi_tex(P.trap_pi)}\right) = \ ?", cfg.FONT["body"], cfg.WHITE)
    q3.move_to([RIGHT_X, 2.2, 0])
    ray3 = Line(view.center, view.p(trap), stroke_color=cfg.WHITE, stroke_width=5)
    p_trap = glow_dot(view.p(trap), cfg.GOLD, 0.12)
    trap_label = eq(pi_tex(P.trap_pi), cfg.FONT["small"], cfg.GOLD).next_to(view.p(trap), UL, buff=0.12)
    guess = eq(rf"{pi_tex(P.trap_pi)}\ ?", cfg.FONT["section"], cfg.GOLD).move_to([RIGHT_X, 0.35, 0])
    scene.play(Write(q3), run_time=1.0)
    scene.play(Create(ray3), FadeIn(p_trap, scale=1.3), FadeIn(trap_label), run_time=1.0)
    play_in(scene, t, 7, FadeIn(guess, shift=UP * 0.1), run_time=0.8)

    # --- 7. outside the range --------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    right_half = Arc(radius=view.r, start_angle=-PI / 2, angle=PI, arc_center=view.center, stroke_color=cfg.SIN,
                     stroke_width=14, stroke_opacity=0.45)
    half_name = eq(rf"\text{{range }} \left[{pi_tex(-HALF)},\,{pi_tex(HALF)}\right]", cfg.FONT["small"], cfg.SIN)
    half_name.next_to(view.center + DOWN * view.r, DOWN, buff=0.3)
    too_big = eq(rf"{pi_tex(P.trap_pi)} > {pi_tex(HALF)}", cfg.FONT["body"], cfg.RED).move_to([RIGHT_X, -1.2, 0])
    scene.play(Create(right_half), FadeIn(half_name), run_time=1.1)
    scene.play(p_trap.animate.set_color(cfg.RED), trap_label.animate.set_color(cfg.RED), ray3.animate.set_color(cfg.RED),
               run_time=0.7)
    cut2 = strike(guess)
    play_in(scene, t, 8, FadeIn(too_big), Create(cut2), run_time=0.9)

    # --- 8. the mirror twin at the same height --------------------------------------------------------------------------------------
    beat(scene, t, 8)
    twin = float(P.trap_answer_pi) * PI
    same = DashedLine(view.p(trap), view.p(twin), stroke_color=cfg.WHITE, stroke_width=3, dash_length=0.1)
    yaxis_glow = Line(view.center + DOWN * view.r * 1.3, view.center + UP * view.r * 1.3, stroke_color=cfg.PHASE,
                      stroke_width=5, stroke_opacity=0.8)
    p_twin = glow_dot(view.p(twin), cfg.GOLD, 0.12)
    ray_twin = Line(view.center, view.p(twin), stroke_color=cfg.GOLD, stroke_width=5)
    twin_label = eq(pi_tex(P.trap_answer_pi), cfg.FONT["small"], cfg.GOLD).next_to(view.p(twin), UR, buff=0.12)
    answer3 = boxed(eq(rf"\sin^{{-1}}\!\left(\sin {pi_tex(P.trap_pi)}\right) = {pi_tex(P.trap_answer_pi)}",
                       cfg.FONT["body"], cfg.RESULT)).move_to([RIGHT_X, -2.75, 0])
    scene.play(Create(yaxis_glow), run_time=0.7)
    scene.play(Create(same), TransformFromCopy(p_trap, p_twin), run_time=1.2)
    scene.play(Create(ray_twin), FadeIn(twin_label), run_time=0.8)
    play_in(scene, t, 9, FadeIn(answer3, scale=1.05), run_time=0.9)

    # --- 9. the rule ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 9)
    rule_lines = VGroup(txt("a principal value must lie", cfg.FONT["small"], cfg.WHITE),
                        txt("in the principal range", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.18)
    closing = VGroup(rule_lines, chip("check the range first", cfg.SIN)).arrange(DOWN, buff=0.4)
    fit_width(closing, 6.8)
    closing.move_to([RIGHT_X, -0.8, 0])
    scene.play(FadeOut(VGroup(q3, guess, cut2, too_big, yaxis_glow)), run_time=0.5)
    scene.play(answer3.animate.move_to([RIGHT_X, 1.7, 0]), run_time=0.6)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.12) for c in closing], lag_ratio=0.4), run_time=1.4)
    finish(scene, t, fill=lambda s: [p_twin.animate(rate_func=there_and_back).scale(1.35)])
