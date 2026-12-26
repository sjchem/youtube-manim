"""Scene 09 — One line, three names. The page holds only an anchor point,
(2, 2) and a short arrow of slope ½. Is it enough? A point leaves the anchor
along that direction, both ways, and the whole line appears; its triangle to
the anchor always has rise over run ½. The rule is written as
y − 2 = ½(x − 2), the point-slope form. The same line is renamed y = ½x + 1
(slope-intercept) and x − 2y + 2 = 0 (general) while it does not move at all.
Then the line turns about a point on it until it is vertical: the first two
names crack in red, there is no m left to write, and the general form simply
becomes x − 3 = 0.
"""

from manim_scenes.lesson_flow import *

R = pm.PAIR
ANCHOR = R.anchor
P = Plane([-3.6, -1.1, 0], 0.86, (-4, 6), (-2, 5))
SIDE = 5.0
PIVOT = (R.vertical_x, R.first.y(R.vertical_x))
A0 = float(np.arctan(R.m1))


class Scene09ThreeNames(Scene):
    def construct(self) -> None:
        play_scene(self)


def forms() -> VGroup:
    """The three equations of the same line, each over its name."""
    half = rd.frac_tex(rd.frac(R.m1))
    a, b, c = R.general
    rows = VGroup()
    data = [([rf"y - {rd.number_tex(ANCHOR[1])}", "=", half, rf"(x - {rd.number_tex(ANCHOR[0])})"], "point-slope", {2: cfg.LINE}),
            (["y", "=", half, "x", "+", rd.number_tex(R.c1)], "slope-intercept", {2: cfg.LINE, 5: cfg.GOLD}),
            ([rf"x {rd.signed_tex(b)}y {rd.signed_tex(c)}", "=", "0"], "general", {})]
    for latex, name, colors in data:
        tex = paint(eq(latex, cfg.FONT["section"], cfg.WHITE), colors)
        fit_width(tex, 5.0)
        tag = txt(name, cfg.FONT["tiny"], cfg.MUTED)
        row = VGroup(tex, tag).arrange(DOWN, buff=0.16)
        row.tex, row.tag = tex, tag
        rows.add(row)
    for row, y in zip(rows, (2.3, 0.3, -1.7)):
        row.move_to([SIDE, y, 0])
    return rows


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "One line, three names")

    # --- 0. one point, one direction ------------------------------------------------------------------------------------
    anchor = P.dot(ANCHOR, cfg.SPECIAL, 0.13)
    tag = P.tag(ANCHOR, side=DR, size=cfg.FONT["body"], buff=0.16)
    scene.play(FadeIn(P.group), run_time=0.6)
    scene.play(FadeIn(anchor, scale=2), FadeIn(tag), run_time=0.7)
    hint = VecArrow(P.p(ANCHOR), P.p(ANCHOR[0] + 1.6, ANCHOR[1] + 1.6 * R.m1), cfg.LINE, width=0.1)
    scene.add(hint)
    scene.play(hint.grow_in(), run_time=0.8)
    slope = paint(eq(["m", "=", rd.frac_tex(rd.frac(R.m1)).replace("tfrac", "frac")], cfg.FONT["section"], cfg.WHITE), {0: cfg.LINE}).move_to([SIDE, 2.2, 0])
    scene.play(FadeIn(slope), run_time=0.5)
    enough = txt("enough?", cfg.FONT["title"], cfg.GOLD).move_to([SIDE, 0.4, 0])
    play_in(scene, t, 1, FadeIn(enough), run_time=0.5)

    # --- 1. every other point keeps the ratio ------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(enough), hint.fade_to(0.0), run_time=0.4)
    stop(hint)
    scene.remove(hint)
    x, far, near = Knob(ANCHOR[0] + 0.02), Knob(ANCHOR[0]), Knob(ANCHOR[0])
    f = R.first.y
    drawn = LiveDraw(lambda: VGroup(P.seg((near(), f(near())), (far() + 1e-3, f(far() + 1e-3)), cfg.LINE, 7)))
    tri = LiveDraw(lambda: VGroup(legs(P, ANCHOR, (x(), f(x())), 6, 0.10), P.dot((x(), f(x())), cfg.WHITE, 0.11),
                                  eq("(x, y)", cfg.FONT["small"]).next_to(P.p(x(), f(x())), UP, buff=0.22)))
    scene.add(drawn, tri)
    scene.play(x.to(tri, 5.4), far.to(tri, 6.0), run_time=1.7)
    scene.play(x.to(tri, -1.4), near.to(tri, -4.0), run_time=2.4)
    rows = forms()
    first = rows[0]
    scene.play(FadeOut(slope), run_time=0.3)
    scene.play(FadeIn(first.tex, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 2, FadeIn(first.tag), x.to(tri, 4.6), run_time=1.2)

    # --- 2. two more names -----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(tri.fade_to(0.0), run_time=0.4)
    stop(tri)
    scene.remove(tri)
    crossing_c = P.dot((0, R.c1), cfg.GOLD, 0.12)
    scene.play(FadeIn(rows[1], shift=UP * 0.1), FadeIn(crossing_c, scale=1.5), run_time=0.8)
    cue(scene, t, beat_time(scene, 2) + 4.6)
    play_in(scene, t, 3, FadeIn(rows[2], shift=UP * 0.1), run_time=0.8)

    # --- 3. the line has not moved ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for row in rows:
        scene.play(Indicate(row.tex, color=cfg.LINE, scale_factor=1.06), run_time=0.9)
    pulse = P.line(R.first, cfg.WHITE, 9)
    play_in(scene, t, 4, FadeIn(pulse, rate_func=there_and_back), run_time=1.2)
    scene.remove(pulse)

    # --- 4. vertical: only the general form survives ----------------------------------------------------------------------------------
    beat(scene, t, 4)
    ang = Knob(A0 / DEG)
    turning = LiveDraw(lambda: P.line(pm.Line.point_angle(PIVOT, ang() * DEG), cfg.LINE, 7))
    stop(drawn)
    scene.add(turning)
    scene.remove(drawn)
    scene.play(FadeOut(anchor), FadeOut(tag), FadeOut(crossing_c), rows[2].animate(rate_func=smooth).set_opacity(0.0), run_time=0.4)
    scene.remove(rows[2])
    scene.play(ang.to(turning, 90), run_time=2.6)
    cuts = VGroup(strike(rows[0].tex), strike(rows[1].tex))
    scene.wait(0.6)
    scene.play(Create(cuts[1]), run_time=0.5)
    scene.play(Create(cuts[0]), run_time=0.5)
    none = txt("no slope to write", cfg.FONT["small"], cfg.MISS).move_to([SIDE, -0.95, 0])
    scene.play(FadeIn(none), run_time=0.4)
    cue(scene, t, beat_time(scene, 5) - 5.4)
    alive = boxed(eq(["x", "-", rd.number_tex(R.vertical_x), "=", "0"], cfg.FONT["title"], cfg.WHITE), cfg.GOLD, 0.28).move_to([SIDE, -2.4, 0])
    scene.play(FadeIn(alive.body, shift=UP * 0.1), Create(alive.frame), run_time=0.9)
    three = eq(rd.number_tex(R.vertical_x), cfg.FONT["section"], cfg.XC).next_to(P.p(R.vertical_x, 0), DR, buff=0.18)
    scene.play(FadeIn(three), run_time=0.4)
    finish(scene, t, fill=lambda left: [Indicate(alive.body, color=cfg.GOLD, scale_factor=1.05)])
