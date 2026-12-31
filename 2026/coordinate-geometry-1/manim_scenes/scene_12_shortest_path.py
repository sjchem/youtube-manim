"""Scene 12 — The shortest path. Someone stands at (4, 3) beside a straight road,
3x + 4y − 12 = 0. An orange path runs to a target that slides along the road
while the distance is read live: it shrinks to 2.4, then grows again. At the
shortest, a right angle; any other path becomes the long side of a right
triangle. From the road, the step "3 across, 4 up" points straight away from
it, parallel to the shortest path. Put (4, 3) into the left side: 12; divide by
the step's length, 5: 2.4, boxed. Then the general formula, while the person
walks across the road: the left side changes sign, the distance never goes
negative.
"""

from manim_scenes.lesson_flow import *

W = pm.ROAD
P = Plane([-6.2, -2.0, 0], 1.04, (-1, 7.3), (-1, 4.6))
SIDE = 4.9
ALONG = (W.b / W.step_length, -W.a / W.step_length)      # unit step along the road
AWAY = (W.a / W.step_length, W.b / W.step_length)        # unit step away from it


class Scene12ShortestPath(Scene):
    def construct(self) -> None:
        play_scene(self)


def target(s: float) -> tuple[float, float]:
    """A point on the road, s units along from the foot of the shortest path."""
    return (W.foot[0] + s * ALONG[0], W.foot[1] + s * ALONG[1])


def person_at(side: float) -> tuple[float, float]:
    """Where the walker stands: ``side`` units from the road (negative = across it)."""
    return (W.foot[0] + side * AWAY[0], W.foot[1] + side * AWAY[1])


