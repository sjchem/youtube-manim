"""Scene 02 — What does a battery store?

The lithium-ion cell in 3D, fully charged and idle. "stores electricity?" is
struck out, and "stores chemical energy" appears in its place. Graphite is
tagged "eager to give e⁻" (coral), the host "eager to take e⁻" (cyan), and the
separator "kept apart".

The terminals connect through "your device" (a gold chip on the wire). The
cell half-discharges: the gold electrons run round the outside wire while the
green lithium ions cross the separator inside. Two chips, one above by the wire,
"e⁻: outside, through the device", one below, "Li⁺: inside, through the electrolyte".

The tank analogy (``TankAnalogy``; illustrative units, labelled on screen): a
tank above a water wheel, a rose ruler for the drop, and two live bars, "work
per litre" (= drop) and "total work" (= drop × water drained). The base tank
drains once. Predict: "raise the tank, same water?" with a countdown. The tank
rises to twice the drop (``bm.RES_TALL``) and drains: both bars double, "×2"
on the per-litre bar, and the chip "voltage = energy per charge". Then the
drop goes back and the water doubles (``bm.RES_WIDE``): per litre is
unchanged, the total doubles, and the chip "capacity = amount of charge".

The name: ΔG = −nFE, large, with E in rose ("volts: energy per charge") and
"amount of reactant → ampere-hours" in gold (n stays white: it is electrons per
reaction, not the amount). Boxed: "volts and ampere-hours: two different numbers".
"""

from manim_scenes.lesson_flow import *


