"""Scene 07 — The mystery of 1.10 volts.

The 3D Daniell cell from Part 1 (``cell_stage``) with its meter: the panel and
the meter face read 1.10 V ("Part 1's mystery"). A ``PotentialLadder``: a zero
line (the hydrogen electrode), copper's rung at +0.34 and zinc's at −0.76; a
rose double arrow spans the gap, labelled 1.10 V. The rule and its numerical
substitution appear on separate lines. The two minus signs in 0.34 − (−0.76)
turn red, with "watch the double minus" beneath and 1.10 V boxed on its own
line. The trap: Cu + 2Ag⁺ → Cu²⁺ + 2Ag with
the "2" glowing and "double silver's 0.80 V?" — countdown. Two bar pairs
(``pm.DOUBLING``): energy ×2 and charge ×2, and the ratio bar stays the same
height ("energy per charge: unchanged"). The ladder returns with silver at
+0.80 over copper: 0.80 − 0.34 = 0.46 V boxed, beside a struck-out "1.26 V"
(``pm.SILVER_TRAP_WRONG``); "voltage is intensive, like temperature". Last: an
AA cell and a D cell drawn at their real proportions, both labelled 1.5 V; the D
cell "stores more charge, lasts longer — same push".
"""

from manim_scenes.lesson_flow import *


