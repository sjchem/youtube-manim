"""Scene 10 — Discovering the Nernst equation.

Three chips gather — "ΔG = −nFE" (teal), "Q, the mixture" (periwinkle),
"thermodynamics" — "every piece we need". Line 1: ΔG = ΔG° + RT ln Q, with
braces: "the standard drive" under ΔG°, "the correction for the real mixture"
under RT ln Q. Two chips on the right: ΔG = −nFE and ΔG° = −nFE°. They slide into
line 1 to make line 2: −nFE = −nFE° + RT ln Q (the swapped terms flash). Under
each term of line 2 a gold "÷ (−nF)". Line 3 writes: E = E° − (RT/nF) ln Q,
boxed in green, named "the Nernst equation"; three tags point at T
("temperature"), n ("electrons transferred") and Q ("the mixture inside"). At
most three lines of algebra on screen. Last: "thermodynamics, written in volts".
"""

from manim_scenes.lesson_flow import *


class Scene10Nernst(Scene):
    def construct(self) -> None:
        play_scene(self)


def nernst_parts():
    """The finished equation as separate parts: E, =, E°, −, RT/nF, ln Q."""
    tex = eq([r"E", "=", r"E^\circ", "-", r"\frac{R\,T}{n\,F}", r"\ln Q"], cfg.FONT["hero"])
    paint(tex, {0: cfg.VOLTAGE, 2: cfg.VOLTAGE, 5: cfg.QUOTIENT})
    return tex


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "Discovering the Nernst equation")

    # --- 0. every piece we need ---------------------------------------------------------------------------------------------
    pieces = VGroup(eq_chip(r"\Delta G = -nFE", cfg.GIBBS), chip("Q, the mixture", cfg.QUOTIENT, cfg.FONT["body"]),
                    chip("thermodynamics", cfg.WHITE, cfg.FONT["body"])).arrange(RIGHT, buff=0.5).move_to([0, 0.4, 0])
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in pieces], lag_ratio=0.35), run_time=1.6)
    play_in(scene, t, 1, pieces.animate.scale(0.8).move_to([0, -3.3, 0]), run_time=0.8)

    # --- 1. ΔG = ΔG° + RT ln Q -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    line1 = eq([r"\Delta G", "=", r"\Delta G^\circ", "+", r"R\,T \ln Q"], cfg.FONT["section"])
    paint(line1, {0: cfg.GIBBS, 2: cfg.GIBBS, 4: cfg.QUOTIENT})
    line1.move_to([-1.6, 2.4, 0])
    scene.play(FadeOut(pieces), Write(line1), run_time=1.6)
    b1 = Brace(line1[2], DOWN, buff=0.15, color=cfg.GIBBS)
    b1_t = lines("the standard", "drive", color=cfg.GIBBS, size=cfg.FONT["small"]).next_to(b1, DOWN, buff=0.15).shift(LEFT * 0.5)
    b2 = Brace(line1[4], DOWN, buff=0.15, color=cfg.QUOTIENT)
    b2_t = lines("correction for", "the real mixture", color=cfg.QUOTIENT, size=cfg.FONT["small"]).next_to(b2, DOWN, buff=0.15).shift(RIGHT * 0.6)
    scene.play(GrowFromCenter(b1), FadeIn(b1_t), run_time=0.8)
    scene.wait(1.4)
    scene.play(GrowFromCenter(b2), FadeIn(b2_t), run_time=0.8)
    play_in(scene, t, 2, Indicate(line1[4], color=cfg.QUOTIENT), run_time=0.8)

    # --- 2. ΔG = −nFE and ΔG° = −nFE° ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(b1, b1_t, b2, b2_t)), run_time=0.4)
    sub1 = eq_chip(r"\Delta G = -nFE", cfg.GIBBS)
    sub2 = eq_chip(r"\Delta G^\circ = -nFE^\circ", cfg.GIBBS)
    subs = VGroup(sub1, sub2).arrange(RIGHT, buff=0.6).move_to([0.6, -1.6, 0])
    scene.play(FadeIn(sub1, shift=LEFT * 0.15), run_time=0.7)
    scene.wait(2.0)
    play_in(scene, t, 3, FadeIn(sub2, shift=LEFT * 0.15), run_time=0.7)

    # --- 3. swap them in ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    line2 = eq([r"-nFE", "=", r"-nFE^\circ", "+", r"R\,T \ln Q"], cfg.FONT["section"])
    paint(line2, {0: cfg.VOLTAGE, 2: cfg.VOLTAGE, 4: cfg.QUOTIENT})
    line2.next_to(line1, DOWN, buff=0.7).align_to(line1, LEFT)
    scene.play(TransformFromCopy(sub1.label, line2[0]), TransformFromCopy(sub2.label, line2[2]), run_time=1.4)
    scene.play(FadeIn(line2[1]), FadeIn(line2[3]), TransformFromCopy(line1[4], line2[4]), run_time=1.0)
    play_in(scene, t, 4, Indicate(VGroup(line2[0], line2[2]), color=cfg.VOLTAGE), run_time=0.8)

    # --- 4. divide every term by −nF ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(subs), run_time=0.4)
    divs = VGroup(*[eq(r"\div(-nF)", cfg.FONT["small"], cfg.GOLD).next_to(line2[i], DOWN, buff=0.25) for i in (0, 2, 4)])
    play_in(scene, t, 5, LaggedStart(*[FadeIn(d, shift=DOWN * 0.1) for d in divs], lag_ratio=0.3), run_time=1.2)

    # --- 5. E = E° − (RT/nF) ln Q: the Nernst equation ---------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(divs), run_time=0.3)
    final = nernst_parts().move_to([0, -1.15, 0])
    scene.play(Write(final), run_time=1.8)
    box = boxed(final, cfg.RESULT, buff=0.3)
    scene.play(Create(box.frame), run_time=0.6)
    scene.play(FadeOut(VGroup(line1, line2)), run_time=0.4)
    scene.play(final.animate.move_to([0, 0.6, 0]), box.frame.animate.move_to([0, 0.6, 0]), run_time=0.7)
    name = result_label("the Nernst equation", cfg.RESULT, cfg.FONT["section"]).next_to(box.frame, DOWN, buff=0.4)
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.8)
    scene.wait(0.6)
    frac = final[4]
    tags = VGroup(txt("temperature", cfg.FONT["small"], cfg.ORANGE), txt("electrons transferred", cfg.FONT["small"], cfg.ELECTRON),
                  txt("the mixture inside", cfg.FONT["small"], cfg.QUOTIENT))
    tags[0].move_to([final[4].get_center()[0] - 0.6, 2.7, 0])
    tags[1].move_to([final[4].get_center()[0] - 1.8, -2.3, 0])
    tags[2].move_to([final[5].get_center()[0] + 1.0, 2.7, 0])
    arrows = VGroup(Arrow(tags[0].get_bottom(), frac[1].get_top(), buff=0.1, color=cfg.ORANGE, stroke_width=4),
                    Arrow(tags[1].get_top(), frac[-2].get_bottom(), buff=0.1, color=cfg.ELECTRON, stroke_width=4),
                    Arrow(tags[2].get_bottom(), final[5][-1].get_top(), buff=0.1, color=cfg.QUOTIENT, stroke_width=4))
    scene.play(FadeOut(name), run_time=0.3)
    scene.play(LaggedStart(*[AnimationGroup(FadeIn(tg), GrowArrow(ar)) for tg, ar in zip(tags, arrows)], lag_ratio=0.4),
               run_time=1.8)
    play_in(scene, t, 6, Indicate(final[0], color=cfg.VOLTAGE), run_time=0.7)

    # --- 6. thermodynamics, written in volts ---------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(tags, arrows)), run_time=0.4)
    volts = result_label("thermodynamics, written in volts", cfg.GOLD, cfg.FONT["section"]).move_to([0, -1.6, 0])
    scene.play(FadeIn(volts, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(box.frame, color=cfg.RESULT, scale_factor=1.02, rate_func=there_and_back)])
