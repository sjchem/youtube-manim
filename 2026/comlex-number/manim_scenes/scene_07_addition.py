"""Scene 07 — Adding is sliding. The sum (2 + i) + (1 + 2i) = 3 + 3i is
written with z gold, w orange and the sum green; beneath it the bookkeeping
2 + 1 = 3 (cyan, real parts) and 1 + 2 = 3 (purple, imaginary parts). On the
plane z and w grow from 0; a copy of w slides so it starts at z's tip
(tip to tail), and the green sum arrow grows from 0 to where the copy ends.
A copy of z from w's tip closes a dashed parallelogram and the sum is its
diagonal — "parallelogram law", with the chip "same rule: forces,
velocities". Subtraction: z = 3 + 2i and w = 1 + i; the green arrow from
w's tip to z's tip is z − w, and a dashed copy of it moved to 0 lands on
2 + i, matching (3 + 2i) − (1 + i) = 2 + i; a tag says "length of z − w =
distance between the points". Last, a seeded lattice of gold points slides
by the same amount, each with a faint arrow — "+ w is a translation: no turn,
no stretch". Values from ``complex_models.ADD``.
"""

from manim_scenes.complex_props import *

A = pm.ADD
CENTER = np.array([-4.2, -1.75, 0.0])
UNIT = 1.15
PANEL_X = 3.95


