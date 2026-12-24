"""Scene 05 — The lithium-ion shuttle.

Three horizontal bars, "metal that gives up one mole of electrons": lead, zinc
and lithium, lengths ∝ ``bm.grams_per_mol_electrons`` (M / z), their grams at
the ends. Lithium's bar is a sliver; chip "lithium: the lightest metal".

The lithium-ion cell in 3D (``liion_stage``), charged; chip "lithium ions move
between two solids". The camera turns towards the graphite: tag "graphite:
stacked carbon sheets", a bracket of the green ions between the sheets, chip
"intercalation: slid between the layers". The host: tag "positive host: metal
oxide or LiFePO₄". The separator: tag "separator: ions yes, electrons no".

Predict, with "phone" on the wire: "phone running: which way do the ions go?
the electrons?" and a countdown. Discharge (``soc`` 1 → 0): green ions cross
the separator to the host, gold electrons run graphite → phone → host round the
wire (phase = ``SHUTTLE.electrons_passed``). Green arrow "Li⁺ inside" over the
separator and gold arrow "e⁻ outside" on the wire; the reaction from
``bm.GRAPHITE_RXN`` beneath: LiC₆ → C₆ + Li⁺ + e⁻.

Charging: "charger" replaces "phone", both arrows flip, and the ions slide
back into graphite (``soc`` 0 → 1).

Close: chip "a reversible shuttle"; "lithium held inside graphite's layers",
and a struck-out "a block of lithium metal".
"""

from manim_scenes.lesson_flow import *


class Scene05Lithium(Scene):
    def construct(self) -> None:
        play_scene(self)


