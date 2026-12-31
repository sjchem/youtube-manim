"""Scene 02 — What does voltage measure?

A big "voltage = ?" opens. The analogy hill (``Hill``, labelled "analogy ·
height = electrical potential energy"): a glowing + charge sits on the high
shelf beside a faint field arrow. It rolls down; a coral drop arrow is labelled
"3 J released" and a chip "2 C" rides with the charge (``pm.VOLTAGE``). Then the
one line ΔV = ΔU / q = 3 J / 2 C = 1.5 J/C, and the boxed name "voltage = energy
per charge · 1 V = 1 J/C". An AA cell (``cell_can``, 1.5 V) passes 1 C and a gold
energy bar fills to 1.5 J. Prediction: the battery in a drawer, nothing
connected — countdown. ``Circuit2D`` with its switch open: the voltmeter reads
1.50 V while the ammeter needle rests on zero ("voltage: the push available",
"current: 0"). The switch closes: electrons circulate, the glass bulb
lights, and the note reads "coulombs per second" while the meter still reads 1.50 V. Last: a zinc strip
in a glass beaker with a magnifier on its surface — "where does the energy
per charge come from?"
"""

from manim_scenes.lesson_flow import *


class Scene02Voltage(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "What does voltage measure?")
    V = pm.VOLTAGE

    # --- 0. the question -------------------------------------------------------------------------------------------------
    ask = VGroup(txt("voltage", cfg.FONT["hero"], cfg.VOLTAGE), txt("= ?", cfg.FONT["hero"], cfg.WHITE))
    ask.arrange(RIGHT, buff=0.4).move_to([0, 0.2, 0])
    scene.play(FadeIn(ask, scale=1.05), run_time=0.8)
    play_in(scene, t, 1, Indicate(ask[0], color=cfg.VOLTAGE, scale_factor=1.06), run_time=0.8)

    # --- 1. a + charge on a hill: position gives energy ------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ask), run_time=0.4)
    hill = Hill(V.du, at=[-2.6, -0.4, 0], span=7.0, unit=0.85)
    tag = note("analogy · height = electrical potential energy").move_to([-2.6, -3.2, 0])
    x = ValueTracker(0.0)
    ball = plus_charge(0.3)
    ball.add_updater(lambda m: m.move_to(hill.ball_at(x.get_value(), 0.3)))
    scene.play(Create(hill), FadeIn(tag), run_time=1.4)
    scene.play(FadeIn(ball, scale=0.6), run_time=0.6)
    field = flow_arrow(hill.point(0.0) + UP * 1.3 + RIGHT * 0.7, hill.point(0.0) + UP * 1.3 + RIGHT * 3.4, cfg.MUTED, "electric field", UP,
                       cfg.FONT["tiny"])
    scene.play(FadeIn(field), run_time=0.7)
    pe = VGroup(txt("high up:", cfg.FONT["small"], cfg.MUTED), txt("stored energy", cfg.FONT["body"], cfg.ENERGY))
    pe.arrange(DOWN, buff=0.15).move_to([4.6, 1.4, 0])
    play_in(scene, t, 2, FadeIn(pe, shift=LEFT * 0.1), run_time=0.7)

    # --- 2. roll down: 2 C release 3 J; 3 J / 2 C = 1.5 J/C ----------------------------------------------------------------
    beat(scene, t, 2)
    q_chip = chip(f"q = {rd.fixed(V.q)} C", cfg.PLUS).move_to([4.6, 1.4, 0])
    scene.play(FadeOut(pe), FadeOut(field), run_time=0.4)
    scene.play(FadeIn(q_chip), run_time=0.5)
    scene.play(x.animate.set_value(1.0), run_time=2.6, rate_func=smooth)
    drop = hill.drop_arrow(cfg.ENERGY, 0.75)
    released = txt(f"{rd.fixed(V.du)} J released", cfg.FONT["body"], cfg.ENERGY).next_to(drop, RIGHT, buff=0.3)
    scene.play(GrowArrow(drop), FadeIn(released), run_time=0.8)
    scene.wait(1.0)
    ratio = eq([r"\Delta V", "=", r"\frac{\Delta U}{q}", "=", rf"\frac{{{rd.fixed(V.du)}\ \mathrm{{J}}}}{{{rd.fixed(V.q)}\ \mathrm{{C}}}}",
                "=", rf"{rd.fixed(V.dv, 1)}\ \mathrm{{J/C}}"], cfg.FONT["section"])
    paint(ratio, {0: cfg.VOLTAGE, 2: cfg.WHITE, 4: cfg.ENERGY, 6: cfg.VOLTAGE})
    fit_width(ratio, 8.6)
    ratio.move_to([3.2, 2.55, 0])
    scene.play(FadeOut(q_chip), run_time=0.3)
    play_in(scene, t, 3, Write(ratio), run_time=1.6)

    # --- 3. name it: voltage is energy per charge; 1 V = 1 J/C -------------------------------------------------------------
    beat(scene, t, 3)
    name = VGroup(result_label("voltage =", cfg.VOLTAGE, cfg.FONT["body"]),
                  result_label("energy per charge", cfg.VOLTAGE, cfg.FONT["body"]),
                  eq(r"1\ \mathrm{V} = 1\ \mathrm{J/C}", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.35)
    name.move_to([4.4, -1.35, 0])
    box = boxed(name, cfg.VOLTAGE)
    scene.play(FadeOut(released), FadeOut(drop), run_time=0.4)
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 4, Create(box.frame), run_time=0.8)

    # --- 4. a 1.5 V cell gives each coulomb 1.5 J --------------------------------------------------------------------------
    beat(scene, t, 4)
    ball.clear_updaters()
    scene.play(FadeOut(VGroup(hill, tag, ball, ratio, name, box.frame)), run_time=0.6)
    aa = cell_can([-3.6, -0.1, 0], height=AA_SIZE[1] * 1.6, width=AA_SIZE[0] * 1.6, label=f"{rd.fixed(V.battery, 1)} V",
                  size=cfg.FONT["section"])
    scene.play(FadeIn(aa, shift=UP * 0.15), run_time=0.7)
    fill = ValueTracker(0.0)
    coulomb = plus_charge(0.26).move_to(aa.body.get_bottom() + DOWN * 0.5 + LEFT * 1.4)
    one_c = txt(f"{rd.fixed(1)} C", cfg.FONT["small"], cfg.PLUS).next_to(coulomb, LEFT, buff=0.2)
    meter = bar_meter(lambda: V.energy(1.0) * fill.get_value(), 2.0, at=[2.4, -0.2, 0], height=3.4, width=0.9,
                      color=cfg.WORK)
    joules = always_redraw(lambda: txt(f"{rd.fixed(V.energy(1.0) * fill.get_value(), 1)} J", cfg.FONT["section"],
                                       cfg.WORK).next_to(meter.frame, RIGHT, buff=0.4))
    per = txt("energy given to each coulomb", cfg.FONT["small"], cfg.WORK).next_to(meter.frame, UP, buff=0.3)
    scene.play(FadeIn(coulomb), FadeIn(one_c), FadeIn(meter), FadeIn(joules), FadeIn(per), run_time=0.7)
    scene.play(coulomb.animate.move_to(aa.body.get_top() + UP * 0.6 + RIGHT * 1.4), FadeOut(one_c),
               fill.animate.set_value(1.0), run_time=2.4, rate_func=smooth)
    play_in(scene, t, 5, Indicate(joules, color=cfg.WORK), run_time=0.8)

    # --- 5. predict: a battery in a drawer --------------------------------------------------------------------------------
    beat(scene, t, 5)
    joules.clear_updaters()
    meter.fill.clear_updaters()
    scene.play(FadeOut(VGroup(aa, coulomb, meter, joules, per)), run_time=0.5)
    circuit = Circuit2D([1.2, -0.35, 0], w=6.0, h=3.6, volts=V.battery)
    circuit.reading.set_opacity(0)
    scene.play(FadeIn(circuit), run_time=0.8)
    drawer = lines("in a drawer,", "nothing connected:", "still a voltage?", color=cfg.GOLD, size=cfg.FONT["small"])
    drawer.move_to([-5.24, 2.60, 0])
    scene.play(FadeIn(drawer), run_time=0.6)
    countdown(scene, [-5.5, 0.75, 0], 3)

    # --- 6. yes: 1.50 V at zero current ----------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(drawer), run_time=0.4)
    scene.play(circuit.reading.animate.set_opacity(1), Flash(circuit.vm_at, color=cfg.VOLTAGE, flash_radius=0.8),
               run_time=0.8)
    amm_t = txt("current: 0", cfg.FONT["small"], cfg.ELECTRON).next_to(circuit.ammeter, DOWN, buff=0.3)
    scene.play(FadeIn(amm_t), run_time=0.5)
    push = VGroup(txt("voltage", cfg.FONT["body"], cfg.VOLTAGE), txt("the push available", cfg.FONT["small"], cfg.WHITE),
                  txt("current", cfg.FONT["body"], cfg.ELECTRON), txt("how fast charge flows", cfg.FONT["small"], cfg.WHITE))
    push.arrange(DOWN, buff=0.18).move_to([-5.24, 2.55, 0])
    push[2].shift(DOWN * 0.25)
    push[3].shift(DOWN * 0.25)
    scene.play(FadeIn(push[:2], shift=DOWN * 0.1), run_time=0.7)
    scene.wait(1.6)
    play_in(scene, t, 7, FadeIn(push[2:], shift=DOWN * 0.1), run_time=0.7)

    # --- 7. close the switch: same voltage, now a current --------------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(circuit.switch.to(circuit, 1.0), run_time=0.9)
    scene.play(circuit.current.to(circuit, 1.0), run_time=1.2)
    flows = txt("coulombs per second", cfg.FONT["small"], cfg.ELECTRON).next_to(circuit.ammeter, DOWN, buff=0.3)
    scene.play(FadeTransform(amm_t, flows), run_time=0.6)
    play_in(scene, t, 8, Indicate(circuit.reading, color=cfg.VOLTAGE, scale_factor=1.05), run_time=0.6)

    # --- 8. where does the energy per charge come from? -----------------------------------------------------------------------
    beat(scene, t, 8)
    circuit.clear_updaters()
    scene.play(FadeOut(Group(circuit, circuit.reading, flows, push)), run_time=0.6)
    sample, _, _ = electrode_vessel([-2.8, -0.85, 0], radius=1.75, height=2.8)
    lens = Circle(radius=0.75, stroke_color=cfg.GOLD, stroke_width=6).move_to([-2.25, -1.0, 0])
    lens_glow = Circle(radius=0.75, stroke_color=cfg.GOLD, stroke_width=18, stroke_opacity=0.18).move_to(lens)
    handle = Line(lens.get_center() + 0.75 * np.array([0.7, -0.7, 0]), lens.get_center() + 1.6 * np.array([0.7, -0.7, 0]),
                  stroke_color=cfg.GOLD, stroke_width=10)
    q = lines("where does the energy", "per charge come from?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([3.7, 0.6, 0])
    show(scene, sample, 0.9)
    scene.play(Create(lens), FadeIn(lens_glow), Create(handle), FadeIn(q, shift=LEFT * 0.1), run_time=0.9)
    surface = note("the electrode surface", cfg.CYAN, cfg.FONT["small"]).move_to([3.7, -1.0, 0])
    scene.play(FadeIn(surface), run_time=0.5)
    finish(scene, t, fill=lambda left: [VGroup(lens, lens_glow, handle).animate(rate_func=there_and_back).shift(UP * 0.25)])