class Scene02Store(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "02", "What does a battery store?")
    base, tall, wide = bm.RES_BASE, bm.RES_TALL, bm.RES_WIDE

    # --- 0. not electricity: two materials that want to swap electrons, kept apart --------------------------------------
    soc = Knob(1.0)
    cell, ns = liion_stage([0, -0.45, 0], soc=soc, zoom=0.92, yaw=0.42, pitch=0.26)
    show(scene, cell, 0.9)
    scene.play(FadeOut(head), run_time=0.4)
    wrong = txt("stores electricity?", cfg.FONT["body"], cfg.MUTED).move_to([0, 3.2, 0])
    scene.play(FadeIn(wrong, shift=DOWN * 0.1), run_time=0.5)
    strike = Line(wrong.get_left() + LEFT * 0.1, wrong.get_right() + RIGHT * 0.1, stroke_color=cfg.RED, stroke_width=7)
    scene.play(Create(strike), run_time=0.5)
    right = txt("stores chemical energy", cfg.FONT["body"], cfg.GOLD).move_to([0, 3.2, 0])
    scene.play(FadeOut(VGroup(wrong, strike)), run_time=0.35)
    scene.play(FadeIn(right, shift=DOWN * 0.1), run_time=0.5)
    give = ns.label(txt("eager to give e⁻", cfg.FONT["small"], cfg.ANODIC), ns.graphite_point, DOWN * 0.5)
    take = ns.label(txt("eager to take e⁻", cfg.FONT["small"], cfg.CATHODIC), ns.host_point, DOWN * 0.5)
    scene.play(cell.fade(give, 1.0), run_time=0.5)
    scene.play(cell.fade(take, 1.0), run_time=0.5)
    apart = ns.label(chip_of("kept apart", cfg.SEPARATOR), ns.sep_point, UP * 0.25)
    play_in(scene, t, 1, cell.fade(apart, 1.0), run_time=0.5)

    # --- 1. connect: electrons outside through the device, ions inside ---------------------------------------------------
    beat(scene, t, 1)
    scene.play(cell.fade(apart, 0.0), FadeOut(right), run_time=0.5)
    device = ns.label(chip_of("your device", cfg.GOLD), ns.load_point, UP * 0.45)
    scene.play(cell.fade(device, 1.0), run_time=0.5)
    scene.play(soc.to(cell, 0.72), run_time=4.0, rate_func=linear)
    paths = VGroup(chip("e⁻: outside, through the device", cfg.ELECTRON, cfg.FONT["small"]),
                   chip("Li⁺: inside, through the electrolyte", cfg.LITHIUM_ION, cfg.FONT["small"]))
    paths[0].move_to([0, 3.3, 0])
    paths[1].move_to([0, -3.25, 0])
    scene.play(cell.fade(give, 0.0), cell.fade(take, 0.0), soc.to(cell, 0.66), run_time=0.6, rate_func=linear)
    scene.play(FadeIn(paths[0], shift=DOWN * 0.1), soc.to(cell, 0.6), run_time=1.0, rate_func=linear)
    scene.play(FadeIn(paths[1], shift=UP * 0.1), soc.to(cell, 0.5), run_time=1.4, rate_func=linear)
    play_in(scene, t, 2, soc.to(cell, 0.3), run_time=5.0, rate_func=linear)

    # --- 2. a high tank, a water wheel --------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, cell, 0.6, FadeOut(paths))
    tank = TankAnalogy(at=[-2.6, -0.45, 0], floor=-2.6)
    tank.drop.set_value(base.drop)
    tank.volume.set_value(base.volume)
    drop_t = txt("drop", cfg.FONT["small"], cfg.VOLTAGE)
    drop_t.add_updater(lambda m: m.next_to(tank.ruler_mid(), RIGHT, buff=0.18))
    per = bar_meter(lambda: tank.drop.get_value(), 2.2 * tall.drop, at=[3.6, -0.3, 0], height=4.2, width=0.8,
                    color=cfg.VOLTAGE)
    tot = bar_meter(tank.work, 2.2 * tall.work, at=[5.7, -0.3, 0], height=4.2, width=0.8, color=cfg.ENERGY_WH)
    per_t = lines("work", "per litre", color=cfg.VOLTAGE, size=cfg.FONT["tiny"]).next_to(per, DOWN, buff=0.16)
    tot_t = lines("total", "work", color=cfg.ENERGY_WH, size=cfg.FONT["tiny"]).next_to(tot, DOWN, buff=0.16)
    ana = note("analogy · illustrative units").move_to([0, 3.35, 0])
    scene.play(FadeIn(tank), FadeIn(ana), run_time=0.8)
    scene.play(FadeIn(drop_t), FadeIn(per), FadeIn(tot), run_time=0.5)
    scene.play(FadeIn(per_t), FadeIn(tot_t), run_time=0.4)
    play_in(scene, t, 3, tank.drained.animate.set_value(base.volume), run_time=3.2, rate_func=linear)

    # --- 3. predict: raise the tank, same water --------------------------------------------------------------------------
    beat(scene, t, 3)
    ask = txt("raise the tank, same water?", cfg.FONT["body"], cfg.GOLD).move_to([0, 2.75, 0])
    scene.play(FadeOut(ana), tank.drained.animate.set_value(0.0), run_time=0.6)
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.5)
    left = time_left(scene, t, 4)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [-5.6, 2.75, 0], 3)

    # --- 4. every litre falls further: voltage ------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ask), tank.drop.animate.set_value(tall.drop), run_time=1.6, rate_func=smooth)
    scene.play(tank.drained.animate.set_value(tall.volume), run_time=3.2, rate_func=linear)
    times = txt(f"×{round(tall.drop / base.drop)}", cfg.FONT["body"], cfg.VOLTAGE).next_to(per, UP, buff=0.18)
    volt = chip("voltage = energy per charge", cfg.VOLTAGE, cfg.FONT["small"]).move_to([-2.6, 3.3, 0])
    scene.play(FadeIn(times, scale=1.2), FadeIn(volt, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 5, Indicate(per.fill, color=cfg.VOLTAGE, scale_factor=1.05), run_time=0.8)

    # --- 5. same height, twice the water: capacity ------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(times), FadeOut(volt), tank.drained.animate.set_value(0.0), run_time=0.8)
    scene.play(tank.drop.animate.set_value(wide.drop), tank.volume.animate.set_value(wide.volume), run_time=1.4)
    scene.play(tank.drained.animate.set_value(wide.volume), run_time=4.6, rate_func=linear)
    same = txt("same", cfg.FONT["small"], cfg.VOLTAGE).next_to(per, UP, buff=0.18)
    twice = txt(f"×{round(wide.work / base.work)}", cfg.FONT["body"], cfg.ENERGY_WH).next_to(tot, UP, buff=0.18)
    cap = chip("capacity = amount of charge", cfg.CAPACITY, cfg.FONT["small"]).move_to([-2.6, 3.3, 0])
    scene.play(FadeIn(same), FadeIn(twice, scale=1.2), FadeIn(cap, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 6, Indicate(tot.fill, color=cfg.ENERGY_WH, scale_factor=1.05), run_time=0.8)

    # --- 6. the name: ΔG = −nFE; two numbers, volts and ampere-hours ---------------------------------------------------------
    beat(scene, t, 6)
    drop_t.clear_updaters()
    clear(scene, run_time=0.6)
    law = eq([r"\Delta G", "=", "-", "n", "F", "E"], 96, cfg.WHITE).move_to([0, 1.7, 0])
    law[0].set_color(cfg.GIBBS)
    law[5].set_color(cfg.VOLTAGE)
    scene.play(Write(law), run_time=1.2)
    recall = note("from part two").next_to(law, UP, buff=0.35)
    scene.play(FadeIn(recall), run_time=0.4)
    scene.wait(1.6)
    e_side = VGroup(txt("E", cfg.FONT["section"], cfg.VOLTAGE), txt("energy per charge", cfg.FONT["small"], cfg.WHITE),
                    txt("→ volts", cfg.FONT["body"], cfg.VOLTAGE)).arrange(DOWN, buff=0.16).move_to([3.4, -1.05, 0])
    a_side = VGroup(txt("amount of reactant", cfg.FONT["small"], cfg.WHITE),
                    txt("→ ampere-hours", cfg.FONT["body"], cfg.CAPACITY)).arrange(DOWN, buff=0.16)
    a_side.move_to([-3.4, -0.85, 0])
    e_arrow = Arrow(law[5].get_bottom(), e_side.get_top(), buff=0.15, color=cfg.VOLTAGE, stroke_width=5)
    scene.play(GrowArrow(e_arrow), FadeIn(e_side, shift=DOWN * 0.1), run_time=0.8)
    scene.wait(2.8)
    scene.play(FadeIn(a_side, shift=DOWN * 0.1), run_time=0.7)
    scene.wait(2.4)
    pair = boxed(txt("volts and ampere-hours: two different numbers", cfg.FONT["body"], cfg.RESULT)).move_to([0, -3.05, 0])
    scene.play(FadeIn(pair, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(law[5], color=cfg.VOLTAGE, scale_factor=1.1)])
