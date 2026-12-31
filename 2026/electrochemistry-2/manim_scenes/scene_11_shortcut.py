"""Scene 11 — The twenty-five degree shortcut.

A thermometer chip "25 °C ≈ 298 K". One line: (RT/F) × ln 10 = 0.05916 V at
298 K (``pm.NERNST_SLOPE``), with the swap "ln → log₁₀" in a small note. The
boxed shortcut E = E° − (0.05916/n) log Q. The Daniell line (``NernstPlot``,
n = 2): a rose line over log Q from −4 to +4; at log Q = 0 a gold marker reads
1.100 V ("Q = 1: E = E°"). The marker steps one decade right, then back two:
a small staircase shows "×10 in Q → −30 mV" (``NERNST_SHOWN / n``) and "÷10 →
+30 mV". Last: a red warning chip "only at 25 °C — otherwise use RT/nF".
"""

from manim_scenes.lesson_flow import *


class Scene11Shortcut(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "The twenty-five degree shortcut")
    D = pm.DANIELL
    step_mv = round(pm.NERNST_SHOWN / D.n * 1000)
    c25 = int(round(pm.T_STD - 273.15))

    # --- 0. 25 °C is about 298 K --------------------------------------------------------------------------------------------
    temp = chip(f"{c25} °C ≈ {int(pm.T_STD)} K", cfg.ORANGE, cfg.FONT["section"]).move_to([0, 0.6, 0])
    scene.play(FadeIn(temp, scale=1.05), run_time=0.8)
    play_in(scene, t, 1, temp.animate.scale(0.7).move_to([-4.8, 2.9, 0]), run_time=0.8)

    # --- 1. RT/F × ln 10 = 0.05916 V -----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    factor = eq([r"\frac{R\,T}{F}", r"\times", r"\ln 10", "=", rf"{rd.fixed(pm.NERNST_SHOWN, 5)}\ \mathrm{{V}}"], cfg.FONT["hero"])
    paint(factor, {0: cfg.WHITE, 2: cfg.QUOTIENT, 4: cfg.VOLTAGE})
    factor.move_to([0, 0.6, 0])
    scene.play(Write(factor[:1]), run_time=1.0)
    scene.wait(1.6)
    swap_t = VGroup(eq(r"\ln Q", cfg.FONT["body"], cfg.QUOTIENT), eq(r"\longrightarrow", cfg.FONT["body"]),
                    eq(r"\ln 10 \times \log_{10} Q", cfg.FONT["body"], cfg.QUOTIENT)).arrange(RIGHT, buff=0.3).move_to([0, -1.9, 0])
    logs = note("natural logs → ordinary base ten logs", cfg.QUOTIENT, cfg.FONT["small"]).next_to(swap_t, DOWN, buff=0.3)
    scene.play(FadeIn(swap_t), FadeIn(logs), run_time=0.8)
    scene.wait(1.4)
    scene.play(Write(factor[1:]), run_time=1.6)
    play_in(scene, t, 2, Indicate(factor[4], color=cfg.VOLTAGE), run_time=0.8)

    # --- 2. the shortcut ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(factor, swap_t, logs)), run_time=0.5)
    short = eq([r"E", "=", r"E^\circ", "-", rf"\frac{{{rd.fixed(pm.NERNST_SHOWN, 5)}}}{{n}}", r"\log Q"], cfg.FONT["hero"])
    paint(short, {0: cfg.VOLTAGE, 2: cfg.VOLTAGE, 5: cfg.QUOTIENT})
    short.move_to([0, 0.5, 0])
    scene.play(Write(short), run_time=1.6)
    sbox = boxed(short, cfg.RESULT, buff=0.3)
    at25 = note(f"at {c25} °C", cfg.ORANGE, cfg.FONT["small"]).next_to(sbox, DOWN, buff=0.3)
    play_in(scene, t, 3, Create(sbox.frame), FadeIn(at25), run_time=0.8)

    # --- 3. the Daniell line: Q = 1 gives E° ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(VGroup(short, sbox.frame).animate.scale(0.55).move_to([3.4, 3.0, 0]), FadeOut(at25), FadeOut(temp), run_time=0.8)
    plot = NernstPlot(D, at=[-2.80, -0.55, 0], lo=-4, hi=4, x_length=6.65, y_length=4.6)
    n2 = eq(rf"n = {D.n}", cfg.FONT["body"], cfg.ELECTRON).move_to([5.3, 1.35, 0])
    scene.play(FadeIn(plot.axes), FadeIn(plot.x_ticks), FadeIn(n2), run_time=0.8)
    scene.play(Create(plot.line), run_time=1.6)
    lq = ValueTracker(0.0)
    dot = always_redraw(lambda: VGroup(Dot(plot.point(lq.get_value()), radius=0.24, color=cfg.GOLD).set_opacity(0.25),
                                       Dot(plot.point(lq.get_value()), radius=0.12, color=cfg.GOLD)))
    read = always_redraw(lambda: txt(f"E = {rd.fixed(round(plot.e(lq.get_value()), 3), 3)} V", cfg.FONT["section"], cfg.VOLTAGE)
                         .move_to([5.3, 0.1, 0]))
    qread = always_redraw(lambda: eq(rf"\log Q = {rd.signed_tex(lq.get_value(), 0) if abs(lq.get_value()) > 0.01 else '0'}",
                                     cfg.FONT["body"], cfg.QUOTIENT).move_to([5.3, -1.1, 0]))
    scene.play(FadeIn(dot), FadeIn(read), FadeIn(qread), run_time=0.7)
    std = note("Q = 1: E is exactly E°", cfg.WHITE, cfg.FONT["small"]).move_to([5.3, -2.1, 0])
    play_in(scene, t, 4, FadeIn(std), run_time=0.6)

    # --- 4. every tenfold rise: about −30 mV -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(std), run_time=0.3)
    a, b = plot.point(0), plot.point(1)
    run = DashedLine(a, [b[0], a[1], 0], color=cfg.QUOTIENT, stroke_width=3, dash_length=0.08)
    drop = Line([b[0], a[1], 0], b, stroke_color=cfg.VOLTAGE, stroke_width=5)
    scene.play(lq.animate.set_value(1.0), Create(run), run_time=1.4)
    scene.play(Create(drop), run_time=0.5)
    rule_up = VGroup(eq(r"Q \times 10", cfg.FONT["body"], cfg.QUOTIENT),
                     txt(f"−{step_mv} mV", cfg.FONT["body"], cfg.VOLTAGE)).arrange(RIGHT, buff=0.4).move_to([5.07, -1.95, 0])
    scene.play(FadeIn(rule_up), run_time=0.5)
    scene.play(lq.animate.set_value(-1.0), run_time=1.4)
    rule_dn = VGroup(eq(r"Q \div 10", cfg.FONT["body"], cfg.QUOTIENT),
                     txt(f"+{step_mv} mV", cfg.FONT["body"], cfg.VOLTAGE)).arrange(RIGHT, buff=0.4).move_to([5.07, -2.75, 0])
    play_in(scene, t, 5, FadeIn(rule_dn), run_time=0.5)

    # --- 5. a warning: 25 °C only -----------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    for m in (dot, read, qread):
        m.clear_updaters()
    warn = VGroup(txt(f"only at {c25} °C", cfg.FONT["body"], cfg.RED),
                  eq(r"\text{otherwise: } \frac{R\,T}{n\,F}", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.5)
    warn_box = on_panel(warn, cfg.RED)
    warn_box.move_to([0, 3.0, 0])
    scene.play(FadeOut(VGroup(short, sbox.frame)), run_time=0.4)
    scene.play(FadeIn(warn_box, shift=DOWN * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(warn[0], color=cfg.RED, scale_factor=1.05, rate_func=there_and_back)])
