"""Scene 02 — The number line keeps growing. A long muted number line. The
counting numbers 1, 2, 3, … light up as white dots. The equation x + 3 = 1
appears above; no white dot works, so zero and the negatives arrive in cyan
and the solution x = −2 glows green. Then 2x = 1: fraction ticks (halves,
thirds, quarters) fill the gaps and ½ glows green. Then x² = 2: a gold
square of area 2 is drawn on the line from 0 to √2, its side swings down
onto the line, and ±√2 ≈ ±1.414 glow green; the dotted line turns solid —
the real numbers, no gaps — with the nesting ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ underneath.
Then x² = −1 in large type. The line steps aside for a graph: the white
parabola y = x² and a red dashed line y = −1; a green dot slides along the
parabola with a live readout of x² that never drops below 0, and a red
"never meet" tag marks the gap. Closing: a faint purple dashed ray rises
from 0 off the line with a question mark — the number line may not be
complete. Values from ``complex_models.LADDER``.
"""

from manim_scenes.complex_props import *

L = pm.LADDER
LINE_Y = 0.2
U = 1.35            # screen units per 1 on the number line


def nx(x: float) -> np.ndarray:
    return np.array([x * U, LINE_Y, 0.0])


class Scene02NumberLine(Scene):
    def construct(self) -> None:
        play_scene(self)


