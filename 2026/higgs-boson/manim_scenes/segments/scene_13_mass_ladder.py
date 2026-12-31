"""Sequence 13 — different particles, one background. A logarithmic ladder uses the measured masses of electron, muon, tau, bottom and top quarks. Each rung multiplies mass by ten. The top-to-electron ratio exceeds 300,000; a gold-atom marker supplies scale. Two short verbal labels replace the Yukawa formula: stronger interaction, larger rest mass. A massless photon has no rung. The origin of the nonzero background is the next question.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene13MassLadder(Scene):
    def construct(self) -> None:
        play_scene(self)


LOW, HIGH = -1, 6            # decades of MeV on the ladder: 0.1 MeV .. 1 TeV
Y0, Y1 = -3.05, 3.05
RAIL_X = (-5.2, -4.2)


def rung_y(mev: float) -> float:
    return Y0 + (np.log10(mev) - LOW) * (Y1 - Y0) / (HIGH - LOW)


def play_scene(scene: Scene) -> None:
    t = start(scene, "13")
    M = pm.MASS_MEV

    # --- 0. The ladder: every rung ten times the last ---------------------------------------------------------------------
    rails = VGroup(*[Line([x, Y0 - 0.2, 0], [x, Y1 + 0.2, 0], stroke_color=cfg.STEEL, stroke_width=6) for x in RAIL_X])
    rungs = VGroup(*[Line([RAIL_X[0], rung_y(10.0 ** d), 0], [RAIL_X[1], rung_y(10.0 ** d), 0], stroke_color=cfg.STEEL,
                          stroke_width=5) for d in range(LOW, HIGH + 1)])
    units = {0: "1 MeV", 3: "1 GeV", 6: "1 TeV"}
    ticks = VGroup(*[txt(u, cfg.FONT["small"], cfg.MUTED).next_to([RAIL_X[0], rung_y(10.0 ** d), 0], LEFT, buff=0.3)
                     for d, u in units.items()])
    times = VGroup(*[txt("×10", cfg.FONT["tiny"], cfg.MUTED).move_to([RAIL_X[0] - 1.0, (rung_y(10.0 ** d) + rung_y(10.0 ** (d + 1))) / 2, 0])
                     for d in (1, 4)])
    scene.play(Create(rails), run_time=0.8)
    scene.play(LaggedStart(*[Create(r) for r in rungs], lag_ratio=0.12), FadeIn(ticks), run_time=1.6)
    play_in(scene, t, 1, FadeIn(times), run_time=0.8)

    # --- 1. Electron, muon, tau ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)

    def place(kind: str, x: float, text: str, color: str) -> VGroup:
        tok = token(kind, 0.3).move_to([x, rung_y(M[{"e": "electron", "mu": "muon", "tau": "tau", "b": "bottom",
                                                      "t": "top"}[kind]]), 0])
        tag = txt(text, cfg.FONT["small"], color).next_to(tok, RIGHT, buff=0.25)
        link = DashedLine([RAIL_X[1], tok.get_y(), 0], tok.get_left(), stroke_color=cfg.MUTED, stroke_width=2, dash_length=0.08)
        return VGroup(link, tok, tag)

    e = place("e", -3.0, f"electron ≈ {fx(M['electron'], 1)} MeV", cfg.LEPTON)
    mu = place("mu", -3.0, f"muon ≈ {fx(100 * round(M['muon'] / M['electron'] / 100), 0)}×", cfg.LEPTON)
    tau = place("tau", -3.0, f"tau > {fx(1000 * np.floor(M['tau'] / M['electron'] / 1000), 0)}×", cfg.LEPTON)
    for item in (e, mu, tau):
        fit_width(item, 8.3)
    scene.play(FadeIn(e, shift=LEFT * 0.15), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 4.0)
    scene.play(FadeIn(mu, shift=LEFT * 0.15), run_time=0.8)
    play_in(scene, t, 2, FadeIn(tau, shift=LEFT * 0.15), run_time=0.8)

    # --- 2. Bottom quark, top quark, a gold atom ---------------------------------------------------------------------------
    beat(scene, t, 2)
    b = place("b", 3.8, "bottom", cfg.QUARK)
    b[2].move_to(b[1].get_center() + UP * 0.9)
    b[0].put_start_and_end_on([RAIL_X[1], b[1].get_y(), 0], b[1].get_left())
    top = place("t", -3.0, f"top quark ≈ {fx(M['top'] / 1000, 0)} GeV", cfg.QUARK)
    gold_y = rung_y(pm.gold_atom_gev() * 1000)
    gold = DashedLine([top[2].get_right()[0] + 0.4, gold_y, 0], [6.6, gold_y, 0], stroke_color=cfg.GOLD, stroke_width=3, dash_length=0.12)
    gold_tag = txt("a gold atom", cfg.FONT["small"], cfg.GOLD).next_to(gold, UP, buff=0.12).align_to(gold, RIGHT)
    scene.play(FadeIn(b, shift=LEFT * 0.15), run_time=0.8)
    cue(scene, t, beat_time(scene, 2) + 3.4)
    scene.play(FadeIn(top, shift=LEFT * 0.15), run_time=0.9)
    play_in(scene, t, 3, Create(gold), FadeIn(gold_tag), run_time=1.0)

    # --- 3. 300 000 times: same field, different couplings -----------------------------------------------------------------
    beat(scene, t, 3)
    span = Line([5.7, e[1].get_y(), 0], [5.7, top[1].get_y(), 0])
    brace = Brace(span, RIGHT, color=cfg.HIGGS, buff=0.05)
    factor = 100_000 * np.floor(pm.top_to_electron() / 100_000)
    ratio = txt(f"> {fx(factor, 0)} ×", cfg.FONT["label"], cfg.HIGGS).rotate(PI / 2).next_to(brace, RIGHT, buff=0.15)
    scene.play(GrowFromCenter(brace), FadeIn(ratio), FadeOut(gold_tag), run_time=1.0)
    same = chip("same field, different couplings", cfg.HIGGS, cfg.FONT["label"]).move_to(RIGHT * 2.2 + DOWN * 1.4)
    play_in(scene, t, 4, FadeIn(same, shift=UP * 0.1), run_time=0.8)

    # --- 4. One background, different interaction strengths ---------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(same, brace, ratio)), run_time=0.5)
    rule = VGroup(txt("stronger interaction", cfg.FONT["small"], cfg.HIGGS),
                  txt("larger rest mass", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.7)
    rule.move_to(RIGHT * 4.1 + DOWN * 1.15)
    arrow = Arrow(rule[0].get_bottom(), rule[1].get_top(), buff=0.12, color=cfg.HIGGS, stroke_width=4)
    scene.play(FadeIn(rule[0], shift=UP * 0.1), run_time=0.8)
    scene.play(GrowArrow(arrow), FadeIn(rule[1], shift=UP * 0.1), run_time=1.0)
    one = txt("a much stronger interaction", cfg.FONT["small"], cfg.QUARK).next_to(top[2], UP, buff=0.32)
    one.align_to(top[2], LEFT)
    play_in(scene, t, 5, FadeIn(one, shift=UP * 0.1), Indicate(top[1], color=cfg.WHITE), run_time=1.2)

    # --- 5. The photon has no rung -----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    photon = token("gamma", 0.36).move_to(RIGHT * 5.6 + DOWN * 2.9)
    none = txt("mass 0: no rung", cfg.FONT["small"], cfg.LIGHT).next_to(photon, UP, buff=0.3)
    scene.play(FadeOut(VGroup(rule, arrow)), FadeIn(photon, shift=UP * 0.4), run_time=0.9)
    play_in(scene, t, 6, FadeIn(none), run_time=0.7)

    # --- 6. Why is the field not zero? -----------------------------------------------------------------------------------------
    beat(scene, t, 6)
    ladder = VGroup(rails, rungs, ticks, times, e, mu, tau, b, top, gold, one, photon, none)
    question = result_label("Why is the Higgs field not zero?", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 0.2)
    fit_width(question, 13.4)
    scene.play(FadeOut(ladder), run_time=1.0)
    scene.play(FadeIn(question, scale=1.06), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(question, color=cfg.WHITE, scale_factor=1.04, run_time=s)])
