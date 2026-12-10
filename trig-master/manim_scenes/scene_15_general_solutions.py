"""Scene 15 — general solutions of trigonometric equations (NCERT Class 11, 3.5).
A wide sine graph across five half-turns; a dashed gold line at height ½ is
drawn and its six crossings pop in. The principal one, π/6, glows gold; its
mirror π − π/6 = 5π/6 is purple; +2π hop arrows show each repeating. Under the
axis every crossing is tagged with its n (gold for even n: nπ + π/6, purple
for odd n: nπ − π/6), and the single formula x = nπ + (−1)ⁿ π/6 is boxed.
Then the three general forms (sin, cos, tan rows, each in its colour).
Worked example 2cos²x + 3 sin x = 0, one line per step: the identity chip
cos²x = 1 − sin²x, the quadratic 2sin²x − 3 sin x − 2 = 0, its factors, two
branches; a vertical range bar [−1, 1] shows the root 2 far outside, so that
branch is struck out. sin x = −½ = sin(−π/6) gives the boxed answer. Check:
the graph returns with the line at −½; the n = 0 and n = 1 solutions (−π/6,
7π/6) glow on it, and the NCERT form nπ + (−1)ⁿ 7π/6 is shown as the same set.
Values from ``trig_models.GENERAL``.
"""

from fractions import Fraction

from manim_scenes.trig_props import *

G = pm.GENERAL
X_LO, X_HI = -2 * PI, 3 * PI
DEMO_N = range(-2, 4)


class Scene15GeneralSolutions(Scene):
    def construct(self) -> None:
        play_scene(self)


def sfrac(f: Fraction) -> str:
    sign = "-" if f < 0 else ""
    f = abs(f)
    if f.denominator == 1:
        return f"{sign}{f.numerator}"
    return rf"{sign}\tfrac{{{f.numerator}}}{{{f.denominator}}}"


def make_axes(at=(0, 0.95, 0)) -> Axes:
    return trig_axes([X_LO, X_HI], [-1.5, 1.5], 13.2, 3.6, at=at)


def tick_marks(axes: Axes) -> VGroup:
    """Multiples of pi, nudged to the side where the sine curve is not."""
    fractions = [Fraction(-2), Fraction(-1), Fraction(1), Fraction(2), Fraction(3)]
    marks = pi_labels(axes, fractions, y=0)
    for f, m in zip(fractions, marks):
        m.shift((RIGHT if f.numerator % 2 == 0 else LEFT) * 0.3)
    return marks


def demo_solutions() -> list[float]:
    """Crossings of y = sin x and y = level drawn in beats 0-2 — read by the contract audit."""
    return [pm.sin_general(G.demo_alpha, n) for n in DEMO_N]


def check_solutions() -> list[float]:
    """Solutions of the worked example drawn in beat 9."""
    return [x for x in G.solutions(range(-3, 5)) if X_LO <= x <= X_HI]


def poly_tex(a: int, b: int, c: int, var: str = r"\sin x") -> str:
    def term(k: int, body: str, first: bool) -> str:
        sign = "-" if k < 0 else ("" if first else "+")
        mag = abs(k)
        coef = "" if mag == 1 and body else str(mag)
        return f"{sign} {coef}{body}"
    return f"{term(a, var + '^2', True)} {term(b, var, False)} {term(c, '', False)} = 0".replace(r"\sin x^2", r"\sin^2 x")