class Scene07Addition(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_plane() -> ComplexPlane:
    return ComplexPlane(CENTER, UNIT, (-1.6, 4.6), (-1.5, 3.9), ticks=(1, 2, 3), i_ticks=(1, 2, 3))


def sum_line(z: complex, w: complex, out: complex, op: str = "+") -> MathTex:
    tex = eq([f"({ctex(z)})", op, f"({ctex(w)})", "=", ctex(out)], cfg.FONT["section"], cfg.WHITE)
    return paint(tex, {0: cfg.ZVEC, 2: cfg.WVEC, 4: cfg.OUT})


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "Adding is sliding")
    plane = make_plane()

    # --- 0. add the parts -----------------------------------------------------------------------------------------------
    total = sum_line(A.z, A.w, A.total).move_to([0, 1.3, 0])
    bookkeeping = VGroup(
        eq(rf"{fx(A.z.real)} + {fx(A.w.real)} = {fx(A.total.real)}", cfg.FONT["body"], cfg.REAL),
        eq(rf"{fx(A.z.imag)} + {fx(A.w.imag)} = {fx(A.total.imag)}", cfg.FONT["body"], cfg.IMAG)).arrange(RIGHT, buff=1.2)
    bookkeeping.next_to(total, DOWN, buff=0.55)
    names = VGroup(txt("real parts", cfg.FONT["tiny"], cfg.REAL).next_to(bookkeeping[0], DOWN, buff=0.3),
                   txt("imaginary parts", cfg.FONT["tiny"], cfg.IMAG).next_to(bookkeeping[1], DOWN, buff=0.3))
    scene.play(Write(total), run_time=1.6)
    scene.play(FadeIn(bookkeeping, shift=UP * 0.1), FadeIn(names), run_time=1.2)

    # --- 1. tip to tail ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(bookkeeping, names)), total.animate.scale(0.75).move_to([PANEL_X, 2.95, 0]), run_time=0.9)
    scene.play(FadeIn(plane.group), run_time=0.8)
    z_arrow = plane.arrow(A.z, cfg.ZVEC)
    w_arrow = plane.arrow(A.w, cfg.WVEC)
    z_tag = eq("z", cfg.FONT["label"], cfg.ZVEC).next_to(plane.p(A.z), DR, buff=0.1)
    w_tag = eq("w", cfg.FONT["label"], cfg.WVEC).next_to(plane.p(A.w), LEFT, buff=0.15)
    scene.add(z_arrow, w_arrow)
    scene.play(z_arrow.grow_in(), FadeIn(z_tag), run_time=0.9)
    scene.play(w_arrow.grow_in(), FadeIn(w_tag), run_time=0.9)
    slide = ValueTracker(0.0)
    w_copy = plane.arrow(lambda: A.z * slide.get_value() + A.w, cfg.WVEC, tail=lambda: A.z * slide.get_value(),
                         width=0.07)
    w_copy.fade_to(0.75)
    scene.add(w_copy)
    scene.play(slide.animate.set_value(1.0), run_time=1.6)
    s_arrow = plane.arrow(A.total, cfg.OUT, width=0.1)
    s_tag = cnum(A.total, cfg.FONT["label"]).next_to(plane.p(A.total), UR, buff=0.1)
    scene.add(s_arrow)
    play_in(scene, t, 2, s_arrow.grow_in(), FadeIn(s_tag), run_time=1.2)

    # --- 2. the parallelogram -------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    z_copy = plane.arrow(A.total, cfg.ZVEC, tail=A.w, width=0.07)
    z_copy.fade_to(0.75)
    frame = DashedVMobject(Polygon(plane.p(0), plane.p(A.z), plane.p(A.total), plane.p(A.w), stroke_color=cfg.MUTED,
                                   stroke_width=2.5), num_dashes=40)
    law = txt("parallelogram law", cfg.FONT["body"], cfg.OUT).move_to([PANEL_X, 1.6, 0])
    same = chip("same rule: forces, velocities", cfg.MUTED, cfg.FONT["tiny"]).move_to([PANEL_X, 0.65, 0])
    scene.add(z_copy)
    scene.play(z_copy.grow_in(), Create(frame), run_time=1.4)
    scene.play(FadeIn(law, shift=UP * 0.1), Indicate(s_arrow, color=cfg.OUT, scale_factor=1.05), run_time=1.0)
    play_in(scene, t, 3, FadeIn(same), run_time=0.8)

    # --- 3. subtraction: the arrow from w to z -------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for m in (z_arrow, w_arrow, w_copy, z_copy, s_arrow):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(z_arrow, w_arrow, w_copy, z_copy, s_arrow, z_tag, w_tag, s_tag, frame, law, same, total)),
               run_time=0.8)
    diff = sum_line(A.minuend, A.subtrahend, A.difference, "-").scale(0.75).move_to([PANEL_X, 2.95, 0])
    z2 = plane.arrow(A.minuend, cfg.ZVEC)
    w2 = plane.arrow(A.subtrahend, cfg.WVEC)
    z2_tag = eq("z", cfg.FONT["label"], cfg.ZVEC).next_to(plane.p(A.minuend), UR, buff=0.1)
    w2_tag = eq("w", cfg.FONT["label"], cfg.WVEC).next_to(plane.p(A.subtrahend), UP, buff=0.15)
    scene.play(Write(diff), run_time=1.2)
    scene.add(z2, w2)
    scene.play(z2.grow_in(), w2.grow_in(), FadeIn(z2_tag), FadeIn(w2_tag), run_time=1.0)
    gap = plane.arrow(A.minuend, cfg.OUT, tail=A.subtrahend, width=0.09)
    gap_tag = eq("z - w", cfg.FONT["label"], cfg.OUT).next_to(plane.p((A.minuend + A.subtrahend) / 2), UL, buff=0.15)
    scene.add(gap)
    scene.play(gap.grow_in(), FadeIn(gap_tag), run_time=1.2)
    moved = DashedVMobject(Arrow(plane.p(0), plane.p(A.difference), buff=0, stroke_color=cfg.OUT, stroke_width=4,
                                 tip_length=0.25), num_dashes=12)
    lands = cnum(A.difference, cfg.FONT["label"]).next_to(plane.p(A.difference), DR, buff=0.08)
    scene.play(Create(moved), FadeIn(lands), run_time=1.2)
    dist = VGroup(txt("length of z − w", cfg.FONT["small"], cfg.OUT),
                  txt("= distance between them", cfg.FONT["small"], cfg.OUT)).arrange(DOWN, buff=0.12)
    dist.move_to([PANEL_X, 1.35, 0])
    play_in(scene, t, 4, FadeIn(dist, shift=UP * 0.1), run_time=0.9)

    # --- 4. adding w slides the whole plane ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in (z2, w2, gap):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(z2, w2, gap, z2_tag, w2_tag, gap_tag, moved, lands, dist, diff)), run_time=0.7)
    rng = np.random.default_rng(cfg.SEED + 7)
    seeds = [complex(x, y) + complex(rng.uniform(-0.12, 0.12), rng.uniform(-0.12, 0.12))
             for x in (-1, 0, 1, 2) for y in (-1, 0, 1)]
    cloud = VGroup(*[plane.dot(s, cfg.ZVEC, 0.08) for s in seeds])
    shift = A.slide
    ghosts = VGroup(*[DashedLine(plane.p(s), plane.p(s + shift), stroke_color=cfg.WVEC, stroke_width=2.5,
                                 dash_length=0.08, stroke_opacity=0.7) for s in seeds])
    plus = eq(rf"+\ ({ctex(shift, 1)})", cfg.FONT["section"], cfg.WVEC).move_to([PANEL_X, 2.2, 0])
    scene.play(LaggedStart(*[FadeIn(d, scale=1.4) for d in cloud], lag_ratio=0.06), FadeIn(plus), run_time=1.4)
    scene.play(Create(ghosts), run_time=0.8)
    scene.play(cloud.animate.shift(plane.p(shift) - plane.p(0)), run_time=2.0)
    lesson = VGroup(txt("adding = translation", cfg.FONT["body"], cfg.OUT),
                    txt("no turn, no stretch", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.18)
    lesson.move_to([PANEL_X, 0.6, 0])
    scene.play(FadeIn(lesson, shift=UP * 0.1), run_time=0.9)
    back = plane.p(0) - plane.p(shift)
    finish(scene, t, fill=lambda s: [cloud.animate(rate_func=there_and_back).shift(back)])
