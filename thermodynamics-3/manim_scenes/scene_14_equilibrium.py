"""Scene 14 — Why reactions stop changing. A projected 3D box of 44 molecules
(``flask_stage``, ``pm.FLIPS``), all cyan A at first: "A ⇌ B, start: pure
A". The box slides left and a Gibbs valley appears (``ValleyPlot``,
``pm.EQUILIBRIUM``, K = 10): G of the whole mixture against its make-up,
"all A" to "all B". The flipping starts: molecules turn coral one by one
and the gold ball on the valley follows the real fraction of B in the box,
rolling down to the bottom (ξ ≈ 0.91) and wobbling there. A flat white
tangent at the bottom: "slope = 0", Δ_rG = 0, "equilibrium". Then a sloped
tangent part-way down — "slope = Δ_rG" — and its formula, Δ_rG = Δ_rG° +
RT ln Q ("Q: the mixture right now"); at the bottom Q = K, so Δ_rG° = −RT
ln K, boxed. The numbers: Δ_rG° ≈ −5.7 kJ mol⁻¹ at 298 K → K = 10, "ten B
for every A", and "more negative Δ_rG° → bigger K → more products". Last,
the box returns: two live tallies of A → B and B → A flips climb at the same
rate while the B count holds steady: "equilibrium is not stillness".
"""

from manim_scenes.lesson_flow import *

Q, FL = pm.EQUILIBRIUM, pm.FLIPS


