"""Scene 11 — The right-angle secret. The two crossing lines again, with a
right-angle mark and a question. One step along the blue line: 2 across (blue),
1 up (green). The whole L turns by 90° about the crossing and lands on the
orange line: the blue side, length 2, now goes up; the green side, length 1,
now goes backwards. So ½ becomes −2: flipped, sign changed, and ½ × (−2) = −1 is
boxed. Then the pair turns live: both slopes change all the time and their
product stays −1.00. The exception: one flat (slope 0), one vertical (no slope), so the
product is struck out.
"""

from manim_scenes.lesson_flow import *

R = pm.PAIR
P = Plane([-4.7, -2.3, 0], 1.02, (-2, 6), (-1, 5))
C = R.crossing
SIDE = 4.9
A0 = float(np.degrees(np.arctan(R.m1)))


class Scene11RightAngle(Scene):
    def construct(self) -> None:
        play_scene(self)


def turned_step(quarter: float) -> tuple[tuple[float, float], tuple[float, float]]:
    """The corner and the tip of the (2, 1) step after a turn of ``quarter`` × 90° about the crossing."""
    a = quarter * np.pi / 2
    c, s = np.cos(a), np.sin(a)
    x, y = R.step
    turn = lambda u, v: (C[0] + c * u - s * v, C[1] + s * u + c * v)
    return turn(x, 0), turn(x, y)