def road() -> VGroup:
    body = P.line(W.line, "#31475C", 40, glow=False)
    a, b = body.core.get_start(), body.core.get_end()
    return VGroup(body, dashed_path(a, b, cfg.WHITE, 3, 0.75, count=26))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "The shortest path")

    # --- 0. which way? ---------------------------------------------------------------------------------------------------------
    street = road()
    walker = friend(cfg.TEAL, 0.95).shift(P.p(W.p))
    scene.play(FadeIn(P.group), FadeIn(street), run_time=0.8)
    scene.play(FadeIn(walker, shift=DOWN * 0.15), run_time=0.6)
    options = VGroup(*[P.seg(W.p, target(s), cfg.SHORT, 4, dashed=14, opacity=0.7) for s in (-2.6, -0.9, 0.9, 2.4)])
    cue(scene, t, 4.0)
    play_in(scene, t, 1, LaggedStart(*[Create(o) for o in options], lag_ratio=0.3), run_time=1.6)

    # --- 1. slide the target ------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    s = Knob(-2.9)
    path = ghost(scene, lambda: VGroup(P.seg(W.p, target(s()), cfg.SHORT, 8), P.dot(target(s()), cfg.WHITE, 0.12)))
    d_live = readout("d =", lambda: pm.distance(W.p, target(s())), 1, "", cfg.SHORT, size=96).move_to([SIDE, 1.4, 0])
    scene.play(FadeOut(options), path.fade_to(1.0), run_time=0.5)
    scene.bring_to_front(walker)
    scene.play(FadeIn(d_live), run_time=0.4)
    scene.play(s.to(path, 0.0, rate_func=linear), run_time=3.4)
    scene.play(s.to(path, 2.6, rate_func=linear), run_time=2.6)

    # --- 2. the right angle -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(s.to(path, 0.0), run_time=1.2)
    square = right_angle(P.p(W.foot), P.p(W.p) - P.p(W.foot), P.p(target(-1)) - P.p(W.foot), 0.36, cfg.ANGLE, 6)
    scene.play(Create(square), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) + 3.6)
    other = target(2.2)
    tri = VGroup(Polygon(P.p(W.p), P.p(W.foot), P.p(other), stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.12), P.seg(W.p, other, cfg.WHITE, 6))
    longer = txt("longer", cfg.FONT["small"], cfg.WHITE).next_to(P.p((W.p[0] + other[0]) / 2, (W.p[1] + other[1]) / 2), RIGHT, buff=0.2)
    scene.play(FadeIn(tri[0]), Create(tri[1]), run_time=0.8)
    scene.play(FadeIn(longer), run_time=0.4)
    stop(d_live)

    # --- 3. the equation knows the direction ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(tri), FadeOut(longer), FadeOut(d_live), run_time=0.4)
    rule = paint(eq([rd.number_tex(W.a), "x", "+", rd.number_tex(W.b), "y", rd.signed_tex(W.c), "=", "0"], cfg.FONT["title"], cfg.WHITE), {0: cfg.XC, 3: cfg.YC})
    fit_width(rule, 5.2).move_to([SIDE, 2.7, 0])
    scene.play(FadeIn(rule), run_time=0.6)
    base = (4.0, 0.0)
    tip = (base[0] + W.a, base[1] + W.b)
    run = VecArrow(P.p(base), P.p(tip[0], base[1]), cfg.XC, width=0.11)
    rise = VecArrow(P.p(tip[0], base[1]), P.p(tip), cfg.YC, width=0.11)
    away = VecArrow(P.p(base), P.p(tip), cfg.GOLD, width=0.12)
    names = VGroup(eq(rd.number_tex(W.a), cfg.FONT["section"], cfg.XC).next_to(P.p(base[0] + 1.5, 0), DOWN, buff=0.2),
                   eq(rd.number_tex(W.b), cfg.FONT["section"], cfg.YC).next_to(P.p(tip[0], 2.2), LEFT, buff=0.2))
    cue(scene, t, beat_time(scene, 3) + 7.8)
    scene.add(run)
    scene.play(run.grow_in(), FadeIn(names[0]), Indicate(rule[0], color=cfg.WHITE), run_time=0.8)
    scene.add(rise)
    scene.play(rise.grow_in(), FadeIn(names[1]), Indicate(rule[3], color=cfg.WHITE), run_time=0.8)
    scene.add(away)
    scene.play(away.grow_in(), run_time=0.9)
    square2 = right_angle(P.p(base), P.p(tip) - P.p(base), P.p(target(3)) - P.p(target(2)), 0.36, cfg.ANGLE, 6)
    play_in(scene, t, 4, Create(square2), run_time=0.5)

    # --- 4. 12 over 5 ---------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    px, py = (rd.number_tex(v) for v in W.p)
    put = paint(eq([rd.number_tex(W.a), rf"\times {px}", "+", rd.number_tex(W.b), rf"\times {py}", rd.signed_tex(W.c), "=", rd.number_tex(W.value)], cfg.FONT["section"], cfg.WHITE), {0: cfg.XC, 3: cfg.YC, 7: cfg.SHORT})
    fit_width(put, 5.3).move_to([SIDE, 1.5, 0])
    scene.play(FadeIn(put, shift=UP * 0.1), run_time=0.8)
    five = eq(rd.number_tex(W.step_length), cfg.FONT["section"], cfg.GOLD).next_to(P.p(base[0] + 1.3, 2.0), UP, buff=0.12).shift(LEFT * 0.05)
    cue(scene, t, beat_time(scene, 4) + 5.6)
    scene.play(FadeIn(five), Indicate(away[-1] if len(away) else five, scale_factor=1.0), run_time=0.7)
    div = paint(eq(["{" + rd.number_tex(W.value), r"\over", rd.number_tex(W.step_length) + "}", "=", rd.fixed(W.d, 1)], cfg.FONT["title"], cfg.WHITE), {0: cfg.SHORT, 2: cfg.GOLD, 4: cfg.SHORT})
    ans = boxed(div, cfg.GOLD, 0.28).move_to([SIDE, -0.6, 0])
    cue(scene, t, beat_time(scene, 5) - 4.0)
    scene.play(FadeIn(ans.body), Create(ans.frame), run_time=0.8)

    # --- 5. any point, any line: the bars --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, P.group, street, walker, path, square, run_time=0.5)
    formula = boxed(eq(r"d = \frac{\left|\,A x_0 + B y_0 + C\,\right|}{\sqrt{A^2 + B^2}}", cfg.FONT["section"], cfg.WHITE), cfg.GOLD, 0.28)
    fit_width(formula, 5.4).move_to([SIDE, 2.2, 0])
    side = Knob(W.d)
    stop(path)
    scene.remove(path, walker)
    crossing = LiveDraw(lambda: VGroup(P.seg(person_at(side()), W.foot, cfg.SHORT, 8), friend(cfg.TEAL, 0.95).shift(P.p(person_at(side())))))
    scene.add(crossing)
    scene.play(FadeIn(formula), run_time=0.8)
    left = readout("3x + 4y - 12 =", lambda: float(W.line.value(*person_at(side()))), 0, "", cfg.WHITE, size=56).move_to([SIDE, 0.1, 0])
    dist = readout("d =", lambda: W.line.distance(person_at(side())), 1, "", cfg.SHORT, size=80).move_to([SIDE, -1.3, 0])
    scene.play(FadeIn(left), FadeIn(dist), run_time=0.5)
    scene.play(side.to(crossing, -2.0), run_time=2.6)
    finish(scene, t, fill=lambda rest: [side.to(crossing, W.d)])
