"""Scene 13 — When voltage disappears.

A running Daniell cell, drawn as two schematic beakers: Cu²⁺ dots thin out
(reactant used up) while Zn²⁺ dots pile up (product), and a voltmeter bar sinks.
Then the hero: the Gibbs energy of the mixture against reaction extent ξ
(``GibbsPlot``, ``pm.GIBBS``, labelled "illustrative shape"). A gold ball rolls
down it carrying its tangent; beside it a voltmeter bar is −slope (``GIBBS.voltage``):
steep → tall bar. Prediction "voltmeter at the very bottom?" — countdown. The ball
rolls on to the minimum ξ_eq: the tangent flattens and the bar falls to zero;
chips ΔG = 0, E = 0, Q = K. Then three short lines: E = E° − (RT/nF) ln Q;
0 = E° − (RT/nF) ln K; E° = (RT/nF) ln K, boxed. Last: a rendered phone with an empty
battery display, "flat ≠ equilibrium", and the three real reasons (losses, wear, cut-off
voltage).
"""

from manim_scenes.lesson_flow import *
from manim_scenes.opening_devices import device_plate


class Scene13Equilibrium(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "When voltage disappears")
    G = pm.GIBBS

    # --- 0. a cell keeps running: reactant down, product up, drive weaker -----------------------------------------------------
    # one Cu²⁺ used up for every Zn²⁺ made (1 : 1), schematic counts
    run, n0, moved = ValueTracker(0.0), 20, 18
    zn_n = lambda: n0 + moved * run.get_value()
    cu_n = lambda: n0 - moved * run.get_value()
    zn_b = MiniBeaker([-4.6, -0.5, 0], cfg.ZINC_ION, zn_n, max_count=n0 + moved, width=2.3, height=2.6, seed=7)
    cu_b = MiniBeaker([-1.6, -0.5, 0], cfg.COPPER_ION, cu_n, max_count=n0 + moved, width=2.3, height=2.6, seed=8)
    zn_name = ion_tex("Zn", "2+", cfg.ZINC_ION, cfg.FONT["body"]).next_to(zn_b, UP, buff=0.3)
    cu_name = ion_tex("Cu", "2+", cfg.COPPER_ION, cfg.FONT["body"]).next_to(cu_b, UP, buff=0.3)
    up = txt("piles up", cfg.FONT["small"], cfg.ZINC_ION).next_to(zn_b, DOWN, buff=0.3)
    down = txt("used up", cfg.FONT["small"], cfg.COPPER_ION).next_to(cu_b, DOWN, buff=0.3)
    drive = bar_meter(lambda: 1 - 0.8 * run.get_value(), 1.0, at=[3.4, -0.4, 0], height=3.2, width=0.8,
                      color=cfg.VOLTAGE)
    drive_tag = txt("drive", cfg.FONT["body"], cfg.VOLTAGE).next_to(drive, UP, buff=0.3)
    sch = note("schematic").move_to([-3.1, -3.45, 0])
    scene.play(FadeIn(zn_b), FadeIn(cu_b), FadeIn(zn_name), FadeIn(cu_name), FadeIn(sch), run_time=0.9)
    scene.play(FadeIn(drive), FadeIn(drive_tag), run_time=0.6)
    scene.play(run.animate.set_value(1.0), FadeIn(up), FadeIn(down), run_time=3.6, rate_func=linear)
    play_in(scene, t, 1, Indicate(drive_tag, color=cfg.VOLTAGE), run_time=0.7)

    # --- 1. the Gibbs curve; the voltage follows its slope -------------------------------------------------------------------
    beat(scene, t, 1)
    for m in (zn_b, cu_b):
        m.clear_updaters()
    drive.fill.clear_updaters()
    clear(scene, run_time=0.5)
    start_xi = G.xi_show / 4
    xi = ValueTracker(start_xi)
    plot = GibbsPlot(xi.get_value, at=[-2.0, -0.35, 0], x_length=8.0, y_length=5.0)
    ill = note("illustrative shape").move_to(plot.axes.c2p(0.78, 0) + UP * 3.9)
    top = G.voltage(start_xi) * 1.1
    meter = bar_meter(lambda: max(G.voltage(xi.get_value()), 0.0), top, at=[5.3, -1.3, 0], height=2.8, width=0.9,
                      color=cfg.VOLTAGE)
    meter_tag = txt("voltmeter", cfg.FONT["small"], cfg.VOLTAGE).next_to(meter, UP, buff=0.3)
    react = txt("reaction goes →", cfg.FONT["small"], cfg.MUTED).next_to(plot.axes, DOWN, buff=0.15).align_to(plot.axes, LEFT)
    scene.play(Create(plot.axes), run_time=0.8)
    scene.play(Create(plot.curve), FadeIn(react), FadeIn(ill), run_time=1.2)
    scene.play(FadeIn(plot.ball), Create(plot.tangent), FadeIn(meter), FadeIn(meter_tag), run_time=0.8)
    scene.add(plot)
    rule = lines("steep slope", "→ big voltage", color=cfg.VOLTAGE, size=cfg.FONT["body"]).move_to([4.6, 2.5, 0])
    scene.play(FadeIn(rule), run_time=0.6)
    play_in(scene, t, 2, xi.animate.set_value(G.xi_show), run_time=3.0, rate_func=smooth)

    # --- 2. predict: the reading at the bottom ------------------------------------------------------------------------------
    beat(scene, t, 2)
    ask = lines("at the very", "bottom?", color=cfg.GOLD, size=cfg.FONT["section"]).move_to(rule)
    scene.play(fade_through(rule, ask), run_time=0.7)
    countdown(scene, [5.3, -1.3, 0], 3)

    # --- 3. zero: flat curve, ΔG = 0, E = 0, Q = K --------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), run_time=0.4)
    scene.play(xi.animate.set_value(G.xi_eq), run_time=3.6, rate_func=smooth)
    bottom = plot.point(G.xi_eq)
    drop = DashedLine(bottom, [bottom[0], plot.axes.c2p(0, 0)[1], 0], stroke_color=cfg.GREEN, stroke_width=3)
    zero = txt("0", cfg.FONT["section"], cfg.VOLTAGE).next_to(meter, DOWN, buff=0.25)
    scene.play(Create(drop), FadeIn(zero), run_time=0.6)
    facts = VGroup(eq(r"\Delta G = 0", cfg.FONT["section"], cfg.GIBBS),
                   eq(r"E = 0", cfg.FONT["section"], cfg.VOLTAGE),
                   eq(r"Q = K", cfg.FONT["section"], cfg.BALANCED)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    facts.move_to([4.6, 2.5, 0])
    for f in facts:
        scene.play(FadeIn(f, shift=LEFT * 0.1), run_time=0.5)
    eqm = txt("equilibrium", cfg.FONT["small"], cfg.GREEN).next_to(bottom, UP, buff=0.5)
    play_in(scene, t, 4, FadeIn(eqm), run_time=0.6)

    # --- 4. E = 0, Q = K in the Nernst equation → E° = (RT/nF) ln K -------------------------------------------------------
    beat(scene, t, 4)
    plot.clear_updaters()
    meter.fill.clear_updaters()
    clear(scene, run_time=0.5)
    rows = [eq(["E", "=", r"E^\circ", "-", r"\frac{RT}{nF}", r"\ln", "Q"], cfg.FONT["section"]),
            eq(["0", "=", r"E^\circ", "-", r"\frac{RT}{nF}", r"\ln", "K"], cfg.FONT["section"]),
            eq([r"E^\circ", "=", r"\frac{RT}{nF}", r"\ln", "K"], cfg.FONT["section"])]
    paint(rows[0], {0: cfg.VOLTAGE, 2: cfg.VOLTAGE, 6: cfg.QUOTIENT})
    paint(rows[1], {0: cfg.VOLTAGE, 2: cfg.VOLTAGE, 6: cfg.BALANCED})
    paint(rows[2], {0: cfg.VOLTAGE, 4: cfg.BALANCED})
    VGroup(*rows).arrange(DOWN, buff=0.6).move_to([0, -0.4, 0])
    for r in rows[1:]:
        r.shift(RIGHT * (rows[0][1].get_center()[0] - r[1].get_center()[0]))
    scene.play(Write(rows[0]), run_time=1.2)
    put = VGroup(chip("E → 0", cfg.VOLTAGE), chip("Q → K", cfg.BALANCED)).arrange(RIGHT, buff=0.5).move_to([0, 2.95, 0])
    scene.play(FadeIn(put), run_time=0.5)
    scene.play(TransformMatchingTex(rows[0].copy(), rows[1]), run_time=1.2)
    scene.wait(0.4)
    scene.play(Write(rows[2]), run_time=1.0)
    box = boxed(rows[2], cfg.RESULT)
    play_in(scene, t, 5, Create(box.frame), run_time=0.6)

    # --- 5. a flat phone is not at equilibrium -----------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(rows[0], rows[1], put)), run_time=0.4)
    scene.play(VGroup(rows[2], box.frame).animate.scale(0.7).move_to([3.6, 2.6, 0]), run_time=0.6)
    phone = device_plate("phone", [-4.3, -0.32, 0], 4.2)
    cell = RoundedRectangle(width=0.6, height=1.1, corner_radius=0.06, stroke_color=cfg.WHITE, stroke_width=3).move_to(phone)
    cap = Rectangle(width=0.2, height=0.08, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1).next_to(cell, UP, buff=0)
    sliver = Rectangle(width=0.46, height=0.1, stroke_width=0, fill_color=cfg.RED, fill_opacity=1)
    sliver.move_to(cell.get_bottom() + UP * 0.1)
    phone = Group(phone, VGroup(cell, cap, sliver).rotate(-0.06))
    flat = VGroup(txt("flat", cfg.FONT["section"], cfg.RED), eq(r"\neq", cfg.FONT["section"], cfg.WHITE),
                  txt("equilibrium", cfg.FONT["section"], cfg.GREEN)).arrange(RIGHT, buff=0.3).move_to([1.6, 0.6, 0])
    scene.play(FadeIn(phone), FadeIn(flat), run_time=0.8)
    why = VGroup(chip("losses", cfg.HEAT), chip("wear", cfg.MUTED), chip("cut-off voltage", cfg.VOLTAGE))
    why.arrange(RIGHT, buff=0.35).move_to([1.6, -1.4, 0])
    for c in why:
        scene.play(FadeIn(c, shift=UP * 0.1), run_time=0.45)
    finish(scene, t, fill=lambda left: [Indicate(flat[0], color=cfg.RED, scale_factor=1.06, rate_func=there_and_back)])
