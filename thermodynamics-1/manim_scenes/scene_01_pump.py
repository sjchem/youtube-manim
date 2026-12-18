"""Scene 01 — The pump that gets hot. A projected 3D bicycle-pump barrel (the
hero ``Cylinder`` with a rod, T handle and capped outlet) holds a live gas
coloured by speed. A blue work arrow appears on the handle and the piston is
pushed down fast (2.2 L → 2.2/1.5 L); the model's quick-compression curve
(``PUMP.temperature``, illustrative) couples temperature to volume, so the
molecules turn from pale to coral and a numbered thermometer climbs during the stroke. The right side keeps two short labels: "no heater" and "only a push". Then the reverse: a squeezed gas under a load block drives the
piston up (1 L → 2.4 L) with a blue arrow pointing out. Then the strangest
case: the vacuum box (``VacuumBox``), whose partition lifts so the gas
spreads into the empty side — "no work done". The central question appears
beside it in gold and cyan, three chips (warm pump, lifting piston, empty
box) converge on "The First Law of Thermodynamics" before the title card:
Thermodynamics — How Energy Actually Moves, Visual Chemistry ·
Thermodynamics · Part 1, Data Alchemist.
"""

from manim_scenes.lesson_flow import *

PUMP = pm.PUMP
V_START = 2.2
V_END = V_START / PUMP.volume_ratio


