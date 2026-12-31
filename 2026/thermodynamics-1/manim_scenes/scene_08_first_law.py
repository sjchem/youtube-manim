"""Scene 08 — The first law: keep the account. The law writes itself large,
each term in its colour: ΔU (gold) = q (orange) + w (blue). Three spaced captions name the pieces in words. The sign rule on its own screen: a teal system box with a
green arrow in (+) and a rose arrow out (−), then four chips (heat absorbed
q > 0, heat lost q < 0, gas compressed w > 0, gas expands w < 0). Worked
example 1 (``ABSORB``): the gold account tank with an orange arrow in
labelled +100 J and a blue arrow out labelled 40 J of work, "what happens to
U?" with a countdown; a pulse marks each transfer and the balance rises,
then settles at the net gain. One line confirms
+100 − 40 = +60, boxed ΔU = +60 J. Worked example 2 (``ADIABATIC_PUSH``):
the same tank, the orange door crossed out (q = 0) and a blue arrow in
(+60 J); the tank rises by the same amount — same change, different
transfer. The law is named: the first law of thermodynamics, energy
conservation for a system — every change accounted for.
"""

from manim_scenes.lesson_flow import *

A, B = pm.ABSORB, pm.ADIABATIC_PUSH
LAW = [r"\Delta U", r"\quad=\quad", "q", r"\quad+\quad", "w"]
COLORS = {0: cfg.U_COLOR, 2: cfg.HEAT, 4: cfg.WORK}
BASE = 0.3
PER_J = 0.0042        # tank level per joule (the 60 J rise is a quarter of the tank)


class Scene08FirstLaw(Scene):
    def construct(self) -> None:
        play_scene(self)


def law(size=None) -> MathTex:
    return paint(eq(LAW, size or cfg.FONT["hero"] * 1.2), COLORS)


def account_screen(scene: Scene, q: float, w: float, q_label: str, w_label: str) -> SimpleNamespace:
    tank = AccountTank(at=[0.0, -0.5, 0], width=2.0, height=3.6, level=BASE)
    q_arrow = flow_arrow([-5.2, 0.2, 0], [-1.25, 0.2, 0], cfg.HEAT) if q > 0 else None
    if w > 0:
        w_arrow = flow_arrow([5.2, -1.2, 0], [1.25, -1.2, 0], cfg.WORK)
    else:
        w_arrow = flow_arrow([1.25, -1.2, 0], [5.2, -1.2, 0], cfg.WORK)
    q_tag = eq(q_label, cfg.FONT["section"], cfg.HEAT).move_to([-3.3, 1.0, 0])
    w_tag = eq(w_label, cfg.FONT["section"], cfg.WORK).move_to([3.3, -0.4, 0])
    return SimpleNamespace(tank=tank, q_arrow=q_arrow, w_arrow=w_arrow, q_tag=q_tag, w_tag=w_tag)


