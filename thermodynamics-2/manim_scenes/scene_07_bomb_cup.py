"""Scene 07 — Two calorimeters, two answers. A projected 3D bomb calorimeter
(``Calorimeter(kind='bomb')``): an insulated bucket of water holding a sealed
steel bomb with ignition wires. "Fixed volume — no piston — w = 0"; the bomb
fires (a flash, orange arrows into the water, the water warms) and
q_V = ΔU is boxed in gold. Food energy values trace back to such bombs
(chips). Then the coffee cup on its own stage, open to the air (periwinkle
arrows on its open top): q_p = ΔH, boxed in rose. On a clean screen one mole
of CO burns: rigid bomb q_V = −281.8 kJ, constant pressure q_p = −283.0 kJ
(``BOMB_CUP``: ΔU = ΔH − Δn_g RT, Δn_g = −½). Why: a 2D piston over the
shrinking gas (1½ mol → 1 mol) is pushed down by the air (blue arrow,
"w > 0"), and ≈ 1 kJ more heat comes out. Last: constant volume → ΔU,
constant pressure → ΔH.
"""

from manim_scenes.lesson_flow import *

B = pm.BOMB_CUP
TINT = celsius_tint((24.5, 27.0))


class Scene07BombCup(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "Two calorimeters, two answers")

    # --- 0. the bomb ---------------------------------------------------------------------------------------------------
    stage, bomb = calorimeter_stage(at=[-3.8, -0.4, 0], kind="bomb", zoom=1.3, yaw=0.35, pitch=0.34, tint=TINT)
    show(scene, stage, 1.0)
    parts = VGroup(txt("thick steel bomb, sealed", cfg.FONT["body"], cfg.METAL), txt("sitting in water", cfg.FONT["body"], cfg.WATER))
    parts.arrange(DOWN, buff=0.35).move_to([3.8, 1.2, 0])
    fit_width(parts, 6.6)
    scene.play(FadeIn(parts[0], shift=LEFT * 0.1), *stage.turn(yaw=0.5), run_time=0.9)
    scene.wait(1.2)
    play_in(scene, t, 1, FadeIn(parts[1], shift=LEFT * 0.1), run_time=0.6)

    # --- 1. fixed volume: no work, all heat: q_V = ΔU ------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(parts), run_time=0.4)
    fixed = VGroup(chip("fixed volume", cfg.U_COLOR, cfg.FONT["body"]),
                   eq(r"\text{no piston}\ \Rightarrow\ w=0", cfg.FONT["body"], cfg.WORK)).arrange(DOWN, buff=0.4)
    fixed.move_to([3.8, 1.8, 0])
    fit_width(fixed, 6.6)
    scene.play(FadeIn(fixed[0], shift=LEFT * 0.1), run_time=0.5)
    scene.wait(0.8)
    scene.play(FadeIn(fixed[1], shift=LEFT * 0.1), run_time=0.6)
    arrows = bomb.heat_arrows(True)
    hidden(*arrows)
    stage.add_overlay(*arrows)
    scene.play(stage.fade(bomb.glow, 1.0), bomb.flash.to(stage, 1.0, rate_func=rush_into), run_time=0.5)
    scene.play(*[stage.fade(v, 1.0) for v in arrows], bomb.flash.to(stage, 0.15), bomb.to_temp(26.2), run_time=2.2)
    qv = boxed(paint(eq([r"q_V", "=", r"\Delta U"], cfg.FONT["title"]), {0: cfg.HEAT, 2: cfg.U_COLOR}), cfg.U_COLOR)
    qv.move_to([3.8, -0.6, 0])
    play_in(scene, t, 2, FadeIn(qv, scale=1.05), *[stage.fade(v, 0.0) for v in arrows], run_time=0.7)

    # --- 2. food energy traces back to bombs -----------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(fixed), run_time=0.35)
    scene.play(qv.animate.move_to([3.8, 2.4, 0]), run_time=0.5)
    food = VGroup(chip("food energy values", cfg.GOLD, cfg.FONT["body"]),
                  txt("dried sample + pure oxygen", cfg.FONT["body"], cfg.WHITE),
                  txt("→ watch the water warm", cfg.FONT["body"], cfg.HOT)).arrange(DOWN, buff=0.35).move_to([3.8, 0.0, 0])
    fit_width(food, 6.6)
    for row in food:
        scene.play(FadeIn(row, shift=UP * 0.1), run_time=0.5)
        scene.wait(1.1)
    play_in(scene, t, 3, Wait(), run_time=0.3)

    # --- 3. the coffee cup: open to the air, q_p = ΔH ------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(food), FadeOut(qv))
    stage2, cup = calorimeter_stage(at=[-3.8, -0.7, 0], kind="cup", zoom=1.25, yaw=0.3, pitch=0.36, tint=TINT)
    air = [Vector([x, 3.0, 0.0], [x, 1.75, 0.0], cfg.PEXT, width=0.08, tip=0.24) for x in (-0.8, 0.8)]
    hidden(*air)
    stage2.add_overlay(*air)
    show(scene, stage2, 0.9)
    words_ = VGroup(txt("two nested foam cups", cfg.FONT["body"], cfg.FOAM), txt("a reaction in solution", cfg.FONT["body"], cfg.FLAME),
                    txt("open to the air", cfg.FONT["body"], cfg.PEXT)).arrange(DOWN, buff=0.3).move_to([3.8, 1.6, 0])
    fit_width(words_, 6.6)
    scene.play(FadeIn(words_[0], shift=LEFT * 0.1), run_time=0.5)
    scene.wait(0.8)
    scene.play(FadeIn(words_[1], shift=LEFT * 0.1), stage2.fade(cup.glow, 1.0), cup.flash.to(stage2, 0.5), run_time=0.6)
    scene.wait(0.8)
    scene.play(FadeIn(words_[2], shift=LEFT * 0.1), *[stage2.fade(v, 1.0) for v in air], run_time=0.6)
    scene.wait(1.2)
    qp = boxed(paint(eq([r"q_p", "=", r"\Delta H"], cfg.FONT["title"]), {0: cfg.HEAT, 2: cfg.ENTHALPY}), cfg.ENTHALPY)
    qp.move_to([3.8, -1.4, 0])
    play_in(scene, t, 4, FadeIn(qp, scale=1.05), run_time=0.7)

    # --- 4. one mole of CO, both ways ----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage2, 0.5, FadeOut(words_), FadeOut(qp))
    burn = chem("CO + \\tfrac12 O_2 -> CO_2", cfg.FONT["section"]).move_to([0, 2.4, 0])
    scene.play(FadeIn(burn, shift=DOWN * 0.1), run_time=0.6)
    rows = VGroup(
        VGroup(txt("rigid bomb", cfg.FONT["body"], cfg.METAL), eq(rf"q_V={rd.kj_tex(B.q_v)}", cfg.FONT["title"], cfg.U_COLOR)),
        VGroup(txt("constant pressure", cfg.FONT["body"], cfg.PEXT), eq(rf"q_p={rd.kj_tex(B.q_p)}", cfg.FONT["title"], cfg.ENTHALPY)))
    for k, row in enumerate(rows):
        row[0].move_to([-3.2, 0.7 - 1.6 * k, 0])
        row[1].move_to([2.4, 0.7 - 1.6 * k, 0])
    scene.play(FadeIn(rows[0], shift=UP * 0.1), run_time=0.7)
    scene.wait(2.8)
    play_in(scene, t, 5, FadeIn(rows[1], shift=UP * 0.1), run_time=0.7)

    # --- 5. the gas shrinks; the air pushes in --------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    level = ValueTracker(0.0)
    body = Rectangle(width=3.0, height=4.6, stroke_color=cfg.GLASS, stroke_width=5).move_to([-3.9, -0.6, 0])
    full = body.height - 0.45                     # gas column before the reaction
    drop = full * (1.0 - B.volume_ratio)          # same T and p: volume ∝ moles of gas
    top_y = lambda: body.get_bottom()[1] + full - level.get_value() * drop  # noqa: E731
    gas = always_redraw(lambda: Rectangle(width=2.9, height=top_y() - body.get_bottom()[1] - 0.04, stroke_width=0,
                                          fill_color=cfg.WARM_GAS, fill_opacity=0.45).move_to(
        [body.get_x(), (top_y() + body.get_bottom()[1]) / 2, 0]))
    piston = always_redraw(lambda: Rectangle(width=2.9, height=0.28, stroke_width=0, fill_color=cfg.STEEL,
                                             fill_opacity=1).move_to([body.get_x(), top_y() + 0.14, 0]))
    push = always_redraw(lambda: Arrow([body.get_x(), top_y() + 1.9, 0], [body.get_x(), top_y() + 0.35, 0], buff=0,
                                       color=cfg.WORK, stroke_width=10, max_tip_length_to_length_ratio=0.3))
    scene.play(FadeIn(body), FadeIn(gas), FadeIn(piston), run_time=0.6)
    moles = eq(rf"{rd.mixed_tex(B.gas_before)}\ \mathrm{{mol\ gas}}\ \longrightarrow\ {rd.mixed_tex(B.gas_after)}\ \mathrm{{mol}}",
               cfg.FONT["section"], cfg.WARM_GAS)
    moles.move_to([3.0, 1.8, 0])
    fit_width(moles, 7.6)
    scene.play(FadeIn(moles, shift=UP * 0.1), FadeIn(push), level.animate.set_value(1.0), run_time=2.2)
    pushes = eq(r"\text{the air pushes in: } w>0", cfg.FONT["section"], cfg.WORK).move_to([3.0, 0.4, 0])
    more = eq(rf"\approx {fx(B.gap)}\ \mathrm{{kJ}}\ \text{{more heat out}}", cfg.FONT["section"], cfg.HEAT).move_to([3.0, -1.0, 0])
    fit_width(pushes, 7.4)
    fit_width(more, 7.4)
    scene.play(FadeIn(pushes, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    play_in(scene, t, 6, FadeIn(more, shift=UP * 0.1), run_time=0.6)

    # --- 6. conditions decide the meaning -------------------------------------------------------------------------------------
    beat(scene, t, 6)
    for m in (gas, piston, push):
        m.clear_updaters()
    clear(scene, run_time=0.5)
    pairs = VGroup(
        VGroup(chip("constant volume", cfg.METAL, cfg.FONT["section"]), eq(r"\Rightarrow\ \Delta U", cfg.FONT["title"], cfg.U_COLOR)),
        VGroup(chip("constant pressure", cfg.PEXT, cfg.FONT["section"]), eq(r"\Rightarrow\ \Delta H", cfg.FONT["title"], cfg.ENTHALPY)))
    for k, pair in enumerate(pairs):
        pair.arrange(RIGHT, buff=0.5).move_to([0, 1.0 - 1.8 * k, 0])
    scene.play(FadeIn(pairs[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.6)
    scene.play(FadeIn(pairs[1], shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(pairs, color=cfg.WHITE, scale_factor=1.02)])
