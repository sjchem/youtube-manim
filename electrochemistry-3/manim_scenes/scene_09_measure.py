"""Scene 09 — Measuring conductivity.

A projected 3D conductivity probe (``probe_stage``) dipped in a beaker: a dark
body with a textured grip and two small platinum plates at its tip. Beside it,
a labelled side view shows the field lines running
straight between the plates and bulging out around their edges ("the field spreads out",
schematic). The geometry is folded into one number: "the cell constant".
Name: K_cell = l / A (ideal plates), κ = K_cell / R.

Calibration (``cm.CAL``): the probe in the 0.010 M KCl standard, κ = 1.408
mS/cm. A wired benchtop meter reads 710 Ω. The next shot shows
K_cell = κ × R = 1.408 × 10⁻³ S/cm × 710 Ω ≈ 1.00 cm⁻¹ (boxed). An unknown
sample reads 500 Ω: κ = 1.00 cm⁻¹ / 500 Ω = 0.00200 S/cm = 2.00 mS/cm (boxed).

Two tricks: ``PolarPanel``s side by side — under DC the ions pile onto the
plates and the reading creeps up (``cm.POLAR.dc``, illustrative); under AC
they shuffle back and forth and the reading holds. Then "≈ 2 % per °C"
(``cm.TEMP_COEFF``) beside a thermometer: "meters measure temperature too".

Real example: a log ladder of real waters (``cm.LADDER``) — ultrapure 0.055
µS/cm, drinking water (illustrative), the KCl standard, seawater — with a
bracket "≈ a million ×" (``cm.LADDER.span``).
"""

from manim_scenes.lesson_flow import *


class Scene09Measure(Scene):
    def construct(self) -> None:
        play_scene(self)


def fringe_view(at) -> VGroup:
    """Side view of two plates with field lines: straight between them, bulging around the edges (schematic)."""
    c = np.asarray(at, dtype=float)
    gap, half = 1.5, 1.0
    left = Rectangle(width=0.16, height=2 * half, stroke_width=0, fill_color=cfg.PLATINUM, fill_opacity=0.95)
    right = left.copy()
    left.move_to(c + LEFT * gap / 2)
    right.move_to(c + RIGHT * gap / 2)
    lines_ = VGroup()
    for y in np.linspace(-0.8, 0.8, 5):
        lines_.add(Line(c + np.array([-gap / 2 + 0.1, y, 0]), c + np.array([gap / 2 - 0.1, y, 0]),
                        stroke_color=cfg.FIELD, stroke_width=3))
    for k, bulge in enumerate((0.45, 0.85, 1.3)):
        for sgn in (1, -1):
            y0 = sgn * (half - 0.08 * k)
            arc = VMobject(stroke_color=cfg.FIELD, stroke_width=3, stroke_opacity=0.75 - 0.15 * k)
            arc.set_points_smoothly([c + np.array([-gap / 2 + 0.05, y0, 0]),
                                     c + np.array([-gap / 4, y0 + sgn * bulge * 0.7, 0]),
                                     c + np.array([0, y0 + sgn * bulge, 0]),
                                     c + np.array([gap / 4, y0 + sgn * bulge * 0.7, 0]),
                                     c + np.array([gap / 2 - 0.05, y0, 0])])
            lines_.add(arc)
    decorative(lines_)
    group = VGroup(lines_, left, right)
    group.plates = VGroup(left, right)
    return group


