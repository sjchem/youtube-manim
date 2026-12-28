"""Scene 14 — The equation of an ellipse. A golden circle of radius 5 with
x²/25 + y²/25 = 1. Every height is squashed from 5 to 3, the number under y²
runs from 25 to 9 with it, and the curve is a cyan ellipse; the general form
x²/a² + y²/b² = 1 is boxed. Two bars compare c = 4 with a = 5: e = 0.8. With a
held fixed, e runs down to 0 (a circle) and then up towards 1: the ellipse
flattens into a line segment, not a parabola. Letting the size grow as well
opens the green parabola.
"""

from manim_scenes.conic_props import *

E = pm.ELL
P = Plane([-3.35, -0.5, 0], 0.63, (-5.5, 5.5), (-5.0, 5.0), grid=True)
SIDE = 4.5


class Scene14EllipseEquation(Scene):
    def construct(self) -> None:
        play_scene(self)


def flat_hue(e: float) -> str:
    """With a held fixed the curve stays an ellipse, however close e comes to 1."""
    return hue(min(e, 0.9))


def fractions(under_y: str, color_y: str = cfg.YC) -> MathTex:
    line = eq([r"{x^2", r"\over", f"{number_tex(E.a ** 2)}}}", "+", r"{y^2", r"\over", under_y + "}", "=", "1"], 76)
    return paint(line, {0: cfg.XC, 2: cfg.XC, 4: color_y, 6: color_y}).move_to([SIDE, 1.7, 0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "The equation of an ellipse")
    b = Knob(E.a)
    now = {"curve": lambda: pm.Ellipse(E.a, max(b(), 1e-3))}
    spokes = np.linspace(-4.6, 4.6, 13)

    def picture() -> VGroup:
        e = now["curve"]()
        out = VGroup()
        for x in spokes:
            y = e.b * np.sqrt(1 - (x / e.a) ** 2)
            out.add(P.seg((x, -y), (x, y), cfg.YC, 2.6, opacity=0.4))
        return out.add(P.curve(e.points(), flat_hue(e.e)))
    view = ghost(scene, picture)
    scene.play(FadeIn(P.group), view.fade_to(1.0), run_time=0.8)

    # --- 0. a circle, as two fractions ---------------------------------------------------------------------------------------------
    first = fractions(number_tex(E.a ** 2))
    radius = VGroup(P.seg((0, 0), (E.a, 0), cfg.XC, 7), eq(number_tex(E.a), cfg.FONT["section"], cfg.XC).next_to(P.p(E.a / 2, 0), DOWN, buff=0.2))
    cue(scene, t, 3.0)
    scene.play(Create(radius[0]), FadeIn(radius[1]), run_time=0.7)
    cue(scene, t, 5.6)
    scene.play(FadeIn(first), run_time=0.7)

    # --- 1. squash ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    place = first[6].get_center()
    scene.play(FadeOut(radius), FadeOut(first[6]), run_time=0.35)

    def under() -> VGroup:
        """The number under y²: the square of the height, live."""
        return VGroup(DecimalNumber(b() ** 2, num_decimal_places=0, font_size=76 * MATH_SCALE, color=cfg.YC).move_to(place))
    number = ghost(scene, under)
    scene.play(number.fade_to(1.0), run_time=0.25)
    cue(scene, t, beat_time(scene, 1) + 1.6)
    scene.play(b.to(view, E.b, rate_func=smooth), run_time=3.4)
    general = eq([r"{x^2", r"\over", "a^2}", "+", r"{y^2", r"\over", "b^2}", "=", "1"], 76)
    paint(general, {0: cfg.XC, 2: cfg.XC, 4: cfg.YC, 6: cfg.YC})
    general = boxed(general, buff=0.3).move_to([SIDE, -1.35, 0])
    cue(scene, t, beat_time(scene, 1) + 7.6)
    scene.play(FadeIn(general, scale=1.05), run_time=0.8)

    # --- 2. how stretched? ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    stop(number)
    scene.play(FadeOut(VGroup(*[first[i] for i in range(9) if i != 6])), FadeOut(number), run_time=0.35)
    scene.play(general.animate.scale(0.82).move_to([SIDE, 2.9, 0]), run_time=0.6)
    foci = VGroup(focus_dot(P, E.foci[0], cfg.FOCUS2), focus_dot(P, E.foci[1], cfg.FOCUS))
    c_seg = P.seg((0, 0), E.foci[1], cfg.FOCUS, 9)
    a_seg = P.seg((0, 0), (-E.a, 0), cfg.XC, 9)
    scene.play(FadeIn(foci), Create(c_seg), run_time=0.8)
    scene.play(Create(a_seg), run_time=0.6)
    k, x0 = 0.72, SIDE - 1.7
    bars = VGroup(length_bars([(E.c, 1.1, cfg.FOCUS)], x0, k), length_bars([(E.a, 0.3, cfg.XC)], x0, k))
    tags = VGroup(eq(f"c = {number_tex(E.c)}", cfg.FONT["body"], cfg.FOCUS).next_to([x0, 1.1, 0], LEFT, buff=0.2),
                  eq(f"a = {number_tex(E.a)}", cfg.FONT["body"], cfg.XC).next_to([x0, 0.3, 0], LEFT, buff=0.2))
    scene.play(FadeIn(bars), FadeIn(tags), run_time=0.7)
    ratio = eq(["e", "=", r"{c", r"\over", "a}", "=", rf"{{{number_tex(E.c)}", r"\over", f"{number_tex(E.a)}}}", "=", fixed(E.e, 1)], cfg.FONT["title"])
    paint(ratio, {0: cfg.ELLI, 2: cfg.FOCUS, 4: cfg.XC, 6: cfg.FOCUS, 8: cfg.XC, 10: cfg.ELLI}).move_to([SIDE, -1.3, 0])
    cue(scene, t, beat_time(scene, 2) + 5.2)
    scene.play(FadeIn(ratio), run_time=0.8)

    # --- 3. down to zero ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    e = Knob(E.e)
    now["curve"] = lambda: pm.Ellipse.fixed_a(E.a, e())
    live_foci = ghost(scene, lambda: VGroup(focus_dot(P, now["curve"]().foci[0], cfg.FOCUS2), focus_dot(P, now["curve"]().foci[1], cfg.FOCUS)))
    live_foci.alpha = 1.0
    scene.remove(foci)
    readout_ = ghost(scene, e_readout(e, [SIDE - 1.9, 0.6, 0], decimals=3, size=96, color=flat_hue))
    held = txt("a stays fixed", cfg.FONT["body"], cfg.XC).move_to([SIDE, -0.8, 0])
    scene.play(FadeOut(VGroup(bars, tags, ratio, c_seg, a_seg, general)), run_time=0.35)
    scene.play(readout_.fade_to(1.0), FadeIn(held), run_time=0.45)
    play_in(scene, t, 4, e.to(view, 0.0), run_time=3.4)

    # --- 4. up towards one ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(e.to(view, 0.999, rate_func=smooth), run_time=4.0)
    no = VGroup(cross_mark(0.24), txt("not a parabola", cfg.FONT["body"], cfg.PARA)).arrange(RIGHT, buff=0.3).move_to([SIDE, -2.0, 0])
    cue(scene, t, beat_time(scene, 4) + 5.6)
    scene.play(FadeIn(no), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 7.4)
    # the size grows: focus and directrix hold still instead of a
    grow = Knob(0.8)
    walk = lambda: pm.Focal(grow(), 2.2, -3.6)
    growing = ghost(scene, lambda: VGroup(focal_curve(P, walk()), focus_dot(P, walk().focus)))
    grown = ghost(scene, e_readout(grow, [SIDE - 1.65, 0.6, 0], size=96))
    more = txt("size grows too", cfg.FONT["body"], cfg.WHITE).move_to([SIDE, -0.8, 0])
    scene.play(view.fade_to(0.0), live_foci.fade_to(0.0), readout_.fade_to(0.0), FadeOut(held), FadeOut(no), run_time=0.4)
    scene.play(growing.fade_to(1.0), grown.fade_to(1.0), FadeIn(more), run_time=0.4)
    finish(scene, t, fill=lambda left: [grow.to(growing, 1.0, rate_func=smooth)])
