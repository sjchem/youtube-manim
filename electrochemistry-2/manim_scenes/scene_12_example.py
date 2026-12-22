"""Scene 12 — A battery whose voltage changes.

A chip "Daniell cell · E° = 1.10 V". Two schematic beakers (``MiniBeaker``, dot
counts on a log scale): Zn²⁺ 0.10 mol/L (crowded) and Cu²⁺ 0.001 mol/L (sparse).
Prediction "above or below 1.10 V?" — countdown. Worked example from
``pm.EXAMPLE``, one line at a time on the right: Q = 0.10 / 0.001 = 100, n = 2;
log 100 = 2; E = 1.10 − (0.05916/2) × 2 ≈ 1.041 V, boxed, "below". The beakers
swap their dots: Q = 0.01, log Q = −2, E ≈ 1.159 V ("above", ``EXAMPLE_SWAPPED``).
The ``NernstPlot`` returns with both points marked, and Part 1's teaser
(``pm.PART1_TEASER``, Q = 0.01) is ringed at 1.16 V: "same equation". Last: a pH
meter — a glass bulb electrode in a beaker and a display that steps by about
59 mV for each tenfold change in H⁺ (``pm.PH_SLOPE_MV``): "same metals,
different voltage · voltage reveals what's in a solution".
"""

from manim_scenes.lesson_flow import *


