"""Scene 16 — Swap the sum for a difference. Two fixed points (rose and orange). A
walker keeps one distance exactly 6 longer than the other: two bars grow
together while the gold piece between their ends stays 6 long, and a magenta
trail opens and never closes. Swapping the points draws the mirror branch:
one hyperbola, two pieces. The vertices are 3 from the centre and the foci 5,
so e = 5/3, bigger than 1.
"""

from manim_scenes.conic_props import *

H = pm.HYP
P = Plane([-3.35, 0.0, 0], 0.47, (-9.2, 9.2), (-7.8, 7.8), grid=False, names=False)
F1, F2 = H.foci
SIDE = 4.5
END = 1.32


class Scene16Difference(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "Swap the sum for a difference")

    # --- 0. two points -------------------------------------------------------------------------------------------------------------
    foci = VGroup(focus_dot(P, F1, cfg.FOCUS2, 0.15), focus_dot(P, F2, cfg.FOCUS, 0.15))
    cue(scene, t, 1.2)
    scene.play(FadeIn(foci), run_time=0.6)
    u = Knob(-END)
    tip = lambda: H.point(u())
    ways = ghost(scene, lambda: VGroup(P.seg(F1, tip(), cfg.FOCUS2, 6), P.seg(F2, tip(), cfg.FOCUS, 6), P.dot(tip(), cfg.WHITE, 0.13)))
    x0, k = SIDE - 2.6, 0.34

    def bars() -> VGroup:
        d1, d2 = H.lengths(u())
        out = length_bars([(d1, 1.5, cfg.FOCUS2), (d2, 0.4, cfg.FOCUS)], x0, k, 0.5)
        extra = length_bars([(d1 - d2, 0.4, cfg.GOLD)], x0 + d2 * k, k, 0.5)
        extra[0].set_fill(opacity=0.25).set_stroke(cfg.GOLD, 4)
        return out.add(extra)
    meter = ghost(scene, bars)
    sum_, diff = txt("sum", cfg.FONT["title"], cfg.MUTED).move_to([SIDE, 1.2, 0]), txt("difference", cfg.FONT["title"], cfg.GOLD).move_to([SIDE, 0.0, 0])
    cue(scene, t, 3.8)
    scene.play(FadeIn(sum_), run_time=0.4)
    line = strike(sum_)
    scene.play(Create(line), run_time=0.4)
    play_in(scene, t, 1, FadeIn(diff), run_time=0.5)

    # --- 1. always six more -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    done = Knob(-END)
    trail = ghost(scene, lambda: P.curve(np.array([H.point(v) for v in np.linspace(-END, max(done(), -END + 1e-3), 120)]), cfg.HYPE, 7))
    scene.play(FadeOut(VGroup(sum_, line, diff)), ways.fade_to(1.0), meter.fade_to(1.0), run_time=0.6)
    six = VGroup(txt("difference", cfg.FONT["body"], cfg.GOLD), eq(f"= {number_tex(H.difference)}", cfg.FONT["section"], cfg.GOLD)).arrange(RIGHT, buff=0.25).move_to([SIDE, -0.9, 0])
    scene.play(FadeIn(six), trail.fade_to(1.0), run_time=0.5)
    play_in(scene, t, 2, u.to(ways, END, rate_func=smooth), done.to(trail, END, rate_func=smooth), run_time=time_left(scene, t, 2) - 0.2)

    # --- 2. the mirror image --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    cue(scene, t, beat_time(scene, 2) + 3.0)
    scene.play(ways.fade_to(0.0), meter.fade_to(0.0), FadeOut(six), run_time=0.4)
    right = P.curve(H.branch(1, END), cfg.HYPE, 7)
    left = P.curve(H.branch(-1, END), cfg.HYPE, 7)
    flip = Knob(1.0)
    turning = ghost(scene, lambda: P.curve(H.branch(1, END) * np.array([flip(), 1.0]), cfg.HYPE, 7))
    turning.alpha = 1.0
    scene.play(flip.to(turning, -1.0, rate_func=smooth), run_time=1.6)
    stop(turning, trail)
    scene.remove(turning, trail)
    scene.add(left, right)
    name = curve_name("hyperbola", [SIDE, 1.2, 0])
    two = txt("two branches, one curve", cfg.FONT["body"], cfg.WHITE)
    fit_width(two, 5.8).move_to([SIDE, 0.2, 0])
    play_in(scene, t, 3, FadeIn(name), FadeIn(two), run_time=0.7)

    # --- 3. three and five ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    vertices = VGroup(P.dot((-H.a, 0), cfg.WHITE, 0.12), P.dot((H.a, 0), cfg.WHITE, 0.12))
    v_name = txt("vertices", cfg.FONT["small"], cfg.WHITE).move_to(P.p(0, 1.2))
    scene.play(FadeOut(VGroup(name, two)), FadeIn(vertices), FadeIn(v_name), run_time=0.6)
    centre = P.dot((0, 0), cfg.MUTED, 0.07)
    a_way = P.seg((0, 0), (H.a, 0), cfg.XC, 9)
    c_way = VGroup(P.seg((0, -1.7), (H.c, -1.7), cfg.FOCUS, 9), P.seg((H.c, -1.7), (H.c, 0), cfg.FOCUS, 3, dashed=5), P.seg((0, -1.7), (0, 0), cfg.MUTED, 3, dashed=5))
    b_x, kk = SIDE - 1.5, 0.72
    rows = VGroup(length_bars([(H.a, 2.2, cfg.XC)], b_x, kk), length_bars([(H.c, 1.2, cfg.FOCUS)], b_x, kk))
    tags = VGroup(eq(f"a = {number_tex(H.a)}", cfg.FONT["body"], cfg.XC).next_to([b_x, 2.2, 0], LEFT, buff=0.25),
                  eq(f"c = {number_tex(H.c)}", cfg.FONT["body"], cfg.FOCUS).next_to([b_x, 1.2, 0], LEFT, buff=0.25))
    cue(scene, t, beat_time(scene, 3) + 3.0)
    scene.play(FadeIn(centre), Create(a_way), FadeIn(rows[0]), FadeIn(tags[0]), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 5.6)
    scene.play(FadeIn(c_way), FadeIn(rows[1]), FadeIn(tags[1]), run_time=0.7)
    ratio = eq(["e", "=", r"{c", r"\over", "a}", "=", rf"{{{number_tex(H.c)}", r"\over", f"{number_tex(H.a)}}}", "> 1"], cfg.FONT["title"])
    paint(ratio, {0: cfg.HYPE, 2: cfg.FOCUS, 4: cfg.XC, 6: cfg.FOCUS, 8: cfg.XC, 9: cfg.HYPE})
    ratio = boxed(ratio, buff=0.3).move_to([SIDE, -1.0, 0])
    cue(scene, t, beat_time(scene, 3) + 8.2)
    scene.play(FadeIn(ratio), run_time=0.7)
    finish(scene, t, fill=lambda left_: [Indicate(ratio.body, color=cfg.WHITE, scale_factor=1.06)])
