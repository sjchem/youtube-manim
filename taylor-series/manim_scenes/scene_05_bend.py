"""Scene 05 — Where one half comes from. The eˣ graph returns with its gold
tangent 1 + x, the knob row and the polynomial; "How much x²?" and a
countdown. On its own screen, x² is differentiated twice: the rose power
falls down to become the coefficient, x² → 2x → 2 (``FALL.square_bend``),
so x² bends at 2 and we need only half of it. Back on the graph, dial c₂
turns to ½ and an orange parabola 1 + x + c₂x² bends out of the tangent onto
the curve; the boxed name 1 + x + x²/2. On a fresh screen x³ cascades:
x³ → 3x² → 3·2x → 3·2·1 = 6, each falling power rose, so c₃ = ⅙. Finally
three rose factorial chips: 3! = 6, 4! = 24, 5! = 120.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.scene_04_knobs import GRAPH, make_graph, poly_line

X, F = pm.EXP, pm.FALL
PANEL_X = 3.9


class Scene05Bend(Scene):
    def construct(self) -> None:
        play_scene(self)


def falling(scene: Scene, lines: list[tuple[list[str], int, int]], at, size=None) -> MathTex:
    """Differentiate step by step: in each step the rose power ``exp`` of the old line flies to ``coef`` of the next."""
    size = size or cfg.FONT["hero"]

    def build(parts):
        m = eq(parts, size)
        for k, p in enumerate(parts):
            if p.strip("{}^").isdigit():
                m[k].set_color(cfg.FACT)
        return m.move_to(at)

    old = build(lines[0][0])
    scene.play(FadeIn(old, scale=1.05), run_time=0.7)
    for parts, coef, exp in lines[1:]:
        new = build(parts)
        rest_old = VGroup(*[m for k, m in enumerate(old) if k != exp])
        rest_new = VGroup(*[m for k, m in enumerate(new) if k != coef])
        morph = [ReplacementTransform(old[exp], new[coef], path_arc=-PI / 3)]
        morph.append(ReplacementTransform(rest_old, rest_new) if len(rest_new) else FadeOut(rest_old))
        scene.play(*morph, run_time=1.2)
        scene.remove(*old)
        scene.add(new)
        old = new
        scene.wait(0.5)
    return old


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "Where one half comes from")
    g = make_graph()
    curve = g.curve(np.exp, *GRAPH["x_range"], cfg.TRUE, 6)
    tangent = g.curve(lambda x: 1 + x, *GRAPH["x_range"], cfg.LAYER[1], 5)
    anchor = g.dot(0, 1, cfg.ANCHOR, 0.1)
    line = poly_line().move_to([PANEL_X, 2.15, 0])
    knobs = knob_row([r"c_0", r"c_1", r"c_2", r"c_3"], cfg.LAYER, at=[PANEL_X, -1.85, 0])
    knobs[0].set_to(X.coeffs[0])
    knobs[1].set_to(X.coeffs[1])

    # --- 0. how much x²? ----------------------------------------------------------------------------------------------------
    scene.play(FadeIn(g.group), FadeIn(curve), FadeIn(tangent), FadeIn(anchor), FadeIn(line), FadeIn(knobs), run_time=1.0)
    ask = words_panel("How much x² ?", cfg.LAYER[2], at=(PANEL_X, 0.35, 0))
    scene.play(FadeIn(ask, shift=UP * 0.1), Indicate(line[5:7], color=cfg.LAYER[2]), run_time=0.9)
    scene.wait(4.0)
    countdown(scene, [PANEL_X - 2.4, 0.35, 0], 3)

    # --- 1. x² bends at two -------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.6)
    d = chip("differentiate", cfg.MUTED, cfg.FONT["small"]).move_to([0, 2.2, 0])
    scene.play(FadeIn(d), run_time=0.4)
    falling(scene, [([r"x", r"^{2}"], 0, 0), ([r"2", r"x"], 0, 1), ([r"2"], 0, 0)], [0, 0.4, 0])
    note = txt("bends at 2: twice what we need", cfg.FONT["body"], cfg.LAYER[2]).move_to([0, -1.7, 0])
    play_in(scene, t, 2, FadeIn(note, shift=UP * 0.1), run_time=0.8)

    # --- 2. so take one half of it -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    c2 = ValueTracker(0.0)
    bend = g.live_curve(lambda: (lambda x: 1 + x + c2.get_value() * x ** 2, *GRAPH["x_range"]), cfg.LAYER[2], 6)
    scene.play(FadeIn(g.group), FadeIn(curve), FadeIn(tangent.set_stroke(opacity=0.35)), FadeIn(anchor), FadeIn(line),
               FadeIn(knobs), run_time=0.8)
    scene.add(bend)
    scene.play(c2.animate.set_value(X.coeffs[2]), knobs[2].turn_to(X.coeffs[2]), run_time=2.6)
    bend.clear_updaters()
    name = boxed(eq(r"1 + x + \frac{x^2}{2}", cfg.FONT["section"], cfg.LAYER[2])).move_to([PANEL_X, 0.3, 0])
    play_in(scene, t, 3, FadeIn(name, scale=1.05), run_time=0.9)

    # --- 3. x³: three, two, one ------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    d = chip("differentiate three times", cfg.MUTED, cfg.FONT["small"]).move_to([0, 2.2, 0])
    scene.play(FadeIn(d), run_time=0.4)
    falling(scene, [([r"x", r"^{3}"], 0, 0), ([r"3", r"x", r"^{2}"], 0, 1), ([r"3", r"\cdot", r"2", r"x"], 2, 2),
                    ([r"3", r"\cdot", r"2", r"\cdot", r"1", r"=", r"6"], 4, 3)], [0, 0.4, 0])
    c3 = math_panel(r"c_3 = \frac{1}{6}", cfg.LAYER[3], size=cfg.FONT["section"], at=(0, -1.8, 0))
    play_in(scene, t, 4, FadeIn(c3, shift=UP * 0.1), run_time=0.8)

    # --- 4. factorials -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    chips = VGroup(*[eq_chip(rf"{n}! = {pm.FACTORIALS[n]}", cfg.FACT, cfg.FONT["section"]) for n in (3, 4, 5)])
    chips.arrange(RIGHT, buff=0.5).move_to([0, 0.7, 0])
    fit_width(chips, 13.4)
    rule = eq(r"n! = n\cdot(n-1)\cdots 2\cdot 1", cfg.FONT["body"], cfg.MUTED).move_to([0, -1.3, 0])
    for c in chips:
        scene.play(FadeIn(c, shift=UP * 0.12), run_time=0.7)
        scene.wait(0.5)
    scene.play(FadeIn(rule), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(chips[-1], color=cfg.FACT, scale_factor=1.05)])
