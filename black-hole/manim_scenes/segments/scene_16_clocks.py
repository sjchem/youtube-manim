"""Scene 16 — clocks near a black hole. Two identical cyan clocks tick in step.
Then a lensed black hole sits inside the left margin, with the comparison
shifted right for clearance: a rocket hovers close to it with
its engine blazing, another floats far away; above each, a clock — purple
near the hole, cyan far away — and the near one visibly runs slow (rate
computed for r = 1.25 r_s). dτ = dt √(1 − r_s/r) is written with τ purple and
t cyan. A computed bar chart of hovering clock rates rises bar by bar for
10, 3, 2, 1.1, 1.01 and 1.0001 Schwarzschild radii (94.9 % down to 1.0 %).
At 1.0001 r_s, live counters show 1 second on the near clock against 100 on
the far one while the far hand whirls. Same clocks, same physics, different
amounts of time.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene16Clocks(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "16")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Time is not universal ------------------------------------------------------------------------------
    twin_a = clock_face(LEFT * 2.2 + UP * 0.3, 1.3, cfg.FAR_CLOCK, lambda: 1.2 * clock.value)
    twin_b = clock_face(RIGHT * 2.2 + UP * 0.3, 1.3, cfg.FAR_CLOCK, lambda: 1.2 * clock.value)
    scene.play(FadeIn(twin_a, scale=0.9), FadeIn(twin_b, scale=0.9), run_time=1.0)
    scene.wait(4.0)
    split = Knob(1.0)
    drive(motor, split, -0.08)
    twin_b.hand.clear_updaters()
    lag = Knob(1.2 * clock.value)
    drive(motor, lag, lambda: 1.2 * max(split.value, 0.35))
    centre_b = twin_b.ring.get_center()
    twin_b.hand.add_updater(lambda m: m.put_start_and_end_on(
        centre_b, centre_b + 1.3 * 0.72 * np.array([np.sin(lag.value), np.cos(lag.value), 0])))
    play_in(scene, t, 1, twin_b.ring.animate.set_color(cfg.NEAR_CLOCK), run_time=1.6)

    # --- 1. One far away, one hovering near the hole --------------------------------------------------------
    beat(scene, t, 1)
    for face in (twin_a, twin_b):
        face.hand.clear_updaters()
    scene.play(FadeOut(twin_a), FadeOut(twin_b), run_time=0.6)
    comparison_shift = RIGHT * 1.0
    hole, stars = hero(scene, LEFT * 5.9 + DOWN * 0.6 + comparison_shift, zoom=0.28, inclination=1.42)
    hole.keep_in_frame = True
    scene.play(hole.tween("presence", 1.0), stars.tween("presence", 0.6), run_time=1.2)
    x_ratio = 1.25
    rate = pm.clock_rate(x_ratio)
    near_ship = rocket_icon(1.0).rotate(PI / 2).move_to(LEFT * 1.7 + DOWN * 0.7 + comparison_shift)
    near_ship.flame.scale(1.7, about_edge=UP)
    far_ship = rocket_icon(1.0).rotate(PI / 2).move_to(RIGHT * 5.0 + DOWN * 0.7 + comparison_shift)
    near_clock = clock_face(LEFT * 1.7 + UP * 1.8 + comparison_shift, 0.95, cfg.NEAR_CLOCK, lambda: 2.0 * rate * clock.value, label="near")
    far_clock = clock_face(RIGHT * 5.0 + UP * 1.8 + comparison_shift, 0.95, cfg.FAR_CLOCK, lambda: 2.0 * clock.value, label="far")
    scene.play(FadeIn(near_ship, shift=UP * 0.2), FadeIn(far_ship, shift=UP * 0.2), run_time=0.8)
    play_in(scene, t, 2, FadeIn(near_clock), FadeIn(far_clock), run_time=0.9)

    # --- 2. dτ = dt √(1 − r_s/r) ---------------------------------------------------------------------------------
    beat(scene, t, 2)
    law = eq([r"d\tau", r"=", r"dt", r"\sqrt{1-\frac{r_s}{r}}"], cfg.FONT["title"])
    paint(law, {0: cfg.NEAR_CLOCK, 2: cfg.FAR_CLOCK}).move_to(RIGHT * 1.7 + DOWN * 2.6 + comparison_shift)
    scene.play(Write(law), run_time=1.8)
    scene.wait(3.2)
    scene.play(Indicate(law[0], color=cfg.WHITE), Indicate(near_clock.ring, color=cfg.WHITE), run_time=1.2)
    scene.wait(1.0)
    play_in(scene, t, 3, Indicate(law[2], color=cfg.WHITE), Indicate(far_clock.ring, color=cfg.WHITE), run_time=1.2)

    # --- 3. A computed table of clock rates ----------------------------------------------------------------
    beat(scene, t, 3)
    for face in (near_clock, far_clock):
        face.hand.clear_updaters()
    scene.play(FadeOut(VGroup(near_ship, far_ship, near_clock, far_clock, law)), hole.tween("presence", 0.0),
               stars.tween("presence", 0.3), run_time=0.7)
    retire(scene, hole)
    xs = pm.DILATION_TABLE
    rates = [pm.clock_rate(x) for x in xs]
    names = [fx(x, 0) if x == int(x) else (fx(x, 4) if x < 1.001 else fx(x, 2 if x < 1.05 else 1)) for x in xs]
    names = [n.rstrip("0").rstrip(".") if "." in n else n for n in names]
    colors = [mu.mix(cfg.FAR_CLOCK, cfg.NEAR_CLOCK, k / (len(xs) - 1)) for k in range(len(xs))]
    chart = bar_chart([100 * r for r in rates], names, colors, at=DOWN * 0.4, width=12.4, height=3.6, top=100,
                      value_labels=[f"{fx(100 * r, 1)}%" for r in rates], bar_width=1.2, name_size=34)
    unit = eq(r"\text{hovering at } r / r_s", cfg.FONT["small"], cfg.MUTED).move_to(DOWN * 3.1)
    title = txt("clock rate vs far away", cfg.FONT["body"], cfg.WHITE).move_to(UP * 3.2)
    scene.play(Create(chart.base), FadeIn(chart.names), FadeIn(unit), FadeIn(title), run_time=0.8)
    reveal_at = (0.0, 1.6, 3.6, 5.6, 7.6, 8.8)
    t_bar = float(scene.time)
    for bar, top, at in zip(chart.bars, chart.tops, reveal_at):
        wait = at - (float(scene.time) - t_bar)
        if wait > 0:
            scene.wait(wait)
        scene.play(GrowFromEdge(bar, DOWN), FadeIn(top), run_time=0.6)
    play_in(scene, t, 4, Indicate(chart.bars[-1], color=cfg.WHITE), run_time=0.8)

    # --- 4. 1 second here, 100 seconds far away -----------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(chart, unit, title)), run_time=0.6)
    tick = Knob(0.0)
    ratio = 1 / pm.clock_rate(xs[-1])
    near = clock_face(LEFT * 3.0 + UP * 0.6, 1.4, cfg.NEAR_CLOCK, lambda: 2 * np.pi * tick.value / 60, label="near")
    far = clock_face(RIGHT * 3.0 + UP * 0.6, 1.4, cfg.FAR_CLOCK, lambda: 2 * np.pi * ratio * tick.value / 60 * 12, label="far")
    near_count = readout(r"\tau =", lambda: tick.value, 1, "s", cfg.NEAR_CLOCK, size=64).move_to(LEFT * 3.0 + DOWN * 2.2)
    far_count = readout(r"t =", lambda: ratio * tick.value, 0, "s", cfg.FAR_CLOCK, size=64).move_to(RIGHT * 3.0 + DOWN * 2.2)
    scene.play(FadeIn(near), FadeIn(far), FadeIn(near_count), FadeIn(far_count), run_time=0.8)
    play_in(scene, t, 5, tick.to(near, 1.0, rate_func=linear), run_time=6.0)

    # --- 5. Same clocks, same physics -----------------------------------------------------------------------
    beat(scene, t, 5)
    same = chip("different elapsed time", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.1)
    fit_width(same, 13.4)
    scene.play(FadeIn(same, shift=DOWN * 0.15), run_time=0.7)
    finish(scene, t, fill=lambda s: [tick.to(near, 1.0 + s / 6.0, rate_func=linear, run_time=s)])
