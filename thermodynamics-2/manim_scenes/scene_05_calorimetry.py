"""Scene 05 — A thermometer reads chemistry. A projected 3D coffee-cup
calorimeter (``Calorimeter``: nested foam cups, water whose colour follows
its temperature, a turning stirrer) with a 2D thermometer reading °C to one
decimal. The parts are named: the system is the reacting chemicals (a soft
flame-coloured glow in the solution), the calorimeter is the vessel, water,
stirrer and thermometer. Releasing: the glow flares, orange arrows push out
into the water, the reading climbs; absorbing: arrows point in, the reading
falls; then back to 25.0 °C. The rule q_rxn = −q_cal (painted)
with "no leaks to the room". Heat capacity: "C = energy per kelvin",
C = 8 kJ/K (``CALORIMETER``). The reaction runs: a ripple marks energy spreading through the water,
and the thermometer rises from 25.0 to 26.5 °C, ΔT = 1.5 K,
a 3-2 ring for the prediction. On its own screen:
q_cal = (8 kJ/K)(1.5 K) = 12 kJ, and q_rxn = −12 kJ boxed.
"""

from manim_scenes.lesson_flow import *

K = pm.CALORIMETER
TINT = celsius_tint((K.t_start_c - 1.2, K.t_end_c + 0.3))


