"""Scene 12 — Sea level for chemistry. Mountains rise from a blue sea line
labelled "zero: sea level". The sea line becomes the zero of a 2D level
diagram: C(graphite), O₂ and H₂ sit on it — "Δ_f H° = 0, by choice" — and
diamond sits just above (+1.9 kJ/mol from ``FORMATION``; the gap enlarged
and labelled). "Zero is a reference, not empty: graphite still has internal
energy." The definition screen: one mole from its elements, all in standard
states, tables at 298.15 K. The formula screen:
ΔH° = Σ ν Δ_f H°(products) − Σ ν Δ_f H°(reactants), boxed. The methane stove
(``METHANE``): reactants CH₄ + 2O₂ at −74.8, products CO₂ + 2H₂O(l) at
−965.1; an orange arrow falls ΔH = −890.3 kJ/mol. Last: three arrows to
scale — the reaction (−890.3), reversed (+890.3, purple, up) and doubled
(−1780.6) — "sign follows direction, size follows amount".
"""

from manim_scenes.lesson_flow import *

F = pm.FORMATION
M = pm.METHANE


class Scene12Formation(Scene):
    def construct(self) -> None:
        play_scene(self)


def mountains() -> VGroup:
    peaks = [(-7.0, -1.2), (-5.4, 1.4), (-4.2, 0.2), (-2.6, 2.7), (-1.0, 0.6), (0.6, 1.9), (2.2, -0.2), (3.6, 1.2),
             (5.2, 0.1), (7.0, 1.6), (7.0, -1.2)]
    ridge = Polygon(*[[x, y, 0] for x, y in peaks], stroke_color="#7E95A8", stroke_width=4, fill_color="#2B4255",
                    fill_opacity=1)
    snow = VGroup(*[Polygon([x - 0.35, y - 0.45, 0], [x, y, 0], [x + 0.35, y - 0.45, 0], stroke_width=0, fill_color=cfg.WHITE,
                            fill_opacity=0.85) for x, y in ((-2.6, 2.7), (0.6, 1.9), (-5.4, 1.4))])
    sea = Rectangle(width=16, height=2.6, stroke_width=0, fill_color=cfg.WATER, fill_opacity=0.55).move_to([0, -2.5, 0])
    line = Line([-8, -1.2, 0], [8, -1.2, 0], stroke_color=cfg.CYAN, stroke_width=5)
    return VGroup(ridge, snow, sea, line)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "Sea level for chemistry")

    # --- 0. where is zero? --------------------------------------------------------------------------------------------------
    land = mountains()
    zero_tag = txt("zero: sea level", cfg.FONT["section"], cfg.CYAN).move_to([-3.8, -2.2, 0])
    scene.play(FadeIn(land, shift=UP * 0.2), run_time=1.2)
    scene.wait(1.4)
    play_in(scene, t, 1, FadeIn(zero_tag, shift=UP * 0.1), run_time=0.6)

    # --- 1. elements in their reference states sit at zero --------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(land[:3]), FadeOut(zero_tag), land[3].animate.put_start_and_end_on([-6.5, -0.8, 0], [1.4, -0.8, 0]),
               run_time=1.0)
    els = VGroup(*[chem(s, cfg.FONT["section"], cfg.WHITE) for s in ("C(graphite)", "O_2(g)", "H_2(g)")])
    els.arrange(RIGHT, buff=0.6).next_to(land[3], UP, buff=0.18)
    scene.play(LaggedStart(*[FadeIn(e, shift=DOWN * 0.15) for e in els], lag_ratio=0.3), run_time=1.2)
    zero = eq(r"\Delta_f H^\circ=0", cfg.FONT["title"], cfg.CYAN).move_to([4.6, 1.6, 0])
    by = txt("by choice", cfg.FONT["body"], cfg.GOLD).next_to(zero, DOWN, buff=0.3)
    scene.play(FadeIn(zero, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 2, FadeIn(by), run_time=0.5)

    # --- 2. diamond: a little higher --------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    up = 2.0     # the gap drawn enlarged; labelled on screen
    dia_line = Line([-6.5, -0.8 + up, 0], [-3.3, -0.8 + up, 0], stroke_color=cfg.ICE, stroke_width=6)
    graphite = els[0]
    scene.play(FadeOut(els[1:]), graphite.animate.move_to([-4.9, -0.8 + 0.42, 0]), run_time=0.7)
    dia = chem("C(diamond)", cfg.FONT["section"], cfg.ICE).next_to(dia_line, UP, buff=0.18)
    gap = Arrow([-2.9, -0.75, 0], [-2.9, dia_line.get_y() - 0.05, 0], buff=0, color=cfg.UPHILL, stroke_width=8,
                max_tip_length_to_length_ratio=0.25)
    gap_val = eq(rf"{rd.kj_tex(F['C(diamond)'])}", cfg.FONT["section"], cfg.UPHILL).next_to(gap, RIGHT, buff=0.2)
    enlarged = note("gap enlarged", cfg.MUTED, cfg.FONT["small"]).next_to(gap_val, UP, buff=0.3)
    scene.play(Create(dia_line), FadeIn(dia, shift=DOWN * 0.1), run_time=0.8)
    scene.play(GrowFromCenter(gap), FadeIn(gap_val), FadeIn(enlarged), run_time=0.8)
    scene.wait(2.0)
    scene.play(FadeOut(zero), FadeOut(by), run_time=0.35)
    ref = VGroup(txt("zero is a reference", cfg.FONT["body"], cfg.WHITE), txt("graphite still has", cfg.FONT["body"], cfg.MUTED),
                 txt("internal energy", cfg.FONT["body"], cfg.U_COLOR)).arrange(DOWN, buff=0.22).move_to([4.6, 1.2, 0])
    play_in(scene, t, 3, FadeIn(ref, shift=UP * 0.1), run_time=0.7)

    # --- 3. the definition ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    name = eq(r"\Delta_f H^\circ", cfg.FONT["hero"], cfg.ENTHALPY).move_to([0, 2.4, 0])
    scene.play(FadeIn(name, shift=DOWN * 0.1), run_time=0.6)
    rows = VGroup(txt("make one mole of a substance", cfg.FONT["section"], cfg.WHITE),
                  txt("from its elements", cfg.FONT["section"], cfg.WHITE),
                  txt("everything in its standard state", cfg.FONT["section"], cfg.GOLD)).arrange(DOWN, buff=0.3)
    rows.move_to([0, 0.3, 0])
    fit_width(rows, 12.4)
    for row in rows:
        scene.play(FadeIn(row, shift=UP * 0.1), run_time=0.6)
        scene.wait(1.6)
    table = chip(f"tables: {fx(pm.T_STD, 2)} K", cfg.CYAN, cfg.FONT["section"]).move_to([0, -2.3, 0])
    play_in(scene, t, 4, FadeIn(table, shift=UP * 0.1), run_time=0.6)

    # --- 4. final floor minus starting floor ----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    words_ = txt("final floor − starting floor", cfg.FONT["section"], cfg.WHITE).move_to([0, 2.0, 0])
    scene.play(FadeIn(words_, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.4)
    top = paint(eq([r"\Delta H^\circ", "=", r"\sum \nu\,\Delta_f H^\circ(\text{products})"], cfg.FONT["title"]),
                {0: cfg.ENTHALPY, 2: cfg.GREEN})
    low = paint(eq(["-", r"\sum \nu\,\Delta_f H^\circ(\text{reactants})"], cfg.FONT["title"]), {1: cfg.GOLD})
    low.next_to(top, DOWN, buff=0.35).align_to(top[2], LEFT).shift(LEFT * 0.55)
    law = boxed(VGroup(top, low), cfg.ENTHALPY)
    fit_width(law, 12.4)
    law.move_to([0, -0.1, 0])
    scene.play(FadeIn(law, scale=1.04), run_time=0.8)
    coeff = txt("ν: each coefficient", cfg.FONT["body"], cfg.MUTED).move_to([0, -2.6, 0])
    play_in(scene, t, 5, FadeIn(coeff, shift=UP * 0.1), run_time=0.6)

    # --- 5. methane on a stove ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    lv = Levels(y0=2.4, scale=5.0 / -M.end)
    zero_bar = lv.bar(0.0, -6.4, -1.0, cfg.CYAN)
    r_bar = lv.bar(M.start, -6.4, -1.0, cfg.GOLD)
    p_bar = lv.bar(M.end, -6.4, -1.0, cfg.GREEN)
    zero_lab = txt("elements: 0", cfg.FONT["small"], cfg.CYAN).next_to(zero_bar, UP, buff=0.12).align_to(zero_bar, LEFT)
    r_lab = chem("CH_4 + 2O_2", cfg.FONT["body"], cfg.GOLD).next_to(r_bar, DOWN, buff=0.15).align_to(r_bar, LEFT)
    p_lab = chem("CO_2 + 2H_2O(l)", cfg.FONT["body"], cfg.GREEN).next_to(p_bar, UP, buff=0.15).align_to(p_bar, LEFT)
    scene.play(Create(zero_bar), FadeIn(zero_lab), run_time=0.6)
    scene.play(Create(r_bar), FadeIn(r_lab), Create(p_bar), FadeIn(p_lab), run_time=1.0)
    fall = lv.arrow(M.start, M.end, -1.9, cfg.DOWNHILL)
    scene.play(fall.grow_in(run_time=1.4))
    dh = eq(rf"\Delta H={rd.kj_tex(M.dh)}\ \mathrm{{mol^{{-1}}}}", cfg.FONT["section"], cfg.DOWNHILL).move_to([3.6, -0.2, 0])
    fit_width(dh, 6.4)
    stove = chip("the gas in a kitchen stove", cfg.FLAME, cfg.FONT["body"]).move_to([3.6, 1.8, 0])
    scene.play(FadeIn(stove), run_time=0.5)
    play_in(scene, t, 6, FadeIn(dh, shift=UP * 0.1), run_time=0.7)

    # --- 6. reverse and double -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    fall.clear_updaters()
    clear(scene, run_time=0.5)
    s = 4.6 / -(2 * M.dh)
    top = 2.4
    cases = ((M.dh, "reaction", cfg.DOWNHILL, -5.2), (M.reversed().dh, "reversed", cfg.UPHILL, -1.0),
             (M.scaled(2).dh, "doubled", cfg.DOWNHILL, 3.0))
    arrows, labels = [], VGroup()
    for value, word, color, x in cases:
        a, b = (top, top + value * s) if value < 0 else (top - value * s, top)
        arrow = VecArrow(np.array([x, a, 0.0]), np.array([x, b, 0.0]), color, width=0.16, tip_len=0.4)
        arrows.append(arrow)
        lab = VGroup(txt(word, cfg.FONT["body"], cfg.WHITE), eq(rd.kj_tex(value), cfg.FONT["body"], color)).arrange(DOWN, buff=0.15)
        lab.move_to([x + 1.9, (a + b) / 2, 0])
        labels.add(lab)
    for arrow, lab in zip(arrows, labels):
        scene.play(arrow.grow_in(run_time=0.9), FadeIn(lab, shift=LEFT * 0.1))
        scene.wait(0.8)
    rule = txt("sign: direction · size: amount", cfg.FONT["body"], cfg.GOLD).move_to([0, -3.0, 0])
    scene.play(FadeIn(rule, shift=UP * 0.1), run_time=0.6)
    for a in arrows:
        a.clear_updaters()
    finish(scene, t, fill=lambda left: [Indicate(rule, color=cfg.WHITE, scale_factor=1.03)])
