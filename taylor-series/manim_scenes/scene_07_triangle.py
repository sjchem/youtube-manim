"""Scene 07 — The one half is a triangle. A velocity–time graph (t in s, v in
m/s): "distance = area under the graph". A gold line at v = 4 m/s and a
gold area sweeping to t = 3 s fill a rectangle: 4 × 3 = 12 m
(``taylor_models.AREA``). The rectangle leaves; from rest, a gold line climbs
with slope a = 2 m/s² (orange tag) to 6 m/s at 3 s. "What shape?" and a
countdown. An orange area sweeps under the line: a triangle, exactly half
of the dashed 3 × 6 rectangle around it, 9 m. Two short lines confirm it,
½ × 3 × 6 = 9 m and ½at² = 9 m, and a rose chip names it: ½ = a triangle.
"""

from manim_scenes.lesson_flow import *

A = pm.AREA
GRAPH = dict(origin=[-5.6, -2.55, 0], x_unit=1.75, x_range=(0, 3.6), y_unit=0.72, y_range=(0, 7.2))
PANEL_X = 4.2


class Scene07Triangle(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_graph() -> Graph:
    return Graph(**GRAPH, x_label=r"t\,(\mathrm{s})", y_label=r"v\,(\mathrm{m/s})", x_ticks=(1, 2, 3),
                 y_ticks=(2, 4, 6), grid=True)


def area_under(g: Graph, v: Callable[[float], float], upto: float, color: str, opacity: float = 0.35) -> Polygon:
    xs = np.linspace(0, max(upto, 1e-3), 40)
    pts = [g.p(0, 0), *[g.p(x, v(x)) for x in xs], g.p(xs[-1], 0)]
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "The one half is a triangle")
    g = make_graph()

    # --- 0. distance is area -----------------------------------------------------------------------------------------------------
    scene.play(FadeIn(g.group), run_time=1.0)
    panel = words_panel("distance =\narea under the graph", cfg.WHITE, at=(PANEL_X, 0.8, 0))
    play_in(scene, t, 1, FadeIn(panel, shift=UP * 0.1), run_time=0.8)

    # --- 1. constant velocity: a rectangle -------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    flat = g.curve(lambda x: A.v0 + 0 * x, 0, 3.5, cfg.LAYER[1], 6)
    sweep = ValueTracker(0.0)
    rect = live(VMobject(), lambda: area_under(g, lambda x: A.v0, sweep.get_value(), cfg.LAYER[1]))
    scene.play(Create(flat), run_time=1.0)
    scene.add(rect)
    panel = replace_panel(scene, panel, math_panel(rf"{fx(A.v0)}\times{fx(A.t)} = {fx(A.rectangle)}\ \mathrm{{m}}",
                                                    cfg.LAYER[1], size=cfg.FONT["section"], at=(PANEL_X, 0.8, 0)))
    scene.play(sweep.animate.set_value(A.t), run_time=2.4, rate_func=linear)
    rect.clear_updaters()
    inside = txt(f"{fx(A.rectangle)} m", cfg.FONT["section"], cfg.WHITE).move_to(g.p(A.t / 2, A.v0 / 2))
    play_in(scene, t, 2, FadeIn(inside, scale=1.1), run_time=0.8)

    # --- 2. from rest, steady acceleration -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(flat, rect, inside, panel)), run_time=0.6)
    climb = ValueTracker(0.0)
    line = g.live_curve(lambda: (lambda x: A.accel * x, 0, max(climb.get_value(), 1e-3)), cfg.LAYER[1], 6)
    scene.add(line)
    scene.play(climb.animate.set_value(A.t), run_time=3.0, rate_func=linear)
    line.clear_updaters()
    slope = eq(rf"a = {fx(A.accel)}\ \mathrm{{m/s^2}}", cfg.FONT["body"], cfg.LAYER[2]).move_to([PANEL_X, 1.6, 0])
    top = eq(rf"{fx(A.v_end)}\ \mathrm{{m/s}}", cfg.FONT["body"], cfg.LAYER[1]).next_to(g.p(A.t, A.v_end), RIGHT, buff=0.3)
    scene.play(FadeIn(slope), run_time=0.7)
    play_in(scene, t, 3, FadeIn(top), Flash(g.p(A.t, A.v_end), color=cfg.LAYER[1]), run_time=0.8)

    # --- 3. predict the shape ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    ask = words_panel("What shape\nis the area?", cfg.ANCHOR, at=(PANEL_X, 0.1, 0))
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [PANEL_X, -2.0, 0], 3)

    # --- 4. a triangle: half the rectangle ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(ask, slope)), run_time=0.4)
    sweep = ValueTracker(0.0)
    tri = live(VMobject(), lambda: area_under(g, lambda x: A.accel * x, sweep.get_value(), cfg.LAYER[2], 0.45))
    scene.add(tri)
    scene.play(sweep.animate.set_value(A.t), run_time=2.2, rate_func=linear)
    tri.clear_updaters()
    frame = DashedVMobject(Polygon(g.p(0, 0), g.p(A.t, 0), g.p(A.t, A.v_end), g.p(0, A.v_end), stroke_color=cfg.MUTED,
                                   stroke_width=3), num_dashes=40)
    nine = txt(f"{fx(A.triangle)} m", cfg.FONT["section"], cfg.WHITE).move_to(g.p(A.t * 0.68, A.v_end * 0.24))
    scene.play(Create(frame), FadeIn(nine, scale=1.1), run_time=1.0)
    lines = VGroup(eq(rf"\tfrac12\times{fx(A.t)}\times{fx(A.v_end)} = {fx(A.triangle)}\ \mathrm{{m}}", cfg.FONT["body"], cfg.LAYER[2]),
                   eq(rf"\tfrac12\,a\,t^2 = {fx(A.formula)}\ \mathrm{{m}}", cfg.FONT["body"], cfg.LAYER[2]))
    lines.arrange(DOWN, buff=0.45).move_to([PANEL_X, 1.0, 0])
    scene.play(FadeIn(lines[0], shift=UP * 0.1), run_time=0.8)
    scene.wait(1.6)
    scene.play(FadeIn(lines[1], shift=UP * 0.1), run_time=0.8)
    name = chip("½ = a triangle", cfg.FACT, cfg.FONT["section"]).move_to([PANEL_X, -1.5, 0])
    scene.play(FadeIn(name, scale=1.05), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(name, color=cfg.FACT, scale_factor=1.05)])