class Scene12Example(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "A battery whose voltage changes")
    D, X, XS = pm.DANIELL, pm.EXAMPLE, pm.EXAMPLE_SWAPPED
    S = pm.NERNST_SHOWN

    # --- 0. the Daniell cell, E° = 1.10 V ------------------------------------------------------------------------------------
    std = chip(f"Daniell cell · E° = {rd.volts(D.e_cell)}", cfg.VOLTAGE, cfg.FONT["body"]).move_to([0, 0.6, 0])
    scene.play(FadeIn(std, scale=1.05), run_time=0.8)
    play_in(scene, t, 1, std.animate.scale(0.75).move_to([-3.8, 3.0, 0]), run_time=0.8)

    # --- 1. two concentrations: predict ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    zn_n, cu_n = ValueTracker(dots_for(X.zn)), ValueTracker(dots_for(X.cu))
    zn_b = MiniBeaker([-5.0, -0.4, 0], cfg.ZINC_ION, zn_n.get_value, max_count=32, width=2.2, height=2.5, seed=5)
    cu_b = MiniBeaker([-2.3, -0.4, 0], cfg.COPPER_ION, cu_n.get_value, max_count=32, width=2.2, height=2.5, seed=6)
    zn_name = ion_tex("Zn", "2+", cfg.ZINC_ION, cfg.FONT["body"]).next_to(zn_b, UP, buff=0.3)
    cu_name = ion_tex("Cu", "2+", cfg.COPPER_ION, cfg.FONT["body"]).next_to(cu_b, UP, buff=0.3)

    def molar(value: float, beaker) -> Text:
        return txt(f"{rd.fixed(value, 3 if value < 0.01 else 2)} M", cfg.FONT["small"], cfg.WHITE).next_to(beaker, DOWN, buff=0.3)

    zn_c, cu_c = molar(X.zn, zn_b), molar(X.cu, cu_b)
    sch = note("schematic dot counts").move_to([-3.65, -3.45, 0])
    scene.play(FadeIn(zn_b), FadeIn(zn_name), FadeIn(zn_c), run_time=0.8)
    scene.play(FadeIn(cu_b), FadeIn(cu_name), FadeIn(cu_c), FadeIn(sch), run_time=0.8)
    scene.wait(1.6)
    ask = lines(f"above or below", f"{rd.volts(D.e_cell)}?", color=cfg.GOLD, size=cfg.FONT["section"]).move_to([3.4, 0.9, 0])
    scene.play(FadeIn(ask, shift=LEFT * 0.1), run_time=0.7)
    countdown(scene, [3.4, -1.3, 0], 3)

    # --- 2. Q = 0.10 / 0.001 = 100; n = 2 ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), run_time=0.4)
    q_line = eq([r"Q", "=", rf"\frac{{{rd.fixed(X.zn, 2)}}}{{{rd.fixed(X.cu, 3)}}}", "=", rd.fixed(X.q)], cfg.FONT["section"])
    paint(q_line, {0: cfg.QUOTIENT, 4: cfg.QUOTIENT})
    q_line[2][:4].set_color(cfg.ZINC_ION)
    q_line[2][5:].set_color(cfg.COPPER_ION)
    n_line = eq(rf"n = {D.n}", cfg.FONT["section"], cfg.ELECTRON)
    q_line.move_to([0.0, 2.0, 0], aligned_edge=LEFT)
    n_line.next_to(q_line, RIGHT, buff=0.7)
    scene.play(Write(q_line), run_time=1.4)
    play_in(scene, t, 3, FadeIn(n_line), run_time=0.6)

    # --- 3. log 100 = 2: E ≈ 1.041 V, below ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    log_line = eq(rf"\log {rd.fixed(X.q)} = {rd.fixed(X.log_q)}", cfg.FONT["section"], cfg.QUOTIENT).next_to(q_line, DOWN, buff=0.5)
    log_line.align_to(q_line, LEFT)
    e_line = eq([r"E", "=", rd.fixed(D.e_cell, 2), "-", rd.fixed(S / D.n * X.log_q, 5),
                 r"\approx", rf"{rd.fixed(round(X.e, 3), 3)}\ \mathrm{{V}}"], cfg.FONT["section"])
    paint(e_line, {0: cfg.VOLTAGE, 6: cfg.VOLTAGE})
    fit_width(e_line, 6.9)
    e_line.next_to(log_line, DOWN, buff=0.55).align_to(q_line, LEFT)
    scene.play(Write(log_line), run_time=0.9)
    scene.wait(0.8)
    scene.play(Write(e_line[:5]), run_time=1.4)
    scene.play(Write(e_line[5:]), run_time=0.8)
    e_box = boxed(e_line[6], cfg.VOLTAGE, buff=0.12)
    below = txt("below", cfg.FONT["body"], cfg.RED).next_to(e_line, DOWN, buff=0.45).align_to(e_line, RIGHT)
    scene.play(Create(e_box.frame), FadeIn(below), run_time=0.7)
    play_in(scene, t, 4, Indicate(e_line[6], color=cfg.VOLTAGE), run_time=0.7)

    # --- 4. swap the concentrations: Q = 0.01 → 1.159 V ---------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(q_line, n_line, log_line, e_line, e_box.frame, below)), run_time=0.5)
    zn_c2, cu_c2 = molar(XS.zn, zn_b), molar(XS.cu, cu_b)
    scene.play(zn_n.animate.set_value(dots_for(XS.zn)), cu_n.animate.set_value(dots_for(XS.cu)),
               FadeTransform(zn_c, zn_c2), FadeTransform(cu_c, cu_c2), run_time=1.4)
    sw = VGroup(eq(rf"Q = {rd.fixed(XS.q, 2)}", cfg.FONT["section"], cfg.QUOTIENT),
                eq(rf"\log Q = {rd.signed_tex(XS.log_q)}", cfg.FONT["section"], cfg.QUOTIENT),
                eq(rf"E \approx {rd.fixed(round(XS.e, 3), 3)}\ \mathrm{{V}}", cfg.FONT["section"], cfg.VOLTAGE))
    sw.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([3.2, 0.8, 0])
    for m in sw:
        scene.play(Write(m), run_time=0.9)
        scene.wait(0.6)
    above = txt("above: the correction turns positive", cfg.FONT["small"], cfg.GREEN).next_to(sw, DOWN, buff=0.5)
    play_in(scene, t, 5, FadeIn(above), run_time=0.6)

    # --- 5. both on the line; Part 1's teaser was the same equation ----------------------------------------------------------
    beat(scene, t, 5)
    for b in (zn_b, cu_b):
        b.clear_updaters()
    scene.play(FadeOut(VGroup(zn_b, cu_b, zn_name, cu_name, zn_c2, cu_c2, sch, sw, above, std)), run_time=0.6)
    plot = NernstPlot(D, at=[-1.6, -0.3, 0], lo=-4, hi=4, x_length=7.4, y_length=4.8)
    scene.play(FadeIn(plot), run_time=0.8)
    m1 = plot.marker(X.log_q, cfg.GOLD, side=UP + RIGHT * 0.3)
    m2 = plot.marker(XS.log_q, cfg.GOLD, side=DL)
    scene.play(FadeIn(m1), FadeIn(m2), run_time=0.8)
    tease = pm.PART1_TEASER
    ring = Circle(radius=0.45, stroke_color=cfg.GREEN, stroke_width=6).move_to(plot.point(math.log10(tease.q)))
    tag = VGroup(txt("Part 1's teaser", cfg.FONT["small"], cfg.GREEN),
                 txt(f"{rd.fixed(round(tease.e, 2), 2)} V", cfg.FONT["section"], cfg.GREEN)).arrange(DOWN, buff=0.15)
    tag.move_to([5.2, 1.2, 0])
    same = txt("same equation", cfg.FONT["body"], cfg.WHITE).next_to(tag, DOWN, buff=0.5)
    scene.play(Create(ring), FadeIn(tag), run_time=0.9)
    play_in(scene, t, 6, FadeIn(same), run_time=0.6)

    # --- 6. a pH meter reads a solution through its voltage -------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    reveal = txt("same metals, different voltage", cfg.FONT["body"], cfg.GOLD).move_to([0, 3.0, 0])
    scene.play(FadeIn(reveal), run_time=0.6)
    sample, glass, probe_top = electrode_vessel([-4.1, -0.88, 0], radius=1.42, height=2.65, probe=True)
    meter = bench_meter([-.25, .1, 0], width=3.0)
    top = sample.screen_point(probe_top)
    socket = meter.get_top() + LEFT * .7
    cable = polyline([top, top + UP * .34, [socket[0], top[1] + .34, 0], socket], cfg.WIRE, 4)
    probe = note("glass electrode", cfg.CYAN, cfg.FONT["small"]).move_to([-4.08, -2.94, 0])
    ph = ValueTracker(0)
    read = always_redraw(lambda: txt(f"{rd.signed(-pm.PH_SLOPE_MV * ph.get_value(), 0)} mV", cfg.FONT["section"], cfg.VOLTAGE)
                         .move_to(meter.readout))
    show(scene, sample, 1.0, Create(cable), FadeIn(meter), FadeIn(read), FadeIn(probe))
    step = VGroup(txt("each tenfold change in H⁺", cfg.FONT["small"], cfg.WHITE),
                  txt(f"≈ {round(pm.PH_SLOPE_MV)} mV", cfg.FONT["section"], cfg.VOLTAGE)).arrange(DOWN, buff=0.2)
    step.move_to([4.65, 0.0, 0])
    fit_width(step, 5.25)
    scene.play(FadeIn(step), run_time=0.6)
    for k in (1, 2, 3):
        scene.play(ph.animate.set_value(k), glass.set_attr("liquid_alpha", 1.0 - 0.18 * k), run_time=0.9)
        scene.wait(0.3)
    reveal2 = txt("voltage reveals what's in a solution", cfg.FONT["body"], cfg.GOLD).move_to([3.30, -2.28, 0])
    fit_width(reveal2, 8.1)
    scene.play(FadeIn(reveal2, shift=UP * 0.1), run_time=0.7)
    read.clear_updaters()
    finish(scene, t, fill=lambda left: [Indicate(step[1], color=cfg.VOLTAGE, scale_factor=1.05, rate_func=there_and_back)])