class Scene05Calorimetry(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "A thermometer reads chemistry")

    # --- 0. watch a temperature instead ----------------------------------------------------------------------------
    stage, cal = calorimeter_stage(at=[-3.9, -0.5, 0], kind="cup", zoom=1.25, yaw=0.3, pitch=0.36,
                                   temperature=K.t_start_c, tint=TINT)
    therm = Thermometer(cal.temp, at=[-0.7, -0.2, 0], height=3.6, low=K.t_start_c - 2.0, high=K.t_end_c + 1.0, unit="°C",
                        decimals=1, tint=TINT)
    show(scene, stage, 1.0)
    scene.play(FadeIn(therm), *stage.turn(yaw=0.45), run_time=1.0)
    watch = VGroup(txt("can't read a", cfg.FONT["body"], cfg.MUTED), txt("molecule's energy", cfg.FONT["body"], cfg.MUTED),
                   txt("so watch a temperature", cfg.FONT["section"], cfg.GOLD)).arrange(DOWN, buff=0.25)
    watch.move_to([4.2, 0.6, 0])
    fit_width(watch, 6.4)
    scene.play(FadeIn(watch[:2], shift=UP * 0.1), run_time=0.6)
    scene.wait(2.0)
    play_in(scene, t, 1, FadeIn(watch[2], shift=UP * 0.1), run_time=0.6)

    # --- 1. the system and the calorimeter ---------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(watch), run_time=0.4)
    name = result_label("calorimetry", cfg.GOLD, cfg.FONT["section"]).move_to([4.2, 2.4, 0])
    scene.play(FadeIn(name, shift=DOWN * 0.1), run_time=0.6)
    cal.flash.value = 0.25
    system = VGroup(txt("system:", cfg.FONT["body"], cfg.FLAME), txt("the reacting chemicals", cfg.FONT["body"], cfg.WHITE))
    system.arrange(DOWN, buff=0.2).move_to([4.2, 1.1, 0])
    fit_width(system, 6.6)
    scene.play(stage.fade(cal.glow, 1.0), FadeIn(system, shift=LEFT * 0.1), run_time=0.7)
    scene.wait(1.0)
    around = VGroup(txt("calorimeter:", cfg.FONT["body"], cfg.FOAM),
                    txt("vessel · water", cfg.FONT["body"], cfg.WHITE),
                    txt("stirrer · thermometer", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2)
    around.move_to([4.2, -0.7, 0])
    fit_width(around, 6.6)
    play_in(scene, t, 2, FadeIn(around, shift=LEFT * 0.1), run_time=0.7)

    # --- 2. releases → warms; absorbs → cools ------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(name), FadeOut(system), FadeOut(around), run_time=0.4)
    out, inn = cal.heat_arrows(True), cal.heat_arrows(False)
    hidden(*out, *inn)
    stage.add_overlay(*out, *inn)
    warm = VGroup(txt("releases", cfg.FONT["body"], cfg.HEAT), txt("→ warms", cfg.FONT["body"], cfg.HOT)).arrange(RIGHT, buff=0.25)
    cool = VGroup(txt("absorbs", cfg.FONT["body"], cfg.ICE), txt("→ cools", cfg.FONT["body"], cfg.ICE)).arrange(RIGHT, buff=0.25)
    warm.move_to([4.2, 1.2, 0])
    cool.move_to([4.2, -0.2, 0])
    scene.play(FadeIn(warm), cal.flash.to(stage, 0.8), *[stage.fade(v, 1.0) for v in out], cal.to_temp(K.t_start_c + 1.0),
               run_time=1.6)
    scene.play(*[stage.fade(v, 0.0) for v in out], cal.flash.to(stage, 0.15), run_time=0.4)
    scene.play(FadeIn(cool), *[stage.fade(v, 1.0) for v in inn], cal.to_temp(K.t_start_c - 1.0), run_time=1.8)
    play_in(scene, t, 3, *[stage.fade(v, 0.0) for v in inn], cal.to_temp(K.t_start_c), run_time=1.2)

    # --- 3. what one loses, the other gains --------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(warm), FadeOut(cool), run_time=0.4)
    leaks = chip("no leaks to the room", cfg.INSULATION, cfg.FONT["body"]).move_to([4.2, 1.8, 0])
    scene.play(FadeIn(leaks, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.6)
    rule = paint(eq([r"q_{\text{rxn}}", "=", "-", r"q_{\text{cal}}"], cfg.FONT["title"]),
                 {0: cfg.FLAME, 3: cfg.FOAM}).move_to([4.2, 0.2, 0])
    fit_width(rule, 6.6)
    play_in(scene, t, 4, Write(rule), run_time=1.2)

    # --- 4. heat capacity: energy per kelvin -----------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(leaks), FadeOut(rule), run_time=0.4)
    cap = VGroup(txt("heat capacity", cfg.FONT["section"], cfg.WHITE),
                 txt("energy to warm it by 1 K", cfg.FONT["body"], cfg.MUTED)).arrange(DOWN, buff=0.3).move_to([4.2, 1.4, 0])
    fit_width(cap, 6.6)
    scene.play(FadeIn(cap, shift=UP * 0.1), run_time=0.7)
    scene.wait(3.4)
    c_val = eq(rf"C={fx(K.heat_capacity)}\ \mathrm{{kJ\,K^{{-1}}}}", cfg.FONT["title"], cfg.FOAM).move_to([4.2, -0.5, 0])
    play_in(scene, t, 5, FadeIn(c_val, shift=UP * 0.1), run_time=0.7)

    # --- 5. the reaction runs: +1.5 K -----------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(cap), run_time=0.35)
    scene.play(c_val.animate.move_to([4.2, 2.2, 0]), run_time=0.5)
    spread = Knob(0.0)
    angle = np.linspace(0, TAU, 65)

    def ripple_points():
        radius = cal.r * (0.18 + 0.76 * spread())
        return np.column_stack([radius * np.cos(angle), np.full_like(angle, cal.water_y + 0.02), radius * np.sin(angle)])

    ripple = Curve(ripple_points, cfg.HEAT, width=3.0)
    ripple.bias = 0.45
    stage.add_body(ripple)
    scene.play(cal.flash.to(stage, 1.0), *[stage.fade(v, 1.0) for v in out],
               spread.to(stage, 1.0), stage.fade(ripple, 0.0, rate_func=lambda a: a**2),
               cal.stir.to(stage, PI, rate_func=linear), cal.to_temp(K.t_end_c, rate_func=smooth),
               *stage.turn(yaw=0.58, pitch=0.44), run_time=2.4)
    stage.drop(ripple)
    rise = eq(rf"\Delta T=+{fx(K.rise, 1)}\ \mathrm{{K}}", cfg.FONT["title"], cfg.HOT).move_to([4.2, 0.6, 0])
    scene.play(FadeIn(rise, shift=UP * 0.1), cal.flash.to(stage, 0.2), *[stage.fade(v, 0.0) for v in out], run_time=0.6)
    countdown(scene, [4.2, -1.5, 0], 2)

    # --- 6. degrees become kilojoules --------------------------------------------------------------------------------------
    beat(scene, t, 6)
    therm.clear_updaters()
    hide(scene, stage, 0.5, FadeOut(therm), FadeOut(c_val), FadeOut(rise))
    calc = eq([r"q_{\text{cal}}", "=", rf"({fx(K.heat_capacity)}\,\mathrm{{kJ\,K^{{-1}}}})", rf"({fx(K.rise, 1)}\,\mathrm{{K}})",
               "=", rf"{fx(K.q_cal)}\,\mathrm{{kJ}}"], cfg.FONT["title"])
    paint(calc, {0: cfg.FOAM, 2: cfg.FOAM, 3: cfg.HOT, 5: cfg.FOAM}).move_to([0, 1.3, 0])
    fit_width(calc, 12.6)
    scene.play(Write(calc), run_time=1.6)
    scene.wait(1.2)
    answer = boxed(eq(rf"q_{{\text{{rxn}}}}={rd.kj_tex(K.q_reaction, 0)}", cfg.FONT["title"], cfg.FLAME)).move_to([0, -0.6, 0])
    scene.play(FadeIn(answer, scale=1.05), run_time=0.7)
    scene.wait(1.6)
    became = txt("a temperature rise became an energy measurement", cfg.FONT["body"], cfg.WHITE).move_to([0, -2.4, 0])
    fit_width(became, 12.4)
    scene.play(FadeIn(became, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [Indicate(answer.body, color=cfg.WHITE, scale_factor=1.04)])
