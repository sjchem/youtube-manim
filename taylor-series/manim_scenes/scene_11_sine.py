"""Scene 11 — A polynomial learns to wave. A dial with four stations, sin x
(top), cos x (right), −sin x (bottom), −cos x (left): a gold pointer turns a
quarter clockwise with each "d/dx", four times, back to sin. The values at 0
appear beside the stations — 0, 1, 0, −1 (``SINE.cycle_at_zero``) — and the
series follows on one line: sin x = x − x³/3! + x⁵/5! − x⁷/7! + ⋯, factorials
rose. A wide white sine wave; "Can a polynomial follow a wave forever?" and
a countdown. The partial sums of degree 1, 3, … 17 (``SINE.partial``)
appear one at a time in green, each wrapping one more hump before it
shoots off (drawn only where it stays on screen). A chip: converges for
every real x (radians), and so do cos x and eˣ. Finally the orbit returns:
a ship runs round it while its prediction of order ``SINE.orbit_order`` (``ORBIT.predict``)
traces the same circle; its shadow across (cyan) is the cosine series, its
shadow up (gold) the sine series.
"""

from manim_scenes.lesson_flow import *

Sn, O = pm.SINE, pm.ORBIT
DIAL_AT, DIAL_R = np.array([-3.4, -0.2, 0.0]), 1.75
STATIONS = [(r"\sin x", UP), (r"\cos x", RIGHT), (r"-\sin x", DOWN), (r"-\cos x", LEFT)]
GRAPH = dict(origin=[0, -0.25, 0], x_unit=0.6, x_range=(-11.2, 11.2), y_unit=1.15, y_range=(-2.35, 2.35))
VIEW = OrbitView([-3.3, -0.4, 0.0], 2.6)


