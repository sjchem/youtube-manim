"""Scene 06 — The recipe and the number e. On its own screen the rule arrives
in plain language first, with a smaller cₙ = f⁽ⁿ⁾(0) / n! beneath it. Then a wide
eˣ graph: the partial sums P₀ … P₆ (``EXP.partial``) appear one at a time,
each in its layer colour (green from P₄), the earlier ones dimmed, hugging
the white curve further from zero. A number line from 1 to 3 with e marked:
a green marker hops 1 → 2 → 2.5 → 2.67 as the terms +1, +½, +⅙ are added. A
countdown asks for the next term; then +1/24 → 2.708 and two smaller hops
close in on e ≈ 2.718 (boxed). A rose triangle promises the geometric answer.
"""

from manim_scenes.lesson_flow import *

X = pm.EXP
GRAPH = dict(origin=[-0.9, -2.55, 0], x_unit=1.2, x_range=(-4.6, 2.45), y_unit=0.47, y_range=(-1.4, 11.4))
LINE_AT, LINE_UNIT, LINE_FROM = np.array([-5.4, -0.6, 0.0]), 5.2, 0.9
COLORS = [*cfg.LAYER, cfg.APPROX, cfg.APPROX, cfg.APPROX]


class Scene06Recipe(Scene):
    def construct(self) -> None:
        play_scene(self)