def thermometer(at, color: str = cfg.RESIST) -> VGroup:
    tube = RoundedRectangle(width=0.36, height=2.2, corner_radius=0.18, stroke_color=cfg.WHITE, stroke_width=3)
    bulb = Circle(radius=0.32, stroke_color=cfg.WHITE, stroke_width=3, fill_color=color, fill_opacity=0.9)
    bulb.next_to(tube, DOWN, buff=-0.12)
    fill = RoundedRectangle(width=0.18, height=1.3, corner_radius=0.09, stroke_width=0, fill_color=color,
                            fill_opacity=0.9).move_to(tube.get_bottom() + UP * 0.75)
    return VGroup(tube, fill, bulb).move_to(at)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "Measuring conductivity")
    Cal = cm.CAL

    # --- 0. a probe ------------------------------------------------------------------------------------------------------------
    stage, ns = probe_stage(at=[-3.4, -0.3, 0], zoom=1.25)
    probe_tag = ns.label(txt("conductivity probe", cfg.FONT["small"], cfg.WHITE), ns.top, UP * 0.35)
    show(scene, stage, 1.0)
    scene.play(stage.fade(probe_tag, 1.0), *stage.turn(yaw=0.5), run_time=1.2)
    plates_tag = txt("two small parallel plates", cfg.FONT["body"], cfg.PLATINUM).move_to([3.3, 2.63, 0])
    play_in(scene, t, 1, FadeIn(plates_tag, shift=LEFT * 0.1), *stage.turn(yaw=0.3), run_time=1.5)

    # --- 1. the field spreads out: fold the geometry into one number -------------------------------------------------------------
    beat(scene, t, 1)
    side = fringe_view([3.3, 0.35, 0]).scale(.87)
    scene.play(FadeIn(side.plates), run_time=0.6)
    scene.play(Create(side[0], lag_ratio=0.05), run_time=1.6)
    spread = txt("the field spreads out", cfg.FONT["body"], cfg.FIELD).move_to([3.3, -2.05, 0])
    schem = note("schematic", cfg.MUTED, cfg.FONT["small"]).move_to([5.95, -1.38, 0])
    scene.play(FadeIn(spread), FadeIn(schem), run_time=0.6)
    scene.wait(1.5)
    k_chip = chip("all the geometry → one number: the cell constant", cfg.GOLD, cfg.FONT["body"]).move_to([0, -3.0, 0])
    play_in(scene, t, 2, FadeIn(k_chip, shift=UP * 0.1), run_time=0.8)

    # --- 2. ideal plates: K = l/A; κ = K/R --------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(side, spread, schem, plates_tag)), run_time=0.5)
    defs = VGroup(eq(r"K_{\mathrm{cell}} = \frac{l}{A}", cfg.FONT["title"], cfg.GOLD),
                  eq(r"\kappa = \frac{K_{\mathrm{cell}}}{R}", cfg.FONT["title"], cfg.CONDUCT)).arrange(DOWN, buff=0.6)
    defs.move_to([3.4, 0.5, 0])
    ideal = note("for ideal plates", cfg.MUTED, cfg.FONT["small"]).next_to(defs[0], UP, buff=0.3)
    scene.play(FadeIn(defs[0], shift=UP * 0.1), FadeIn(ideal), run_time=0.8)
    scene.wait(1.6)
    play_in(scene, t, 3, FadeIn(defs[1], shift=UP * 0.1), run_time=0.8)

    # --- 3. calibrate with the KCl standard ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(defs, ideal, k_chip)), run_time=0.5)
    std = VGroup(txt("standard:", cfg.FONT["body"], cfg.MUTED), chem("0.010\\ M\\ KCl", cfg.FONT["body"], cfg.WHITE))
    std.arrange(RIGHT, buff=0.25).move_to([3.3, 2.4, 0])
    k_known = eq(rf"\kappa = {Cal.kappa_std * 1e3:.3f}\ \mathrm{{mS/cm}}", cfg.FONT["section"], cfg.CONDUCT)
    k_known.next_to(std, DOWN, buff=0.35)
    scene.play(FadeIn(std), run_time=0.6)
    scene.play(FadeIn(k_known, shift=UP * 0.1), run_time=0.7)
    scene.wait(2.0)
    meter = bench_meter([3.48, -.82, 0], width=3.58)
    reading = txt(f"{Cal.r_std:.0f} Ω", cfg.FONT["body"], "#C2ECE1").move_to(meter.readout)
    fit_width(reading, 1.85)
    probe_end = stage.screen_point(ns.top)
    meter_end = meter.get_left() + DOWN * .27
    cable = CubicBezier(probe_end, probe_end + RIGHT * 2.2 + UP * .04,
                        meter_end + LEFT * 2.2, meter_end).set_stroke("#526D80", width=5)
    read_label = note("probe reading", cfg.MUTED).next_to(meter, DOWN, buff=.30)
    rig = VGroup(cable, meter, reading, read_label)
    scene.play(FadeIn(rig), run_time=0.8)
    scene.wait(2.4)
    hide(scene, stage, 0.6, FadeOut(rig), FadeOut(std))
    scene.play(k_known.animate.move_to([0, 2.6, 0]), run_time=0.5)
    calc = VGroup(eq(r"K_{\mathrm{cell}} = \kappa \times R", cfg.FONT["title"], cfg.GOLD),
                  eq(rf"= {Cal.kappa_std * 1e3:.3f}\times 10^{{-3}}\ \mathrm{{S/cm}} \times {Cal.r_std:.0f}\ \Omega",
                     cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.7, 0])
    scene.play(FadeIn(calc[0], shift=UP * 0.1), run_time=0.8)
    scene.play(FadeIn(calc[1], shift=UP * 0.1), run_time=0.8)
    answer = boxed(eq(rf"K_{{\mathrm{{cell}}}} \approx {Cal.k_shown:.2f}\ \mathrm{{cm^{{-1}}}}", cfg.FONT["title"],
                      cfg.GOLD)).move_to([0, -1.6, 0])
    play_in(scene, t, 4, FadeIn(answer, scale=1.05), run_time=0.9)

    # --- 4. an unknown sample reads 500 Ω -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(calc, k_known)), run_time=0.4)
    scene.play(answer.animate.scale(0.7).move_to([-4.3, 2.7, 0]), run_time=0.6)
    sample = VGroup(txt("unknown sample reads", cfg.FONT["body"], cfg.WHITE),
                    eq(rf"R = {Cal.r_sample:.0f}\ \Omega", cfg.FONT["section"], cfg.RESIST)).arrange(RIGHT, buff=0.35)
    sample.move_to([0.8, 1.3, 0])
    scene.play(FadeIn(sample, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.6)
    work = eq(rf"\kappa = \frac{{{Cal.k_shown:.2f}\ \mathrm{{cm^{{-1}}}}}}{{{Cal.r_sample:.0f}\ \Omega}}"
              rf" = {Cal.kappa:.5f}\ \mathrm{{S/cm}}", cfg.FONT["section"], cfg.WHITE).move_to([0, -0.2, 0])
    scene.play(FadeIn(work, shift=UP * 0.1), run_time=0.9)
    scene.wait(2.0)
    result = boxed(eq(rf"\kappa = {Cal.kappa_ms:.2f}\ \mathrm{{mS/cm}}", cfg.FONT["title"], cfg.CONDUCT))
    result.move_to([0, -2.1, 0])
    play_in(scene, t, 5, FadeIn(result, scale=1.05), run_time=0.9)

    # --- 5. AC, not DC -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    clock = ValueTracker(0.0)
    dc = PolarPanel("dc", clock.get_value, at=[-3.5, 1.05, 0], w=5.4, h=2.4)
    ac = PolarPanel("ac", clock.get_value, at=[3.5, 1.05, 0], w=5.4, h=2.4)
    dc_head = txt("steady DC", cfg.FONT["body"], cfg.RESIST).next_to(dc, UP, buff=0.3)
    ac_head = txt("small AC signal", cfg.FONT["body"], cfg.CONDUCT).next_to(ac, UP, buff=0.3)
    base = Cal.r_sample
    dc_read = reading_panel(lambda: base * cm.POLAR.dc(clock.get_value()), 0, at=[-3.5, -1.65, 0], title="reading",
                            unit="Ω", color=cfg.RESIST, width=3.2)
    ac_read = reading_panel(lambda: base * cm.POLAR.ac(clock.get_value()), 0, at=[3.5, -1.65, 0], title="reading",
                            unit="Ω", color=cfg.CONDUCT, width=3.2)
    scene.play(FadeIn(dc), FadeIn(dc_head), FadeIn(dc_read), run_time=0.8)
    scene.play(clock.animate.set_value(6.0), run_time=4.5, rate_func=linear)
    creep = txt("ions pile up: the reading creeps", cfg.FONT["small"], cfg.RESIST).move_to([-3.5, -3.05, 0])
    scene.play(FadeIn(creep), run_time=0.5)
    scene.play(FadeIn(ac), FadeIn(ac_head), FadeIn(ac_read), clock.animate.set_value(7.0), run_time=0.8,
               rate_func=linear)
    shuffle = txt("ions shuffle: the reading holds", cfg.FONT["small"], cfg.CONDUCT).move_to([3.5, -3.05, 0])
    scene.play(FadeIn(shuffle), clock.animate.set_value(7.6), run_time=0.6, rate_func=linear)
    illus = note("illustrative", cfg.MUTED, cfg.FONT["small"]).move_to([0, 3.35, 0])
    run = time_left(scene, t, 6)
    scene.play(FadeIn(illus), clock.animate.set_value(7.6 + run), run_time=run, rate_func=linear)

    # --- 6. temperature: about 2 % per degree -------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    for m in (dc, ac, dc_read, ac_read):
        for part in m.get_family():
            part.clear_updaters()
    clear(scene, run_time=0.5)
    therm = thermometer([-3.2, 0.3, 0])
    rate = eq(rf"\approx {cm.TEMP_COEFF * 100:.0f}\,\%\ \text{{per}}\ ^\circ\mathrm{{C}}", cfg.FONT["title"],
              cfg.CONDUCT).move_to([1.6, 0.9, 0])
    too = txt("so meters measure temperature too", cfg.FONT["body"], cfg.WHITE).move_to([1.6, -0.6, 0])
    scene.play(FadeIn(therm), FadeIn(rate, shift=UP * 0.1), run_time=0.9)
    play_in(scene, t, 7, FadeIn(too), run_time=0.6)

    # --- 7. real waters on a log ladder ----------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    ladder = LogLadder(at=[0, -0.2, 0], span=12.0)
    scene.play(FadeIn(ladder), run_time=0.8)
    colors = (cfg.WATER_O, cfg.WHITE, cfg.CONDUCT, cfg.CHLORIDE)
    marks = VGroup()
    for (name, value, illustrative), color, up in zip(cm.LADDER.entries, colors, (True, False, True, False)):
        label = {"KCl standard": "KCl\nstandard", "drinking water": "drinking water\n(typical, illustrative)"}.get(name, name)
        marks.add(ladder.marker(label, value, color, up))
    for m in marks:
        scene.play(FadeIn(m, shift=UP * 0.08), run_time=0.7)
        scene.wait(0.8)
    lo, hi = ladder.point(cm.LADDER.entries[0][1]), ladder.point(cm.LADDER.entries[-1][1])
    span = DoubleArrow(lo + UP * 2.2, hi + UP * 2.2, buff=0, color=cfg.GOLD, stroke_width=5,
                       max_tip_length_to_length_ratio=0.04)
    million = VGroup(txt("≈ a million ×", cfg.FONT["body"], cfg.GOLD)).next_to(span, UP, buff=0.15)
    scene.play(GrowFromCenter(span), FadeIn(million), run_time=0.9)
    finish(scene, t, fill=lambda left_s: [Indicate(million, color=cfg.WHITE, scale_factor=1.06)])
