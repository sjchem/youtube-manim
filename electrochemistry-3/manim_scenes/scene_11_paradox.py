"""Scene 11 — The dilution paradox.

A shallow projected ``DilutionTank`` of 0.10 M KCl (30 drawn ion pairs, ``cm.PARADOX``) with a
gold dashed "probe window"; "+ water: ten times the volume". The tank widens
tenfold while the window stays put, and a live count "ions in the window"
falls 60 → 6: "a tenth as many".

Predict: κ? Λm? (3-2-1.) Two panels: blue κ bars, 0.10 M 12.85 mS/cm vs
0.010 M 1.408 mS/cm ("−89 %"); amber Λm bars, 128.5 vs 140.8 S cm² mol⁻¹
with the working line underneath (Λm = 1000 κ / c, one line per solution) and
"+9.6 %".

Why: a crowded tank with each ion wrapped in a faint cloud of opposite charge
(the ion atmosphere) "tugging back"; the tank spreads out and the clouds thin.
Resolution: "fewer ions per cm³ → κ falls" and "freer ions → Λm rises": "two
different questions, two different answers".
"""

from manim_scenes.lesson_flow import *


class Scene11Paradox(Scene):
    def construct(self) -> None:
        play_scene(self)


def bar_pair(values, labels, color: str, top: float, at, height: float = 2.8, unit: str = "") -> VGroup:
    """Two bars from a common baseline with the value above each and the concentration below."""
    c = np.asarray(at, dtype=float)
    group = VGroup()
    base = Line(c + LEFT * 2.2, c + RIGHT * 2.2, stroke_color=cfg.MUTED, stroke_width=3)
    group.add(base)
    bars, vals, names = VGroup(), VGroup(), VGroup()
    for k, (v, name, text) in enumerate(zip(values, labels, unit)):
        x = c[0] + (-1.15 if k == 0 else 1.15)
        bar = Rectangle(width=1.05, height=max(height * v / top, 0.05), stroke_width=0, fill_color=color,
                        fill_opacity=0.9).move_to([x, c[1], 0], aligned_edge=DOWN)
        bars.add(bar)
        vals.add(eq(text, cfg.FONT["body"], color).next_to(bar, UP, buff=0.15))
        names.add(txt(name, cfg.FONT["small"], cfg.WHITE).next_to([x, c[1], 0], DOWN, buff=0.2))
    group.add(bars, vals, names)
    group.bars, group.vals, group.names, group.base = bars, vals, names, base
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "The dilution paradox")
    P = cm.PARADOX
    a, b = P.a, P.b

    # --- 0. a probe window in 0.10 M KCl -------------------------------------------------------------------------------------
    spread = ValueTracker(0.0)
    tank = DilutionTank(spread.get_value, at=[0, -0.15, 0], win=2.4)
    conc = chem(f"{a.c:.2f}\\ M\\ KCl", cfg.FONT["section"], cfg.WHITE).move_to([0, 2.4, 0])
    win_tag = txt("probe window", cfg.FONT["small"], cfg.GOLD).next_to(tank.window, DOWN, buff=0.3)
    scene.play(FadeIn(tank), FadeIn(conc), run_time=0.9)
    scene.play(FadeIn(win_tag), run_time=0.5)
    water = txt(f"+ water: {P.dilution:.0f} × the volume", cfg.FONT["body"], cfg.WATER_O).move_to([0, -2.9, 0])
    play_in(scene, t, 1, FadeIn(water, shift=UP * 0.1), run_time=0.7)

    # --- 1. spread out: a tenth as many ions in the window ------------------------------------------------------------------------
    beat(scene, t, 1)
    count = always_redraw(lambda: VGroup(txt("ions in the window:", cfg.FONT["body"], cfg.GOLD),
                                         txt(str(tank.inside_count(spread.get_value())), cfg.FONT["section"], cfg.GOLD))
                          .arrange(RIGHT, buff=0.3).move_to([0, 3.05, 0]))
    conc2 = chem(f"{b.c:.3f}\\ M\\ KCl", cfg.FONT["section"], cfg.WHITE).move_to([-2.8, -3.1, 0])
    scene.play(FadeOut(conc), FadeOut(win_tag), run_time=0.4)
    scene.play(FadeIn(count), run_time=0.4)
    scene.play(spread.animate.set_value(1.0), FadeOut(water), run_time=5.5, rate_func=smooth)
    scene.play(FadeIn(conc2), run_time=0.6)
    tenth = txt("a tenth as many", cfg.FONT["body"], cfg.GOLD).move_to([2.8, -3.1, 0])
    play_in(scene, t, 2, FadeIn(tenth), run_time=0.6)

    # --- 2. predict ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    count.clear_updaters()
    tank.clear_updaters()
    clear(scene, run_time=0.5)
    ask = VGroup(eq(r"\kappa\ ?", cfg.FONT["hero"], cfg.CONDUCT), eq(r"\Lambda_m\ ?", cfg.FONT["hero"], cfg.MOLAR))
    ask.arrange(RIGHT, buff=2.5).move_to([0, 0.6, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.7)
    left = time_left(scene, t, 3)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [0, -1.9, 0], 3)

    # --- 3. κ falls ≈ 89 % -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), run_time=0.4)
    heads = VGroup(eq(r"\kappa", cfg.FONT["title"], cfg.CONDUCT).move_to([-3.6, 2.7, 0]),
                   eq(r"\Lambda_m", cfg.FONT["title"], cfg.MOLAR).move_to([3.6, 2.7, 0]))
    names = (f"{a.c:.2f} M", f"{b.c:.3f} M")
    kp = bar_pair((a.kappa_ms, b.kappa_ms), names, cfg.CONDUCT, a.kappa_ms, [-3.6, -1.65, 0],
                  unit=(f"{a.kappa_ms:.2f}", f"{b.kappa_ms:.3f}"))
    k_unit = txt("mS/cm", cfg.FONT["small"], cfg.MUTED).next_to(heads[0], RIGHT, buff=0.3)
    scene.play(FadeIn(heads[0]), FadeIn(k_unit), FadeIn(kp.base), FadeIn(kp.names), run_time=0.6)
    scene.play(GrowFromEdge(kp.bars[0], DOWN), FadeIn(kp.vals[0]), run_time=0.9)
    scene.wait(1.6)
    scene.play(GrowFromEdge(kp.bars[1], DOWN), FadeIn(kp.vals[1]), run_time=0.9)
    drop = chip(f"−{P.kappa_drop * 100:.0f} %", cfg.CONDUCT, cfg.FONT["section"]).move_to([-2.45, 0.3, 0])
    play_in(scene, t, 4, FadeIn(drop, shift=DOWN * 0.1), run_time=0.7)

    # --- 4. Λm = 1000 κ / c: 128.5 → 140.8 ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    mp = bar_pair((a.molar, b.molar), names, cfg.MOLAR, b.molar, [3.6, -1.65, 0],
                  unit=(f"{a.molar:.1f}", f"{b.molar:.1f}"))
    m_unit = txt("S cm²/mol", cfg.FONT["small"], cfg.MUTED).next_to(heads[1], RIGHT, buff=0.3)
    scene.play(FadeIn(heads[1]), FadeIn(m_unit), FadeIn(mp.base), FadeIn(mp.names), run_time=0.6)

    def work(s: cm.KClSolution) -> MathTex:
        return eq(rf"\Lambda_m = {cm.CUBE.factor}\times{s.kappa:g}\,/\,{s.c:.{2 if s.c >= 0.1 else 3}f} = {s.molar:.1f}",
                  cfg.FONT["body"], cfg.MOLAR).move_to([0, -2.95, 0])

    w1 = work(a)
    scene.play(FadeIn(w1, shift=UP * 0.1), run_time=0.7)
    scene.play(GrowFromEdge(mp.bars[0], DOWN), FadeIn(mp.vals[0]), run_time=0.9)
    scene.wait(3.2)
    w2 = work(b)
    scene.play(FadeOut(w1), run_time=0.3)
    scene.play(FadeIn(w2, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 5, GrowFromEdge(mp.bars[1], DOWN), FadeIn(mp.vals[1]), run_time=0.9)

    # --- 5. +9.6 % per mole -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    rise = chip(f"+{P.molar_rise * 100:.1f} %", cfg.MOLAR, cfg.FONT["body"]).move_to([3.6, -2.97, 0])
    scene.play(FadeOut(w2), run_time=.3)
    scene.play(FadeIn(rise, shift=UP * .10), run_time=.4)
    play_in(scene, t, 6, Indicate(rise, color=cfg.GOLD, scale_factor=1.08), run_time=0.9)

    # --- 6. why: the ion atmosphere ---------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    s2 = ValueTracker(0.0)
    atm = ValueTracker(0.0)
    crowd = DilutionTank(s2.get_value, at=[0, 0.1, 0], win=2.4, atmosphere=atm.get_value)
    crowd.window.set_opacity(0)
    scene.play(FadeIn(crowd), run_time=0.7)
    scene.play(atm.animate.set_value(1.0), run_time=1.2)
    cloud = lines("each ion: a cloud of", "opposite charge, tugging back", color=cfg.WHITE, size=cfg.FONT["body"])
    cloud.move_to([0, -2.75, 0])
    scene.play(FadeIn(cloud), run_time=0.6)
    scene.wait(2.6)
    scene.play(FadeOut(cloud), run_time=0.4)
    scene.play(s2.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
    freer = txt("spread out: the drag weakens", cfg.FONT["body"], cfg.MOLAR).move_to([0, -2.75, 0])
    schem = note("schematic: the ion atmosphere", cfg.MUTED, cfg.FONT["small"]).move_to([0, 3.35, 0])
    play_in(scene, t, 7, FadeIn(freer), FadeIn(schem), run_time=0.7)

    # --- 7. two questions, two answers ---------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    crowd.clear_updaters()
    clear(scene, run_time=0.5)
    left_c = VGroup(txt("fewer ions in every cm³", cfg.FONT["body"], cfg.WHITE),
                    VGroup(eq(r"\kappa", cfg.FONT["title"], cfg.CONDUCT), txt("falls", cfg.FONT["section"], cfg.CONDUCT))
                    .arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.45).move_to([-3.6, 0.6, 0])
    right_c = VGroup(txt("each ion moves more freely", cfg.FONT["body"], cfg.WHITE),
                     VGroup(eq(r"\Lambda_m", cfg.FONT["title"], cfg.MOLAR), txt("rises", cfg.FONT["section"], cfg.MOLAR))
                     .arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.45).move_to([3.6, 0.6, 0])
    scene.play(FadeIn(left_c, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.2)
    scene.play(FadeIn(right_c, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.2)
    answer = chip("two different questions, two different answers", cfg.GOLD, cfg.FONT["body"]).move_to([0, -2.2, 0])
    scene.play(FadeIn(answer, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left_s: [Indicate(answer, color=cfg.WHITE, scale_factor=1.04)])
