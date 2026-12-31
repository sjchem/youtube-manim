"""Scene 14 — Kohlrausch's law.

Two ions drift far apart, each with its own speed arrow: "at infinite
dilution, each ion moves on its own". Name: Kohlrausch's law of independent
migration — Λm° = ν₊λ°₊ + ν₋λ°₋, "each ion adds its own fixed share".

Ion tiles whose widths are λ° (``ion_tile``, ``cm.LAMBDA0``) build rows:
NaCl = [Na⁺][Cl⁻]; CaCl₂ = [Ca²⁺][Cl⁻][Cl⁻]; HCl = [H⁺][Cl⁻], where the H⁺
tile dwarfs the rest ("the proton relay again").

The trick for acetic acid (``cm.ACETIC.rows``): three rows — + HCl, + CH₃COONa,
− NaCl. The NaCl row's Na⁺ tile slides onto CH₃COONa's Na⁺ and both vanish;
its Cl⁻ slides onto HCl's Cl⁻ and both vanish. What is left, [H⁺][CH₃COO⁻],
slides together: "= CH₃COOH". Numbers: Λm°(CH₃COOH) = 426.2 + 91.0 − 126.5
= 390.7 S cm² mol⁻¹ (boxed); "a number we couldn't measure, built from three we
can".
"""

from manim_scenes.lesson_flow import *


class Scene14Kohlrausch(Scene):
    def construct(self) -> None:
        play_scene(self)


ROW_X = -3.2           # left edge of the tiles
NAME_X = -4.95         # centre of the row names