class Scene01Pump(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")

    # --- 0. a bicycle pump, outlet blocked, pushed fast ----------------------------------------------------------
    stage, cyl = cylinder_stage(at=[-3.3, -1.0, 0], zoom=1.3, yaw=0.25, pitch=0.26, litres=V_START, pump=True,
                                glass_top=height_of(V_START) + PISTON_T + 0.25)
    cyl.couple(lambda litres: PUMP.temperature((V_START - litres) / (V_START - V_END)))
    push = hidden(work_vector(cyl, down=True, length=1.0))
    stage.add_overlay(push)
    # Show the sealed outlet as a physical fitting on the barrel base.
    nozzle_y = FLOOR - 0.1
    nozzle = Drum([1.37, nozzle_y, 0.56], 0.13, 0.28, cfg.STEEL, axis=RIGHT, sectors=2)
    cap = Drum([1.65, nozzle_y, 0.56], 0.19, 0.09, cfg.HOT, axis=RIGHT, sectors=2)
    stage.add_body(nozzle, cap)
    show(scene, stage, 1.0)
    blocked = chip("outlet blocked", cfg.MUTED).move_to([3.8, 2.45, 0])
    thermo = Thermometer(lambda: cyl.temp(), at=[0.6, -0.2, 0], height=3.2, kelvin=True)
    illus = note("illustrative temperature", cfg.MUTED, cfg.FONT["tiny"]).move_to([4.3, 3.35, 0])
    scene.play(FadeIn(blocked, shift=DOWN * 0.1), *stage.turn(yaw=0.45), run_time=1.4)
    scene.play(FadeIn(thermo), FadeIn(illus), run_time=0.7)
    cue(scene, t, 5.2)
    scene.play(stage.fade(push, 1.0), run_time=0.4)
    play_in(scene, t, 1, cyl.to_litres(V_END, rate_func=smooth), *stage.turn(yaw=0.57, pitch=0.32), run_time=1.2)

    # --- 1. it's warmer: no flame, no heater, no reaction ----------------------------------------------------------
    beat(scene, t, 1)
    warmer = txt("warmer", cfg.FONT["title"], cfg.HOT).move_to([4.3, 1.6, 0])
    scene.play(FadeOut(blocked), stage.fade(push, 0.0), run_time=0.8)
    scene.play(FadeIn(warmer, shift=UP * 0.1), run_time=0.6)
    no_heat = txt("no heater", cfg.FONT["body"], cfg.MUTED).move_to([4.3, 0.52, 0])
    scene.play(FadeIn(no_heat, shift=UP * 0.1), run_time=0.65)
    scene.wait(1.75)
    only = chip("only a push", cfg.WORK, cfg.FONT["section"]).move_to([4.3, -1.05, 0])
    play_in(scene, t, 2, FadeIn(only, shift=UP * 0.1), run_time=0.7)

    # --- 2. the other way: squeezed gas lifts a weight --------------------------------------------------------------
    beat(scene, t, 2)
    gone = [m for m in scene.mobjects if m is not stage and not getattr(m, "_is_project_background", False)]
    hide(scene, stage, 0.7, *[FadeOut(m) for m in gone])
    stage2, lift = cylinder_stage(at=[-3.0, -1.3, 0], zoom=1.2, yaw=0.4, pitch=0.24, litres=1.0, loads=1,
                                  temperature=pm.START.t, glass_top=height_of(2.6) + PISTON_T)
    out = hidden(work_vector(lift, down=False, length=1.0))
    out.start = lambda: lift.piston_top() + np.array([0.75, 0.1, 0.0])
    out.end = lambda: lift.piston_top() + np.array([0.75, 1.25, 0.0])
    stage2.add_overlay(out)
    show(scene, stage2, 0.8)
    squeezed = chip("squeezed gas", cfg.WARM_GAS).move_to([3.6, 2.3, 0])
    scene.play(FadeIn(squeezed, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(0.8)
    scene.play(stage2.fade(out, 1.0), run_time=0.4)
    scene.play(lift.to_litres(2.4), *stage2.turn(yaw=0.6), run_time=3.2)
    lifts = result_label("it lifts a weight", cfg.WORK, cfg.FONT["section"]).move_to([3.6, 0.6, 0])
    world = txt("energy → the outside world", cfg.FONT["body"], cfg.WHITE).move_to([3.6, -0.5, 0])
    fit_width(world, 6.6)
    scene.play(FadeIn(lifts, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 3, FadeIn(world, shift=UP * 0.1), run_time=0.7)

    # --- 3. stranger: a gas rushing into an empty box ---------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage2, 0.7, FadeOut(squeezed), FadeOut(lifts), FadeOut(world))
    stage3 = Stage(at=[0.0, -0.3, 0], zoom=1.35, yaw=0.32, pitch=0.3, distance=18)
    box = VacuumBox(stage3)
    gas_tag = Tag(txt("gas", cfg.FONT["small"], cfg.WARM_GAS), [-2.0, 1.45, 0])
    vac_tag = Tag(txt("vacuum", cfg.FONT["small"], cfg.PEXT), [1.6, 1.45, 0])
    stage3.add_overlay(gas_tag, vac_tag)
    show(scene, stage3, 0.8)
    scene.wait(1.6)
    scene.play(box.lift.to(stage3, 1.0), run_time=1.4)
    scene.play(stage3.fade(box.partition, 0.0), run_time=0.5)
    scene.wait(2.5)
    none = chip("no work done", cfg.WORK, cfg.FONT["body"]).move_to([0, -3.0, 0])
    play_in(scene, t, 4, FadeIn(none, shift=UP * 0.1), run_time=0.7)

    # --- 4. the question --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(none), stage3.glide([-4.2, -0.8, 0]), stage3.zoom_to(0.72), stage3.fade(gas_tag, 0.0),
               stage3.fade(vac_tag, 0.0), run_time=1.2)
    q1 = result_label("Where does the energy go?", cfg.GOLD, cfg.FONT["title"])
    q2 = txt("and how do we keep score?", cfg.FONT["section"], cfg.CYAN)
    fit_width(q1, 7.6)
    fit_width(q2, 7.2)
    q1.move_to([3.6, 1.3, 0])
    q2.move_to([3.6, 0.1, 0])
    scene.play(FadeIn(q1, shift=DOWN * 0.12), run_time=0.9)
    scene.wait(1.6)
    play_in(scene, t, 5, FadeIn(q2, shift=UP * 0.1), run_time=0.8)

    # --- 5. one story, one rule ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage3, 0.6, FadeOut(q1), FadeOut(q2))
    stories = VGroup(chip("warm pump", cfg.HOT, cfg.FONT["body"]), chip("lifting piston", cfg.WORK, cfg.FONT["body"]),
                     chip("empty box", cfg.PEXT, cfg.FONT["body"])).arrange(RIGHT, buff=0.55).move_to([0, 1.2, 0])
    fit_width(stories, 13.0)
    scene.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in stories], lag_ratio=0.35), run_time=1.6)
    cue(scene, t, beat_time(scene, 5) + 6.2)
    rule = result_label("The First Law of Thermodynamics", cfg.GOLD, cfg.FONT["section"]).move_to([0, -1.2, 0])
    fit_width(rule, 12.8)
    arrows = VGroup(*[Arrow(c.get_bottom(), rule.get_top() + RIGHT * 0.9 * (k - 1), buff=0.15, color=cfg.MUTED,
                            stroke_width=4) for k, c in enumerate(stories)])
    scene.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), run_time=1.0)
    play_in(scene, t, 6, FadeIn(rule, shift=UP * 0.1), run_time=0.8)

    # --- 6. title card ------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.5, 0])
    series = txt(f"{cfg.SERIES_LABEL} · {cfg.PROJECT_PART}", cfg.FONT["body"], cfg.WHITE).move_to([0, -1.55, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -2.4, 0])
    scene.play(FadeIn(card, scale=1.04), run_time=1.0)
    scene.play(FadeIn(series, shift=UP * 0.1), FadeIn(brand), run_time=0.7)
    finish(scene, t, fill=lambda left: [card.animate(rate_func=there_and_back).scale(1.02)])
