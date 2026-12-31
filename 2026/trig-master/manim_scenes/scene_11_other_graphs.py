"""Scene 11 — graphs of tan, cot, sec and cosec (NCERT Class 11, 3.3–3.4).
Left: a unit circle with the vertical tangent line x = 1. The radius at θ is
extended until it meets the line; the orange segment it cuts off has height
tan θ (similar triangles: sin θ / cos θ = height / 1). A live readout follows
θ to 88° (tan ≈ 28.6) and then to 90°, where the ray is parallel to the line:
"tan 90° undefined". Right: the tangent graph is traced live from the same θ
between asymptotes at ±π/2, then its neighbouring branches appear; a ray at
θ + π lies on the same line, so the period is π (a red "period 2π" is struck
out). Then cosec over a faint sine and sec over a faint cosine, with the red
band |y| < 1 that neither can enter ("sec x = 1/2: no solution"). Finally the
domain-and-range table of all six functions (``trig_models.DOMAIN_RANGE``).
"""

from fractions import Fraction

from manim_scenes.trig_props import *

O = pm.OTHER
C0 = np.array([-4.7, -0.55, 0.0])
RC = 1.55
Y_LIMIT = 4.05          # screen half-height a drawn ray may reach above/below the circle centre


class Scene11OtherGraphs(Scene):
    def construct(self) -> None:
        play_scene(self)


def tangent_hit(theta: float) -> np.ndarray:
    """Where the extended radius meets the line x = 1 (screen units), clipped to the frame."""
    t = np.tan(theta)
    height = float(np.clip(RC * t, -Y_LIMIT, Y_LIMIT))
    return C0 + np.array([RC, height, 0.0])


