"""Scene 12 — Same charge, same copper.

Axes "t (min)" against "m (g)". A copper dot rides out from the origin and
draws the 2 A line (``em.PLATING.mass_at``): straight, through zero — chip
"no charge, no copper" at the origin.

The 4 A line climbs twice as steeply (``em.Deposit(current=4)``); a slope
triangle on each and the rate line "rate = M I / (z F)".

The answer on the 2 A line: a dot at (20 min, 0.790 g) with dashed guides and
the label "0.790 g at 20 min".

Your turn: a dashed level at 0.790 g across both lines, chip "4 A: how long
for the same copper?" and a countdown. Answer: the level meets the 4 A line
at 10 min (``em.CHALLENGE``); then the 1 A line appears and meets it at
40 min (``em.SLOW``). Chip "same charge: 2400 C".

The plating shop: an ammeter set to 2.00 A and a timer set to 20 min on the
left; on the right a steel part whose copper coat thickens exactly to a dashed
"planned thickness" line (schematic, exaggerated).
"""

from manim_scenes.lesson_flow import *


class Scene12Rate(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "Same charge, same copper")
    P, FAST, SLOW = em.PLATING, em.CHALLENGE, em.SLOW
    lines_by_amp = {a: em.Deposit(current=a) for a in em.RATE_CURRENTS}
    x_max, y_max = 45, 1.2
    axes = plot_axes((0, x_max, 5), (0, y_max, 0.2), x_length=9.6, y_length=5.0, at=[-0.9, -0.35, 0],
                     x_label=r"t\ (\mathrm{min})", y_label=r"m\ (\mathrm{g})", y_color=cfg.COPPER,
                     x_ticks=(10, 20, 30, 40), y_ticks=(0.4, 0.8))

    def end_of(d: em.Deposit) -> float:
        return min(x_max, y_max / d.rate_g_per_min)

    def track(d: em.Deposit, upto: float):
        return Line(axes.c2p(0, 0), axes.c2p(upto, d.mass_at(upto)), stroke_color=cfg.COPPER, stroke_width=6)

    def amp_label(d: em.Deposit, color=cfg.COPPER):
        x = end_of(d)
        return txt(f"{rd.fixed(d.current, 0)} A", cfg.FONT["small"], color).next_to(axes.c2p(x, d.mass_at(x)), UR, buff=0.12)

    # --- 0. the 2 A line ---------------------------------------------------------------------------------------------------------
    scene.play(Create(axes), run_time=0.9)
    two = lines_by_amp[P.current]
    tm = ValueTracker(0.0)
    line2 = always_redraw(lambda: track(two, max(tm.get_value(), 1e-3)))
    rider = always_redraw(lambda: bead(axes.c2p(tm.get_value(), two.mass_at(tm.get_value())), cfg.COPPER, 0.13, glow=0.6))
    zero = chip("no charge, no copper", cfg.MUTED, cfg.FONT["small"]).next_to(axes.c2p(0, 0), UR, buff=0.35)
    scene.add(line2, rider)
    scene.play(FadeIn(zero), run_time=0.5)
    scene.play(tm.animate.set_value(end_of(two)), run_time=4.5, rate_func=linear)
    line2.clear_updaters()
    rider.clear_updaters()
    lab2 = amp_label(two)
    play_in(scene, t, 1, FadeIn(lab2), FadeOut(rider), FadeOut(zero), run_time=0.6)

    # --- 1. 4 A: twice as steep; the slope is the rate ------------------------------------------------------------------------------
    beat(scene, t, 1)
    four = lines_by_amp[FAST.current]
    line4 = track(four, end_of(four)).set_stroke(cfg.GOLD)
    scene.play(Create(line4), run_time=1.6)
    lab4 = amp_label(four, cfg.GOLD)
    scene.play(FadeIn(lab4), run_time=0.4)
    # slope triangles over the same 5 minutes
    tri = VGroup()
    for d, c in ((two, cfg.COPPER), (four, cfg.GOLD)):
        a, b = 5.0, 10.0
        p, q = axes.c2p(a, d.mass_at(a)), axes.c2p(b, d.mass_at(b))
        corner = np.array([q[0], p[1], 0])
        tri.add(VGroup(DashedLine(p, corner, stroke_color=c, stroke_width=3), DashedLine(corner, q, stroke_color=c, stroke_width=3)))
    scene.play(Create(tri), run_time=0.8)
    rate = eq([r"\text{rate}", "=", r"\frac{M\,I}{z\,F}"], cfg.FONT["section"], cfg.WHITE)
    rate_box = boxed(rate, cfg.COPPER).move_to([4.8, 2.6, 0])
    play_in(scene, t, 2, FadeIn(rate_box, scale=1.04), run_time=0.8)

    # --- 2. the answer on the 2 A line -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(tri), run_time=0.3)
    m_ans = P.mass
    pt = axes.c2p(P.minutes, m_ans)
    guides = VGroup(DashedLine(axes.c2p(P.minutes, 0), pt, stroke_color=cfg.MUTED, stroke_width=3),
                    DashedLine(axes.c2p(0, m_ans), pt, stroke_color=cfg.MUTED, stroke_width=3))
    dot = Dot(pt, radius=0.13, color=cfg.GREEN)
    ans = txt(f"{rd.fixed(m_ans, 3)} g at {rd.fixed(P.minutes)} min", cfg.FONT["small"], cfg.GREEN)
    ans.next_to(pt, RIGHT, buff=0.35).shift(DOWN * 0.35)
    scene.play(Create(guides), FadeIn(dot, scale=1.5), run_time=0.9)
    play_in(scene, t, 3, FadeIn(ans), run_time=0.6)

    # --- 3. your turn: 4 A, how long? ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(rate_box), FadeOut(ans), run_time=0.35)
    level = DashedLine(axes.c2p(0, m_ans), axes.c2p(x_max, m_ans), stroke_color=cfg.GREEN, stroke_width=3)
    ask = chip(f"{rd.fixed(FAST.current, 0)} A: how long for the same copper?", cfg.GOLD, cfg.FONT["small"])
    ask.move_to([3.0, 3.25, 0])
    scene.play(Create(level), FadeIn(ask, shift=DOWN * 0.1), run_time=0.7)
    left = time_left(scene, t, 4)
    if left > 3.1:
        scene.wait(left - 3.05)
    countdown(scene, [5.2, 1.3, 0], 3)

    # --- 4. 10 minutes; and 40 at 1 A ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    p4 = axes.c2p(FAST.minutes, four.mass_at(FAST.minutes))
    drop4 = DashedLine(p4, axes.c2p(FAST.minutes, 0), stroke_color=cfg.GOLD, stroke_width=4)
    d4 = Dot(p4, radius=0.13, color=cfg.GOLD)
    t4 = txt(f"{rd.fixed(FAST.minutes)} min", cfg.FONT["small"], cfg.GOLD).next_to(p4, UL, buff=0.15)
    scene.play(FadeIn(d4, scale=1.5), Create(drop4), FadeIn(t4), run_time=0.8)
    scene.wait(0.9)
    same = chip(f"same charge: {rd.thousands(P.charge)} C", cfg.CHARGE, cfg.FONT["small"]).move_to([4.3, 3.25, 0])
    scene.play(FadeOut(ask), run_time=0.3)
    scene.play(FadeIn(same, shift=DOWN * 0.1), run_time=0.5)
    one = lines_by_amp[SLOW.current]
    line1 = track(one, end_of(one)).set_stroke(cfg.MUTED)
    scene.play(Create(line1), FadeIn(amp_label(one, cfg.MUTED)), run_time=1.2)
    p1 = axes.c2p(SLOW.minutes, one.mass_at(SLOW.minutes))
    d1 = Dot(p1, radius=0.13, color=cfg.WHITE)
    drop1 = DashedLine(p1, axes.c2p(SLOW.minutes, 0), stroke_color=cfg.WHITE, stroke_width=4)
    t1 = txt(f"{rd.fixed(SLOW.minutes)} min", cfg.FONT["small"], cfg.WHITE).next_to(p1, DR, buff=0.15)
    play_in(scene, t, 5, FadeIn(d1, scale=1.5), Create(drop1), FadeIn(t1), run_time=0.8)

    # --- 5. the plating shop ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    shop = txt("a plating shop", cfg.FONT["section"], cfg.GOLD).move_to([0, 3.0, 0])
    mins = ValueTracker(0.0)
    meter = Ammeter(lambda: P.current, at=[-4.6, 0.9, 0], top=5, radius=1.1)
    timer = ClockFace(mins.get_value, at=[-4.6, -1.9, 0], radius=1.0)
    set_i = txt(f"set {rd.fixed(P.current, 2)} A", cfg.FONT["small"], cfg.CHARGE).next_to(meter, RIGHT, buff=0.3)
    set_t = txt(f"set {rd.fixed(P.minutes)} min", cfg.FONT["small"], cfg.GOLD).next_to(timer, RIGHT, buff=0.3)
    part = film_section(at=[3.6, -0.6, 0], width=5.0, film=0.02)
    target_y = part.sub.get_top()[1] + 0.9
    target = DashedLine([1.0, target_y, 0], [6.2, target_y, 0], stroke_color=cfg.GREEN, stroke_width=4)
    plan = txt("planned thickness", cfg.FONT["small"], cfg.GREEN).next_to(target, UP, buff=0.15)
    schem = note("schematic, thickness exaggerated", cfg.MUTED, cfg.FONT["tiny"]).move_to([3.6, -2.4, 0])
    scene.play(FadeIn(shop), FadeIn(meter), FadeIn(timer), FadeIn(set_i), FadeIn(set_t), FadeIn(part), FadeIn(target),
               FadeIn(plan), FadeIn(schem), run_time=0.8)
    grow = ValueTracker(0.0)
    sub_top = part.sub.get_top()[1]
    part.coat.add_updater(lambda m: m.stretch_to_fit_height(max(0.02, 0.9 * grow.get_value()))
                          .move_to([3.6, sub_top + max(0.02, 0.9 * grow.get_value()) / 2, 0]))
    scene.play(grow.animate.set_value(1.0), mins.animate.set_value(P.minutes), run_time=4.5, rate_func=linear)
    finish(scene, t, fill=lambda s: [Indicate(plan, color=cfg.GREEN, scale_factor=1.06)])