class Scene14Equilibrium(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Why reactions stop")

    # --- 0. A ⇌ B, starting from pure A ----------------------------------------------------------------------------------------
    box, fl = flask_stage(at=[0.0, -0.1, 0], zoom=1.05, yaw=0.4, pitch=0.3)
    show(scene, box, 0.9, *box.turn(yaw=0.55))
    rxn = eq(["A", r"\;\rightleftharpoons\;", "B"], cfg.FONT["hero"], cfg.WHITE)
    paint(rxn, {0: cfg.MOL_A, 2: cfg.MOL_B}).move_to([0, 2.35, 0])
    scene.play(FadeIn(rxn, shift=DOWN * 0.1), run_time=0.7)
    pure = txt("start: pure A", cfg.FONT["body"], cfg.MOL_A).move_to([0, -3.0, 0])
    play_in(scene, t, 1, FadeIn(pure, shift=UP * 0.1), *box.turn(yaw=0.7), run_time=0.8)

    # --- 1. a valley of Gibbs energy; the mixture rolls down -----------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(pure), box.anchor.animate.move_to([-4.0, -0.2, 0]), box.zoom_to(0.82),
               rxn.animate.scale(0.6).move_to([-4.0, 2.7, 0]), run_time=1.0)
    valley = ValleyPlot(at=[2.3, -0.4, 0], x_length=5.4, y_length=4.4)
    valley.xi = lambda: FL.b_count(fl.time()) / FL.n
    b_now = readout(r"B\!:", lambda: FL.b_count(fl.time()), 0, f"of {FL.n}", cfg.MOL_B, size=36)
    b_now.move_to([-4.0, -2.75, 0])
    scene.add(valley)
    scene.play(FadeIn(valley.axes), Create(valley.curve), FadeIn(valley.names), FadeIn(b_now), run_time=1.4)
    scene.wait(1.6)
    clock = drive(box, fl.time, 1.0)
    scene.play(*box.turn(yaw=0.95), run_time=5.0, rate_func=linear)
    play_in(scene, t, 2, *box.turn(yaw=1.05), run_time=3.0)

    # --- 2. the bottom: slope zero, equilibrium -------------------------------------------------------------------------------
    beat(scene, t, 2)
    flat = valley.tangent(Q.xi_eq, half=0.16)
    zero = VGroup(txt("slope = 0", cfg.FONT["body"], cfg.WHITE),
                  eq(r"\Delta_r G = 0", cfg.FONT["section"], cfg.GOLD),
                  txt("equilibrium", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.18)
    zero.next_to(valley.point(Q.xi_eq), UP, buff=0.9).shift(LEFT * 0.7)
    scene.play(Create(flat), run_time=0.7)
    scene.play(FadeIn(zero[0]), run_time=0.5)
    scene.wait(1.8)
    scene.play(FadeIn(zero[1:], shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 3, *box.turn(yaw=1.15), run_time=2.5)

    # --- 3. the slope's formula; Q becomes K -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    box.remove_updater(clock)
    scene.play(FadeOut(zero), FadeOut(b_now), FadeOut(rxn), *stage_fade(box, [box], 0.0), run_time=0.6)
    xi_mid = 0.35
    slope_line = valley.tangent(xi_mid, half=0.13, color=cfg.ENTHALPY)
    slope_t = eq(r"\text{slope} = \Delta_r G", cfg.FONT["body"], cfg.ENTHALPY).next_to(valley.point(xi_mid), UR, buff=0.25)
    scene.play(Create(slope_line), FadeIn(slope_t), run_time=0.8)
    scene.wait(1.2)
    law = eq([r"\Delta_r G", "=", r"\Delta_r G^\circ", "+", r"RT\ln Q"], cfg.FONT["section"], cfg.WHITE)
    paint(law, {0: cfg.ENTHALPY, 2: cfg.GIBBS, 4: cfg.GOLD}).move_to([-4.25, 1.1, 0])
    fit_width(law, 5.85)
    q_note = txt("Q: the mixture right now", cfg.FONT["small"], cfg.GOLD).next_to(law, DOWN, buff=0.3)
    scene.play(FadeIn(law, shift=UP * 0.1), run_time=0.8)
    scene.play(FadeIn(q_note), run_time=0.5)
    scene.wait(3.0)
    at_k = txt("at the bottom, Q = K:", cfg.FONT["body"], cfg.WHITE).move_to([-3.8, -0.8, 0])
    result = eq([r"\Delta_r G^\circ", "=", r"-RT\ln K"], cfg.FONT["section"], cfg.WHITE)
    paint(result, {0: cfg.GIBBS, 2: cfg.RESULT})
    result_box = boxed(result, cfg.RESULT).move_to([-4.15, -1.95, 0])
    fit_width(result_box, 5.7)
    scene.play(FadeIn(at_k), Indicate(flat, color=cfg.GOLD), run_time=0.8)
    scene.wait(1.0)
    play_in(scene, t, 4, FadeIn(result, shift=UP * 0.1), Create(result_box.frame), run_time=1.0)

    # --- 4. numbers: −5.7 kJ → K = 10 ----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(law), FadeOut(q_note), FadeOut(at_k), FadeOut(slope_line), FadeOut(slope_t), run_time=0.4)
    scene.play(result_box.animate.move_to([-4.15, 2.4, 0]), run_time=0.5)
    nums = VGroup(eq([r"\Delta_r G^\circ", r"\approx", rf"{rd.signed_tex(Q.dg0 / 1000, 1)}\ \text{{kJ mol}}^{{-1}}"],
                     cfg.FONT["section"], cfg.WHITE),
                  VGroup(eq(r"\Downarrow", cfg.FONT["section"], cfg.MUTED), txt(f"at {fx(Q.t)} K", cfg.FONT["small"], cfg.MUTED)).arrange(RIGHT, buff=0.3),
                  eq(["K", "=", fx(Q.k)], cfg.FONT["hero"], cfg.RESULT)).arrange(DOWN, buff=0.3)
    paint(nums[0], {0: cfg.GIBBS})
    fit_width(nums, 5.65)
    nums.move_to([-4.15, -0.3, 0])
    scene.play(FadeIn(nums[0], shift=UP * 0.1), run_time=0.7)
    scene.wait(0.8)
    scene.play(FadeIn(nums[1]), FadeIn(nums[2], scale=1.1), run_time=0.8)
    ten = txt(f"{rd.integer_words(round(Q.k))} B for every A", cfg.FONT["body"], cfg.MOL_B).next_to(nums, DOWN, buff=0.35)
    scene.play(FadeIn(ten, shift=UP * 0.1), Indicate(valley.ball, color=cfg.GOLD), run_time=0.8)
    scene.wait(1.8)
    more = VGroup(VGroup(txt("more negative", cfg.FONT["small"], cfg.WHITE), eq(r"\Delta_r G^\circ", cfg.FONT["small"], cfg.GIBBS)).arrange(RIGHT, buff=0.2),
                  txt("→ bigger K → more products", cfg.FONT["small"], cfg.RESULT)).arrange(DOWN, buff=0.28).move_to([3.3, 3.05, 0])
    play_in(scene, t, 5, FadeIn(more, shift=DOWN * 0.1), run_time=0.8)

    # --- 5. never still: flips both ways at equal rates ------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(*[FadeOut(m) for m in (nums, ten, more, result_box, flat)], run_time=0.5)
    t0 = fl.time()
    clock = drive(box, fl.time, 1.0)
    tally = VGroup(
        readout(r"A\to B\!:", lambda: FL.flips(t0, fl.time())[0], 0, "flips", cfg.MOL_B, size=40),
        readout(r"B\to A\!:", lambda: FL.flips(t0, fl.time())[1], 0, "flips", cfg.MOL_A, size=40),
    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([-4.0, 2.55, 0])
    scene.play(*stage_fade(box, [box], 1.0), FadeIn(tally), run_time=0.7)
    b_now.move_to([-4.0, -2.75, 0])
    scene.play(FadeIn(b_now), run_time=0.4)
    still = VGroup(txt("equilibrium is not stillness", cfg.FONT["body"], cfg.GOLD),
                   txt("the totals hold, the molecules never stop", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.15)
    still.move_to([3.3, 3.1, 0])
    scene.play(FadeIn(still, shift=DOWN * 0.1), run_time=0.7)
    finish(scene, t, box)