def factor_tex(root: float) -> str:
    """(q sin x - p) for the root p/q."""
    f = Fraction(root).limit_denominator(12)
    q, p = f.denominator, f.numerator
    lead = "" if q == 1 else str(q)
    sign = "-" if p > 0 else "+"
    return rf"\left({lead}\sin x {sign} {abs(p)}\right)"


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "15", "General solutions")
    axes = make_axes()
    ticks = tick_marks(axes)
    sine = curve_on(axes, np.sin, X_LO, X_HI, cfg.SIN, 5, samples=260)
    level = float(G.level)
    line = DashedLine(axes.c2p(X_LO, level), axes.c2p(X_HI, level), stroke_color=cfg.GOLD, stroke_width=4,
                      dash_length=0.14)
    line_name = eq(rf"y = {sfrac(G.level)}", cfg.FONT["small"], cfg.GOLD).move_to(axes.c2p(-PI / 2, level + 0.42))
    question = eq(rf"\sin x = {sfrac(G.level)}", cfg.FONT["section"], cfg.WHITE).move_to([0, -2.0, 0])
    xs = demo_solutions()
    dots = VGroup(*[glow_dot(axes.c2p(x, level), cfg.WHITE, 0.09) for x in xs])

    # --- 0. infinitely many crossings -----------------------------------------------------------------------------------
    scene.play(Create(axes), FadeIn(ticks), run_time=1.0)
    scene.play(Create(sine), FadeIn(question), run_time=1.6)
    scene.play(Create(line), FadeIn(line_name), run_time=1.2)
    play_in(scene, t, 1, LaggedStart(*[FadeIn(d, scale=1.6) for d in dots], lag_ratio=0.25), run_time=1.6)

    # --- 1. principal, mirror, repeats ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    k0 = list(DEMO_N).index(0)
    k1 = list(DEMO_N).index(1)
    alpha_pi = Fraction(round(G.demo_alpha / PI * 6), 6)
    p_label = eq(pi_tex(alpha_pi), cfg.FONT["label"], cfg.GOLD).move_to(axes.c2p(xs[k0], -0.85))
    m_label = eq(rf"\pi - {pi_tex(alpha_pi)}", cfg.FONT["label"], cfg.PHASE).move_to(axes.c2p(xs[k1], -0.85))
    hops = VGroup()
    for k in (k0, k1):
        a, b = axes.c2p(xs[k], level + 0.55), axes.c2p(xs[k] + TAU, level + 0.55)
        hops.add(CurvedArrow(a, b, angle=-PI / 4, color=cfg.GOLD if k == k0 else cfg.PHASE, stroke_width=4))
    hop_tag = eq(r"+2\pi", cfg.FONT["small"], cfg.WHITE).next_to(hops, UP, buff=0.05)
    scene.play(FadeOut(question), dots[k0].animate.set_color(cfg.GOLD), FadeIn(p_label), run_time=0.9)
    scene.play(dots[k1].animate.set_color(cfg.PHASE), FadeIn(m_label), run_time=0.9)
    play_in(scene, t, 2, Create(hops), FadeIn(hop_tag), run_time=1.4)

    # --- 2. one formula ----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    n_tags = VGroup()
    for n, x, d in zip(DEMO_N, xs, dots):
        color = cfg.GOLD if n % 2 == 0 else cfg.PHASE
        n_tags.add(eq(f"n = {n}", cfg.FONT["tiny"], color).move_to(axes.c2p(x, -1.25)))
    rows = VGroup(
        eq(rf"n\ \text{{even}}:\ \ n\pi + {pi_tex(alpha_pi)}", cfg.FONT["body"], cfg.GOLD),
        eq(rf"n\ \text{{odd}}:\ \ n\pi - {pi_tex(alpha_pi)}", cfg.FONT["body"], cfg.PHASE),
    ).arrange(RIGHT, buff=1.0).move_to([0, -1.5, 0])
    formula = boxed(eq(rf"x = n\pi + (-1)^n\,{pi_tex(alpha_pi)},\quad n\in\mathbb{{Z}}", cfg.FONT["section"],
                       cfg.RESULT)).move_to([0, -3.1, 0])
    scene.play(FadeOut(VGroup(hops, hop_tag, p_label, m_label)),
               *[d.animate.set_color(cfg.GOLD if n % 2 == 0 else cfg.PHASE) for n, d in zip(DEMO_N, dots)], run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(tag, shift=UP * 0.1) for tag in n_tags], lag_ratio=0.15), run_time=1.4)
    scene.play(FadeIn(rows[0], shift=UP * 0.1), run_time=0.8)
    scene.play(FadeIn(rows[1], shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 3, FadeIn(formula, scale=1.05), run_time=1.0)

    # --- 3. the three general forms ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    graph = VGroup(axes, ticks, sine, line, line_name, dots, n_tags)
    forms = VGroup(
        eq(r"\sin x = \sin\alpha \ \Rightarrow\ x = n\pi + (-1)^n\alpha", cfg.FONT["section"], cfg.SIN),
        eq(r"\cos x = \cos\alpha \ \Rightarrow\ x = 2n\pi \pm \alpha", cfg.FONT["section"], cfg.COS),
        eq(r"\tan x = \tan\alpha \ \Rightarrow\ x = n\pi + \alpha", cfg.FONT["section"], cfg.TAN),
    ).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
    fit_width(forms, 12.6)
    forms.move_to([0, 0.35, 0])
    nz = txt("n is any integer", cfg.FONT["small"], cfg.MUTED).move_to([0, -2.9, 0])
    scene.play(FadeOut(graph), FadeOut(rows), FadeOut(formula), run_time=0.8)
    for row in forms:
        scene.play(FadeIn(row, shift=RIGHT * 0.15), run_time=1.1)
    play_in(scene, t, 4, FadeIn(nz), run_time=0.7)

    # --- 4. worked example ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    problem = eq(rf"{G.a2}\cos^2 x + {G.b1}\sin x = 0", cfg.FONT["section"], cfg.WHITE).move_to([0, 2.55, 0])
    solve = txt("Solve", cfg.FONT["body"], cfg.GOLD).next_to(problem, LEFT, buff=0.4)
    scene.play(FadeOut(forms), FadeOut(nz), run_time=0.7)
    play_in(scene, t, 5, FadeIn(solve), Write(problem), run_time=1.4)

    # --- 5. the identity turns it into a quadratic --------------------------------------------------------------------------------
    beat(scene, t, 5)
    ident = eq_chip(r"\cos^2 x = 1 - \sin^2 x", cfg.COS).move_to([0, 1.35, 0])
    a, b, c = G.quadratic
    step1 = eq(rf"{G.a2}\left(1 - \sin^2 x\right) + {G.b1}\sin x = 0", cfg.FONT["body"]).move_to([0, 0.25, 0])
    step2 = eq(poly_tex(a, b, c), cfg.FONT["section"], cfg.SIN).move_to([0, -0.8, 0])
    scene.play(FadeIn(ident, scale=1.05), run_time=0.9)
    scene.play(FadeIn(step1, shift=DOWN * 0.1), run_time=1.0)
    play_in(scene, t, 6, FadeIn(step2, shift=DOWN * 0.1), run_time=1.0)

    # --- 6. factor; two branches -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    good, bad = G.valid_root, G.rejected_root
    factored = eq(factor_tex(good) + factor_tex(bad) + " = 0", cfg.FONT["section"], cfg.SIN).move_to([0, 1.3, 0])
    branch_good = eq_chip(rf"\sin x = {sfrac(Fraction(good).limit_denominator(12))}", cfg.SIN).move_to([-3.0, -0.2, 0])
    branch_bad = eq_chip(rf"\sin x = {fx(bad)}", cfg.SIN).move_to([3.0, -0.2, 0])
    scene.play(FadeOut(VGroup(ident, step1, step2)), run_time=0.5)
    scene.play(FadeIn(factored, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 7, LaggedStart(FadeIn(branch_good, shift=DOWN * 0.1), FadeIn(branch_bad, shift=DOWN * 0.1),
                                     lag_ratio=0.4), run_time=1.2)

    # --- 7. reject sin x = 2 ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    bar_x, unit = 5.7, 0.62
    base_y = -2.65
    track = Line([bar_x, base_y - 1.2 * unit, 0], [bar_x, base_y + 2.4 * unit, 0], stroke_color=cfg.MUTED, stroke_width=3)
    allowed = Line([bar_x, base_y - unit, 0], [bar_x, base_y + unit, 0], stroke_color=cfg.SIN, stroke_width=14,
                   stroke_opacity=0.7)
    marks = VGroup(*[eq(sfrac(Fraction(v)), cfg.FONT["tiny"], cfg.SIN).next_to([bar_x, base_y + v * unit, 0], LEFT,
                                                                                buff=0.2) for v in (-1, 1)])
    out_dot = glow_dot([bar_x, base_y + bad * unit, 0], cfg.RED, 0.12)
    out_tag = eq(fx(bad), cfg.FONT["small"], cfg.RED).next_to(out_dot, RIGHT, buff=0.25)
    range_txt = txt("range of sine", cfg.FONT["small"], cfg.SIN).next_to(allowed, LEFT, buff=0.8)
    cut = cross_mark(0.3).move_to(branch_bad.get_right() + RIGHT * 0.45)
    scene.play(branch_bad.animate.move_to([2.6, -0.2, 0]), Create(track), Create(allowed), FadeIn(marks),
               FadeIn(range_txt), run_time=1.0)
    scene.play(FadeIn(out_dot, scale=1.5), FadeIn(out_tag), run_time=0.8)
    scene.play(Create(strike(branch_bad)), FadeIn(cut), branch_bad.animate.set_opacity(0.45), run_time=0.9)
    play_in(scene, t, 8, Indicate(branch_good, color=cfg.WHITE), run_time=1.0)

    # --- 8. the answer --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    gfrac = Fraction(good).limit_denominator(12)
    alpha_step = eq(rf"\sin x = {sfrac(gfrac)} = \sin\!\left({pi_tex(G.alpha_pi)}\right)", cfg.FONT["section"],
                    cfg.SIN).move_to([0, -0.4, 0])
    answer = boxed(eq(rf"x = n\pi + (-1)^n\left({pi_tex(G.alpha_pi)}\right)", cfg.FONT["section"], cfg.RESULT))
    answer.move_to([0, -2.1, 0])
    others = [m for m in scene.mobjects if m not in (problem, solve, factored, branch_good)
              and not getattr(m, "_is_project_background", False) and m is not head]
    scene.play(*[FadeOut(m) for m in others], FadeOut(branch_good), run_time=0.5)
    scene.play(FadeIn(alpha_step, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 9, FadeIn(answer, scale=1.05), run_time=1.0)

    # --- 9. check on the graph; the textbook form -------------------------------------------------------------------------------
    beat(scene, t, 9)
    axes2 = make_axes(at=(0, 0.9, 0))
    ticks2 = tick_marks(axes2)
    sine2 = curve_on(axes2, np.sin, X_LO, X_HI, cfg.SIN, 5, samples=260)
    lv = G.valid_root
    line2 = DashedLine(axes2.c2p(X_LO, lv), axes2.c2p(X_HI, lv), stroke_color=cfg.GOLD, stroke_width=4, dash_length=0.14)
    sols = check_solutions()
    sol_dots = VGroup(*[glow_dot(axes2.c2p(x, lv), cfg.WHITE, 0.08).set_opacity(0.6) for x in sols])
    textbook = 1 - G.alpha_pi
    key_x = (G.alpha_pi * PI, textbook * PI)
    key = VGroup(*[glow_dot(axes2.c2p(float(x), lv), cfg.GOLD, 0.12) for x in key_x])
    key_labels = VGroup(
        eq(pi_tex(G.alpha_pi), cfg.FONT["small"], cfg.GOLD).next_to(axes2.c2p(float(key_x[0]), lv), DOWN, buff=0.55),
        eq(pi_tex(textbook), cfg.FONT["small"], cfg.GOLD).next_to(axes2.c2p(float(key_x[1]), lv), DOWN, buff=0.55),
    )
    same = eq(rf"= n\pi + (-1)^n\,{pi_tex(textbook)}", cfg.FONT["body"], cfg.PHASE)
    same_note = txt("same set, different start", cfg.FONT["small"], cfg.PHASE)
    scene.play(FadeOut(VGroup(problem, solve, factored, alpha_step)), answer.animate.move_to([-2.6, -2.75, 0]),
               run_time=0.9)
    scene.play(Create(axes2), FadeIn(ticks2), Create(sine2), Create(line2), run_time=1.6)
    scene.play(LaggedStart(*[FadeIn(d) for d in sol_dots], lag_ratio=0.1), run_time=1.0)
    scene.play(FadeIn(key, scale=1.5), FadeIn(key_labels), run_time=1.0)
    VGroup(same, same_note).arrange(DOWN, buff=0.2).next_to(answer, RIGHT, buff=0.6)
    scene.play(FadeIn(same, shift=LEFT * 0.1), FadeIn(same_note), run_time=1.0)
    finish(scene, t, fill=lambda s: [key.animate(rate_func=there_and_back).scale(1.3)])
