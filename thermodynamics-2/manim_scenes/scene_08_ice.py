"""Scene 08 — Heat without a temperature rise. One mole of ice at −20 °C is
heated steadily at 1 atm (``HEATING``). Left: the heating curve, temperature
(°C) against heat added (kJ), drawn live by the heat knob, with a glowing dot
and a live readout. Right: a 3D box of water molecules (``PhaseBox``) driven by
the same knob — a jiggling lattice, then molecules leave the lattice one by
one while the curve sits flat at 0 °C ("energy → arrangement, not speed"),
then a sliding liquid, then molecules fly apart on the long flat at 100 °C.
The two flats are shaded and named: Δ_fus H = 6.01 kJ/mol and
Δ_vap H = 40.79 kJ/mol, "≈ 7× the melting step". Last: steam vs boiling
water — steam carries the extra 40.79 kJ/mol to give up on skin.
"""

from manim_scenes.lesson_flow import *

H = pm.HEATING
E = H.edges


class Scene08Ice(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "Heat without a temperature rise")

    # --- 0. warm some ice ------------------------------------------------------------------------------------------------
    plot = HeatingPlot(at=[-2.7, -0.5, 0], x_length=8.0, y_length=5.2)
    box = PhaseBox(plot.q, at=[4.7, -0.04, 0], size=3.05)
    read = readout("T=", lambda: H.temperature(plot.q()), 0, "°C", cfg.WHITE, size=60)
    read.move_to([4.7, 2.55, 0])
    conditions = txt("1 mol water · 1 atm", cfg.FONT["small"], cfg.MUTED)
    schematic = txt("molecules shown schematically", cfg.FONT["tiny"], cfg.MUTED)
    note_ = VGroup(conditions, schematic).arrange(DOWN, buff=0.16).move_to([4.7, -2.9, 0])
    fit_width(note_, 5.2)
    show(scene, box, 1.0, FadeIn(plot), FadeIn(read), FadeIn(note_))
    play_in(scene, t, 1, plot.q.to(plot, E[1], rate_func=linear), run_time=3.2)

    # --- 1. it stops at zero ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    melt_band = plot.span(E[1], E[2], cfg.ICE)
    scene.play(FadeIn(melt_band), plot.q.to(plot, E[1] + 0.45 * (E[2] - E[1]), rate_func=linear), run_time=3.4)
    stops = result_label("T stands still", cfg.ICE, cfg.FONT["section"]).move_to([-2.0, 2.95, 0])
    scene.play(FadeIn(stops, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(2.0)
    where = txt("where is the energy going?", cfg.FONT["body"], cfg.GOLD).move_to(stops)
    scene.play(FadeOut(stops), run_time=0.3)
    play_in(scene, t, 2, FadeIn(where), run_time=0.5)

    # --- 2. into the arrangement ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(plot.q.to(plot, E[2], rate_func=linear), *box.turn(yaw=-0.29, pitch=0.33), run_time=6.0)
    arr = VGroup(txt("arrangement changes", cfg.FONT["body"], cfg.ICE), txt("not speed", cfg.FONT["body"], cfg.MUTED))
    arr.arrange(RIGHT, buff=0.35).move_to([-2.0, 2.95, 0])
    scene.play(FadeOut(where), run_time=0.3)
    play_in(scene, t, 3, FadeIn(arr), run_time=0.5)

    # --- 3. the enthalpy of fusion ----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    fus = eq(rf"\Delta_{{\mathrm{{fus}}}}H={fx(H.fusion, 2)}\ \mathrm{{kJ\,mol^{{-1}}}}", cfg.FONT["section"], cfg.ICE)
    fus.move_to([-2.0, 2.95, 0])
    fit_width(fus, 7.6)
    scene.play(FadeOut(arr), run_time=0.35)
    scene.play(FadeIn(fus, shift=DOWN * 0.1), Indicate(melt_band, color=cfg.ICE, scale_factor=1.0), run_time=0.8)
    play_in(scene, t, 4, Wait(), run_time=0.3)

    # --- 4. warm the liquid; stall again ----------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(fus), plot.q.to(plot, E[3], rate_func=linear), run_time=3.6)
    boil_band = plot.span(E[3], E[4], cfg.HEAT, 0.14)
    play_in(scene, t, 5, FadeIn(boil_band), plot.q.to(plot, E[3] + 0.25 * (E[4] - E[3]), rate_func=linear), run_time=2.4)

    # --- 5. boiling: molecules fly apart -------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(plot.q.to(plot, E[4], rate_func=linear), run_time=4.6)
    vap = eq(rf"\Delta_{{\mathrm{{vap}}}}H={fx(H.vaporisation, 2)}\ \mathrm{{kJ\,mol^{{-1}}}}", cfg.FONT["section"], cfg.HEAT)
    vap.move_to([-2.0, 2.95, 0])
    fit_width(vap, 7.6)
    scene.play(FadeIn(vap, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.0)
    seven = result_label(f"≈ {fx(round(H.ratio))}× melting", cfg.GOLD, cfg.FONT["body"]).move_to([-0.6, 0.9, 0])
    play_in(scene, t, 6, FadeIn(seven, shift=UP * 0.1), run_time=0.6)

    # --- 6. why steam burns worse ------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(plot.q.to(plot, H.total, rate_func=linear), FadeOut(seven), run_time=1.6)
    plot.clear_updaters()
    read.clear_updaters()
    hide(scene, box, 0.4, FadeOut(read), FadeOut(note_))
    burn = VGroup(txt("steam at 100 °C", cfg.FONT["body"], cfg.HEAT),
                  txt("carries the extra", cfg.FONT["body"], cfg.WHITE),
                  eq(rf"{fx(H.vaporisation, 2)}\ \mathrm{{kJ\,mol^{{-1}}}}", cfg.FONT["section"], cfg.HEAT),
                  txt("and gives it up on skin", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.3).move_to([4.7, -0.2, 0])
    fit_width(burn, 5.0)
    scene.play(LaggedStart(*[FadeIn(row, shift=UP * 0.1) for row in burn], lag_ratio=0.4), run_time=2.0)
    finish(scene, t, fill=lambda left: [Indicate(boil_band, color=cfg.HEAT, scale_factor=1.0)])
