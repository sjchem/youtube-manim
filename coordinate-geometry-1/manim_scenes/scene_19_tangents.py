"""Scene 19 — Tangents. From the centre, the shortest distance d (orange) to a
blue line stands beside the radius r (gold). The line slides out: d < r, two
crossings; d = r, one touch; d > r, none, and three rows light up in turn.
Challenge: does x² + y² = 9 meet 3x + 4y − 12 = 0? A countdown, then the line is
drawn, 12/5 = 2.4 < 3, and two magenta points appear. A tangent rolls right
round the circle while its right-angle mark follows. Last, a stone whirls on a
string (seen from above), the string is let go, and it flies off along the
tangent.
"""

from manim_scenes.lesson_flow import *

X, W = pm.CROSS, pm.ROAD
RING = X.circle
P = Plane([-3.6, -0.2, 0], 0.76, (-4.7, 4.7), (-4.2, 4.2))
SIDE = 4.7
TILT = 0.95                                  # direction of the line's normal, radians


class Scene19Tangents(Scene):
    def construct(self) -> None:
        play_scene(self)


def line_at(d: float) -> pm.Line:
    """The line whose foot from the centre is d away, in the fixed direction TILT."""
    return pm.Line(float(np.cos(TILT)), float(np.sin(TILT)), -d)


