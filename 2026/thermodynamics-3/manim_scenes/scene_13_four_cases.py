"""Scene 13 — Four cases, and your turn. A big schematic plot of ΔG against T:
a teal line that starts at ΔH (a rose dot on the ΔG axis) and falls with
slope −ΔS (a purple slope tag). The part below the dashed zero line glows
green: "favourable". Then four columns, one at a time, each a small
schematic ΔG(T) line coloured green where ΔG < 0 and red where ΔG > 0, built
from the signs of the real case in ``pm.CASES``: ΔH < 0, ΔS > 0 "always"
(hydrogen peroxide breaking down); ΔH > 0, ΔS < 0 "never" (oxygen → ozone);
ΔH > 0, ΔS > 0 "only when hot enough" (ice melting); ΔH < 0, ΔS < 0 "only when cold
enough" (water freezing). "Assumes ΔH and ΔS keep their signs." The
challenge: a lime kiln, CaCO₃(s) → CaO(s) + CO₂(g), ΔH = +178 kJ,
ΔS = +160 J K⁻¹ (``pm.KILN``): "above what temperature does it go?" with a
pause sign and a slow gold timer ring. The answer: T = ΔH/ΔS =
178000/160 ≈ 1100 K, boxed, "≈ 840 °C", beside a glowing kiln: "why kilns
run so hot".
"""

from manim_scenes.lesson_flow import *

K = pm.KILN

#: verdict word and colour for each case's ``name`` in the model
VERDICT = {"always": (("always",), cfg.RESULT), "never": (("never",), cfg.WARNING),
           "hot": (("only when", "hot enough"), cfg.HOT), "cold": (("only when", "cold enough"), cfg.ICE)}
EXAMPLE = {"always": ("peroxide", "breaking down"), "never": ("oxygen →", "ozone"),
           "hot": ("ice", "melting"), "cold": ("water", "freezing")}


class Scene13FourCases(Scene):
    def construct(self) -> None:
        play_scene(self)


def schematic(case: pm.Case):
    """ΔG(T) in schematic units on 0 ≤ x ≤ 1: start at sign(ΔH)·0.55, slope −sign(ΔS)."""
    h, s = float(np.sign(case.dh)), float(np.sign(case.ds))
    return lambda x: 0.55 * h - 1.0 * s * x


def signed_line(axes: Axes, f, width: float = 6) -> VGroup:
    """The line split where it crosses zero: green below, red above."""
    xs = np.linspace(0, 1, 201)
    ys = np.array([f(x) for x in xs])
    out = VGroup()
    start = 0
    for k in range(1, len(xs) + 1):
        if k == len(xs) or np.sign(ys[k]) != np.sign(ys[start]):
            seg = [axes.c2p(xs[i], ys[i]) for i in range(start, min(k + 1, len(xs)))]
            color = cfg.RESULT if ys[start] < 0 or (ys[start] == 0 and k < len(xs) and ys[k] < 0) else cfg.WARNING
            out.add(VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(seg))
            start = k
    return out


