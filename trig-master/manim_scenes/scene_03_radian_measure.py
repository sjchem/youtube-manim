"""Scene 03 — radian measure at work (NCERT Class 11, 3.2). A circle on the
left sweeps a gold half turn while "180° = π rad" is boxed on the right; the
one-radian wedge returns with the two conversion factors. Worked example 1:
40°20′ → 40⅓° = 121/3° → 121π/540 rad ≈ 0.704 rad. Worked example 2: a ray
turns 6 rad (almost a full turn) → 6 × 180°/π ≈ 343.8°. The arc-length rule
l = rθ is boxed. Worked example 3 on a clock: a 1.5 cm minute hand sweeps 40
minutes = 240° = 4π/3 rad, its tip tracing the arc; l = 2π cm ≈ 6.28 cm. The
degree trap (1.5 × 240 = 360 cm) is struck out in red. All values from
``trig_models.RADIAN``.
"""

from fractions import Fraction

from manim_scenes.trig_props import *
from utils.trig_data import pi_tex

R = pm.RADIAN


class Scene03RadianMeasure(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "03", "Radian measure at work")
    view = CircleView([-4.3, -0.35, 0], 2.15, reach=1.22)
    sweep = ValueTracker(0.001)
    ray0 = Line(view.center, view.p(0), stroke_color=cfg.WHITE, stroke_width=6)
    ray = view.ray(lambda: sweep.get_value(), cfg.WHITE)
    tip = view.dot(lambda: sweep.get_value())
    wedge = live(VMobject(), lambda: Arc(radius=view.r, start_angle=0, angle=max(sweep.get_value(), 1e-3),
                                         arc_center=view.center, stroke_color=cfg.GOLD, stroke_width=9))
    scene.play(Create(view.group), Create(ray0), run_time=1.2)
    scene.add(wedge, ray, tip)

    # --- 0. 180° = π rad -----------------------------------------------------------------------------------
    half = boxed(eq(rf"180^\circ = \pi\ \mathrm{{rad}}", cfg.FONT["section"], cfg.WHITE), cfg.GOLD).move_to([3.2, 2.2, 0])
    scene.play(sweep.animate.set_value(PI), run_time=2.4, rate_func=smooth)
    play_in(scene, t, 1, FadeIn(half, shift=DOWN * 0.12), run_time=1.0)

    # --- 1. the two conversion factors -----------------------------------------------------------------------
    beat(scene, t, 1)
    one_deg = eq(r"1^\circ = \frac{\pi}{180}\ \mathrm{rad}", cfg.FONT["body"], cfg.CYAN)
    one_rad = eq(rf"1\ \mathrm{{rad}} = \frac{{180^\circ}}{{\pi}} \approx {deg_tex(R.one_radian_deg, 1)}",
                 cfg.FONT["body"], cfg.GOLD)
    factors = VGroup(one_deg, one_rad).arrange(DOWN, buff=0.45).move_to([3.2, 0.2, 0])
    scene.play(sweep.animate.set_value(1.0), run_time=1.6, rate_func=smooth)
    r_tag = eq("r", cfg.FONT["label"], cfg.WHITE).next_to(ray0, DOWN, buff=0.14)
    scene.play(FadeIn(one_deg, shift=LEFT * 0.15), FadeIn(r_tag), run_time=1.0)
    play_in(scene, t, 2, FadeIn(one_rad, shift=LEFT * 0.15), run_time=1.0)

    # --- 2. Example 1: 40°20′ -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    ex1 = chip("Example 1", cfg.GOLD).move_to([3.2, 2.85, 0])
    target = float(R.radians_value)
    steps = VGroup(
        eq(rf"{R.deg_whole}^\circ {R.minutes}' = {R.deg_whole}\tfrac{{1}}{{3}}^\circ", cfg.FONT["body"]),
        eq(rf"= \frac{{{int(R.degrees_fraction * 3)}}}{{3}}^\circ", cfg.FONT["body"]),
    ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([3.2, 1.0, 0])
    scene.play(FadeOut(half), FadeOut(factors), FadeIn(ex1), sweep.animate.set_value(target), run_time=1.4)
    scene.play(Write(steps[0]), run_time=1.4)
    play_in(scene, t, 3, FadeIn(steps[1], shift=UP * 0.1), run_time=1.0)

    # --- 3. × π/180 -------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    times = eq(rf"\times \frac{{\pi}}{{180}} = \frac{{{R.radians_fraction.numerator}\pi}}{{{R.radians_fraction.denominator}}}\ \mathrm{{rad}}",
               cfg.FONT["body"], cfg.WHITE).next_to(steps, DOWN, buff=0.45).align_to(steps, LEFT)
    approx = eq(rf"\approx {fx(R.radians_value, 3)}\ \mathrm{{rad}}", cfg.FONT["section"], cfg.RESULT)
    approx_box = boxed(approx).next_to(times, DOWN, buff=0.4)
    scene.play(Write(times), run_time=1.6)
    play_in(scene, t, 4, FadeIn(approx_box, scale=1.05), run_time=1.0)

    # --- 4. Example 2: 6 rad --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    ex2 = chip("Example 2", cfg.GOLD).move_to(ex1)
    six = VGroup(
        eq(rf"{fx(R.radians_given)}\ \mathrm{{rad}} = {fx(R.radians_given)} \times \frac{{180^\circ}}{{\pi}}", cfg.FONT["body"]),
        eq(rf"\approx {deg_tex(R.to_degrees, 1)}", cfg.FONT["section"], cfg.RESULT),
    ).arrange(DOWN, buff=0.4).move_to([3.2, 0.9, 0])
    full = eq(rf"\text{{full turn}} = 2\pi \approx {fx(2 * PI, 2)}\ \mathrm{{rad}}", cfg.FONT["body"], cfg.MUTED)
    full.next_to(six, DOWN, buff=0.55)
    scene.play(FadeOut(VGroup(steps, times, approx_box)), fade_through(ex1, ex2), run_time=0.9)
    scene.play(sweep.animate.set_value(R.radians_given), Write(six[0]), run_time=2.6, rate_func=smooth)
    scene.play(FadeIn(six[1], shift=UP * 0.1), run_time=0.9)
    play_in(scene, t, 5, FadeIn(full), run_time=0.9)

    # --- 5. l = r θ ---------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    rule = boxed(eq([r"l", "=", r"r", r"\theta"], cfg.FONT["hero"], cfg.WHITE), cfg.GOLD).move_to([3.2, 0.7, 0])
    paint(rule.body, {0: cfg.GOLD, 3: cfg.CYAN})
    note = caption("θ in radians", cfg.CYAN, cfg.FONT["body"], y=-1.25).set_x(3.2)
    scene.play(FadeOut(VGroup(six, full, ex2)), sweep.animate.set_value(1.3), run_time=1.4)
    l_tag = eq("l", cfg.FONT["section"], cfg.GOLD).move_to(view.p(0.65, 1.2))
    th_tag = eq(r"\theta", cfg.FONT["label"], cfg.CYAN).move_to(view.p(0.65, 0.32))
    th_arc = Arc(radius=0.55, start_angle=0, angle=1.3, arc_center=view.center, stroke_color=cfg.CYAN, stroke_width=5)
    scene.play(FadeIn(l_tag), Create(th_arc), FadeIn(th_tag), run_time=1.0)
    play_in(scene, t, 6, Write(rule.body), Create(rule.frame), FadeIn(note), run_time=1.6)

    # --- 6. Example 3: the minute hand ------------------------------------------------------------------------
    beat(scene, t, 6)
    for m in (wedge, ray, tip):
        m.clear_updaters()
    clock_c = np.array([-4.3, -0.35, 0.0])
    clock_r = 2.3
    face = clock_face(clock_c, clock_r)
    hand_len = clock_r * 0.8
    minutes = ValueTracker(0.0)

    def hand_angle() -> float:
        return PI / 2 - TAU * minutes.get_value() / 60

    hand = live(VMobject(), lambda: Line(clock_c, clock_c + hand_len * np.array([np.cos(hand_angle()), np.sin(hand_angle()), 0]),
                                          stroke_color=cfg.WHITE, stroke_width=8))
    hub = glow_dot(clock_c, cfg.WHITE, 0.08)
    trail = live(VMobject(), lambda: Arc(radius=hand_len, start_angle=PI / 2, angle=-max(TAU * minutes.get_value() / 60, 1e-3),
                                          arc_center=clock_c, stroke_color=cfg.GOLD, stroke_width=9))
    # Keep the length outside the face so the rotating hand cannot cross the text.
    hand_tag = txt(f"minute hand: {fx(R.hand_cm, 1)} cm", cfg.FONT["label"], cfg.WHITE).move_to(clock_c + DOWN * 3.0)
    ex3 = chip("Example 3", cfg.GOLD).move_to([3.2, 2.85, 0])
    question = VGroup(txt("Minute hand", cfg.FONT["body"], cfg.WHITE),
                      txt(f"{fx(R.hand_cm, 1)} cm long, {R.elapsed_min} minutes:", cfg.FONT["small"], cfg.MUTED),
                      txt("how far does the tip travel?", cfg.FONT["small"], cfg.GOLD)).arrange(DOWN, buff=0.18)
    question.move_to([3.2, 1.45, 0])
    scene.play(FadeOut(VGroup(view.group, ray0, wedge, ray, tip, l_tag, th_tag, th_arc, r_tag, rule, note)), run_time=0.8)
    scene.play(FadeIn(face), FadeIn(hub), FadeIn(ex3), run_time=1.0)
    scene.add(trail, hand)
    play_in(scene, t, 7, FadeIn(hand_tag), FadeIn(question, shift=UP * 0.1), run_time=1.0)

    # --- 7. 40 minutes = 240° = 4π/3 rad ---------------------------------------------------------------------------
    beat(scene, t, 7)
    turn = VGroup(
        eq(rf"\frac{{{R.elapsed_min}}}{{60}} \times 360^\circ = {deg_tex(R.hand_turn_deg)}", cfg.FONT["body"]),
        eq(rf"= {pi_tex(R.hand_turn_pi)}\ \mathrm{{rad}}", cfg.FONT["section"], cfg.CYAN),
    ).arrange(DOWN, buff=0.35).move_to([3.2, 0.9, 0])
    scene.play(minutes.animate.set_value(R.elapsed_min), run_time=4.0, rate_func=smooth)
    scene.play(FadeOut(question), run_time=0.5)
    scene.play(Write(turn[0]), run_time=1.2)
    play_in(scene, t, 8, FadeIn(turn[1], shift=UP * 0.1), run_time=0.9)

    # --- 8. l = r θ = 2π cm ---------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    calc = eq(rf"l = {fx(R.hand_cm, 1)} \times {pi_tex(R.hand_turn_pi)} = {pi_tex(R.arc_pi)}\ \mathrm{{cm}}",
              cfg.FONT["body"], cfg.WHITE).move_to([3.2, 1.3, 0])
    answer = boxed(eq(rf"\approx {fx(R.arc_cm, 2)}\ \mathrm{{cm}}", cfg.FONT["section"], cfg.RESULT)).move_to([3.2, -0.05, 0])
    scene.play(FadeOut(turn), run_time=0.6)
    scene.play(Write(calc), Indicate(trail, color=cfg.WHITE, scale_factor=1.02), run_time=1.6)
    play_in(scene, t, 9, FadeIn(answer, scale=1.05), run_time=1.0)

    # --- 9. the degree trap ---------------------------------------------------------------------------------------------------
    beat(scene, t, 9)
    wrong = eq(rf"l = {fx(R.hand_cm, 1)} \times {fx(R.hand_turn_deg)} = {fx(R.wrong_arc_cm)}\ \mathrm{{cm}}",
               cfg.FONT["body"], cfg.RED).move_to([3.2, -1.65, 0])
    scene.play(FadeIn(wrong, shift=UP * 0.1), run_time=1.0)
    bar = strike(wrong)
    scene.play(Create(bar), run_time=0.7)
    trap = caption("degrees in l = rθ: impossible", cfg.RED, cfg.FONT["small"], y=-2.75).set_x(3.2)
    play_in(scene, t, 10, FadeIn(trap), run_time=0.8)

    # --- 10. takeaway ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 10)
    keep = VGroup(eq_chip(r"\pi\ \mathrm{rad} = 180^\circ", cfg.GOLD),
                  eq_chip(r"l = r\theta\quad(\theta\ \text{in radians})", cfg.CYAN)).arrange(DOWN, buff=0.35)
    keep.move_to([3.2, -0.3, 0])
    scene.play(FadeOut(VGroup(calc, answer, wrong, bar, trap, ex3)), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(k, shift=UP * 0.12) for k in keep], lag_ratio=0.35), run_time=1.4)
    finish(scene, t, fill=lambda s: [minutes.animate(rate_func=linear).set_value(R.elapsed_min + 6 * s / 4)])