def whirl(angle: float, away: float) -> VGroup:
    """A stone on a string about the pin; ``away`` = distance flown along the tangent since the release."""
    p = np.array(RING.point(angle))
    tangent = np.array([-np.sin(angle), np.cos(angle)])
    stone = p + away * tangent
    out = VGroup(P.circle(RING, cfg.CIRC, 4, opacity=0.45))
    if away <= 0.001:
        out.add(P.seg((0, 0), p, cfg.WHITE, 4))
    else:
        out.add(P.seg((0, 0), p, cfg.MUTED, 3, dashed=14), P.seg(p, stone, cfg.LINE, 7),
                right_angle(P.p(p), -p, tangent, 0.32, cfg.ANGLE, 5))
    rock = Circle(radius=0.2, stroke_color=cfg.WHITE, stroke_width=2.5, fill_color="#8C9AA6", fill_opacity=1).move_to(P.p(stone))
    return out.add(push_pin(P.p(0, 0)), halo(0.42, cfg.WHITE, 4, 0.14).move_to(rock), rock)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "19", "Tangents")

    # --- 0. d and r -----------------------------------------------------------------------------------------------------------------
    d = Knob(1.4)

    def picture() -> VGroup:
        line = line_at(d())
        foot = line.foot((0, 0))
        out = VGroup(P.line(line, cfg.LINE, 7), P.seg((0, 0), foot, cfg.SHORT, 8))
        u = np.array([np.cos(TILT), np.sin(TILT)])
        out.add(right_angle(P.p(foot), -u, [-u[1], u[0]], 0.28, cfg.ANGLE, 5), P.dot((0, 0), cfg.WHITE, 0.1))
        return out.add(*[P.dot(p, cfg.SPECIAL, 0.14) for p in RING.meets(line)])
    ring = P.circle(RING, cfg.CIRC, 6.5)
    radius = P.seg((0, 0), RING.point(-0.75), cfg.CIRC, 7)
    r_name = eq("r", cfg.FONT["section"], cfg.CIRC).next_to(radius.get_center(), DL, buff=0.08)
    scene.play(FadeIn(P.group), FadeIn(ring), run_time=0.7)
    pic = ghost(scene, picture)
    scene.play(pic.fade_to(1.0), run_time=0.7)
    d_name = ghost(scene, lambda: eq("d", cfg.FONT["section"], cfg.SHORT).move_to(P.p(d() / 2 * np.cos(TILT) + 0.42, d() / 2 * np.sin(TILT) - 0.32)))
    cue(scene, t, 3.2)
    scene.play(d_name.fade_to(1.0), run_time=0.5)
    play_in(scene, t, 1, Create(radius), FadeIn(r_name), run_time=0.7)

    # --- 1. three cases -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    rows = VGroup()
    for sign, count, y in (("<", 2, 2.3), ("=", 1, 1.0), (">", 0, -0.3)):
        rows.add(VGroup(paint(eq(["d", sign, "r"], cfg.FONT["title"], cfg.WHITE), {0: cfg.SHORT, 2: cfg.CIRC}).move_to([SIDE - 1.4, y, 0]),
                        txt(("no meeting", "one touch", "two points")[count], cfg.FONT["body"], cfg.SPECIAL if count else cfg.MISS).move_to([SIDE + 1.45, y, 0])))
    scene.play(FadeIn(rows[0], shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) + 2.8)
    scene.play(d.to(pic, X.r), run_time=1.2)
    scene.play(FadeIn(rows[1], shift=UP * 0.1), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 6.0)
    scene.play(d.to(pic, 3.75), run_time=1.0)
    scene.play(FadeIn(rows[2], shift=UP * 0.1), run_time=0.5)

    # --- 2. your turn -------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(rows), pic.fade_to(0.0), d_name.fade_to(0.0), run_time=0.5)
    road = paint(eq([rd.number_tex(W.a), "x", "+", rd.number_tex(W.b), "y", rd.signed_tex(W.c), "=", "0"], cfg.FONT["title"], cfg.WHITE), {0: cfg.LINE, 1: cfg.LINE, 3: cfg.LINE, 4: cfg.LINE})
    fit_width(road, 5.4).move_to([SIDE, 2.7, 0])
    three = eq(["r", "=", rd.number_tex(X.r)], cfg.FONT["title"], cfg.CIRC).move_to([SIDE, 1.6, 0])
    scene.play(FadeIn(three), run_time=0.5)
    scene.play(FadeIn(road), run_time=0.6)
    ask = txt("do they meet?", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 0.3, 0])
    cue(scene, t, beat_time(scene, 3) - 4.2)
    scene.play(FadeIn(ask), run_time=0.4)
    countdown(scene, [SIDE, -1.2, 0], 3)

    # --- 3. 2.4 < 3 -------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), FadeOut(three), FadeOut(radius), FadeOut(r_name), run_time=0.3)
    line = P.line(W.line, cfg.LINE, 7)
    foot = W.line.foot((0, 0))
    seg = P.seg((0, 0), foot, cfg.SHORT, 8)
    scene.play(Create(line.core), FadeIn(line[0]), run_time=0.8)
    scene.play(Create(seg), Create(right_angle(P.p(foot), [-W.a, -W.b, 0], [-W.b, W.a, 0], 0.28, cfg.ANGLE, 5)), run_time=0.7)
    dist = paint(eq(["d", "=", "{" + rd.number_tex(W.value), r"\over", rd.number_tex(W.step_length) + "}", "=", rd.fixed(W.d_origin, 1)], cfg.FONT["title"], cfg.WHITE), {0: cfg.SHORT, 6: cfg.SHORT}).move_to([SIDE, 1.1, 0])
    scene.play(FadeIn(dist), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 5.2)
    less = boxed(paint(eq([rd.fixed(W.d_origin, 1), "<", rd.number_tex(X.r)], cfg.FONT["title"], cfg.WHITE), {0: cfg.SHORT, 2: cfg.CIRC}), cfg.GOLD, 0.26).move_to([SIDE, -0.7, 0])
    scene.play(FadeIn(less.body), Create(less.frame), run_time=0.6)
    hits = VGroup(*[P.dot(p, cfg.SPECIAL, 0.15) for p in RING.meets(W.line)])
    scene.play(LaggedStart(*[FadeIn(h, scale=3) for h in hits], lag_ratio=0.4), run_time=0.9)

    # --- 4. a rolling tangent ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    stop(pic, d_name)
    clear(scene, P.group, ring, run_time=0.4)
    a = Knob(0.5)

    def rolling() -> VGroup:
        p = RING.point(a())
        u = np.array([np.cos(a()), np.sin(a())])
        return VGroup(P.line(RING.tangent(a()), cfg.LINE2, 7), P.seg((0, 0), p, cfg.CIRC, 7), P.dot((0, 0), cfg.WHITE, 0.09),
                      right_angle(P.p(p), -u, [-u[1], u[0]], 0.34, cfg.ANGLE, 6), P.dot(p, cfg.SPECIAL, 0.14))
    roll = ghost(scene, rolling)
    square = eq(r"90^{\circ}", cfg.FONT["hero"], cfg.ANGLE).move_to([SIDE, 1.2, 0])
    always = txt("every time", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 0.0, 0])
    scene.play(roll.fade_to(1.0), run_time=0.5)
    whole = time_left(scene, t, 5) - 0.2
    scene.play(a.to(roll, 0.5 + TAU, rate_func=smooth), FadeIn(square, rate_func=late(0.55)), FadeIn(always, rate_func=late(0.25)), run_time=whole)

    # --- 5. let go of the stone -------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stop(roll)
    clear(scene, run_time=0.4)
    q, fly_ = Knob(-0.4), Knob(0.0)
    release = -0.4 + 1.55 * TAU
    stone = ghost(scene, lambda: whirl(q(), fly_()))
    above = note("seen from above").move_to([SIDE, -3.2, 0])
    scene.play(stone.fade_to(1.0), FadeIn(above), run_time=0.3)
    scene.play(q.to(stone, release, rate_func=linear), run_time=3.0)
    scene.play(fly_.to(stone, 3.4, rate_func=linear), run_time=1.9)
    name = result_label("tangent", cfg.LINE, cfg.FONT["title"]).move_to([SIDE, 1.2, 0])
    scene.play(FadeIn(name), run_time=0.5)
    cue(scene, t, beat_time(scene, 5) + 6.4)
    calc = txt("the first step to calculus", cfg.FONT["small"], cfg.WHITE).move_to([SIDE, 0.0, 0])
    scene.play(FadeIn(calc), run_time=0.5)
    finish(scene, t, fill=lambda rest: [fly_.to(stone, 4.1, rate_func=lambda a: np.sin(a * PI / 2))])
