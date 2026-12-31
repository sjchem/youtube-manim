"""Scene 08 — Reading a battery label.

A phone battery pouch with a printed label: "Li-ion · hypothetical cell",
"3.7 V", "3000 mAh" (``bm.PHONE``). Heading chip
"numbers that look alike, measure different things".

"3.7 V" glows rose → chip "energy per charge"; "3000 mAh" glows gold → chip
"the charge itself".

The charge, one step per line: "3000 mAh = 3 Ah"; a stopwatch sweeps one hour
while a coulomb counter runs to 3600 at "1 A", then "at 3 A" ×3 to 10 800 (``PHONE.charge``);
boxed "Q = 10 800 C".

"÷ F": "10 800 C ÷ 96 485 C/mol ≈ 0.112 mol e⁻" (``PHONE.mol_e``); chip "one
full discharge".

Predict: "energy = ?" with a countdown. The answer as an area: a teal
rectangle 3 Ah wide and 3.7 V tall, "energy = voltage × charge"; boxed "3.7 V
× 3 Ah = 11.1 Wh ≈ 40 kJ" (``PHONE.wh``, ``PHONE.kj``); note "often printed
too: 11.1 Wh".

"A nominal estimate": axes charge (A h) × voltage; the illustrative discharge
curve (``PHONE.ocv``) falls from about 4.1 V; the area under it (teal) beside
the 3.7 V rectangle (dashed); note "real energy = area under the real curve".
"""

from manim_scenes.lesson_flow import *


