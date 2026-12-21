"""Scene 12 — Voltage meets Gibbs energy.

The 3D Daniell cell stays on screen. Its open-circuit meter recalls the standard
voltage. One glowing packet represents one mole of electrons. When the meter
makes way for a load, two packets follow the real wire path. The estimate
next to the cell adds about 106 kJ of maximum work per packet. The two
moles for one mole of reaction give about 212 kJ. The symbol equation grows
out of that estimate, and the same cell stays lit through the answer to the
opening question.
"""

from manim_scenes.lesson_flow import *


class Scene12Gibbs(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "Voltage meets Gibbs energy")
    D = pm.DANIELL
    cell, ns = cell_stage(at=[-3.85, -0.75, 0], zoom=0.82, yaw=0.15, pitch=0.24, bulb_height=1.48)
    ns.bulb_show.value = 0.0
    head = lines("standard Daniell cell", "measured without a load", color=cfg.MUTED,
                 size=cfg.FONT["small"]).move_to([3.85, 2.4, 0])
    meter = ns.label(txt(rd.volts(D.e_cell), cfg.FONT["body"], cfg.VOLTAGE), ns.centre + [0, 0, 0.18], UP * 0.58)
    show(scene, cell, 0.8)
    scene.play(cell.fade(ns.meter, 1.0), cell.fade(meter, 1.0), FadeIn(head), run_time=0.8)
    work_head = txt("How much work can it do?", cfg.FONT["body"], cfg.GIBBS).move_to([3.85, 0.9, 0])
    play_in(scene, t, 1, FadeIn(work_head, shift=UP * 0.1), run_time=0.7)

    # One glowing marker represents a mole of electrons, following the same wire as in scene 05.
    beat(scene, t, 1)
    along = Knob(0.0)
    packet = Ball(lambda: ns.wire_path.at(along())[0], 0.16, cfg.ELECTRON)
    glow = Halo(packet, cfg.ELECTRON, reach=2.3, peak=0.42)
    hidden(packet, glow)
    cell.add_body(glow, packet)
    tag = note("one packet represents one mole of electrons", cfg.ELECTRON).move_to([-4.0, -3.4, 0])
    fit_width(tag, 6.95)
    far = eq(rf"F = {rd.thousands(pm.FARADAY, tex=True)}\ \mathrm{{C/mol}}", cfg.FONT["section"], cfg.ELECTRON)
    far_hint = note("charge per mole of electrons", cfg.MUTED)
    charge = VGroup(far, far_hint).arrange(DOWN, buff=0.22).move_to([3.85, -0.75, 0])
    fit_width(charge, 6.4)
    scene.play(*stage_fade(cell, (packet, glow), 1.0), FadeIn(tag), run_time=0.65)
    scene.play(FadeIn(far, shift=UP * 0.1), run_time=0.85)
    play_in(scene, t, 2, FadeIn(far_hint), run_time=0.55)

    # Measure once per packet. The voltage is the standard open-circuit value, so the estimate is a maximum.
    beat(scene, t, 2)
    meter_out = squish_rate_func(smooth, 0.0, 0.46)
    bulb_in = squish_rate_func(smooth, 0.48, 1.0)
    scene.play(FadeOut(head), FadeOut(work_head), FadeOut(charge),
               cell.fade(ns.meter, 0.0, rate_func=meter_out), cell.fade(meter, 0.0, rate_func=meter_out),
               ns.bulb_show.to(cell, 1.0, rate_func=bulb_in), run_time=0.8)
    limit = note("maximum electrical work · standard conditions", cfg.GIBBS).move_to([3.85, 2.45, 0])
    fit_width(limit, 6.7)
    per = rd.fixed(D.work_per_mol_e)
    one = eq(rf"F \times {rd.fixed(D.e_cell, 2)}\ \mathrm{{V}} \approx {per}\ \mathrm{{kJ/mol}}\ e^-",
             cfg.FONT["body"], cfg.GIBBS).move_to([3.85, 1.3, 0])
    fit_width(one, 6.45)
    budget = eq(rf"{D.n} \times {per} \approx {rd.fixed(abs(D.dg))}\ \mathrm{{kJ}}",
                cfg.FONT["section"], cfg.GIBBS)
    per_rxn = note("per mole of reaction", cfg.MUTED)
    sum_row = VGroup(budget, per_rxn).arrange(DOWN, buff=0.22).move_to([3.85, -1.05, 0])
    scene.play(FadeIn(limit), ns.current.to(cell, 1.0), run_time=0.65)
    ns.rate, ns.running = 0.035, True
    scene.play(along.to(cell, 1.0, rate_func=linear), run_time=2.1)
    scene.play(FadeIn(one, shift=UP * 0.1), *stage_fade(cell, (packet, glow), 0.0), run_time=0.75)
    scene.wait(1.05)
    along.value = 0.0
    scene.play(*stage_fade(cell, (packet, glow), 1.0), run_time=0.45)
    scene.play(along.to(cell, 1.0, rate_func=linear), run_time=2.1)
    play_in(scene, t, 3, FadeIn(sum_row, shift=UP * 0.1), *stage_fade(cell, (packet, glow), 0.0), run_time=0.8)

    # The numerical estimate becomes the rule beside the same working cell.
    beat(scene, t, 3)
    scene.play(FadeOut(tag), FadeOut(one), sum_row.animate.set_y(-1.8), run_time=0.4)
    rule = eq([r"\Delta G^\circ", "=", "-", "n", "F", r"E^\circ_\mathrm{cell}"], cfg.FONT["title"], cfg.WHITE)
    paint(rule, {0: cfg.GIBBS, 3: cfg.ELECTRON, 4: cfg.ELECTRON, 5: cfg.VOLTAGE})
    fit_width(rule, 6.0)
    rule.move_to([3.85, 1.28, 0])
    frame = boxed(rule, cfg.GIBBS, buff=0.25).frame
    scene.play(FadeIn(rule, shift=UP * 0.1), Create(frame), run_time=1.1)
    down = lines("positive voltage", "Gibbs energy decreases", color=cfg.GIBBS,
                 size=cfg.FONT["small"]).move_to([3.85, 0.0, 0])
    play_in(scene, t, 4, FadeIn(down, shift=UP * 0.1), *cell.turn(yaw=0.29), run_time=1.45)

    beat(scene, t, 4)
    scene.play(FadeOut(rule), FadeOut(frame), FadeOut(limit), FadeOut(down), FadeOut(sum_row), run_time=0.5)
    q = result_label(cfg.CENTRAL_QUESTION, cfg.GOLD, cfg.FONT["body"]).move_to([0, 3.15, 0])
    scene.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.6)
    answer = VGroup(txt("separate the two reactions", cfg.FONT["body"], cfg.WHITE),
                    txt("a wire for electrons", cfg.FONT["body"], cfg.ELECTRON),
                    txt("a bridge for ions", cfg.FONT["body"], cfg.ANION))
    answer.arrange(DOWN, buff=0.34, aligned_edge=LEFT).move_to([3.8, 0.85, 0])
    for line in answer:
        scene.play(FadeIn(line, shift=RIGHT * 0.12), run_time=0.6)
        scene.wait(0.5)
    convert = result_label("chemical energy → electrical work", cfg.GIBBS, cfg.FONT["body"]).move_to([3.8, -1.85, 0])
    fit_width(convert, 6.9)
    scene.play(FadeIn(convert, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, cell, drift=0.12)
