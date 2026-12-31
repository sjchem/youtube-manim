"""Scene 20 — solving a triangle step by step (NCERT Class 11, 3.6 sine and cosine rules).
Left: the triangle drawn to scale from ``TRIANGLE.vertices()`` (A at the
origin, c along the base): given b = 5, c = 8 and the gold angle A = 60°;
"?" on side a and on angles B and C. Prediction chip: "largest angle faces
the longest side". Right, one step per beat: the law of cosines with the
substitution, 25 + 64 − 40 = 49, boxed a = 7 (side a turns to the result
colour and gets its label); the law of sines, sin B = 5√3/14 ≈ 0.619; the
ambiguity check b < a ⇒ B < A, the obtuse twin 141.8° struck out, B ≈ 38.2°
boxed; C ≈ 81.8° from the angle sum. The prediction check glows side c and
angle C together. Area ½ bc sin A = 10√3 ≈ 17.3 square units with the
triangle filled. Closing: four numbered step chips.
Values from ``trig_models.TRIANGLE``.
"""

from manim_scenes.trig_props import *

T = pm.TRIANGLE
ORIGIN_A = np.array([-6.55, -2.6, 0.0])
SCALE = 0.77
RX = 3.75


class Scene20SolvingTriangle(Scene):
    def construct(self) -> None:
        play_scene(self)


def screen_vertices() -> dict[str, np.ndarray]:
    """Triangle corners on screen (to scale) — read by the contract audit."""
    return {k: ORIGIN_A + SCALE * v for k, v in T.vertices().items()}


def angle_arc(v, p1, p2, r: float, color: str) -> Arc:
    a1 = np.arctan2(*(np.array(p1) - v)[1::-1])
    a2 = np.arctan2(*(np.array(p2) - v)[1::-1])
    sweep = (a2 - a1) % TAU
    if sweep > PI:
        a1, sweep = a2, TAU - sweep
    return Arc(radius=r, start_angle=a1, angle=sweep, arc_center=v, stroke_color=color, stroke_width=6)


def bisector_point(v, p1, p2, dist: float) -> np.ndarray:
    u1 = (np.array(p1) - v) / np.linalg.norm(np.array(p1) - v)
    u2 = (np.array(p2) - v) / np.linalg.norm(np.array(p2) - v)
    d = u1 + u2
    return v + d / np.linalg.norm(d) * dist


