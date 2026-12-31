"""Scene 09 — Why concentration matters.

"standard: every solution at an effective concentration of 1" over two beakers
labelled 1 mol/L, then "real batteries don't stay standard". The 3D Daniell cell
(``cell_stage``, a banded resistor on the wire, "schematic ion counts"): prediction "as it
runs, does its voltage go up or down?" with a countdown. The cell runs: gold
electrons circulate, zinc ions appear on the left and copper ions plate out on
the right, while two live readouts follow the model ``pm.COMPOSITION``:
[Zn²⁺] 1.0 → 1.9 mol/L and [Cu²⁺] 1.0 → 0.1 mol/L. The name: Q = [Zn²⁺]/[Cu²⁺],
"products over reactants" (periwinkle). Two notes: "pure solids (Zn, Cu) count
as 1" and "[X] = c ÷ 1 mol/L, so Q is just a number". A second pass with live
bars: Q climbs 1 → 19 while E falls 1.100 → 1.062 V (``COMPOSITION.e``, the
Nernst equation the lesson derives next). Last: a rendered flashlight whose beam dims
("illustrative") and "voltage depends on what's in the solution".
"""

from manim_scenes.lesson_flow import *
from manim_scenes.opening_devices import device_plate


class Scene09Quotient(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "Why concentration matters")
    K = pm.COMPOSITION

    # --- 0. standard values: every solution at 1 ----------------------------------------------------------------------------
    std = txt("standard: every solution at an effective concentration of 1", cfg.FONT["body"], cfg.WHITE)
    fit_width(std, 13.2)
    std.move_to([0, 2.2, 0])
    beakers = VGroup(MiniBeaker([-2.0, -0.8, 0], cfg.ZINC_ION, lambda: 20, max_count=24, seed=3),
                     MiniBeaker([2.0, -0.8, 0], cfg.COPPER_ION, lambda: 20, max_count=24, seed=4))
    tags = VGroup(txt("1 mol/L", cfg.FONT["small"], cfg.WHITE).next_to(beakers[0], DOWN, buff=0.25),
                  txt("1 mol/L", cfg.FONT["small"], cfg.WHITE).next_to(beakers[1], DOWN, buff=0.25))
    scene.play(FadeIn(std), FadeIn(beakers), FadeIn(tags), run_time=1.0)
    scene.wait(2.0)
    real = txt("real batteries don't stay standard", cfg.FONT["body"], cfg.GOLD).move_to([0, -3.4, 0])
    play_in(scene, t, 1, FadeIn(real, shift=UP * 0.1), run_time=0.7)

    # --- 1. the Daniell cell: predict, up or down? --------------------------------------------------------------------------
    beat(scene, t, 1)
    for b in beakers:
        b.clear_updaters()
    scene.play(FadeOut(VGroup(std, beakers, tags, real)), run_time=0.5)
    cell, ns = cell_stage(at=[-1.9, -0.3, 0], zoom=1.0, yaw=0.16, pitch=0.24)
    ns.load.presence = 1.0
    show(scene, cell, 0.9)
    C = CELL
    sch = note("schematic ion counts").move_to([-1.9, -3.45, 0])
    ask = lines("as it runs, does", "its voltage go", "up or down?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([5.0, 1.1, 0])
    scene.play(FadeIn(ask), FadeIn(sch), run_time=0.6)
    countdown(scene, [5.0, -1.6, 0], 3)

    # --- 2. run it: zinc ions pile up, copper ions are used up ---------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), run_time=0.4)

    def conc_row(sym, charge, color, idx, y):
        head = ion_tex(sym, charge, color, cfg.FONT["body"])
        bracket = VGroup(eq("[", cfg.FONT["body"], color), head, eq("]", cfg.FONT["body"], color)).arrange(RIGHT, buff=0.05)
        bracket.move_to([3.4, y, 0])
        value = always_redraw(lambda: txt(f"{rd.fixed(K.conc(ns.progress())[idx], 1)} mol/L", cfg.FONT["body"], cfg.WHITE)
                              .next_to(bracket, RIGHT, buff=0.35))
        return VGroup(bracket, value)

    zn_row = conc_row("Zn", "2+", cfg.ZINC_ION, 0, 1.6)
    cu_row = conc_row("Cu", "2+", cfg.COPPER_ION, 1, 0.4)
    scene.play(FadeIn(zn_row), FadeIn(cu_row), run_time=0.6)
    scene.play(ns.current.to(cell, 0.8), run_time=0.6)
    scene.play(ns.progress.to(cell, 1.0, rate_func=linear), run_time=5.6)
    play_in(scene, t, 3, ns.current.to(cell, 0.0), run_time=0.6)

    # --- 3. the reaction quotient Q -------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    q_eq = eq([r"Q", "=", r"\frac{[\mathrm{Zn^{2+}}]}{[\mathrm{Cu^{2+}}]}"], cfg.FONT["section"])
    q_eq[0].set_color(cfg.QUOTIENT)
    q_eq.move_to([4.6, -1.5, 0])
    q_eq[2][0][:6].set_color(cfg.ZINC_ION)
    q_eq[2][0][7:].set_color(cfg.COPPER_ION)
    scene.play(Write(q_eq), run_time=1.4)
    pr = txt("products over reactants", cfg.FONT["small"], cfg.QUOTIENT).next_to(q_eq, DOWN, buff=0.35)
    play_in(scene, t, 4, FadeIn(pr), run_time=0.6)

    # --- 4. solids count as one; concentrations over 1 mol/L --------------------------------------------------------------------
    beat(scene, t, 4)
    for row in (zn_row, cu_row):
        row[1].clear_updaters()
    hide(scene, cell, 0.6, FadeOut(VGroup(zn_row, cu_row, sch, pr)))
    scene.play(q_eq.animate.move_to([0, 2.2, 0]), run_time=0.6)
    solid = VGroup(txt("pure solids", cfg.FONT["body"], cfg.WHITE),
                   VGroup(txt("Zn, Cu", cfg.FONT["body"], cfg.COPPER), eq(r"\to 1", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3))
    solid.arrange(DOWN, buff=0.25).move_to([-3.4, -0.6, 0])
    per = VGroup(eq(r"[X] = \frac{c}{1\ \mathrm{mol/L}}", cfg.FONT["body"], cfg.WHITE),
                 txt("Q is just a number", cfg.FONT["body"], cfg.QUOTIENT)).arrange(DOWN, buff=0.35).move_to([3.4, -0.6, 0])
    scene.play(FadeIn(solid, shift=UP * 0.1), run_time=0.8)
    scene.wait(2.4)
    scene.play(FadeIn(per[0], shift=UP * 0.1), run_time=0.8)
    scene.wait(1.2)
    play_in(scene, t, 5, FadeIn(per[1]), run_time=0.6)

    # --- 5. Q climbs, the voltage slowly falls ------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(solid), FadeOut(per), run_time=0.4)
    p = ValueTracker(0.0)
    q_bar = bar_meter(lambda: K.q(p.get_value()), K.q(1.0), at=[-2.6, -0.7, 0], height=3.6, width=0.9, color=cfg.QUOTIENT)
    q_read = always_redraw(lambda: eq(rf"Q = {rd.fixed(K.q(p.get_value()), 1)}", cfg.FONT["body"], cfg.QUOTIENT)
                           .next_to(q_bar.frame, RIGHT, buff=0.4))
    e_read = always_redraw(lambda: txt(f"E = {rd.fixed(K.e(p.get_value()), 3)} V", cfg.FONT["section"], cfg.VOLTAGE)
                           .move_to([3.6, -0.2, 0]))
    scene.play(FadeIn(q_bar), FadeIn(q_read), FadeIn(e_read), run_time=0.6)
    scene.play(p.animate.set_value(1.0), run_time=4.2, rate_func=smooth)
    losing = txt("losing its drive", cfg.FONT["small"], cfg.VOLTAGE).move_to([3.6, -1.3, 0])
    play_in(scene, t, 6, FadeIn(losing), run_time=0.6)

    # --- 6. a flashlight dims ------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    for m in (q_read, e_read):
        m.clear_updaters()
    q_bar.fill.clear_updaters()
    scene.play(FadeOut(VGroup(q_bar, q_read, e_read, losing, q_eq)), run_time=0.5)
    torch = device_plate("flashlight", [-0.2, 0.85, 0], 3.25)
    beam = device_plate("flashlight", [-0.2, 0.85, 0], 3.25, powered=True)
    illus = note("illustrative").move_to([0, -1.05, 0])
    scene.play(FadeIn(Group(torch, beam)), FadeIn(illus), run_time=0.6)
    scene.play(beam.animate.set_opacity(0.2), run_time=3.0)
    depends = txt("voltage depends on what's in the solution", cfg.FONT["body"], cfg.GOLD).move_to([0, -2.25, 0])
    scene.play(FadeIn(depends, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [beam.animate(rate_func=there_and_back).set_opacity(0.28),
                                        Indicate(depends, color=cfg.GOLD, scale_factor=1.03, rate_func=there_and_back)])
