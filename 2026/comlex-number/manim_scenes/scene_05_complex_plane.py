"""Scene 05 — From a line to a plane. The cyan real line with ticks −4 … 4. A
purple bead labelled i hovers above it, slides along, and finds every spot
taken: each point it passes lights up with its real number, and a red tag
says "every point is a real number". Then a copy of the real line swings a
quarter turn about 0 and becomes the purple imaginary axis with ticks
2i, i, −i, −2i; the bead settles on i. The grid fades in under the axes, the
name "complex plane (Argand plane)" appears and the equation z = a + bi
with a in cyan and b in purple. Worked: 3 + 2i — a cyan leg walks 3 along
the real axis, a purple leg climbs 2, and a gold dot and arrow land on the
point; Re(z) = 3 and Im(z) = 2 appear in their colours on the right. The
trap: "Im(z) = 2i" struck in red beside "Im(z) = 2" with the note "both parts
are real numbers". Last: the real axis glows (b = 0, real), the imaginary
axis glows (a = 0, purely imaginary), and a seeded scatter of gold points
fills the rest of the plane. Values from ``complex_models.PLANE_EXAMPLE``.
"""

from manim_scenes.complex_props import *

Z = pm.PLANE_EXAMPLE
CENTER = np.array([-2.1, -0.35, 0.0])
UNIT = 0.95
PANEL_X = 4.85


