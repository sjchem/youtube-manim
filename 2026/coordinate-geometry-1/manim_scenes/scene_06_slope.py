"""Scene 06 — One number for steepness. Three roads side by side, each with a car
climbing it: flat, a gentle hill, a steep mountain trail. The hill stays and a
blue run and a green rise are drawn under it: slope m = rise / run. On the
plane, the line through (2, 2) and (6, 4): run 4, rise 2, m = 2/4 = ½. "Two
different points: does the slope change?", with a countdown. Then the triangle
slides along the line and grows: 1 over 2, 2 over 4, 5 over 10, always ½, the
same shape only zoomed. Last, a road drawn to true scale, 100 m across and 10 m
up, with its yellow 10 % sign.
"""

from manim_scenes.lesson_flow import *

S = pm.SLOPE
SIGN = pm.SIGN
P = Plane([-5.3, -2.2, 0], 0.98, (-2, 8), (-1, 6), x_ticks=(), y_ticks=())
SIDE = 5.4
ROADS = (("flat", 0.0), ("gentle", 0.28), ("steep", 0.95))


def road_piece(x: float, slope: float, width: float = 3.7) -> VGroup:
    """A road of the given slope, standing on a green hillside, centred at x."""
    y0 = -1.5
    a, b = np.array([x - width / 2, y0, 0]), np.array([x + width / 2, y0 + slope * width, 0])
    hill = Polygon(a, b, [b[0], y0 - 0.5, 0], [a[0], y0 - 0.5, 0], stroke_width=0, fill_color="#1E5A4A", fill_opacity=0.9)
    way = Line(a, b, stroke_color="#8FA6B8", stroke_width=14)
    dash = DashedLine(a, b, stroke_color=cfg.WHITE, stroke_width=3, dash_length=0.18)
    group = VGroup(hill, way, dash)
    group.a, group.b = a, b
    return group


