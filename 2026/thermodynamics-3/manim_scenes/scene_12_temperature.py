"""Scene 12 — Temperature changes nature's decision (the central answer).
ΔG = ΔH − TΔS, large, with the T circled: "hotter → entropy counts more".
The ice cube again (projected 3D ``ice_stage``) with two chips from
``pm.FUSION``: ΔH = +6.01 kJ mol⁻¹ (rose), ΔS ≈ +22 J K⁻¹ mol⁻¹ (purple),
"both ≈ constant near 0 °C". A °C thermometer drops to −10 °C: "does the
ice melt?" and a countdown. The hero is a race plot (``LinePlot``, 255–293
K): a flat rose ΔH line and a rising purple TΔS line, a gold marker at the
room temperature and a teal bracket for the gap between them, ΔG. At
−10 °C, TΔS is below ΔH: ΔG ≈ +220 J mol⁻¹, "ice stays ice". The room
warms to +10 °C: the marker slides, TΔS passes ΔH, the bracket flips to
ΔG ≈ −220, and the cube melts into a puddle (it melts only while the
marker is past the crossing). The marker returns to the crossing: T =
6010 / 22 ≈ 273 K, "0 °C — the melting point". The answer card: "why does
ice melt in a warm room? above 0 °C, the entropy it gains wins" and
"nature runs the way that raises total entropy", boxed.
"""

from manim_scenes.lesson_flow import *

F = pm.FUSION


