"""Scene 08 — From volts to energy.

"energy = charge × voltage" opens (charge white, voltage rose). One glowing
electron, with e = 1.602 × 10⁻¹⁹ C beside it (``pm.E_CHARGE``). It shrinks into
a field of electrons that keeps filling the screen ("a whole mole") under
N_A = 6.022 × 10²³; the field condenses into one gold packet labelled
"1 mol e⁻" and the product appears, boxed: F = e N_A ≈ 96 485 C/mol, "the
Faraday constant". A short ledger: n mol e⁻ → nF coulombs; × E (J/C) → J, with
the units C · J/C = J cancelling, and the note "maximum work · drawn gently,
almost no current". A teal Gibbs slope arrow and the boxed ΔG = −nFE. Three
rows fill one at a time: E > 0 → ΔG < 0 "runs by itself" (green), E = 0 →
ΔG = 0 "equilibrium", E < 0 → ΔG > 0 "won't go this way" (red). The Daniell
cell: ΔG° = −2 × 96 485 × 1.10 ≈ −212 kJ per mol of reaction (``pm.DANIELL``)
with a teal bar falling. Last: a 3D hydrogen fuel cell stack (H₂ in, O₂ in, H₂O
out) reading 1.23 V → 237 kJ per mol of water (``pm.FUEL_CELL``), and "a
voltmeter is a window into chemical energy".
"""

from manim_scenes.lesson_flow import *


