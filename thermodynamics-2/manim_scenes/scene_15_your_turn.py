"""Scene 15 — Your turn. Given: CO + ½O₂ → CO₂, ΔH = −283.0 kJ/mol
(``CO_BURN``). Asked: 2CO₂ → 2CO + O₂, ΔH = ? (``CHALLENGE``), with a
"pause and try it" chip and a 5-second ring. The answer in two moves, each
an arrow on a small level diagram: reverse (the purple arrow points up,
+283.0) and double (twice as tall, +566.0 kJ), boxed. Last: "uphill —
splitting CO₂ needs a steady energy supply".
"""

from manim_scenes.lesson_flow import *

G = pm.CO_BURN
Q = pm.CHALLENGE


class Scene15YourTurn(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "Your turn")

    # --- 0. the given -----------------------------------------------------------------------------------------------------
    given = VGroup(chem(r"CO + \tfrac12 O_2 -> CO_2", cfg.FONT["section"]), eq(dh_tex(G.dh), cfg.FONT["section"], cfg.DOWNHILL))
    given.arrange(RIGHT, buff=0.8).move_to([0, 1.6, 0])
    fit_width(given, 12.4)
    scene.play(FadeIn(given, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 1, Wait(), run_time=0.3)

    # --- 1. the question; pause ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ask = VGroup(chem(r"2CO_2 -> 2CO + O_2", cfg.FONT["title"], cfg.WHITE), eq(r"\Delta H=\,?", cfg.FONT["title"], cfg.GOLD))
    ask.arrange(RIGHT, buff=0.8).move_to([0, -0.5, 0])
    fit_width(ask, 12.4)
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.8)
    scene.wait(3.2)
    pause = chip("pause and try it", cfg.GOLD, cfg.FONT["body"]).move_to([-3.0, -2.4, 0])
    scene.play(FadeIn(pause), run_time=0.5)
    countdown(scene, [2.4, -2.4, 0], 5)

    # --- 2. reverse, then double ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    lv = Levels(y0=-2.6, scale=5.2 / Q.dh)
    low = lv.bar(0.0, -6.4, -1.0, cfg.ENTHALPY)
    low_tag = chem("2CO_2", cfg.FONT["body"], cfg.ENTHALPY).next_to(low, DOWN, buff=0.15).align_to(low, LEFT)
    one = lv.bar(-G.dh, -6.4, -3.6, cfg.MUTED, width=4)
    two = lv.bar(Q.dh, -6.4, -1.0, cfg.GREEN)
    two_tag = chem("2CO + O_2", cfg.FONT["body"], cfg.GREEN).next_to(two, UP, buff=0.15).align_to(two, LEFT)
    scene.play(Create(low), FadeIn(low_tag), run_time=0.6)
    rev = lv.arrow(0.0, -G.dh, -5.0, cfg.UPHILL)
    rev_val = eq(rd.kj_tex(G.reversed().dh), cfg.FONT["body"], cfg.UPHILL).next_to(rev.body, RIGHT, buff=0.15)
    step1 = VGroup(txt("reverse:", cfg.FONT["body"], cfg.WHITE), txt("the sign flips", cfg.FONT["body"], cfg.UPHILL))
    step1.arrange(RIGHT, buff=0.25).move_to([3.4, 1.6, 0])
    scene.play(rev.grow_in(run_time=1.0), Create(one), FadeIn(rev_val), FadeIn(step1))
    scene.wait(1.2)
    dbl = lv.arrow(0.0, Q.dh, -2.0, cfg.UPHILL)
    step2 = VGroup(txt("double:", cfg.FONT["body"], cfg.WHITE), txt("the size doubles", cfg.FONT["body"], cfg.UPHILL))
    step2.arrange(RIGHT, buff=0.25).move_to([3.4, 0.5, 0])
    scene.play(dbl.grow_in(run_time=1.2), Create(two), FadeIn(two_tag), FadeIn(step2))
    answer = boxed(eq(dh_tex(Q.dh), cfg.FONT["title"], cfg.UPHILL), cfg.GREEN).move_to([3.4, -1.0, 0])
    play_in(scene, t, 3, FadeIn(answer, scale=1.05), run_time=0.7)

    # --- 3. uphill ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    uphill = VGroup(txt("uphill:", cfg.FONT["body"], cfg.UPHILL), txt("needs a steady energy supply", cfg.FONT["body"], cfg.WHITE))
    uphill.arrange(DOWN, buff=0.2).move_to([3.4, -2.7, 0])
    scene.play(FadeIn(uphill, shift=UP * 0.1), run_time=0.6)
    for a in (rev, dbl):
        a.clear_updaters()
    finish(scene, t, fill=lambda left: [Indicate(answer, color=cfg.WHITE, scale_factor=1.03)])