class Scene12Temperature(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "Temperature decides")

    # --- 0. temperature multiplies the entropy term ------------------------------------------------------------------------------
    gibbs = eq([r"\Delta G", "=", r"\Delta H", "-", "T", r"\Delta S"], cfg.FONT["hero"], cfg.WHITE)
    paint(gibbs, {0: cfg.GIBBS, 2: cfg.ENTHALPY, 4: cfg.GOLD, 5: cfg.ENTROPY}).move_to([0, 0.6, 0])
    scene.play(FadeIn(gibbs, scale=1.05), run_time=1.0)
    scene.wait(1.4)
    ring = Circle(radius=0.62, stroke_color=cfg.GOLD, stroke_width=6).move_to(gibbs[4])
    scene.play(Create(ring), gibbs[4:].animate.scale(1.18, about_point=gibbs[4].get_left()), run_time=1.0)
    hotter = lines("hotter →", "entropy counts more", size=cfg.FONT["section"]).move_to([0, -2.0, 0])
    hotter[0].set_color(cfg.HOT)
    hotter[1].set_color(cfg.ENTROPY)
    play_in(scene, t, 1, FadeIn(hotter, shift=UP * 0.1), run_time=0.8)

    # --- 1. the ice cube's two numbers ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(hotter), FadeOut(ring), run_time=0.4)
    small = eq([r"\Delta G", "=", r"\Delta H", "-", "T", r"\Delta S"], cfg.FONT["section"], cfg.WHITE)
    paint(small, {0: cfg.GIBBS, 2: cfg.ENTHALPY, 4: cfg.GOLD, 5: cfg.ENTROPY}).move_to([3.4, 3.1, 0])
    scene.play(fade_through(gibbs, small), run_time=0.8)
    ice, ns = ice_stage(at=[-4.6, 0.9, 0], zoom=1.2)
    show(scene, ice, 0.8, *ice.turn(yaw=0.7))
    chips = VGroup(
        VGroup(eq(r"\Delta H", cfg.FONT["section"], cfg.ENTHALPY),
               eq(rf"= +{rd.fixed(pm.FUSION_KJ, 2)}\ \text{{kJ mol}}^{{-1}}", cfg.FONT["section"], cfg.WHITE)).arrange(RIGHT, buff=0.2),
        VGroup(eq(r"\Delta S", cfg.FONT["section"], cfg.ENTROPY),
               eq(rf"\approx +{fx(F.ds_spoken)}\ \text{{J K}}^{{-1}}\text{{mol}}^{{-1}}", cfg.FONT["section"], cfg.WHITE)).arrange(RIGHT, buff=0.2),
    ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([2.6, 0.8, 0])
    melt_t = txt("melting costs energy", cfg.FONT["small"], cfg.ENTHALPY).next_to(chips[0], DOWN, buff=0.2).align_to(chips[0], LEFT)
    chips[1].shift(DOWN * 0.35)
    ways_t = txt("liquid: more ways", cfg.FONT["small"], cfg.ENTROPY).next_to(chips[1], DOWN, buff=0.2).align_to(chips[1], LEFT)
    scene.play(FadeIn(chips[0], shift=LEFT * 0.1), FadeIn(melt_t), run_time=0.7)
    scene.wait(2.8)
    scene.play(FadeIn(chips[1], shift=LEFT * 0.1), FadeIn(ways_t), run_time=0.7)
    scene.wait(2.6)
    flat = note("both ≈ constant near 0 °C").move_to([2.6, -2.6, 0])
    play_in(scene, t, 2, FadeIn(flat), *ice.turn(yaw=0.85), run_time=0.7)

    # --- 2. predict at −10 °C -------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    T = Knob(F.t_melt)
    therm = Thermometer(lambda: pm.celsius(T()), at=[-1.6, 0.5, 0], height=3.2, low=-20, high=20, unit="°C",
                        label="T", tint=celsius_tint((-20, 20)))
    scene.play(FadeOut(chips), FadeOut(melt_t), FadeOut(ways_t), FadeOut(flat), FadeIn(therm), run_time=0.5)
    scene.play(T.to(therm, F.cold, rate_func=smooth), run_time=0.8)
    ask = lines(f"at {rd.signed(pm.celsius(F.cold))} °C:", "does the ice melt?", size=cfg.FONT["section"]).move_to([3.4, 1.0, 0])
    ask[1].set_color(cfg.GOLD)
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.6)
    countdown(scene, [3.4, -1.4, 0], 3)
    scene.wait(max(0.0, time_left(scene, t, 3) - 0.05))

    # --- 3. the race plot: ΔG > 0, ice stays ice --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    lo, hi = 255.0, 293.0
    plot = LinePlot((lo, hi), (5500.0, 6500.0), at=[3.55, -0.6, 0], x_length=5.6, y_length=4.3, x_label=r"T/\mathrm{K}",
                    y_label=r"\text{J mol}^{-1}", x_ticks=(round(F.cold), round(F.t_melt), round(F.warm)), tick_size=26)
    plot.remove(plot.zero)
    dh_line = plot.line(lambda _: F.dh, cfg.ENTHALPY)
    tds_line = plot.line(lambda x: x * F.ds, cfg.ENTROPY)
    dh_name = eq(r"\Delta H", cfg.FONT["body"], cfg.ENTHALPY).next_to(plot.axes.c2p(lo, F.dh), UR, buff=0.12)
    tds_name = eq(r"T\Delta S", cfg.FONT["body"], cfg.ENTROPY).next_to(plot.axes.c2p(lo + 3, (lo + 3) * F.ds), DR, buff=0.12)
    scene.play(FadeOut(ask), FadeIn(plot.axes), run_time=0.5)
    scene.play(Create(dh_line), FadeIn(dh_name), run_time=0.8)
    scene.play(Create(tds_line), FadeIn(tds_name), run_time=0.8)
    show_gap = Knob(0.0)

    def marker_build():
        x = T()
        a, b = plot.axes.c2p(x, 5500.0), plot.axes.c2p(x, 6500.0)
        return DashedLine(a, b, color=cfg.GOLD, stroke_width=3, dash_length=0.12, stroke_opacity=0.8 * show_gap())

    def gap_build():
        x = T()
        p, q = plot.axes.c2p(x, F.dh), plot.axes.c2p(x, x * F.ds)
        o = show_gap()
        bar = Line(p, q, stroke_color=cfg.GIBBS, stroke_width=9, stroke_opacity=o)
        caps = VGroup(*[Line(z + LEFT * 0.14, z + RIGHT * 0.14, stroke_color=cfg.GIBBS, stroke_width=6, stroke_opacity=o)
                        for z in (p, q)])
        return VGroup(bar, caps)

    marker = always_redraw(marker_build)
    gap = always_redraw(gap_build)
    scene.add(marker, gap)
    scene.play(show_gap.to(gap, 1.0), run_time=0.6)
    g_cold = VGroup(eq(r"\Delta G \approx", cfg.FONT["section"], cfg.GIBBS),
                    txt(rd.signed(F.dg(F.cold)), cfg.FONT["section"], cfg.GIBBS)).arrange(RIGHT, buff=0.2)
    g_cold.next_to(plot.axes.c2p(lo + 1.5, 6330.0), RIGHT, buff=0.0)
    scene.play(FadeIn(g_cold, shift=DOWN * 0.1), run_time=0.6)
    stays = txt("ice stays ice", cfg.FONT["body"], cfg.ICE).move_to([-4.6, -2.0, 0])
    play_in(scene, t, 4, FadeIn(stays, shift=UP * 0.1), run_time=0.7)

    # --- 4. warm the room: ΔG < 0, it melts ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    melting = drive(ice, ns.melt, lambda: 0.11 if (T() > F.t_melt + 0.3 and ns.melt() < 0.97) else 0.0)
    scene.play(FadeOut(stays), FadeOut(g_cold), run_time=0.4)
    scene.play(T.to(therm, F.warm, rate_func=smooth), *ice.turn(yaw=1.0), run_time=4.0)
    g_warm = VGroup(eq(r"\Delta G \approx", cfg.FONT["section"], cfg.GIBBS),
                    txt(rd.signed(F.dg(F.warm)), cfg.FONT["section"], cfg.GIBBS)).arrange(RIGHT, buff=0.2).move_to(g_cold)
    scene.play(FadeIn(g_warm, shift=DOWN * 0.1), run_time=0.6)
    melts = txt("it melts", cfg.FONT["body"], cfg.WATER).move_to([-4.6, -2.0, 0])
    play_in(scene, t, 5, FadeIn(melts, shift=UP * 0.1), *ice.turn(yaw=1.1), run_time=0.8)

    # --- 5. the switch: T = ΔH / ΔS ---------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(g_warm), FadeOut(melts), FadeOut(plot.axes.labels[1]), T.to(therm, F.t_melt, rate_func=smooth),
               run_time=1.6)
    y_name = plot.axes.labels[1]
    plot.axes.labels.remove(y_name)
    cross = glow_dot(plot.axes.c2p(F.t_melt, F.dh), cfg.GOLD, 0.12)
    scene.play(FadeIn(cross, scale=1.4), run_time=0.5)
    switch = eq(["T", "=", r"\frac{\Delta H}{\Delta S}", "=", rf"\frac{{{fx(F.dh)}}}{{{fx(F.ds_spoken)}}}", r"\approx",
                 rf"{fx(F.t_balance_spoken)}\ \text{{K}}"], cfg.FONT["section"], cfg.WHITE)
    paint(switch, {0: cfg.GOLD, 6: cfg.RESULT})
    switch.move_to([3.2, 2.85, 0])
    scene.play(fade_through(small, switch), run_time=0.9)
    scene.wait(2.6)
    mp = VGroup(txt("0 °C", cfg.FONT["section"], cfg.ICE), txt("the melting point", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.15)
    mp.move_to([-4.6, -2.3, 0])
    play_in(scene, t, 6, FadeIn(mp, shift=UP * 0.1), Flash(cross.get_center(), color=cfg.GOLD), run_time=0.8)

    # --- 6. the answer ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    ice.remove_updater(melting)
    marker.clear_updaters()
    gap.clear_updaters()
    scene.play(*[FadeOut(m) for m in (plot.axes, dh_line, tds_line, dh_name, tds_name, marker, gap, cross, switch, therm, mp)],
               ice.anchor.animate.move_to([-4.4, 0.2, 0]), ns.melt.to(ice, 1.0), run_time=0.8)
    q = txt("why does ice melt in a warm room?", cfg.FONT["body"], cfg.MUTED).move_to([1.9, 2.4, 0])
    a1 = lines("melting costs energy,", "but above 0 °C", "the entropy it gains wins", size=cfg.FONT["section"]).move_to([1.9, 0.6, 0])
    a1[0].set_color(cfg.ENTHALPY)
    a1[2].set_color(cfg.ENTROPY)
    scene.play(FadeIn(q), run_time=0.6)
    scene.play(FadeIn(a1, shift=UP * 0.1), run_time=0.9)
    scene.wait(2.0)
    law = txt("nature runs the way that raises total entropy", cfg.FONT["body"], cfg.WHITE)
    law_box = boxed(law, cfg.RESULT).move_to([1.2, -2.4, 0])
    fit_width(law_box, 10.4)
    scene.play(FadeIn(law, shift=UP * 0.1), Create(law_box.frame), run_time=0.9)
    finish(scene, t, ice, fill=lambda left: [Indicate(law, color=cfg.RESULT, scale_factor=1.03)])
