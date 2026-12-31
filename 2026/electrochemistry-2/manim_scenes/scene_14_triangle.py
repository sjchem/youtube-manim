"""Scene 14 — One drive, three faces.

A chip "Daniell cell · E° = 1.10 V · n = 2 · 25 °C". One line, written large:
log K = (2 × 1.10)/0.05916 ≈ 37.2 (``pm.DANIELL.log_k``), then K ≈ 1.5 × 10³⁷,
boxed. The hero: a ``LogRuler`` of powers of ten (10⁰ … 10³⁸) whose bar grows,
one tick per factor of ten, to 37.2; above it the number written out — a one and
thirty-seven zeros. A small "1.10 V" chip beside the huge "10³⁷": a modest
voltage, an overwhelming preference ("[Zn²⁺] : [Cu²⁺] at equilibrium"). Then the
triangle: ΔG° at the top, E° bottom left, K bottom right; its edges carry
ΔG° = −nFE°, ΔG° = −RT ln K and E° = (RT/nF) ln K. Last: the corners take
their names (energy · voltage · equilibrium); E° lights, and the light runs along
both edges to the other two: "measure one, know the other two".
"""

from manim_scenes.lesson_flow import *


class Scene14Triangle(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "One drive, three faces")
    D, S = pm.DANIELL, pm.NERNST_SHOWN
    c25 = int(round(pm.T_STD - 273.15))

    # --- 0. log K = 2 × 1.10 / 0.05916 -----------------------------------------------------------------------------------------
    given = chip(f"Daniell cell · E° = {rd.volts(D.e_cell)} · n = {D.n} · {c25} °C", cfg.VOLTAGE, cfg.FONT["body"])
    given.move_to([0, 2.4, 0])
    scene.play(FadeIn(given, scale=1.04), run_time=0.8)
    logk = eq([r"\log K", "=", rf"\frac{{{D.n} \times {rd.fixed(D.e_cell, 2)}}}{{{rd.fixed(S, 5)}}}",
               r"\approx", rd.fixed(round(D.log_k, 1), 1)], cfg.FONT["title"])
    paint(logk, {0: cfg.BALANCED, 4: cfg.BALANCED})
    logk[2][0].set_color(cfg.ELECTRON)
    logk[2][2:6].set_color(cfg.VOLTAGE)
    logk.move_to([0, 0.1, 0])
    scene.wait(1.0)
    scene.play(Write(logk[:3]), run_time=1.8)
    play_in(scene, t, 1, Indicate(logk[2], color=cfg.WHITE, scale_factor=1.05), run_time=0.8)

    # --- 1. ≈ 37.2 → K ≈ 1.5 × 10³⁷, boxed ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(Write(logk[3:]), run_time=0.9)
    k_line = eq([r"K", r"\approx", rf"{rd.fixed(round(D.k_mantissa, 1), 1)} \times 10^{{{D.k_exponent}}}"],
                cfg.FONT["title"], cfg.BALANCED).next_to(logk, DOWN, buff=0.7)
    scene.wait(0.6)
    scene.play(Write(k_line), run_time=1.2)
    k_box = boxed(k_line, cfg.RESULT)
    play_in(scene, t, 2, Create(k_box.frame), run_time=0.7)

    # --- 2. a ruler of 37 powers of ten; a modest voltage, an overwhelming preference -----------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(given, logk)), run_time=0.4)
    scene.play(VGroup(k_line, k_box.frame).animate.scale(0.8).move_to([3.6, 2.7, 0]), run_time=0.6)
    ruler = LogRuler(D.log_k, top=D.k_exponent + 1, at=[0, -1.3, 0], width=12.4)
    each = note("each tick: × 10").next_to(ruler.x(0), DOWN, buff=0.75).align_to(ruler.x(0), LEFT)
    scene.play(FadeIn(ruler), FadeIn(each), run_time=0.8)
    scene.play(ruler.fill.to(ruler, 1.0, rate_func=linear), run_time=4.0)
    digits = txt("1" + "0" * D.k_exponent, cfg.FONT["tiny"], cfg.BALANCED)
    fit_width(digits, 12.0)
    digits.move_to([0, -0.2, 0])
    zeros = txt(f"a one and {D.k_exponent} zeros", cfg.FONT["small"], cfg.MUTED).next_to(digits, UP, buff=0.25)
    scene.play(FadeIn(digits, shift=UP * 0.1), FadeIn(zeros), run_time=0.8)
    scene.wait(1.0)
    modest = chip(rd.volts(D.e_cell), cfg.VOLTAGE, cfg.FONT["body"]).move_to([-4.8, 2.5, 0])
    arrow = Arrow([-3.6, 2.5, 0], [-1.6, 2.5, 0], buff=0, color=cfg.MUTED, stroke_width=5)
    huge = eq(rf"10^{{{D.k_exponent}}}", cfg.FONT["hero"], cfg.BALANCED).next_to(arrow, RIGHT, buff=0.3)
    scene.play(FadeIn(modest), run_time=0.5)
    scene.play(GrowArrow(arrow), FadeIn(huge, scale=0.6), run_time=0.9)
    ratio = eq([r"[\mathrm{Zn^{2+}}]", ":", r"[\mathrm{Cu^{2+}}]"], cfg.FONT["body"]).move_to([-3.0, 1.2, 0])
    paint(ratio, {0: cfg.ZINC_ION, 2: cfg.COPPER_ION})
    at_eq = note("at equilibrium").next_to(ratio, RIGHT, buff=0.35)
    play_in(scene, t, 3, FadeIn(ratio), FadeIn(at_eq), run_time=0.7)

    # --- 3. the triangle ΔG° — E° — K ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    ruler.bar.clear_updaters()
    clear(scene, run_time=0.5)
    top, left, right = np.array([0, 2.25, 0]), np.array([-4.0, -1.75, 0]), np.array([4.0, -1.75, 0])
    edges = VGroup(Line(top, left), Line(top, right), Line(left, right)).set_stroke(cfg.MUTED, 4)

    def corner(tex: str, color: str, at) -> VGroup:
        c = Circle(radius=0.78, stroke_color=color, stroke_width=5, fill_color=cfg.PANEL_2, fill_opacity=1).move_to(at)
        label = eq(tex, cfg.FONT["section"], color)
        if label.width > 1.2:
            label.scale_to_fit_width(1.2)
        return VGroup(c, label.move_to(at))

    g_node = corner(r"\Delta G^\circ", cfg.GIBBS, top)
    e_node = corner(r"E^\circ", cfg.VOLTAGE, left)
    k_node = corner(r"K", cfg.BALANCED, right)
    nodes = VGroup(g_node, e_node, k_node)
    ge = eq(r"\Delta G^\circ = -nFE^\circ", cfg.FONT["label"]).move_to([-4.5, 0.55, 0])
    gk = eq(r"\Delta G^\circ = -RT\ln K", cfg.FONT["label"]).move_to([4.6, 0.55, 0])
    ek = eq(r"E^\circ = \frac{RT}{nF}\ln K", cfg.FONT["label"]).move_to([0, -2.9, 0])
    scene.play(Create(edges), FadeIn(nodes), run_time=1.0)
    scene.play(FadeIn(ge, shift=RIGHT * 0.1), run_time=0.7)
    scene.wait(0.8)
    scene.play(FadeIn(gk, shift=LEFT * 0.1), run_time=0.7)
    scene.wait(0.8)
    play_in(scene, t, 4, FadeIn(ek, shift=UP * 0.1), run_time=0.7)

    # --- 4. three views of one drive: measure one, know the other two ------------------------------------------------------
    beat(scene, t, 4)
    names = VGroup(txt("energy", cfg.FONT["small"], cfg.GIBBS).next_to(g_node, RIGHT, buff=0.35),
                   txt("voltage", cfg.FONT["small"], cfg.VOLTAGE).next_to(e_node, DOWN, buff=0.25),
                   txt("equilibrium", cfg.FONT["small"], cfg.BALANCED).next_to(k_node, DOWN, buff=0.25))
    scene.play(FadeIn(names), run_time=0.7)
    scene.play(Flash(e_node.get_center(), color=cfg.VOLTAGE, flash_radius=1.0), Indicate(e_node[1], color=cfg.WHITE),
               run_time=0.8)
    run_a = edges[0].copy().set_stroke(cfg.GOLD, 8).reverse_direction()
    run_b = edges[2].copy().set_stroke(cfg.GOLD, 8)
    scene.play(ShowPassingFlash(run_a, time_width=0.6), ShowPassingFlash(run_b, time_width=0.6), run_time=1.1)
    scene.play(Flash(g_node.get_center(), color=cfg.GIBBS, flash_radius=1.0), Indicate(g_node[1], color=cfg.WHITE),
               Flash(k_node.get_center(), color=cfg.BALANCED, flash_radius=1.0), Indicate(k_node[1], color=cfg.WHITE),
               run_time=0.8)
    motto = txt("measure one, know the other two", cfg.FONT["body"], cfg.GOLD).move_to([0, 3.58, 0])
    scene.play(FadeIn(motto, shift=DOWN * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [ShowPassingFlash(edges.copy().set_stroke(cfg.GOLD, 6), time_width=0.4)])
