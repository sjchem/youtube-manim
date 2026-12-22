"""Scene 15 — The mystery solved.

The 3D copper | copper cell from scene 01 returns (``cell_stage`` with
``pm.CONC_RUN``): the left beaker dilute (3 ions drawn, 0.001 M), the right
concentrated (25 ions, 0.10 M), a load in the wire and a voltmeter panel beside
it reading ``pm.CONC.e`` live. Chips "same metal · same couple → E° = 0 V";
prediction "which strip is the anode?" — countdown. Answer: the dilute side.
Labels "anode (−)" / "cathode (+)" over the beakers and two half-reactions on top:
Cu → Cu²⁺ + 2e⁻ (left) and Cu²⁺ + 2e⁻ → Cu (right). The current runs: ions
appear on the left and plate out on the right, and two live concentration rows
move toward the middle (``CONC.run_down``). Then the cell leaves for the worked
example, two short lines: E = (0.05916/2) log(0.10/0.001) and
= (0.05916/2) × 2 ≈ 0.059 V, boxed, beside a "scene 1: 0.059 V" callback. The cell
returns half-run and runs down to 14 | 14 ions while the meter falls to 0.000 V:
"same ions, two concentrations" → "equal → zero". Last: a nerve membrane at
37 °C — 28 K⁺ dots inside for 1 outside (``pm.NERVE.ratio``), "×28", and
E_K ≈ −89 mV boxed, under a heartbeat trace.
"""

from manim_scenes.lesson_flow import *


class Scene15Solved(Scene):
    def construct(self) -> None:
        play_scene(self)


