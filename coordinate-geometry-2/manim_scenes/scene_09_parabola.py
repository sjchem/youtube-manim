"""Scene 09 — The equation of a parabola. A plane with the focus (orange) at
(p, 0) and the dashed directrix (pale) at x = −p. P slides along the green
curve and its two ways, marked with equal ticks, always match. The balance is
written once: (x − p)² + y² = (x + p)². The matching x² and p² are struck out
on both sides and y² = 4px stays in a box. Then p = 2: the point (2, 4) lights
up on y² = 8x and both of its ways read 4.
"""

from manim_scenes.conic_props import *

A = pm.PARA
CURVE = pm.Focal(1.0, 2 * A.p, A.p)          # focus (p, 0), directrix x = −p, vertex at (0, 0)
P = Plane([-4.0, -0.42, 0], 0.72, (-4.4, 4.6), (-4.5, 4.5), grid=True)
SIDE = 4.0


class Scene09ParabolaEquation(Scene):
    def construct(self) -> None:
        play_scene(self)


def on(y: float) -> tuple[float, float]:
    return (float(A.at(y)), y)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "The equation of a parabola")

    # --- 0. focus and directrix -------------------------------------------------------------------------------------------
    scene.play(FadeIn(P.group), run_time=0.8)
    focus = focus_dot(P, CURVE.focus)
    f_name = eq(r"(p,\,0)", cfg.FONT["body"], cfg.FOCUS).next_to(P.p(CURVE.focus), DR, buff=0.18)
    line = directrix_line(P, CURVE.directrix)
    d_name = eq("x = -p", cfg.FONT["body"], cfg.DIRECTRIX).next_to(P.p(CURVE.directrix, 3.3), LEFT, buff=0.2)
    cue(scene, t, 3.4)
    scene.play(FadeIn(focus), FadeIn(f_name), run_time=0.6)
    cue(scene, t, 5.8)
    play_in(scene, t, 1, FadeIn(line), FadeIn(d_name), run_time=0.7)

    # --- 1. in balance --------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    y = Knob(4.3)
    curve = P.curve(np.array([on(v) for v in np.linspace(4.5, -4.5, 120)]), cfg.PARA)
    ways = ghost(scene, lambda: two_ways(P, on(y()), CURVE, ticks=abs(y()) > 0.9))
    scene.play(Create(curve.core), FadeIn(curve[0]), run_time=1.6)
    same = eq(["PF", "=", "PM"], cfg.FONT["title"])
    paint(same, {0: cfg.FOCUS, 2: cfg.DIRECTRIX}).move_to([SIDE, 2.6, 0])
    scene.play(ways.fade_to(1.0), FadeIn(same), run_time=0.6)
    play_in(scene, t, 2, y.to(ways, -4.0, rate_func=smooth), run_time=time_left(scene, t, 2) - 0.2)

    # --- 2. written down ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    first = eq([r"(x-p)^2 + y^2", "=", r"(x+p)^2"], cfg.FONT["section"])
    paint(first, {0: cfg.FOCUS, 2: cfg.DIRECTRIX})
    fit_width(first, 6.8).move_to([SIDE, 1.2, 0])
    cue(scene, t, beat_time(scene, 2) + 1.4)
    scene.play(y.to(ways, 3.2), run_time=1.4)
    scene.play(FadeIn(first[0]), run_time=0.7)
    cue(scene, t, beat_time(scene, 2) + 9.4)
    play_in(scene, t, 3, FadeIn(first[1:]), run_time=0.7)

    # --- 3. cancel -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    second = VGroup(eq(["x^2", "- 2px", "+", "p^2", "+ y^2"], cfg.FONT["section"], cfg.FOCUS),
                    eq(["=", "x^2", "+ 2px", "+", "p^2"], cfg.FONT["section"], cfg.DIRECTRIX)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([SIDE, -0.25, 0])
    scene.play(FadeIn(second), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 2.6)
    crosses = [cancel(second[k][i]) for k, i in ((0, 0), (1, 1), (0, 3), (1, 4))]
    scene.play(Create(crosses[0]), Create(crosses[1]), run_time=0.5)
    scene.play(Create(crosses[2]), Create(crosses[3]), run_time=0.5)
    result = boxed(eq("y^2 = 4px", cfg.FONT["title"], cfg.PARA), buff=0.3).move_to([SIDE, -2.3, 0])
    cue(scene, t, beat_time(scene, 3) + 5.6)
    scene.play(FadeIn(result, scale=1.06), run_time=0.7)
    play_in(scene, t, 4, y.to(ways, -3.2, rate_func=there_and_back), run_time=3.0)

    # --- 4. p equals two ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(first, second, *crosses, same)), run_time=0.3)
    scene.play(result.animate.move_to([SIDE, 2.5, 0]), run_time=0.5)
    given = eq(f"p = {A.p}", cfg.FONT["section"], cfg.FOCUS).move_to([SIDE, 1.2, 0])
    made = eq(f"y^2 = {A.four_p}x", cfg.FONT["title"], cfg.PARA).move_to([SIDE, 0.2, 0])
    scene.play(FadeIn(given), run_time=0.4)
    scene.play(FadeIn(made), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 4.0)
    scene.play(y.to(ways, A.y), run_time=1.2)
    here = P.tag((A.x, A.y), point_tex((A.x, A.y)), RIGHT, size=cfg.FONT["body"], buff=0.3)
    scene.play(FadeIn(here), run_time=0.4)
    x0 = SIDE - 2.2
    rows = [(A.to_focus, -1.35, cfg.FOCUS, "PF"), (A.to_directrix, -2.45, cfg.DIRECTRIX, "PM")]
    for (value, y0, color, name), when in zip(rows, (10.4, 12.4)):
        cue(scene, t, beat_time(scene, 4) + when)
        bar = length_bars([(value, y0, color)], x0, 0.8)
        scene.play(FadeIn(bar), FadeIn(eq(name, cfg.FONT["body"], color).move_to([x0 - 0.65, y0, 0])),
                   FadeIn(eq(number_tex(value), cfg.FONT["section"], color).next_to(bar, RIGHT, buff=0.3)), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(here, color=cfg.WHITE, scale_factor=1.12)])
