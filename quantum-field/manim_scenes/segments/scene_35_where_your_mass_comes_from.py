"""Scene 35 — where your mass comes from. Two chips: electromagnetism is
weak enough to compute step by step (green), the strong interaction is hard
(red); a glowing hand asks where its mass comes from. "The Higgs gives
everything its mass" is stamped INCOMPLETE. A 3D proton (three colour-
charged quarks, live gluon tubes, a teal sea) turns beside a card: 938.27
MeV, with valence quark masses 2.2, 2.2 and 4.7 MeV. A bar comparison
(computed): the whole proton against the valence sum 9.1 MeV, ≈ 1 %.
"m = E/c²" and "energy bound inside a system adds to its mass". Two green
chips split the credit: Higgs for elementary masses, strong dynamics for
most of ordinary mass. Finally QCD: photons do not couple to each other,
gluons do (a three-gluon vertex); with the coupling near one, a perturbative
series' terms stop shrinking.
"""

from manim_scenes.common import *


class Scene35WhereYourMassComesFrom(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "35", "Where your mass comes from")
    easy = VGroup(check_mark(0.24), txt("electromagnetism: step by step", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3)
    hard = VGroup(cross_mark(0.2), txt('strong interaction', cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3)
    pair = VGroup(easy, hard).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 2.2 + UP * 0.8)
    hand = hand_shape(3.6).move_to(LEFT * 4.8 + DOWN * 0.4)
    scene.play(FadeIn(easy, shift=RIGHT * 0.2), run_time=0.7)
    scene.wait(1.6)
    scene.play(FadeIn(hard, shift=RIGHT * 0.2), run_time=0.7)
    scene.wait(1.6)
    ask = txt('Your mass?', cfg.FONT["body"], cfg.FIELD).move_to(RIGHT * 2.2 + DOWN * 1.6)
    scene.play(Create(hand), FadeIn(ask), run_time=1.4)

    # --- 1. The Higgs claim, incomplete ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(pair, hand, ask)), run_time=0.5)
    claim = chip('all mass from Higgs', cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 0.4)
    fit_width(claim, 13.0)
    stamp = txt("INCOMPLETE", 72, cfg.ORANGE).rotate(0.12).move_to(DOWN * 1.4)
    scene.play(FadeIn(claim), run_time=0.7)
    play_in(scene, t, 2, FadeIn(stamp, scale=1.4), run_time=0.6)

    # --- 2. A proton and its quarks ---------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(claim), FadeOut(stamp), run_time=0.5)
    clock = Knob(0.0)
    stage = Stage((0.0, 0.0, 0.0), zoom=1.15, yaw=0.0, pitch=0.2, sway=0.04)
    hadron(stage, (-3.6, 0.0, 0.0), ("u", "u", "d"), clock, cfg.SEED + 35)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.9)
    card = VGroup(eq(rf"m_pc^2 = {qd.fixed(pm.PROTON_MEV, 2)}\ \mathrm{{MeV}}", cfg.FONT["section"], cfg.COPPER),
                  eq(rf"u:\ \approx {qd.fixed(pm.UP_MEV, 1)}\ \mathrm{{MeV}}", cfg.FONT["body"], cfg.COLOR_R),
                  eq(rf"u:\ \approx {qd.fixed(pm.UP_MEV, 1)}\ \mathrm{{MeV}}", cfg.FONT["body"], cfg.COLOR_G),
                  eq(rf"d:\ \approx {qd.fixed(pm.DOWN_MEV, 1)}\ \mathrm{{MeV}}", cfg.FONT["body"], cfg.COLOR_B)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    card.move_to(RIGHT * 3.4)
    scene.play(FadeIn(card[0], shift=LEFT * 0.2), run_time=0.8)
    scene.wait(2.4)
    scene.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in card[1:]], lag_ratio=0.5), run_time=2.4)

    # --- 3. About one percent ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(card))
    full_w = 11.0
    whole = Rectangle(width=full_w, height=1.0, stroke_width=0, fill_color=cfg.COPPER, fill_opacity=0.85).move_to(UP * 0.8)
    part_w = full_w * pm.valence_fraction()
    part = Rectangle(width=part_w, height=1.0, stroke_width=0, fill_color=cfg.QUARK, fill_opacity=1.0)
    part.move_to(whole.get_left() + RIGHT * part_w / 2 + DOWN * 1.6)
    labels = VGroup(txt("the proton", cfg.FONT["body"], cfg.COPPER).next_to(whole, UP, buff=0.25).align_to(whole, LEFT),
                    eq(rf"2m_u + m_d \approx {qd.fixed(pm.valence_quark_sum(), 1)}\ \mathrm{{MeV}}", cfg.FONT["body"], cfg.QUARK)
                    .next_to(part, RIGHT, buff=0.3))
    pct = result_label(f"≈ {round(100 * pm.valence_fraction())} %", cfg.GOLD, cfg.FONT["title"]).move_to(DOWN * 2.6)
    scene.play(GrowFromEdge(whole, LEFT), FadeIn(labels[0]), run_time=1.0)
    scene.play(GrowFromEdge(part, LEFT), FadeIn(labels[1]), run_time=1.0)
    play_in(scene, t, 4, FadeIn(pct, scale=1.2), run_time=0.7)

    # --- 4. The rest: field energy ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    rest = Brace(whole, DOWN, color=cfg.GLUON)
    rest_tag = txt('quark & gluon energy', cfg.FONT["body"], cfg.GLUON)
    fit_width(rest_tag, 12.0)
    scene.play(FadeOut(pct), FadeOut(part), FadeOut(labels[1]), run_time=0.5)
    rest_tag.next_to(rest, DOWN, buff=0.25)
    scene.play(GrowFromCenter(rest), FadeIn(rest_tag), whole.animate.set_fill(cfg.GLUON, opacity=0.7), run_time=1.2)
    scene.wait(2.0)
    mass = eq([r"m", r"=", r"\frac{E}{c^2}"], 76, cfg.WHITE).move_to(DOWN * 2.6 + LEFT * 3.4)
    paint(mass, {2: cfg.ENERGY})
    bound = txt("strong-interaction energy", cfg.FONT["body"], cfg.ENERGY).move_to(DOWN * 2.6 + RIGHT * 2.6)
    scene.play(Write(mass), run_time=1.2)
    play_in(scene, t, 5, FadeIn(bound), run_time=0.7)

    # --- 5. Credit where due ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(whole, labels[0], rest, rest_tag, mass, bound)), run_time=0.5)
    credit = VGroup(VGroup(chip("Higgs mechanism", cfg.HIGGS, cfg.FONT["body"]), eq(r"\to", cfg.FONT["section"], cfg.MUTED),
                           txt('quark & electron masses', cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3),
                    VGroup(chip("strong dynamics", cfg.GLUON, cfg.FONT["body"]), eq(r"\to", cfg.FONT["section"], cfg.MUTED),
                           txt("most of ordinary mass", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3))
    credit.arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(UP * 0.2)
    fit_width(credit, 13.6)
    play_in(scene, t, 6, LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in credit], lag_ratio=0.6), run_time=2.4)

    # --- 6. QCD: gluons interact with gluons -----------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(credit), run_time=0.5)
    qcd = result_label("quantum chromodynamics", cfg.GLUON, cfg.FONT["section"]).move_to(UP * 2.9)
    scene.play(FadeIn(qcd), run_time=0.7)
    lc = LEFT * 4.0 + UP * 0.4
    photons = VGroup(photon_line(lc + LEFT * 1.6 + UP * 0.9, lc + RIGHT * 1.6 + UP * 0.9, waves=7),
                     photon_line(lc + LEFT * 1.6 + DOWN * 0.9, lc + RIGHT * 1.6 + DOWN * 0.9, waves=7))
    p_tag = txt("no direct photon self-coupling", cfg.FONT["small"], cfg.PHOTON).next_to(photons, DOWN, buff=0.45)
    rc = RIGHT * 3.6 + UP * 0.4
    three = VGroup(gluon_line(rc + LEFT * 1.8 + DOWN * 1.0, rc), gluon_line(rc, rc + RIGHT * 1.8 + DOWN * 1.0), gluon_line(rc, rc + UP * 1.6),
                   vertex(rc))
    g_tag = txt('gluon self-coupling', cfg.FONT["small"], cfg.GLUON)
    fit_width(g_tag, 7.0)
    g_tag.next_to(three, DOWN, buff=0.45)
    scene.play(FadeIn(photons), FadeIn(p_tag), run_time=0.9)
    scene.play(Create(three), FadeIn(g_tag), run_time=1.2)
    scene.wait(1.6)
    series = VGroup(*[Rectangle(width=0.5, height=1.0 * (0.95 ** k), stroke_width=0, fill_color=cfg.RED, fill_opacity=0.85)
                      for k in range(7)]).arrange(RIGHT, buff=0.18, aligned_edge=DOWN).move_to(DOWN * 2.9 + LEFT * 2.0)
    s_tag = txt('strong coupling', cfg.FONT["body"], cfg.RED)
    fit_width(s_tag, 7.0)
    s_tag.next_to(series, RIGHT, buff=0.4)
    scene.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in series], lag_ratio=0.15), FadeIn(s_tag), run_time=1.6)
    finish(scene, t, fill=lambda s: [Rotate(three, angle=PI / 6, about_point=rc, rate_func=there_and_back)])
