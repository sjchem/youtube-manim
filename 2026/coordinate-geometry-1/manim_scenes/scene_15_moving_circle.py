"""Scene 15 — Moving the circle. The circle leaves the origin and stops with its
centre at (h, k); its string is still r. A triangle is drawn from the new
centre: across x − h, up y − k, and the boxed rule
(x − h)² + (y − k)² = r² follows. Three knobs then move it: h sideways, k up and
down, r in size. Challenge: (x − 2)² + (y + 1)² = 9, with a countdown. The
circle lands at (2, −1); y + 1 is rewritten as y − (−1), and the radius is a
ticked 3 beside a crossed-out 9.
"""

from manim_scenes.lesson_flow import *

GOAL = pm.HIDDEN.circle            # (2, −1), radius 3: the same circle returns in disguise in scene 16
P = Plane([-3.75, -0.15, 0], 0.8, (-4.6, 5.3), (-4.2, 3.7))
SIDE = 4.5
START = (2.0, 1.0, 2.2)


class Scene15MovingCircle(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "Moving the circle")
    h, k, r = Knob(0.0), Knob(0.0), Knob(START[2])
    now = lambda: pm.Circle(h(), k(), r())
    aim = 0.62

    # --- 0. a new centre, the same rule ------------------------------------------------------------------------------------------
    ring = ghost(scene, lambda: VGroup(P.circle(now(), cfg.CIRC, 6.5), P.dot(now().centre, cfg.SPECIAL, 0.12)))
    string = ghost(scene, lambda: P.seg(now().centre, now().point(aim), cfg.CIRC, 6))
    scene.play(FadeIn(P.group), ring.fade_to(1.0), run_time=0.8)
    scene.play(string.fade_to(1.0), run_time=0.4)
    scene.play(h.to(ring, START[0]), k.to(ring, START[1]), run_time=1.8)
    centre = eq(r"(h,\,k)", cfg.FONT["small"], cfg.SPECIAL).move_to(P.p(START[:2]) + 0.62 * LEFT + 0.39 * UP)
    r_name = eq("r", cfg.FONT["section"], cfg.CIRC).next_to(P.p((START[0] + now().point(aim)[0]) / 2, (START[1] + now().point(aim)[1]) / 2), UL, buff=0.08)
    scene.play(FadeIn(centre), run_time=0.5)
    play_in(scene, t, 1, FadeIn(r_name), run_time=0.5)

    # --- 1. measure from the centre ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    tip = now().point(aim)
    tri = legs(P, START[:2], tip, 8, 0.14)
    scene.wait(0.4)
    scene.play(FadeIn(tri.fill), Create(tri.run), run_time=0.7)
    across = eq("x - h", cfg.FONT["body"], cfg.XC).next_to(P.p((START[0] + tip[0]) / 2, START[1]), DOWN, buff=0.2)
    up = eq("y - k", cfg.FONT["body"], cfg.YC).next_to(P.p(tip[0], (START[1] + tip[1]) / 2), RIGHT, buff=0.45)
    cue(scene, t, beat_time(scene, 1) + 1.9)
    scene.play(FadeIn(across), run_time=0.5)
    scene.play(Create(tri.rise), FadeIn(up), run_time=0.7)
    rule = paint(eq(["(x - h)^2", "+", "(y - k)^2", "=", "r^2"], cfg.FONT["section"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC, 4: cfg.CIRC})
    box = boxed(rule, cfg.GOLD, 0.26)
    fit_width(box, 5.9).move_to([SIDE, 2.4, 0])
    play_in(scene, t, 2, FadeIn(box.body, shift=UP * 0.1), Create(box.frame), run_time=0.8)

    # --- 2. three knobs ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(tri, across, up, centre, r_name)), run_time=0.4)
    sh, sk, sr = ghost(scene, slider("h", h, -3, 3, cfg.XC, [4.4, 0.6, 0]), slider("k", k, -3, 3, cfg.YC, [4.4, -0.8, 0]), slider("r", r, 0, 3.5, cfg.CIRC, [4.4, -2.2, 0]))
    scene.play(sh.fade_to(1.0), run_time=0.3)
    scene.play(h.to(ring, -2.0), run_time=1.2)
    scene.play(h.to(ring, 1.4), sk.fade_to(1.0, rate_func=late(0.3)), run_time=1.1)
    scene.play(k.to(ring, -1.6), run_time=1.1)
    scene.play(k.to(ring, 0.6), sr.fade_to(1.0, rate_func=late(0.3)), run_time=1.1)
    scene.play(r.to(ring, 0.8), run_time=1.0)
    play_in(scene, t, 3, r.to(ring, 2.9), run_time=1.2)

    # --- 3. your turn ---------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(ring.fade_to(0.0), string.fade_to(0.0), sh.fade_to(0.0), sk.fade_to(0.0), sr.fade_to(0.0), FadeOut(box), run_time=0.5)
    quiz = paint(eq([rf"(x {rd.signed_tex(-GOAL.h)})^2", "+", rf"(y {rd.signed_tex(-GOAL.k)})^2", "=", rd.number_tex(GOAL.r ** 2)], cfg.FONT["section"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC, 4: cfg.CIRC})
    fit_width(quiz, 6.0).move_to([SIDE, 2.6, 0])
    scene.play(FadeIn(quiz), run_time=0.7)
    ask = VGroup(txt("centre?", cfg.FONT["section"], cfg.SPECIAL), txt("radius?", cfg.FONT["section"], cfg.CIRC)).arrange(RIGHT, buff=0.7).move_to([SIDE, 1.2, 0])
    cue(scene, t, beat_time(scene, 3) + 5.4)
    scene.play(FadeIn(ask), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) - 3.4)
    countdown(scene, [SIDE, -0.5, 0], 3)

    # --- 4. mind the signs -------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ask), run_time=0.3)
    h.value, k.value, r.value = GOAL.h, GOAL.k, 0.05
    where = P.tag(GOAL.centre, side=DOWN, color=cfg.SPECIAL, size=cfg.FONT["body"], buff=0.24)
    scene.play(ring.fade_to(1.0), FadeIn(where), run_time=0.5)
    scene.play(r.to(ring, GOAL.r), run_time=1.2)
    sign = paint(eq([rf"y {rd.signed_tex(-GOAL.k)}", "=", "y - ", rf"({rd.number_tex(GOAL.k)})"], cfg.FONT["section"], cfg.YC), {1: cfg.WHITE, 3: cfg.SPECIAL}).move_to([SIDE, 1.1, 0])
    cue(scene, t, beat_time(scene, 4) + 3.0)
    scene.play(FadeIn(sign, shift=UP * 0.1), run_time=0.7)
    good = VGroup(eq(["r", "=", rd.number_tex(GOAL.r)], cfg.FONT["title"], cfg.CIRC), verdict(True, 0.3)).arrange(RIGHT, buff=0.3).move_to([SIDE, -0.5, 0])
    bad = eq(["r", "=", rd.number_tex(GOAL.r ** 2)], cfg.FONT["section"], cfg.MUTED).move_to([SIDE, -1.8, 0])
    cue(scene, t, beat_time(scene, 4) + 6.2)
    string2 = ghost(scene, lambda: P.seg(GOAL.centre, GOAL.point(aim), cfg.CIRC, 6))
    scene.play(FadeIn(good), string2.fade_to(1.0), run_time=0.6)
    scene.play(FadeIn(bad), run_time=0.4)
    scene.play(Create(strike(bad)), run_time=0.4)
    finish(scene, t, fill=lambda rest: [Indicate(good[0], color=cfg.GOLD)])
