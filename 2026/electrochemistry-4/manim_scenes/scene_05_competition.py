"""Scene 05 — The hidden competition.

Split screen, two ``ElectroCell`` cutaways side by side: left "molten NaCl"
(orange glow) already running — a silver sodium layer grows on its cathode
("sodium metal"); right "NaCl in water" (pale blue), the same green Na⁺ and
purple Cl⁻, switched off.

Predict: "sodium?" beside the right cathode, a "?" and a countdown. The right
cell switches on: no silver layer, white hydrogen bubbles stream off the
cathode instead; the "sodium?" tag is struck out and "hydrogen gas" appears;
chip "water is a candidate too".

The cathode contest (``PotentialLadder``, ``em.E_STD``): Na⁺/Na at −2.71 V far
below H₂O/H₂ at −0.83 V. A gold electron drops onto the higher bar, which
glows; chip "less negative wins"; then 2H₂O + 2e⁻ → H₂ + 2OH⁻.

The anode contest, on its own zoomed ladder (1.15 … 1.9 V, "scale zoomed in"): O₂/H₂O at +1.23 V
below Cl₂/Cl⁻ at +1.36 V — "on E° alone: oxygen". Then the oxygen bar is
lifted by an orange "extra push" (``em.COMPETITION.o2_overpotential``, labelled
illustrative) above chlorine; chlorine's bar glows: "in brine: chlorine".

Close: four factor chips (concentration, electrode material, voltage, speed),
then the brine cell returns with pale-green chlorine at the anode and hydrogen
at the cathode; product tags "chlorine", "hydrogen", "caustic soda (NaOH)" and
the chip "chlor-alkali industry".
"""

from manim_scenes.lesson_flow import *


class Scene05Competition(Scene):
    def construct(self) -> None:
        play_scene(self)


