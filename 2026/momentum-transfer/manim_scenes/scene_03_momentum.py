"""Scene 03 — Momentum can move sideways. A lump of liquid glides right with a
gold momentum arrow; tags name its mass m (periwinkle) and velocity v
(gold), then the boxed name p = m v. A river band of tracers carries a small
boat: "convective transport: momentum rides with the flow". The screen
clears for two endless trains on side-by-side tracks, the upper one fast
and the lower one slow (``momentum_models.TRAINS``: 12 and 4 m/s), each with
a live speed readout. "What happens to the two speeds?" and a countdown.
Then sixteen rounds of sandbags: in each, a gold bag arcs down from the fast
train (moving forward at the fast speed) and a pale bag arcs up from the
slow one; the speeds step together exactly as the model's exchange says,
while a green chip holds the unchanging average, 8 m/s. Finally an orange
arrow crosses between the tracks — "momentum moved sideways" — beside the
gold direction of travel, and two chips name the mechanisms: convective
(carried with the bulk flow) and molecular (passed between neighbouring
layers).
"""

from manim_scenes.lesson_flow import *

T = pm.TRAINS
SCALE = 0.26                  # screen units per second for 1 m/s
TOP_Y, BOT_Y = 1.05, -1.35


class Scene03Momentum(Scene):
    def construct(self) -> None:
        play_scene(self)


def blob(at, color: str = cfg.LIQUID_FILL) -> VGroup:
    shape = Ellipse(width=2.2, height=1.4, stroke_color=cfg.BLUE, stroke_width=3, fill_color=color, fill_opacity=0.8)
    shine = Ellipse(width=0.5, height=0.18, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.25).shift(UP * 0.22 + LEFT * 0.25)
    return VGroup(shape, shine).move_to(at)


