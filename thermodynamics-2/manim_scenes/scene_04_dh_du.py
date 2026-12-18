"""Scene 04 — ΔH or ΔU? The hero cylinder again, at constant pressure: the
reaction warms its gas and orange arrows carry heat out through the floor
("q = −100 kJ", so ΔH = −100 kJ, rose). The piston then rises a little with
a blue arrow ("w = −5 kJ"). "Predict ΔU" with a 3-2-1 ring. On its own
screen, the account: a horizontal energy-out bar made of an orange 100 kJ
segment and a blue 5 kJ segment (lengths ∝ kJ), one line of arithmetic
ΔU = −100 + (−5) = −105 kJ, boxed gold. Then the two accounts as two bars:
ΔU (orange + blue, 105) and ΔH (orange only, 100: "the push is built in").
Then where the 5 kJ comes from: Δn_g = +2 mol of gas at 298 K →
Δn_g R T ≈ 5.0 kJ (``DH_DU.push``). Last the named law, boxed:
ΔH = ΔU + Δn_g RT, with Δn_g read in words, and "solids and liquids: a tiny
push".
"""

from manim_scenes.lesson_flow import *

D = pm.DH_DU
WARM = 345.0          # illustrative: the reacting gas warms before its heat leaves


class Scene04DhDu(Scene):
    def construct(self) -> None:
        play_scene(self)


KJ = 0.07             # screen units per kJ for the account bars


