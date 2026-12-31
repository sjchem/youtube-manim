"""Scene 04 — Three promises of a wave. Flat wavefronts glide down onto 81 surface
atoms. Each atom has a column, the energy it has collected, and all 81 columns
always rise together toward the coral sheet, the price of leaving. Three promises
arrive as cards: brighter light, faster electrons; any colour works; faint light,
a long wait (a counter runs to 198 days as the columns creep up).
"""

from manim_scenes.photo_props import *

CARD_X = 4.35


class Scene04ThreePromises(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "Three promises of a wave")
    clock = Clock(scene)
    share, nm, flow = Knob(0.0), Knob(pm.VIOLET.nm), Knob(0.0)
    tint = lambda: rgb_hex(nm())
    stage = Stage(at=[-3.75, -1.75, 0], zoom=1.28, yaw=0.5, pitch=0.36, distance=22, sway=0.08)
    field = stage.add_body(EnergyField(lambda: pm.FIELD.wave(share()), pm.CAESIUM.phi, tint, sheet=flow))
    half = pm.FIELD.n / 2 * field.step
    waves = stage.add_body(WaveSheet(clock, tint, half, top=4.0, floor=lambda: 0.05 + share() * pm.CAESIUM.phi * field.unit_y))
    hidden(waves)

    # --- 0. a wave comes in ----------------------------------------------------------------------------------------------------
    cue(scene, t, 1.6)
    show(scene, stage, 0.9)
    scene.play(stage.fade(waves, 1.0), run_time=1.2)

    # --- 1. equal shares, and the price ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    even = VGroup(txt("every atom gets", cfg.FONT["body"], cfg.WHITE), txt("the same share", cfg.FONT["body"], cfg.WAVE)).arrange(DOWN, buff=0.16).move_to([CARD_X, 2.6, 0])
    scene.play(share.to(stage, 0.30, rate_func=linear), FadeIn(even, rate_func=early(0.2)), run_time=5.0)
    cue(scene, t, beat_time(scene, 1) + 8.6)
    price = txt("price of leaving", cfg.FONT["small"], cfg.PRICE).move_to([CARD_X, 0.55, 0])
    corner = (half, pm.CAESIUM.phi * field.unit_y, half)
    leader = ghost(scene, lambda: Line(stage.screen_point(corner), price.get_left() + LEFT * 0.20,
                                       stroke_color=cfg.PRICE, stroke_width=2.5, stroke_opacity=0.65))
    scene.play(flow.to(stage, 0.24), FadeIn(price), leader.fade_to(1.0),
               share.to(stage, 0.36, rate_func=linear), run_time=1.0)
    play_in(scene, t, 2, share.to(stage, 0.5, rate_func=linear), run_time=3.0)

    # --- 2. promise one ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(even), FadeOut(price), leader.fade_to(0.0), run_time=0.4)
    cards = [promise(k + 1, text, width=6.5).move_to([CARD_X, 2.3 - 1.35 * k, 0]) for k, text in enumerate(PROMISES)]
    cue(scene, t, beat_time(scene, 2) + 2.2)
    out = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 2)
    lean = np.column_stack([rng.uniform(-0.25, 0.25, 81), np.ones(81), rng.uniform(-0.25, 0.25, 81)])
    tops = np.array([field.top(i, j, pm.CAESIUM.phi) for i in range(9) for j in range(9)])
    burst = stage.add_body(GlowDots(lambda: tops + lean * 4.2 * out(), radius=0.07))
    hidden(burst)
    scene.play(FadeIn(cards[0], shift=LEFT * 0.2), share.to(stage, 1.0, rate_func=rush_into), clock.to(3.0), run_time=1.8)
    burst.presence = 1.0
    play_in(scene, t, 3, out.to(stage, 1.0, rate_func=linear), share.to(stage, 0.0, rate_func=early(0.3)), stage.fade(burst, 0.0, rate_func=late(0.3)), run_time=1.8)

    # --- 3. promise two ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    left = time_left(scene, t, 4) - 0.1
    scene.play(FadeIn(cards[1], shift=LEFT * 0.2, rate_func=early(0.2)), nm.to(stage, 640, rate_func=linear), share.to(stage, 0.55, rate_func=linear), run_time=left)

    # --- 4. promise three ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    days = Knob(0.0)
    counter = ghost(scene, live_number(days, "days", [CARD_X, -2.2, 0], color=cfg.WAVE, size=62))
    scene.play(FadeIn(cards[2], shift=LEFT * 0.2), nm.to(stage, pm.VIOLET.nm), share.to(stage, 0.0), clock.to(0.45), stage.fade(waves, 0.45), counter.fade_to(1.0), run_time=1.0)
    left = time_left(scene, t, 5) - 0.2
    scene.play(share.to(stage, 1.0, rate_func=linear), days.to(counter, pm.WAIT.days, rate_func=linear), run_time=left)

    # --- 5. let's test them ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(LaggedStart(*[c.badge.animate(rate_func=there_and_back).scale(1.25) for c in cards], lag_ratio=0.3), counter.fade_to(0.0), run_time=1.6)
    finish(scene, t, stage)
