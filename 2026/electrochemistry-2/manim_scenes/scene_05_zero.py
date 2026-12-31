"""Scene 05 — Finding zero volts.

A zinc strip in a projected glass beaker with a benchtop voltmeter. One lead
touches the strip and the other dangles: the display shows "– – –" and "one
electrode, on its own?". A second lead arrives at a second point: "a voltmeter
only measures a difference". A mountain (``mountain``) rises from a dashed sea
level; an arrow from the sea to the summit reads "8 849 m" (``pm.EVEREST_M``),
"measured from an agreed zero: sea level". Then the 3D standard hydrogen
electrode alone (``cell_stage`` with ``left="H"``, its right half, bridge and
wire hidden): a platinum plate in acid, an inlet tube and hydrogen bubbles
rising over the platinum; tags "platinum", "acid · H⁺", "H₂ gas"; beside it
2H⁺ + 2e⁻ ⇌ H₂. Chips "H⁺ at effective concentration 1", "H₂ at 1 bar", then
the boxed "E° = 0.00 V · by definition". "a reference, like sea level". The zinc
half-cell, the bridge, the wire and the meter fade in; the panel reads
−0.76 V ("25 °C"); the cell is rebuilt with copper and reads +0.34 V
(``pm.SHE.reading``). Last: a short column — Cu +0.34, H 0.00, Zn −0.76 — "every
electrode gets a number".
"""

from manim_scenes.lesson_flow import *