class Scene08Energy(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "From volts to energy")
    D, Fc = pm.DANIELL, pm.FUEL_CELL

    # --- 0. energy = charge × voltage ---------------------------------------------------------------------------------------
    idea = eq([r"\text{energy}", "=", r"\text{charge}", r"\times", r"\text{voltage}"], cfg.FONT["section"])
    paint(idea, {0: cfg.WORK, 2: cfg.WHITE, 4: cfg.VOLTAGE})
    idea.move_to([0, 1.2, 0])
    scene.play(Write(idea), run_time=1.4)
    count = txt("first, count the charge", cfg.FONT["body"], cfg.WHITE).move_to([0, -0.6, 0])
    play_in(scene, t, 1, FadeIn(count, shift=UP * 0.1), run_time=0.7)

    # --- 1. one electron ------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(idea), FadeOut(count), run_time=0.5)
    one = electron_badge(0.42).move_to([-3.2, 0.3, 0])
    one_t = txt("one electron", cfg.FONT["body"], cfg.ELECTRON).next_to(one, DOWN, buff=0.5)
    m, x = rd.sci(pm.E_CHARGE)
    e_val = eq(rf"e = {rd.fixed(m, 3)} \times 10^{{{x}}}\ \mathrm{{C}}", cfg.FONT["section"], cfg.WHITE).move_to([2.8, 0.3, 0])
    scene.play(FadeIn(one, scale=0.5), FadeIn(one_t), run_time=0.8)
    play_in(scene, t, 2, Write(e_val), run_time=1.2)

    # --- 2. a mole of them: the Faraday constant ----------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(one_t), e_val.animate.scale(0.75).move_to([3.8, 3.0, 0]), run_time=0.6)
    rng = np.random.default_rng(cfg.SEED + 8)
    swarm = VGroup(*[electron_badge(0.07).move_to([rng.uniform(-6.8, 6.8), rng.uniform(-2.6, 2.2), 0]) for _ in range(160)])
    scene.play(one.animate.scale(0.17).move_to([-3.2, 0.3, 0]), LaggedStart(*[FadeIn(s) for s in swarm], lag_ratio=0.01),
               run_time=2.6)
    m2, x2 = rd.sci(pm.AVOGADRO)
    n_a = eq(rf"N_A = {rd.fixed(m2, 3)} \times 10^{{{x2}}}", cfg.FONT["section"], cfg.WHITE).move_to([-3.6, 3.0, 0])
    mole = txt("a whole mole of electrons", cfg.FONT["body"], cfg.ELECTRON).move_to([0, -3.3, 0])
    scene.play(FadeIn(n_a), FadeIn(mole), run_time=0.8)
    scene.wait(1.4)
    packet = VGroup(Circle(radius=1.25, stroke_color=cfg.ELECTRON, stroke_width=5, fill_color=cfg.ELECTRON, fill_opacity=0.2),
                    txt("1 mol e⁻", cfg.FONT["small"], cfg.WHITE)).move_to([-4.4, 0.0, 0])
    scene.play(*[s.animate.move_to(packet[0].get_center()).set_opacity(0) for s in swarm], FadeOut(one), FadeIn(packet),
               FadeOut(mole), run_time=1.8)
    scene.remove(swarm)
    f_eq = eq([r"F", "=", r"e\,N_A", r"\approx", rf"{rd.thousands(pm.FARADAY_EXACT, tex=True)}\ \mathrm{{C/mol}}"],
              cfg.FONT["section"])
    paint(f_eq, {0: cfg.ELECTRON, 4: cfg.ELECTRON})
    f_eq.move_to([2.4, 0.0, 0])
    scene.play(Write(f_eq), run_time=1.4)
    f_box = boxed(f_eq, cfg.ELECTRON)
    f_name = txt("the Faraday constant", cfg.FONT["body"], cfg.ELECTRON).next_to(f_eq, DOWN, buff=0.55)
    scene.play(Create(f_box.frame), FadeIn(f_name), run_time=0.8)
    play_in(scene, t, 3, Indicate(f_eq[0], color=cfg.ELECTRON), run_time=0.7)

    # --- 3. n F coulombs, times volts, gives joules ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(packet, f_eq, f_box.frame, f_name, n_a, e_val)), run_time=0.6)
    row1 = VGroup(txt("n mol e⁻", cfg.FONT["body"], cfg.ELECTRON), eq(r"\longrightarrow", cfg.FONT["body"]),
                  eq(r"nF\ \mathrm{C}", cfg.FONT["section"], cfg.WHITE)).arrange(RIGHT, buff=0.4)
    row2 = eq([r"nF\ \mathrm{C}", r"\times", r"E\ \mathrm{J/C}", "=", r"nFE\ \mathrm{J}"], cfg.FONT["section"])
    paint(row2, {2: cfg.VOLTAGE, 4: cfg.WORK})
    rows = VGroup(row1, row2).arrange(DOWN, buff=0.6).move_to([0, 1.3, 0])
    scene.play(FadeIn(row1, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.0)
    scene.play(Write(row2), run_time=1.4)
    c1 = cancel(row2[0][-1], cfg.RED, 5)
    c2 = cancel(row2[2][-1], cfg.RED, 5)
    scene.play(Create(c1), Create(c2), run_time=0.6)
    gentle = VGroup(txt("the maximum electrical work", cfg.FONT["body"], cfg.WORK),
                    txt("drawn gently, with almost no current", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.2)
    gentle.move_to([0, -1.6, 0])
    play_in(scene, t, 4, FadeIn(gentle, shift=UP * 0.1), run_time=0.8)

    # --- 4. it comes from the fall in Gibbs energy: ΔG = −nFE --------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(rows, c1, c2, gentle)), run_time=0.5)
    slope = VGroup(Line([-6.0, 1.6, 0], [-2.0, -1.6, 0], stroke_color=cfg.GIBBS, stroke_width=7),
                   Dot([-5.6, 1.6 - 0.32 + 0.3, 0], radius=0.2, color=cfg.GOLD))
    g_t = txt("Gibbs energy falls", cfg.FONT["small"], cfg.GIBBS).move_to([-4.0, -2.3, 0])
    law = eq([r"\Delta G", "=", "-", "n", "F", "E"], cfg.FONT["hero"])
    paint(law, {0: cfg.GIBBS, 4: cfg.ELECTRON, 5: cfg.VOLTAGE})
    law.move_to([2.6, 0.2, 0])
    scene.play(Create(slope[0]), FadeIn(slope[1]), FadeIn(g_t), run_time=0.8)
    scene.play(slope[1].animate.move_to([-2.3, -1.6 + 0.3 + 0.05, 0]), Write(law), run_time=1.6)
    law_box = boxed(law, cfg.GIBBS, buff=0.3)
    play_in(scene, t, 5, Create(law_box.frame), run_time=0.7)

    # --- 5. the minus sign: three cases ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(slope, g_t)), VGroup(law, law_box.frame).animate.scale(0.6).move_to([0, 2.9, 0]), run_time=0.7)

    def case(e_tex, g_tex, words, color):
        return VGroup(eq(e_tex, cfg.FONT["body"], cfg.VOLTAGE), eq(r"\Rightarrow", cfg.FONT["body"], cfg.MUTED),
                      eq(g_tex, cfg.FONT["body"], cfg.GIBBS), txt(words, cfg.FONT["body"], color)).arrange(RIGHT, buff=0.45)

    cases = VGroup(case(r"E > 0", r"\Delta G < 0", "runs by itself", cfg.GREEN),
                   case(r"E = 0", r"\Delta G = 0", "equilibrium", cfg.WHITE),
                   case(r"E < 0", r"\Delta G > 0", "won't go this way", cfg.RED)).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
    cases.move_to([0, -0.4, 0])
    for row in cases:
        scene.play(FadeIn(row, shift=RIGHT * 0.15), run_time=0.7)
        scene.wait(1.6)
    play_in(scene, t, 6, Indicate(cases[0], color=cfg.GREEN, scale_factor=1.03), run_time=0.7)

    # --- 6. the Daniell cell: about −212 kJ per mol ---------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(cases), run_time=0.5)
    calc = eq([r"\Delta G^\circ", "=", "-", rd.fixed(D.n), r"\times", rd.thousands(pm.FARADAY, tex=True), r"\times",
               rd.fixed(D.e_cell, 2), r"\approx", rf"{rd.fixed(round(D.dg))}\ \mathrm{{kJ/mol}}"], cfg.FONT["section"])
    paint(calc, {0: cfg.GIBBS, 3: cfg.ELECTRON, 5: cfg.ELECTRON, 7: cfg.VOLTAGE, 9: cfg.GIBBS})
    fit_width(calc, 13.0)
    calc.move_to([0, 0.9, 0])
    scene.play(Write(calc[:8]), run_time=1.8)
    scene.wait(0.8)
    scene.play(Write(calc[8:]), run_time=1.0)
    per = note("per mole of reaction · Daniell cell", cfg.MUTED, cfg.FONT["small"]).next_to(calc, DOWN, buff=0.4)
    fall = Arrow([0, -1.0, 0], [0, -3.2, 0], buff=0, color=cfg.GIBBS, stroke_width=10, max_tip_length_to_length_ratio=0.2)
    scene.play(FadeIn(per), GrowArrow(fall), run_time=0.9)
    play_in(scene, t, 7, Indicate(calc[9], color=cfg.GIBBS, scale_factor=1.06), run_time=0.8)

    # --- 7. a hydrogen fuel cell: 1.23 V → 237 kJ per mol of water ------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    bench = Stage(at=[-3.6, -0.35, 0], yaw=.25, pitch=.27, distance=18)
    plates = [Block([0, 0, -0.58 + j*.145], (2.90, 2.08, .14),
                    "#486071" if j % 2 else "#8A9DA8", edge="#56717C") for j in range(9)]
    clamps = [Drum([x, y, .69], .085, .06, cfg.STEEL, stripe="#667E8B")
              for x in (-1.21, 1.21) for y in (-.79, .79)]
    ports = [Drum([x, .36, 0], .16, .21, "#7796A3", axis=(1, 0, 0), stripe="#AFC4D2")
             for x in (-1.53, 1.53)]
    bench.add_body(*plates, *clamps, *ports)
    h2 = flow_arrow([-6.6, 0.4, 0], [-5.4, 0.4, 0], cfg.HYDROGEN, "H₂", UP)
    o2 = flow_arrow([-0.6, 0.4, 0], [-1.8, 0.4, 0], cfg.OXYGEN, "O₂", UP)
    water = flow_arrow([-3.6, -1.65, 0], [-3.6, -2.9, 0], cfg.WATER_O, "H₂O", LEFT)
    fc_t = txt("hydrogen fuel cell", cfg.FONT["body"], cfg.WHITE).move_to([-3.6, 1.9, 0])
    show(scene, bench, 0.8, FadeIn(fc_t))
    scene.play(FadeIn(h2), FadeIn(o2), FadeIn(water), run_time=0.8)
    volts = chip(rd.volts(Fc.e_cell), cfg.VOLTAGE, cfg.FONT["body"]).move_to([3.4, 1.74, 0])
    scene.play(FadeIn(volts, scale=1.2), run_time=0.6)
    kj = VGroup(txt(f"{rd.fixed(round(-Fc.dg))} kJ", cfg.FONT["hero"], cfg.WORK),
                txt("for every mole of water", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.25).move_to([3.4, 0.4, 0])
    scene.play(FadeIn(kj, shift=LEFT * 0.15), run_time=0.8)
    window = txt("voltage measures energy per charge", cfg.FONT["body"], cfg.GOLD).move_to([2.0, -2.72, 0])
    fit_width(window, 13.4)
    scene.play(FadeIn(window, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(kj[0], color=cfg.WORK, scale_factor=1.04, rate_func=there_and_back)])