class Scene05ComplexPlane(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_plane() -> ComplexPlane:
    return ComplexPlane(CENTER, UNIT, (-4.6, 4.6), (-3.0, 3.0), ticks=(-4, -2, 2, 4), i_ticks=(-2, -1, 1, 2))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "From a line to a plane")
    plane = make_plane()
    real_ticks = VGroup(*plane.ticks[:8])
    imag_ticks = VGroup(*plane.ticks[8:])

    # --- 0. where does i live? ------------------------------------------------------------------------------------------
    scene.play(GrowFromCenter(plane.real_axis), FadeIn(real_ticks), FadeIn(plane.names[0]), run_time=1.2)
    x = ValueTracker(-3.6)
    bead = live(VGroup(), lambda: glow_dot(plane.p(complex(x.get_value(), 0.9)), cfg.IMAG, 0.14))
    bead_tag = live(VMobject(), lambda: eq("i", cfg.FONT["section"], cfg.IMAG).move_to(
        plane.p(complex(x.get_value(), 0.9)) + UP * 0.55))
    spot = live(VGroup(), lambda: glow_dot(plane.p(x.get_value()), cfg.REAL, 0.1))
    taken = live(VMobject(), lambda: eq(fx(x.get_value(), 1), cfg.FONT["small"], cfg.REAL).move_to(
        plane.p(x.get_value()) + DOWN * 1.05))
    scene.play(FadeIn(bead), FadeIn(bead_tag), FadeIn(spot), FadeIn(taken), run_time=0.8)
    scene.play(x.animate.set_value(3.6), run_time=5.0, rate_func=there_and_back_with_pause)
    every = txt("every point is already a real number", cfg.FONT["small"], cfg.RED).move_to([PANEL_X - 1.0, 2.75, 0])
    play_in(scene, t, 1, FadeIn(every, shift=DOWN * 0.1), x.animate.set_value(0.0), run_time=1.6)

    # --- 1. a second direction ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    for m in (spot, taken):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(spot, taken, every)), run_time=0.5)
    swing = Line(plane.p(-3.0), plane.p(3.0), stroke_color=cfg.REAL, stroke_width=4)
    scene.play(Create(swing), run_time=0.6)
    scene.play(Rotate(swing, PI / 2, about_point=plane.p(0)), swing.animate.set_color(cfg.IMAG), run_time=1.6)
    scene.play(FadeOut(swing), GrowFromCenter(plane.imag_axis), FadeIn(imag_ticks), FadeIn(plane.names[1]),
               run_time=1.0)
    perp = Square(side_length=0.3, stroke_color=cfg.WHITE, stroke_width=3).move_to(plane.p(0.16 + 0.16j))
    scene.play(Create(perp), run_time=0.5)
    for m in (bead, bead_tag):
        m.clear_updaters()
    settled = VGroup(bead, bead_tag)
    play_in(scene, t, 2, settled.animate.shift(plane.p(1j) - plane.p(0.9j)), run_time=1.2)

    # --- 2. the complex plane; z = a + bi ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    name = VGroup(txt("the complex plane", cfg.FONT["body"], cfg.ZVEC),
                  txt("(the Argand plane)", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15)
    name.move_to([PANEL_X, 2.55, 0])
    form = eq(["z", "=", "a", "+", "b", "i"], cfg.FONT["section"], cfg.WHITE).move_to([PANEL_X, 1.05, 0])
    paint(form, {0: cfg.ZVEC, 2: cfg.REAL, 4: cfg.IMAG, 5: cfg.IMAG})
    scene.play(FadeIn(plane.grid), FadeOut(VGroup(perp, settled)), run_time=1.0)
    scene.play(FadeIn(name, shift=DOWN * 0.1), run_time=0.8)
    play_in(scene, t, 3, Write(form), run_time=1.2)

    # --- 3. walk to 3 + 2i ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    legs = plane.legs(Z)
    z_dot = plane.dot(Z, cfg.ZVEC, 0.13)
    z_arrow = plane.arrow(Z, cfg.ZVEC)
    z_tag = cnum(Z, cfg.FONT["body"]).next_to(plane.p(Z), UR, buff=0.12)
    a_tag = eq(fx(Z.real), cfg.FONT["label"], cfg.REAL).next_to(legs[0], DOWN, buff=0.62)
    b_tag = eq(fx(Z.imag), cfg.FONT["label"], cfg.IMAG).next_to(legs[1], RIGHT, buff=0.2)
    scene.play(Create(legs[0]), FadeIn(a_tag), run_time=1.4)
    scene.play(Create(legs[1]), FadeIn(b_tag), run_time=1.2)
    scene.add(z_arrow)
    scene.play(FadeIn(z_dot, scale=1.4), z_arrow.grow_in(), FadeIn(z_tag), run_time=1.0)
    parts = VGroup(eq(["\\mathrm{Re}(z)", "=", fx(Z.real)], cfg.FONT["section"], cfg.REAL),
                   eq(["\\mathrm{Im}(z)", "=", fx(Z.imag)], cfg.FONT["section"], cfg.IMAG)).arrange(DOWN, buff=0.4,
                                                                                                aligned_edge=LEFT)
    parts.move_to([PANEL_X, -0.75, 0])
    scene.play(FadeIn(parts[0], shift=LEFT * 0.1), run_time=0.8)
    play_in(scene, t, 4, FadeIn(parts[1], shift=LEFT * 0.1), run_time=0.8)

    # --- 4. the trap: Im(z) is 2, not 2i ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    wrong = eq(rf"\mathrm{{Im}}(z) = {fx(Z.imag)}i", cfg.FONT["body"], cfg.RED).move_to([PANEL_X, -2.35, 0])
    cut = strike(wrong)
    note = txt("both parts are real numbers", cfg.FONT["small"], cfg.OUT).move_to([PANEL_X, -3.15, 0])
    scene.play(FadeIn(wrong, shift=UP * 0.1), run_time=0.8)
    scene.play(Create(cut), Indicate(parts[1], color=cfg.OUT), run_time=1.0)
    play_in(scene, t, 5, FadeIn(note, shift=UP * 0.1), run_time=0.8)

    # --- 5. real axis, imaginary axis, everything else --------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(wrong, cut, note, parts, legs, a_tag, b_tag)), run_time=0.6)
    real_glow = Line(plane.p(-4.6), plane.p(4.6), stroke_color=cfg.REAL, stroke_width=12, stroke_opacity=0.45)
    imag_glow = Line(plane.p(-3j), plane.p(3j), stroke_color=cfg.IMAG, stroke_width=12, stroke_opacity=0.45)
    real_note = eq(r"b = 0:\ \text{real}", cfg.FONT["body"], cfg.REAL).move_to([PANEL_X, -0.55, 0])
    imag_note = eq(r"a = 0:\ \text{purely imaginary}", cfg.FONT["body"], cfg.IMAG).move_to([PANEL_X, -1.55, 0])
    fit_width(imag_note, 5.6)
    scene.play(Create(real_glow), FadeIn(real_note), run_time=1.0)
    scene.play(Create(imag_glow), FadeIn(imag_note), run_time=1.0)
    rng = np.random.default_rng(cfg.SEED + 5)
    cloud = VGroup(*[glow_dot(plane.p(complex(rng.uniform(-4.3, 4.3), rng.uniform(-2.8, 2.8))), cfg.ZVEC, 0.06, reach=2.2)
                     for _ in range(46)])
    rest = txt("everything else: the plane", cfg.FONT["small"], cfg.ZVEC).move_to([PANEL_X, -2.55, 0])
    scene.play(LaggedStart(*[FadeIn(d, scale=1.5) for d in cloud], lag_ratio=0.05), FadeIn(rest), run_time=2.2)
    z_arrow.clear_updaters()
    finish(scene, t, fill=lambda s: [Indicate(z_dot, color=cfg.ZVEC, scale_factor=1.5),
                                     real_glow.animate(rate_func=there_and_back).set_stroke(opacity=0.8),
                                     imag_glow.animate(rate_func=there_and_back).set_stroke(opacity=0.8)])
