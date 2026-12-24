"""Scene 09 — Energy, power and resistance.

Two chips: "energy: how much work" and "power: how fast", over the phone and
the lit bulb plates; then the name "P = V × I".

Power × time axes: a teal block 3.7 W tall and 3 h wide at "1 A"
(``bm.PHONE.power``, ``hours``), "area = 11.1 Wh".

Challenge: "your turn · at 3 A: power? how long?" and a countdown. The block
grows three times taller and three times narrower: 11.1 W for 1 h, the same
area; chip "same energy, ideally".

Internal resistance: a cell drawn as an ideal source E plus a small resistor
r inside a dashed box; a rose voltage bar E with a red slice "I r" cut off the
top, leaving the terminal voltage; the name "V = E − I r".

A current knob (illustrative r = 0.10 Ω, ``PHONE.resistance``): at 1 A the bar
reads 3.6 V, at 3 A 3.4 V (``PHONE.terminal``); a heat bar ∝ I²r grows nine
times (``PHONE.heat``), "3× current → 9× heat".

Discharge under load: voltage vs charge (A h) at 1 A (rose) and 3 A (red),
from ``PHONE.under_load``; a dashed cut-off at 3.0 V; the 3 A curve sits lower
and reaches the cut-off sooner (dots, ``PHONE.delivered``); "energy out" 10.7 vs
9.7 Wh (``PHONE.energy_delivered``); two tracer dots run down the curves, the red one
stopping at the cut-off first; note "illustrative cell". Chips "power tools: built for bursts" and "phones: a long,
steady day".
"""

from manim_scenes.lesson_flow import *