def brine_cell(at, w: float, h: float, n: int) -> ElectroCell:
    return ElectroCell(at=at, w=w, h=h, liquid=cfg.WATER_O, liquid_opacity=0.18, anode="#3A3F45", cathode=cfg.STEEL,
                       ions=((cfg.CATION, 1, n), (cfg.ANION, -1, n)), gas_a=cfg.CHLORINE, gas_c=cfg.HYDROGEN, seed=5)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "The hidden competition")
    C, E = em.COMPETITION, em.E_STD

    # --- 0. molten (left) vs in water (right) ----------------------------------------------------------------------------------
    molten = ElectroCell(at=[-3.75, -0.75, 0], w=6.4, h=3.0, liquid="#E8742A", liquid_opacity=0.2, anode="#3A3F45",
                         cathode=cfg.STEEL, ions=((cfg.CATION, 1, 7), (cfg.ANION, -1, 7)), gas_a=cfg.CHLORINE,
                         coat_color=cfg.SODIUM_METAL)
    brine = brine_cell([3.75, -0.75, 0], 6.4, 3.0, 7)
    for c in (molten, brine):
        c.presence.set_value(0.0)
        scene.add(c)
    scene.play(molten.present(1.0), brine.present(1.0), run_time=1.0)
    heads = VGroup(txt("molten NaCl", cfg.FONT["body"], cfg.HEAT).move_to([-3.75, 3.1, 0]),
                   txt("NaCl in water", cfg.FONT["body"], cfg.WATER_O).move_to([3.75, 3.1, 0]))
    scene.wait(1.0)
    scene.play(FadeIn(heads), molten.flow.animate.set_value(1.0), molten.drift.animate.set_value(1.0),
               molten.bubbles_a.animate.set_value(1.0), run_time=1.0)
    low = molten.static[0].get_bottom()[1] - 0.4
    na_metal = txt("sodium metal", cfg.FONT["small"], cfg.SODIUM_METAL).move_to([-3.75, low, 0])
    play_in(scene, t, 1, molten.coat.animate.set_value(0.2), FadeIn(na_metal), run_time=2.0)

    # --- 1. predict: sodium again? -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    guess = txt("sodium?", cfg.FONT["small"], cfg.SODIUM_METAL).move_to([3.75, low, 0])
    q = txt("?", cfg.FONT["hero"], cfg.GOLD).move_to(brine.liquid_point(0.5, 0.5))
    scene.play(FadeIn(guess), FadeIn(q), run_time=0.6)
    left = time_left(scene, t, 2)
    if left > 3.6:
        scene.wait(left - 3.5)
    scene.play(FadeOut(q), run_time=0.3)
    countdown(scene, brine.liquid_point(0.5, 0.5), 3)

    # --- 2. no: hydrogen bubbles ---------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(brine.flow.animate.set_value(1.0), brine.drift.animate.set_value(1.0),
               brine.bubbles_c.animate.set_value(1.0), run_time=1.2)
    scene.wait(1.2)
    no = cancel(guess)
    h2 = txt("hydrogen gas", cfg.FONT["small"], cfg.HYDROGEN).move_to([3.75, low, 0])
    scene.play(Create(no), run_time=0.5)
    scene.play(FadeOut(VGroup(guess, no)), run_time=0.35)
    scene.play(FadeIn(h2), run_time=0.4)
    scene.wait(1.2)
    cand = chip("water is a candidate too", cfg.WATER_O, cfg.FONT["small"]).move_to([0, 3.1, 0])
    scene.play(FadeOut(heads), run_time=0.35)
    play_in(scene, t, 3, FadeIn(cand, shift=DOWN * 0.1), run_time=0.5)

    # --- 3. the cathode contest: −2.71 V vs −0.83 V -------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    ladder = PotentialLadder([("Na", r"\mathrm{Na^+/Na}", E["Na"], cfg.CATION),
                              ("water", r"\mathrm{H_2O/H_2}", E["water_red"], cfg.WATER_O)],
                             lo=-3.0, hi=0.4, height=5.6, at=[-4.6, -0.45, 0], bar=2.6)
    side = txt("at the cathode", cfg.FONT["body"], cfg.REDUCTION).move_to([3.6, 2.9, 0])
    scene.play(FadeIn(ladder.axis), FadeIn(ladder.name), *[FadeIn(m) for m in ladder[2:4]], FadeIn(side),
               run_time=0.8)
    for key in ("Na", "water"):
        scene.play(FadeIn(ladder.bars[key], shift=RIGHT * 0.15), run_time=0.7)
        scene.wait(1.6)
    w_line = ladder.bars["water"].line
    drop = bead(w_line.get_center() + UP * 2.2, cfg.ELECTRON, 0.14, glow=1.0)
    scene.play(FadeIn(drop), run_time=0.3)
    scene.play(drop.animate.move_to(w_line.get_center() + UP * 0.16), run_time=1.0, rate_func=rush_into)
    scene.play(Flash(w_line.get_center(), color=cfg.ELECTRON, line_length=0.3, flash_radius=0.3), FadeOut(drop),
               w_line.animate.set_stroke(width=16), run_time=0.7)
    wins = chip("less negative wins", cfg.GREEN, cfg.FONT["small"]).move_to([3.6, 1.6, 0])
    scene.play(FadeIn(wins, shift=LEFT * 0.1), run_time=0.6)
    scene.wait(1.0)
    water_eq = chem(r"2H_2O + 2e^{-} -> H_2 + 2OH^{-}", cfg.FONT["body"], cfg.WHITE).move_to([2.9, -1.3, 0])
    water_eq[0][5:8].set_color(cfg.ELECTRON)
    gives = txt("hydrogen + hydroxide", cfg.FONT["small"], cfg.MUTED).next_to(water_eq, DOWN, buff=0.35)
    scene.play(FadeIn(water_eq, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 4, FadeIn(gives), run_time=0.6)

    # --- 4. the anode contest: +1.23 V vs +1.36 V ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    an = PotentialLadder([("O2", r"\mathrm{O_2/H_2O}", E["O2"], cfg.OXYGEN),
                          ("Cl2", r"\mathrm{Cl_2/Cl^-}", E["Cl2"], cfg.CHLORINE)],
                         lo=1.15, hi=1.9, height=6.0, at=[-4.6, -0.6, 0], bar=2.6)
    side2 = txt("at the anode", cfg.FONT["body"], cfg.OXIDATION).move_to([3.6, 2.9, 0])
    zoom_note = note("scale zoomed in", cfg.MUTED, cfg.FONT["tiny"]).move_to([3.6, 2.2, 0])
    scene.play(FadeIn(an.axis), FadeIn(an.name), FadeIn(side2), FadeIn(zoom_note), run_time=0.8)
    for key in ("O2", "Cl2"):
        scene.play(FadeIn(an.bars[key], shift=RIGHT * 0.15), run_time=0.7)
        scene.wait(1.4)
    lower = chip("lower line gives up e⁻ more easily", cfg.WHITE, cfg.FONT["small"]).move_to([3.6, 0.9, 0])
    fit_width(lower, 6.6)
    scene.play(FadeIn(lower, shift=LEFT * 0.1), run_time=0.6)
    scene.wait(1.0)
    alone = txt("on E° alone: oxygen", cfg.FONT["body"], cfg.OXYGEN).move_to([3.6, -0.5, 0])
    scene.play(FadeIn(alone), an.bars["O2"].line.animate.set_stroke(width=16), run_time=0.7)
    play_in(scene, t, 5, Indicate(alone, color=cfg.OXYGEN, scale_factor=1.05), run_time=0.9)

    # --- 5. overpotential lifts oxygen above chlorine ----------------------------------------------------------------------------------
    beat(scene, t, 5)
    o2 = an.bars["O2"]
    ghost = o2.line.copy().set_stroke(opacity=0.3, width=10)
    scene.add(ghost)
    scene.play(FadeOut(alone), FadeOut(lower), o2.line.animate.set_stroke(width=10), run_time=0.5)
    lift = C.oxygen_effective
    dy = an.y_of(lift) - an.y_of(E["O2"])
    x_ar = o2.line.get_start()[0] + 0.55
    push = Arrow([x_ar, an.y_of(E["O2"]), 0], [x_ar, an.y_of(lift), 0], buff=0, color=cfg.OVERPOT, stroke_width=8,
                 max_tip_length_to_length_ratio=0.12)
    scene.play(FadeOut(o2[2]), run_time=0.3)
    scene.play(GrowArrow(push), VGroup(o2[0], o2[1]).animate.shift(UP * dy), run_time=2.0, rate_func=smooth)
    o2[2].shift(UP * dy)
    scene.play(FadeIn(o2[2]), run_time=0.4)
    extra = VGroup(txt("extra push:", cfg.FONT["small"], cfg.OVERPOT),
                   txt("overpotential", cfg.FONT["small"], cfg.OVERPOT)).arrange(DOWN, buff=0.1)
    extra.move_to([3.6, 1.0, 0])
    illus = note(f"about +{rd.fixed(C.o2_overpotential, 1)} V here: illustrative", cfg.MUTED, cfg.FONT["tiny"])
    illus.next_to(extra, DOWN, buff=0.25)
    scene.play(FadeIn(extra), FadeIn(illus), run_time=0.6)
    scene.wait(1.0)
    brine_w = txt("in brine: chlorine", cfg.FONT["body"], cfg.CHLORINE).move_to([3.6, -1.6, 0])
    scene.play(FadeIn(brine_w), an.bars["Cl2"].line.animate.set_stroke(width=16), run_time=0.7)
    play_in(scene, t, 6, Indicate(brine_w, color=cfg.CHLORINE, scale_factor=1.05), run_time=0.9)

    # --- 6. what decides; chlor-alkali ------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    factors = VGroup(*[chip(s, cfg.GOLD, cfg.FONT["small"]) for s in
                       ("concentration", "electrode material", "voltage", "speed")]).arrange(RIGHT, buff=0.35)
    fit_width(factors, 14.0)
    factors.move_to([0, 3.2, 0])
    for f in factors:
        scene.play(FadeIn(f, shift=DOWN * 0.1), run_time=0.45)
    cell = brine_cell([0, -0.55, 0], 8.4, 3.2, 9)
    cell.presence.set_value(0.0)
    scene.add(cell)
    scene.play(cell.present(1.0), cell.flow.animate.set_value(1.0), cell.drift.animate.set_value(1.0),
               cell.bubbles_a.animate.set_value(1.0), cell.bubbles_c.animate.set_value(1.0), run_time=1.0)
    tags = VGroup(lines("chlorine", "gas", color=cfg.CHLORINE, size=cfg.FONT["small"]).move_to([-5.7, -1.2, 0]),
                  lines("hydrogen", "gas", color=cfg.HYDROGEN, size=cfg.FONT["small"]).move_to([5.7, -1.2, 0]))
    soda = txt("caustic soda (NaOH) stays in solution", cfg.FONT["small"], cfg.WATER_O)
    soda.next_to(cell.static[0], DOWN, buff=0.3)
    scene.play(FadeIn(tags[0]), FadeIn(tags[1]), run_time=0.6)
    scene.wait(0.8)
    scene.play(FadeIn(soda, shift=UP * 0.1), run_time=0.6)
    industry = chip("chlor-alkali industry", cfg.GREEN, cfg.FONT["body"])
    industry.move_to([0, 3.2, 0])
    scene.wait(0.6)
    scene.play(FadeOut(factors), run_time=0.4)
    scene.play(FadeIn(industry, shift=DOWN * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(industry, color=cfg.GOLD, scale_factor=1.04)])