def ray_end(theta: float) -> np.ndarray:
    """End of the drawn extended radius: the tangent hit, or the frame edge for steep angles."""
    c, s = np.cos(theta), np.sin(theta)
    if c > 1e-6 and abs(RC * s / c) <= Y_LIMIT:
        return C0 + RC / c * np.array([c, s, 0.0])
    return C0 + Y_LIMIT / max(abs(s), 1e-6) * np.array([c, s, 0.0])


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "11", "Graphs of tan, cot, sec and cosec")
    view = CircleView(C0, RC, reach=1.25)
    tline = Line([C0[0] + RC, -3.75, 0], [C0[0] + RC, 4.0, 0], stroke_color=cfg.WHITE, stroke_width=3,
                 stroke_opacity=0.7)
    touch = glow_dot(view.p(0), cfg.WHITE, 0.07)
    tl_name = txt("tangent line", cfg.FONT["small"], cfg.MUTED).next_to(tline.get_start(), RIGHT, buff=0.15).shift(UP * 0.35)

    # --- 0. the tangent line ---------------------------------------------------------------------------------------
    scene.play(Create(view.group), run_time=1.0)
    scene.play(Create(tline), FadeIn(touch), FadeIn(tl_name), run_time=1.2)

    # --- 1. extend the radius: the orange height is tan θ ---------------------------------------------------------
    beat(scene, t, 1)
    theta = ValueTracker(O.probe_deg * DEGREES)
    cos_leg, sin_leg = view.projections(theta.get_value)
    radius = view.ray(theta.get_value, cfg.WHITE)
    dot = view.dot(theta.get_value)
    extension = live(VMobject(), lambda: DashedLine(view.p(theta.get_value()), ray_end(theta.get_value()),
                                                    stroke_color=cfg.WHITE, stroke_width=3, dash_length=0.12))
    tan_seg = live(VMobject(), lambda: Line(view.p(0), tangent_hit(theta.get_value()), stroke_color=cfg.TAN, stroke_width=9))
    hit = live(VGroup(), lambda: glow_dot(tangent_hit(theta.get_value()), cfg.TAN, 0.09))
    scene.add(cos_leg, sin_leg, radius, dot)
    scene.play(FadeIn(VGroup(cos_leg, sin_leg, radius, dot)), run_time=0.8)
    scene.add(extension, tan_seg, hit)
    scene.play(FadeIn(VGroup(extension, tan_seg, hit)), run_time=1.0)
    tan_label = eq(r"\tan\theta", cfg.FONT["label"], cfg.TAN).next_to(tangent_hit(theta.get_value()), RIGHT, buff=0.2)
    one_label = eq("1", cfg.FONT["label"], cfg.WHITE).next_to(view.p(0), DOWN, buff=0.15).shift(LEFT * RC / 2)
    ratio = eq(r"\frac{\sin\theta}{\cos\theta} = \frac{\tan\theta}{1}", cfg.FONT["body"], cfg.WHITE).move_to([2.8, 1.0, 0])
    scene.play(FadeIn(tan_label), FadeIn(one_label), run_time=0.8)
    play_in(scene, t, 2, Write(ratio), run_time=1.6)

    # --- 2. towards 90°: no hit point -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    readout = always_redraw(lambda: VGroup(
        eq(r"\tan\theta =", cfg.FONT["body"], cfg.TAN),
        DecimalNumber(np.tan(min(theta.get_value(), 89.99 * DEGREES)), num_decimal_places=2, font_size=56,
                      color=cfg.TAN)).arrange(RIGHT, buff=0.2).move_to([2.8, -1.0, 0]))
    angle_read = always_redraw(lambda: eq(deg_tex(theta.get_value() / DEGREES), cfg.FONT["body"], cfg.GOLD)
                               .move_to([2.8, -2.2, 0]))
    scene.play(FadeOut(tan_label), FadeOut(ratio), FadeIn(readout), FadeIn(angle_read), run_time=0.8)
    scene.play(theta.animate.set_value(88 * DEGREES), run_time=4.0, rate_func=smooth)
    readout.clear_updaters()
    angle_read.clear_updaters()
    undefined = eq(r"\tan 90^\circ\ \text{undefined}", cfg.FONT["section"], cfg.RED).move_to([2.8, -1.0, 0])
    scene.play(theta.animate.set_value(PI / 2), FadeOut(readout), FadeOut(angle_read), run_time=1.2)
    play_in(scene, t, 3, FadeIn(undefined, scale=1.05), run_time=0.9)

    # --- 3. the graph, traced from the same θ ------------------------------------------------------------------------
    beat(scene, t, 3)
    axes = trig_axes([-PI, 2 * PI], [-3.0, 3.0], 7.4, 5.5, at=[2.75, -0.15, 0])
    marks = pi_labels(axes, [Fraction(-1, 2), Fraction(1, 2), Fraction(3, 2)], y=0)
    for m in marks:
        m.shift(RIGHT * 0.32)
    asym = VGroup(*[asymptote(axes, x, -3.0, 3.0) for x in (-PI / 2, PI / 2, 3 * PI / 2)])
    lo = -1.25
    theta.set_value(lo)
    trace = live(VMobject(), lambda: branch_curve(axes, np.tan, lo, max(theta.get_value(), lo + 0.01), cfg.TAN, 6))
    gdot = live(VGroup(), lambda: glow_dot(axes.c2p(theta.get_value(), float(np.clip(np.tan(theta.get_value()), -3, 3))),
                                           cfg.TAN, 0.08))
    # Clear the readout before axis labels appear in the same part of the frame.
    scene.play(FadeOut(undefined), FadeOut(tl_name), run_time=0.4)
    scene.play(Create(axes), FadeIn(marks), Create(asym), run_time=1.0)
    scene.add(trace, gdot)
    scene.play(theta.animate.set_value(1.25), run_time=5.0, rate_func=linear)
    trace.clear_updaters()
    others = VGroup(branch_curve(axes, np.tan, -PI + 0.02, -PI / 2 - 0.02, cfg.TAN, 6),
                    branch_curve(axes, np.tan, PI / 2 + 0.02, 3 * PI / 2 - 0.02, cfg.TAN, 6),
                    branch_curve(axes, np.tan, 3 * PI / 2 + 0.02, 2 * PI, cfg.TAN, 6))
    name = eq(r"y = \tan x", cfg.FONT["body"], cfg.TAN).move_to([2.75, 3.25, 0])
    play_in(scene, t, 4, Create(others), FadeIn(name), run_time=1.6)

    # --- 4. period π, not 2π ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    probe = 0.75
    scene.play(theta.animate.set_value(probe), run_time=1.0)
    opposite = glow_dot(view.p(probe + PI), cfg.PHASE, 0.1)
    through = DashedLine(view.p(probe + PI), view.p(probe), stroke_color=cfg.PHASE, stroke_width=3, dash_length=0.1)
    y0 = float(np.tan(probe))
    hop = Arrow(axes.c2p(probe, y0), axes.c2p(probe + PI, y0), buff=0.1, stroke_color=cfg.PHASE, stroke_width=5)
    hop_label = eq(r"+\pi", cfg.FONT["label"], cfg.PHASE).next_to(hop, UP, buff=0.1)
    scene.play(FadeIn(opposite), Create(through), run_time=1.0)
    scene.play(GrowArrow(hop), FadeIn(hop_label), run_time=1.0)
    wrong = eq(r"\text{period } 2\pi", cfg.FONT["body"], cfg.RED)
    right = eq(r"\text{period } \pi", cfg.FONT["body"], cfg.RESULT)
    verdict = VGroup(wrong, right).arrange(RIGHT, buff=0.8).move_to([2.75, -3.45, 0])
    scene.play(FadeIn(wrong), run_time=0.6)
    play_in(scene, t, 5, Create(strike(wrong)), FadeIn(boxed(right)), run_time=1.0)

    # --- 5. cosec over sine -------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    for m in (cos_leg, sin_leg, radius, dot, extension, tan_seg, hit, gdot):
        m.clear_updaters()
    scene.play(*[FadeOut(m) for m in scene.mobjects if not getattr(m, "_is_project_background", False)], run_time=0.8)
    wide = trig_axes([-2 * PI, 2 * PI], [-3.0, 3.0], 13.2, 5.6, at=[0, -0.55, 0])
    ticks = pi_labels(wide, [Fraction(-2), Fraction(-1), Fraction(1), Fraction(2)], y=0)
    for m in ticks:
        m.shift(RIGHT * 0.22)
    sine = curve_on(wide, np.sin, -2 * PI, 2 * PI, cfg.SIN, 3, samples=200, glow=False).set_stroke(opacity=0.45)
    csc = branch_curve(wide, lambda x: 1 / np.sin(x) if abs(np.sin(x)) > 1e-9 else np.inf, -2 * PI, 2 * PI, cfg.SIN, 6,
                       samples=500)
    csc_asym = VGroup(*[asymptote(wide, k * PI, -3, 3) for k in (-2, -1, 0, 1, 2)])
    touches = VGroup(*[glow_dot(wide.c2p(x, np.sin(x)), cfg.GOLD, 0.08) for x in (-3 * PI / 2, -PI / 2, PI / 2, 3 * PI / 2)])
    csc_name = eq(r"y = \csc x = \frac{1}{\sin x}", cfg.FONT["body"], cfg.SIN).move_to([0, 3.0, 0])
    scene.play(Create(wide), FadeIn(ticks), Create(sine), FadeIn(csc_name), run_time=1.4)
    scene.play(Create(csc_asym), Create(csc), run_time=2.2)
    play_in(scene, t, 6, FadeIn(touches), run_time=0.8)

    # --- 6. sec over cosine; the forbidden band ------------------------------------------------------------------------------
    beat(scene, t, 6)
    cosine = curve_on(wide, np.cos, -2 * PI, 2 * PI, cfg.COS, 3, samples=200, glow=False).set_stroke(opacity=0.45)
    sec = branch_curve(wide, lambda x: 1 / np.cos(x) if abs(np.cos(x)) > 1e-9 else np.inf, -2 * PI, 2 * PI, cfg.COS, 6,
                       samples=500)
    sec_asym = VGroup(*[asymptote(wide, (k + 0.5) * PI, -3, 3) for k in (-2, -1, 0, 1)])
    sec_name = eq(r"y = \sec x = \frac{1}{\cos x}", cfg.FONT["body"], cfg.COS).move_to([-3.4, 3.0, 0])
    band = Rectangle(width=wide.x_length, height=abs(wide.c2p(0, 1)[1] - wide.c2p(0, -1)[1]), stroke_width=0,
                     fill_color=cfg.RED, fill_opacity=0.16).move_to(wide.c2p(0, 0))
    no_sol = VGroup(eq(r"\sec x = \tfrac12", cfg.FONT["body"], cfg.RED), cross_mark(0.24)).arrange(RIGHT, buff=0.3)
    # Keep the worked example above the plot, away from ticks and branches.
    no_sol.move_to([3.5, 3.0, 0])
    no_sol_bg = BackgroundRectangle(no_sol, color=cfg.BG, fill_opacity=0.75, buff=0.12)
    scene.play(FadeOut(VGroup(sine, csc, csc_asym, touches)), fade_through(csc_name, sec_name), run_time=0.9)
    scene.play(Create(cosine), Create(sec_asym), Create(sec), run_time=2.2)
    scene.play(FadeIn(band), run_time=0.8)
    play_in(scene, t, 7, FadeIn(no_sol_bg), FadeIn(no_sol), run_time=0.8)

    # --- 7. the table: header, sin and cos --------------------------------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(*[FadeOut(m) for m in (wide, ticks, cosine, sec, sec_asym, sec_name, band, no_sol, no_sol_bg)], run_time=0.8)
    size = cfg.FONT["small"]
    header = VGroup(txt("function", size, cfg.MUTED), txt("domain", size, cfg.MUTED), txt("range", size, cfg.MUTED))
    colors = (cfg.SIN, cfg.COS, cfg.TAN, cfg.TAN, cfg.COS, cfg.SIN)
    rows = VGroup()
    for (f, dom, ran), color in zip(pm.DOMAIN_RANGE, colors):
        rows.add(VGroup(eq(f, size, color), eq(dom, size, cfg.WHITE), eq(ran, size, cfg.WHITE)))
    col_x = (-4.9, -0.9, 4.0)
    for row in [header, *rows]:
        for item, x in zip(row, col_x):
            item.set_x(x)
    header.move_to([0, 3.0, 0]).set_x(0)
    for item, x in zip(header, col_x):
        item.set_x(x)
    for k, row in enumerate(rows):
        row.set_y(2.05 - 0.98 * k)
    rule = Line([-6.6, 2.6, 0], [6.6, 2.6, 0], stroke_color=cfg.MUTED, stroke_width=2)
    scene.play(FadeIn(header), Create(rule), run_time=0.8)
    play_in(scene, t, 8, LaggedStart(FadeIn(rows[0], shift=UP * 0.1), FadeIn(rows[1], shift=UP * 0.1), lag_ratio=0.4),
            run_time=1.6)

    # --- 8. the rest of the family -----------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in rows[2:]], lag_ratio=0.35), run_time=2.4)
    notes = [
        (VGroup(rows[0][1], rows[1][1], rows[0][2], rows[1][2]), "every real number in, values from −1 to 1 out", cfg.WHITE),
        (VGroup(rows[2][1], rows[4][1]), "tan and sec are undefined where cos x = 0", cfg.COS),
        (VGroup(rows[3][1], rows[5][1]), "cot and csc are undefined where sin x = 0", cfg.SIN),
        (VGroup(rows[4][2], rows[5][2]), "sec and csc never lie between −1 and 1", cfg.RED),
    ]
    note = None
    for group, words, color in notes:
        frame = SurroundingRectangle(group, color=cfg.GOLD, buff=0.1, corner_radius=0.08, stroke_width=3)
        new_note = caption(words, color, cfg.FONT["small"], y=-3.55)
        anims = [Create(frame), fade_through(note, new_note) if note is not None else FadeIn(new_note)]
        scene.play(*anims, run_time=1.0)
        scene.wait(2.6)
        scene.play(FadeOut(frame), run_time=0.5)
        note = new_note
    finish(scene, t)
