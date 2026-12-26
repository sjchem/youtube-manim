"""Scene 08 — Building y = mx + c. Four parallel roads with cars driving the same
way: the same direction, different places. On the plane, a line through the
origin; a point runs along it, its triangle grows and shrinks, and y over x
stays ½. That is y = mx. The whole line lifts: green arrows of equal length c
rise from many points at once, and the equation gains + c, a gold bead on the
y-axis. Two knobs: the blue m knob swings the line about that bead; the gold c
knob slides it up and down, always parallel to its ghosts. Then a taxi meter:
fare against kilometres, starting at ₹50, climbing ₹20 for each kilometre, and
reaching ₹150 at 5 km ("illustrative fares").
"""

from manim_scenes.lesson_flow import *

X = pm.TAXI
M0, C0 = pm.PAIR.m1, pm.PAIR.c1
P = Plane([-2.9, -0.55, 0], 0.88, (-5, 5), (-3, 4))
F = Plane([-5.8, -2.75, 0], 1.45, (0, 6.2), (0, 180), y_unit=0.0305, grid=False, names=False)
SIDE = 5.1


class Scene08LineEquation(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "Building y = mx + c")

    # --- 0. parallel roads -----------------------------------------------------------------------------------------------
    roads = VGroup()
    slope = 0.32
    lanes = (-3.2, -1.1, 1.0, 3.1)
    for c in lanes:
        a, b = np.array([-8.6, c - 8.6 * slope * 0.5, 0]), np.array([8.6, c + 8.6 * slope * 0.5, 0])
        roads.add(VGroup(Line(a, b, stroke_color="#31475C", stroke_width=44), DashedLine(a, b, stroke_color=cfg.WHITE, stroke_width=3, dash_length=0.3, stroke_opacity=0.7)))
    go = Knob(0.0)

    def traffic() -> VGroup:
        out = VGroup()
        for i, (c, color) in enumerate(zip(lanes, (cfg.GOLD, cfg.TEAL, cfg.ROSE, cfg.PERIWINKLE))):
            x = -7.4 + 1.9 * i + go()
            out.add(car(color, 0.9).rotate(float(np.arctan(slope * 0.5)), about_point=ORIGIN).shift([x, c + x * slope * 0.5 - 0.02, 0]))
        return out

    cars = ghost(scene, traffic)
    scene.play(FadeIn(roads), cars.fade_to(1.0), run_time=0.8)
    play_in(scene, t, 1, go.to(cars, 7.0, rate_func=linear), run_time=7.4)

    # --- 1. y over x is m ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    stop(cars)
    scene.play(FadeOut(roads), FadeOut(cars), run_time=0.5)
    m, c = Knob(M0), Knob(0.0)
    line = LiveDraw(lambda: P.line(pm.Line.slope_intercept(m(), c()), cfg.LINE, 7), alpha=0.0)
    scene.add(line)
    scene.play(FadeIn(P.group), line.fade_to(1.0), run_time=0.8)
    x = Knob(1.5)
    tri = LiveDraw(lambda: VGroup(legs(P, (0, 0), (x(), m() * x()), 7, 0.10), P.dot((x(), m() * x()), cfg.WHITE, 0.11)), alpha=0.0)
    lab = LiveDraw(lambda: VGroup(eq("x", cfg.FONT["body"], cfg.XC).next_to(P.p(x() / 2, 0), DOWN, buff=0.16),
                                  eq("y", cfg.FONT["body"], cfg.YC).next_to(P.p(x(), m() * x() / 2), RIGHT, buff=0.18)), alpha=0.0)
    scene.add(tri, lab)
    ratio = paint(eq(["{y", r"\over", "x}", "=", "m"], cfg.FONT["title"], cfg.WHITE), {0: cfg.YC, 2: cfg.XC, 4: cfg.LINE}).move_to([SIDE, 1.6, 0])
    scene.play(tri.fade_to(1.0), lab.fade_to(1.0), run_time=0.5)
    scene.play(x.to(tri, 4.4), FadeIn(ratio, rate_func=early(0.3)), run_time=2.4)
    scene.play(x.to(tri, 2.4), run_time=1.4)
    form = paint(eq(["y", "=", "m", "x"], cfg.FONT["hero"], cfg.WHITE), {0: cfg.YC, 2: cfg.LINE, 3: cfg.XC}).move_to([SIDE, -0.4, 0])
    play_in(scene, t, 2, FadeIn(form, shift=UP * 0.1), run_time=0.8)

    # --- 2. lift the line by c ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(tri.fade_to(0.0), lab.fade_to(0.0), FadeOut(ratio, rate_func=early(0.4)), form.animate(rate_func=late(0.45)).move_to([SIDE, 1.6, 0]), run_time=0.9)
    ghost0 = P.line(pm.Line.slope_intercept(M0, 0), cfg.LINE, 4, glow=False, opacity=0.35)
    lift = 2 * C0
    scene.add(ghost0)
    ups = LiveDraw(lambda: VGroup(*[Arrow(P.p(q, M0 * q), P.p(q, M0 * q + max(c(), 0.02)), buff=0, stroke_color=cfg.YC, stroke_width=7,
                                          tip_length=0.22, max_tip_length_to_length_ratio=0.4) for q in (-4, -2, 0, 2, 4)] if c() > 0.08 else []))
    scene.add(ups)
    scene.play(c.to(line, lift), run_time=2.2)
    whole = paint(eq(["y", "=", "m", "x", "+", "c"], cfg.FONT["hero"], cfg.WHITE), {0: cfg.YC, 2: cfg.LINE, 3: cfg.XC, 5: cfg.GOLD})
    fit_width(whole, 4.7).move_to([SIDE, 1.6, 0])
    scene.play(TransformMatchingTex(form, whole), run_time=0.8)
    bead_c = LiveDraw(lambda: P.dot((0, c()), cfg.GOLD, 0.13), alpha=0.0)
    scene.add(bead_c)
    c_tag = eq("c", cfg.FONT["section"], cfg.GOLD).next_to(P.p(0, lift), UL, buff=0.2)
    play_in(scene, t, 3, bead_c.fade_to(1.0), FadeIn(c_tag), ups.fade_to(0.0), run_time=0.7)

    # --- 3. the m knob ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ghost0), FadeOut(c_tag), c.to(line, C0), run_time=0.6)
    knob_m, knob_c = ghost(scene, slider("m", m, -2, 2, cfg.LINE, [5.1, -0.5, 0], 2.6), slider("c", c, -3, 3, cfg.GOLD, [5.1, -2.0, 0], 2.6))
    scene.play(knob_m.fade_to(1.0), Indicate(whole[2], color=cfg.WHITE), run_time=0.7)
    scene.play(m.to(line, 1.8), run_time=1.6)
    scene.play(m.to(line, -1.2), run_time=2.2)
    play_in(scene, t, 4, m.to(line, M0), run_time=1.3)

    # --- 4. the c knob ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(knob_c.fade_to(1.0), Indicate(whole[5], color=cfg.WHITE), run_time=0.7)
    ghosts = VGroup(*[P.line(pm.Line.slope_intercept(M0, k), cfg.LINE, 3, glow=False, opacity=0.25) for k in (-2, 2.6)])
    scene.play(FadeIn(ghosts), c.to(line, 2.6), run_time=1.5)
    scene.play(c.to(line, -2.0), run_time=1.9)
    play_in(scene, t, 5, c.to(line, C0), run_time=1.2)

    # --- 5. the taxi meter ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stop(line, tri, lab, ups, bead_c, knob_m, knob_c)
    clear(scene, run_time=0.5)
    graph = fare_axes(F, (1, 2, 3, 4, 5), (50, 100, 150))
    km = Knob(0.0)
    trace = LiveDraw(lambda: VGroup(Line(F.p(0, X.fee), F.p(km() + 1e-3, X.fare(km())), stroke_color=cfg.LINE, stroke_width=8),
                                    car(cfg.GOLD, 0.8, sign=True).rotate(float(np.arctan(X.rate * F.y_unit / F.unit)), about_point=ORIGIN).shift(F.p(km(), X.fare(km())) + UP * 0.06)), alpha=0.0)
    fee_dot = F.dot((0, X.fee), cfg.GOLD, 0.13)
    scene.play(FadeIn(graph), run_time=0.4)
    fare = paint(eq(["y", "=", rd.number_tex(X.rate), r"x", "+", rd.number_tex(X.fee)], cfg.FONT["title"], cfg.WHITE), {0: cfg.YC, 2: cfg.LINE, 3: cfg.XC, 5: cfg.GOLD})
    fare.move_to([5.05, 2.9, 0])
    scene.add(trace)
    scene.play(trace.fade_to(1.0), FadeIn(fee_dot, scale=1.6), run_time=0.5)
    scene.wait(3.0)
    start_tag = txt("to start", cfg.FONT["tiny"], cfg.GOLD).next_to(fare[5], DOWN, buff=0.36)
    per_tag = txt("per km", cfg.FONT["tiny"], cfg.LINE).next_to(fare[2], DOWN, buff=0.36)
    scene.play(FadeIn(fare), FadeIn(start_tag), run_time=0.6)
    scene.play(FadeIn(per_tag), run_time=0.4)
    cue(scene, t, beat_time(scene, 5) + 9.0)
    scene.play(km.to(trace, X.trip, rate_func=linear), run_time=3.0)
    drop = VGroup(F.seg((X.trip, 0), (X.trip, X.cost), cfg.XC, 3, dashed=16), F.seg((0, X.cost), (X.trip, X.cost), cfg.YC, 3, dashed=26))
    total = boxed(txt(f"₹{int(X.cost)}", cfg.FONT["title"], cfg.WHITE), cfg.GOLD, 0.25).move_to([5.3, 0.3, 0])
    note_ = note("illustrative fares").move_to([5.4, -1.6, 0])
    scene.play(Create(drop), FadeIn(total), FadeIn(note_), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(total.body, color=cfg.GOLD)])
