"""Scene 14 — Stretch, flip and turn. A plane on the left, the gold arrow to
z = 2 + i. A live multiplier acts on it: × 2 doubles it to 4 + 2i, × ½ halves
it, back to × 1 — "positive real: scale only". × (−1) spins it through a
rose half-turn arc to −2 − i — "negative real: scale + turn 180°". Then
w = 1 + i (orange): (1 + i)z = z + iz. A white copy iz rises from 0, slides
tip-to-tail onto z, and the green sum 1 + 3i closes the triangle; a
right-angle mark at z and the dashed square on z and iz show the sum is the
square's diagonal — a rose 45° arc and "length: × √2". The worked product keeps just the two actions, length × √2 and direction +45°,
then confirms zw = 1 + 3i. Closing: "it was turned".
Values from ``complex_models.REALS`` and ``PRODUCT``.
"""

from manim_scenes.complex_props import *

P = pm.PRODUCT
R = pm.REALS
CENTER = np.array([-4.45, -0.75, 0.0])
UNIT = 1.05
PANEL_X = 4.2


class Scene14StretchTurn(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_plane() -> ComplexPlane:
    return ComplexPlane(CENTER, UNIT, (-2.6, 4.4), (-1.6, 3.4), ticks=(2, 4), i_ticks=(2,))


def root(x: float) -> str:
    return rf"\sqrt{{{round(x * x)}}}"


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Stretch, flip and turn")
    plane = make_plane()

    # --- 0. × 2 and × ½: scale only --------------------------------------------------------------------------------------------
    k = ValueTracker(1.0)                     # the multiplier as a complex number: k · e^{iφ}
    phi = ValueTracker(0.0)
    mult = lambda: k.get_value() * cmath.rect(1.0, phi.get_value() * pm.DEG)   # noqa: E731
    ghost = plane.arrow(R.z, cfg.MUTED, live=False)
    ghost.set_opacity(0.45)
    z_arrow = plane.arrow(lambda: mult() * R.z, cfg.ZVEC)
    z_tag = cnum(R.z, cfg.FONT["label"]).next_to(plane.p(R.z), RIGHT, buff=0.2)
    show_k = lambda s: eq([r"\times", " " + s], cfg.FONT["hero"], cfg.WHITE).move_to([PANEL_X, 1.4, 0])  # noqa: E731
    m_two, m_half, m_flip = show_k(fx(R.grow)), show_k(r"\tfrac{1}{2}"), show_k(f"({fx(R.flip)})")
    for m in (m_two, m_half, m_flip):
        m[1].set_color(cfg.WVEC)
    two_tag = cnum(R.grow * R.z, cfg.FONT["label"]).next_to(plane.p(R.grow * R.z), DOWN, buff=0.32)
    pos = txt("positive real: scale only", cfg.FONT["small"], cfg.REAL).move_to([PANEL_X, -0.1, 0])
    scene.play(FadeIn(plane.group), run_time=0.9)
    scene.add(z_arrow)
    scene.play(z_arrow.grow_in(), FadeIn(z_tag), run_time=0.9)
    scene.add(ghost)
    scene.bring_to_front(z_arrow)
    scene.play(FadeIn(m_two), FadeOut(z_tag), k.animate.set_value(R.grow), run_time=1.4)
    scene.play(FadeIn(two_tag), run_time=0.6)
    scene.wait(0.6)
    scene.play(FadeOut(m_two), FadeOut(two_tag), run_time=0.4)
    scene.play(FadeIn(m_half), k.animate.set_value(R.shrink), run_time=1.4)
    scene.wait(0.6)
    scene.play(k.animate.set_value(1.0), FadeIn(pos), run_time=1.0)
    play_in(scene, t, 1, FadeOut(m_half), run_time=0.4)

    # --- 1. × (−1): a half turn --------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    arc = angle_arc(plane, cmath.phase(R.z), lambda: cmath.phase(R.z) + phi.get_value() * pm.DEG, radius=0.9,
                    color=cfg.ANGLE, width=6, tip=True)
    flip_tag = cnum(R.flip * R.z, cfg.FONT["label"]).next_to(plane.p(R.flip * R.z), DOWN, buff=0.18)
    neg = txt(f"negative real: scale\n+ turn {fx(R.half_turn)}°", cfg.FONT["small"], cfg.ANGLE).move_to([PANEL_X, -1.5, 0])
    scene.add(arc)
    scene.play(FadeIn(m_flip), phi.animate.set_value(R.half_turn), run_time=2.4)
    scene.play(FadeIn(flip_tag), run_time=0.6)
    scene.wait(0.8)
    play_in(scene, t, 2, FadeIn(neg, shift=UP * 0.1), run_time=0.9)

    # --- 2. w = 1 + i: z + iz --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    arc.clear_updaters()
    scene.play(FadeOut(VGroup(arc, flip_tag, m_flip, pos, neg)), phi.animate.set_value(0.0), run_time=1.0)
    z_arrow.clear_updaters()
    w_eq = eq([r"(", ctex(P.w), r")", r"z", r"= ", r"z", r"+", r"iz"], cfg.FONT["section"], cfg.WHITE)
    paint(w_eq, {1: cfg.WVEC, 3: cfg.ZVEC, 5: cfg.ZVEC, 7: cfg.UNIT}).move_to([PANEL_X, 2.6, 0])
    slide = ValueTracker(0.0)
    iz_arrow = plane.arrow(lambda: slide.get_value() * P.z + 1j * P.z, cfg.UNIT, tail=lambda: slide.get_value() * P.z)
    iz_tag = eq(r"iz", cfg.FONT["label"], cfg.UNIT)
    iz_tag.add_updater(lambda m: m.move_to(plane.p(slide.get_value() * P.z + 0.5j * P.z) + LEFT * 0.42))
    z_tag2 = eq(r"z", cfg.FONT["label"], cfg.ZVEC).next_to(plane.p(P.z / 2), DOWN, buff=0.2)
    scene.play(FadeOut(ghost), FadeIn(w_eq, shift=UP * 0.1), FadeIn(z_tag2), run_time=1.0)
    scene.add(iz_arrow)
    scene.play(iz_arrow.grow_in(), FadeIn(iz_tag), run_time=1.0)
    scene.play(slide.animate.set_value(1.0), run_time=1.4)
    sum_arrow = plane.arrow(P.value, cfg.OUT)
    sum_tag = cnum(P.value, cfg.FONT["label"]).next_to(plane.p(P.value), UP, buff=0.15)
    scene.add(sum_arrow)
    play_in(scene, t, 3, sum_arrow.grow_in(), FadeIn(sum_tag), run_time=1.1)

    # --- 3. a square's diagonal: + 45°, × √2 ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    iz_arrow.clear_updaters()
    iz_tag.clear_updaters()
    sq = DashedVMobject(plane.polygon([0, P.z, P.value, 1j * P.z], cfg.MUTED, fill=0.0, width=3), num_dashes=48)
    corner = VMobject(stroke_color=cfg.WHITE, stroke_width=3).set_points_as_corners(
        [plane.p(P.z * 0.82), plane.p(P.z * 0.82 + 0.18j * P.z), plane.p(P.z + 0.18j * P.z)])
    diag = angle_arc(plane, cmath.phase(P.z), cmath.phase(P.value), radius=1.25, color=cfg.ANGLE, width=6)
    facts = VGroup(eq(rf"\text{{equal and }}\perp", cfg.FONT["body"], cfg.UNIT),
                   eq(rf"\arg:\ +{deg_tex(P.w_arg)}", cfg.FONT["body"], cfg.ANGLE),
                   eq(rf"\text{{length}}:\ \times {root(P.w_mod)}", cfg.FONT["body"], cfg.OUT)).arrange(DOWN, buff=0.4)
    facts.move_to([PANEL_X, 0.2, 0])
    scene.play(Create(corner), FadeIn(facts[0]), run_time=0.9)
    scene.play(Create(sq), run_time=1.2)
    scene.play(FadeIn(diag), FadeIn(facts[1]), run_time=0.9)
    play_in(scene, t, 4, FadeIn(facts[2]), run_time=0.9)

    # --- 4. the worked product: lengths multiply, angles add ---------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(sq, corner, iz_arrow, iz_tag, facts, diag)), run_time=0.7)
    scene.play(w_eq.animate.scale(0.8).move_to([PANEL_X, 2.95, 0]), run_time=0.6)
    a_z = angle_arc(plane, 0.0, cmath.phase(P.z), radius=1.0, color=cfg.ZVEC, width=6)
    a_w = angle_arc(plane, cmath.phase(P.z), cmath.phase(P.value), radius=1.45, color=cfg.WVEC, width=6)
    rows = VGroup(
        txt("Length: × √2", cfg.FONT["body"], cfg.OUT),
        txt("Direction: +45°", cfg.FONT["body"], cfg.ANGLE),
    ).arrange(DOWN, buff=0.65).move_to([PANEL_X, 1.0, 0])
    answer = boxed(eq(rf"zw = {ctex(P.value)}", cfg.FONT["section"], cfg.RESULT)).move_to([PANEL_X, -1.3, 0])
    scene.play(FadeIn(a_z), FadeIn(rows[0]), run_time=1.0)
    scene.play(FadeIn(a_w), FadeIn(rows[1]), run_time=1.0)
    play_in(scene, t, 5, FadeIn(answer), run_time=1.0)

    # --- 5. it was turned ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    for m in (sum_arrow, a_z, a_w):
        m.clear_updaters()
    turned = txt("it was turned", cfg.FONT["body"], cfg.ANGLE).move_to(plane.p(complex(3.2, 2.4)))
    scene.play(FadeIn(turned, shift=LEFT * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(a_w, color=cfg.ANGLE, scale_factor=1.06)])