class Scene05Zero(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "Finding zero volts")
    S = pm.SHE

    # --- 0. one electrode, on its own? ------------------------------------------------------------------------------------
    half, _, terminal = electrode_vessel([-3.6, -0.92, 0], radius=1.35, height=2.4)
    box = bench_meter([1.6, 1.38, 0], width=2.75)
    dashes = txt("– – –", cfg.FONT["section"], cfg.VOLTAGE).move_to(box.readout)
    top = half.screen_point(terminal)
    lead_a = polyline([box.get_left() + DOWN * 0.3, [top[0], box.get_left()[1] - 0.3, 0], top], cfg.WHITE, 4)
    lead_b = polyline([box.get_bottom() + RIGHT * 0.6, box.get_bottom() + RIGHT * 0.6 + DOWN * 1.4,
                       box.get_bottom() + RIGHT * 1.0 + DOWN * 2.1], cfg.MUTED, 4)
    show(scene, half, 0.8)
    scene.play(FadeIn(box), FadeIn(dashes), Create(lead_a), Create(lead_b), run_time=1.0)
    alone = lines("one electrode,", "on its own?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([5.0, -0.9, 0])
    play_in(scene, t, 1, FadeIn(alone, shift=LEFT * 0.1), run_time=0.7)

    # --- 1. a voltmeter only measures a difference --------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(alone), run_time=0.4)
    pa = Dot(top, radius=0.12, color=cfg.GOLD)
    pb = Dot(box.get_bottom() + RIGHT * 1.0 + DOWN * 2.1, radius=0.12, color=cfg.GOLD)
    a_t = txt("A", cfg.FONT["small"], cfg.GOLD).next_to(pa, LEFT, buff=0.2)
    b_t = txt("B", cfg.FONT["small"], cfg.GOLD).next_to(pb, RIGHT, buff=0.2)
    scene.play(FadeIn(pa), FadeIn(pb), FadeIn(a_t), FadeIn(b_t), run_time=0.6)
    diff = eq(r"\text{reading} = \varphi_A - \varphi_B", cfg.FONT["body"], cfg.VOLTAGE).move_to([4.3, -2.35, 0])
    only = txt("only a difference", cfg.FONT["body"], cfg.WHITE).next_to(diff, DOWN, buff=0.35)
    scene.play(Write(diff), run_time=1.0)
    play_in(scene, t, 2, FadeIn(only), run_time=0.6)

    # --- 2. heights are measured from sea level -------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, half, 0.6, FadeOut(VGroup(box, dashes, lead_a, lead_b, pa, pb, a_t, b_t, diff, only)))
    hill = mountain([-2.2, -2.3, 0], height=4.8, width=6.4)
    scene.play(FadeIn(hill, shift=UP * 0.3), run_time=1.2)
    x_up = hill.get_right()[0] - 0.2
    rise = DoubleArrow([x_up, hill.base_y, 0], [x_up, hill.peak[1], 0], buff=0, color=cfg.GOLD, stroke_width=6,
                       tip_length=0.25)
    guide = DashedLine(hill.peak, [x_up, hill.peak[1], 0], color=cfg.MUTED, stroke_width=2, dash_length=0.1)
    height = txt(f"{rd.thousands(pm.EVEREST_M)} m", cfg.FONT["section"], cfg.GOLD).next_to(rise, RIGHT, buff=0.3)
    everest = txt("Everest", cfg.FONT["small"], cfg.WHITE).next_to(height, UP, buff=0.2).align_to(height, LEFT)
    scene.play(GrowFromEdge(rise, DOWN), Create(guide), run_time=1.0)
    scene.play(FadeIn(height), FadeIn(everest), run_time=0.6)
    sea = txt("sea level = 0", cfg.FONT["body"], cfg.CYAN).move_to([4.6, hill.base_y + 0.45, 0])
    scene.play(FadeIn(sea), Indicate(hill.level, color=cfg.CYAN), run_time=1.0)
    agreed = txt("an agreed zero", cfg.FONT["small"], cfg.CYAN).next_to(sea, DOWN, buff=0.25)
    play_in(scene, t, 3, FadeIn(agreed), run_time=0.6)

    # --- 3. the standard hydrogen electrode, in 3D -------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(hill, rise, guide, height, everest, sea, agreed)), run_time=0.6)
    cell, ns = cell_stage(at=[1.3, -0.6, 0], zoom=1.25, yaw=0.16, pitch=0.24, run=SHE_RUN, left="H", right="Zn")
    right_half = [ns.right_beaker.back, ns.right_beaker.front, ns.right_plate, ns.r_ions]
    hide_parts(ns, "bridge", "wire", "lever", "contacts")
    for body in right_half:
        body.presence = 0.0
    ns.bridge_show.value = 0.0
    show(scene, cell, 1.0)
    C = CELL
    pt_t = ns.label(txt("platinum", cfg.FONT["small"], cfg.PLATINUM), [C.xl - C.e_dx, C.e_top, C.e_z], UP * 0.35 + RIGHT * 0.9)
    acid_t = ns.label(txt("acid · H⁺", cfg.FONT["small"], cfg.ACID), [C.xl - C.radius, -1.2, 0.0], LEFT * 1.0)
    gas_t = ns.label(txt("H₂ gas", cfg.FONT["small"], cfg.HYDROGEN), [C.xl - C.e_dx - 0.62, C.top + 0.35, C.e_z], UP * 0.35)
    scene.play(cell.fade(pt_t, 1.0), cell.fade(gas_t, 1.0), cell.fade(acid_t, 1.0), run_time=0.7)
    she = txt("standard hydrogen electrode", cfg.FONT["body"], cfg.PLATINUM).move_to([0, 3.35, 0])
    scene.play(FadeIn(she, shift=DOWN * 0.1), run_time=0.7)
    scene.wait(1.6)
    couple = chem(r"2H^+ + 2e^- <=> H_2", cfg.FONT["body"], cfg.WHITE).move_to([4.4, 1.3, 0])
    couple[0][4:7].set_color(cfg.ELECTRON)
    swap_t = note("platinum lets them interconvert", cfg.PLATINUM, cfg.FONT["small"]).next_to(couple, DOWN, buff=0.3)
    play_in(scene, t, 4, Write(couple), FadeIn(swap_t), run_time=1.2)

    # --- 4. standard conditions: defined as zero ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(swap_t), FadeOut(she), run_time=0.4)
    conds = VGroup(chip(f"H⁺: effective concentration {rd.fixed(S.activity)}", cfg.ACID),
                   chip(f"H₂: {rd.fixed(S.pressure_bar)} bar", cfg.HYDROGEN)).arrange(DOWN, buff=0.25)
    conds.move_to([3.85, -0.35, 0])
    scene.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.1) for c in conds], lag_ratio=0.4), run_time=1.2)
    zero = VGroup(eq(rf"E^\circ = {rd.fixed(S.e, 2)}\ \mathrm{{V}}", cfg.FONT["section"], cfg.VOLTAGE),
                  txt("by definition", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.2)
    zero.move_to([4.4, -2.45, 0])
    zbox = boxed(zero, cfg.VOLTAGE)
    scene.play(FadeIn(zero, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 5, Create(zbox.frame), run_time=0.7)

    # --- 5. not "nothing happens": a reference, like sea level -------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(conds), FadeOut(couple), run_time=0.5)
    ref = VGroup(txt("a reference point,", cfg.FONT["body"], cfg.CYAN), txt("like sea level", cfg.FONT["body"], cfg.CYAN))
    ref.arrange(DOWN, buff=0.18).move_to([4.4, 1.1, 0])
    level = DashedLine([2.0, 0.1, 0], [6.8, 0.1, 0], color=cfg.CYAN, stroke_width=3, dash_length=0.14)
    play_in(scene, t, 6, FadeIn(ref), Create(level), run_time=0.9)

    # --- 6. zinc against it: −0.76 V; copper: +0.34 V ------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(ref, level, zero, zbox.frame)), cell.fade(pt_t, 0.0), cell.fade(acid_t, 0.0),
               cell.fade(gas_t, 0.0), run_time=0.5)
    scene.play(cell.glide([-1.3, -0.3, 0]), cell.zoom_to(1.0), run_time=1.0)
    scene.play(*part_fade(cell, right_half, 1.0), *part_fade(cell, ns.bridge, 1.0), ns.bridge_show.to(cell, 1.0),
               *part_fade(cell, ns.wire, 1.0), *part_fade(cell, [ns.lever, *ns.contacts], 1.0), cell.fade(ns.meter, 1.0),
               run_time=1.0)
    reading = ValueTracker(0.0)
    panel = reading_panel(reading.get_value, 2, at=[5.15, 1.3, 0], signed=True)
    face = meter_display(cell, ns, reading.get_value, 2, signed=True)
    names = [ns.label(txt("H₂ | Pt", cfg.FONT["small"], cfg.PLATINUM), [C.xl, C.base, C.radius], DOWN * 0.45),
             ns.label(txt("zinc", cfg.FONT["small"], cfg.ZINC), [C.xr, C.base, C.radius], DOWN * 0.45)]
    temp = note(f"{S.celsius} °C", cfg.MUTED, cfg.FONT["small"]).next_to(panel, DOWN, buff=0.3)
    scene.play(FadeIn(panel), FadeIn(face), FadeIn(temp), *[cell.fade(n, 1.0) for n in names], run_time=0.6)
    scene.play(reading.animate.set_value(S.reading("Zn")), run_time=1.2)
    scene.wait(1.6)
    face.clear_updaters()
    hide(scene, cell, 0.5, FadeOut(face))
    cell2, ns2 = cell_stage(at=[-1.3, -0.3, 0], zoom=1.0, yaw=0.16, pitch=0.24, run=SHE_RUN, left="H", right="Cu")
    face2 = meter_display(cell2, ns2, reading.get_value, 2, signed=True)
    names2 = [ns2.label(txt("H₂ | Pt", cfg.FONT["small"], cfg.PLATINUM), [C.xl, C.base, C.radius], DOWN * 0.45),
              ns2.label(txt("copper", cfg.FONT["small"], cfg.COPPER), [C.xr, C.base, C.radius], DOWN * 0.45)]
    ns2.meter.presence = 1.0
    show(scene, cell2, 0.5)
    scene.play(*[cell2.fade(n, 1.0) for n in names2], FadeIn(face2), run_time=0.4)
    play_in(scene, t, 7, reading.animate.set_value(S.reading("Cu")), run_time=1.2)

    # --- 7. every electrode gets a number --------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    panel.number.clear_updaters()
    face2.clear_updaters()
    hide(scene, cell2, 0.5, FadeOut(VGroup(panel, face2, temp)))
    rows = VGroup(*[VGroup(eq(COUPLE_TEX[k], cfg.FONT["body"], COUPLE_COLOR[k]),
                           txt(rd.signed(pm.E_STD[k], 2) + " V", cfg.FONT["body"], cfg.VOLTAGE)).arrange(RIGHT, buff=0.6)
                    for k in ("Cu", "H", "Zn")]).arrange(DOWN, buff=0.4, aligned_edge=RIGHT).move_to([0, 0.2, 0])
    scene.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.15) for r in rows], lag_ratio=0.3), run_time=1.2)
    finish(scene, t, fill=lambda left: [Indicate(rows[1], color=cfg.PLATINUM, scale_factor=1.04, rate_func=there_and_back)])
