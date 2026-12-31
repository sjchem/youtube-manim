"""Scene 03 — Inside an electrolytic cell.

A 2D cutaway (``ElectroCell``): a tank of electrolyte with green cations and
purple anions, two platinum electrodes, and a DC supply above wired + to the
left electrode and − to the right one. Labels "electrolyte", "DC supply".

Gold electrons start round the wires: down into the right electrode — "cathode
(−)" in cyan with "gains e⁻: reduction" — and up out of the left one — "anode
(+)" in coral with "loses e⁻: oxidation". The ions start to drift: cations
right, anions left, with small arrows; two chips: "electrons: in the wires"
(gold) and "ions: in the liquid".

Predict: a lone gold electron starts across the liquid from the cathode
("?" and a countdown). Answer: it is struck out with a red cross; "handed over
at each surface" with a gold flash at each electrode face; "the liquid stays
neutral".

The trap: a 2 × 2 table, rows "anode · oxidation" and "cathode · reduction"
(names locked), columns "galvanic" and "electrolytic"; the signs flip from −/+
to +/− while the names stay. Rule chip: "oxidation at the anode, reduction at
the cathode, always".
"""

from manim_scenes.lesson_flow import *


class Scene03Inside(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Inside an electrolytic cell")

    # --- 0. two electrodes, an electrolyte, a DC supply ---------------------------------------------------------------------
    cell = ElectroCell(at=[0, -.27, 0], w=8.6, h=3.42, ions=((cfg.CATION, 1, 8), (cfg.ANION, -1, 8)))
    cell.presence.set_value(0.0)
    scene.add(cell)
    scene.play(cell.present(1.0), run_time=1.0)
    ely = txt("electrolyte", cfg.FONT["small"], cfg.WATER_O).next_to(cell.static[0], DOWN, buff=.26)
    play_in(scene, t, 1, FadeIn(ely), run_time=0.6)

    # --- 1. the cathode: electrons pushed in, reduction ------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(cell.flow.animate.set_value(1.0), run_time=1.2)
    cat = VGroup(txt("cathode (−)", cfg.FONT["body"], cfg.REDUCTION),
                 txt("gains e⁻:", cfg.FONT["small"], cfg.WHITE), txt("reduction", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.12)
    cat.move_to([5.95, 0.3, 0])
    scene.wait(1.6)
    play_in(scene, t, 2, FadeIn(cat, shift=DOWN * 0.1), run_time=0.7)

    # --- 2. the anode: electrons pulled out, oxidation -------------------------------------------------------------------------------
    beat(scene, t, 2)
    an = VGroup(txt("anode (+)", cfg.FONT["body"], cfg.OXIDATION),
                txt("loses e⁻:", cfg.FONT["small"], cfg.WHITE), txt("oxidation", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.12)
    an.move_to([-5.95, 0.3, 0])
    scene.wait(2.0)
    play_in(scene, t, 3, FadeIn(an, shift=DOWN * 0.1), run_time=0.7)

    # --- 3. ions drift; electrons in wires, ions in the liquid ------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ely), cell.drift.animate.set_value(1.0), run_time=1.0)
    arrows = VGroup(Arrow(cell.liquid_point(0.35, 0.86), cell.liquid_point(0.65, 0.86), buff=0, color=cfg.CATION,
                          stroke_width=6, max_tip_length_to_length_ratio=0.25),
                    Arrow(cell.liquid_point(0.65, 0.1), cell.liquid_point(0.35, 0.1), buff=0, color=cfg.ANION,
                          stroke_width=6, max_tip_length_to_length_ratio=0.25))
    scene.play(GrowArrow(arrows[0]), GrowArrow(arrows[1]), run_time=0.8)
    scene.wait(1.6)
    chips = VGroup(chip("electrons: in the wires", cfg.ELECTRON, cfg.FONT["small"]),
                   chip("ions: in the liquid", cfg.CATION, cfg.FONT["small"])).arrange(RIGHT, buff=0.6)
    chips.move_to([0, -3.35, 0])
    scene.play(FadeIn(chips[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    play_in(scene, t, 4, FadeIn(chips[1], shift=UP * 0.1), run_time=0.6)

    # --- 4. predict: does an electron swim across? ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(arrows), FadeOut(chips), run_time=0.4)
    swim = ValueTracker(0.0)
    a_pt, c_pt = cell.anode_face(-0.2) + RIGHT * 0.3, cell.cathode_face(-0.2) + LEFT * 0.3
    lone = always_redraw(lambda: bead(c_pt + (a_pt - c_pt) * swim.get_value(), cfg.ELECTRON, 0.12, glow=1.0))
    q = txt("?", cfg.FONT["hero"], cfg.GOLD).move_to(cell.liquid_point(0.5, 0.55) + UP * 0.2)
    scene.add(lone)
    scene.play(swim.animate.set_value(0.42), FadeIn(q), run_time=1.6, rate_func=smooth)
    left = time_left(scene, t, 5)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [0, 3.3, 0], 3)

    # --- 5. no: charge is handed over at each surface ------------------------------------------------------------------------------
    beat(scene, t, 5)
    lone.clear_updaters()
    cross = cross_mark(0.4).move_to(lone.get_center())
    scene.play(FadeOut(q), FadeIn(cross, scale=1.3), run_time=0.5)
    scene.wait(0.8)
    scene.play(FadeOut(cross), FadeOut(lone), run_time=0.4)
    hand = txt("handed over at each surface", cfg.FONT["body"], cfg.GOLD).move_to([0, 3.3, 0])
    scene.play(FadeIn(hand, shift=DOWN * 0.1), run_time=0.6)
    for p in (cell.cathode_face(0.1), cell.anode_face(0.1)):
        scene.play(Flash(p, color=cfg.ELECTRON, line_length=0.35, num_lines=10, flash_radius=0.35), run_time=0.8)
    neutral = chip("the liquid stays neutral", cfg.WATER_O, cfg.FONT["small"]).move_to([0, -3.35, 0])
    play_in(scene, t, 6, FadeIn(neutral, shift=UP * 0.1), run_time=0.6)

    # --- 6. the trap: names fixed, signs flip ----------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.6)
    col_x = (0.9, 4.6)
    rows = VGroup(VGroup(txt("anode", cfg.FONT["section"], cfg.OXIDATION), txt("oxidation", cfg.FONT["small"], cfg.WHITE))
                  .arrange(DOWN, buff=0.12).move_to([-4.0, 0.5, 0]),
                  VGroup(txt("cathode", cfg.FONT["section"], cfg.REDUCTION), txt("reduction", cfg.FONT["small"], cfg.WHITE))
                  .arrange(DOWN, buff=0.12).move_to([-4.0, -1.5, 0]))
    heads = VGroup(txt("galvanic", cfg.FONT["body"], cfg.ELECTRON).move_to([col_x[0], 2.2, 0]),
                   txt("electrolytic", cfg.FONT["body"], cfg.GOLD).move_to([col_x[1], 2.2, 0]))
    grid = VGroup(Line([-6.0, 1.55, 0], [6.4, 1.55, 0]), Line([-6.0, -0.5, 0], [6.4, -0.5, 0]),
                  Line([-1.2, 2.7, 0], [-1.2, -2.5, 0]), Line([2.75, 2.7, 0], [2.75, -2.5, 0]))
    grid.set_stroke(cfg.MUTED, width=2.5, opacity=0.6)
    scene.play(FadeIn(grid), FadeIn(rows), FadeIn(heads), run_time=0.9)
    P = em.POLARITY
    marks = {}
    for j, kind in enumerate(("galvanic", "electrolytic")):
        for i, electrode in enumerate(("anode", "cathode")):
            sign = "+" if P[kind][electrode] == "+" else "-"
            marks[(kind, electrode)] = charge_mark(sign, 70).move_to([col_x[j], 0.5 - 2.0 * i, 0])
    scene.play(*[FadeIn(marks[("galvanic", e)], scale=0.8) for e in ("anode", "cathode")], run_time=0.7)
    scene.wait(2.4)
    ghosts = [marks[("galvanic", e)].copy() for e in ("anode", "cathode")]
    scene.play(*[g.animate.move_to(marks[("electrolytic", e)]) for g, e in zip(ghosts, ("anode", "cathode"))],
               run_time=1.0)
    scene.play(*[Transform(g, marks[("electrolytic", e)]) for g, e in zip(ghosts, ("anode", "cathode"))],
               run_time=0.8)
    flip = txt("signs flip", cfg.FONT["small"], cfg.GOLD).move_to([col_x[1], -2.95, 0])
    keep = txt("names stay", cfg.FONT["small"], cfg.WHITE).move_to([-4.0, -2.95, 0])
    scene.play(FadeIn(flip), FadeIn(keep), run_time=0.6)
    scene.wait(1.6)
    rule = chip("oxidation at the anode, reduction at the cathode: always", cfg.GREEN, cfg.FONT["small"])
    rule.move_to([0, 3.3, 0])
    fit_width(rule, 13.6)
    scene.play(FadeIn(rule, shift=DOWN * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(rows[0][0], color=cfg.OXIDATION, scale_factor=1.08),
                                     Indicate(rows[1][0], color=cfg.REDUCTION, scale_factor=1.08)])
