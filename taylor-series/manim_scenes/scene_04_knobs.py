"""Scene 04 — Copy a curve with knobs. The white curve y = eˣ on a graph, with
the cyan anchor point (0, 1). On the right, the polynomial
c₀ + c₁x + c₂x² + c₃x³ + ⋯ with each knob in its layer colour, and a row of
four dials. Dial c₀ turns and a teal horizontal line rises from the axis to
height 1 (= e⁰, ``taylor_models.EXP.coeffs[0]``): right height, wrong
direction (a red tag). Dial c₁ turns and a gold line tilts about the anchor
from slope 0 to slope 1 until it is the tangent line 1 + x, touching the
curve and pointing the same way.
"""

from manim_scenes.lesson_flow import *

X = pm.EXP
GRAPH = dict(origin=[-3.3, -2.35, 0], x_unit=1.55, y_unit=0.92, x_range=(-2.4, 1.85), y_range=(-0.3, 5.6))
PANEL_X = 3.9


class Scene04Knobs(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_graph() -> Graph:
    return Graph(**GRAPH, x_ticks=(-2, -1, 1), y_ticks=(1, 2, 4))


def poly_line() -> MathTex:
    line = eq([r"c_0", r"+", r"c_1", r"x", r"+", r"c_2", r"x^2", r"+", r"c_3", r"x^3", r"+\cdots"], cfg.FONT["section"])
    paint(line, {0: cfg.LAYER[0], 2: cfg.LAYER[1], 5: cfg.LAYER[2], 8: cfg.LAYER[3]})
    return fit_width(line, 7.0)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "Copy a curve with knobs")
    g = make_graph()
    curve = g.curve(np.exp, *GRAPH["x_range"], cfg.TRUE, 6)
    name = eq(r"y = e^x", cfg.FONT["body"], cfg.TRUE).move_to(g.p(-1.3, 3.9))
    anchor = g.dot(0, X.coeffs[0], cfg.ANCHOR, 0.1)

    # --- 0. the curve to copy ----------------------------------------------------------------------------------------------
    scene.play(FadeIn(g.group), run_time=0.8)
    scene.play(Create(curve), FadeIn(name), run_time=1.8)
    scene.play(FadeIn(anchor, scale=1.4), run_time=0.6)
    panel = words_panel("Copy it near zero\nusing only powers of x", cfg.WHITE, at=(PANEL_X, 0.6, 0))
    play_in(scene, t, 1, FadeIn(panel, shift=UP * 0.1), run_time=0.8)

    # --- 1. a polynomial is a machine with knobs ---------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(panel), run_time=0.4)
    line = poly_line().move_to([PANEL_X, 2.15, 0])
    knobs = knob_row([r"c_0", r"c_1", r"c_2", r"c_3"], cfg.LAYER, at=[PANEL_X, -1.85, 0])
    scene.play(Write(line), run_time=1.4)
    play_in(scene, t, 2, LaggedStart(*[FadeIn(k, shift=UP * 0.12) for k in knobs], lag_ratio=0.25), run_time=1.6)

    # --- 2. knob one: the height --------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    c0 = ValueTracker(0.0)
    flat = g.live_curve(lambda: (lambda x: c0.get_value() + 0 * x, -2.4, 1.85), cfg.LAYER[0], 5)
    explain = math_panel(r"c_0 = f(0) = e^0 = 1", cfg.LAYER[0], size=cfg.FONT["body"], at=(PANEL_X, 0.35, 0))
    scene.add(flat)
    scene.play(FadeIn(explain, shift=UP * 0.1), Indicate(line[0], color=cfg.LAYER[0]), run_time=0.9)
    scene.play(c0.animate.set_value(X.coeffs[0]), knobs[0].turn_to(X.coeffs[0]), run_time=2.4)
    flat.clear_updaters()
    play_in(scene, t, 3, Flash(anchor, color=cfg.LAYER[0]), run_time=0.8)

    # --- 3. right height, wrong direction -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    wrong = words_panel("right height,\nwrong direction", cfg.MISS, size=cfg.FONT["body"], at=(PANEL_X, 0.35, 0))
    explain = replace_panel(scene, explain, wrong)
    play_in(scene, t, 4, Wiggle(flat, scale_value=1.02), run_time=1.2)

    # --- 4. knob two: the slope -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    c1 = ValueTracker(0.0)
    tilt = g.live_curve(lambda: (lambda x: X.coeffs[0] + c1.get_value() * x, -2.4, 1.85), cfg.LAYER[1], 6)
    explain = replace_panel(scene, explain, math_panel(r"c_1 = f'(0) = 1", cfg.LAYER[1], size=cfg.FONT["body"],
                                                       at=(PANEL_X, 0.35, 0)))
    scene.add(tilt)
    scene.play(flat.animate.set_stroke(opacity=0.25), Indicate(line[2], color=cfg.LAYER[1]), run_time=0.6)
    scene.play(c1.animate.set_value(X.coeffs[1]), knobs[1].turn_to(X.coeffs[1]), run_time=2.6)
    tilt.clear_updaters()
    tangent = txt("tangent line", cfg.FONT["label"], cfg.LAYER[1]).move_to(g.p(-1.3, 2.4))
    formula = eq(r"1 + x", cfg.FONT["body"], cfg.LAYER[1]).move_to(g.p(1.25, 1.35))
    scene.play(FadeIn(tangent), FadeIn(formula), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(anchor, color=cfg.ANCHOR, scale_factor=1.3)])
