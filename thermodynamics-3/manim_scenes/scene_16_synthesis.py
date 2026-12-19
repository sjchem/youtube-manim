"""Scene 16 — The three laws and the arrow of time. "The whole story", then
the synthesis table from ``pm.SYNTHESIS``, one row per beat: the first law,
ΔU = q + w (gold); the second law, ΔS_total ≥ 0 (purple); the third law,
S(0 K) = 0 (ice blue); and Gibbs energy, ΔG = ΔH − TΔS (teal). Then a row of four
small projected 3D tiles replay the film's examples one by one: the glass
shattering, the coffee cooling, the ice melting, the gas spreading: "each
runs the way that multiplies the arrangements". The arrow of time: "one
particle: the film runs either way" (⇄), then three boxes of molecules along
a long gold arrow, from bunched to spread out: "countless particles: one
way, overwhelmingly". The close: "energy is conserved · the ways it is spread
keep growing", then the Data Alchemist subscribe card.
"""

from manim_scenes.lesson_flow import *

S, E = pm.SHATTER, pm.EXPANSION
NAMES = ("the first law", "the second law", "the third law", "Gibbs energy")
COLORS = (cfg.U_COLOR, cfg.ENTROPY, cfg.ICE, cfg.GIBBS)


class Scene16Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "The three laws and the arrow of time")

    # --- 0–3. the synthesis table -----------------------------------------------------------------------------------------------
    story = txt("the whole story", cfg.FONT["section"], cfg.GOLD).move_to([0, 2.45, 0])
    play_in(scene, t, 1, FadeIn(story, shift=DOWN * 0.1), run_time=0.7)
    rows = VGroup()
    for (phrase, law), name, color in zip(pm.SYNTHESIS, NAMES, COLORS):
        row = VGroup(txt(name, cfg.FONT["body"], color), eq(law, cfg.FONT["section"], cfg.WHITE),
                     txt(phrase, cfg.FONT["small"], cfg.MUTED))
        rows.add(row)
    for k, row in enumerate(rows):
        y = 1.45 - 1.4 * k
        VGroup(row[0], row[2]).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([-6.6, y, 0], aligned_edge=LEFT)
        row[1].move_to([3.0, y, 0])
    for k, row in enumerate(rows):
        if k < 3:
            beat(scene, t, k + 1)
        if k == 0:
            scene.play(FadeOut(story), run_time=0.4)
        scene.play(FadeIn(row[0], shift=RIGHT * 0.1), run_time=0.5)
        scene.play(FadeIn(row[1], shift=UP * 0.1), FadeIn(row[2]), run_time=0.7)
        scene.wait(2.2 if k != 2 else 4.0)
    play_in(scene, t, 4, Indicate(rows[1][1], color=cfg.ENTROPY, scale_factor=1.05), run_time=1.0)

    # --- 4. look again: four examples --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    glass, gl = glass_stage(at=[-5.35, 0.55, 0], zoom=0.5, yaw=0.35, pitch=0.3)
    cup, cf = coffee_stage(at=[-1.8, 0.4, 0], zoom=0.66, yaw=0.3, pitch=0.3)
    ice, ic = ice_stage(at=[1.8, 0.5, 0], zoom=0.78)
    gas, gs = gas_box_stage(at=[5.35, 0.3, 0], zoom=0.7)
    gs.wall.presence = 0.0
    gs.time.value = E.confined
    tiles = ((glass, gl.time, S.total, "shattered glass"), (cup, cf.clock, 3.0, "cooling coffee"),
             (ice, ic.melt, 0.85, "melting ice"), (gas, gs.time, E.confined + 6.0, "spreading gas"))
    labels = []
    for stage, knob, end, label in tiles:
        tag = txt(label, cfg.FONT["small"], cfg.WHITE).move_to([stage.anchor.get_center()[0], -1.45, 0])
        labels.append(tag)
        show(scene, stage, 0.4, FadeIn(tag))
        scene.play(knob.to(stage, end, rate_func=linear if stage is not glass else rate_functions.ease_in_quad),
                   run_time=1.6)
    each = txt("each runs the way that multiplies the arrangements", cfg.FONT["body"], cfg.GOLD).move_to([0, -2.7, 0])
    play_in(scene, t, 5, FadeIn(each, shift=DOWN * 0.1), run_time=0.8)

    # --- 5. the arrow of time ---------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    for stage in (glass, cup, ice):
        hide(scene, stage, 0.01)
    hide(scene, gas, 0.4, *[FadeOut(m) for m in (*labels, each)])
    one = VGroup(txt("one particle:", cfg.FONT["body"], cfg.WHITE), eq(r"\rightleftarrows", cfg.FONT["section"], cfg.CYAN),
                 txt("runs either way", cfg.FONT["body"], cfg.MUTED)).arrange(RIGHT, buff=0.3).move_to([0, 2.95, 0])
    scene.play(FadeIn(one, shift=DOWN * 0.1), run_time=0.7)
    scene.wait(1.8)
    boxes = [MiniBox("expand", at=[x, 0.55, 0], size=2.5, n=22, seed=30 + k) for k, x in enumerate((-4.2, 0.0, 4.2))]
    for box, v in zip(boxes, (0.0, 0.45, 1.0)):
        box.knob.value = v
    arrow = VecArrow(np.array([-5.8, -1.55, 0]), np.array([5.9, -1.55, 0]), cfg.GOLD, width=0.12, tip_len=0.42)
    time_t = txt("the arrow of time", cfg.FONT["section"], cfg.GOLD).move_to([0, -2.4, 0])
    many = txt("countless particles: one way, overwhelmingly", cfg.FONT["body"], cfg.WHITE).move_to([0, -3.25, 0])
    for box in boxes:
        scene.add(box)
    scene.play(*[FadeIn(b.frame) for b in boxes], run_time=0.6)
    scene.add(arrow)
    scene.play(arrow.grow_in(), run_time=1.2)
    scene.play(FadeIn(many, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.4)
    play_in(scene, t, 6, FadeIn(time_t, scale=1.05), run_time=0.8)

    # --- 6. the close ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    for box in boxes:
        box.clear_updaters()
    arrow.clear_updaters()
    clear(scene, run_time=0.5)
    close = VGroup(txt("energy is conserved", cfg.FONT["section"], cfg.GOLD),
                   txt("the ways it is spread keep growing", cfg.FONT["section"], cfg.ENTROPY)).arrange(DOWN, buff=0.35)
    scene.play(FadeIn(close[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    scene.play(FadeIn(close[1], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.6)
    card = subscribe_card()
    scene.play(fade_through(close, card), run_time=1.0)
    finish(scene, t, fill=lambda left: [card.subscribe.animate(rate_func=there_and_back).scale(1.04)])