def tile_row(name_tex: str, ions, y: float, sign: str | None = None) -> VGroup:
    tiles = VGroup(*[ion_tile(i) for i in ions])
    x = ROW_X
    for tile in tiles:
        tile.shift(np.array([x, y, 0]) - tile.box.get_left())
        x = tile.box.get_right()[0] + 0.06
    size = cfg.FONT["small"] if len(name_tex) > 7 else cfg.FONT["body"]
    label = chem(name_tex, size, cfg.WHITE).move_to([ROW_X - 0.3, y, 0], aligned_edge=RIGHT)
    row = VGroup(label, tiles)
    if sign:
        mark = eq(sign, cfg.FONT["section"], cfg.GOLD if sign == "+" else cfg.RESIST).move_to([-6.75, y, 0])
        row.add(mark)
        row.mark = mark
    row.label, row.tiles = label, tiles
    return row


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Kohlrausch's law")
    A = cm.ACETIC

    # --- 0. ions that ignore each other: independent migration ------------------------------------------------------------------
    clock = ValueTracker(0.0)
    cat = ion_badge(1, 0.32)
    an = ion_badge(-1, 0.36)
    cat.add_updater(lambda m: m.move_to([-0.6 - 1.3 * clock.get_value(), 1.6, 0]))
    an.add_updater(lambda m: m.move_to([0.6 + 1.0 * clock.get_value(), 1.6, 0]))
    scene.add(cat, an)
    scene.play(FadeIn(cat), FadeIn(an), run_time=0.6)
    scene.play(clock.animate.set_value(3.0), run_time=3.0)
    alone = txt("far apart: each ion moves on its own", cfg.FONT["body"], cfg.WHITE).move_to([0, 0.4, 0])
    scene.play(FadeIn(alone), run_time=0.6)
    law = eq_chip(r"\Lambda_m^\circ = \nu_{+}\lambda^\circ_{+} + \nu_{-}\lambda^\circ_{-}", cfg.MOLAR,
                  cfg.FONT["section"]).move_to([0, -1.1, 0])
    name = txt("Kohlrausch's law of independent migration", cfg.FONT["body"], cfg.GOLD).move_to([0, -2.35, 0])
    scene.play(FadeIn(law, shift=UP * 0.1), run_time=0.8)
    scene.play(FadeIn(name), run_time=0.6)
    share = note("each ion adds its own fixed share, λ°", cfg.MUTED, cfg.FONT["small"]).move_to([0, -3.05, 0])
    play_in(scene, t, 1, FadeIn(share), run_time=0.6)

    # --- 1. NaCl: one Na⁺ share + one Cl⁻ share ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    for m in (cat, an):
        m.clear_updaters()
    clear(scene, run_time=0.5)
    widths = note("tile width = the ion's share", cfg.MUTED, cfg.FONT["small"]).move_to([0, 3.3, 0])
    nacl = tile_row("NaCl", ("Na", "Cl"), 1.9)
    scene.play(FadeIn(widths), FadeIn(nacl.label), run_time=0.5)
    play_in(scene, t, 2, LaggedStart(*[FadeIn(tl, shift=RIGHT * 0.2) for tl in nacl.tiles], lag_ratio=0.4),
            run_time=1.2)

    # --- 2. CaCl₂: one Ca²⁺ + two Cl⁻ -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    cacl2 = tile_row("CaCl_2", ("Ca", "Cl", "Cl"), 0.4)
    scene.play(FadeIn(cacl2.label), run_time=0.4)
    scene.play(LaggedStart(*[FadeIn(tl, shift=RIGHT * 0.2) for tl in cacl2.tiles], lag_ratio=0.4), run_time=1.5)
    two = txt("two chloride shares", cfg.FONT["small"], cfg.CHLORIDE).next_to(cacl2.tiles[1:], DOWN, buff=0.2)
    play_in(scene, t, 3, FadeIn(two), run_time=0.5)

    # --- 3. HCl: the proton's share dwarfs the others -------------------------------------------------------------------------------
    beat(scene, t, 3)
    hcl = tile_row("HCl", ("H", "Cl"), -1.3)
    scene.play(FadeIn(hcl.label), FadeIn(hcl.tiles[0], shift=RIGHT * 0.3), run_time=1.0)
    scene.play(FadeIn(hcl.tiles[1], shift=RIGHT * 0.2), run_time=0.5)
    relay = txt("the proton relay again", cfg.FONT["body"], cfg.PROTON).move_to([0, -2.6, 0])
    play_in(scene, t, 4, FadeIn(relay), Indicate(hcl.tiles[0], color=cfg.GOLD, scale_factor=1.03), run_time=0.8)

    # --- 4. the trick: + HCl + CH₃COONa − NaCl -----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    signs = {1: "+", -1: "-"}
    rows = VGroup()
    for (formula, sign, ions, _), y in zip(A.rows, (2.0, 0.6, -0.8)):
        tex = {"HCl": "HCl", "NaAc": "CH_3COONa", "NaCl": "NaCl"}[formula]
        rows.add(tile_row(tex, ions, y, signs[sign]))
    for r in rows:
        scene.play(FadeIn(r.mark), FadeIn(r.label), FadeIn(r.tiles, shift=RIGHT * 0.15), run_time=0.8)
        scene.wait(0.9)

    # --- 5. Na⁺ cancels, Cl⁻ cancels: H⁺ + CH₃COO⁻ is left ----------------------------------------------------------------------------------
    beat(scene, t, 5)
    hcl_r, naac_r, nacl_r = rows
    na_minus, cl_minus = nacl_r.tiles
    na_plus = naac_r.tiles[0]
    cl_plus = hcl_r.tiles[1]
    scene.play(na_minus.box.animate.move_to(na_plus.box), FadeOut(na_minus.name), run_time=1.0)
    scene.play(FadeOut(na_minus, scale=0.6), FadeOut(na_plus, scale=0.6), run_time=0.7)
    scene.play(cl_minus.box.animate.move_to(cl_plus.box), FadeOut(cl_minus.name), run_time=1.0)
    scene.play(FadeOut(cl_minus, scale=0.6), FadeOut(cl_plus, scale=0.6), run_time=0.7)
    scene.play(FadeOut(VGroup(hcl_r.label, hcl_r.mark, naac_r.label, naac_r.mark, nacl_r.label, nacl_r.mark)),
               run_time=0.4)
    target_y = -2.2
    h_tile, ac_tile = hcl_r.tiles[0], naac_r.tiles[1]
    x0 = -5.9
    scene.play(ac_tile.animate.shift(np.array([x0 + h_tile.box.width + 0.06, target_y, 0]) - ac_tile.box.get_left()),
               run_time=0.8)
    scene.play(h_tile.animate.shift(np.array([x0, target_y, 0]) - h_tile.box.get_left()), run_time=0.8)
    result = chem("= CH_3COOH", cfg.FONT["section"], cfg.ORANGE).next_to(VGroup(h_tile, ac_tile), RIGHT, buff=0.35)
    play_in(scene, t, 6, FadeIn(result, shift=LEFT * 0.1), run_time=0.6)

    # --- 6. the numbers: 426.2 + 91.0 − 126.5 = 390.7 -------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(VGroup(h_tile, ac_tile, result).animate.move_to([0, 2.2, 0]), run_time=0.8)
    sumline = eq(rf"\Lambda_m^\circ(\mathrm{{CH_3COOH}}) = {A.hcl:.1f} + {A.naac:.1f} - {A.nacl:.1f}",
                 cfg.FONT["section"], cfg.WHITE).move_to([0, 0.5, 0])
    scene.play(FadeIn(sumline, shift=UP * 0.1), run_time=0.9)
    scene.wait(2.5)
    answer = boxed(eq(rf"\approx {A.limiting:.1f}\ \mathrm{{S\,cm^2\,mol^{{-1}}}}", cfg.FONT["title"], cfg.ORANGE))
    answer.move_to([0, -1.3, 0])
    scene.play(FadeIn(answer, scale=1.05), run_time=0.9)
    play_in(scene, t, 7, Indicate(answer, color=cfg.GOLD, scale_factor=1.04), run_time=0.9)

    # --- 7. built from three we can measure ------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    built = txt("a number we couldn't measure, built from three we can", cfg.FONT["body"], cfg.GOLD)
    built.move_to([0, -3.0, 0])
    scene.play(FadeIn(built), run_time=0.7)
    finish(scene, t, fill=lambda left_s: [Indicate(VGroup(h_tile, ac_tile), color=cfg.GOLD, scale_factor=1.03)])
