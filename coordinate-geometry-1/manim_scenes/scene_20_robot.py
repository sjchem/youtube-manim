"""Scene 20 — Will the robot hit the pillar? A warehouse from above: shelves, a
grey pillar and a round delivery robot with a dashed straight path ahead. The
path becomes a blue line, and a red danger circle of radius 2 grows round the
pillar (the pillar plus room for the robot's own body). The orange d from the
centre to the path is 1, less than 2: too close. The path slides sideways with
the robot while d is read live; at 2.6 the circle turns green. The robot drives
past. The equation changes only in its last number: 3x − 4y + 5 = 0 becomes
3x − 4y + 13 = 0: same slope, new intercept.
"""

from manim_scenes.lesson_flow import *

B = pm.ROBOT
P = Plane([-1.9, -0.45, 0], 0.8, (-6.8, 5.6), (-3.9, 4.9), names=False)
ZONE = pm.Circle(0, 0, B.r)
AHEAD = (0.8, 0.6)                       # unit direction of the path 3x − 4y + C = 0
SIDE = 5.3
WAIT = -5.2                              # where the robot waits, along the path from its closest point


class Scene20Robot(Scene):
    def construct(self) -> None:
        play_scene(self)


def spot(c: float, along: float) -> tuple[float, float]:
    """A point on the path with constant term ``c``, ``along`` units past the point nearest the pillar."""
    foot = B.path(c).foot((0, 0))
    return (foot[0] + along * AHEAD[0], foot[1] + along * AHEAD[1])


def warehouse() -> VGroup:
    floor = P.grid
    shelves = VGroup()
    for x, y, w, h in ((-5.2, 3.6, 2.4, 0.9), (3.9, -2.6, 2.6, 0.9), (4.6, 0.3, 1.2, 1.6)):
        a = P.p(x, y)
        shelves.add(RoundedRectangle(width=w * P.unit, height=h * P.unit, corner_radius=0.06, stroke_color="#7A6552", stroke_width=3, fill_color="#3A3028", fill_opacity=1).move_to(a))
        for i in range(int(w / 0.6)):
            shelves.add(Square(side_length=0.3, stroke_width=0, fill_color=(cfg.GOLD, cfg.TEAL, cfg.ROSE)[i % 3], fill_opacity=0.55).move_to(a + RIGHT * ((i - (int(w / 0.6) - 1) / 2) * 0.44)))
    return VGroup(floor, shelves)