def speed_row(label: str, value: Callable[[], float], color: str) -> VGroup:
    return readout(label, value, 1, "m/s", color, size=52)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Momentum can move sideways")

    # --- 0. a moving lump has momentum: p = m v ----------------------------------------------------------------------
    x = ValueTracker(-5.0)
    lump = blob([-5.0, 0.3, 0])
    lump.add_updater(lambda m: m.move_to([x.get_value(), 0.3, 0]))
    arrow = VecArrow(lambda: lump.get_center() + RIGHT * 1.15, lambda: lump.get_center() + RIGHT * 3.2, cfg.VEL,
                     width=0.13, tip_len=0.4)
    scene.play(FadeIn(lump), run_time=0.8)
    scene.add(arrow)
    scene.play(arrow.grow_in(), x.animate(rate_func=linear).set_value(-2.6), run_time=1.6)
    m_tag = eq("m", cfg.FONT["section"], cfg.VISC)
    v_tag = eq("v", cfg.FONT["section"], cfg.VEL)
    m_tag.add_updater(lambda m: m.next_to(lump, DOWN, buff=0.25))
    v_tag.add_updater(lambda m: m.next_to(arrow.tip(), UP, buff=0.2))
    scene.play(FadeIn(m_tag), FadeIn(v_tag), x.animate(rate_func=linear).set_value(-0.9), run_time=1.7)
    name = boxed(eq(["p", "=", "m", "v"], cfg.FONT["hero"])).move_to([0, -2.3, 0])
    paint(name.body, {0: cfg.VEL, 2: cfg.VISC, 3: cfg.VEL})
    play_in(scene, t, 1, FadeIn(name, shift=UP * 0.1), x.animate(rate_func=linear).set_value(0.4), run_time=1.6)

    # --- 1. convective transport: the river carries the boat ----------------------------------------------------------------------
    beat(scene, t, 1)
    for m in (lump, m_tag, v_tag, arrow):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(lump, m_tag, v_tag, arrow, name)), run_time=0.6)
    river = PipeView([0, 0.1, 0], 15.0, 1.15, wall=0.18)
    clock = Knob(0.0)
    bank = river.body(cfg.WATER_FILL)
    drive(bank, clock, 1.0)
    plug = lambda s: 1.0                                   # noqa: E731  (the river moves as one)
    flow = river.tracers(clock, plug, 1.1, rows=6, per_row=9, seed=4, radius=0.05)
    boat_x = lambda: -5.5 + (1.1 * clock() % 11.0)          # noqa: E731
    hull = Polygon([-0.55, 0.0, 0], [0.55, 0.0, 0], [0.38, -0.28, 0], [-0.38, -0.28, 0], stroke_width=0,
                   fill_color=cfg.RING_BODY, fill_opacity=1)
    sail = Polygon([0, 0.05, 0], [0, 0.75, 0], [0.42, 0.05, 0], stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.9)
    boat = VGroup(hull, sail)
    boat.add_updater(lambda m: m.move_to([boat_x(), 0.3, 0]))
    scene.play(FadeIn(bank), run_time=0.8)
    scene.add(flow, boat)
    scene.wait(1.6)
    carried = VGroup(*[VecArrow(river.p(0.1 + 0.27 * k, -0.55), river.p(0.1 + 0.27 * k, -0.55) + RIGHT * 1.3, cfg.VEL,
                                width=0.07, tip_len=0.22, live=False) for k in range(4)])
    scene.play(FadeIn(carried, shift=RIGHT * 0.2), run_time=0.8)
    label = chip("convective transport: momentum rides with the flow", cfg.VEL, cfg.FONT["small"]).move_to([0, -2.75, 0])
    play_in(scene, t, 2, FadeIn(label, shift=UP * 0.1), run_time=0.8)

    # --- 2. two trains, fast and slow --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.7)
    v_top, v_bot = Knob(T.v_fast), Knob(T.v_slow)
    off_top, off_bot = Knob(0.0), Knob(3.0)
    top = TrainLine(TOP_Y, off_top, cfg.SUIT)
    bot = TrainLine(BOT_Y, off_bot, cfg.RING_BODY)
    motor = VMobject()
    drive(motor, off_top, lambda: SCALE * v_top())
    drive(motor, off_bot, lambda: SCALE * v_bot())
    scene.add(motor)
    r_top = speed_row(r"v_{\text{fast}} =", v_top, cfg.VEL).move_to([-4.6, TOP_Y + 1.05, 0])
    r_bot = speed_row(r"v_{\text{slow}} =", v_bot, cfg.VEL).move_to([-4.6, BOT_Y - 1.05, 0])
    scene.play(FadeIn(top), FadeIn(bot), run_time=1.0)
    play_in(scene, t, 3, FadeIn(r_top), FadeIn(r_bot), run_time=0.8)

    # --- 3. predict -------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    ask = txt("What happens to the two speeds?", cfg.FONT["body"], cfg.ANCHOR).move_to([0.9, -3.3, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [5.9, TOP_Y + 1.05, 0], 3)

    # --- 4. sandbags: the speeds creep together, the average stays --------------------------------------------------------------------------
    beat(scene, t, 4)
    average = chip(f"average: {fx(T.average)} m/s, unchanged", cfg.BAL, cfg.FONT["small"]).move_to([2.9, -3.3, 0])
    scene.play(FadeOut(ask), run_time=0.4)
    scene.play(FadeIn(average, shift=UP * 0.1), run_time=0.6)
    speeds = T.speeds()
    flight = 0.68

    def toss(y_from: float, y_to: float, speed: Callable[[], float], color: str, x0: float) -> tuple[Square, Animation]:
        bag = Square(0.38, stroke_color=cfg.WHITE, stroke_width=2.5, fill_color=color, fill_opacity=1)
        bag.move_to([x0, y_from, 0])
        v = speed()

        def fly(m: Mobject, a: float) -> None:
            m.move_to([x0 + SCALE * v * flight * a, y_from + (y_to - y_from) * a + 0.55 * np.sin(PI * a), 0])
        return bag, UpdateFromAlphaFunc(bag, fly, rate_func=linear)

    for k in range(1, len(speeds)):
        x_down = -1.6 + 1.7 * ((k * 0.37) % 1.0)
        down, fly_down = toss(TOP_Y, BOT_Y, v_top, cfg.VEL, x_down)
        up, fly_up = toss(BOT_Y, TOP_Y, v_bot, mu.mix(cfg.VEL, cfg.BG, 0.45), x_down + 2.4)
        scene.add(down, up)
        scene.play(fly_down, fly_up, run_time=flight)
        scene.remove(down, up)
        f, s = speeds[k]
        scene.play(v_top.to(motor, f), v_bot.to(motor, s), run_time=0.2)
    play_in(scene, t, 5, Indicate(average, color=cfg.BAL, scale_factor=1.05), run_time=1.0)

    # --- 5. momentum moved sideways: convective vs molecular -----------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(r_top, r_bot, average)), top.animate.set_opacity(0.35), bot.animate.set_opacity(0.35),
               run_time=0.8)
    side = VecArrow([-1.2, TOP_Y - 0.1, 0], [-1.2, BOT_Y + 0.15, 0], cfg.FLUX, width=0.16, tip_len=0.42, live=False)
    side_tag = txt("momentum moves sideways", cfg.FONT["body"], cfg.FLUX)
    fit_width(side_tag, 5.6)
    side_tag.next_to(side, RIGHT, buff=0.35)
    travel = VecArrow([-6.4, TOP_Y + 1.05, 0], [-3.6, TOP_Y + 1.05, 0], cfg.VEL, width=0.1, live=False)
    travel_tag = txt("travel", cfg.FONT["small"], cfg.VEL).next_to(travel, UP, buff=0.12)
    scene.play(FadeIn(side, shift=DOWN * 0.2), FadeIn(side_tag), run_time=0.9)
    scene.play(FadeIn(travel, shift=RIGHT * 0.2), FadeIn(travel_tag), run_time=0.8)
    scene.wait(2.0)
    rows = VGroup(
        VGroup(chip("convective", cfg.VEL, cfg.FONT["small"]), txt("carried along with the bulk flow", cfg.FONT["small"])),
        VGroup(chip("molecular", cfg.FLUX, cfg.FONT["small"]), txt("passed between neighbouring layers", cfg.FONT["small"])),
    )
    for row in rows:
        row.arrange(RIGHT, buff=0.35)
    rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, -2.85, 0])
    scene.play(FadeIn(rows[0], shift=UP * 0.1), run_time=0.7)
    scene.wait(1.0)
    scene.play(FadeIn(rows[1], shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(rows[1][0], color=cfg.FLUX, scale_factor=1.06)])