def build_cell(progress: float = 0.0):
    cell, ns = cell_stage(at=[-2.05, -0.55, 0], zoom=1.0, yaw=0.16, pitch=0.24, run=pm.CONC_RUN, left="Cu", right="Cu")
    ns.meter.presence = 0.0
    ns.load.presence = 1.0
    ns.progress.value = progress
    ns.tint_l.value = 0.05 + 0.95 * progress / 2
    return cell, ns


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "The mystery solved")
    C, P, N = pm.CONC, pm.CONC_PIC, pm.NERVE
    panel_at = [5.15, 1.25, 0]

    def conc(ns, i: int) -> float:
        return C.run_down(ns.progress())[i]

    # --- 0. the copper cell returns: dilute | concentrated ---------------------------------------------------------------------
    cell, ns = build_cell()
    show(scene, cell, 1.0)
    value = lambda: C.e(*C.run_down(ns.progress()))          # noqa: E731
    meter = reading_panel(value, 3, at=panel_at, title="open-circuit E")
    lead = DashedLine(cell.screen_point(ns.centre) + RIGHT * 0.85, meter.box.get_left(), color=cfg.MUTED,
                      stroke_width=2, dash_length=0.1).set_opacity(0.6)
    sides = [ns.label(note("dilute", cfg.CYAN, cfg.FONT["small"]), np.array([-2.55, -2.45, 0.0]), DOWN * 0.50),
             ns.label(note("concentrated", cfg.COPPER_ION, cfg.FONT["small"]), np.array([2.55, -2.45, 0.0]), DOWN * 0.50)]
    scene.play(FadeIn(meter), Create(lead), *[cell.fade(s, 1.0) for s in sides], run_time=0.8)

    def row(i: int, color: str, name: str, y: float):
        return always_redraw(lambda: txt(f"{name} {rd.fixed(conc(ns, i), 3)} M", cfg.FONT["small"], color)
                             .move_to([5.15, y, 0]))

    rows = VGroup(row(0, cfg.CYAN, "left", -0.4), row(1, cfg.COPPER_ION, "right", -1.05))
    play_in(scene, t, 1, FadeIn(rows), run_time=0.6)

    # --- 1. same metal, same couple: E° = 0. Predict the anode -----------------------------------------------------------------
    beat(scene, t, 1)
    same = VGroup(chip("same metal", cfg.COPPER), chip("same couple", cfg.COPPER_ION),
                  eq_chip(r"E^\circ = 0\ \mathrm{V}", cfg.VOLTAGE)).arrange(RIGHT, buff=0.3).move_to([0, 3.4, 0])
    scene.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in same], lag_ratio=0.35), run_time=1.2)
    scene.wait(1.2)
    ask = lines("which strip is", "the anode?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([5.15, -2.35, 0])
    scene.play(FadeOut(rows), FadeIn(ask), run_time=0.5)
    countdown(scene, [5.15, -0.6, 0], 3)

    # --- 2. the dilute side dissolves (anode); the concentrated side plates (cathode) ------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), FadeOut(same), run_time=0.4)
    roles = [ns.label(txt("anode (−)", cfg.FONT["small"], cfg.OXIDATION), np.array([-3.85, 0.80, 0.0]), LEFT * 0.52),
             ns.label(txt("cathode (+)", cfg.FONT["small"], cfg.REDUCTION), np.array([3.85, 0.80, 0.0]), RIGHT * 0.52)]
    scene.play(*[cell.fade(r, 1.0) for r in roles], run_time=0.7)
    ox = chem("Cu -> Cu^{2+} + 2e^-", cfg.FONT["body"], cfg.OXIDATION).move_to([-4.3, 3.35, 0])
    red = chem("Cu^{2+} + 2e^- -> Cu", cfg.FONT["body"], cfg.REDUCTION).move_to([2.7, 3.35, 0])
    scene.play(FadeIn(ox, shift=DOWN * 0.1), run_time=0.6)
    scene.play(ns.current.to(cell, 0.8), run_time=0.6)
    scene.play(FadeIn(red, shift=DOWN * 0.1), ns.progress.to(cell, 0.2, rate_func=linear), run_time=2.2)
    play_in(scene, t, 3, FadeIn(rows), ns.progress.to(cell, 0.27, rate_func=linear), run_time=1.0)

    # --- 3. both move toward the middle ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    middle = txt("evening out", cfg.FONT["body"], cfg.GOLD).move_to([5.15, -2.1, 0])
    scene.play(FadeIn(middle), ns.progress.to(cell, 0.36, rate_func=linear), run_time=1.0)
    play_in(scene, t, 4, ns.progress.to(cell, 0.45, rate_func=linear), run_time=3.2)

    # --- 4. the Nernst equation with E° = 0 ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    rows.clear_updaters()
    for m in rows:
        m.clear_updaters()
    meter.number.clear_updaters()
    hide(scene, cell, 0.7, FadeOut(VGroup(meter, lead, rows, middle, ox, red)))
    s = rd.fixed(pm.NERNST_SHOWN, 5)
    line1 = eq([r"E", "=", rf"\frac{{{s}}}{{{C.n}}}", r"\log", rf"\frac{{{rd.fixed(C.concentrated, 2)}}}{{{rd.fixed(C.dilute, 3)}}}"],
               cfg.FONT["title"])
    paint(line1, {0: cfg.VOLTAGE, 4: cfg.QUOTIENT})
    line1.move_to([0, 1.0, 0])
    e0 = eq_chip(r"E^\circ = 0", cfg.VOLTAGE).move_to([0, 3.0, 0])
    scene.play(FadeIn(e0), run_time=0.5)
    scene.play(Write(line1[:3]), run_time=1.4)
    scene.wait(1.0)
    scene.play(Write(line1[3:]), run_time=1.4)
    tags = VGroup(note("concentrated", cfg.COPPER_ION, cfg.FONT["small"]).next_to(line1[4], RIGHT, buff=0.3).shift(UP * 0.45),
                  note("dilute", cfg.CYAN, cfg.FONT["small"]).next_to(line1[4], RIGHT, buff=0.3).shift(DOWN * 0.45))
    play_in(scene, t, 5, FadeIn(tags), run_time=0.6)

    # --- 5. log = 2 → E ≈ 0.059 V: what the meter showed at the start ------------------------------------------------------
    beat(scene, t, 5)
    log2 = round(math.log10(C.ratio))
    line2 = eq(["=", rf"\frac{{{s}}}{{{C.n}}}", r"\times", str(log2), r"\approx", rf"{rd.fixed(C.e_shown, 3)}\ \mathrm{{V}}"],
               cfg.FONT["title"])
    paint(line2, {3: cfg.QUOTIENT, 5: cfg.VOLTAGE})
    line2.next_to(line1, DOWN, buff=0.7)
    line2.shift(RIGHT * (line1[1].get_center()[0] - line2[0].get_center()[0]))
    scene.play(Write(line2[:4]), run_time=1.2)
    scene.wait(0.6)
    scene.play(Write(line2[4:]), run_time=0.8)
    box = boxed(line2[5], cfg.RESULT, buff=0.14)
    scene.play(Create(box.frame), run_time=0.6)
    back = chip(f"scene 1: {rd.fixed(C.e_shown, 3)} V", cfg.MUTED).next_to(box.frame, DOWN, buff=0.5)
    scene.play(FadeIn(back, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 6, Indicate(line2[5], color=cfg.VOLTAGE), run_time=0.8)

    # --- 6. same ions, two concentrations: run it down to zero ----------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(e0, line1, line2, box.frame, back, tags)), run_time=0.5)
    cell, ns = build_cell(0.45)
    show(scene, cell, 0.8)
    meter = reading_panel(lambda: C.e(*C.run_down(ns.progress())), 3, at=panel_at, title="open-circuit E")
    lead = DashedLine(cell.screen_point(ns.centre) + RIGHT * 0.85, meter.box.get_left(), color=cfg.MUTED,
                      stroke_width=2, dash_length=0.1).set_opacity(0.6)
    rows = VGroup(row(0, cfg.CYAN, "left", -0.4), row(1, cfg.COPPER_ION, "right", -1.05))
    head = txt("same ions · two concentrations", cfg.FONT["body"], cfg.GOLD).move_to([0, 3.4, 0])
    scene.play(FadeIn(meter), Create(lead), FadeIn(rows), FadeIn(head), run_time=0.6)
    scene.play(ns.current.to(cell, 0.8), run_time=0.5)
    scene.play(ns.progress.to(cell, 1.0, rate_func=linear), ns.tint_l.to(cell, 0.55), run_time=6.0)
    scene.play(ns.current.to(cell, 0.0), run_time=0.5)
    zero = lines("equal →", "zero volts", color=cfg.VOLTAGE, size=cfg.FONT["body"]).move_to([5.15, -2.35, 0])
    play_in(scene, t, 7, FadeIn(zero), Flash(meter.number.get_center(), color=cfg.VOLTAGE, flash_radius=1.1), run_time=0.8)

    # --- 7. nerves: potassium 28× inside → about −89 mV ---------------------------------------------------------------------
    beat(scene, t, 7)
    for m in rows:
        m.clear_updaters()
    meter.number.clear_updaters()
    hide(scene, cell, 0.6, FadeOut(VGroup(meter, lead, rows, head, zero)))
    inside = Rectangle(width=4.0, height=3.2, stroke_width=0, fill_color=cfg.PURPLE, fill_opacity=0.18).move_to([-4.38, -0.5, 0])
    outside = Rectangle(width=3.65, height=3.2, stroke_width=0, fill_color=cfg.CYAN, fill_opacity=0.10).move_to([-0.27, -0.5, 0])
    membrane = VGroup(Line([-2.29, 1.1, 0], [-2.29, -2.1, 0]), Line([-2.17, 1.1, 0], [-2.17, -2.1, 0])).set_stroke(cfg.GOLD, 6)
    rng = np.random.default_rng(37)
    n_in = int(round(N.ratio))

    def k_dots(n: int, box: Rectangle) -> VGroup:
        x0, x1 = box.get_left()[0] + 0.3, box.get_right()[0] - 0.3
        y0, y1 = box.get_bottom()[1] + 0.3, box.get_top()[1] - 0.3
        return VGroup(*[Dot([rng.uniform(x0, x1), rng.uniform(y0, y1), 0], radius=0.09, color=cfg.CATION) for _ in range(n)])

    d_in, d_out = k_dots(n_in, inside), k_dots(1, outside)
    names = VGroup(txt("inside the nerve cell", cfg.FONT["small"], cfg.PURPLE).next_to(inside, UP, buff=0.25),
                   txt("outside", cfg.FONT["small"], cfg.CYAN).next_to(outside, UP, buff=0.25))
    k_tag = ion_tex("K", "+", cfg.CATION, cfg.FONT["section"]).move_to([4.83, 1.40, 0])
    body_t = note(f"{N.celsius} °C · schematic").move_to([-2.32, -2.55, 0])
    scene.play(FadeIn(inside), FadeIn(outside), Create(membrane), FadeIn(names), FadeIn(body_t), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in d_in], lag_ratio=0.04), FadeIn(d_out), FadeIn(k_tag), run_time=1.6)
    times = txt(f"×{round(N.ratio)}", cfg.FONT["title"], cfg.CATION).next_to(k_tag, DOWN, buff=0.3)
    scene.play(FadeIn(times, scale=1.2), run_time=0.6)
    scene.wait(0.8)
    ek = eq(rf"E_\mathrm{{K}} \approx {rd.signed_tex(round(N.e_mv), 0)}\ \mathrm{{mV}}", cfg.FONT["section"], cfg.VOLTAGE)
    fit_width(ek, 3.75)
    ek.next_to(times, DOWN, buff=0.52)
    scene.play(Write(ek), run_time=1.0)
    ek_box = boxed(ek, cfg.RESULT, buff=0.15)
    scene.play(Create(ek_box.frame), run_time=0.5)
    pulse = polyline([[-6.0, 2.9, 0], [-3.2, 2.9, 0], [-2.9, 3.5, 0], [-2.6, 2.3, 0], [-2.3, 3.0, 0], [-2.1, 2.9, 0],
                      [0.4, 2.9, 0], [0.7, 3.5, 0], [1.0, 2.3, 0], [1.3, 3.0, 0], [1.5, 2.9, 0], [3.0, 2.9, 0]], cfg.RED, 5)
    scene.play(FadeOut(names), run_time=0.3)
    scene.play(Create(pulse), run_time=1.4)
    every = lines("every heartbeat,", "every thought", color=cfg.WHITE, size=cfg.FONT["small"]).move_to([4.6, -2.9, 0])
    scene.play(FadeIn(every), run_time=0.6)
    finish(scene, t, fill=lambda left: [ShowPassingFlash(pulse.copy().set_stroke(cfg.GOLD, 7), time_width=0.3)])