class Scene08Label(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "08", "Reading a battery label")
    P = bm.PHONE
    volts_s, mah_s = f"{rd.fixed(P.volts, 1)} V", f"{rd.thousands(P.mah)} mAh"
    wh_s = f"{rd.fixed(P.wh, 1)} Wh"

    # --- 0. a battery label -----------------------------------------------------------------------------------------
    pouch = RoundedRectangle(width=4.6, height=5.6, corner_radius=0.25, stroke_color="#8EA3B5", stroke_width=4,
                             fill_color="#16263A", fill_opacity=1).move_to([-3.2, -0.3, 0])
    tab = Rectangle(width=1.6, height=0.35, stroke_width=0, fill_color="#C9D1D8", fill_opacity=1)
    tab.next_to(pouch, UP, buff=0)
    printed = VGroup(txt("Li-ion", cfg.FONT["small"], cfg.MUTED), txt("hypothetical cell", cfg.FONT["tiny"], cfg.MUTED),
                     txt(volts_s, cfg.FONT["title"], cfg.WHITE), txt(mah_s, cfg.FONT["section"], cfg.WHITE))
    printed.arrange(DOWN, buff=0.32).move_to(pouch)
    scene.play(FadeOut(head), FadeIn(pouch), FadeIn(tab), run_time=0.6)
    scene.play(FadeIn(printed), run_time=0.7)
    alike = lines("numbers that look alike,", "measure different things", color=cfg.GOLD, size=cfg.FONT["body"])
    alike.move_to([3.2, 0.3, 0])
    play_in(scene, t, 1, FadeIn(alike, shift=LEFT * 0.1), run_time=0.6)

    # --- 1. volts: energy per charge; mAh: the charge itself ---------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(alike), run_time=0.3)
    scene.play(printed[2].animate.set_color(cfg.VOLTAGE), run_time=0.5)
    per = chip("volts: energy per charge", cfg.VOLTAGE, cfg.FONT["small"]).move_to([3.2, 0.9, 0])
    scene.play(FadeIn(per, shift=LEFT * 0.1), run_time=0.5)
    scene.wait(2.6)
    scene.play(printed[3].animate.set_color(cfg.CAPACITY), run_time=0.5)
    itself = chip("mAh: the charge itself", cfg.CAPACITY, cfg.FONT["small"]).move_to([3.2, -0.5, 0])
    play_in(scene, t, 2, FadeIn(itself, shift=LEFT * 0.1), run_time=0.5)

    # --- 2. 3000 mAh = 3 Ah = 10 800 C ---------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    ah = eq(rf"{rd.thousands(P.mah, tex=True)}\ \mathrm{{mAh}} = {P.ah:g}\ \mathrm{{Ah}}", 72, cfg.CAPACITY)
    ah.move_to([0, 2.7, 0])
    scene.play(FadeIn(ah, shift=DOWN * 0.1), run_time=0.6)
    face = Circle(radius=1.3, stroke_color=cfg.MUTED, stroke_width=5).move_to([-3.4, -0.4, 0])
    marks = VGroup(*[Line(face.get_center() + 1.1 * np.array([math.cos(a), math.sin(a), 0]),
                          face.get_center() + 1.25 * np.array([math.cos(a), math.sin(a), 0]),
                          stroke_color=cfg.MUTED, stroke_width=3) for a in np.arange(12) * TAU / 12])
    sweep = ValueTracker(0.0)
    hand = always_redraw(lambda: Line(face.get_center(), face.get_center() + 1.05 * np.array(
        [math.sin(TAU * sweep.get_value()), math.cos(TAU * sweep.get_value()), 0]), stroke_color=cfg.GOLD, stroke_width=6))
    hour = txt("1 hour", cfg.FONT["small"], cfg.WHITE).next_to(face, DOWN, buff=0.25)
    amps = ValueTracker(1.0)
    current = txt("at 1 A", cfg.FONT["small"], cfg.CYAN)
    current.move_to([2.6, 1.7, 0])
    coul = text_readout("charge", lambda: amps.get_value() * bm.SECONDS_PER_HOUR * sweep.get_value(), "C",
                        cfg.CAPACITY, size=58).move_to([2.6, -0.5, 0])
    scene.play(FadeIn(face), FadeIn(marks), FadeIn(hour), FadeIn(current), FadeIn(coul), run_time=0.6)
    scene.add(hand)
    scene.play(sweep.animate.set_value(1.0), run_time=2.6, rate_func=linear)
    scene.wait(0.6)
    times = txt(f"× {P.ah:g}", cfg.FONT["section"], cfg.CAPACITY).move_to([2.6, 0.65, 0])
    at3 = txt(f"at {P.ah:g} A", cfg.FONT["small"], cfg.CYAN).move_to(current)
    scene.play(FadeOut(current), run_time=0.3)
    scene.play(FadeIn(times, scale=1.2), FadeIn(at3), amps.animate.set_value(P.ah), run_time=1.3)
    q = boxed(eq(rf"Q = {rd.thousands(P.charge, tex=True)}\ \mathrm{{C}}", 72, cfg.RESULT)).move_to([2.6, -2.4, 0])
    play_in(scene, t, 3, FadeIn(q, shift=UP * 0.1), run_time=0.6)

    # --- 3. ÷ F: moles of electrons --------------------------------------------------------------------------------
    beat(scene, t, 3)
    hand.clear_updaters()
    coul.clear_updaters()
    clear(scene, run_time=0.5)
    mol = eq(rf"\frac{{{rd.thousands(P.charge, tex=True)}\ \mathrm{{C}}}}{{{rd.thousands(bm.FARADAY, tex=True)}\ "
             rf"\mathrm{{C/mol}}}} \approx {rd.fixed(P.mol_e, 3)}\ \mathrm{{mol}}\ e^-", 76, cfg.WHITE).move_to([0, 0.6, 0])
    scene.play(Write(mol), run_time=1.2)
    full = chip("electrons in one full discharge", cfg.ELECTRON, cfg.FONT["small"]).move_to([0, -1.8, 0])
    play_in(scene, t, 4, FadeIn(full, shift=UP * 0.1), run_time=0.6)

    # --- 4. predict: how much energy? -------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.4)
    ask = lines("energy = ?", "charge × voltage", color=cfg.GOLD, size=cfg.FONT["section"]).move_to([0, 0.6, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.5)
    left = time_left(scene, t, 5)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [0, -1.8, 0], 3)

    # --- 5. the area: 11.1 Wh ≈ 40 kJ --------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(ask), run_time=0.3)
    unit = 1.15
    block = energy_block(P.volts, P.ah, unit=unit).move_to([-3.2, -0.2, 0])
    w_t = txt(f"{P.ah:g} Ah", cfg.FONT["small"], cfg.CAPACITY).next_to(block, DOWN, buff=0.2)
    h_t = txt(volts_s, cfg.FONT["small"], cfg.VOLTAGE).next_to(block, LEFT, buff=0.2)
    scene.play(GrowFromEdge(block, DOWN), FadeIn(w_t), FadeIn(h_t), run_time=1.0)
    area = txt("energy = area", cfg.FONT["small"], cfg.WHITE).move_to(block)
    scene.play(FadeIn(area), run_time=0.4)
    prod = eq(rf"{rd.fixed(P.volts, 1)}\ \mathrm{{V}} \times {P.ah:g}\ \mathrm{{Ah}}", 64, cfg.WHITE).move_to([3.0, 1.5, 0])
    ans = boxed(eq(rf"= {rd.fixed(P.wh, 1)}\ \mathrm{{Wh}}", 80, cfg.RESULT)).move_to([3.0, 0.1, 0])
    kj = eq(rf"\approx {round(P.kj)}\ \mathrm{{kJ}}", 64, cfg.ENERGY_WH).next_to(ans, DOWN, buff=0.4)
    scene.play(FadeIn(prod), run_time=0.5)
    scene.play(FadeIn(ans, scale=1.05), run_time=0.6)
    scene.play(FadeIn(kj, shift=UP * 0.1), run_time=0.5)
    printed_too = note(f"often printed too: {wh_s}").next_to(kj, DOWN, buff=0.45)
    scene.play(FadeIn(printed_too), run_time=0.4)
    play_in(scene, t, 6, Indicate(block, color=cfg.ENERGY_WH, scale_factor=1.03), run_time=0.8)

    # --- 6. a nominal estimate: the real curve sags ------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.4)
    axes = plot_axes((0, P.ah * 1.15, 0.5), (0, 4.6, 0.5), x_length=8.6, y_length=4.6, at=[-0.6, -0.25, 0],
                     x_label=r"\text{charge (Ah)}", y_label=r"\text{volts}", x_ticks=(0, P.ah), y_ticks=(P.volts,))
    curve = curve_on(axes, lambda q: P.ocv(q / P.ah), 0, P.ah, cfg.VOLTAGE)
    nominal = DashedVMobject(energy_rect(axes, P.ah, P.volts, opacity=0.0), num_dashes=40)
    under = area_under(axes, lambda q: P.ocv(q / P.ah), P.ah, cfg.ENERGY_WH)
    scene.play(FadeIn(axes), FadeIn(nominal), run_time=0.6)
    scene.play(Create(curve), FadeIn(under), run_time=1.4)
    real = note("real energy = area under the real curve").move_to([0, 3.1, 0])
    scene.play(FadeIn(real), run_time=0.4)
    finish(scene, t, fill=lambda s: [Indicate(under, color=cfg.ENERGY_WH, scale_factor=1.0)])
