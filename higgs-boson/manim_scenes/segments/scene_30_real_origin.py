"""Sequence 30 — where your mass really comes from. The 70 kg person returns
beside a tall bar of their mass. The part that comes directly from the Higgs
field (all electrons plus all quark rest masses, computed from the body's
composition) is a thin violet slice: "< 1 kg". The rest fills in rose: "≈ 99 %
of you: strong-force energy inside protons and neutrons". A red myth, "the Higgs
field gives you your mass", is struck out, and a green truth replaces it: "it
sets the masses of electrons, quarks, W and Z". The question closes the chapter:
"so why does it matter so much?".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene30RealOrigin(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "30")

    # --- 0. Back to our seventy-kilogram person ----------------------------------------------------------------------------------
    body = person(4.4, cfg.WHITE).move_to(LEFT * 4.8 + DOWN * 0.4)
    base_y, full_h, x = -2.8, 5.4, -1.8
    frame = Rectangle(width=1.5, height=full_h, stroke_color=cfg.MUTED, stroke_width=2).move_to([x, base_y + full_h / 2, 0])
    kg = txt(f"{fx(pm.BODY_KG, 0)} kg", cfg.FONT["section"], cfg.WHITE).next_to(frame, UP, buff=0.25)
    scene.play(FadeIn(body, shift=UP * 0.2), Create(frame), FadeIn(kg), run_time=1.0)
    play_in(scene, t, 1, Indicate(kg, color=cfg.GOLD), run_time=0.8)

    # --- 1. Directly from the Higgs field: under a kilogram ----------------------------------------------------------------------
    beat(scene, t, 1)
    higgs_h = max(full_h * pm.body_higgs_rest_mass_kg() / pm.BODY_KG, 0.06)
    higgs_part = Rectangle(width=1.5, height=higgs_h, stroke_width=0, fill_color=cfg.HIGGS, fill_opacity=1)
    higgs_part.move_to([x, base_y + higgs_h / 2, 0])
    direct = VGroup(txt("directly from the Higgs field", cfg.FONT["label"], cfg.HIGGS),
                    txt("electrons + quarks: < 1 kg", cfg.FONT["label"], cfg.WHITE)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    direct.move_to(RIGHT * 3.2 + DOWN * 2.3)
    pointer = Arrow(direct.get_left() + LEFT * 0.1, higgs_part.get_right() + RIGHT * 0.05, buff=0.1, color=cfg.HIGGS,
                    stroke_width=4)
    scene.play(GrowFromEdge(higgs_part, DOWN), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 3.4)
    play_in(scene, t, 2, GrowArrow(pointer), FadeIn(direct, shift=LEFT * 0.1), run_time=1.0)

    # --- 2. About 99 %: strong-force energy -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    rest_h = full_h - higgs_h
    rest = Rectangle(width=1.5, height=rest_h, stroke_width=0, fill_color=cfg.STRONG, fill_opacity=0.9)
    rest.move_to([x, base_y + higgs_h + rest_h / 2, 0])
    pct = round(100 - 100 * pm.body_higgs_rest_mass_kg() / pm.BODY_KG)
    strong = VGroup(txt(f"≈ {pct} % of you:", cfg.FONT["body"], cfg.STRONG),
                    txt("strong-force energy", cfg.FONT["label"], cfg.STRONG),
                    txt("inside protons and neutrons", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    strong.move_to(RIGHT * 3.2 + UP * 1.2)
    scene.play(GrowFromEdge(rest, DOWN), run_time=1.6)
    play_in(scene, t, 3, FadeIn(strong, shift=LEFT * 0.1), run_time=0.9)

    # --- 3. A common misconception -----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(body, frame, kg, higgs_part, rest, direct, pointer, strong)), run_time=0.7)
    myth = chip("myth: the Higgs field gives you your mass", cfg.RED, cfg.FONT["label"]).move_to(UP * 1.4)
    fit_width(myth, 13.4)
    scene.play(FadeIn(myth, shift=UP * 0.1), run_time=0.7)
    cross = strike(myth, cfg.RED, 9)
    scene.play(Create(cross), run_time=0.5)
    truth = VGroup(txt("it sets the masses of", cfg.FONT["label"], cfg.WHITE),
                   txt("electrons, quarks, W and Z", cfg.FONT["body"], cfg.GREEN)).arrange(DOWN, buff=0.15).move_to(DOWN * 0.8)
    cue(scene, t, beat_time(scene, 3) + 4.6)
    play_in(scene, t, 4, FadeIn(truth, shift=UP * 0.1), run_time=0.8)

    # --- 4. Why does it matter so much? ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(myth, cross, truth)), run_time=0.6)
    film = chip("its own story: where mass comes from", cfg.MUTED, cfg.FONT["small"]).move_to(UP * 2.4)
    scene.play(FadeIn(film), run_time=0.6)
    cue(scene, t, beat_time(scene, 4) + 5.0)
    why = VGroup(result_label("if it adds so little to a proton,", cfg.WHITE, cfg.FONT["label"]),
                 result_label("why does it matter so much?", cfg.HIGGS, cfg.FONT["section"])).arrange(DOWN, buff=0.3)
    why.move_to(DOWN * 0.4)
    fit_width(why, 13.4)
    scene.play(FadeIn(why, shift=UP * 0.1), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(why[1], color=cfg.WHITE, scale_factor=1.04, run_time=s)])
