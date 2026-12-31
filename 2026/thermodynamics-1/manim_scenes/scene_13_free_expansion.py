"""Scene 13 — Expansion without work (the reveal). The rigid insulated box on
a projected 3D stage (``VacuumBox``): bronze-edged walls, the gas in the
left third, a dark vacuum beyond a steel partition, a thermometer reading
300 K. The partition lifts out; the live gas streams into the empty side and
fills the box (volume ×3, ``FREE``). "Did it do work?" — a countdown. No:
nothing to push against — p_ext = 0, so w = 0; insulated, so q = 0; so
ΔU = q + w = 0, boxed. The thermometer never moved: 300 K → 300 K. Then one
comparison, side by side, from the same start: the insulated loaded piston
(``INSULATED``) expands and cools to 220 K (molecules ice blue), while the
box stays at 300 K. The answer to the lesson's question, in gold: a volume
change alone never tells you the work — ask what the gas pushed against.
A muted note closes: real gases can change temperature slightly
(attractions).
"""

from manim_scenes.lesson_flow import *

F, INS = pm.FREE, pm.INSULATED


class Scene13FreeExpansion(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "Expansion without work")

    # --- 0. a rigid insulated box: gas | vacuum -------------------------------------------------------------------
    stage = Stage(at=[-1.4, -0.6, 0], zoom=1.3, yaw=0.3, pitch=0.3, distance=18)
    box = VacuumBox(stage, n=110)
    gas_tag = Tag(txt("gas", cfg.FONT["body"], cfg.WARM_GAS), [-2.0, 1.55, 0])
    vac_tag = Tag(txt("vacuum", cfg.FONT["body"], cfg.PEXT), [1.0, 1.55, 0])
    stage.add_overlay(gas_tag, vac_tag)
    therm = Thermometer(lambda: box.temp(), at=[6.2, -0.4, 0], height=3.0, kelvin=True)
    show(scene, stage, 1.0)
    rigid = chip("rigid · insulated", cfg.INSULATION, cfg.FONT["body"]).move_to([-1.4, -3.15, 0])
    scene.play(FadeIn(rigid), FadeIn(therm), run_time=0.8)
    play_in(scene, t, 1, *stage.turn(yaw=0.45), run_time=3.0)

    # --- 1. remove the partition --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(box.lift.to(stage, 1.0), stage.fade(vac_tag, 0.0), run_time=1.2)
    play_in(scene, t, 2, stage.fade(box.partition, 0.0), run_time=0.5)

    # --- 2. the gas rushes in: volume ×3. Did it do work? -----------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(stage.fade(gas_tag, 0.0), FadeOut(rigid), run_time=0.5)
    times = result_label(f"volume ×{fx(F.volume_factor)}", cfg.VOLUME, cfg.FONT["section"]).move_to([-1.4, 3.0, 0])
    scene.play(FadeIn(times, shift=DOWN * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) - 3.6)
    ask = result_label("did it do work?", cfg.GOLD, cfg.FONT["section"]).move_to([4.3, 2.4, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.5)
    countdown(scene, [4.3, 1.1, 0], 3)

    # --- 3. nothing to push against: p_ext = 0, w = 0 ----------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), FadeOut(times), stage.glide([-3.0, -0.6, 0]), stage.zoom_to(1.0), run_time=0.8)
    lines = VGroup(eq(r"p_{\mathrm{ext}}=0", cfg.FONT["title"], cfg.PEXT),
                   paint(eq(["w", "=0"], cfg.FONT["title"]), {0: cfg.WORK}))
    lines.arrange(DOWN, buff=0.4).move_to([3.4, 1.4, 0])
    scene.play(FadeIn(lines[0], shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.8)
    play_in(scene, t, 4, FadeIn(lines[1], shift=DOWN * 0.1), run_time=0.6)

    # --- 4. insulated: q = 0, so ΔU = 0 ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    q0 = paint(eq(["q", "=0"], cfg.FONT["title"]), {0: cfg.HEAT}).next_to(lines, DOWN, buff=0.4)
    scene.play(FadeIn(q0, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.6)
    du = boxed(eq(rf"\Delta U={fx(F.du)}", cfg.FONT["title"], cfg.U_COLOR)).next_to(q0, DOWN, buff=0.45)
    play_in(scene, t, 5, FadeIn(du, scale=1.05), run_time=0.7)

    # --- 5. ideal gas: the temperature doesn't change ------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(lines), FadeOut(q0), FadeOut(du), run_time=0.4)
    same = result_label(f"{fx(F.start.t)} K → {fx(F.t2)} K", cfg.WARM_GAS, cfg.FONT["title"]).move_to([3.0, 1.4, 0])
    fit_width(same, 6.0)
    scene.play(FadeIn(same, shift=DOWN * 0.1), Indicate(therm.readout, color=cfg.WHITE), run_time=0.8)
    nocool = txt("no cooling", cfg.FONT["section"], cfg.RESULT).move_to([3.0, 0.0, 0])
    scene.wait(2.0)
    play_in(scene, t, 6, FadeIn(nocool, shift=UP * 0.1), run_time=0.6)

    # --- 6. one comparison from the same start ------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(same), FadeOut(nocool), FadeOut(therm), stage.glide([3.3, -0.9, 0]), stage.zoom_to(0.82),
               run_time=1.0)
    stage2, ins = cylinder_stage(at=[-4.8, -1.3, 0], zoom=0.95, yaw=0.35, pitch=0.26, litres=INS.start.v, loads=1,
                                 jacket=True, glass_top=height_of(INS.v2) + PISTON_T + 0.15)
    ins.couple(INS.temperature_at)
    t_left = Thermometer(lambda: ins.temp(), at=[-1.6, -0.5, 0], height=2.6, kelvin=True)
    t_right = Thermometer(lambda: box.temp(), at=[6.9, 0.6, 0], height=2.0, kelvin=True)
    heads = VGroup(txt("pushing a load", cfg.FONT["body"], cfg.WORK).move_to([-4.0, 3.0, 0]),
                   txt("into a vacuum", cfg.FONT["body"], cfg.PEXT).move_to([3.6, 3.0, 0]))
    show(scene, stage2, 0.6, FadeIn(t_left), FadeIn(t_right), FadeIn(heads))
    scene.play(ins.to_litres(INS.v2), run_time=4.0)
    cooled = txt(f"{fx(INS.t2)} K: cooled", cfg.FONT["body"], cfg.ICE).move_to([-4.0, 2.3, 0])
    kept = txt(f"{fx(F.t2)} K: no cooling", cfg.FONT["body"], cfg.WARM_GAS).move_to([3.6, 2.3, 0])
    scene.play(FadeIn(cooled, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 7, FadeIn(kept, shift=UP * 0.1), run_time=0.6)

    # --- 7. the answer -------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    hide(scene, stage2, 0.5, FadeOut(t_left), FadeOut(t_right), FadeOut(heads), FadeOut(cooled), FadeOut(kept))
    hide(scene, stage, 0.4)
    a1 = txt("a volume change alone", cfg.FONT["section"], cfg.WHITE)
    a2 = txt("never tells you the work", cfg.FONT["section"], cfg.WHITE)
    a3 = result_label("ask what the gas pushed against", cfg.GOLD, cfg.FONT["section"])
    answer = VGroup(a1, a2, a3).arrange(DOWN, buff=0.35).move_to([0, 0.6, 0])
    fit_width(answer, 12.4)
    scene.play(FadeIn(a1, shift=UP * 0.1), FadeIn(a2, shift=UP * 0.1), run_time=0.8)
    scene.wait(2.0)
    scene.play(FadeIn(a3, scale=1.04), run_time=0.8)
    track = txt("then track heat and work separately", cfg.FONT["body"], cfg.CYAN).move_to([0, -1.9, 0])
    scene.wait(1.6)
    play_in(scene, t, 8, FadeIn(track, shift=UP * 0.1), run_time=0.6)

    # --- 8. real gases -------------------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    real = note("real gases: a small change, from molecular attractions", cfg.MUTED, cfg.FONT["small"]).move_to([0, -3.0, 0])
    fit_width(real, 11.0)
    scene.play(FadeIn(real), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(a3.label, color=cfg.WHITE, scale_factor=1.03)])
