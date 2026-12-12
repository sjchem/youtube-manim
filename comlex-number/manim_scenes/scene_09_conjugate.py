"""Scene 09 — The conjugate is a mirror. The definition z = a + bi →
z̄ = a − bi, with the real part cyan and unchanged, the imaginary part purple
and its sign flipping. On the plane, z = 3 + 2i (gold) and the real axis
brightens as a mirror; a copy of the arrow folds across it (its imaginary
part tweened from +2 to −2) and lands on z̄ = 3 − 2i (pale gold), with a
dashed perpendicular joining the two tips. Sum: z̄'s arrow slides to z's
tip; the vertical parts cancel and the green sum lies on the real axis at 6
— z + z̄ = 6 = 2·Re(z). Product: (3 + 2i)(3 − 2i) = 9 − 4i² = 9 + 4 = 13,
then the general z z̄ = a² + b², boxed. Closing chip: "always real, never
negative — the key to division". Values from ``complex_models.CONJ``.
"""

from manim_scenes.complex_props import *

C = pm.CONJ
CENTER = np.array([-5.2, -0.55, 0.0])
UNIT = 1.0
PANEL_X = 4.75
BAR = mu.mix(cfg.ZVEC, cfg.WHITE, 0.55)          # z-bar: the same number, mirrored


class Scene09Conjugate(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "The conjugate is a mirror")

    # --- 0. definition ---------------------------------------------------------------------------------------------------
    plain = eq(["z", "=", "a", "+", "bi"], cfg.FONT["section"], cfg.WHITE)
    paint(plain, {0: cfg.ZVEC, 2: cfg.REAL, 4: cfg.IMAG})
    mirror = eq([r"\bar z", "=", "a", "-", "bi"], cfg.FONT["section"], cfg.WHITE)
    paint(mirror, {0: BAR, 2: cfg.REAL, 3: cfg.RED, 4: cfg.IMAG})
    pair = VGroup(plain, mirror).arrange(DOWN, buff=0.45).move_to([0, 0.9, 0])
    gloss = txt("same real part · opposite imaginary part", cfg.FONT["small"], cfg.MUTED).move_to([0, -1.0, 0])
    scene.play(Write(plain), run_time=1.0)
    scene.play(TransformFromCopy(plain, mirror), run_time=1.2)
    scene.play(FadeIn(gloss), Indicate(mirror[3], color=cfg.RED, scale_factor=1.6), run_time=1.0)

    # --- 1. a reflection in the real axis -------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    plane = ComplexPlane(CENTER, UNIT, (-0.8, 6.7), (-3.0, 3.0), ticks=(3,), i_ticks=(-2, 2))
    scene.play(FadeOut(gloss), pair.animate.scale(0.72).move_to([PANEL_X, 2.6, 0]), run_time=0.8)
    scene.play(FadeIn(plane.group), run_time=0.8)
    z_arrow = plane.arrow(C.z, cfg.ZVEC)
    z_tag = cnum(C.z, cfg.FONT["label"]).next_to(plane.p(C.z), UR, buff=0.1)
    scene.add(z_arrow)
    scene.play(z_arrow.grow_in(), FadeIn(z_tag), run_time=1.0)
    glass = Line(plane.p(-0.8), plane.p(6.7), stroke_color=cfg.REAL, stroke_width=10, stroke_opacity=0.35)
    fold = ValueTracker(1.0)
    bar_arrow = plane.arrow(lambda: complex(C.z.real, C.z.imag * fold.get_value()), BAR, width=0.08)
    scene.play(FadeIn(glass), run_time=0.6)
    scene.add(bar_arrow)
    scene.play(fold.animate.set_value(-1.0), run_time=1.8)
    bar_tag = cnum(C.bar, cfg.FONT["label"]).next_to(plane.p(C.bar), DR, buff=0.1)
    link = DashedLine(plane.p(C.z), plane.p(C.bar), stroke_color=cfg.MUTED, stroke_width=3, dash_length=0.12)
    play_in(scene, t, 2, FadeIn(bar_tag), Create(link), run_time=1.0)

    # --- 2. z + z̄ = 2 Re z ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    bar_arrow.clear_updaters()
    slide = ValueTracker(0.0)
    moving = plane.arrow(lambda: C.z * slide.get_value() + C.bar, BAR, tail=lambda: C.z * slide.get_value(), width=0.07)
    scene.play(FadeOut(link), run_time=0.4)
    scene.add(moving)
    scene.play(slide.animate.set_value(1.0), run_time=1.4)
    s_arrow = plane.arrow(C.total, cfg.OUT, width=0.1)
    s_tag = eq(fx(C.total.real), cfg.FONT["label"], cfg.OUT).next_to(plane.p(C.total), DOWN, buff=0.3)
    add_line = eq([rf"z + \bar z = {fx(C.total.real)}", r"= 2\,\mathrm{Re}(z)"], cfg.FONT["body"], cfg.OUT)
    add_line.arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([PANEL_X, 0.85, 0])
    scene.add(s_arrow)
    scene.play(s_arrow.grow_in(), FadeIn(s_tag), run_time=1.0)
    play_in(scene, t, 3, FadeIn(add_line, shift=UP * 0.1), run_time=0.9)

    # --- 3. z z̄ = a² + b² ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for m in (moving, s_arrow):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(moving, s_arrow, s_tag, add_line)), run_time=0.5)
    a, b = int(C.z.real), int(C.z.imag)
    steps = VGroup(
        eq(rf"({ctex(C.z)})({ctex(C.bar)})", cfg.FONT["body"], cfg.WHITE),
        eq(rf"= {a * a} - {b * b}\,i^2", cfg.FONT["body"], cfg.WHITE),
        eq(rf"= {a * a} + {b * b} = {fx(C.norm.real)}", cfg.FONT["body"], cfg.OUT),
    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([PANEL_X, 0.55, 0])
    for line in steps:
        scene.play(FadeIn(line, shift=UP * 0.1), run_time=0.8)
        scene.wait(0.8)
    general = boxed(eq(r"z\,\bar z = a^2 + b^2", cfg.FONT["section"], cfg.RESULT)).move_to([PANEL_X, -1.6, 0])
    play_in(scene, t, 4, FadeIn(general, scale=1.05), run_time=1.0)

    # --- 4. always real, never negative ------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    key = VGroup(txt("always real, never negative", cfg.FONT["small"], cfg.OUT),
                 txt("the key to division", cfg.FONT["small"], cfg.ZVEC)).arrange(DOWN, buff=0.12)
    key.move_to([PANEL_X, -2.95, 0])
    scene.play(FadeIn(key, shift=UP * 0.1), run_time=0.8)
    for m in (z_arrow, bar_arrow):
        m.clear_updaters()
    finish(scene, t, fill=lambda s: [glass.animate(rate_func=there_and_back).set_stroke(opacity=0.7),
                                     Indicate(general, color=cfg.RESULT, scale_factor=1.04)])