class Scene09Power(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "09", "Energy, power and resistance")
    P = bm.PHONE
    lo, hi = P.current, P.heavy

    # --- 0. energy vs power; P = V × I ----------------------------------------------------------------------------
    phone = device_plate("phone", [-3.6, 0.2, 0], 3.8, powered=True)
    motor = device_plate("bulb", [3.6, 0.2, 0], 3.8, powered=True)
    scene.play(FadeOut(head), FadeIn(phone), FadeIn(motor), run_time=0.7)
    e_c = chip("energy: how much work", cfg.ENERGY_WH, cfg.FONT["small"]).move_to([-3.6, -2.6, 0])
    p_c = chip("power: how fast", cfg.POWER, cfg.FONT["small"]).move_to([3.6, -2.6, 0])
    scene.play(FadeIn(e_c, shift=UP * 0.1), run_time=0.5)
    scene.play(FadeIn(p_c, shift=UP * 0.1), run_time=0.5)
    pvi = eq(r"P = V \times I", 80, cfg.POWER).move_to([0, 3.0, 0])
    play_in(scene, t, 1, Write(pvi), run_time=0.9)

    # --- 1. at 1 A: 3.7 W for 3 h -----------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    axes = plot_axes((0, 3.6, 1), (0, 12.5, 2), x_length=7.6, y_length=5.0, at=[-1.6, -0.35, 0],
                     x_label=r"\text{hours}", y_label=r"\text{watts}", x_ticks=(1, 2, 3), y_ticks=(P.power(lo), P.power(hi)))
    amps = ValueTracker(lo)
    block = always_redraw(lambda: energy_rect(axes, P.hours(amps.get_value()), P.power(amps.get_value())))
    scene.play(FadeIn(axes), run_time=0.6)
    scene.add(block)
    scene.play(GrowFromEdge(block, DOWN), run_time=0.8)
    at = text_readout("at", amps.get_value, "A", cfg.CYAN, size=50).move_to([4.6, 1.6, 0])
    area = txt(f"area = {rd.fixed(P.wh, 1)} Wh", cfg.FONT["small"], cfg.ENERGY_WH).move_to([4.6, 0.4, 0])
    scene.play(FadeIn(at), FadeIn(area), run_time=0.5)
    play_in(scene, t, 2, Indicate(area, color=cfg.ENERGY_WH), run_time=0.8)

    # --- 2. challenge: 3 A ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    ask = lines("your turn · at 3 A:", "power? how long?", color=cfg.GOLD, size=cfg.FONT["small"]).move_to([4.6, -1.0, 0])
    ask[0].become(txt(f"your turn · at {hi:g} A:", cfg.FONT["small"], cfg.GOLD).move_to(ask[0]))
    scene.play(FadeIn(ask, shift=LEFT * 0.1), run_time=0.5)
    left = time_left(scene, t, 3)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [4.6, -2.6, 0], 3)

    # --- 3. three times the power, a third of the time ------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), run_time=0.3)
    scene.play(amps.animate.set_value(hi), run_time=2.4, rate_func=smooth)
    res = lines(f"{rd.fixed(P.power(hi), 1)} W", f"for {P.hours(hi):g} h", color=cfg.POWER, size=cfg.FONT["body"])
    res.move_to([4.6, -1.0, 0])
    scene.play(FadeIn(res, shift=LEFT * 0.1), run_time=0.5)
    same = chip("same energy, ideally", cfg.ENERGY_WH, cfg.FONT["small"]).move_to([0, 3.3, 0])
    play_in(scene, t, 4, FadeIn(same, shift=DOWN * 0.1), run_time=0.6)

    # --- 4. internal resistance: V = E − I r ------------------------------------------------------------------------
    beat(scene, t, 4)
    block.clear_updaters()
    at.clear_updaters()
    clear(scene, run_time=0.5)
    box = DashedVMobject(RoundedRectangle(width=4.2, height=2.6, corner_radius=0.2, stroke_color=cfg.MUTED,
                                          stroke_width=3), num_dashes=50).move_to([-3.9, 0.6, 0])
    src = VGroup(Line([-5.4, 0.95, 0], [-5.4, 0.25, 0], stroke_color=cfg.WHITE, stroke_width=6),
                 Line([-5.1, 0.8, 0], [-5.1, 0.4, 0], stroke_color=cfg.WHITE, stroke_width=6))
    zig = VMobject(stroke_color=cfg.RED, stroke_width=5).set_points_as_corners(
        [[-4.4, 0.6, 0]] + [[-4.2 + 0.2 * k, 0.6 + (0.18 if k % 2 else -0.18), 0] for k in range(6)] + [[-2.9, 0.6, 0]])
    leads = VGroup(Line([-6.3, 0.6, 0], [-5.4, 0.6, 0]), Line([-5.1, 0.6, 0], [-4.4, 0.6, 0]),
                   Line([-2.9, 0.6, 0], [-1.5, 0.6, 0])).set_stroke(cfg.WHITE, 4)
    e_t = eq("E", 56, cfg.VOLTAGE).move_to([-5.25, 1.45, 0])
    r_t = eq("r", 56, cfg.RED).move_to([-3.65, 1.25, 0])
    inside = txt("inside the cell", cfg.FONT["tiny"], cfg.MUTED).next_to(box, DOWN, buff=0.15)
    scene.play(Create(box), FadeIn(src), FadeIn(leads), Create(zig), FadeIn(e_t), FadeIn(r_t), FadeIn(inside),
               run_time=1.0)
    I = ValueTracker(lo)
    unit = 1.25
    base_y = -2.6
    full = Rectangle(width=1.0, height=P.volts * unit, stroke_width=0, fill_color=cfg.VOLTAGE, fill_opacity=0.85)
    full.move_to([2.4, base_y + P.volts * unit / 2, 0])
    drop = always_redraw(lambda: Rectangle(width=1.0, height=max(I.get_value() * P.resistance * unit * 4, 0.01),
                                           stroke_width=0, fill_color=cfg.RED, fill_opacity=0.95)
                         .move_to([2.4, base_y + P.volts * unit, 0], aligned_edge=UP))
    e_lab = eq("E", 48, cfg.VOLTAGE).next_to(full, LEFT, buff=0.25).align_to(full, UP)
    ir = eq("I r", 48, cfg.RED).next_to(full, RIGHT, buff=0.25).align_to(full, UP)
    scene.play(FadeIn(full), FadeIn(e_lab), run_time=0.5)
    scene.add(drop)
    scene.play(FadeIn(ir), run_time=0.4)
    law = eq(r"V = E - I r", 72, cfg.WHITE).move_to([3.4, 2.7, 0])
    law[0][0].set_color(cfg.VOLTAGE)
    exag = note("drop drawn ×4").next_to(full, DOWN, buff=0.2)
    scene.play(Write(law), FadeIn(exag), run_time=0.8)
    play_in(scene, t, 5, Indicate(ir, color=cfg.RED), run_time=0.7)

    # --- 5. 1 A → 3.6 V, 3 A → 3.4 V; heat ×9 ---------------------------------------------------------------------
    beat(scene, t, 5)
    rr = note(f"illustrative r = {rd.fixed(P.resistance, 2)} Ω").move_to([-3.9, -1.65, 0])
    cur = text_readout("I =", I.get_value, "A", cfg.CYAN, size=50).move_to([-3.9, -2.6, 0])
    term = always_redraw(lambda: txt(f"V = {rd.fixed(P.terminal(I.get_value()), 1)} V", cfg.FONT["body"], cfg.VOLTAGE)
                         .move_to([2.4, base_y - 0.9, 0]))
    scene.play(FadeIn(rr), FadeIn(cur), FadeOut(exag), run_time=0.5)
    scene.add(term)
    heat = bar_meter(lambda: P.heat(I.get_value()), P.heat(hi) * 1.1, at=[5.6, -0.9, 0], height=3.4, width=0.7,
                     color=cfg.RED)
    heat_t = lines("heat", "∝ I²r", color=cfg.RED, size=cfg.FONT["tiny"], buff=0.08).next_to(heat, DOWN, buff=0.15)
    scene.play(FadeIn(heat), FadeIn(heat_t), run_time=0.5)
    scene.wait(2.4)
    scene.play(I.animate.set_value(hi), run_time=2.6, rate_func=smooth)
    nine = txt(f"{round(hi / lo)}× current → {round(P.heat(hi) / P.heat(lo))}× heat", cfg.FONT["small"], cfg.RED)
    nine.move_to([-3.9, 2.55, 0])
    play_in(scene, t, 6, FadeIn(nine, shift=UP * 0.1), run_time=0.6)

    # --- 6. heavy load: cut-off sooner, less energy out ------------------------------------------------------------
    beat(scene, t, 6)
    for m in (drop, term, cur):
        m.clear_updaters()
    clear(scene, run_time=0.5)
    ax = plot_axes((0, P.ah * 1.1, 0.5), (2.6, 4.4, 0.2), x_length=8.4, y_length=4.6, at=[-1.4, -0.3, 0],
                   x_label=r"\text{charge (Ah)}", y_label=r"\text{volts}", x_ticks=(0, P.ah),
                   y_ticks=(P.cutoff, P.volts))
    cut = DashedLine(ax.c2p(0, P.cutoff), ax.c2p(P.ah * 1.1, P.cutoff), stroke_color=cfg.MUTED, stroke_width=3)
    cut_t = txt("cut-off", cfg.FONT["tiny"], cfg.MUTED).next_to(cut, RIGHT, buff=0.12)
    scene.play(FadeIn(ax), Create(cut), FadeIn(cut_t), run_time=0.6)
    e1, e3 = P.delivered(lo) * P.ah, P.delivered(hi) * P.ah
    c1 = curve_on(ax, lambda q: P.under_load(q / P.ah, lo), 0, e1, cfg.VOLTAGE)
    c3 = curve_on(ax, lambda q: P.under_load(q / P.ah, hi), 0, e3, cfg.RED)
    l1 = txt(f"{lo:g} A", cfg.FONT["small"], cfg.VOLTAGE).next_to(ax.c2p(e1 * 0.5, P.under_load(0.5, lo)), UP, buff=0.15)
    l3 = txt(f"{hi:g} A", cfg.FONT["small"], cfg.RED).next_to(ax.c2p(e3 * 0.5, P.under_load(0.5, hi)), DOWN, buff=0.15)
    scene.play(Create(c1), FadeIn(l1), run_time=1.4)
    scene.play(Create(c3), FadeIn(l3), run_time=1.4)
    stops = VGroup(Dot(ax.c2p(e1, P.cutoff), radius=0.09, color=cfg.VOLTAGE), Dot(ax.c2p(e3, P.cutoff), radius=0.09,
                                                                                  color=cfg.RED))
    scene.play(FadeIn(stops, scale=1.5), run_time=0.5)
    wh = VGroup(txt(f"{rd.fixed(P.energy_delivered(lo), 1)} Wh", cfg.FONT["small"], cfg.VOLTAGE),
                txt(f"{rd.fixed(P.energy_delivered(hi), 1)} Wh", cfg.FONT["small"], cfg.RED)).arrange(DOWN, buff=0.25)
    wh.move_to([5.2, 0.9, 0])
    wh_t = txt("energy out", cfg.FONT["tiny"], cfg.ENERGY_WH).next_to(wh, UP, buff=0.2)
    illus = note("illustrative cell").move_to([0, 3.15, 0])
    run = ValueTracker(0.0)
    tracer = always_redraw(lambda: VGroup(
        bead(ax.c2p(min(run.get_value(), e1), P.under_load(min(run.get_value(), e1) / P.ah, lo)), cfg.VOLTAGE, 0.11,
             glow=1.0),
        bead(ax.c2p(min(run.get_value(), e3), P.under_load(min(run.get_value(), e3) / P.ah, hi)), cfg.RED, 0.11,
             glow=1.0)))
    scene.play(FadeIn(wh_t), FadeIn(illus), run_time=0.4)
    scene.add(tracer)
    scene.play(run.animate.set_value(e3), run_time=2.2, rate_func=linear)
    scene.play(FadeIn(wh[1]), Flash(ax.c2p(e3, P.cutoff), color=cfg.RED), run.animate.set_value(e1), run_time=0.9,
               rate_func=linear)
    scene.play(FadeIn(wh[0]), Flash(ax.c2p(e1, P.cutoff), color=cfg.VOLTAGE), run_time=0.6)
    scene.wait(0.8)
    uses = VGroup(chip("power tools: built for bursts", cfg.POWER, cfg.FONT["small"]),
                  chip("phones: a long, steady day", cfg.CYAN, cfg.FONT["small"])).arrange(RIGHT, buff=0.4)
    uses.move_to([0, -3.4, 0])
    fit_width(uses, 13.6)
    scene.play(FadeIn(uses[0], shift=UP * 0.1), run_time=0.5)
    scene.play(FadeIn(uses[1], shift=UP * 0.1), run_time=0.5)
    finish(scene, t)
