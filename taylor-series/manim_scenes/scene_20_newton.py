"""Scene 20 — Newton jumps into the bowl. A blue curved loss
(``NEWTON.loss``, illustrative) with a gold ball at w₀. The second-order
Taylor model at the ball — an orange parabola touching the curve with the
same height, slope and bend (``NEWTON.model``) — appears, and the ball jumps
along an arc to the bottom of that bowl. The rule is named and boxed:
fit a local bowl, try its bottom (Newton's method). On an exact bowl (``NEWTON.bowl``) the
model is the loss itself: one jump lands on the minimum (``NEWTON.bowl_jump``).
Back on the curved loss the ball makes ``NEWTON.jumps`` jumps
(``NEWTON.path``), a fresh orange bowl each time, a counter ticking, closing
in on the minimum. Then why not always: a billion parameters make a table
of 10⁹ × 10⁹ = 10¹⁸ bends (``HESSIAN``) — a grid of cells far too fine to
draw — so big networks use clever first-order methods such as AdamW. Last,
three chips link the spaceship and the AI: learn the present → build a
local model → take the next step.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.scene_19_gradient import network as network_icon

N, Hs = pm.NEWTON, pm.HESSIAN
GRAPH = dict(origin=[-6.4, -2.9, 0], x_unit=2.0, x_range=(0.3, 4.35), y_unit=1.15, y_range=(-0.1, 4.9))
PX = 5.0
HALF = 1.5                    # half-width of each drawn bowl


class Scene20Newton(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_graph() -> Graph:
    return Graph(**GRAPH, x_label="w", y_label="L", grid=False)


def bowl_at(g: Graph, w: float) -> VGroup:
    return g.curve(lambda x: N.model(w, x), w - HALF, w + HALF, cfg.LAYER[2], 5, samples=160)


def jump(scene: Scene, g: Graph, ball: Mobject, w: float, w_next: float, run_time: float = 1.0) -> None:
    """Jump to the bottom of the bowl, then settle onto the real loss there."""
    bottom = g.p(w_next, float(N.model(w, w_next)))
    scene.play(ball.animate(path_arc=-PI / 2.5).move_to(bottom), run_time=run_time)
    real = g.p(w_next, float(N.loss(w_next)))
    if np.linalg.norm(real - bottom) > 0.02:
        scene.play(ball.animate.move_to(real), run_time=0.4)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "20", "Newton jumps into the bowl")
    g = make_graph()
    loss = g.curve(N.loss, *GRAPH["x_range"], cfg.LOSS, 6, samples=300)
    note = txt("illustrative loss", cfg.FONT["tiny"], cfg.MUTED).move_to(g.p(3.9, 0.5))
    ball = glow_dot(g.p(N.w0, float(N.loss(N.w0))), cfg.GOLD, 0.15)

    # --- 0. the bend: a bowl, and a jump ----------------------------------------------------------------------------------------
    scene.play(FadeIn(g.group), Create(loss), FadeIn(note), run_time=1.4)
    scene.play(FadeIn(ball, scale=1.4), run_time=0.6)
    model = bowl_at(g, N.w0)
    words = VGroup(txt("second order:", cfg.FONT["body"], cfg.WHITE), txt("a bowl", cfg.FONT["body"], cfg.LAYER[2]))
    words.arrange(DOWN, buff=0.2).move_to([PX, 1.8, 0])
    scene.play(Create(model), FadeIn(words, shift=UP * 0.1), run_time=1.4)
    scene.wait(1.4)
    jump(scene, g, ball, N.w0, N.path[1], run_time=1.2)
    play_in(scene, t, 1, Wait(), run_time=0.5)

    # --- 1. Newton's method; one jump on an exact bowl -----------------------------------------------------------------------------------
    beat(scene, t, 1)
    rule = VGroup(txt("fit a local bowl", cfg.FONT["body"], cfg.LAYER[2]),
                  txt("try its bottom", cfg.FONT["body"], cfg.RESULT)).arrange(DOWN, buff=0.25)
    fit_width(rule, 4.8)
    rule_box = boxed(rule).move_to([PX, 2.0, 0])
    name = txt("Newton's method", cfg.FONT["body"], cfg.RESULT).next_to(rule_box, DOWN, buff=0.3)
    scene.play(fade_through(words, rule_box), run_time=1.0)
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.6)
    exact = g.curve(N.bowl, *GRAPH["x_range"], cfg.TRUE, 6, samples=200)
    exact_tag = txt("exact bowl", cfg.FONT["body"], cfg.TRUE).move_to(g.p(1.2, 4.0))
    scene.play(FadeOut(model), FadeOut(loss), Create(exact), FadeIn(exact_tag),
               ball.animate.move_to(g.p(N.w0, float(N.bowl(N.w0)))), run_time=1.2)
    scene.play(ball.animate(path_arc=-PI / 2.5).move_to(g.p(N.bowl_jump, float(N.bowl(N.bowl_jump)))), run_time=1.2)
    one = VGroup(txt("one jump", cfg.FONT["body"], cfg.APPROX), check_mark(0.34)).arrange(RIGHT, buff=0.2)
    one.move_to([PX, -0.6, 0])
    play_in(scene, t, 2, FadeIn(one, shift=UP * 0.1), run_time=0.7)

    # --- 2. a curved loss: a few jumps --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    loss = g.curve(N.loss, *GRAPH["x_range"], cfg.LOSS, 6, samples=300)
    scene.play(FadeOut(VGroup(exact, exact_tag, one)), Create(loss), ball.animate.move_to(g.p(N.w0, float(N.loss(N.w0)))),
               run_time=1.0)
    counter, model = None, None
    for k, (w, w_next) in enumerate(zip(N.path, N.path[1:]), start=1):
        new_model = bowl_at(g, w)
        new_counter = txt(f"jump {k}", cfg.FONT["body"], cfg.LAYER[2]).move_to([PX, -0.6, 0])
        anims = [Create(new_model)]
        anims += [FadeOut(model), fade_through(counter, new_counter)] if model else [FadeIn(new_counter)]
        scene.play(*anims, run_time=0.6)
        jump(scene, g, ball, w, w_next, run_time=0.8)
        model, counter = new_model, new_counter
    minimum = DashedLine(g.p(N.m, 0), g.p(N.m, float(N.loss(N.m))), dash_length=0.1, stroke_color=cfg.APPROX, stroke_width=4)
    play_in(scene, t, 3, Create(minimum), FadeOut(model), run_time=0.7)

    # --- 3. why not always: 10^18 bends ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    exp_params = Hs.params_exponent
    cells = VGroup(*[Square(0.16, stroke_color=cfg.LAYER[2], stroke_width=0.8, stroke_opacity=0.5) for _ in range(24 * 24)])
    cells.arrange_in_grid(rows=24, cols=24, buff=0.02).move_to([-3.4, -0.3, 0])
    decorative(cells)
    params = txt("a billion parameters", cfg.FONT["body"], cfg.LOSS).move_to([-3.4, 2.9, 0])
    scene.play(FadeIn(params, shift=UP * 0.1), run_time=0.7)
    scene.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.002), run_time=2.0)
    table = eq([rf"10^{{{exp_params}}} \times 10^{{{exp_params}}}", r"=", rf"10^{{{Hs.exponent}}}"], cfg.FONT["hero"],
               cfg.LAYER[2]).move_to([3.4, 1.9, 0])
    table[2].set_color(cfg.MISS)
    bends = txt("bends to store", cfg.FONT["body"], cfg.WHITE).next_to(table, DOWN, buff=0.4)
    scene.play(FadeIn(table[0]), run_time=0.8)
    scene.play(FadeIn(table[1:], scale=1.1), FadeIn(bends), run_time=0.9)
    scene.wait(0.8)
    too_many = txt("far too many", cfg.FONT["section"], cfg.MISS).next_to(bends, DOWN, buff=0.5)
    scene.play(FadeIn(too_many, shift=UP * 0.1), Indicate(cells, color=cfg.MISS, scale_factor=1.02), run_time=1.0)
    scene.wait(2.4)
    adam = VGroup(txt("big networks:", cfg.FONT["body"], cfg.WHITE), txt("clever first-order methods", cfg.FONT["body"], cfg.LOSS),
                  txt("(such as AdamW)", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.2).move_to([3.4, -2.2, 0])
    play_in(scene, t, 4, FadeIn(adam, shift=UP * 0.1), run_time=0.9)

    # --- 4. the same idea as the spaceship -------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    steps = VGroup(*[chip(w, c, cfg.FONT["body"]) for w, c in (("learn the present", cfg.ANCHOR),
                                                                ("build a local model", cfg.LAYER[2]),
                                                                ("take the next step", cfg.GOLD))]).arrange(DOWN, buff=0.8)
    steps.scale(1.25).move_to([1.6, -0.2, 0])
    links = VGroup(*[Arrow(a.get_bottom(), b.get_top(), buff=0.1, color=cfg.MUTED, stroke_width=5) for a, b in zip(steps, steps[1:])])
    craft = ship(cfg.WHITE, 1.5).rotate(PI / 4).move_to([-4.4, 1.3, 0])
    net = network_icon().scale(1.3).move_to([-4.4, -1.6, 0])
    both = VGroup(craft, net)
    scene.play(FadeIn(both), run_time=0.8)
    for k, s in enumerate(steps):
        scene.play(FadeIn(s, shift=UP * 0.1), *([GrowArrow(links[k - 1])] if k else []), run_time=0.6)
        scene.wait(0.3)
    finish(scene, t, fill=lambda s: [Rotate(craft, PI / 8, rate_func=there_and_back)])