def on_line(v: float) -> np.ndarray:
    return LINE_AT + RIGHT * (v - LINE_FROM) * LINE_UNIT


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "The recipe and the number e")

    # --- 0. the recipe, as a name ---------------------------------------------------------------------------------------------
    rule = eq([r"c_n", r"=", r"\frac{f^{(n)}(0)}{n!}"], cfg.FONT["section"])
    paint(rule, {0: cfg.APPROX})
    rule[2][-3:].set_color(cfg.FACT)
    box = boxed(rule).move_to([0, -0.5, 0])
    plain = words_panel("measure a change → divide by factorial", cfg.ANCHOR, size=cfg.FONT["section"], at=(0, 1.6, 0), width=12.5)
    scene.play(FadeIn(plain), run_time=0.8)
    forced = chip("matching forces it", cfg.MUTED, cfg.FONT["body"]).move_to([0, -2.35, 0])
    scene.play(FadeIn(box, scale=1.05), run_time=1.2)
    scene.wait(2.5)
    play_in(scene, t, 1, FadeIn(forced, shift=UP * 0.1), run_time=0.8)

    # --- 1. each term hugs further -----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.6)
    g = Graph(**GRAPH, x_ticks=(-4, -2, 2), y_ticks=(5, 10), grid=False)
    curve = g.curve(np.exp, *GRAPH["x_range"], cfg.TRUE, 7)
    scene.play(FadeIn(g.group), Create(curve), run_time=1.0)
    shown, label = [], None
    for n in range(X.max_order + 1):
        p = g.curve(lambda x, n=n: X.partial(n, x), *GRAPH["x_range"], COLORS[n], 5)
        tag = eq(rf"P_{n}", cfg.FONT["section"], COLORS[n]).move_to([5.6, 1.6, 0])
        anims = [p_.animate.set_stroke(opacity=0.18) for p_ in shown]
        anims.append(Create(p))
        anims.append(fade_through(label, tag) if label is not None else FadeIn(tag))
        scene.play(*anims, run_time=1.25)
        shown.append(p)
        label = tag
    hug = words_panel("each term hugs\nthe curve further", cfg.APPROX, size=cfg.FONT["body"], at=(5.0, -0.4, 0), width=4.4)
    play_in(scene, t, 2, FadeIn(hug), run_time=0.7)

    # --- 2. check at x = 1 -----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    axis = Line(on_line(LINE_FROM), on_line(2.95), stroke_color=cfg.MUTED, stroke_width=4)
    ticks = VGroup()
    for v in (1, 2, 3):
        if v <= 2.95:
            ticks.add(Line(on_line(v) + DOWN * 0.12, on_line(v) + UP * 0.12, stroke_color=cfg.MUTED, stroke_width=3),
                      eq(str(v), 30 / MATH_SCALE, cfg.MUTED).next_to(on_line(v), DOWN, buff=0.22))
    e_mark = VGroup(Line(on_line(X.value) + DOWN * 0.3, on_line(X.value) + UP * 0.3, stroke_color=cfg.TRUE, stroke_width=5),
                    eq("e", cfg.FONT["body"], cfg.TRUE).next_to(on_line(X.value), DOWN, buff=0.35))
    sum_at = eq(r"P_N(1)", cfg.FONT["body"], cfg.APPROX).move_to([-4.6, 2.3, 0])
    scene.play(Create(axis), FadeIn(ticks), FadeIn(e_mark), FadeIn(sum_at), run_time=0.9)
    marker = glow_dot(on_line(X.at_check(0)), cfg.APPROX, 0.12)
    value = eq(fx(X.at_check(0)), cfg.FONT["body"], cfg.APPROX).next_to(marker, UP, buff=0.35)
    scene.play(FadeIn(marker), FadeIn(value), run_time=0.5)
    term = None
    terms = [r"+\,1", r"+\,\tfrac12", r"+\,\tfrac16", r"+\,\tfrac1{24}", r"+\,\tfrac1{120}", r"+\,\tfrac1{720}"]
    decimals = [0, 0, 1, 2, 3, 3, 3]

    def hop(n: int, run_time: float = 1.0) -> None:
        nonlocal term, value
        new_term = eq(terms[n - 1], cfg.FONT["section"], COLORS[min(n, 6)]).move_to([0.6, 2.3, 0])
        new_value = eq(fx(X.at_check(n), decimals[n]), cfg.FONT["body"], cfg.APPROX)
        new_value.next_to(on_line(X.at_check(n)), UP, buff=0.47)
        scene.play(fade_through(term, new_term) if term is not None else FadeIn(new_term), run_time=0.5)
        scene.play(marker.animate.move_to(on_line(X.at_check(n))), fade_through(value, new_value),
                   run_time=run_time)
        term, value = new_term, new_value

    for n in (1, 2, 3):
        hop(n)
        scene.wait(0.8)

    # --- 3. your turn --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    ask = words_panel("next term?", cfg.ANCHOR, size=cfg.FONT["section"], at=(4.4, 2.3, 0), width=4.4)
    scene.play(FadeIn(ask, scale=1.05), run_time=0.6)
    countdown(scene, [4.4, 0.9, 0], 3)

    # --- 4. one over twenty-four, and closing in on e ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ask), run_time=0.4)
    hop(4, 1.2)
    scene.wait(1.2)
    hop(5, 0.7)
    hop(6, 0.7)
    result = boxed(eq(rf"e \approx {fx(X.value, 3)}", cfg.FONT["section"], cfg.RESULT)).move_to([3.6, -2.3, 0])
    play_in(scene, t, 5, FadeIn(result, scale=1.05), run_time=0.8)

    # --- 5. why factorials? -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    tri = Polygon([-1.3, -1.0, 0], [1.3, -1.0, 0], [1.3, 1.6, 0], stroke_color=cfg.FACT, stroke_width=5,
                  fill_color=cfg.FACT, fill_opacity=0.35).move_to([-3.0, 0.0, 0])
    why = VGroup(txt("Why factorials?", cfg.FONT["section"], cfg.WHITE),
                 txt("an answer in geometry", cfg.FONT["body"], cfg.FACT)).arrange(DOWN, buff=0.35).move_to([2.2, 0.2, 0])
    scene.play(DrawBorderThenFill(tri), FadeIn(why[0]), run_time=1.2)
    scene.play(FadeIn(why[1], shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Rotate(tri, PI / 18, rate_func=there_and_back)])
