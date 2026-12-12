"""Scene 11 — The modulus: how far. A plane large enough for a circle of
radius 5, with chips "distance" and "direction". The gold arrow to 3 + 4i;
its cyan real leg (3) and purple imaginary leg (4) form a right triangle with
a right-angle mark, the arrow as hypotenuse. Pythagoras on the right:
|z| = √(3² + 4²) = √25 = 5, boxed, then the general |z| = √(a² + b²) and the
link z z̄ = |z|². Then a dashed gold circle of radius 5 and four more points
on it — 5, 4 + 3i, −3 + 4i, −5i — each labelled: the same modulus, different
numbers. The trap: "3 + 4i > 4 + 3i ?" in red, struck out, with "no real-number
ordering" and the green comparison |3 + 4i| = |4 + 3i| = 5.
Values from ``complex_models.MODARG``.
"""

from manim_scenes.complex_props import *

M = pm.MODARG
CENTER = np.array([-2.9, -0.3, 0.0])
UNIT = 0.62
PANEL_X = 4.35


class Scene11Modulus(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_plane() -> ComplexPlane:
    return ComplexPlane(CENTER, UNIT, (-5.7, 5.7), (-5.5, 5.4), ticks=(-5,), i_ticks=(-5,), tick_size=30)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "The modulus: how far")
    plane = make_plane()

    # --- 0. two features ---------------------------------------------------------------------------------------------------
    feats = VGroup(chip("distance", cfg.ZVEC, cfg.FONT["body"]), chip("direction", cfg.ANGLE, cfg.FONT["body"]))
    feats.arrange(DOWN, buff=0.35).move_to([PANEL_X, 1.0, 0])
    scene.play(FadeIn(plane.group), run_time=1.0)
    scene.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.1) for f in feats], lag_ratio=0.4), run_time=1.2)

    # --- 1. the right triangle --------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    z_arrow = plane.arrow(M.z, cfg.ZVEC)
    z_tag = cnum(M.z, cfg.FONT["body"]).next_to(plane.p(M.z), UP, buff=0.15)
    legs = plane.legs(M.z)
    a_tag = eq(fx(M.z.real), cfg.FONT["section"], cfg.REAL).next_to(legs[0], DOWN, buff=0.18)
    b_tag = eq(fx(M.z.imag), cfg.FONT["section"], cfg.IMAG).next_to(legs[1], RIGHT, buff=0.18)
    corner = VMobject(stroke_color=cfg.WHITE, stroke_width=3).set_points_as_corners(
        [plane.p(M.z.real - 0.45), plane.p(complex(M.z.real - 0.45, 0.45)), plane.p(complex(M.z.real, 0.45))])
    scene.play(FadeOut(feats[1]), feats[0].animate.move_to([PANEL_X, 2.85, 0]), run_time=0.7)
    scene.add(z_arrow)
    scene.play(z_arrow.grow_in(), FadeIn(z_tag), run_time=1.0)
    scene.play(Create(legs[0]), FadeIn(a_tag), run_time=0.9)
    scene.play(Create(legs[1]), FadeIn(b_tag), run_time=0.9)
    play_in(scene, t, 2, Create(corner), Indicate(z_arrow, color=cfg.ZVEC, scale_factor=1.03), run_time=0.9)

    # --- 2. Pythagoras: |z| = 5 ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    a, b = int(M.z.real), int(M.z.imag)
    pyth = VGroup(eq(rf"|z| = \sqrt{{{a}^2 + {b}^2}}", cfg.FONT["body"], cfg.WHITE),
                  eq(rf"= \sqrt{{{a * a + b * b}}} = {fx(M.modulus)}", cfg.FONT["body"], cfg.ZVEC)).arrange(DOWN, buff=0.3,
                                                                                                     aligned_edge=LEFT)
    pyth.move_to([PANEL_X, 1.55, 0])
    five = eq(fx(M.modulus), cfg.FONT["section"], cfg.ZVEC).move_to(plane.p(M.z / 2) + np.array([-0.45, 0.35, 0]))
    scene.play(FadeOut(feats[0]), FadeIn(pyth[0], shift=UP * 0.1), run_time=0.9)
    scene.play(FadeIn(pyth[1], shift=UP * 0.1), run_time=0.9)
    scene.play(FadeIn(five, scale=1.2), run_time=0.7)
    scene.wait(2.0)
    general = boxed(eq(r"|z| = \sqrt{a^2 + b^2}", cfg.FONT["section"], cfg.RESULT)).move_to([PANEL_X, -0.4, 0])
    name = txt("the modulus", cfg.FONT["small"], cfg.ZVEC).next_to(general, DOWN, buff=0.25)
    play_in(scene, t, 3, FadeIn(general, scale=1.05), FadeIn(name), run_time=1.0)

    # --- 3. z z̄ = |z|² ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    link = eq(r"z\,\bar z = a^2 + b^2 = |z|^2", cfg.FONT["body"], cfg.OUT).move_to([PANEL_X, -2.4, 0])
    fit_width(link, 6.0)
    play_in(scene, t, 4, FadeIn(link, shift=UP * 0.1), run_time=1.0)

    # --- 4. one circle, many numbers -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(pyth, link, legs, a_tag, b_tag, corner, five, name)), run_time=0.6)
    scene.play(general.animate.move_to([PANEL_X, 2.6, 0]), run_time=0.6)
    ring = DashedVMobject(plane.circle(M.modulus, cfg.ZVEC, 3, 0.8), num_dashes=72)
    scene.play(Create(ring), run_time=1.4)
    others = VGroup()
    sides = {5 + 0j: UL, 4 + 3j: RIGHT, -3 + 4j: UL, -5j: RIGHT}
    for w in M.same_circle:
        dot = plane.dot(w, cfg.ZVEC, 0.11)
        tag = cnum(w, cfg.FONT["label"]).next_to(plane.p(w), sides[w], buff=0.14)
        others.add(VGroup(dot, tag))
    scene.play(LaggedStart(*[FadeIn(o, scale=1.2) for o in others], lag_ratio=0.35), run_time=2.0)
    same = eq(rf"|z| = {fx(M.modulus)}\ \text{{for all}}", cfg.FONT["body"], cfg.ZVEC).move_to([PANEL_X, 0.9, 0])
    play_in(scene, t, 5, FadeIn(same, shift=UP * 0.1), run_time=0.8)

    # --- 5. the trap: no order ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    wrong = eq(rf"{ctex(M.z)} > {ctex(M.rival)}\ ?", cfg.FONT["section"], cfg.RED).move_to([PANEL_X, -0.4, 0])
    cut = strike(wrong)
    order = txt("no real-number ordering", cfg.FONT["small"], cfg.RED).move_to([PANEL_X, -1.35, 0])
    sizes = eq(rf"|{ctex(M.z)}| = |{ctex(M.rival)}| = {fx(M.modulus)}", cfg.FONT["body"], cfg.OUT)
    fit_width(sizes, 6.4)
    sizes.move_to([PANEL_X, -2.45, 0])
    scene.play(FadeOut(same), FadeIn(wrong, shift=UP * 0.1), run_time=0.9)
    scene.play(Create(cut), FadeIn(order), run_time=0.9)
    scene.wait(1.5)
    scene.play(FadeIn(sizes, shift=UP * 0.1), run_time=0.9)
    z_arrow.clear_updaters()
    finish(scene, t, fill=lambda s: [Rotate(ring, PI / 6, about_point=plane.p(0), rate_func=linear),
                                     Indicate(others[1], color=cfg.ZVEC, scale_factor=1.2)])