def case_panel(case: pm.Case, x: float) -> VGroup:
    """One column: the two signs, a small ΔG(T) plot, the verdict and a real example."""
    axes = plot_axes((0, 1, 0.25), (-1.2, 1.2, 0.4), x_length=2.6, y_length=2.3, at=[x, 0.15, 0],
                     x_label="T", y_label=r"\Delta G", x_color=cfg.WHITE, y_color=cfg.GIBBS, label_size=30)
    zero = DashedLine(axes.c2p(0, 0), axes.c2p(1, 0), color=cfg.WHITE, stroke_width=2, stroke_opacity=0.6,
                      dash_length=0.1)
    line = signed_line(axes, schematic(case))
    h_sign, s_sign = ("<" if case.dh < 0 else ">"), ("<" if case.ds < 0 else ">")
    signs = VGroup(eq(rf"\Delta H{h_sign}0", cfg.FONT["body"], cfg.ENTHALPY),
                   eq(rf"\Delta S{s_sign}0", cfg.FONT["body"], cfg.ENTROPY)).arrange(DOWN, buff=0.15)
    signs.move_to([x, 2.55, 0])
    word, color = VERDICT[case.name]
    verdict = lines(*word, size=cfg.FONT["body"], color=color, buff=0.1)
    verdict.move_to([x, -1.35, 0], aligned_edge=UP).shift(UP * (verdict.height / 2))
    example = lines(*EXAMPLE[case.name], size=cfg.FONT["small"], color=cfg.MUTED, buff=0.1).next_to(verdict, DOWN, buff=0.25)
    group = VGroup(axes, zero, line, VGroup(signs, verdict, example))
    group.axes, group.line, group.words, group.verdict = axes, line, group[3], verdict
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "Four cases, and your turn")

    # --- 0. ΔG against T: start at ΔH, slope −ΔS -----------------------------------------------------------------------------
    axes = plot_axes((0, 1, 0.25), (-1.2, 1.2, 0.4), x_length=8.0, y_length=4.8, at=[-0.6, -0.2, 0], x_label="T",
                     y_label=r"\Delta G", x_color=cfg.WHITE, y_color=cfg.GIBBS)
    zero = DashedLine(axes.c2p(0, 0), axes.c2p(1, 0), color=cfg.WHITE, stroke_width=2.5, stroke_opacity=0.65, dash_length=0.14)
    f = schematic(pm.MELTING)
    scene.play(FadeIn(axes), Create(zero), run_time=0.8)
    start_dot = glow_dot(axes.c2p(0, f(0)), cfg.ENTHALPY, 0.12)
    start_t = eq(r"\Delta H", cfg.FONT["section"], cfg.ENTHALPY).next_to(axes.c2p(0, f(0)), RIGHT, buff=0.3).shift(UP * 0.45)
    scene.play(FadeIn(start_dot, scale=1.4), FadeIn(start_t), run_time=0.7)
    scene.wait(1.8)
    line = signed_line(axes, f, width=8)
    scene.play(Create(line), run_time=2.0)
    slope_t = VGroup(txt("slope", cfg.FONT["body"], cfg.WHITE), eq(r"-\Delta S", cfg.FONT["section"], cfg.ENTROPY)).arrange(RIGHT, buff=0.25)
    slope_t.move_to(axes.c2p(0.78, 0.55))
    scene.play(FadeIn(slope_t, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.6)
    good = txt("below zero: favourable", cfg.FONT["body"], cfg.RESULT).move_to(axes.c2p(0.72, -0.95))
    note_s = note("schematic").move_to([5.6, 2.6, 0])
    play_in(scene, t, 1, FadeIn(good), FadeIn(note_s), run_time=0.7)

    # --- 1–3. the four cases, one panel at a time -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, note_s, run_time=0.5)
    scene.play(note_s.animate.move_to([0, 3.4, 0]), run_time=0.4)
    panels = [case_panel(c, x) for c, x in zip(pm.CASES, (-5.3, -1.75, 1.8, 5.35))]
    for k, panel in enumerate(panels):
        if k in (1, 2):
            beat(scene, t, k + 1)
        scene.play(FadeIn(panel.axes), FadeIn(panel[1]), run_time=0.4)
        scene.play(Create(panel.line), FadeIn(panel.words, shift=LEFT * 0.1), run_time=1.3)
        scene.wait(1.6 if k != 2 else 3.0)
    play_in(scene, t, 4, *[Indicate(p.verdict, scale_factor=1.05) for p in panels[2:]], run_time=0.9)

    # --- 4. your turn: the lime kiln -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    assume = note("assumes ΔH and ΔS keep their signs over the range").move_to([0, 3.0, 0])
    scene.play(FadeIn(assume), run_time=0.5)
    scene.wait(2.4)
    turn_t = txt("your turn", cfg.FONT["section"], cfg.GOLD).move_to([0, 2.2, 0])
    rxn = chem(r"CaCO_3(s) -> CaO(s) + CO_2(g)", cfg.FONT["section"]).move_to([0, 1.1, 0])
    kiln_t = txt("a lime kiln", cfg.FONT["body"], cfg.HOT).next_to(rxn, DOWN, buff=0.25)
    data = VGroup(eq([r"\Delta H", rf"= +{fx(K.dh)}\ \text{{kJ}}"], cfg.FONT["section"], cfg.WHITE),
                  eq([r"\Delta S", rf"= +{fx(K.ds)}\ \text{{J K}}^{{-1}}"], cfg.FONT["section"], cfg.WHITE)).arrange(RIGHT, buff=1.0)
    paint(data[0], {0: cfg.ENTHALPY})
    paint(data[1], {0: cfg.ENTROPY})
    data.move_to([0, -0.9, 0])
    scene.play(FadeOut(assume), FadeIn(turn_t, shift=DOWN * 0.1), run_time=0.5)
    scene.play(FadeIn(rxn), FadeIn(kiln_t), run_time=0.7)
    scene.wait(1.6)
    scene.play(FadeIn(data[0], shift=UP * 0.1), run_time=0.5)
    scene.wait(1.6)
    scene.play(FadeIn(data[1], shift=UP * 0.1), run_time=0.5)
    scene.wait(1.4)
    ask = txt("above what temperature does it go?", cfg.FONT["section"], cfg.GOLD).move_to([0, -1.95, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    pause = VGroup(*[RoundedRectangle(width=0.22, height=0.8, corner_radius=0.06, stroke_width=0, fill_color=cfg.WHITE,
                                      fill_opacity=0.9) for _ in range(2)]).arrange(RIGHT, buff=0.2)
    timer_ring = Circle(radius=0.72, stroke_color=cfg.GOLD, stroke_width=7, fill_opacity=0)
    timer = VGroup(timer_ring, pause).move_to([5.9, -3.1, 0])
    pause_t = txt("pause, and try it", cfg.FONT["small"], cfg.WHITE).next_to(timer, LEFT, buff=0.35)
    scene.play(FadeIn(timer), FadeIn(pause_t), run_time=0.5)
    hold = time_left(scene, t, 5) - 0.1
    scene.play(Uncreate(timer_ring), run_time=max(0.5, hold), rate_func=linear)

    # --- 5. the answer: about 1100 K -----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(pause), FadeOut(pause_t), FadeOut(ask), FadeOut(turn_t), run_time=0.4)
    scene.play(VGroup(rxn, kiln_t).animate.move_to([0, 2.6, 0]), data.animate.scale(0.85).move_to([0, 1.2, 0]), run_time=0.7)
    ans = eq(["T", "=", r"\frac{\Delta H}{\Delta S}", "=", rf"\frac{{{fx(K.dh * 1000)}}}{{{fx(K.ds)}}}", r"\approx",
              rf"{fx(K.t_spoken)}\ \text{{K}}"], cfg.FONT["section"], cfg.WHITE)
    paint(ans, {0: cfg.GOLD, 6: cfg.RESULT})
    ans_box = boxed(ans, cfg.RESULT).move_to([-1.2, -0.75, 0])
    scene.play(FadeIn(ans, shift=UP * 0.1), run_time=0.9)
    scene.wait(1.8)
    scene.play(Create(ans_box.frame), run_time=0.6)
    celsius = VGroup(eq(r"\approx", cfg.FONT["section"], cfg.WHITE), txt(f"{fx(K.celsius_spoken)} °C", cfg.FONT["section"], cfg.HOT))
    celsius.arrange(RIGHT, buff=0.25).next_to(ans_box, DOWN, buff=0.4)
    scene.play(FadeIn(celsius, shift=UP * 0.1), run_time=0.6)
    body = RoundedRectangle(width=2.0, height=2.3, corner_radius=0.35, stroke_color=cfg.INSULATION, stroke_width=5,
                            fill_color=cfg.PANEL, fill_opacity=1).move_to([5.0, -1.2, 0])
    mouth = RoundedRectangle(width=1.1, height=0.8, corner_radius=0.2, stroke_width=0, fill_color=cfg.FLAME,
                             fill_opacity=0.95).move_to(body.get_center() + DOWN * 0.45)
    glow = halo(1.4, cfg.FLAME, layers=6, peak_opacity=0.16).move_to(mouth)
    chimney = Rectangle(width=0.45, height=0.8, stroke_color=cfg.INSULATION, stroke_width=4, fill_color=cfg.PANEL,
                        fill_opacity=1).next_to(body, UP, buff=0).shift(RIGHT * 0.5)
    kiln = VGroup(glow, chimney, body, mouth)
    hot_t = txt("why kilns run so hot", cfg.FONT["body"], cfg.HOT).move_to([4.4, -3.25, 0])
    scene.play(FadeIn(kiln, scale=0.95), FadeIn(hot_t), run_time=0.8)
    finish(scene, t, fill=lambda left: [glow.animate(rate_func=there_and_back).scale(1.15)])