class Scene06Slope(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "One number for steepness")

    # --- 0. three roads ------------------------------------------------------------------------------------------------
    roads = [road_piece(x, m) for x, (_, m) in zip((-5.2, 0, 5.2), ROADS)]
    names = VGroup(*[txt(n, cfg.FONT["body"], cfg.WHITE).move_to([x, -2.7, 0]) for x, (n, _) in zip((-5.2, 0, 5.2), ROADS)])
    go = Knob(0.08)

    def cars() -> VGroup:
        out = VGroup()
        for road, color in zip(roads, (cfg.TEAL, cfg.GOLD, cfg.ROSE)):
            d = road.b - road.a
            out.add(car(color, 0.85).rotate(float(np.arctan2(d[1], d[0])), about_point=ORIGIN).shift(road.a + d * go() + UP * 0.1))
        return out

    drive_ = ghost(scene, cars)
    scene.play(*[FadeIn(r) for r in roads], FadeIn(names), drive_.fade_to(1.0), run_time=0.9)
    play_in(scene, t, 1, go.to(drive_, 0.92, rate_func=linear), run_time=7.8)

    # --- 1. rise over run ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    stop(drive_)
    scene.play(FadeOut(drive_), *[FadeOut(r) for r in roads], FadeOut(names), run_time=0.5)
    big = road_piece(-2.6, 0.42, 7.6).shift(DOWN * 0.2)
    a, b = big.a + DOWN * 0.2, big.b + DOWN * 0.2
    scene.play(FadeIn(big), run_time=0.6)
    corner = np.array([b[0], a[1], 0])
    run = Arrow(a, corner, buff=0, stroke_color=cfg.XC, stroke_width=9, tip_length=0.28)
    rise = Arrow(corner, b, buff=0, stroke_color=cfg.YC, stroke_width=9, tip_length=0.28)
    run_t = txt("run", cfg.FONT["body"], cfg.XC).next_to(run, DOWN, buff=0.75)
    rise_t = txt("rise", cfg.FONT["body"], cfg.YC).next_to(rise, RIGHT, buff=0.25)
    scene.play(GrowArrow(rise), FadeIn(rise_t), run_time=1.0)
    scene.wait(0.6)
    scene.play(GrowArrow(run), FadeIn(run_t), run_time=1.0)
    form = paint(eq(["m", "=", r"{\text{rise}", r"\over", r"\text{run}}"], cfg.FONT["title"], cfg.WHITE), {0: cfg.LINE, 2: cfg.YC, 4: cfg.XC})
    form.move_to([5.2, 1.3, 0])
    scene.play(FadeIn(form, shift=UP * 0.1), run_time=0.8)
    word = result_label("slope", cfg.LINE, cfg.FONT["title"]).move_to([5.2, -0.5, 0])
    play_in(scene, t, 2, FadeIn(word), run_time=0.6)

    # --- 2. run four, rise two ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    line = P.line(S.line, cfg.LINE, 7)
    scene.play(FadeIn(P.group), Create(line), run_time=0.9)
    dp, dq = P.dot(S.p), P.dot(S.q)
    tp, tq = P.tag(S.p, side=UL, buff=0.14), P.tag(S.q, side=UL, buff=0.14)
    scene.play(FadeIn(dp, scale=1.6), FadeIn(tp), run_time=0.5)
    scene.play(FadeIn(dq, scale=1.6), FadeIn(tq), run_time=0.5)
    tri = legs(P, S.p, S.q, 8, 0.10)
    n_run = eq(rd.number_tex(S.run), cfg.FONT["section"], cfg.XC).next_to(tri.run, DOWN, buff=0.18)
    n_rise = eq(rd.number_tex(S.rise), cfg.FONT["section"], cfg.YC).next_to(tri.rise, RIGHT, buff=0.18)
    scene.play(Create(tri.run), FadeIn(n_run), run_time=1.0)
    scene.play(Create(tri.rise), FadeIn(n_rise), FadeIn(tri.fill), run_time=0.9)
    half = rd.frac_tex(rd.frac(S.m)).replace("tfrac", "frac")
    calc = paint(eq(["m", "=", "{" + rd.number_tex(S.rise), r"\over", rd.number_tex(S.run) + "}", "=", half], cfg.FONT["title"], cfg.WHITE),
                 {0: cfg.LINE, 2: cfg.YC, 4: cfg.XC, 6: cfg.GOLD}).move_to([SIDE, 1.6, 0])
    play_in(scene, t, 3, FadeIn(calc, shift=UP * 0.1), run_time=0.8)

    # --- 3. predict: two other points -----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(calc), FadeOut(n_run), FadeOut(n_rise), FadeOut(tp), FadeOut(tq), run_time=0.4)
    ask = VGroup(txt("two other points:", cfg.FONT["small"], cfg.WHITE), txt("same slope?", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.18).move_to([SIDE, 1.9, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) - 3.5)
    countdown(scene, [SIDE, 0.0, 0], 3)
    play_in(scene, t, 4, FadeOut(ask), run_time=0.3)

    # --- 4. similar triangles --------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    x0, x1 = Knob(S.p[0]), Knob(S.q[0])
    at = lambda x: (x, S.line.y(x))
    moving = LiveDraw(lambda: VGroup(legs(P, at(x0()), at(x1()), 8, 0.12), P.dot(at(x0())), P.dot(at(x1()))))
    scene.remove(tri, dp, dq, *tri)
    scene.add(moving)
    fractions = VGroup()
    for i, (lo, hi) in enumerate(S.pairs):
        scene.play(x0.to(moving, lo), x1.to(moving, hi), run_time=1.4)
        rise_n, run_n = rd.number_tex(S.line.y(hi) - S.line.y(lo)), rd.number_tex(hi - lo)
        row = paint(eq(["{" + rise_n, r"\over", run_n + "}", "=", half], cfg.FONT["body"], cfg.WHITE), {0: cfg.YC, 2: cfg.XC, 4: cfg.GOLD})
        row.move_to([SIDE, 2.4 - 1.65 * i, 0])
        fractions.add(row)
        scene.play(FadeIn(row, shift=LEFT * 0.15), run_time=0.5)
        scene.wait(0.3)
    sim = txt("similar triangles", cfg.FONT["small"], cfg.WHITE).move_to([SIDE, -2.6, 0])
    play_in(scene, t, 5, FadeIn(sim), run_time=0.5)

    # --- 5. the road sign, to scale ----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stop(moving)
    clear(scene, run_time=0.5)
    span = 11.0
    g0 = np.array([-7.0, -1.9, 0])
    top = g0 + np.array([span, span * SIGN.m, 0])
    hill = Polygon(g0, top, [top[0], g0[1] - 0.12, 0], [g0[0], g0[1] - 0.12, 0], stroke_width=0, fill_color="#1E5A4A", fill_opacity=0.9)
    way = Line(g0, top, stroke_color="#8FA6B8", stroke_width=12)
    post = Line([5.6, -1.9, 0], [5.6, 0.2, 0], stroke_color="#8FA6B8", stroke_width=9)
    plate = Square(1.75, stroke_color="#1A1A1A", stroke_width=6, fill_color=cfg.GOLD, fill_opacity=1).rotate(PI / 4).move_to([5.6, 1.2, 0])
    label = Text(f"{int(SIGN.percent)}%", font_size=54, weight=BOLD, color="#1A1A1A").move_to(plate)
    scene.play(FadeIn(hill), FadeIn(way), FadeIn(post), FadeIn(plate, scale=0.8), FadeIn(label), run_time=0.8)
    brun = VGroup(Line(g0 + DOWN * 0.35, [top[0], g0[1] - 0.35, 0], stroke_color=cfg.XC, stroke_width=7),
                  txt(f"{int(SIGN.run)} m across", cfg.FONT["small"], cfg.XC).move_to([g0[0] + span / 2, -2.75, 0]))
    brise = VGroup(Line([top[0] + 0.18, g0[1], 0], top + RIGHT * 0.18, stroke_color=cfg.YC, stroke_width=7),
                   txt(f"{int(SIGN.rise)} m up", cfg.FONT["small"], cfg.YC).move_to([3.0, 0.75, 0]))
    up = Knob(0.05)
    ride = ghost(scene, lambda: car(cfg.TEAL, 0.95).rotate(float(np.arctan(SIGN.m)), about_point=ORIGIN).shift(g0 + (top - g0) * up() + UP * 0.08))
    scene.play(ride.fade_to(1.0), run_time=0.3)
    scene.play(up.to(ride, 0.35, rate_func=linear), FadeIn(brise), run_time=1.6)
    scene.play(up.to(ride, 0.6, rate_func=linear), FadeIn(brun), run_time=1.6)
    scale_note = note("drawn to scale").move_to([-5.7, 0.4, 0])
    finish(scene, t, fill=lambda left: [up.to(ride, 0.88, rate_func=linear), FadeIn(scale_note, rate_func=early(0.2))])
