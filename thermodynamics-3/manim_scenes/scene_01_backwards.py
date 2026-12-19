"""Scene 01 — The film that runs backwards. A projected 3D glass of 41 shards
(``glass_stage``, ``pm.SHATTER``: illustrative ballistic shards) falls onto a
tiled floor and shatters with a brief impact glow; a "▶ forward" chip. The same clock then runs from
the end back to zero ("◀ backwards"): the shards leap up, fit together and the
glass rises back into place. The camera drift follows the same clock. Two chips: both films balance energy (✓ ✓).
Then a 3D mug of coffee (``coffee_stage``) cools 80 → 22 °C in a labelled
time-lapse: its surface colour fades, steam thins, orange heat arrows leave
it; a struck "room → coffee" arrow: the reverse never happens. The central
question in gold: "Why does nature only run one way?". Title card: Why
Nature Chooses a Direction — Entropy · The Second & Third Laws · Gibbs
Energy, Visual Chemistry · Thermodynamics · Part 3, Data Alchemist.
"""

from manim_scenes.lesson_flow import *

SH = pm.SHATTER
CO = pm.COFFEE


class Scene01Backwards(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")

    # --- 0. a glass falls and shatters ---------------------------------------------------------------------------------
    stage, glass = glass_stage(at=[-2.3, 0.55, 0], zoom=1.51, yaw=0.30, pitch=0.30)

    def follow_film(view):
        phase = glass.time() / SH.total
        view.yaw = 0.30 + 0.23 * smooth(phase)
        view.pitch = 0.30 + 0.07 * smooth(phase)

    stage.add_updater(follow_film, index=0)
    show(scene, stage, 1.0)
    forward = chip("▶  forward", cfg.WHITE, cfg.FONT["body"]).move_to([4.9, 2.6, 0])
    scene.play(FadeIn(forward, shift=DOWN * 0.1), run_time=0.5)
    play_in(scene, t, 1, glass.time.to(stage, SH.total, rate_func=linear), run_time=4.2)

    # --- 1. the same film backwards -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    backward = chip("◀  backwards", cfg.GOLD, cfg.FONT["body"]).move_to(forward)
    scene.play(fade_through(forward, backward), run_time=0.7)
    scene.wait(0.4)
    scene.play(glass.time.to(stage, 0.0, rate_func=linear), run_time=4.8)
    wrong = result_label("something is wrong", cfg.RED, cfg.FONT["body"]).move_to([4.9, 1.2, 0])
    play_in(scene, t, 2, FadeIn(wrong, shift=UP * 0.1), run_time=0.8)

    # --- 2. energy balances in both films ------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(backward), FadeOut(wrong), run_time=0.4)
    head = txt("energy balanced?", cfg.FONT["body"], cfg.U_COLOR).move_to([4.6, 2.5, 0])
    rows = VGroup()
    for name in ("▶  forward", "◀  backwards"):
        row = VGroup(txt(name, cfg.FONT["body"], cfg.WHITE), check_mark(0.3)).arrange(RIGHT, buff=0.45)
        rows.add(row)
    rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([4.6, 1.0, 0])
    scene.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.6)
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in rows], lag_ratio=0.6), run_time=1.6)
    scene.wait(1.6)
    alone = lines("energy alone", "can't tell", "which film is real", color=cfg.GOLD, size=cfg.FONT["body"])
    alone.move_to([4.6, -1.6, 0])
    play_in(scene, t, 3, FadeIn(alone, shift=UP * 0.1), run_time=0.8)

    # --- 3. the cooling coffee ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(head), FadeOut(rows), FadeOut(alone))
    cup, coffee = coffee_stage(at=[-2.4, -0.4, 0], zoom=1.15, yaw=0.22, pitch=0.3)
    show(scene, cup, 0.9)
    tint = celsius_tint((CO.t_room, CO.t_hot), (300.0, 390.0))
    therm = Thermometer(coffee.temp, at=[3.0, 0.2, 0], height=3.2, low=0, high=100, unit="°C", label="T", tint=tint)
    lapse = note("time-lapse · illustrative").move_to([5.4, -2.9, 0])
    room = txt(f"room {fx(CO.t_room)} °C", cfg.FONT["small"], cfg.MUTED).move_to([5.6, 2.6, 0])
    scene.play(FadeIn(therm), FadeIn(lapse), FadeIn(room), run_time=0.6)
    scene.play(coffee.clock.to(cup, 4.5, rate_func=linear), *cup.turn(yaw=0.4), run_time=5.6)
    therm.clear_updaters()
    never = VGroup(txt("room", cfg.FONT["small"], cfg.MUTED), Arrow(LEFT * 0.6, RIGHT * 0.6, color=cfg.HEAT, buff=0),
                   txt("coffee", cfg.FONT["small"], cfg.WHITE)).arrange(RIGHT, buff=0.2).move_to([5.6, 1.4, 0])
    cross = cross_mark(0.32).move_to(never[1])
    scene.play(FadeIn(never), run_time=0.5)
    play_in(scene, t, 4, Create(cross), run_time=0.5)

    # --- 4. the central question -----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(therm), FadeOut(lapse), FadeOut(room), FadeOut(never), FadeOut(cross), run_time=0.5)
    scene.play(cup.glide([-4.6, -0.8, 0]), cup.zoom_to(0.85), run_time=1.0)
    q1 = result_label("Why does nature", cfg.GOLD, cfg.FONT["title"])
    q2 = result_label("only run one way?", cfg.GOLD, cfg.FONT["title"])
    question = VGroup(q1, q2).arrange(DOWN, buff=0.3).move_to([2.1, 0.3, 0])
    fit_width(question, 9.6)
    scene.play(FadeIn(q1, shift=DOWN * 0.1), run_time=0.8)
    play_in(scene, t, 5, FadeIn(q2, shift=DOWN * 0.1), *cup.turn(yaw=0.6), run_time=0.9)

    # --- 5. title card ---------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, cup, 0.6, FadeOut(question))
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.6, 0])
    series = txt(f"{cfg.SERIES_LABEL} · {cfg.PROJECT_PART}", cfg.FONT["body"], cfg.WHITE).move_to([0, -1.5, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -2.35, 0])
    scene.play(FadeIn(card, scale=1.04), run_time=1.0)
    scene.play(FadeIn(series, shift=UP * 0.1), FadeIn(brand), run_time=0.7)
    finish(scene, t, fill=lambda left: [card.animate(rate_func=there_and_back).scale(1.02)])
