"""Sequence 23 — light climbing out of gravity. An accelerating cabin (a
flame below it) sends a gold pulse from a lamp on the floor to a detector on
the ceiling. The light is drawn as a wave whose crests spread out as it
climbs, its colour sliding from gold toward red (shift exaggerated and
labelled): the ceiling is moving away, a Doppler shift. By the equivalence
principle the cabin becomes a tower standing on the Earth and the same wave
climbs it: gravitational redshift. Each crest becomes a tick: dots stream up
the tower, arriving farther apart than they left, and the lower clock,
seen from the top, is marked "running slow". Pound and Rebka, 1959: a 22.5 m
tower at Harvard, gamma rays sent up, a shift of 2.5 × 10⁻¹⁵ (computed gh/c²),
and a green check: matches Einstein.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene23LightClimbing(Scene):
    def construct(self) -> None:
        play_scene(self)


def stretched_wave(bottom: np.ndarray, top: np.ndarray, stretch: float, amp: float = 0.28, cycles: float = 7.0,
                   reveal: float = 1.0) -> VGroup:
    """A vertical wave from bottom to top whose wavelength grows by the factor ``stretch`` on the way
    (phase φ(s) = 2π·cycles·(s + ½(1/stretch − 1)s²)), coloured from gold toward red. Exaggerated."""
    s = np.linspace(0, max(reveal, 0.02), 220)
    k = 1 / stretch - 1
    phase = 2 * np.pi * cycles * (s + 0.5 * k * s * s)
    pts = [bottom + (top - bottom) * si + RIGHT * amp * np.sin(p) for si, p in zip(s, phase)]
    group = VGroup()
    n = len(pts)
    for lo in range(0, n - 1, 20):
        hi = min(lo + 21, n)
        colour = mu.mix(cfg.LIGHT, cfg.RED, (lo / n) * (1 - 1 / stretch) * 1.6)
        group.add(VMobject(stroke_color=colour, stroke_width=5).set_points_smoothly(pts[lo:hi]))
    return group


def play_scene(scene: Scene) -> None:
    t = start(scene, "23")

    # --- 0. The accelerating spaceship: light from floor to ceiling --------------------------------------------
    cabin = RoundedRectangle(width=4.0, height=5.6, corner_radius=0.16, stroke_color=cfg.STEEL, stroke_width=5,
                             fill_color=cfg.PANEL_2, fill_opacity=0.85).move_to(LEFT * 2.4 + UP * 0.2)
    floor_y, ceil_y = cabin.get_bottom()[1] + 0.3, cabin.get_top()[1] - 0.3
    lamp = glow_dot([cabin.get_x(), floor_y, 0], cfg.LIGHT, 0.14)
    detector = RoundedRectangle(width=0.9, height=0.24, corner_radius=0.06, stroke_width=0, fill_color=cfg.MEASURE,
                                fill_opacity=1).move_to([cabin.get_x(), ceil_y, 0])
    bottom = cabin.get_bottom()
    flame = VGroup(Polygon(bottom + LEFT * 0.6, bottom + RIGHT * 0.6, bottom + DOWN * 1.0, stroke_width=0,
                           fill_color=cfg.AMBER, fill_opacity=1),
                   Polygon(bottom + LEFT * 0.28, bottom + RIGHT * 0.28, bottom + DOWN * 0.55, stroke_width=0,
                           fill_color=cfg.WHITE, fill_opacity=1))
    up = Arrow(ORIGIN, UP * 1.2, stroke_color=cfg.AMBER, buff=0).next_to(cabin, RIGHT, buff=0.3)
    scene.play(FadeIn(cabin), FadeIn(lamp), FadeIn(detector), GrowFromEdge(flame, UP), GrowArrow(up), run_time=1.2)
    reveal = Knob(0.0)
    wave = always_redraw(lambda: stretched_wave(np.array([cabin.get_x(), floor_y, 0]), np.array([cabin.get_x(), ceil_y, 0]),
                                                1.6, reveal=reveal.value))
    scene.add(wave)
    play_in(scene, t, 1, reveal.to(wave, 1.0, rate_func=linear), run_time=3.0)

    # --- 1. The ceiling recedes: a Doppler shift ---------------------------------------------------------------
    beat(scene, t, 1)
    wave.clear_updaters()
    low_f = txt("sent", cfg.FONT["small"], cfg.LIGHT)
    low_f.move_to([cabin.get_right()[0] + 1.3 + low_f.width / 2, floor_y, 0])
    high_f = txt("received: lower frequency", cfg.FONT["small"], cfg.RED)
    high_f.move_to([cabin.get_right()[0] + 1.3 + high_f.width / 2, ceil_y, 0])
    scene.play(FadeIn(low_f), run_time=0.6)
    scene.wait(2.0)
    scene.play(FadeIn(high_f), run_time=0.8)
    scene.wait(2.0)
    doppler = chip("Doppler shift", cfg.WHITE, cfg.FONT["body"]).move_to(RIGHT * 3.6 + DOWN * 0.4)
    note = txt("shift exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 3.6 + DOWN * 1.3)
    play_in(scene, t, 2, FadeIn(doppler, shift=UP * 0.15), FadeIn(note), run_time=0.8)

    # --- 2. The same in gravity: gravitational redshift -------------------------------------------------------
    beat(scene, t, 2)
    planet = earth_globe(DOWN * 13.6, 10.0, glow=0.6)
    planet.keep_in_frame = False
    tower = RoundedRectangle(width=1.6, height=5.4, corner_radius=0.1, stroke_color=cfg.STEEL, stroke_width=4,
                             fill_color=cfg.PANEL_2, fill_opacity=0.9).move_to(LEFT * 2.4 + UP * 0.0)
    scene.play(FadeOut(VGroup(flame, up, cabin)), FadeIn(planet, shift=UP * 0.3), FadeIn(tower), FadeOut(doppler),
               run_time=1.2)
    scene.bring_to_front(wave, lamp, detector)          # the tower was drawn over the wave
    grav = chip("gravitational redshift", cfg.RED, cfg.FONT["body"]).move_to(RIGHT * 3.6 + DOWN * 0.4)
    scene.play(FadeIn(grav, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 3, Indicate(wave, color=cfg.WHITE, scale_factor=1.0), run_time=1.6)

    # --- 3. Crests as ticks: the lower clock runs slow -------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(wave, low_f, high_f, note)), run_time=0.6)
    climb = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, climb, 1.0)
    y0, y1 = floor_y, ceil_y
    emit_every = 0.6
    stretch = 1.6

    def crests() -> list[np.ndarray]:
        out = []
        for k in range(12):
            age = climb.value - k * emit_every
            if age < 0:
                continue
            # Height rises so that spacing grows by the stretch factor on the way up (picture model).
            s = age / 3.2
            if s > 1:
                continue
            y = y0 + (y1 - y0) * (s + 0.5 * (stretch - 1) * s * s) / (1 + 0.5 * (stretch - 1))
            out.append(np.array([cabin.get_x(), y, 0.0]))
        return out

    dots = always_redraw(lambda: VGroup(*[Dot(p, radius=0.1, color=cfg.LIGHT) for p in crests()]))
    lower_clock = clock_face(LEFT * 5.4 + DOWN * 2.2, 0.62, cfg.NEAR_CLOCK, lambda: 1.2 * climb.value / stretch)
    upper_clock = clock_face(LEFT * 5.4 + UP * 2.2, 0.62, cfg.FAR_CLOCK, lambda: 1.2 * climb.value)
    slow = txt("lower clock, seen from above: slow", cfg.FONT["small"], cfg.NEAR_CLOCK).move_to(RIGHT * 3.6 + DOWN * 1.5)
    scene.add(dots)
    scene.play(FadeIn(lower_clock), FadeIn(upper_clock), run_time=0.8)
    scene.wait(3.0)
    scene.play(FadeIn(slow, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 4, Indicate(lower_clock, color=cfg.WHITE, scale_factor=1.04), run_time=1.6)

    # --- 4. Pound and Rebka, 1959 ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    dots.clear_updaters()
    motor.clear_updaters()
    for f in (lower_clock, upper_clock):
        f.hand.clear_updaters()
    scene.play(FadeOut(VGroup(dots, lower_clock, upper_clock, slow, grav, lamp, detector)), run_time=0.7)
    year = chip(f"Harvard, {pm.HISTORY['pound_rebka']}", cfg.GOLD, cfg.FONT["body"]).move_to(RIGHT * 4.1 + UP * 2.8)
    tall = DoubleArrow(tower.get_corner(DR) + RIGHT * 0.4, tower.get_corner(UR) + RIGHT * 0.4, buff=0,
                       stroke_color=cfg.MEASURE, stroke_width=4, tip_length=0.2)
    tall_tag = txt(f"{fx(pm.POUND_REBKA_HEIGHT, 1)} m", cfg.FONT["body"], cfg.MEASURE).next_to(tall, RIGHT, buff=0.25)
    gamma = VGroup(*[Line([tower.get_x(), tower.get_bottom()[1] + 0.3 + k * 0.9, 0],
                          [tower.get_x(), tower.get_bottom()[1] + 0.75 + k * 0.9, 0], stroke_color=cfg.PURPLE,
                          stroke_width=6) for k in range(5)])
    scene.play(FadeIn(year), GrowFromCenter(tall), FadeIn(tall_tag), run_time=1.0)
    scene.play(LaggedStart(*[FadeIn(g, shift=UP * 0.3) for g in gamma], lag_ratio=0.2), run_time=1.6)
    value = pm.height_shift(pm.POUND_REBKA_HEIGHT)
    mant, exp = f"{value:.1e}".split("e")
    shift_tag = eq(rf"\Delta f / f \approx {mant} \times 10^{{{int(exp)}}}", cfg.FONT["section"], cfg.WHITE)
    fit_width(shift_tag, 5.8)
    shift_tag.move_to(RIGHT * 4.1 + UP * 0.6)
    scene.play(FadeIn(shift_tag, shift=UP * 0.15), run_time=1.0)
    scene.wait(3.0)
    match = VGroup(check_mark(0.4), txt("matches Einstein", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.25)
    match.move_to(RIGHT * 4.1 + DOWN * 1.0)
    scene.play(FadeIn(match, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(shift_tag, color=cfg.GOLD, scale_factor=1.03, run_time=s)])
