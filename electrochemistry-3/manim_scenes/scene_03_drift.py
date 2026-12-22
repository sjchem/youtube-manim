"""Scene 03 — Random motion, then drift.

A ``SwarmPanel`` of ``cm.THERMAL``: nine Na⁺ (green, +) and nine Cl⁻
(purple, −) doing a seeded random walk among faint water molecules, between
a pale + plate (left) and a − plate (right); "salt water · zoomed in ·
slowed down". One ion is ringed and its last four seconds of path traced in
gold: a tangle; "on average: no net movement · no current". The field is
switched on (model time 31 s): rose arrows from + to −, "field E". A 3-2-1
countdown for "which way?" first. Then F = qE arrows on one Na⁺ (along E) and
one Cl⁻ (against E), live; the walkers keep jiggling, but cations creep right
and anions left (``cm.THERMAL.mean_shift``): "drift: a slow average motion on
top of the jiggle". The panel shrinks to the top (ions, plates and field
arrows follow it). Below it: a green arrow → "+ moves right" and a purple
arrow ← "− moves left", each with a white "current →" arrow beneath it, and
"− charge left = + charge right". Last: the two currents add, I = I₊ + I₋.
"""

from manim_scenes.lesson_flow import *


class Scene03Drift(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Random motion, then drift")
    T = cm.THERMAL
    clock = ValueTracker(float(scene.time) - t)
    clock.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(clock)
    trace = ValueTracker(0.0)

    # --- 0. ions jiggle in salt water ---------------------------------------------------------------------------------
    box = SwarmPanel(T, clock.get_value, at=[0, 0.55, 0], unit=1.5, tracer=trace.get_value)
    scene.play(FadeIn(box), run_time=1.0)
    caption_gap = .28
    tag = note("salt water · zoomed in · slowed down", cfg.MUTED, cfg.FONT["small"])
    tag.next_to(box.box, DOWN, buff=caption_gap)
    scene.play(FadeIn(tag), run_time=0.6)

    # --- 1. follow one ion: a tangle, no net motion -------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(trace.animate.set_value(1.0), run_time=1.0)
    scene.wait(4.0)
    none = chip("on average: no net movement · no current", cfg.MUTED, cfg.FONT["small"])
    none.next_to(tag, DOWN, buff=.24)
    play_in(scene, t, 2, FadeIn(none), run_time=0.7)

    # --- 2. switch on a field: predict --------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(none), FadeOut(tag), trace.animate.set_value(0.0), run_time=0.6)
    plus = eq("+", cfg.FONT["title"], cfg.PLUS).next_to(box.plus_plate, UP, buff=0.15)
    minus = eq("-", cfg.FONT["title"], cfg.MINUS).next_to(box.minus_plate, UP, buff=0.15)
    scene.play(FadeIn(plus), FadeIn(minus), run_time=0.6)
    strength = lambda: T.field(clock.get_value())      # noqa: E731
    arrows = field_arrows(box, strength)
    e_tag = VGroup(txt("field", cfg.FONT["small"], cfg.FIELD), eq(r"\vec E", cfg.FONT["body"], cfg.FIELD)).arrange(RIGHT, buff=0.18)
    e_tag.move_to([0, 3.5, 0])
    scene.add(arrows)
    scene.play(FadeIn(e_tag), run_time=0.6)
    ask = txt("which way will the ions go?", cfg.FONT["body"], cfg.GOLD).move_to([-1.2, -2.6, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    left = time_left(scene, t, 3)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [4.6, -2.6, 0], 3)

    # --- 3. F = qE: Na⁺ along the field, Cl⁻ against it --------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), run_time=0.4)
    signs = np.asarray(T.signs)
    cat, an = int(np.argmax(signs > 0)), int(np.argmax(signs < 0))

    def force(i, sign):
        def build():
            p = box.ion_point(i)
            s = 0.9 * strength()
            return Arrow(p, p + RIGHT * sign * max(s, 0.01), buff=0.2, color=cfg.CATION if sign > 0 else cfg.ANION,
                         stroke_width=7, max_tip_length_to_length_ratio=0.35)
        return always_redraw(build)

    f_cat, f_an = force(cat, 1), force(an, -1)
    scene.play(FadeIn(f_cat), FadeIn(f_an), run_time=0.8)
    law = eq_chip(r"\vec F = q\,\vec E", cfg.WHITE, cfg.FONT["section"]).move_to([0, -2.75, 0])
    play_in(scene, t, 4, FadeIn(law, shift=UP * 0.1), run_time=0.8)

    # --- 4. no runaway: a slow drift on top of the jiggle -----------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(law), run_time=0.4)
    scene.play(trace.animate.set_value(1.0), run_time=0.8)
    bumps = note("water keeps bumping them: no speeding up", cfg.MUTED, cfg.FONT["small"])
    bumps.next_to(box.box, DOWN, buff=caption_gap)
    scene.play(FadeIn(bumps), run_time=0.5)
    scene.wait(2.5)
    drift = chip("drift: a slow, steady average motion", cfg.MOBILITY, cfg.FONT["body"])
    drift.next_to(bumps, DOWN, buff=.24)
    play_in(scene, t, 5, FadeIn(drift, shift=UP * 0.1), run_time=0.8)

    # --- 5. opposite motions, one current direction -----------------------------------------------------------------------
    beat(scene, t, 5)
    f_cat.clear_updaters()
    f_an.clear_updaters()
    scene.play(FadeOut(VGroup(drift, bumps, f_cat, f_an)), trace.animate.set_value(0.0), run_time=0.6)
    scene.play(FadeOut(plus), FadeOut(minus), run_time=0.4)
    scene.play(box.animate.scale(0.72).move_to([0, 1.6, 0]), run_time=0.9)
    scene.play(e_tag.animate.next_to(box.box, UP, buff=0.12), run_time=0.4)
    y1, y2 = -0.95, -2.05
    pos_move = flow_arrow([-6.0, y1, 0], [-4.4, y1, 0], cfg.CATION)
    neg_move = flow_arrow([2.1, y1, 0], [0.5, y1, 0], cfg.ANION)
    pos_txt = VGroup(ion_badge(1, 0.2), txt("moves right", cfg.FONT["small"], cfg.CATION)).arrange(RIGHT, buff=0.2)
    neg_txt = VGroup(ion_badge(-1, 0.2), txt("moves left", cfg.FONT["small"], cfg.ANION)).arrange(RIGHT, buff=0.2)
    pos_txt.next_to(pos_move, RIGHT, buff=0.3)
    neg_txt.next_to(neg_move, RIGHT, buff=0.3)
    scene.play(FadeIn(pos_move), FadeIn(pos_txt), run_time=0.7)
    scene.play(FadeIn(neg_move), FadeIn(neg_txt), run_time=0.7)
    i1 = flow_arrow([-6.0, y2, 0], [-4.4, y2, 0], cfg.CURRENT)
    i2 = flow_arrow([0.5, y2, 0], [2.1, y2, 0], cfg.CURRENT)
    c1 = txt("current →", cfg.FONT["small"], cfg.CURRENT).next_to(i1, RIGHT, buff=0.3)
    c2 = txt("current →", cfg.FONT["small"], cfg.CURRENT).next_to(i2, RIGHT, buff=0.3)
    scene.play(FadeIn(i1), FadeIn(c1), run_time=0.6)
    scene.play(FadeIn(i2), FadeIn(c2), run_time=0.6)
    same = txt("− charge left = + charge right", cfg.FONT["body"], cfg.GOLD).move_to([0, -3.1, 0])
    play_in(scene, t, 6, FadeIn(same), run_time=0.7)

    # --- 6. the two currents add ----------------------------------------------------------------------------------------
    beat(scene, t, 6)
    total = eq_chip(r"I = I_{+} + I_{-}", cfg.CURRENT, cfg.FONT["section"]).move_to([0, -3.1, 0])
    scene.play(FadeOut(same), run_time=0.3)
    scene.play(FadeIn(total, scale=1.05), run_time=0.7)
    clock.clear_updaters()
    finish(scene, t, fill=lambda left_s: [Indicate(total.label, color=cfg.GOLD, scale_factor=1.05)])
