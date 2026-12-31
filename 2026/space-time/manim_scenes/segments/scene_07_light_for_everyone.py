"""Sequence 07 — light is the same for everyone. Classical space and time: a
teal ruler says where, and three identical clocks across the frame tick in
perfect step, saying when, for everyone. A person stands on the ground while a
spaceship races past overhead; one gold beam of light crosses both, and each
gets the same chip, c, with a green check. Something has to give: chips for
distance and time interval shimmer, "depend on how you move". Two light clocks
(mirrors with a gold pulse): the one at rest bounces straight up and down,
the one on the moving ship traces the computed slanted zigzag at 0.8 c and so
ticks less often. The dilation law, boxed, and two clock faces with live tick
counters: five ticks for the clock at rest while the moving one makes three
(√(1 − 0.8²) = 0.6). Then a ship drawn 0.6 times shorter and two chips: lengths
contract, simultaneity is relative. Boxed: time is not universal.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene07LightForEveryone(Scene):
    def construct(self) -> None:
        play_scene(self)


def triangle(u: float) -> float:
    """0 → 1 → 0 once per unit of u (a pulse bouncing between two mirrors)."""
    p = u % 2
    return p if p < 1 else 2 - p


def play_scene(scene: Scene) -> None:
    t = start(scene, "07")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Where and when: one time for everyone ---------------------------------------------------------
    ruler = VGroup(Line(LEFT * 6.0 + DOWN * 1.6, RIGHT * 6.0 + DOWN * 1.6, stroke_color=cfg.MEASURE, stroke_width=6),
                   *[Line([x, -1.75, 0], [x, -1.45, 0], stroke_color=cfg.MEASURE, stroke_width=4)
                     for x in np.arange(-6.0, 6.01, 1.0)])
    where = txt("where", cfg.FONT["body"], cfg.MEASURE).next_to(ruler, DOWN, buff=0.3)
    faces = VGroup(*[clock_face([x, 1.2, 0], 0.85, cfg.SPACETIME, lambda: 1.2 * clock.value) for x in (-4.5, 0.0, 4.5)])
    when = txt("when", cfg.FONT["body"], cfg.SPACETIME).move_to(UP * 3.1)
    scene.play(Create(ruler), FadeIn(where), run_time=1.2)
    scene.play(LaggedStart(*[FadeIn(f) for f in faces], lag_ratio=0.25), FadeIn(when), run_time=1.6)
    same = chip("the same for everyone", cfg.WHITE, cfg.FONT["body"]).move_to(DOWN * 0.3)
    play_in(scene, t, 1, FadeIn(same, shift=UP * 0.15), run_time=0.8)

    # --- 1. Two observers measure one beam -----------------------------------------------------------------
    beat(scene, t, 1)
    for f in faces:
        f.hand.clear_updaters()
    scene.play(FadeOut(VGroup(ruler, where, faces, when, same)), run_time=0.8)
    ground = Line(LEFT * 7.4 + DOWN * 2.3, RIGHT * 7.4 + DOWN * 2.3, stroke_color=cfg.EARTH_GREEN, stroke_width=6)
    watcher = person(1.8).move_to(LEFT * 3.0 + DOWN * 2.3 + UP * 0.92)
    ship = rocket_icon(2.0).move_to(LEFT * 6.0 + UP * 1.5)
    scene.play(Create(ground), FadeIn(watcher), FadeIn(ship), run_time=1.0)
    scene.play(ship.animate(rate_func=linear).shift(RIGHT * 5.0), run_time=2.0)
    beam_y = 0.0
    beam = Line(LEFT * 7.6 + UP * beam_y, RIGHT * 7.6 + UP * beam_y, stroke_color=cfg.LIGHT, stroke_width=6)
    tip = glow_dot(LEFT * 7.6 + UP * beam_y, cfg.LIGHT, 0.12)
    scene.play(Create(beam, rate_func=linear), tip.animate(rate_func=linear).move_to(RIGHT * 7.6 + UP * beam_y),
               ship.animate(rate_func=linear).shift(RIGHT * 2.0), run_time=1.6)
    scene.remove(tip)
    play_in(scene, t, 2, ship.animate(rate_func=linear).shift(RIGHT * 2.0), run_time=1.6)

    # --- 2. Exactly the same speed ---------------------------------------------------------------------------
    beat(scene, t, 2)
    c1 = VGroup(eq_chip("c", cfg.LIGHT, cfg.FONT["body"]), check_mark(0.36)).arrange(RIGHT, buff=0.2)
    c2 = c1.copy()
    c1.next_to(watcher, RIGHT, buff=0.5)
    c2.next_to(ship, DOWN, buff=0.6)
    scene.play(FadeIn(c1, shift=UP * 0.15), FadeIn(c2, shift=UP * 0.15), run_time=0.9)
    play_in(scene, t, 3, Indicate(beam, color=cfg.WHITE), run_time=1.4)

    # --- 3. Something else has to give ---------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(ground, watcher, ship, beam, c1, c2)), run_time=0.8)
    give = VGroup(chip("distances", cfg.MEASURE, cfg.FONT["section"]), chip("time intervals", cfg.SPACETIME,
                                                                            cfg.FONT["section"]))
    give.arrange(RIGHT, buff=0.8).move_to(UP * 0.6)
    depends = txt("depend on how you move", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 1.0)
    scene.play(FadeIn(give, shift=UP * 0.2), run_time=1.0)
    scene.play(Wiggle(give[0], scale_value=1.06), Wiggle(give[1], scale_value=1.06), run_time=1.6)
    scene.play(FadeIn(depends, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 4, Wiggle(give, scale_value=1.04), run_time=1.6)

    # --- 4. Two light clocks ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(give), FadeOut(depends), run_time=0.6)
    v = pm.DILATION_SPEED
    h = 2.8
    base_y = -1.8
    rest_x = -5.3
    rest = light_clock_frame(h, 1.2).move_to([rest_x, base_y + h / 2, 0])
    moving = light_clock_frame(h, 1.2)
    T = Knob(0.0)
    x_start = -3.0
    leg = h * pm.gamma(v)                                  # time for one leg on the moving clock, seen from here

    def moving_x() -> float:
        return x_start + v * T.value

    moving.add_updater(lambda m: m.move_to([moving_x(), base_y + h / 2, 0]))
    rest_pulse = glow_dot([rest_x, base_y, 0], cfg.LIGHT, 0.1)
    rest_pulse.add_updater(lambda m: m.move_to([rest_x, base_y + 0.07 + (h - 0.14) * triangle(T.value / h), 0]))
    move_pulse = glow_dot([x_start, base_y, 0], cfg.LIGHT, 0.1)

    def move_point() -> np.ndarray:
        return np.array([moving_x(), base_y + 0.07 + (h - 0.14) * triangle(T.value / leg), 0])

    move_pulse.add_updater(lambda m: m.move_to(move_point()))
    path = pm.light_clock(v, ticks=1, height=h - 0.14, samples=200)
    zigzag = VMobject(stroke_color=cfg.LIGHT, stroke_width=4, stroke_opacity=0.8).set_points_as_corners(
        [[x_start + x, base_y + 0.07 + y_, 0] for x, y_ in path])
    labels = VGroup(txt("at rest", cfg.FONT["small"], cfg.WHITE).next_to(rest, DOWN, buff=0.3),
                    txt("moving", cfg.FONT["small"], cfg.WHITE).move_to([-2.6, base_y - 0.55, 0]))
    arrow = Arrow(LEFT * 0.4, RIGHT * 0.9, stroke_color=cfg.MUTED, buff=0).next_to(labels[1], RIGHT, buff=0.25)
    scene.play(FadeIn(rest), FadeIn(moving), FadeIn(rest_pulse), FadeIn(move_pulse), FadeIn(labels), FadeIn(arrow),
               run_time=0.8)
    scene.add(zigzag)
    one_tick = 2 * leg
    scene.play(T.to(moving, one_tick, rate_func=linear), Create(zigzag, rate_func=linear), run_time=one_tick)
    slant = chip("longer, slanted path", cfg.LIGHT, cfg.FONT["body"]).move_to(UP * 2.9)
    play_in(scene, t, 5, FadeIn(slant, shift=UP * 0.15), run_time=0.8)

    # --- 5. Time dilation: five ticks against three -----------------------------------------------------
    beat(scene, t, 5)
    for mob in (moving, rest_pulse, move_pulse):
        mob.clear_updaters()
    scene.play(FadeOut(VGroup(rest, moving, rest_pulse, move_pulse, zigzag, labels, arrow, slant)), run_time=0.7)
    law = eq([r"\Delta t", "=", r"{\Delta\tau", r"\over", r"\sqrt{1 - v^2/c^2}}"], cfg.FONT["title"])
    paint(law, {0: cfg.FAR_CLOCK, 2: cfg.NEAR_CLOCK})
    law_box = boxed(law).move_to(UP * 2.2)
    scene.play(FadeIn(law_box, scale=1.04), run_time=1.2)
    scene.wait(2.0)
    ticks = Knob(0.0)
    ratio = pm.tick_ratio(v)
    at_rest = clock_face(LEFT * 3.2 + DOWN * 1.2, 1.15, cfg.FAR_CLOCK, lambda: 2 * np.pi * ticks.value / 12)
    on_ship = clock_face(RIGHT * 3.2 + DOWN * 1.2, 1.15, cfg.NEAR_CLOCK, lambda: 2 * np.pi * ratio * ticks.value / 12)
    count_rest = Integer(0, font_size=56, color=cfg.FAR_CLOCK)
    count_ship = Integer(0, font_size=56, color=cfg.NEAR_CLOCK)
    count_rest.add_updater(lambda m: m.set_value(int(np.floor(ticks.value + 1e-6))).next_to(at_rest, RIGHT, buff=0.4))
    count_ship.add_updater(lambda m: m.set_value(int(np.floor(ratio * ticks.value + 1e-6))).next_to(on_ship, RIGHT,
                                                                                                    buff=0.4))
    tag_rest = txt("at rest", cfg.FONT["small"], cfg.FAR_CLOCK).next_to(at_rest, DOWN, buff=0.25)
    tag_ship = txt(f"{fx(100 * v)}% of c", cfg.FONT["small"], cfg.NEAR_CLOCK).next_to(on_ship, DOWN, buff=0.25)
    scene.play(FadeIn(at_rest), FadeIn(on_ship), FadeIn(count_rest), FadeIn(count_ship), FadeIn(tag_rest),
               FadeIn(tag_ship), run_time=0.9)
    total = 1 / ratio * round(ratio * 5)               # five ticks at rest, three on the ship
    play_in(scene, t, 6, ticks.to(at_rest, total, rate_func=linear), run_time=7.0)

    # --- 6. Lengths contract; time is not universal -----------------------------------------------------
    beat(scene, t, 6)
    for mob in (count_rest, count_ship, at_rest.hand, on_ship.hand):
        mob.clear_updaters()
    scene.play(FadeOut(VGroup(law_box, at_rest, on_ship, count_rest, count_ship, tag_rest, tag_ship)), run_time=0.7)
    ship_rest = rocket_icon(3.0).move_to(LEFT * 3.4 + UP * 1.4)
    ship_fast = rocket_icon(3.0).move_to(RIGHT * 3.4 + UP * 1.4)
    scene.play(FadeIn(ship_rest), FadeIn(ship_fast), run_time=0.6)
    scene.play(ship_fast.animate.stretch(ratio, 0), run_time=1.0)
    chips = VGroup(chip("lengths contract", cfg.MEASURE, cfg.FONT["body"]),
                   chip("simultaneity is relative", cfg.SPACETIME, cfg.FONT["body"])).arrange(RIGHT, buff=0.6)
    chips.move_to(DOWN * 0.6)
    scene.play(FadeIn(chips[0], shift=UP * 0.15), run_time=0.7)
    scene.wait(0.6)
    scene.play(FadeIn(chips[1], shift=UP * 0.15), run_time=0.7)
    scene.wait(1.6)
    lesson = boxed(txt("time is not universal", cfg.FONT["section"], cfg.GOLD)).move_to(DOWN * 2.5)
    scene.play(FadeIn(lesson, scale=1.04), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(lesson.body, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