def number_dot(x: float, color: str, radius: float = 0.09) -> VGroup:
    return glow_dot(nx(x), color, radius, reach=2.6)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "The number line keeps growing")
    line = Arrow(nx(-5.6), nx(5.6), buff=0, stroke_color=cfg.MUTED, stroke_width=3.4, tip_length=0.24,
                 max_tip_length_to_length_ratio=0.04)
    line.add_tip(at_start=True, tip_length=0.24)

    # --- 0. the line ----------------------------------------------------------------------------------------------------
    scene.play(Create(line), run_time=1.6)

    # --- 1. counting numbers, then x + 3 = 1 ------------------------------------------------------------------------------
    beat(scene, t, 1)
    counting = VGroup(*[number_dot(k, cfg.WHITE) for k in range(1, 5)])
    count_tags = VGroup(*[eq(str(k), cfg.FONT["small"], cfg.WHITE).next_to(nx(k), DOWN, buff=0.28) for k in range(1, 5)])
    n_name = txt("counting numbers", cfg.FONT["small"], cfg.WHITE).move_to([3.4, -1.25, 0])
    scene.play(LaggedStart(*[FadeIn(d, scale=1.4) for d in counting], lag_ratio=0.3), FadeIn(count_tags),
               FadeIn(n_name), run_time=1.8)
    eq1 = eq(rf"x + {L.shift} = {L.target}", cfg.FONT["section"], cfg.WHITE).move_to([-3.2, 2.3, 0])
    scene.play(Write(eq1), run_time=1.2)
    scene.wait(1.6)
    negatives = VGroup(*[number_dot(-k, cfg.REAL) for k in range(0, 5)])
    neg_tags = VGroup(*[eq(str(-k), cfg.FONT["small"], cfg.REAL).next_to(nx(-k), DOWN, buff=0.28) for k in range(0, 5)])
    z_name = txt("zero and negatives", cfg.FONT["small"], cfg.REAL).move_to([-3.4, -1.25, 0])
    scene.play(LaggedStart(*[FadeIn(d, scale=1.4) for d in negatives], lag_ratio=0.2), FadeIn(neg_tags), FadeIn(z_name),
               run_time=1.6)
    sol1 = eq(rf"x = {L.negative_root}", cfg.FONT["section"], cfg.OUT).next_to(eq1, RIGHT, buff=0.9)
    ring1 = Circle(radius=0.26, stroke_color=cfg.OUT, stroke_width=5).move_to(nx(L.negative_root))
    play_in(scene, t, 2, FadeIn(sol1, shift=LEFT * 0.1), Create(ring1), run_time=1.0)

    # --- 2. 2x = 1: fractions fill the gaps -------------------------------------------------------------------------------------
    beat(scene, t, 2)
    eq2 = eq(rf"{L.coeff}x = 1", cfg.FONT["section"], cfg.WHITE).move_to(eq1)
    ticks = VGroup()
    for q in (2, 3, 4, 5, 6):
        for p in range(-5 * q, 5 * q + 1):
            x = p / q
            if abs(x - round(x)) > 1e-9:
                ticks.add(Line(nx(x) + DOWN * 0.09, nx(x) + UP * 0.09, stroke_color=cfg.REAL, stroke_width=2,
                               stroke_opacity=0.6))
    sol2 = eq(rf"x = \tfrac{{{L.half.numerator}}}{{{L.half.denominator}}}", cfg.FONT["section"], cfg.OUT)
    sol2.next_to(eq2, RIGHT, buff=0.9)
    ring2 = Circle(radius=0.26, stroke_color=cfg.OUT, stroke_width=5).move_to(nx(float(L.half)))
    q_name = txt("fractions", cfg.FONT["small"], cfg.REAL).move_to([0.7, 1.25, 0])
    scene.play(FadeOut(VGroup(eq1, sol1, ring1, n_name, z_name)), run_time=0.5)
    scene.play(FadeIn(eq2), run_time=0.6)
    scene.play(Create(ticks), FadeIn(q_name), run_time=1.6)
    play_in(scene, t, 3, FadeIn(sol2, shift=LEFT * 0.1), Create(ring2), run_time=0.9)

    # --- 3. x² = 2: a new kind of number; the reals ----------------------------------------------------------------------------
    beat(scene, t, 3)
    eq3 = eq(rf"x^2 = {L.square}", cfg.FONT["section"], cfg.WHITE).move_to(eq1)
    side = L.root * U
    square = Square(side_length=side, stroke_color=cfg.ZVEC, stroke_width=4, fill_color=cfg.ZVEC,
                    fill_opacity=0.22).move_to(nx(0) + np.array([side / 2, side / 2, 0]))
    area = eq(rf"\text{{area}}\ {L.square}", cfg.FONT["small"], cfg.ZVEC).move_to(square)
    diag = Line(nx(0), nx(0) + UP * side, stroke_color=cfg.ZVEC, stroke_width=6)
    scene.play(FadeOut(VGroup(eq2, sol2, ring2, q_name)), run_time=0.5)
    scene.play(FadeIn(eq3), run_time=0.6)
    scene.play(FadeIn(square), FadeIn(area), run_time=1.0)
    scene.add(diag)
    scene.play(Rotate(diag, -PI / 2, about_point=nx(0)), run_time=1.4)
    roots = VGroup(number_dot(L.root, cfg.OUT, 0.11), number_dot(-L.root, cfg.OUT, 0.11))
    sol3 = eq(rf"x = \pm\sqrt{{{L.square}}} \approx \pm {fx(L.root, 3)}", cfg.FONT["body"], cfg.OUT)
    sol3.next_to(eq3, RIGHT, buff=0.7)
    scene.play(FadeIn(roots, scale=1.4), FadeIn(sol3, shift=LEFT * 0.1), run_time=1.0)
    scene.wait(2.0)
    solid = Line(nx(-5.45), nx(5.45), stroke_color=cfg.REAL, stroke_width=7)
    nest = eq(r"\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}", cfg.FONT["body"], cfg.REAL)
    nest.move_to([0, -2.35, 0])
    reals = txt("the real numbers: no gaps", cfg.FONT["body"], cfg.REAL).next_to(nest, DOWN, buff=0.3)
    scene.play(FadeOut(VGroup(square, area, diag)), run_time=0.5)
    scene.play(Create(solid), FadeOut(ticks), run_time=1.6)
    play_in(scene, t, 4, FadeIn(nest, shift=UP * 0.1), FadeIn(reals, shift=UP * 0.1), run_time=1.0)

    # --- 4. x² = −1 ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    eq4 = eq(rf"x^2 = {L.impossible}", cfg.FONT["hero"], cfg.WHITE).move_to([0, 2.2, 0])
    scene.play(FadeOut(VGroup(eq3, sol3)), run_time=0.4)
    play_in(scene, t, 5, FadeIn(eq4, scale=1.1), run_time=1.0)

    # --- 5. the parabola never meets y = −1 ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    number_line = VGroup(line, solid, counting, count_tags, negatives, neg_tags, roots, nest, reals)
    scene.play(FadeOut(number_line), eq4.animate.scale(0.7).move_to([4.3, 2.6, 0]), run_time=0.9)
    axes = plot_axes([-2.3, 2.3], [-1.7, 4.4], x_length=6.6, y_length=6.2, at=[-2.6, -0.15, 0], x_label="x", y_label="y")
    curve = curve_on(axes, L.parabola, -2.05, 2.05, cfg.WHITE, 6)
    low = DashedLine(axes.c2p(-2.3, L.impossible), axes.c2p(2.3, L.impossible), stroke_color=cfg.RED, stroke_width=4,
                     dash_length=0.16)
    low_tag = eq(rf"y = {L.impossible}", cfg.FONT["small"], cfg.RED).next_to(axes.c2p(2.3, L.impossible), RIGHT, buff=0.2)
    curve_tag = eq(r"y = x^2", cfg.FONT["small"], cfg.WHITE).next_to(axes.c2p(1.75, L.parabola(1.75)), RIGHT, buff=0.2)
    scene.play(Create(axes), run_time=1.0)
    scene.play(Create(curve), FadeIn(curve_tag), run_time=1.4)
    scene.play(Create(low), FadeIn(low_tag), run_time=1.0)
    x = ValueTracker(-1.9)
    rider = live(VGroup(), lambda: glow_dot(axes.c2p(x.get_value(), L.parabola(x.get_value())), cfg.OUT, 0.12))
    reading = readout(r"x^2 =", lambda: L.parabola(x.get_value()), 2, "", cfg.OUT, size=46).move_to([4.2, 1.0, 0])
    floor_note = eq(r"x^2 \ge 0", cfg.FONT["section"], cfg.OUT).move_to([4.2, -0.2, 0])
    scene.play(FadeIn(rider), FadeIn(reading), run_time=0.6)
    scene.play(x.animate.set_value(1.9), run_time=4.0, rate_func=there_and_back_with_pause)
    scene.play(FadeIn(floor_note, shift=UP * 0.1), run_time=0.8)
    gap = DoubleArrow(axes.c2p(0, 0), axes.c2p(0, L.impossible), buff=0.04, stroke_color=cfg.RED, stroke_width=4,
                      tip_length=0.18)
    never = txt("never meet", cfg.FONT["body"], cfg.RED).move_to([4.2, -1.4, 0])
    play_in(scene, t, 6, GrowFromCenter(gap), FadeIn(never), run_time=1.0)

    # --- 6. is the line complete? -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    rider.clear_updaters()
    reading.clear_updaters()
    scene.play(FadeOut(VGroup(axes, curve, curve_tag, low, low_tag, rider, reading, floor_note, gap, never)),
               eq4.animate.move_to([0, 2.7, 0]), run_time=0.9)
    again = Line(nx(-5.45), nx(5.45), stroke_color=cfg.REAL, stroke_width=7).shift(DOWN * 1.2)
    zero = eq("0", cfg.FONT["small"], cfg.REAL).next_to(again.get_center(), DOWN, buff=0.25)
    up = DashedLine(again.get_center(), again.get_center() + UP * 2.4, stroke_color=cfg.IMAG, stroke_width=4,
                    dash_length=0.15)
    mark = txt("?", 80, cfg.IMAG).next_to(up, RIGHT, buff=0.3).shift(UP * 0.5)
    scene.play(Create(again), FadeIn(zero), run_time=1.0)
    scene.play(Create(up), FadeIn(mark, scale=1.3), run_time=1.4)
    finish(scene, t, fill=lambda s: [mark.animate(rate_func=there_and_back).scale(1.25),
                                     up.animate(rate_func=there_and_back).set_stroke(opacity=0.5)])
