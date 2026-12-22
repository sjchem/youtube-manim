"""Scene 10 — Conductivity per mole.

One window of jiggling ion pairs (``IonWindow``), "a stronger solution has
more ions". Then two windows side by side, the second with twice the pairs
(``cm.PER_MOLE``: c and 2c) and a blue κ bar under each: the second bar is
twice as tall ("if every ion works just as hard"). Name: Λm = κ / c, molar
conductivity, "conductivity per mole of electrolyte"; amber Λm bars replace the
κ bars — the same height for both.

Units: a projected 3D litre cube (``litre_stage``) with "10 cm" on its edges
and "1 L"; the 1 cm grid appears on three faces and one amber cubic centimetre
lifts out of the corner: "1 L = 1000 cm³" (``cm.CUBE``). Name:
Λm = 1000 κ / c, in S cm² mol⁻¹. The trap, worked on 0.010 M KCl
(``cm.KCL_WEAK``): 1000 × 0.001408 / 0.010 = 140.8 ✓ versus 0.001408 / 0.010 =
0.1408 ✗ "a thousand times off".
"""

from manim_scenes.lesson_flow import *


class Scene10PerMole(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "Conductivity per mole")
    P = cm.PER_MOLE
    base_pairs = 4

    # --- 0. more ions, more conductivity -------------------------------------------------------------------------------------
    one = IonWindow(lambda: base_pairs * P.c[0], at=[0, 0.5, 0], side=3.0, seed=4)
    scene.play(FadeIn(one), run_time=0.8)
    more = txt("more ions → conducts better", cfg.FONT["body"], cfg.WHITE).move_to([0, -1.75, 0])
    scene.play(FadeIn(more), run_time=0.6)
    play_in(scene, t, 1, one.animate.move_to([-4.4, 1.0, 0]), FadeOut(more), run_time=1.0)

    # --- 1. twice the ions: twice the κ (if every ion works as hard) ------------------------------------------------------------
    beat(scene, t, 1)
    two = IonWindow(lambda: base_pairs * P.c[1], at=[4.4, 1.0, 0], side=3.0, seed=4)
    names = VGroup(eq("c", cfg.FONT["section"], cfg.WHITE).next_to(one, UP, buff=0.2),
                   eq("2c", cfg.FONT["section"], cfg.WHITE).next_to(two, UP, buff=0.2))
    scene.play(FadeIn(two), FadeIn(names), run_time=0.9)
    kap = P.kappa()
    top = max(kap)
    bars = VGroup(*[Rectangle(width=1.1, height=2.0 * k / top, stroke_width=0, fill_color=cfg.CONDUCT,
                              fill_opacity=0.9) for k in kap])
    # bars grow upward from a baseline below the windows
    base_y = -3.0
    for b, w in zip(bars, (one, two)):
        b.move_to([w.get_x(), base_y, 0], aligned_edge=DOWN)
    k_names = VGroup(*[eq(r"\kappa", cfg.FONT["body"], cfg.CONDUCT).next_to(b, LEFT, buff=0.25) for b in bars])
    scene.play(*[GrowFromEdge(b, DOWN) for b in bars], FadeIn(k_names), run_time=1.0)
    double = txt("× 2", cfg.FONT["section"], cfg.GOLD).next_to(bars[1], RIGHT, buff=0.3)
    play_in(scene, t, 2, FadeIn(double), run_time=0.6)

    # --- 2. divide by the concentration: Λm = κ / c ---------------------------------------------------------------------------------
    beat(scene, t, 2)
    name = eq_chip(r"\Lambda_m = \frac{\kappa}{c}", cfg.MOLAR, cfg.FONT["title"]).move_to([0, 1.0, 0])
    scene.play(FadeIn(name, scale=1.05), run_time=0.9)
    called = txt("molar conductivity", cfg.FONT["body"], cfg.MOLAR).next_to(name, DOWN, buff=0.3)
    play_in(scene, t, 3, FadeIn(called), run_time=0.6)

    # --- 3. per mole: the same for both ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    mol = P.molar()
    mbars = VGroup(*[Rectangle(width=1.1, height=2.0 * m / top, stroke_width=0, fill_color=cfg.MOLAR, fill_opacity=0.9)
                     .move_to([w.get_x(), base_y, 0], aligned_edge=DOWN) for m, w in zip(mol, (one, two))])
    m_names = VGroup(*[eq(r"\Lambda_m", cfg.FONT["body"], cfg.MOLAR).next_to(b, LEFT, buff=0.25) for b in mbars])
    scene.play(FadeOut(double), ReplacementTransform(bars, mbars), ReplacementTransform(k_names, m_names), run_time=1.2)
    same = txt("per mole: the same", cfg.FONT["body"], cfg.MOLAR).move_to([0, -1.6, 0])
    play_in(scene, t, 4, FadeIn(same), run_time=0.6)

    # --- 4. units: S/cm and mol/L; a litre is a cube ----------------------------------------------------------------------------------
    beat(scene, t, 4)
    for w in (one, two):
        w.clear_updaters()
    clear(scene, run_time=0.5)
    units = VGroup(VGroup(eq(r"\kappa", cfg.FONT["section"], cfg.CONDUCT), txt("in  S/cm", cfg.FONT["body"], cfg.WHITE))
                   .arrange(RIGHT, buff=0.25),
                   VGroup(eq("c", cfg.FONT["section"], cfg.WHITE), txt("in  mol/L", cfg.FONT["body"], cfg.WHITE))
                   .arrange(RIGHT, buff=0.25)).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([3.6, 1.6, 0])
    scene.play(FadeIn(units[0]), run_time=0.6)
    scene.play(FadeIn(units[1]), run_time=0.6)
    stage, ns = litre_stage(at=[-3.2, -0.1, 0], zoom=1.15)
    h = ns.h
    edge = ns.label(txt(f"{cm.CUBE.side_cm} cm", cfg.FONT["small"], cfg.WHITE), np.array([0, -h, h]), DOWN * 0.4)
    edge2 = ns.label(txt(f"{cm.CUBE.side_cm} cm", cfg.FONT["small"], cfg.WHITE), np.array([h, -h, 0]), RIGHT * 0.9)
    litre = ns.label(txt("1 L", cfg.FONT["section"], cfg.MOLAR), np.array([0, h, 0]), UP * 0.9)
    show(scene, stage, 0.9)
    scene.play(stage.fade(edge, 1.0), stage.fade(edge2, 1.0), stage.fade(litre, 1.0), run_time=0.7)
    play_in(scene, t, 5, *stage.turn(yaw=0.75), run_time=2.0)

    # --- 5. a thousand cubic centimetres: Λm = 1000 κ / c -------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(*stage_fade(stage, ns.grid, 1.0), run_time=1.2)
    scene.play(*stage_fade(stage, ns.small, 1.0), ns.pop.to(stage, 1.0), run_time=1.2)
    cm3 = ns.label(txt("1 cm³", cfg.FONT["small"], cfg.MOLAR), ns.small_centre, UP * 0.55 + RIGHT * 0.3)
    scene.play(stage.fade(cm3, 1.0), run_time=0.5)
    thousand = eq(rf"1\ \mathrm{{L}} = {cm.CUBE.cubes}\ \mathrm{{cm^3}}", cfg.FONT["section"], cfg.MOLAR)
    thousand.move_to([3.6, 0.1, 0])
    scene.play(FadeIn(thousand, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.5)
    rule = eq_chip(rf"\Lambda_m = \frac{{{cm.CUBE.factor}\,\kappa}}{{c}}", cfg.MOLAR, cfg.FONT["title"])
    rule.move_to([3.6, -1.7, 0])
    unit = txt("S cm² / mol", cfg.FONT["small"], cfg.MUTED).next_to(rule, DOWN, buff=0.2)
    scene.play(FadeIn(rule, scale=1.05), run_time=0.9)
    play_in(scene, t, 6, FadeIn(unit), run_time=0.5)

    # --- 6. the trap: forget the thousand ----------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, stage, 0.6, FadeOut(VGroup(units, thousand, rule, unit)))
    K = cm.KCL_WEAK
    head = VGroup(txt("0.010 M KCl:", cfg.FONT["body"], cfg.WHITE),
                  eq(rf"\kappa = {K.kappa:.6f}\ \mathrm{{S/cm}}", cfg.FONT["section"], cfg.CONDUCT)).arrange(RIGHT,
                                                                                                      buff=0.35)
    head.move_to([0, 2.3, 0])
    right = eq(rf"\Lambda_m = \frac{{{cm.CUBE.factor} \times {K.kappa:.6f}}}{{{K.c:.3f}}} = {K.molar:.1f}",
               cfg.FONT["section"], cfg.MOLAR).move_to([-0.4, 0.6, 0])
    wrong = eq(rf"\Lambda_m = \frac{{{K.kappa:.6f}}}{{{K.c:.3f}}} = {K.kappa / K.c:.4f}", cfg.FONT["section"], cfg.RESIST)
    wrong.move_to([-0.4, -1.4, 0])
    tick = check_mark(0.3).next_to(right, RIGHT, buff=0.4)
    cross = cross_mark(0.3).next_to(wrong, RIGHT, buff=0.4)
    scene.play(FadeIn(head), run_time=0.6)
    scene.play(FadeIn(right, shift=UP * 0.1), FadeIn(tick), run_time=0.8)
    scene.wait(1.0)
    scene.play(FadeIn(wrong, shift=UP * 0.1), FadeIn(cross), run_time=0.8)
    off = txt("forget the 1000: a thousand times off", cfg.FONT["body"], cfg.RESIST).move_to([0, -2.85, 0])
    scene.play(FadeIn(off), run_time=0.6)
    finish(scene, t, fill=lambda left_s: [Indicate(right, color=cfg.GOLD, scale_factor=1.04)])