def transfer_pulse(flow: VGroup, color: str) -> Animation:
    """Show transfer direction along the existing arrow during the tally."""
    start, end = flow.arrow.tail(), flow.arrow.tip()
    pulse = Dot(start, radius=0.105, fill_color=mu.mix(color, cfg.WHITE, 0.65), stroke_width=0)

    def travel(mob: Dot, alpha: float) -> None:
        mob.move_to(interpolate(start, end, alpha))
        mob.set_fill(opacity=min(1.0, 7 * alpha, 7 * (1 - alpha)))

    return UpdateFromAlphaFunc(pulse, travel, remover=True, rate_func=linear)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "The first law: keep the account")

    # --- 0. the rule --------------------------------------------------------------------------------------------------
    rule = law().move_to([0, 0.6, 0])
    scene.play(Write(rule), run_time=2.0)
    play_in(scene, t, 1, rule.animate.shift(UP * 1.0), run_time=0.8)

    # --- 1. in words ------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    terms = [
        ("change in\ninternal energy", 0, cfg.U_COLOR, -4.6),
        ("heat added\nto the system", 2, cfg.HEAT, 0),
        ("work done\non the system", 4, cfg.WORK, 4.6),
    ]
    for words_, index, color, x in terms:
        label = txt(words_, cfg.FONT["small"], color).move_to([x, -0.55, 0])
        link = Line(rule[index].get_bottom() + DOWN * 0.12, label.get_top() + UP * 0.17,
                    stroke_color=color, stroke_width=2.5, stroke_opacity=0.7)
        scene.play(Create(link), FadeIn(label, shift=UP * 0.1), run_time=0.7)
        scene.wait(0.9)
    play_in(scene, t, 2, Indicate(rule, color=cfg.WHITE, scale_factor=1.03), run_time=1.0)

    # --- 2. signs follow the energy --------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    box = RoundedRectangle(width=4.0, height=3.0, corner_radius=0.3, stroke_color=cfg.BOUNDARY, stroke_width=6,
                           fill_color=cfg.PANEL, fill_opacity=0.6).move_to([0, -0.2, 0])
    name = txt("system", cfg.FONT["body"], cfg.BOUNDARY).move_to(box)
    inward = flow_arrow([-6.0, 0.4, 0], [-2.2, 0.4, 0], cfg.GREEN)
    outward = flow_arrow([2.2, -0.8, 0], [6.0, -0.8, 0], cfg.ROSE)
    plus = txt("in: +", cfg.FONT["title"], cfg.GREEN).move_to([-4.1, 1.45, 0])
    minus = txt("out: −", cfg.FONT["title"], cfg.ROSE).move_to([4.1, 0.25, 0])
    scene.play(Create(box), FadeIn(name), run_time=0.7)
    scene.play(FadeIn(inward, shift=RIGHT * 0.3), FadeIn(plus), run_time=0.8)
    scene.wait(1.2)
    play_in(scene, t, 3, FadeIn(outward, shift=RIGHT * 0.3), FadeIn(minus), run_time=0.8)

    # --- 3. the four cases ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    cases = [("heat absorbed", r"q>0", cfg.HEAT), ("heat lost", r"q<0", cfg.HEAT),
             ("gas compressed", r"w>0", cfg.WORK), ("gas expands", r"w<0", cfg.WORK)]
    cells = VGroup()
    for text, latex, color in cases:
        cell = VGroup(txt(text, cfg.FONT["body"], cfg.WHITE), eq(latex, cfg.FONT["title"], color)).arrange(DOWN, buff=0.3)
        cells.add(on_panel(cell, color, 0.4, 0.9))
    for c in cells:
        c.back.stretch_to_fit_width(5.6)
    cells.arrange_in_grid(rows=2, cols=2, buff=(0.6, 0.5)).move_to([0, -0.2, 0])
    for c in cells:
        scene.play(FadeIn(c, shift=UP * 0.1), run_time=0.6)
        scene.wait(1.75)
    beat(scene, t, 4)

    # --- 4. worked example 1: 100 J in, 40 J out ------------------------------------------------------------------------------
    clear(scene, run_time=0.5)
    s1 = account_screen(scene, A.q, A.w, rf"q={rd.joules_tex(A.q)}", rf"w={rd.joules_tex(A.w)}")
    scene.play(FadeIn(s1.tank), run_time=0.6)
    old = s1.tank.mark()
    scene.add(old)
    scene.play(FadeIn(s1.q_arrow, shift=RIGHT * 0.3), FadeIn(s1.q_tag), run_time=0.8)
    scene.wait(1.6)
    scene.play(FadeIn(s1.w_arrow, shift=RIGHT * 0.3), FadeIn(s1.w_tag), run_time=0.8)
    ask = result_label("what happens to U?", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.0, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 5) - 3.2)
    countdown(scene, [3.6, 2.0, 0], 3)

    # --- 5. one hundred in, forty out, sixty stays -------------------------------------------------------------------------------
    beat(scene, t, 5)
    # Tally the two transfers in sequence as the narration counts them.
    scene.play(FadeOut(ask), transfer_pulse(s1.q_arrow, cfg.HEAT), s1.tank.to(BASE + PER_J * A.q), run_time=1.15)
    scene.play(transfer_pulse(s1.w_arrow, cfg.WORK), s1.tank.to(BASE + PER_J * A.du), run_time=1.0)
    sum_line = eq(rf"{rd.joules_tex(A.q, False)}-{rd.joules_tex(-A.w, False)}={rd.joules_tex(A.du)}", cfg.FONT["section"],
                  cfg.WHITE).move_to([0, 3.0, 0])
    scene.play(FadeIn(sum_line, shift=DOWN * 0.1), run_time=0.6)
    result = boxed(eq(rf"\Delta U={rd.joules_tex(A.du)}", cfg.FONT["title"], cfg.U_COLOR)).move_to([4.0, 1.4, 0])
    play_in(scene, t, 6, FadeIn(result, scale=1.05), run_time=0.7)

    # --- 6. worked example 2: insulated push, same change ------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    s2 = account_screen(scene, B.q, B.w, r"q=0", rf"w={rd.joules_tex(B.w)}")
    scene.play(FadeIn(s2.tank), run_time=0.5)
    old2 = s2.tank.mark()
    scene.add(old2)
    blocked = flow_arrow([-5.2, 0.2, 0], [-1.25, 0.2, 0], cfg.HEAT)
    blocked.set_opacity(0.3)
    no = cross_mark(0.4).move_to([-3.2, 0.2, 0])
    scene.play(FadeIn(blocked), FadeIn(s2.q_tag), run_time=0.6)
    scene.play(Create(no), run_time=0.4)
    scene.play(FadeIn(s2.w_arrow, shift=LEFT * 0.3), FadeIn(s2.w_tag), run_time=0.8)
    scene.play(transfer_pulse(s2.w_arrow, cfg.WORK), s2.tank.to(BASE + PER_J * B.du), run_time=1.6)
    same = boxed(eq(rf"\Delta U={rd.joules_tex(B.du)}", cfg.FONT["title"], cfg.U_COLOR)).move_to([4.0, 1.6, 0])
    scene.play(FadeIn(same, scale=1.05), run_time=0.6)
    diff = txt("same change, different transfer", cfg.FONT["body"], cfg.RESULT).move_to([0, 3.0, 0])
    play_in(scene, t, 7, FadeIn(diff, shift=DOWN * 0.1), run_time=0.6)

    # --- 7. the first law of thermodynamics -------------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    title = result_label("the first law of thermodynamics", cfg.GOLD, cfg.FONT["title"]).move_to([0, 2.5, 0])
    fit_width(title, 13.0)
    big = boxed(law(cfg.FONT["hero"]), cfg.RESULT).move_to([0, 0.6, 0])
    lines = VGroup(txt("energy conservation for a system", cfg.FONT["body"], cfg.WHITE),
                   txt("every change accounted for", cfg.FONT["body"], cfg.RESULT)).arrange(DOWN, buff=0.25)
    lines.move_to([0, -1.9, 0])
    scene.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.7)
    scene.play(FadeIn(big, scale=1.05), run_time=0.8)
    scene.wait(1.4)
    scene.play(FadeIn(lines[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(2.0)
    scene.play(FadeIn(lines[1], shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(big.body, color=cfg.WHITE, scale_factor=1.03)])