class Scene07OneTen(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "The mystery of 1.10 volts")
    E, D, A = pm.E_STD, pm.DANIELL, pm.CU_AG

    # --- 0. the Daniell cell reads 1.10 V ---------------------------------------------------------------------------------
    cell, ns = cell_stage(at=[-1.6, -0.3, 0], zoom=1.0, yaw=0.16, pitch=0.24)
    ns.meter.presence = 1.0
    ns.load.presence = 0.0
    show(scene, cell, 1.0)
    C = CELL
    names = [ns.label(txt("zinc", cfg.FONT["small"], cfg.ZINC), [C.xl, C.base, C.radius], DOWN * 0.4),
             ns.label(txt("copper", cfg.FONT["small"], cfg.COPPER), [C.xr, C.base, C.radius], DOWN * 0.4)]
    face = meter_display(cell, ns, lambda: D.e_cell, 2)
    panel = reading_panel(lambda: D.e_cell, 2, at=[5.15, 1.2, 0])
    scene.play(*[cell.fade(n, 1.0) for n in names], FadeIn(face), FadeIn(panel), run_time=0.8)
    mystery = txt("Part 1's mystery", cfg.FONT["small"], cfg.GOLD).next_to(panel, DOWN, buff=0.3)
    play_in(scene, t, 1, FadeIn(mystery), *cell.turn(yaw=0.26), run_time=2.0)

    # --- 1. both electrodes on the scale: the gap is the voltage --------------------------------------------------------------
    beat(scene, t, 1)
    face.clear_updaters()
    panel.number.clear_updaters()
    hide(scene, cell, 0.6, FadeOut(VGroup(face, panel, mystery)))
    ladder = PotentialLadder([("Cu", r"\mathrm{Cu^{2+}/Cu}", E["Cu"], cfg.COPPER),
                              ("Zn", r"\mathrm{Zn^{2+}/Zn}", E["Zn"], cfg.ZINC)],
                             lo=-1.0, hi=0.6, height=5.4, at=[-5.2, -0.2, 0], bar=1.6)
    she = note("hydrogen", cfg.MUTED, cfg.FONT["tiny"]).next_to(ladder.point(0) + RIGHT * 1.9, RIGHT, buff=0.1)
    scene.play(FadeIn(VGroup(*ladder.submobjects)), FadeIn(she), run_time=0.8)
    scene.play(FadeIn(ladder.bars["Cu"], shift=DOWN * 0.1), run_time=0.7)
    scene.play(FadeIn(ladder.bars["Zn"], shift=UP * 0.1), run_time=0.7)
    gap = ladder.gap("Cu", "Zn", x=0.8)
    scene.play(GrowFromCenter(gap.arrow), run_time=0.8)
    play_in(scene, t, 2, FadeIn(gap.label), run_time=0.6)

    # --- 2. E°cell = E°cathode − E°anode; watch the double minus ---------------------------------------------------------------
    beat(scene, t, 2)
    rule = eq([r"E^\circ_\text{cell}", "=", r"E^\circ_\text{cathode}", "-", r"E^\circ_\text{anode}"], cfg.FONT["body"])
    paint(rule, {0: cfg.VOLTAGE, 2: cfg.REDUCTION, 4: cfg.OXIDATION})
    nums = eq(["=", rd.fixed(E["Cu"], 2), "-", "(", "-", rd.fixed(-E["Zn"], 2), ")"], cfg.FONT["body"])
    paint(nums, {1: cfg.REDUCTION, 5: cfg.OXIDATION})
    watch = txt("watch the double minus", cfg.FONT["small"], cfg.RED)
    answer = eq(["=", rf"{rd.fixed(D.e_cell, 2)}\ \mathrm{{V}}"], cfg.FONT["section"])
    paint(answer, {1: cfg.VOLTAGE})
    fit_width(rule, 6.7)
    VGroup(rule, nums, watch, answer).arrange(DOWN, buff=0.48).move_to([3.48, -0.02, 0])
    result = boxed(answer[1], cfg.VOLTAGE, buff=0.16)
    scene.play(Write(rule), FadeOut(gap.label), run_time=1.2)
    scene.play(Write(nums), run_time=1.4)
    scene.play(nums[2].animate.set_color(cfg.RED), nums[4].animate.set_color(cfg.RED), FadeIn(watch), run_time=0.8)
    scene.wait(1.2)
    scene.play(Write(answer), run_time=0.8)
    play_in(scene, t, 3, Create(result.frame), run_time=0.6)

    # --- 3. the trap: double silver's voltage? -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(ladder, she, *ladder.bars.values(), gap.arrow, rule, nums, watch, answer, result.frame)),
               run_time=0.6)
    reaction = chem(r"Cu + 2Ag^+ -> Cu^{2+} + 2Ag", cfg.FONT["section"], cfg.WHITE).move_to([0, 1.8, 0])
    reaction[0][3].set_color(cfg.GOLD)
    scene.play(Write(reaction), run_time=1.2)
    scene.play(Indicate(reaction[0][3], color=cfg.GOLD, scale_factor=1.6), run_time=0.8)
    ask = txt(f"double silver's {rd.volts(E['Ag'])}?", cfg.FONT["section"], cfg.GOLD).move_to([-1.2, -0.6, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [4.6, -0.6, 0], 3)

    # --- 4. energy ×2, charge ×2, energy per charge unchanged ------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ask), reaction.animate.scale(0.8).move_to([0, 3.0, 0]), run_time=0.6)
    (e1, e2), (q1, q2) = pm.DOUBLING.energy, pm.DOUBLING.charge
    (v1, v2) = pm.DOUBLING.voltage
    base_y = -2.4

    def pair(a, b, color, x, unit, title):
        bars = VGroup(energy_bar(a, unit, color, width=0.75), energy_bar(b, unit, color, width=0.75)).arrange(RIGHT, buff=0.35,
                                                                                                         aligned_edge=DOWN)
        bars.move_to([x, base_y, 0], aligned_edge=DOWN)
        head = txt(title, cfg.FONT["small"], color).next_to(bars, DOWN, buff=0.25)
        times = txt("×2", cfg.FONT["body"], color).next_to(bars[1], UP, buff=0.15)
        return VGroup(bars, head, times)

    energy = pair(e1, e2, cfg.WORK, -4.2, 2.0 / e1, "energy")
    charge = pair(q1, q2, cfg.PLUS, -0.6, 2.0 / q1, "charge")
    ratio = VGroup(energy_bar(v1, 1.8, cfg.VOLTAGE, width=0.75), energy_bar(v2, 1.8, cfg.VOLTAGE, width=0.75))
    ratio.arrange(RIGHT, buff=0.35, aligned_edge=DOWN).move_to([3.6, base_y, 0], aligned_edge=DOWN)
    ratio_t = txt("energy per charge", cfg.FONT["small"], cfg.VOLTAGE).next_to(ratio, DOWN, buff=0.25)
    same = txt("unchanged", cfg.FONT["body"], cfg.VOLTAGE).next_to(ratio, UP, buff=0.3)
    scene.play(FadeIn(energy[0][0]), FadeIn(energy[1]), FadeIn(charge[0][0]), FadeIn(charge[1]), run_time=0.7)
    scene.play(GrowFromEdge(energy[0][1], DOWN), GrowFromEdge(charge[0][1], DOWN), FadeIn(energy[2]), FadeIn(charge[2]),
               run_time=1.4)
    scene.play(FadeIn(ratio), FadeIn(ratio_t), run_time=0.8)
    play_in(scene, t, 5, FadeIn(same, shift=DOWN * 0.1), run_time=0.7)

    # --- 5. copper–silver: 0.80 − 0.34 = 0.46 V (not 1.26) ------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(energy, charge, ratio, ratio_t, same, reaction)), run_time=0.6)
    ladder2 = PotentialLadder([("Ag", r"\mathrm{Ag^{+}/Ag}", E["Ag"], cfg.SILVER),
                               ("Cu", r"\mathrm{Cu^{2+}/Cu}", E["Cu"], cfg.COPPER)],
                              lo=-0.2, hi=1.05, height=5.2, at=[-5.2, -0.2, 0], bar=1.6)
    gap2 = ladder2.gap("Ag", "Cu", x=0.8)
    scene.play(FadeIn(ladder2), *[FadeIn(r) for r in ladder2.bars.values()], run_time=0.8)
    scene.play(GrowFromCenter(gap2.arrow), FadeIn(gap2.label), run_time=0.8)
    calc = eq([rd.fixed(E["Ag"], 2), "-", rd.fixed(E["Cu"], 2), "=", rf"{rd.fixed(A.e_cell, 2)}\ \mathrm{{V}}"], cfg.FONT["section"])
    paint(calc, {0: cfg.REDUCTION, 2: cfg.OXIDATION, 4: cfg.VOLTAGE})
    calc.move_to([3.6, 1.4, 0])
    box = boxed(calc[4], cfg.VOLTAGE, buff=0.15)
    scene.play(Write(calc), run_time=1.2)
    scene.play(Create(box.frame), run_time=0.5)
    wrong = txt(rd.volts(pm.SILVER_TRAP_WRONG), cfg.FONT["body"], cfg.RED).move_to([3.6, 0.0, 0])
    scene.play(FadeIn(wrong), run_time=0.4)
    scene.play(Create(strike(wrong)), run_time=0.5)
    intensive = lines("voltage is intensive,", "like temperature", color=cfg.WHITE, size=cfg.FONT["body"]).move_to([3.4, -1.9, 0])
    play_in(scene, t, 6, FadeIn(intensive, shift=UP * 0.1), run_time=0.8)

    # --- 6. AA and D: same push, different store --------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.6)
    k = 2.0
    aa = cell_can([-3.2, -0.6, 0], height=AA_SIZE[1] * k, width=AA_SIZE[0] * k, label=f"{rd.fixed(pm.VOLTAGE.battery, 1)} V",
                  size=cfg.FONT["section"])
    big = cell_can([0.6, -0.4, 0], height=D_SIZE[1] * k, width=D_SIZE[0] * k, label=f"{rd.fixed(pm.VOLTAGE.battery, 1)} V",
                   size=cfg.FONT["section"])
    aa_t = txt("AA", cfg.FONT["body"], cfg.WHITE).next_to(aa.body, UP, buff=0.4)
    d_t = txt("D", cfg.FONT["body"], cfg.WHITE).next_to(big.body, UP, buff=0.4)
    scene.play(FadeIn(aa, shift=UP * 0.2), FadeIn(aa_t), run_time=0.7)
    scene.play(FadeIn(big, shift=UP * 0.2), FadeIn(d_t), run_time=0.7)
    store = VGroup(txt("stores more charge,", cfg.FONT["small"], cfg.WHITE), txt("lasts longer", cfg.FONT["small"], cfg.WHITE),
                   txt("same push", cfg.FONT["body"], cfg.VOLTAGE)).arrange(DOWN, buff=0.2).move_to([4.8, 0.2, 0])
    scene.play(FadeIn(store[:2], shift=LEFT * 0.1), run_time=0.8)
    scene.wait(1.0)
    scene.play(FadeIn(store[2], shift=LEFT * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [Indicate(VGroup(aa.tag, big.tag), color=cfg.VOLTAGE, scale_factor=1.05,
                                                 rate_func=there_and_back)])
