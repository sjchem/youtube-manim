"""Scene 13 — Multiplying by i is a quarter turn. A plane on the left, a
panel on the right. The question "i × z = ?" in orange and gold. The
derivation in the panel: z = a + bi, i·z = ai + bi² = ai − b, boxed as
iz = −b + ai (a cyan, b purple). Then the coordinate rule
(a, b) → (−b, a): "swap, then change one sign". The worked example: the gold
arrow to 2 + i; a green copy swings counterclockwise through a rose arc to
−1 + 2i; a white right-angle mark at 0; panel: i(2 + i) = −1 + 2i, both
lengths √5. The house (gold, orange door) is multiplied by i: a green copy
turns 90° about 0, the same size and shape. Multiplying by i again turns it
another 90° — a half turn — to −1 × house; panel: i · i = i² = −1, "two
quarter turns = a half turn". Closing: boxed "× i = a quarter turn" while the
house keeps turning. Values from ``complex_models.TIMES_I`` and ``HOUSE``.
"""

from manim_scenes.complex_props import *

T = pm.TIMES_I
CENTER = np.array([-3.0, -0.5, 0.0])
UNIT = 1.05
PANEL_X = 4.2
QUARTER = pm.arg_deg(1j)              # 90°: the argument of i


class Scene13TimesI(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_plane() -> ComplexPlane:
    return ComplexPlane(CENTER, UNIT, (-3.4, 3.4), (-3.1, 2.9), ticks=(-2, 2), i_ticks=(-2, 2))


def right_mark(plane: ComplexPlane, u: complex, size: float = 0.32) -> VMobject:
    """A right-angle mark at 0 between the directions u and iu."""
    d = u / abs(u) * size
    return VMobject(stroke_color=cfg.WHITE, stroke_width=3).set_points_as_corners(
        [plane.p(d), plane.p(d + 1j * d), plane.p(1j * d)])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "Multiplying by i is a quarter turn")
    plane = make_plane()

    # --- 0. the question ----------------------------------------------------------------------------------------------------
    ask = eq([r"i", r"\times", r"z", r"= \ ?"], cfg.FONT["hero"], cfg.WHITE)
    paint(ask, {0: cfg.WVEC, 2: cfg.ZVEC}).move_to([PANEL_X, 0.6, 0])
    scene.play(FadeIn(plane.group), run_time=1.0)
    play_in(scene, t, 1, FadeIn(ask, scale=1.1), run_time=1.0)

    # --- 1. the algebra ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    lines = VGroup(
        eq([r"z = ", r"a", r"+", r"b", r"i"], cfg.FONT["body"], cfg.WHITE),
        eq([r"i z = ", r"a", r"i + ", r"b", r"i^2"], cfg.FONT["body"], cfg.WHITE),
        eq([r"= ", r"a", r"i - ", r"b"], cfg.FONT["body"], cfg.WHITE),
    ).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
    for line in lines:
        for k, part in enumerate(line):
            if part.get_tex_string() == "a":
                part.set_color(cfg.REAL)
            elif part.get_tex_string() == "b":
                part.set_color(cfg.IMAG)
    lines[1][4].set_color(cfg.RED)
    lines.move_to([PANEL_X, 1.6, 0])
    rule = eq([r"i z = ", r"-b", r"+", r"a", r"i"], cfg.FONT["section"], cfg.RESULT)
    paint(rule, {1: cfg.IMAG, 3: cfg.REAL})
    result = boxed(rule).move_to([PANEL_X, -0.9, 0])
    scene.play(FadeOut(ask), run_time=0.6)
    scene.play(FadeIn(lines[0], shift=UP * 0.1), run_time=0.8)
    scene.play(FadeIn(lines[1], shift=UP * 0.1), run_time=0.9)
    scene.wait(1.6)
    scene.play(FadeIn(lines[2], shift=UP * 0.1), run_time=0.9)
    play_in(scene, t, 2, FadeIn(result, scale=1.05), run_time=1.0)

    # --- 2. the coordinate rule ----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    pair = eq([r"(", r"a", r",\ ", r"b", r")", r"\ \to\ (", r"-b", r",\ ", r"a", r")"], cfg.FONT["section"], cfg.WHITE)
    paint(pair, {1: cfg.REAL, 3: cfg.IMAG, 6: cfg.IMAG, 8: cfg.REAL})
    pair.move_to([PANEL_X, 1.2, 0])
    swap_note = txt("swap, then change one sign", cfg.FONT["small"], cfg.MUTED).next_to(pair, DOWN, buff=0.35)
    scene.play(FadeOut(lines), run_time=0.5)
    scene.play(result.animate.move_to([PANEL_X, 2.75, 0]), run_time=0.6)
    scene.play(FadeIn(pair, shift=UP * 0.1), run_time=1.0)
    play_in(scene, t, 3, FadeIn(swap_note), Indicate(pair[6], color=cfg.RED, scale_factor=1.25), run_time=1.0)

    # --- 3. worked example: 2 + i → −1 + 2i ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    z_arrow = plane.arrow(T.z, cfg.ZVEC)
    z_tag = cnum(T.z, cfg.FONT["label"]).next_to(plane.p(T.z), RIGHT, buff=0.15)
    turn = ValueTracker(0.0)
    spin = lambda: cmath.rect(1.0, turn.get_value() * pm.DEG)       # noqa: E731
    iz_arrow = plane.arrow(lambda: spin() * T.z, cfg.OUT)
    arc = angle_arc(plane, cmath.phase(T.z), lambda: cmath.phase(T.z) + turn.get_value() * pm.DEG, radius=0.85,
                    color=cfg.ANGLE, width=6)
    iz_tag = cnum(T.image, cfg.FONT["label"]).next_to(plane.p(T.image), UL, buff=0.12)
    mark = right_mark(plane, T.z)
    calc = eq([r"i", rf"({ctex(T.z)})", rf"= {ctex(T.image)}"], cfg.FONT["body"], cfg.WHITE)
    paint(calc, {0: cfg.WVEC, 1: cfg.ZVEC, 2: cfg.OUT}).move_to([PANEL_X, 0.9, 0])
    root = rf"\sqrt{{{round(T.length ** 2)}}}"
    lengths = eq(rf"|z| = |iz| = {root}", cfg.FONT["body"], cfg.WHITE).move_to([PANEL_X, -0.35, 0])
    perp = eq(rf"\text{{a turn of }}{deg_tex(QUARTER)}", cfg.FONT["body"], cfg.ANGLE).move_to([PANEL_X, -1.6, 0])
    scene.play(FadeOut(VGroup(pair, swap_note)), run_time=0.6)
    scene.add(z_arrow)
    scene.play(z_arrow.grow_in(), FadeIn(z_tag), FadeIn(calc[0:2]), run_time=1.0)
    scene.add(iz_arrow, arc)
    scene.play(turn.animate.set_value(QUARTER), run_time=2.0)
    scene.play(FadeIn(iz_tag), FadeIn(calc[2]), Create(mark), run_time=0.9)
    scene.wait(1.0)
    scene.play(FadeIn(lengths, shift=UP * 0.1), run_time=0.9)
    play_in(scene, t, 4, FadeIn(perp, shift=UP * 0.1), run_time=0.9)

    # --- 4. the whole house turns ------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in (z_arrow, iz_arrow, arc):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(z_arrow, iz_arrow, arc, z_tag, iz_tag, mark, calc, lengths, perp)), run_time=0.7)
    base = house(plane, 1, cfg.ZVEC)
    base.set_opacity(0.45)
    spin2 = ValueTracker(0.0)
    turned = house(plane, lambda: cmath.rect(1.0, spin2.get_value() * pm.DEG), cfg.OUT)
    sweep = angle_arc(plane, 0.0, lambda: spin2.get_value() * pm.DEG, radius=0.55, color=cfg.ANGLE, width=6, tip=True)
    times = eq([r"\times", r"\, i"], cfg.FONT["section"], cfg.WHITE)
    paint(times, {1: cfg.WVEC}).move_to([PANEL_X, 0.9, 0])
    same = txt("same size, same shape", cfg.FONT["small"], cfg.OUT).move_to([PANEL_X, -0.3, 0])
    scene.play(FadeIn(base), FadeIn(turned), run_time=0.9)
    scene.add(sweep)
    scene.play(FadeIn(times), spin2.animate.set_value(QUARTER), run_time=2.2)
    play_in(scene, t, 5, FadeIn(same, shift=UP * 0.1), run_time=0.9)

    # --- 5. twice: a half turn = −1 -----------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    twice = eq([r"i \cdot i", r"= i^2", r"= -1"], cfg.FONT["section"], cfg.WHITE)
    paint(twice, {0: cfg.WVEC, 2: cfg.RESULT}).move_to([PANEL_X, 0.9, 0])
    halves = txt("two quarter turns\n= a half turn", cfg.FONT["small"], cfg.ANGLE).move_to([PANEL_X, -0.55, 0])
    neg = eq(r"-z\ \text{for every } z", cfg.FONT["body"], cfg.OUT).move_to([PANEL_X, -2.0, 0])
    scene.play(FadeOut(VGroup(times, same)), run_time=0.5)
    scene.play(FadeIn(twice[0]), spin2.animate.set_value(2 * QUARTER), run_time=2.2)
    scene.play(FadeIn(twice[1:]), FadeIn(halves), run_time=1.0)
    play_in(scene, t, 6, FadeIn(neg, shift=UP * 0.1), run_time=0.9)

    # --- 6. the rule is geometry ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    final = boxed(eq([r"\times\, i", r"= \text{a quarter turn}"], cfg.FONT["section"], cfg.RESULT))
    final.body[0].set_color(cfg.WVEC)
    fit_width(final, 6.8)
    final.move_to([PANEL_X, -2.0, 0])
    scene.play(FadeOut(neg), run_time=0.4)
    scene.play(FadeIn(final, scale=1.05), run_time=0.9)
    sweep.clear_updaters()
    scene.play(FadeOut(sweep), run_time=0.4)
    finish(scene, t, fill=lambda s: [spin2.animate(rate_func=smooth).set_value(3 * QUARTER)])
