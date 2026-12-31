"""Scene 11 — The carbon monoxide puzzle, solved. The projected 3D carbon
map from scene 01 returns (floors C + O₂, CO + ½O₂, CO₂; scale ∝ kJ,
``CARBON``). First journey: a rose arrow drops from C + O₂ to CO₂, tagged
−393.5 kJ. Second journey: from CO + ½O₂ to CO₂, tagged −283.0 kJ. Both
land on CO₂ (the floor glows); the long drop = ? + the short drop (words on
the right); the missing arrow C → CO appears tagged "?". A 2-second ring
for the prediction. On a clean screen: ? = −393.5 − (−283.0), then
a scaled down-and-up route shows why the short drop is reversed. The
result ΔH = −110.5 kJ/mol is boxed. Last: three chips — never ran it cleanly; the
route is an accounting tool; shared endpoints make it work.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.scene_01_puzzle import carbon_map

C = pm.CARBON


class Scene11Solved(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "The carbon monoxide puzzle, solved")

    # --- 0. back to the puzzle ---------------------------------------------------------------------------------------------
    stage, energy = carbon_map([-2.3, 0.15, 0])
    show(scene, stage, 1.0)
    target = VGroup(txt("want:", cfg.FONT["body"], cfg.WHITE), chem(r"C + \tfrac12 O_2 -> CO", cfg.FONT["body"], cfg.GREEN))
    target.arrange(DOWN, buff=0.2).move_to([4.9, 2.2, 0])
    fit_width(target, 4.4)
    play_in(scene, t, 1, FadeIn(target, shift=DOWN * 0.1), *stage.turn(yaw=0.55), run_time=1.0)

    # --- 1. first journey: graphite → CO₂ ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    long_drop = energy.drop(-1.2, 0.0, C.burn_graphite, cfg.DOWNHILL)
    long_tag = Tag(eq(rd.kj_tex(C.burn_graphite), cfg.FONT["body"], cfg.DOWNHILL),
                   energy.point(-1.2, C.burn_graphite * 0.8, 0.6), offset=(-1.35, 0, 0))
    hidden(long_drop, long_tag)
    stage.add_overlay(long_drop, long_tag)
    scene.play(stage.fade(long_drop, 1.0), run_time=1.0)
    scene.play(stage.fade(long_tag, 1.0), run_time=0.6)
    play_in(scene, t, 2, Wait(), run_time=0.3)

    # --- 2. second journey: CO → CO₂ ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    short_drop = energy.drop(1.3, C.missing, C.burn_graphite, cfg.DOWNHILL)
    short_tag = Tag(eq(rd.kj_tex(C.burn_co), cfg.FONT["body"], cfg.DOWNHILL),
                    energy.point(1.3, (C.missing + C.burn_graphite) / 2, 0.6), offset=(1.35, 0, 0))
    hidden(short_drop, short_tag)
    stage.add_overlay(short_drop, short_tag)
    scene.play(stage.fade(short_drop, 1.0), run_time=1.0)
    play_in(scene, t, 3, stage.fade(short_tag, 1.0), run_time=0.6)

    # --- 3. same floor: long = ? + short --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    same = VGroup(txt("both end on", cfg.FONT["body"], cfg.WHITE), chem("CO_2", cfg.FONT["section"], cfg.ENTHALPY))
    same.arrange(RIGHT, buff=0.3).move_to([4.9, 1.1, 0])
    scene.play(FadeIn(same, shift=UP * 0.1), Indicate(energy.tags[-1].content, color=cfg.WHITE), run_time=0.9)
    scene.wait(2.4)
    unknown = energy.drop(0.1, 0.0, C.missing, cfg.GOLD)
    unknown_tag = Tag(eq("?", cfg.FONT["section"], cfg.GOLD), energy.point(0.1, C.missing / 2, 0.6), offset=(0.45, 0, 0))
    hidden(unknown, unknown_tag)
    stage.add_overlay(unknown, unknown_tag)
    sum_words = VGroup(txt("long drop =", cfg.FONT["body"], cfg.DOWNHILL), txt("? + short drop", cfg.FONT["body"], cfg.GOLD))
    sum_words.arrange(DOWN, buff=0.2).move_to([4.9, -0.6, 0])
    scene.play(stage.fade(unknown, 1.0), stage.fade(unknown_tag, 1.0), run_time=1.0)
    play_in(scene, t, 4, FadeIn(sum_words, shift=UP * 0.1), run_time=0.7)

    # --- 4. predict -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    countdown(scene, [4.9, -2.3, 0], 2)

    # --- 5. subtract ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.5, FadeOut(target), FadeOut(same), FadeOut(sum_words))
    calc = paint(eq(["?", "=", rf"({fx(C.burn_graphite, 1)})", "-", rf"({fx(C.burn_co, 1)})"], cfg.FONT["hero"]),
                 {0: cfg.GOLD, 2: cfg.DOWNHILL, 4: cfg.DOWNHILL}).move_to([0, 1.4, 0])
    fit_width(calc, 12.4)
    scene.play(Write(calc), run_time=1.6)
    # Subtracting the second reaction means following its arrow backward.
    origin = np.array([-3.5, 0.4, 0])
    full_drop = 2.65
    bottom = origin + DOWN * full_drop
    turn = bottom + RIGHT * 1.9
    upper = turn + UP * (full_drop * C.burn_co / C.burn_graphite)
    down = Arrow(origin, bottom, buff=0, color=cfg.DOWNHILL, stroke_width=7)
    across = DashedLine(bottom, turn, color=cfg.MUTED, stroke_width=2)
    up = Arrow(turn, upper, buff=0, color=cfg.GOLD, stroke_width=7)
    reverse = txt("reverse the short drop", cfg.FONT["body"], cfg.GOLD).move_to([3.1, -0.85, 0])
    scene.play(GrowArrow(down), run_time=0.65)
    scene.play(Create(across), GrowArrow(up), FadeIn(reverse, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.7)
    scene.play(FadeOut(VGroup(down, across, up, reverse)), run_time=0.35)
    answer = boxed(eq(rf"\Delta H={rd.kj_tex(C.missing)}\ \mathrm{{mol^{{-1}}}}", cfg.FONT["hero"], cfg.GREEN), cfg.GREEN)
    answer.move_to([0, -0.9, 0])
    fit_width(answer, 12.0)
    scene.play(FadeIn(answer, scale=1.05), run_time=0.8)
    target2 = chem(r"C(graphite) + \tfrac12 O_2 -> CO", cfg.FONT["body"], cfg.WHITE).move_to([0, -2.7, 0])
    play_in(scene, t, 6, FadeIn(target2, shift=UP * 0.1), run_time=0.6)

    # --- 6. an accounting tool ----------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    chips = VGroup(chip("never ran it cleanly", cfg.GREEN, cfg.FONT["section"]),
                   chip("the route: an accounting tool", cfg.GOLD, cfg.FONT["section"]),
                   chip("shared endpoints make it work", cfg.ENTHALPY, cfg.FONT["section"])).arrange(DOWN, buff=0.55)
    fit_width(chips, 12.4)
    for c in chips:
        scene.play(FadeIn(c, shift=UP * 0.1), run_time=0.6)
        scene.wait(2.4)
    finish(scene, t, fill=lambda left: [Indicate(chips[-1], color=cfg.WHITE, scale_factor=1.03)])
