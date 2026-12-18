"""Scene 09 — The state matters. A 2D level diagram: the elements
H₂ + ½O₂ at zero, H₂O(g) at −241.8 and H₂O(l) at −285.8 kJ/mol
(``WATER_STATES``, scale ∝ kJ). Two orange arrows fall from the elements to
each floor; the 44.0 gap between the floors is braced: "same formula,
different state, different enthalpy" and the chip "always write (s), (l),
(g)". Then one mole of argon warmed by the same 1 K in two projected 3D
cylinders (``ARGON``): a locked lid (constant volume) and a free piston
(constant pressure, the piston rises — exaggerated). Predict which needs
more heat. Heat bars ∝ joules: rigid 12.5 J (orange); piston 12.5 J +
8.3 J (blue, the push on the air) = 20.8 J. C_p − C_v = R boxed.
"""

from manim_scenes.lesson_flow import *

W = pm.WATER_STATES
A = pm.ARGON


class Scene09States(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "The state matters")

    # --- 0. two floors for water -------------------------------------------------------------------------------------------
    lv = Levels(y0=2.3, scale=4.4 / -W.liquid)
    zero = lv.bar(0.0, -6.2, -0.4, cfg.WHITE)
    gas_bar = lv.bar(W.vapour, -6.2, -0.4, cfg.WATER)
    liq_bar = lv.bar(W.liquid, -6.2, -0.4, cfg.CYAN)
    tags = VGroup(chem(r"H_2 + \tfrac12 O_2", cfg.FONT["body"]).next_to(zero, UP, buff=0.15),
                  chem("H_2O(g)", cfg.FONT["body"], cfg.WATER).next_to(gas_bar, LEFT, buff=0.25).shift(UP * 0.3),
                  chem("H_2O(l)", cfg.FONT["body"], cfg.CYAN).next_to(liq_bar, LEFT, buff=0.25).shift(DOWN * 0.3))
    tags[1].align_to(gas_bar, LEFT).shift(RIGHT * 0.1)
    tags[2].align_to(liq_bar, LEFT).shift(RIGHT * 0.1)
    scene.play(Create(zero.line), FadeIn(zero[0]), FadeIn(tags[0]), run_time=0.7)
    scene.play(LaggedStart(Create(gas_bar), Create(liq_bar), lag_ratio=0.4), FadeIn(tags[1:]), run_time=1.2)
    play_in(scene, t, 1, Wait(), run_time=0.3)

    # --- 1. make water: liquid releases 44 more ------------------------------------------------------------------------------
    beat(scene, t, 1)
    down_g = lv.arrow(0.0, W.vapour, -3.2, cfg.DOWNHILL)
    down_l = lv.arrow(0.0, W.liquid, -1.4, cfg.DOWNHILL)
    scene.play(down_g.grow_in(run_time=1.2))
    scene.play(down_l.grow_in(run_time=1.2))
    gap = BraceBetweenPoints([-0.3, lv.y(W.vapour), 0], [-0.3, lv.y(W.liquid), 0], RIGHT, color=cfg.GOLD)
    gap_val = eq(rf"{fx(W.gap, 1)}\ \mathrm{{kJ\,mol^{{-1}}}}", cfg.FONT["section"], cfg.GOLD).next_to(gap, RIGHT, buff=0.2)
    gap_say = txt("more released", cfg.FONT["body"], cfg.WHITE).next_to(gap_val, DOWN, buff=0.25)
    scene.play(GrowFromCenter(gap), FadeIn(gap_val), run_time=0.8)
    play_in(scene, t, 2, FadeIn(gap_say, shift=UP * 0.1), run_time=0.6)

    # --- 2. same formula, different state ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    rule = VGroup(txt("same formula", cfg.FONT["body"], cfg.WHITE), txt("different state", cfg.FONT["body"], cfg.WATER),
                  txt("different enthalpy", cfg.FONT["body"], cfg.ENTHALPY)).arrange(DOWN, buff=0.25).move_to([4.6, 2.3, 0])
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in rule], lag_ratio=0.45), run_time=1.6)
    scene.wait(1.2)
    always = chip("always write (s), (l), (g)", cfg.GOLD, cfg.FONT["body"]).move_to([4.4, 0.1, 0])
    play_in(scene, t, 3, FadeIn(always, shift=UP * 0.1), run_time=0.6)

    # --- 3. heating a gas: a locked lid ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for a in (down_g, down_l):
        a.clear_updaters()
    clear(scene, run_time=0.5)
    st1, rigid = cylinder_stage(at=[-4.7, -0.55, 0], zoom=0.95, yaw=0.3, pitch=0.3, litres=2.0, n=40, plate=True)
    st2, free = cylinder_stage(at=[-0.7, -0.55, 0], zoom=0.95, yaw=0.3, pitch=0.3, litres=2.0, n=40, plate=True, seed=2)
    heat1, heat2 = heat_vectors(rigid, 2), heat_vectors(free, 2)
    hidden(*heat1, *heat2)
    st1.add_overlay(*heat1)
    st2.add_overlay(*heat2)
    push = work_vector(free, down=False, length=1.0)
    hidden(push)
    st2.add_overlay(push)
    show(scene, st1, 0.8)
    lid = VGroup(txt("locked lid", cfg.FONT["body"], cfg.METAL), eq(r"V\ \text{fixed}", cfg.FONT["body"], cfg.U_COLOR))
    lid.arrange(DOWN, buff=0.15).move_to([-4.7, 2.55, 0])
    scene.play(FadeIn(lid), run_time=0.5)
    scene.play(*[st1.fade(v, 1.0) for v in heat1], rigid.to_temp(330.0), run_time=1.6)
    all_u = txt("every joule → U", cfg.FONT["section"], cfg.U_COLOR).move_to([4.6, 1.0, 0])
    play_in(scene, t, 4, FadeIn(all_u, shift=UP * 0.1), run_time=0.6)

    # --- 4. a free piston; predict ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    show(scene, st2, 0.8)
    free_tag = VGroup(txt("free piston", cfg.FONT["body"], cfg.PEXT), eq(r"p\ \text{fixed}", cfg.FONT["body"], cfg.PEXT))
    free_tag.arrange(DOWN, buff=0.15).move_to([-0.7, 2.55, 0])
    scene.play(FadeIn(free_tag), run_time=0.5)
    scene.play(*[st2.fade(v, 1.0) for v in heat2], free.to_temp(330.0), free.to_litres(2.5), st2.fade(push, 1.0),
               run_time=2.0)
    exag = note("warming and rise exaggerated", cfg.MUTED, cfg.FONT["small"]).move_to([-2.7, -3.4, 0])
    scene.play(FadeOut(all_u), run_time=0.3)
    scene.play(FadeIn(exag), run_time=0.4)
    which = VGroup(txt("same +1 K", cfg.FONT["body"], cfg.WHITE), txt("which needs more heat?", cfg.FONT["body"], cfg.GOLD))
    which.arrange(DOWN, buff=0.3).move_to([4.6, 1.6, 0])
    scene.play(FadeIn(which, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [4.6, -0.6, 0], 3)

    # --- 5. the piston: the extra is R ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(which), run_time=0.35)
    head = txt(f"{fx(A.moles)} mol argon, +{fx(A.dt)} K", cfg.FONT["body"], cfg.WHITE).move_to([4.6, 2.7, 0])
    scene.play(FadeIn(head), run_time=0.4)
    per = 0.2            # screen units per joule
    x0 = 2.0
    bar_v = Rectangle(width=A.q_rigid * per, height=0.55, stroke_width=0, fill_color=cfg.HEAT, fill_opacity=0.9)
    bar_v.move_to([x0, 1.1, 0], aligned_edge=LEFT)
    bar_p1 = bar_v.copy().move_to([x0, -0.8, 0], aligned_edge=LEFT)
    bar_p2 = Rectangle(width=A.extra * per, height=0.55, stroke_width=0, fill_color=cfg.WORK, fill_opacity=0.9)
    bar_p2.next_to(bar_p1, RIGHT, buff=0)
    lab_v = eq(rf"C_V={fx(A.cv, 1)}\ \mathrm{{J}}", cfg.FONT["body"], cfg.HEAT).next_to(bar_v, UP, buff=0.15, aligned_edge=LEFT)
    lab_p = eq(rf"C_p={fx(A.cp, 1)}\ \mathrm{{J}}", cfg.FONT["body"], cfg.ENTHALPY).next_to(bar_p1, UP, buff=0.15,
                                                                                         aligned_edge=LEFT)
    lab_r = eq(rf"+{fx(A.extra, 1)}", cfg.FONT["body"], cfg.WORK).next_to(bar_p2, DOWN, buff=0.15)
    scene.play(GrowFromEdge(bar_v, LEFT), FadeIn(lab_v), run_time=0.8)
    scene.play(GrowFromEdge(bar_p1, LEFT), FadeIn(lab_p), run_time=0.8)
    scene.play(GrowFromEdge(bar_p2, LEFT), FadeIn(lab_r), run_time=0.8)
    law = boxed(paint(eq(["C_p", "-", "C_V", "=", "R"], cfg.FONT["title"]), {0: cfg.ENTHALPY, 2: cfg.HEAT, 4: cfg.WORK}))
    law.move_to([4.6, -2.6, 0])
    scene.play(FadeIn(law, scale=1.05), run_time=0.7)
    finish(scene, t, fill=lambda left: [Indicate(bar_p2, color=cfg.WHITE, scale_factor=1.03)])