def pillar() -> VGroup:
    return VGroup(*[Circle(radius=r * P.unit, stroke_color="#C6D2DC", stroke_width=3, fill_color=c, fill_opacity=1).move_to(P.p(0, 0)) for r, c in ((1.25, "#5C6B78"), (0.9, "#74838F"))])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "20", "Will the robot hit the pillar?")
    c, s = Knob(B.c_start), Knob(-7.4)
    show_line, zone_on, d_on = Knob(0.0), Knob(0.0), Knob(0.0)
    clear_now = lambda: B.path(c()).distance((0, 0)) > B.r

    def zone() -> VGroup:
        if zone_on() < 0.01:
            return VGroup()
        color = cfg.GREEN if clear_now() else cfg.MISS
        return P.circle(pm.Circle(0, 0, max(B.r * zone_on(), 0.02)), color, 5, fill=0.16)

    def path() -> VGroup:
        out = VGroup()
        if show_line() > 0.01:
            out.add(P.line(B.path(c()), cfg.LINE, 7, opacity=show_line()))
        if d_on() > 0.01:
            foot = B.path(c()).foot((0, 0))
            tip = (foot[0] * d_on(), foot[1] * d_on())
            out.add(P.seg((0, 0), tip, cfg.SHORT, 8), P.dot((0, 0), cfg.WHITE, 0.09))
            if d_on() > 0.98:
                out.add(right_angle(P.p(foot), [-foot[0], -foot[1], 0], [-AHEAD[0], -AHEAD[1], 0], 0.26, cfg.ANGLE, 5))
        out.add(robot_icon(1.0).rotate(float(np.arctan2(AHEAD[1], AHEAD[0])), about_point=ORIGIN).shift(P.p(spot(c(), s()))))
        return out

    # --- 0. will it hit? --------------------------------------------------------------------------------------------------------------
    room = warehouse()
    scene.play(FadeIn(room), run_time=0.6)
    ring = ghost(scene, zone)
    post = pillar()
    scene.play(FadeIn(post), run_time=0.4)
    bot = ghost(scene, path)
    scene.play(bot.fade_to(1.0), s.to(bot, WAIT), run_time=1.4)
    guess = P.seg(spot(B.c_start, WAIT + 0.6), spot(B.c_start, 5.2), cfg.WHITE, 4, dashed=34, opacity=0.8)
    scene.play(Create(guess), run_time=1.0)
    ask = txt("will it hit?", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 2.6, 0])
    play_in(scene, t, 1, FadeIn(ask), run_time=0.5)

    # --- 1. a line and a circle ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ask), run_time=0.3)
    cue(scene, t, beat_time(scene, 1) + 1.6)
    scene.play(FadeOut(guess), show_line.to(bot, 1.0), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 3.4)
    scene.play(zone_on.to(ring, 1.0), ring.fade_to(1.0, rate_func=early(0.1)), run_time=0.8)
    zone_tag = txt("danger zone", cfg.FONT["small"], cfg.MISS).move_to(P.p(0, -2.5))
    scene.play(FadeIn(zone_tag), run_time=0.4)
    cue(scene, t, beat_time(scene, 1) + 5.4)
    scene.play(d_on.to(bot, 1.0), run_time=0.8)

    # --- 2. too close, so slide the path ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    d_live = readout("d =", lambda: B.path(c()).distance((0, 0)), 1, "", cfg.SHORT, size=84).move_to([SIDE, 2.7, 0])
    r_val = eq(["r", "=", rd.number_tex(B.r)], cfg.FONT["title"], cfg.CIRC).move_to([SIDE, 1.6, 0])
    scene.play(FadeIn(d_live), run_time=0.5)
    scene.play(FadeIn(r_val), run_time=0.4)
    bad = VGroup(verdict(False, 0.28), txt("too close", cfg.FONT["body"], cfg.MISS)).arrange(RIGHT, buff=0.25).move_to([SIDE, 0.4, 0])
    scene.play(FadeIn(bad), run_time=0.4)
    cue(scene, t, beat_time(scene, 2) + 3.4)
    scene.play(FadeOut(zone_tag, rate_func=early(0.2)), FadeOut(bad, rate_func=early(0.3)), c.to(bot, B.c_safe), run_time=2.6)
    good = VGroup(verdict(True, 0.3), txt("clear", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.25).move_to([SIDE, 0.4, 0])
    scene.play(FadeIn(good), run_time=0.4)
    room_left = time_left(scene, t, 3) - 0.3
    scene.play(s.to(bot, 1.0, rate_func=smooth), run_time=max(room_left, 1.2))

    # --- 3. one number changed ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)

    def law(value: float, color: str) -> MathTex:
        return fit_width(paint(eq(["3x - 4y +", rd.number_tex(value), "=", "0"], cfg.FONT["section"], cfg.LINE), {1: color, 2: cfg.WHITE, 3: cfg.WHITE}), 4.3)
    old = law(B.c_start, cfg.MISS).move_to([SIDE, -1.1, 0])
    new = law(B.c_safe, cfg.GREEN).move_to([SIDE, -2.5, 0])
    down = Arrow([SIDE, -1.45, 0], [SIDE, -2.15, 0], buff=0, stroke_color=cfg.WHITE, stroke_width=5, tip_length=0.2)
    scene.play(FadeIn(old), s.to(bot, 1.9, rate_func=linear), run_time=0.7)
    scene.play(GrowArrow(down), FadeIn(new), s.to(bot, 2.9, rate_func=linear), run_time=0.8)
    finish(scene, t, fill=lambda rest: [s.to(bot, 3.9, rate_func=lambda a: np.sin(a * PI / 2))])