def segment_bar(parts, at, height: float = 0.7) -> VGroup:
    """A horizontal bar of coloured segments, each as long as its kJ value."""
    bar = VGroup()
    for value, color in parts:
        bar.add(Rectangle(width=value * KJ, height=height, stroke_color=color, stroke_width=2, fill_color=color,
                          fill_opacity=0.75))
    bar.arrange(RIGHT, buff=0)
    return bar.move_to(at, aligned_edge=LEFT)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "Delta H or delta U?")

    # --- 0. heat out at constant pressure: ΔH = −100 kJ ---------------------------------------------------------------
    stage, cyl = cylinder_stage(at=[-3.7, 0.15, 0], zoom=1.4, yaw=0.32, pitch=0.26, litres=1.6, n=70,
                                glass_top=height_of(2.0) + PISTON_T + 0.3)
    out = hidden(*heat_vectors(cyl, inward=False))
    stage.add_overlay(*out)
    show(scene, stage, 0.8)
    scene.play(cyl.to_temp(WARM), run_time=1.2)
    scene.play(*[stage.fade(v, 1.0) for v in out], cyl.to_temp(pm.START.t), run_time=2.0)
    q = eq(rf"q_p={rd.kj_tex(D.q_p, 0)}", cfg.FONT["title"], cfg.HEAT).move_to([3.6, 1.6, 0])
    scene.play(FadeIn(q, shift=LEFT * 0.1), run_time=0.6)
    scene.wait(1.2)
    dh = eq(dh_tex(D.dh, 0), cfg.FONT["title"], cfg.ENTHALPY).move_to([3.6, 0.3, 0])
    play_in(scene, t, 1, FadeIn(dh, shift=LEFT * 0.1), run_time=0.6)

    # --- 1. and the gas expands: w = −5 kJ -----------------------------------------------------------------------------------
    beat(scene, t, 1)
    lift = hidden(work_vector(cyl, down=False, length=1.0))
    lift.start = lambda: cyl.piston_top() + np.array([0.0, 0.12, 0.3])
    lift.end = lambda: cyl.piston_top() + np.array([0.0, 1.15, 0.3])
    stage.add_overlay(lift)
    scene.play(*[stage.fade(v, 0.0) for v in out], stage.fade(lift, 1.0), run_time=0.5)
    scene.play(cyl.to_litres(1.85), run_time=1.6)
    w = eq(rf"w={rd.kj_tex(D.w, 0)}", cfg.FONT["title"], cfg.WORK).move_to([3.6, -1.0, 0])
    play_in(scene, t, 2, FadeIn(w, shift=LEFT * 0.1), run_time=0.6)

    # --- 2. predict ΔU --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    ask = eq(r"\Delta U=\ ?", cfg.FONT["title"], cfg.U_COLOR).move_to([3.6, -2.4, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.5)
    countdown(scene, [1.2, -2.4, 0], 3)

    # --- 3. the account: 100 out as heat, 5 out as work ---------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.5, FadeOut(q), FadeOut(dh), FadeOut(w), FadeOut(ask))
    head = txt("energy that left the system", cfg.FONT["body"], cfg.WHITE).move_to([0, 2.5, 0])
    bar = segment_bar([(-D.q_p, cfg.HEAT), (-D.w, cfg.WORK)], [-4.0, 1.2, 0])
    labels = VGroup(txt(f"{fx(-D.q_p)} kJ heat", cfg.FONT["small"], cfg.HEAT).next_to(bar[0], DOWN, buff=0.2),
                    txt(f"{fx(-D.w)} kJ work", cfg.FONT["small"], cfg.WORK).next_to(bar[1], UR, buff=0.15))
    scene.play(FadeIn(head), GrowFromEdge(bar[0], LEFT), FadeIn(labels[0]), run_time=1.0)
    scene.play(GrowFromEdge(bar[1], LEFT), FadeIn(labels[1]), run_time=0.6)
    calc = eq([r"\Delta U", "=", rd.kj_tex(D.q_p, 0, unit=False), "+", rf"({rd.kj_tex(D.w, 0, unit=False)})",
               "=", rd.kj_tex(D.du, 0)], cfg.FONT["title"])
    paint(calc, {0: cfg.U_COLOR, 2: cfg.HEAT, 4: cfg.WORK, 6: cfg.U_COLOR}).move_to([0, -1.2, 0])
    fit_width(calc, 12.6)
    scene.play(Write(calc), run_time=1.4)
    box = glow_frame(calc, cfg.U_COLOR, buff=0.2)
    play_in(scene, t, 4, Create(box), run_time=0.6)

    # --- 4. two accounts of one reaction --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    du_bar = segment_bar([(-D.q_p, cfg.HEAT), (-D.w, cfg.WORK)], [-3.6, 1.5, 0])
    dh_bar = segment_bar([(-D.dh, cfg.HEAT)], [-3.6, -1.4, 0])
    du_name = eq(rf"\Delta U={rd.kj_tex(D.du, 0)}", cfg.FONT["section"], cfg.U_COLOR).next_to(du_bar, UP, buff=0.3)
    du_name.align_to(du_bar, LEFT)
    dh_name = eq(dh_tex(D.dh, 0), cfg.FONT["section"], cfg.ENTHALPY).next_to(dh_bar, UP, buff=0.3).align_to(dh_bar, LEFT)
    scene.play(GrowFromEdge(du_bar, LEFT), FadeIn(du_name), run_time=0.9)
    every = txt("everything that left", cfg.FONT["small"], cfg.WHITE).next_to(du_bar, DOWN, buff=0.25).align_to(du_bar, LEFT)
    scene.play(FadeIn(every), run_time=0.5)
    scene.wait(1.6)
    scene.play(GrowFromEdge(dh_bar, LEFT), FadeIn(dh_name), run_time=0.9)
    only = txt("only the heat: the push is built in", cfg.FONT["small"], cfg.WHITE).next_to(dh_bar, DOWN, buff=0.25)
    only.align_to(dh_bar, LEFT)
    play_in(scene, t, 5, FadeIn(only), run_time=0.5)

    # --- 5. where the 5 kJ comes from: two extra moles of gas ------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    gas = VGroup(txt("two extra moles of gas", cfg.FONT["section"], cfg.WARM_GAS),
                 eq(rf"\Delta n_g=+{fx(D.dn_gas)}\ \mathrm{{mol}}", cfg.FONT["section"], cfg.WARM_GAS)).arrange(DOWN, buff=0.35)
    gas.move_to([0, 1.6, 0])
    scene.play(FadeIn(gas[0], shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.4)
    scene.play(FadeIn(gas[1], shift=DOWN * 0.1), run_time=0.6)
    room = txt(f"at room temperature ({fx(D.t)} K)", cfg.FONT["small"], cfg.MUTED).move_to([0, 0.1, 0])
    push = eq([r"\Delta n_g R T", r"\approx", rf"{fx(D.push, 1)}\,\mathrm{{kJ}}"], cfg.FONT["title"])
    paint(push, {0: cfg.WORK, 2: cfg.WORK}).move_to([0, -1.3, 0])
    scene.play(FadeIn(room), run_time=0.5)
    scene.wait(1.0)
    play_in(scene, t, 6, Write(push), run_time=1.2)

    # --- 6. the law, then solids and liquids ------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    law = boxed(paint(eq([r"\Delta H", "=", r"\Delta U", "+", r"\Delta n_g R T"], cfg.FONT["hero"]),
                      {0: cfg.ENTHALPY, 2: cfg.U_COLOR, 4: cfg.WORK}), cfg.ENTHALPY).move_to([0, 1.5, 0])
    scene.play(FadeIn(law, scale=1.05), run_time=0.8)
    scene.wait(1.6)
    meaning = VGroup(eq(r"\Delta n_g", cfg.FONT["section"], cfg.WORK),
                     txt("= gas moles: products − reactants", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3)
    meaning.move_to([0, -0.3, 0])
    fit_width(meaning, 12.0)
    scene.play(FadeIn(meaning, shift=UP * 0.1), run_time=0.7)
    scene.wait(4.4)
    tiny = chip("solids and liquids: a tiny push", cfg.MUTED, cfg.FONT["body"]).move_to([0, -2.1, 0])
    scene.play(FadeIn(tiny, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(law.body[4], color=cfg.WHITE, scale_factor=1.05)])
