"""Scene 06 — Heat and work: two doors. The hero cylinder (with a pump rod)
beside its thermometer and the gold U account tank, whose level follows the
temperature (ideal gas). First door: the hot plate glows under the cylinder,
orange arrows cross the floor, the gas warms 300 → 350 K and the tank rises —
named "heat q" (because of a temperature difference). The gas cools back,
the plate goes, a bronze insulating jacket wraps the cylinder; second door:
a blue arrow pushes the piston in (2.4 → 1.6 L, quick-compression curve) and
the gas warms again — named "work w" (a force moving the boundary). Then the
key idea on its own screen: a teal system box holding a gold U, with an
orange q and a blue w crossing its edge — "has U; q and w cross, during a
process". Last, the bank: a gold coin arrow labelled "transfer" flows into
an account; when it arrives the label fades and only the balance remains —
the gas stores no "heat", its U changed.
"""

from manim_scenes.lesson_flow import *

V0, V1 = 2.4, 1.6


class Scene06HeatWork(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "Heat and work: two doors")

    # --- 0. the cylinder, its thermometer and its account --------------------------------------------------------
    stage, cyl = cylinder_stage(at=[-4.0, -0.9, 0], zoom=1.15, yaw=0.35, pitch=0.3, litres=V0, pump=True,
                                glass_top=height_of(V0) + PISTON_T + 0.2)
    therm = Thermometer(lambda: cyl.temp(), at=[-0.6, -0.2, 0], height=3.2, kelvin=True)
    tank = AccountTank(at=[1.5, -0.4, 0], width=1.4, height=3.2, level=0.42)
    tank.add_updater(lambda m: setattr(m.level, "value", 0.42 * cyl.temp() / pm.START.t))
    show(scene, stage, 0.8)
    play_in(scene, t, 1, FadeIn(therm), FadeIn(tank), run_time=0.8)

    # --- 1. door one: heat ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    arrows = hidden(*heat_vectors(cyl))
    stage.add_overlay(*arrows)
    scene.play(*cyl.fade([cyl.plate, cyl.plate_glow], 1.0), run_time=0.6)
    scene.play(*[stage.fade(a, 1.0) for a in arrows], run_time=0.5)
    scene.play(cyl.to_temp(350), run_time=3.0)
    heat = VGroup(txt("heat", cfg.FONT["title"], cfg.HEAT), eq("q", cfg.FONT["title"], cfg.HEAT)).arrange(RIGHT, buff=0.35)
    heat.move_to([5.0, 1.6, 0])
    why = txt("a temperature difference", cfg.FONT["body"], cfg.WHITE).move_to([5.0, 0.5, 0])
    fit_width(why, 5.2)
    scene.play(FadeIn(heat, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 2, FadeIn(why), run_time=0.6)

    # --- 2. door two: insulate, then push -------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(*cyl.fade([cyl.plate, cyl.plate_glow], 0.0), *[stage.fade(a, 0.0) for a in arrows],
               cyl.to_temp(pm.START.t), FadeOut(heat), FadeOut(why), run_time=1.4)
    scene.play(*cyl.fade([*cyl.jacket, *cyl.jacket_rims], 1.0), run_time=0.9)
    insulated = chip("insulated", cfg.INSULATION, cfg.FONT["body"]).move_to([5.0, 2.5, 0])
    scene.play(FadeIn(insulated), run_time=0.5)
    push = hidden(work_vector(cyl, down=True, length=1.0))
    stage.add_overlay(push)
    cyl.couple(lambda litres: pm.PUMP.temperature(np.clip((V0 - litres) / (V0 - V0 / pm.PUMP.volume_ratio), 0, 1)))
    scene.wait(0.8)
    scene.play(stage.fade(push, 1.0), run_time=0.4)
    scene.play(cyl.to_litres(V1, rate_func=rush_into), run_time=1.4)
    work = VGroup(txt("work", cfg.FONT["title"], cfg.WORK), eq("w", cfg.FONT["title"], cfg.WORK)).arrange(RIGHT, buff=0.35)
    work.move_to([5.0, 1.0, 0])
    how = txt("a force moving the boundary", cfg.FONT["body"], cfg.WHITE).move_to([5.0, -0.1, 0])
    fit_width(how, 5.4)
    scene.play(FadeIn(work, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 3, FadeIn(how), run_time=0.6)

    # --- 3. the key idea: a system HAS U; q and w CROSS --------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.5, FadeOut(therm), FadeOut(tank), FadeOut(insulated), FadeOut(work), FadeOut(how))
    box = RoundedRectangle(width=4.4, height=3.4, corner_radius=0.3, stroke_color=cfg.BOUNDARY, stroke_width=6,
                           fill_color=cfg.PANEL, fill_opacity=0.6).move_to([-2.6, -0.3, 0])
    u = eq("U", cfg.FONT["hero"] * 1.3, cfg.U_COLOR).move_to(box)
    has = txt("has U", cfg.FONT["section"], cfg.U_COLOR).next_to(box, UP, buff=0.3)
    q_in = flow_arrow(box.get_left() + LEFT * 2.6 + UP * 0.6, box.get_left() + RIGHT * 0.5 + UP * 0.6, cfg.HEAT, "q", UP)
    w_in = flow_arrow(box.get_right() + RIGHT * 2.4 + DOWN * 0.7, box.get_right() + LEFT * 0.5 + DOWN * 0.7, cfg.WORK, "w",
                      DOWN)
    scene.play(Create(box), FadeIn(has), run_time=0.8)
    scene.play(Write(u), run_time=0.7)
    scene.wait(1.2)
    scene.play(FadeIn(q_in, shift=RIGHT * 0.3), run_time=0.7)
    scene.play(FadeIn(w_in, shift=LEFT * 0.3), run_time=0.7)
    cross = txt("q and w: energy crossing,", cfg.FONT["body"], cfg.WHITE)
    during = txt("during a process", cfg.FONT["body"], cfg.WHITE)
    note_ = VGroup(cross, during).arrange(DOWN, buff=0.2).move_to([3.9, 2.4, 0])
    fit_width(note_, 6.0)
    play_in(scene, t, 4, FadeIn(note_, shift=DOWN * 0.1), run_time=0.8)

    # --- 4. like a bank: the account holds money, not "transfer" -------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    bank = AccountTank(at=[1.6, -0.4, 0], width=1.8, height=3.4, level=0.35)
    bank.name.become(txt("account", cfg.FONT["body"], cfg.U_COLOR).next_to(bank.frame, UP, buff=0.2))
    coin_path = flow_arrow([-5.0, 0.6, 0], [0.4, 0.6, 0], cfg.GOLD, None)
    tag = chip("transfer", cfg.GOLD, cfg.FONT["body"]).move_to([-2.4, 1.6, 0])
    scene.play(FadeIn(bank), run_time=0.6)
    scene.play(FadeIn(coin_path, shift=RIGHT * 0.3), FadeIn(tag), run_time=0.8)
    scene.play(bank.to(0.68), run_time=1.6)
    scene.play(FadeOut(coin_path), tag.animate.set_opacity(0.3), run_time=0.8)
    scene.play(Create(strike(tag)), run_time=0.5)
    holds = txt("holds money, not 'transfer'", cfg.FONT["body"], cfg.WHITE).move_to([1.6, -2.8, 0])
    fit_width(holds, 7.0)
    scene.play(FadeIn(holds), run_time=0.6)
    scene.wait(1.6)
    gas = txt("gas: no stored 'heat' — U changed", cfg.FONT["body"], cfg.RESULT).move_to([0.6, 2.9, 0])
    fit_width(gas, 9.0)
    scene.play(FadeIn(gas, shift=DOWN * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [Indicate(bank.liquid, color=cfg.U_COLOR, scale_factor=1.02)])