def step_shape(quarter: float) -> VGroup:
    corner, tip = turned_step(quarter)
    run, rise = P.seg(C, corner, cfg.XC, 10), P.seg(corner, tip, cfg.YC, 10)
    out = VGroup(Polygon(P.p(C), P.p(corner), P.p(tip), stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.14), run, rise, P.dot(tip, cfg.WHITE, 0.1))
    out.run, out.rise = run, rise
    a = quarter * np.pi / 2
    side = np.array([np.sin(a), -np.cos(a), 0])                       # away from the triangle, off the run
    ahead = np.array([np.cos(a), np.sin(a), 0])
    out.add(eq("2", cfg.FONT["section"], cfg.XC).move_to(run.get_center() + 0.42 * side),
            eq("1", cfg.FONT["section"], cfg.YC).move_to(rise.get_center() + 0.4 * ahead))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "The right-angle secret")

    # --- 0. a perfect corner? ------------------------------------------------------------------------------------------------
    ang = Knob(A0)
    pair = ghost(scene, lambda: VGroup(P.line(pm.Line.point_angle(C, (ang() + 90) * DEG), cfg.LINE2, 7),
                                       P.line(pm.Line.point_angle(C, ang() * DEG), cfg.LINE, 7), P.dot(C, cfg.SPECIAL, 0.13)))
    scene.play(FadeIn(P.group), pair.fade_to(1.0), run_time=0.9)
    mark = ghost(scene, lambda: right_angle(P.p(C), [-np.cos(ang() * DEG), -np.sin(ang() * DEG)], [np.sin(ang() * DEG), -np.cos(ang() * DEG)], 0.36, cfg.ANGLE, 6))
    scene.play(mark.fade_to(1.0), run_time=0.6)
    ask = eq(r"90^{\circ}\,?", cfg.FONT["hero"], cfg.ANGLE).move_to([SIDE, 1.6, 0])
    play_in(scene, t, 1, FadeIn(ask), run_time=0.6)

    # --- 1. one step, then a quarter turn ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ask), mark.fade_to(0.0), run_time=0.4)
    q = Knob(0.0)
    old = VGroup(faint(P.seg(C, (C[0] + R.step[0], C[1]), cfg.XC, 5, dashed=12), 0.6), faint(P.seg((C[0] + R.step[0], C[1]), (C[0] + R.step[0], C[1] + R.step[1]), cfg.YC, 5, dashed=6), 0.6))
    shape = ghost(scene, lambda: step_shape(q()))
    scene.play(shape.fade_to(1.0), run_time=0.7)
    first = paint(eq([rd.number_tex(R.step[0]), r"\text{ across},\ ", rd.number_tex(R.step[1]), r"\text{ up}"], cfg.FONT["section"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC}).move_to([SIDE, 2.5, 0])
    scene.play(FadeIn(first), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 4.4)
    scene.add(old)
    scene.bring_to_back(old)
    scene.play(q.to(shape, 1.0), run_time=2.6)

    # --- 2. they trade places --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    up = paint(eq([rd.number_tex(R.turned[1]), r"\text{ up}"], cfg.FONT["section"], cfg.WHITE), {0: cfg.XC})
    back = paint(eq([rd.number_tex(abs(R.turned[0])), r"\text{ backwards}"], cfg.FONT["section"], cfg.WHITE), {0: cfg.YC})
    second = VGroup(up, back).arrange(DOWN, buff=0.25).move_to([SIDE, 1.0, 0])
    (corner, tip) = turned_step(1.0)
    cue(scene, t, beat_time(scene, 2) + 2.2)
    scene.play(FadeIn(up), ShowPassingFlash(P.seg(C, corner, cfg.WHITE, 14), time_width=0.7), run_time=1.0)
    cue(scene, t, beat_time(scene, 2) + 4.8)
    scene.play(FadeIn(back), ShowPassingFlash(P.seg(corner, tip, cfg.WHITE, 14), time_width=0.7), run_time=1.0)

    # --- 3. flipped, sign changed ------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(first), FadeOut(second), run_time=0.4)
    transform_y = 2.35
    m1 = eq(r"\frac{1}{2}", cfg.FONT["hero"], cfg.LINE).move_to([SIDE - 1.4, transform_y, 0])
    to = Arrow([SIDE - 0.7, transform_y, 0], [SIDE + 0.5, transform_y, 0],
               buff=0, stroke_color=cfg.WHITE, stroke_width=6, tip_length=0.24)
    m2 = eq(rd.number_tex(R.turned_slope), cfg.FONT["hero"], cfg.LINE2).move_to([SIDE + 1.4, transform_y, 0])
    scene.play(FadeIn(m1), run_time=0.5)
    scene.play(GrowArrow(to), FadeIn(m2), run_time=0.8)
    how = txt("flip it, change the sign", cfg.FONT["small"], cfg.WHITE).move_to([SIDE, 0.3, 0])
    cue(scene, t, beat_time(scene, 3) + 3.4)
    scene.play(FadeIn(how), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) + 6.0)
    prod = boxed(paint(eq([r"\tfrac{1}{2}", r"\times", rf"({rd.number_tex(R.m2)})", "=", rd.number_tex(R.product)], cfg.FONT["title"], cfg.WHITE), {0: cfg.LINE, 2: cfg.LINE2}), cfg.GOLD, 0.28).move_to([SIDE, -1.3, 0])
    scene.play(FadeIn(prod.body, shift=UP * 0.1), Create(prod.frame), run_time=0.9)

    # --- 4. turn the pair: the product stays ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(m1, to, m2, how, prod)), shape.fade_to(0.0), FadeOut(old), mark.fade_to(1.0), run_time=0.5)
    stop(shape)
    scene.remove(shape)
    slope = lambda extra: float(np.clip(pm.TURN.slope(ang() + extra) or 0.0, -99, 99))
    r1 = readout("m_1 =", lambda: slope(0), 2, "", cfg.LINE, size=70).move_to([SIDE, 2.4, 0])
    r2 = readout("m_2 =", lambda: slope(90), 2, "", cfg.LINE2, size=70).move_to([SIDE, 1.2, 0])
    r3 = readout(r"m_1 m_2 =", lambda: slope(0) * slope(90), 2, "", cfg.GOLD, size=78).move_to([SIDE, -0.5, 0])
    scene.play(FadeIn(r1), FadeIn(r2), FadeIn(r3), run_time=0.6)
    scene.play(ang.to(pair, 68), run_time=2.4)
    scene.play(ang.to(pair, 12), run_time=2.6)
    play_in(scene, t, 5, ang.to(pair, 40), run_time=1.4)

    # --- 5. flat and vertical ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stop(r1, r2, r3)
    scene.play(FadeOut(r1), FadeOut(r2), FadeOut(r3), run_time=0.4)
    scene.play(ang.to(pair, 0), run_time=1.3)
    flat = VGroup(txt("flat:", cfg.FONT["body"], cfg.LINE), eq("m = 0", cfg.FONT["section"], cfg.LINE)).arrange(RIGHT, buff=0.3).move_to([SIDE, 2.0, 0])
    vert = VGroup(txt("vertical:", cfg.FONT["body"], cfg.LINE2), txt("no slope", cfg.FONT["body"], cfg.MISS)).arrange(RIGHT, buff=0.3).move_to([SIDE, 0.9, 0])
    scene.play(FadeIn(flat), run_time=0.5)
    still = txt("still perpendicular", cfg.FONT["small"], cfg.ANGLE).move_to([SIDE, -0.3, 0])
    cue(scene, t, beat_time(scene, 5) + 4.0)
    scene.play(FadeIn(still), Indicate(mark, color=cfg.WHITE, scale_factor=1.0), run_time=0.6)
    cue(scene, t, beat_time(scene, 5) + 5.8)
    scene.play(FadeIn(vert), run_time=0.5)
    gone = eq("m_1 m_2", cfg.FONT["title"], cfg.GOLD).move_to([SIDE, -1.8, 0])
    scene.play(FadeIn(gone), run_time=0.4)
    scene.play(Create(strike(gone)), run_time=0.5)
    finish(scene, t)
