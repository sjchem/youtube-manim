"""Scene 12 — Two pins and a string. A golden circle stretches into a cyan ellipse
and its centre splits into two foci (orange and rose). Part 1's pins and loose
string return: a pencil runs round while a two-coloured bar, drawn to the
same scale under the curve, changes its split but never its length, 10. The
long way across is laid on that bar: 2a = 10. The short way across is 2b. At
the top of the curve the string makes a 3-4-5 triangle: b = 3.
"""

from manim_scenes.conic_props import *

E = pm.ELL
P = Plane([-2.75, 0.45, 0], 0.92, (-5.4, 5.4), (-3.4, 3.4), grid=False, names=False)
SIDE = 5.0
BAR_Y = -3.3


class Scene12String(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "Two pins and a string")

    # --- 0. the centre splits -------------------------------------------------------------------------------------------------
    a, b = Knob(3.0), Knob(3.0)
    now = lambda: pm.Ellipse(a(), b())
    F1, F2 = E.foci

    def shape() -> VGroup:
        e = now()
        return VGroup(P.curve(e.points(), hue(e.e)), focus_dot(P, e.foci[0], cfg.FOCUS2), focus_dot(P, e.foci[1], cfg.FOCUS))
    curve = ghost(scene, shape)
    scene.play(curve.fade_to(1.0), run_time=0.8)
    cue(scene, t, 2.0)
    scene.play(a.to(curve, E.a), run_time=3.4)
    word = txt("two foci", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 1.0, 0])
    cue(scene, t, 7.2)
    play_in(scene, t, 1, FadeIn(word), run_time=0.6)

    # --- 1. the string -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    u = Knob(0.9)
    tip = lambda: E.point(u())
    string = ghost(scene, lambda: VGroup(P.seg(F1, tip(), cfg.FOCUS2, 7), P.seg(F2, tip(), cfg.FOCUS, 7), pencil(0.95).shift(P.p(tip()))))
    bar = ghost(scene, lambda: split_bar(*E.lengths(u()), E.total, [P.origin[0], BAR_Y, 0], E.total * P.unit))
    pins = VGroup(push_pin(P.p(F1), cfg.FOCUS2), push_pin(P.p(F2), cfg.FOCUS))
    scene.play(FadeOut(word), FadeIn(pins), run_time=0.5)
    scene.play(string.fade_to(1.0), bar.fade_to(1.0), run_time=0.6)
    total = VGroup(txt("sum", cfg.FONT["section"], cfg.WHITE), eq(number_tex(E.total), 76, cfg.GOLD)).arrange(DOWN, buff=0.3).move_to([SIDE, 0.6, 0])
    scene.play(u.to(string, 0.9 + PI, rate_func=smooth), run_time=4.6)
    scene.play(FadeIn(total), run_time=0.5)
    play_in(scene, t, 2, u.to(string, 0.9 + TAU, rate_func=smooth), run_time=time_left(scene, t, 2) - 0.1)

    # --- 2. two axes ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(string.fade_to(0.0), FadeOut(total), FadeOut(pins), run_time=0.4)
    major = P.seg((-E.a, 0), (E.a, 0), cfg.XC, 8)
    minor = P.seg((0, -E.b), (0, E.b), cfg.YC, 8)
    big = VGroup(txt("major axis", cfg.FONT["body"], cfg.XC), eq(f"2a = {number_tex(2 * E.a)}", cfg.FONT["section"], cfg.XC)).arrange(DOWN, buff=0.22).move_to([SIDE, 1.7, 0])
    small = VGroup(txt("minor axis", cfg.FONT["body"], cfg.YC), eq("2b", cfg.FONT["section"], cfg.YC)).arrange(DOWN, buff=0.22).move_to([SIDE, -0.6, 0])
    scene.play(Create(major), FadeIn(big[0]), run_time=0.9)
    cue(scene, t, beat_time(scene, 2) + 3.6)
    copy = major.copy()
    scene.play(copy.animate.shift(UP * (BAR_Y + 0.5 - P.origin[1])), FadeIn(big[1]), run_time=1.3)
    cue(scene, t, beat_time(scene, 2) + 6.6)
    scene.play(Create(minor), FadeIn(small[0]), run_time=0.8)
    play_in(scene, t, 3, FadeIn(small[1]), run_time=0.5)

    # --- 3. three, four, five ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    u.value = 0.6
    scene.play(FadeOut(VGroup(major, minor, copy, big, small)), string.fade_to(1.0), FadeIn(pins), run_time=0.5)
    scene.play(u.to(string, PI / 2), run_time=1.3)
    top = (0, E.b)
    half = E.lengths(PI / 2)[1]
    n = lambda v, at, color, side, buff=0.2: eq(number_tex(v), cfg.FONT["section"], color).next_to(P.p(at), side, buff=buff)
    five = VGroup(n(half, (F1[0] / 2, E.b / 2), cfg.FOCUS2, UL, 0.12), n(half, (F2[0] / 2, E.b / 2), cfg.FOCUS, UR, 0.12))
    scene.play(FadeIn(five), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) + 4.2)
    base = P.seg((0, 0), F2, cfg.XC, 8)
    scene.play(Create(base), FadeIn(n(E.c, (E.c / 2, 0), cfg.XC, DOWN)), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 6.0)
    face = Polygon(P.p(0, 0), P.p(F2), P.p(top), stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.14)
    up = P.seg((0, 0), top, cfg.YC, 8)
    scene.play(FadeIn(face), Create(up), FadeIn(right_angle(P.p(0, 0), RIGHT, UP, 0.28)), FadeIn(n(E.b, (0, E.b / 2.4), cfg.YC, LEFT)), run_time=0.8)
    result = boxed(eq(["b^2", "+", "c^2", "=", "a^2"], cfg.FONT["title"]), buff=0.3)
    paint(result.body, {0: cfg.YC, 2: cfg.XC, 4: cfg.FOCUS})
    result.move_to([SIDE, 1.2, 0])
    cue(scene, t, beat_time(scene, 3) + 10.4)
    scene.play(FadeIn(result), run_time=0.7)
    check = eq(f"{number_tex(E.b ** 2)} + {number_tex(E.c ** 2)} = {number_tex(E.a ** 2)}", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, -0.4, 0])
    scene.play(FadeIn(check), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(result.body, color=cfg.WHITE, scale_factor=1.06)])