def flow_tag(color: str, words: str, point_right: bool = True) -> VGroup:
    arrow = Arrow(LEFT * 0.75, RIGHT * 0.75, buff=0, color=color, stroke_width=7, max_tip_length_to_length_ratio=0.32)
    if not point_right:
        arrow.rotate(PI)
    label = txt(words, cfg.FONT["tiny"], color).next_to(arrow, UP, buff=0.08)
    return VGroup(arrow, label)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "05", "The lithium-ion shuttle")

    # --- 0. lead is heavy; lithium is the lightest metal ----------------------------------------------------------------
    metals = (("lead", "Pb", cfg.LEAD_METAL), ("zinc", "Zn", cfg.ZINC), ("lithium", "Li", cfg.LITHIUM_ION))
    top = bm.grams_per_mol_electrons("Pb")
    unit = 8.2 / top
    rows = VGroup()
    for k, (name, sym, col) in enumerate(metals):
        g = bm.grams_per_mol_electrons(sym)
        y = 0.75 - 1.5 * k
        bar = Rectangle(width=max(g * unit, 0.06), height=0.74, stroke_width=0, fill_color=col, fill_opacity=0.9)
        bar.move_to([-3.6, y, 0], aligned_edge=LEFT)
        name_t = txt(name, cfg.FONT["body"], col).next_to(bar, LEFT, buff=0.3)
        name_t.align_to(np.array([-3.85, 0, 0]), RIGHT)
        grams = txt(f"{rd.fixed(g, 0 if g > 10 else 1)} g", cfg.FONT["small"], cfg.WHITE).next_to(bar, RIGHT, buff=0.2)
        rows.add(VGroup(name_t, bar, grams))
    caption = lines("metal needed to give up", "one mole of electrons", color=cfg.MUTED, size=cfg.FONT["small"])
    caption.move_to([0, 2.55, 0])
    scene.play(FadeOut(head), run_time=0.4)
    scene.play(FadeIn(caption), run_time=0.5)
    for row in rows:
        scene.play(FadeIn(row[0]), GrowFromEdge(row[1], LEFT), FadeIn(row[2]), run_time=0.8)
        scene.wait(0.6)
    light = chip("lithium: the lightest metal", cfg.LITHIUM_ION, cfg.FONT["small"]).move_to([0, -3.1, 0])
    play_in(scene, t, 1, FadeIn(light, shift=UP * 0.1), Indicate(rows[2][1], color=cfg.LITHIUM_ION), run_time=0.8)

    # --- 1. a lithium-ion cell: ions move between two solids --------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(rows), FadeOut(caption), FadeOut(light), run_time=0.5)
    soc = Knob(1.0)
    cell, ns = liion_stage([0, -0.35, 0], soc=soc, zoom=0.95, yaw=0.42, pitch=0.26)
    show(scene, cell, 0.9)
    move = chip("lithium ions move between two solids", cfg.LITHIUM_ION, cfg.FONT["small"]).move_to([0, 3.3, 0])
    play_in(scene, t, 2, FadeIn(move, shift=DOWN * 0.1), run_time=0.6)

    # --- 2. graphite: stacked sheets; intercalation -----------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(move), cell.turn(yaw=0.06, pitch=0.1), cell.zoom_to(1.1), run_time=2.0, rate_func=smooth)
    g_t = ns.label(txt("graphite: stacked carbon sheets", cfg.FONT["small"], cfg.GRAPHITE), ns.graphite_point,
                   DOWN * 0.55)
    scene.play(cell.fade(g_t, 1.0), run_time=0.5)
    scene.wait(2.0)
    deck = chip("intercalation: slid between the layers", cfg.LITHIUM_ION, cfg.FONT["small"]).move_to([0, 3.3, 0])
    scene.play(FadeIn(deck, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 3, cell.turn(yaw=0.42, pitch=0.26), cell.zoom_to(0.95), run_time=3.2, rate_func=smooth)

    # --- 3. the positive host and the separator ----------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(deck), cell.fade(g_t, 0.0), run_time=0.4)
    h_t = ns.label(lines("positive host:", "metal oxide or LiFePO₄", color=cfg.HOST, size=cfg.FONT["small"], buff=0.1),
                   ns.host_point, DOWN * 0.75)
    scene.play(cell.fade(h_t, 1.0), run_time=0.5)
    scene.wait(3.4)
    sep = chip("separator: ions yes, electrons no", cfg.SEPARATOR, cfg.FONT["small"]).move_to([0, 3.3, 0])
    scene.play(FadeIn(sep, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 4, Indicate(sep, color=cfg.SEPARATOR, scale_factor=1.04), run_time=1.0)

    # --- 4. predict: which way, ions and electrons? -----------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(sep), cell.fade(h_t, 0.0), run_time=0.4)
    phone = ns.label(chip_of("phone", cfg.GOLD), ns.load_point, UP * 0.45)
    scene.play(cell.fade(phone, 1.0), run_time=0.4)
    ask = lines("phone running: which way", "do the ions go? the electrons?", color=cfg.GOLD, size=cfg.FONT["small"])
    ask.move_to([0, -3.05, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.5)
    left = time_left(scene, t, 5)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [5.6, 2.2, 0], 3)

    # --- 5. discharge: ions inside to the host, electrons outside through the phone --------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(ask), run_time=0.3)
    ion_f = ns.label(flow_tag(cfg.LITHIUM_ION, "Li⁺ inside"), ns.sep_point, UP * 0.05)
    e_f = ns.label(flow_tag(cfg.ELECTRON, "e⁻ outside"), np.array([-2.7, LI.wire_y, 0]), UP * 0.08)
    scene.play(soc.to(cell, 0.7), cell.fade(ion_f, 1.0), cell.fade(e_f, 1.0), run_time=2.6, rate_func=linear)
    scene.play(soc.to(cell, 0.25), run_time=5.0, rate_func=linear)
    rx = reaction(bm.GRAPHITE_RXN.left, bm.GRAPHITE_RXN.right, cfg.FONT["body"], cfg.WHITE).move_to([0, -3.15, 0])
    scene.play(FadeIn(rx, shift=UP * 0.1), soc.to(cell, 0.1), run_time=1.6, rate_func=linear)
    play_in(scene, t, 6, soc.to(cell, 0.0), run_time=2.4, rate_func=linear)

    # --- 6. charging: the shuttle runs backwards --------------------------------------------------------------------
    beat(scene, t, 6)
    charger = ns.label(chip_of("charger", cfg.GOLD), ns.load_point, UP * 0.45)
    ion_b = ns.label(flow_tag(cfg.LITHIUM_ION, "Li⁺ back", point_right=False), ns.sep_point, UP * 0.05)
    e_b = ns.label(flow_tag(cfg.ELECTRON, "e⁻ back", point_right=False), np.array([-2.7, LI.wire_y, 0]), UP * 0.08)
    scene.play(FadeOut(rx), cell.fade(phone, 0.0), cell.fade(ion_f, 0.0), cell.fade(e_f, 0.0), run_time=0.4)
    scene.play(cell.fade(charger, 1.0), cell.fade(ion_b, 1.0), cell.fade(e_b, 1.0), run_time=0.5)
    play_in(scene, t, 7, soc.to(cell, 1.0), run_time=7.0, rate_func=linear)

    # --- 7. a reversible shuttle, not a block of lithium metal ------------------------------------------------------
    beat(scene, t, 7)
    scene.play(cell.fade(charger, 0.0), cell.fade(ion_b, 0.0), cell.fade(e_b, 0.0), run_time=0.4)
    shuttle = chip("a reversible shuttle", cfg.GREEN, cfg.FONT["body"]).move_to([0, 3.25, 0])
    scene.play(FadeIn(shuttle, shift=DOWN * 0.1), run_time=0.6)
    held = txt("lithium held inside graphite's layers", cfg.FONT["small"], cfg.LITHIUM_ION).move_to([-3.3, -3.2, 0])
    scene.play(FadeIn(held), run_time=0.5)
    scene.wait(1.2)
    metal = txt("a block of lithium metal", cfg.FONT["small"], cfg.MUTED).move_to([3.7, -3.2, 0])
    cut = strike(metal, cfg.RED)
    scene.play(FadeIn(metal), run_time=0.4)
    scene.play(Create(cut), run_time=0.4)
    finish(scene, t, stage=cell)
