"""Scene 01 — A battery from one metal (the hook).

The 3D copper | copper cell (``cell_stage`` with ``pm.CONC_RUN``): two
identical copper strips, each in blue copper sulfate (25 ions drawn per
beaker, both labelled 0.10 M from ``pm.CONC``), a wire, a salt bridge and a
voltmeter. Chips "same metal · same solution · same concentration"; a
3-2-1 countdown for "what will it read?"; the display shows 0.000 V. The left
solution is diluted a hundredfold: 22 of its ions leave and its blue fades
(0.10 M → 0.001 M), while the display climbs with the model,
E = (RT/2F) ln(c_right / c_left), to 0.059 V. The meter is swapped for a
resistor: gold electrons run along the wire from the dilute side to the
concentrated side ("e⁻" arrow). The question "How can two identical metals
make a battery?" Then a 3D Part 1 recap (zinc | copper → 1.10 V, "but where
does voltage come from?") and the title card "Where Does Voltage Come From?",
"Visual Chemistry · Electrochemistry · Part 2", Data Alchemist.
"""

from manim_scenes.lesson_flow import *


class Scene01Identical(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    C, P = pm.CONC, pm.CONC_PIC

    # --- 0. two identical copper half-cells, joined -----------------------------------------------------------------
    cell, ns = cell_stage(at=[-2.05, -0.30, 0], zoom=1.0, yaw=0.31, pitch=0.30, run=pm.CONC_RUN,
                          left="Cu", right="Cu", left_extra=P.full - P.dilute)
    hide_parts(ns, "bridge", "wire", "lever", "contacts")
    ns.bridge_show.value = 0.0
    show(scene, cell, 1.2)
    names = [ns.label(txt("copper", cfg.FONT["small"], cfg.COPPER), np.array([-3.85, 0.45, 0.0]), LEFT * 0.84),
             ns.label(txt("copper", cfg.FONT["small"], cfg.COPPER), np.array([3.85, 0.45, 0.0]), RIGHT * 0.84)]
    scene.play(*[cell.fade(n, 1.0) for n in names], *cell.turn(yaw=0.16, pitch=0.24), run_time=0.6)
    dilute_f = ValueTracker(0.0)
    conc_l = lambda: C.dilution(dilute_f.get_value())           # noqa: E731

    def c_tag(value: float, side: int) -> Tag:
        body = txt(f"{rd.fixed(value, 3 if value < 0.01 else 2)} M", cfg.FONT["small"], cfg.WHITE)
        return ns.label(body, np.array([side * 2.55, -2.45, 0.65]), DOWN * 0.48)

    left_c, right_c = c_tag(C.concentrated, -1), c_tag(C.concentrated, 1)
    scene.play(cell.fade(left_c, 1.0), cell.fade(right_c, 1.0), run_time=0.6)
    scene.play(*part_fade(cell, ns.wire, 1.0), *part_fade(cell, [ns.lever, *ns.contacts], 1.0), cell.fade(ns.meter, 1.0),
               run_time=0.9)
    scene.play(*part_fade(cell, ns.bridge, 1.0), ns.bridge_show.to(cell, 1.0), run_time=0.9)
    panel_at = [5.15, 1.25, 0]
    value = lambda: C.e(conc_l(), C.concentrated)              # noqa: E731
    meter = reading_panel(value, 3, at=panel_at)
    blank = VGroup(meter.box.copy(), meter[1].copy(), txt("?", cfg.FONT["title"], cfg.VOLTAGE).move_to(meter.number))
    lead = DashedLine(cell.screen_point(ns.centre) + RIGHT * 0.85, meter.box.get_left(), color=cfg.MUTED,
                      stroke_width=2, dash_length=0.1).set_opacity(0.6)
    play_in(scene, t, 1, FadeIn(blank), Create(lead), run_time=0.9)

    # --- 1. same, same, same: predict the reading ---------------------------------------------------------------------
    beat(scene, t, 1)
    same = VGroup(chip("same metal", cfg.COPPER), chip("same solution", cfg.COPPER_ION),
                  chip("same concentration", cfg.WHITE)).arrange(RIGHT, buff=0.3).move_to([0, 3.4, 0])
    scene.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in same], lag_ratio=0.35), run_time=1.4)
    scene.wait(2.0)
    ask = lines("what will", "it read?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([5.15, -0.55, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    countdown(scene, [5.15, -2.45, 0], 3)

    # --- 2. zero --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    face = meter_display(cell, ns, value, 3)
    scene.play(FadeOut(ask), FadeOut(blank), run_time=0.3)
    scene.play(FadeIn(meter), FadeIn(face), run_time=0.4)
    scene.play(Flash(meter.number.get_center(), color=cfg.VOLTAGE, flash_radius=1.2), run_time=0.8)
    nothing = lines("no difference,", "no voltage", color=cfg.MUTED, size=cfg.FONT["small"]).move_to([5.15, -0.55, 0])
    play_in(scene, t, 3, FadeIn(nothing), run_time=0.6)

    # --- 3. change one thing: dilute the left a hundredfold -------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(same), FadeOut(nothing), run_time=0.5)
    one = chip("change one thing", cfg.GOLD).move_to([0, 3.4, 0])
    scene.play(FadeIn(one, shift=DOWN * 0.1), cell.fade(left_c, 0.0), run_time=0.5)
    times = txt(f"dilute ×{rd.fixed(C.ratio)}", cfg.FONT["body"], cfg.CYAN).move_to([-5.3, 2.35, 0])
    arrow = Arrow([-5.9, 1.9, 0], [-5.15, 0.25, 0], buff=0, color=cfg.CYAN, stroke_width=6,
                  max_tip_length_to_length_ratio=0.18)
    scene.play(FadeIn(times), GrowArrow(arrow), run_time=0.6)
    scene.play(dilute_f.animate.set_value(1.0), ns.extra.to(cell, 0.0), ns.tint_l.to(cell, 0.05),
               run_time=4.2, rate_func=smooth)
    new_left = c_tag(C.dilute, -1)
    play_in(scene, t, 4, FadeOut(times), FadeOut(arrow), cell.fade(new_left, 1.0), run_time=0.6)

    # --- 4. 0.059 V; swap in a load: electrons flow dilute → concentrated ----------------------------------------------
    beat(scene, t, 4)
    frame = glow_frame(meter.box, cfg.VOLTAGE, buff=0.08)
    scene.play(FadeIn(frame), Indicate(meter.number, color=cfg.VOLTAGE, scale_factor=1.1), run_time=1.0)
    scene.wait(1.2)
    meter.number.clear_updaters()
    face.clear_updaters()
    scene.play(FadeOut(VGroup(frame, meter, lead, one, face)), cell.fade(ns.meter, 0.0), run_time=0.6)
    scene.play(cell.glide([0.0, -0.25, 0]), cell.zoom_to(1.04), run_time=1.0)
    load_t = ns.label(txt("resistor", cfg.FONT["small"], cfg.ORANGE), ns.centre, UP * 0.52)
    scene.play(cell.fade(ns.load, 1.0), cell.fade(load_t, 1.0), run_time=0.7)
    scene.play(ns.current.to(cell, 0.7), run_time=1.2)
    y_wire = cell.screen_point(ns.centre)[1]
    x_l, x_r = cell.screen_point(ns.l_top)[0], cell.screen_point(ns.r_top)[0]
    flow = flow_arrow([x_l + 0.4, y_wire + 0.94, 0], [x_r - 0.4, y_wire + 0.94, 0], cfg.ELECTRON, "e⁻", side=LEFT)
    flow.tag.next_to(flow.arrow, LEFT, buff=0.25)
    sides = [ns.label(note("dilute", cfg.CYAN, cfg.FONT["small"]), np.array([-2.55, -2.45, 0.0]), DOWN * 0.53),
             ns.label(note("concentrated", cfg.COPPER_ION, cfg.FONT["small"]), np.array([2.55, -2.45, 0.0]), DOWN * 0.53)]
    scene.play(cell.fade(new_left, 0.0), cell.fade(right_c, 0.0), *[cell.fade(n, 0.0) for n in names], run_time=0.4)
    scene.play(*[cell.fade(sd, 1.0) for sd in sides], run_time=0.5)
    play_in(scene, t, 5, FadeIn(flow), run_time=0.7)

    # --- 5. one metal, a battery: how? ------------------------------------------------------------------------------------
    beat(scene, t, 5)
    q = txt("How can two identical metals make a battery?", cfg.FONT["body"], cfg.GOLD)
    fit_width(q, 13.6)
    q.move_to([0, 3.53, 0])
    scene.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.9)
    play_in(scene, t, 6, *cell.turn(yaw=0.24), run_time=3.0)

    # --- 6. Part 1 recap: two different metals gave 1.10 V, but why? -----------------------------------------------------
    beat(scene, t, 6)
    hide(scene, cell, 0.7, FadeOut(VGroup(q, flow)))
    recap, previous = cell_stage(at=[-3.85, -0.55, 0], zoom=0.79, yaw=0.19, pitch=0.24)
    previous.meter.presence = 1.0
    part1 = txt(cfg.PREVIOUS_EPISODE, cfg.FONT["small"], cfg.MUTED)
    fit_width(part1, 6.55)
    part1.move_to([-3.8, 2.48, 0])
    show(scene, recap, 0.8, FadeIn(part1))
    volt = meter_display(recap, previous, lambda: pm.DANIELL.e_cell)
    scene.play(FadeIn(volt), run_time=0.7)
    why = lines("but where does", "voltage come from?", color=cfg.GOLD, size=cfg.FONT["section"]).move_to([3.8, 0.0, 0])
    play_in(scene, t, 7, FadeIn(why, shift=LEFT * 0.15), run_time=0.9)

    # --- 7. the plan, then the title ------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    volt.clear_updaters()
    hide(scene, recap, 0.6, FadeOut(VGroup(part1, volt, why)))
    plan = VGroup(chip("the metal | liquid boundary", cfg.CYAN, cfg.FONT["body"]),
                  chip("a scale for voltage", cfg.VOLTAGE, cfg.FONT["body"]),
                  chip("the Nernst equation", cfg.GOLD, cfg.FONT["body"])).arrange(DOWN, buff=0.35).move_to([0, 0.2, 0])
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in plan], lag_ratio=0.4), run_time=1.6)
    scene.wait(3.0)
    scene.play(FadeOut(plan), run_time=0.5)
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.6, 0])
    series = txt(f"{cfg.SERIES_LABEL} · {cfg.PROJECT_PART}", cfg.FONT["body"], cfg.WHITE).move_to([0, -1.5, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -2.35, 0])
    spark = VGroup(*[electron_badge(0.09).move_to([x, -0.95, 0]) for x in np.linspace(-3.2, 3.2, 9)])
    scene.play(FadeIn(card, scale=1.04), run_time=1.0)
    scene.play(FadeIn(series, shift=UP * 0.1), FadeIn(brand), LaggedStart(*[FadeIn(s) for s in spark], lag_ratio=0.12),
               run_time=0.9)
    finish(scene, t, fill=lambda left: [card.animate(rate_func=there_and_back).scale(1.02)])
