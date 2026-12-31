"""Scene 05 — Slide it, then halve it. The 3-4-5 triangle lies on the plane with
colour-coded endpoints A and B, live addresses beside the plane, and a gold readout d = 5. It slides down-left, then
further left, then home: every address changes, the triangle and the 5 do not.
Then the walk is reversed: the arrows run from B to A, −4 and −3, and
(−4)² + (−3)² = 25 still gives 5. Two friends appear at A and B: "where should
they meet?", with a countdown. They walk toward each other along the gold path
and meet at a magenta point: half of the 4 across, half of the 3 up. Its address
is (3, 2.5), and the average formula is boxed as the midpoint.
"""

from manim_scenes.lesson_flow import *

C = pm.CITY
P = Plane([-2.7, -0.55, 0], 0.8, (-5, 6), (-4, 4), x_ticks=(), y_ticks=())
SIDE = 5.2


class Scene05Midpoint(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "Slide it, then halve it")

    # --- 0. slide: only the differences matter -------------------------------------------------------------------------
    ox, oy = Knob(0.0), Knob(0.0)
    a = lambda: (C.a[0] + ox(), C.a[1] + oy())
    b = lambda: (C.b[0] + ox(), C.b[1] + oy())
    shape = ghost(scene, lambda: VGroup(legs(P, a(), b(), 7), P.seg(a(), b(), cfg.GOLD, 8),
                                        right_angle(P.p(b()[0], a()[1]), LEFT, UP, 0.22),
                                        P.dot(a(), cfg.XC), P.dot(b(), cfg.YC)))
    a_read = coord_tag(P, a, size=42)
    b_read = coord_tag(P, b, size=42)
    ta, tb = ghost(scene, lambda: a_read().move_to([SIDE + 0.35, 0.20, 0]),
                   lambda: b_read().move_to([SIDE + 0.35, -0.64, 0]))
    names = VGroup(eq("A", cfg.FONT["body"], cfg.XC).move_to([SIDE - 1.15, 0.20, 0]),
                   eq("B", cfg.FONT["body"], cfg.YC).move_to([SIDE - 1.15, -0.64, 0]))
    d_live = readout("d =", lambda: pm.distance(a(), b()), 0, "", cfg.GOLD, size=70).move_to([SIDE, 1.6, 0])
    scene.play(FadeIn(P.group), shape.fade_to(1.0), ta.fade_to(1.0), tb.fade_to(1.0), run_time=0.9)
    scene.play(FadeIn(d_live), FadeIn(names), run_time=0.4)
    for sx, sy in C.slides:
        scene.play(ox.to(shape, sx), oy.to(shape, sy), run_time=1.7)
        scene.wait(0.35)
    same = txt("same triangle", cfg.FONT["small"], cfg.MUTED).move_to([SIDE, -1.65, 0])
    play_in(scene, t, 1, FadeIn(same), run_time=0.4)

    # --- 1. backwards: the squares do not mind ---------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(same), run_time=0.3)
    back1 = VecArrow(P.p(C.b), P.p(C.a[0], C.b[1]), cfg.XC, width=0.09)
    back2 = VecArrow(P.p(C.a[0], C.b[1]), P.p(C.a), cfg.YC, width=0.09)
    scene.add(back1)
    scene.play(ta.fade_to(0.0), tb.fade_to(0.0), FadeOut(names), back1.grow_in(), run_time=0.8)
    m4 = eq(rd.number_tex(-C.dx), cfg.FONT["body"], cfg.XC).next_to(P.p(C.mid[0], C.b[1]), UP, buff=0.22)
    scene.add(back2)
    scene.play(FadeIn(m4), back2.grow_in(), run_time=0.8)
    m3 = eq(rd.number_tex(-C.dy), cfg.FONT["body"], cfg.YC).next_to(P.p(C.a[0], C.mid[1] + 0.4), RIGHT, buff=0.2)
    scene.play(FadeIn(m3), run_time=0.4)
    check = paint(eq([rf"({rd.number_tex(-C.dx)})^2", "+", rf"({rd.number_tex(-C.dy)})^2", "=", rd.number_tex(C.d ** 2)], cfg.FONT["body"], cfg.WHITE),
                  {0: cfg.XC, 2: cfg.YC, 4: cfg.GOLD})
    fit_width(check, 5.0).move_to([SIDE, 0.0, 0])
    scene.play(FadeIn(check, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 2, Indicate(d_live[1], color=cfg.WHITE), run_time=0.8)

    # --- 2. two friends: predict -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    stop(d_live)
    scene.play(FadeOut(back1), FadeOut(back2), FadeOut(m4), FadeOut(m3), FadeOut(check), FadeOut(d_live), run_time=0.5)
    walk = Knob(0.0)
    pa = lambda: P.p(C.a) + (P.p(C.mid) - P.p(C.a)) * walk()
    pb = lambda: P.p(C.b) + (P.p(C.mid) - P.p(C.b)) * walk()
    one, two = ghost(scene, lambda: friend(cfg.TEAL, 1.25).shift(pa()), lambda: friend(cfg.ROSE, 1.25).shift(pb()))
    scene.play(one.fade_to(1.0), two.fade_to(1.0), run_time=0.6)
    ask = txt("where to meet?", cfg.FONT["body"], cfg.WHITE).move_to([SIDE, 1.7, 0])
    scene.play(FadeIn(ask), run_time=0.4)
    countdown(scene, [SIDE, 0.0, 0], 3)
    play_in(scene, t, 3, FadeOut(ask), run_time=0.3)

    # --- 3. halfway across, halfway up -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    half = VGroup(P.seg((C.mid[0], C.a[1]), C.mid, cfg.WHITE, 3, dashed=9, opacity=0.8), P.seg((C.b[0], C.mid[1]), C.mid, cfg.WHITE, 3, dashed=12, opacity=0.8))
    ticks = VGroup(*[Line(P.p(x, C.a[1]) + DOWN * 0.12, P.p(x, C.a[1]) + UP * 0.12, stroke_color=cfg.XC, stroke_width=5) for x in (C.mid[0],)],
                   Line(P.p(C.b[0], C.mid[1]) + LEFT * 0.12, P.p(C.b[0], C.mid[1]) + RIGHT * 0.12, stroke_color=cfg.YC, stroke_width=5))
    scene.play(walk.to(one, 1.0), run_time=1.6)
    scene.play(Create(half), FadeIn(ticks), one.fade_to(0.0), two.fade_to(0.0), run_time=0.7)
    spot = P.dot(C.mid, cfg.SPECIAL, 0.13)
    where = paint(eq(["M", "=", rd.point_tex(C.mid)], cfg.FONT["section"], cfg.WHITE), {0: cfg.SPECIAL}).move_to([SIDE, 1.7, 0])
    play_in(scene, t, 4, FadeIn(spot, scale=2), Flash(P.p(C.mid), color=cfg.SPECIAL), FadeIn(where), run_time=0.8)

    # --- 4. the average ------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    form = paint(eq(["(", r"\tfrac{x_1+x_2}{2}", r",\ ", r"\tfrac{y_1+y_2}{2}", ")"], cfg.FONT["section"], cfg.WHITE), {1: cfg.XC, 3: cfg.YC})
    fit_width(form, 4.6)
    box = boxed(form, cfg.GOLD, 0.26).move_to([SIDE, 0.0, 0])
    scene.play(FadeIn(box.body, shift=UP * 0.1), run_time=0.8)
    scene.play(Create(box.frame), run_time=0.6)
    name = result_label("midpoint", cfg.SPECIAL, cfg.FONT["title"]).move_to([SIDE, -1.75, 0])
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(spot, color=cfg.SPECIAL, scale_factor=1.3, rate_func=there_and_back)])