def side_point(p, q, centroid, dist: float) -> np.ndarray:
    mid = (np.array(p) + np.array(q)) / 2
    out = mid - centroid
    return mid + out / np.linalg.norm(out) * dist


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "20", "Solving a triangle")
    V = screen_vertices()
    A, B, C = V["A"], V["B"], V["C"]
    G = (A + B + C) / 3
    side_c = Line(A, B, stroke_color=cfg.WHITE, stroke_width=6)
    side_b = Line(A, C, stroke_color=cfg.WHITE, stroke_width=6)
    side_a = DashedLine(B, C, stroke_color=cfg.MUTED, stroke_width=5, dash_length=0.15)
    corners = VGroup(*[txt(n, cfg.FONT["label"], cfg.MUTED).move_to(bisector_point(V[n], *[V[m] for m in "ABC" if m != n],
                                                                                    -0.45)) for n in "ABC"])
    arc_A = angle_arc(A, B, C, 0.6, cfg.GOLD)
    lab_A = eq(deg_tex(T.A_deg), cfg.FONT["small"], cfg.GOLD).move_to(bisector_point(A, B, C, 1.05))
    lab_b = eq(rf"b = {fx(T.b)}", cfg.FONT["small"], cfg.WHITE).move_to(side_point(A, C, G, 0.8))
    lab_c = eq(rf"c = {fx(T.c)}", cfg.FONT["small"], cfg.WHITE).move_to(side_point(A, B, G, 0.4))
    q_a = eq(r"a = \ ?", cfg.FONT["small"], cfg.MUTED).move_to(side_point(B, C, G, 0.6))
    arc_B = angle_arc(B, A, C, 0.7, cfg.SIN)
    arc_C = angle_arc(C, A, B, 0.5, cfg.COS)
    q_B = eq("?", cfg.FONT["small"], cfg.SIN).move_to(bisector_point(B, A, C, 1.05))
    q_C = eq("?", cfg.FONT["small"], cfg.COS).move_to(bisector_point(C, A, B, 0.85))

    # --- 0. the given triangle ---------------------------------------------------------------------------------------------
    scene.play(Create(side_c), Create(side_b), run_time=1.2)
    scene.play(Create(side_a), FadeIn(corners), run_time=0.8)
    scene.play(Create(arc_A), FadeIn(lab_A), FadeIn(lab_b), FadeIn(lab_c), run_time=1.0)
    play_in(scene, t, 1, FadeIn(q_a), Create(arc_B), Create(arc_C), FadeIn(q_B), FadeIn(q_C), run_time=1.0)

    # --- 1. predict ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    rule = on_panel(VGroup(txt("the largest angle faces", cfg.FONT["small"], cfg.GOLD),
                           txt("the longest side", cfg.FONT["small"], cfg.GOLD)).arrange(DOWN, buff=0.15), cfg.GOLD)
    rule.move_to([RX, 0.2, 0])
    ask = txt("Which angle is largest?", cfg.FONT["body"], cfg.WHITE).move_to([RX, 1.7, 0])
    scene.play(FadeIn(ask), run_time=0.8)
    play_in(scene, t, 2, FadeIn(rule, shift=UP * 0.1), Indicate(q_B), Indicate(q_C), run_time=1.2)

    # --- 2. law of cosines ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    loc = eq(r"a^2 = b^2 + c^2 - 2bc\cos A", cfg.FONT["section"], cfg.WHITE).move_to([RX, 2.3, 0])
    sub = eq(rf"a^2 = {fx(T.b)}^2 + {fx(T.c)}^2 - 2\cdot{fx(T.b)}\cdot{fx(T.c)}\cos {deg_tex(T.A_deg)}", cfg.FONT["body"])
    fit_width(sub, 6.3)
    sub.move_to([RX, 1.15, 0])
    scene.play(FadeOut(VGroup(ask, rule)), run_time=0.5)
    scene.play(Write(loc), run_time=1.1)
    play_in(scene, t, 3, FadeIn(sub, shift=DOWN * 0.1), run_time=1.1)

    # --- 3. a = 7 --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    two_bc_cos = 2 * T.b * T.c * np.cos(T.A_deg * DEGREES)
    arith = eq(rf"= {fx(T.b ** 2)} + {fx(T.c ** 2)} - {fx(two_bc_cos)} = {fx(T.a_squared)}", cfg.FONT["body"])
    arith.move_to([RX, 0.1, 0])
    a_res = boxed(eq(rf"a = {fx(T.a)}", cfg.FONT["section"], cfg.RESULT)).move_to([RX, -1.25, 0])
    side_a_new = Line(B, C, stroke_color=cfg.RESULT, stroke_width=6)
    lab_a = eq(rf"a = {fx(T.a)}", cfg.FONT["small"], cfg.RESULT).move_to(q_a)
    scene.play(FadeIn(arith, shift=DOWN * 0.1), run_time=1.0)
    scene.play(FadeIn(a_res, scale=1.05), run_time=0.9)
    play_in(scene, t, 4, ReplacementTransform(side_a, side_a_new), fade_through(q_a, lab_a), run_time=1.0)

    # --- 4. law of sines --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    los = eq(rf"\frac{{\sin B}}{{{fx(T.b)}}} = \frac{{\sin {deg_tex(T.A_deg)}}}{{{fx(T.a)}}}", cfg.FONT["section"],
             cfg.SIN).move_to([RX, 1.9, 0])
    sinB = eq(rf"\sin B = \frac{{{fx(T.b)}\sqrt3}}{{{fx(2 * T.a)}}} \approx {fx(T.sin_B, 3)}", cfg.FONT["section"], cfg.SIN)
    sinB.move_to([RX, 0.1, 0])
    scene.play(FadeOut(VGroup(loc, sub, arith)), run_time=0.5)
    scene.play(a_res.animate.scale(0.75).move_to([RX + 2.0, 3.05, 0]), run_time=0.5)
    scene.play(Write(los), run_time=1.3)
    play_in(scene, t, 5, FadeIn(sinB, shift=DOWN * 0.1), run_time=1.0)

    # --- 5. ambiguity: B is acute --------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    order = eq(rf"b < a \ \Rightarrow\ B < A = {deg_tex(T.A_deg)}", cfg.FONT["body"], cfg.WHITE).move_to([RX, -1.2, 0])
    twin = eq(rf"{deg_tex(180 - T.B_deg, 1)}", cfg.FONT["body"], cfg.RED).move_to([RX - 1.9, -2.4, 0])
    B_res = boxed(eq(rf"B \approx {deg_tex(T.B_deg, 1)}", cfg.FONT["body"], cfg.RESULT)).move_to([RX + 1.2, -2.4, 0])
    lab_B = eq(deg_tex(T.B_deg, 1), cfg.FONT["small"], cfg.SIN).move_to(bisector_point(B, A, C, 1.25))
    scene.play(FadeIn(order, shift=UP * 0.1), run_time=1.0)
    scene.play(FadeIn(twin), run_time=0.6)
    cut = strike(twin)
    scene.play(Create(cut), run_time=0.6)
    play_in(scene, t, 6, FadeIn(B_res, scale=1.05), fade_through(q_B, lab_B), run_time=1.0)

    # --- 6. C from the angle sum --------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    C_line = eq(rf"C = 180^\circ - {deg_tex(T.A_deg)} - {deg_tex(T.B_deg, 1)} \approx {deg_tex(T.C_deg, 1)}",
                cfg.FONT["body"], cfg.COS)
    fit_width(C_line, 6.3)
    C_line.move_to([RX, 0.9, 0])
    lab_C = eq(deg_tex(T.C_deg, 1), cfg.FONT["small"], cfg.COS).move_to(bisector_point(C, A, B, 0.95))
    scene.play(FadeOut(VGroup(los, sinB, order, twin, cut)), run_time=0.5)
    scene.play(B_res.animate.scale(0.75).move_to([RX - 1.6, 3.05, 0]), run_time=0.5)
    scene.play(Write(C_line), run_time=1.2)
    play_in(scene, t, 7, fade_through(q_C, lab_C), run_time=0.8)

    # --- 7. check the prediction ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    glow_c = Line(A, B, stroke_color=cfg.GOLD, stroke_width=14, stroke_opacity=0.45)
    glow_C = angle_arc(C, A, B, 0.5, cfg.GOLD).set_stroke(width=12, opacity=0.6)
    pair = VGroup(eq(rf"\text{{longest: }} c = {fx(T.c)}", cfg.FONT["body"], cfg.GOLD),
                  eq(rf"\text{{largest: }} C \approx {deg_tex(T.C_deg, 1)}", cfg.FONT["body"], cfg.GOLD))
    pair.arrange(DOWN, buff=0.3).move_to([RX, -0.6, 0])
    ok = check_mark(0.36).next_to(pair, RIGHT, buff=0.35)
    scene.play(FadeIn(glow_c), FadeIn(pair[0]), run_time=0.9)
    scene.play(FadeIn(glow_C), FadeIn(pair[1]), run_time=0.9)
    play_in(scene, t, 8, Create(ok), run_time=0.6)

    # --- 8. area -----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    fill = Polygon(A, B, C, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.18)
    area_f = eq(r"\text{Area} = \tfrac12\, b\,c\,\sin A", cfg.FONT["section"], cfg.WHITE).move_to([RX, 1.2, 0])
    area_sub = eq(rf"= \tfrac12\cdot{fx(T.b)}\cdot{fx(T.c)}\cdot\tfrac{{\sqrt3}}{{2}} = {fx(T.area_root3)}\sqrt3",
                  cfg.FONT["body"]).move_to([RX, 0.0, 0])
    area_res = boxed(eq(rf"\approx {fx(T.area, 1)}\ \text{{square units}}", cfg.FONT["body"], cfg.RESULT))
    area_res.move_to([RX, -1.3, 0])
    scene.play(FadeOut(VGroup(C_line, pair, ok, glow_c, glow_C)), FadeIn(fill), run_time=0.8)
    scene.play(Write(area_f), run_time=1.1)
    scene.play(FadeIn(area_sub, shift=DOWN * 0.1), run_time=1.0)
    play_in(scene, t, 9, FadeIn(area_res, scale=1.05), run_time=0.9)

    # --- 9. four steps --------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 9)
    steps = VGroup(chip("1  law of cosines  →  a", cfg.WHITE), chip("2  law of sines  →  B", cfg.SIN),
                   chip("3  angle sum  →  C", cfg.COS), chip("4  ½ bc sin A  →  area", cfg.GOLD))
    steps.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([RX, -0.2, 0])
    scene.play(FadeOut(VGroup(area_f, area_sub, area_res, a_res, B_res)), run_time=0.7)
    scene.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.15) for s in steps], lag_ratio=0.3), run_time=2.0)
    finish(scene, t, fill=lambda s: [fill.animate(rate_func=there_and_back).set_fill(opacity=0.32)])