class Scene11Sine(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_graph() -> Graph:
    return Graph(**GRAPH, x_label="x", y_label="", grid=False)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "A polynomial learns to wave")

    # --- 0. the derivative dial ------------------------------------------------------------------------------------------------------
    ring = Circle(radius=DIAL_R, stroke_color=cfg.MUTED, stroke_width=3).move_to(DIAL_AT)
    names = VGroup(*[eq(tex, cfg.FONT["body"], cfg.TRUE).move_to(DIAL_AT + d * (DIAL_R + 0.75)) for tex, d in STATIONS])
    names[1].shift(RIGHT * 0.25)
    names[3].shift(LEFT * 0.25)
    spin = ValueTracker(0.0)
    pointer = live(VGroup(), lambda: VecArrow(DIAL_AT, DIAL_AT + (DIAL_R - 0.15) * np.array(
        [np.sin(spin.get_value() * PI / 2), np.cos(spin.get_value() * PI / 2), 0]), cfg.LAYER[1], live=False))
    scene.play(Create(ring), FadeIn(names), FadeIn(pointer), run_time=1.0)
    dd = chip("d/dx: a quarter turn", cfg.LAYER[1], cfg.FONT["body"]).move_to([3.6, 1.4, 0])
    scene.play(FadeIn(dd), run_time=0.6)
    for k in range(1, 5):
        scene.play(spin.animate.set_value(k), Indicate(names[k % 4], color=cfg.LAYER[1], scale_factor=1.15), run_time=1.3)
        scene.wait(0.45)
    pointer.clear_updaters()
    play_in(scene, t, 1, Wait(), run_time=0.5)

    # --- 1. values at zero, then the series --------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    vals = VGroup()
    for (tex, d), v in zip(STATIONS, Sn.cycle_at_zero):
        vals.add(eq(f"{v}", cfg.FONT["section"], cfg.APPROX if v else cfg.MUTED).move_to(DIAL_AT + d * (DIAL_R - 0.55)))
    at0 = txt("values at x = 0", cfg.FONT["body"], cfg.APPROX).move_to([3.6, 0.2, 0])
    scene.play(FadeOut(dd), FadeOut(pointer), FadeIn(at0), run_time=0.6)
    for v in vals:
        scene.play(FadeIn(v, scale=1.2), run_time=0.55)
    scene.wait(1.0)
    series = eq([r"\sin x", r"=", r"x", r"-", r"\frac{x^3}{3!}", r"+", r"\frac{x^5}{5!}", r"-", r"\frac{x^7}{7!}",
                 r"+\cdots"], cfg.FONT["section"])
    for k in (4, 6, 8):
        series[k][-2:].set_color(cfg.FACT)
    if series.width > 13.0:
        series.scale_to_fit_width(13.0)
    scene.play(FadeOut(at0), FadeOut(vals), FadeOut(ring), FadeOut(names), run_time=0.6)
    series.move_to([0, 0.5, 0])
    scene.play(Write(series), run_time=2.2)
    odd = chip("odd powers only, signs alternate", cfg.MUTED, cfg.FONT["body"]).move_to([0, -1.8, 0])
    play_in(scene, t, 2, FadeIn(odd, shift=UP * 0.1), run_time=0.8)

    # --- 2. predict -------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    g = make_graph()
    wave = g.curve(np.sin, *GRAPH["x_range"], cfg.TRUE, 6, samples=400)
    scene.play(FadeIn(g.group), Create(wave), run_time=1.2)
    ask = txt("Can a polynomial follow a wave forever?", cfg.FONT["body"], cfg.ANCHOR).move_to([0, 2.95, 0])
    scene.play(FadeIn(ask), run_time=0.6)
    countdown(scene, [5.6, -2.4, 0], 3)

    # --- 3. wrap, hump by hump -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), run_time=0.4)
    current, label = None, None
    for d in Sn.degrees:
        p = g.curve(lambda x, d=d: Sn.partial(d, x), *GRAPH["x_range"], cfg.APPROX, 5, samples=500)
        tag = eq(rf"\text{{degree }}{d}", cfg.FONT["body"], cfg.APPROX).move_to([0, 2.95, 0])
        anims = [Create(p)]
        if current is not None:
            anims += [FadeOut(current), fade_through(label, tag)]
        else:
            anims.append(FadeIn(tag))
        scene.play(*anims, run_time=0.85)
        current, label = p, tag
    play_in(scene, t, 4, Indicate(current, color=cfg.APPROX, scale_factor=1.0), run_time=0.8)

    # --- 4. it works for every real number -------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    every = chip("closer for every real x (radians)", cfg.APPROX, cfg.FONT["body"]).move_to([0, -3.05, 0])
    also = eq(r"\cos x,\ \ e^x\ \ \text{too}", cfg.FONT["body"], cfg.MUTED)
    scene.play(fade_through(label, also.move_to([0, 2.95, 0])), FadeIn(every, shift=UP * 0.1), run_time=0.9)
    finer = g.curve(lambda x: Sn.partial(Sn.wide_degree, x), *GRAPH["x_range"], cfg.APPROX, 5, samples=500)
    scene.play(FadeOut(current), Create(finer), run_time=1.6)
    play_in(scene, t, 5, Wait(), run_time=0.5)

    # --- 5. the orbit was a Taylor series -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    world = planet(VIEW.center, 0.42)
    ring = VIEW.ring(opacity=0.35)
    reach = VIEW.unit * 1.25
    axes = VGroup(Line(VIEW.center + LEFT * reach, VIEW.center + RIGHT * reach, stroke_color=cfg.CYAN, stroke_width=2,
                       stroke_opacity=0.6),
                  Line(VIEW.center + DOWN * reach, VIEW.center + UP * reach, stroke_color=cfg.LAYER[1], stroke_width=2,
                       stroke_opacity=0.6))
    clock = ValueTracker(0.0)
    ghost = VIEW.live_ghost(Sn.orbit_order, clock.get_value, cfg.APPROX, 6)
    craft = diagram_ship(VIEW, clock.get_value, size=0.4)

    def shadows() -> VGroup:
        q = VIEW.at(clock.get_value())
        foot_x, foot_y = np.array([q[0], VIEW.center[1], 0]), np.array([VIEW.center[0], q[1], 0])
        return VGroup(dashed_path(q, foot_x, cfg.CYAN, 3, 0.8, count=8), dashed_path(q, foot_y, cfg.LAYER[1], 3, 0.8, count=8),
                      Dot(foot_x, radius=0.09, color=cfg.CYAN), Dot(foot_y, radius=0.09, color=cfg.LAYER[1]))

    proj = live(VGroup(), shadows)
    scene.play(FadeIn(world), Create(ring), Create(axes), run_time=0.8)
    scene.add(ghost, proj, craft)
    lines = VGroup(eq(r"\text{across: } 1-\frac{t^2}{2!}+\frac{t^4}{4!}-\cdots", cfg.FONT["body"], cfg.CYAN),
                   eq(r"\text{up: } t-\frac{t^3}{3!}+\frac{t^5}{5!}-\cdots", cfg.FONT["body"], cfg.LAYER[1]))
    lines.arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to([3.6, 0.8, 0])
    if lines.width > 6.4:
        lines.scale_to_fit_width(6.4)
    scene.play(clock.animate(rate_func=linear).set_value(Sn.orbit_turn * 0.7), FadeIn(lines[0]), run_time=2.6)
    scene.play(clock.animate(rate_func=linear).set_value(Sn.orbit_turn), FadeIn(lines[1]), run_time=1.6)
    for m in (ghost, proj):
        m.clear_updaters()
    craft.freeze_pose()
    all_along = result_label("a Taylor series all along", cfg.RESULT, cfg.FONT["body"]).move_to([3.7, -1.9, 0])
    scene.play(FadeIn(all_along, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(ghost, color=cfg.APPROX, scale_factor=1.0)])
