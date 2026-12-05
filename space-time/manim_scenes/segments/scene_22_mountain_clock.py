"""Sequence 22 — the mountain clock. The clock lattice around a mass, its
nodes flashing at their computed rates (slow and purple near the mass): what
gravity does to time. A mountain rises from the sea; two identical clocks,
one at sea level (purple) and one on the 3,000 m summit (cyan), tick at
rates that differ (exaggerated, labelled). The clocks slide together and the
summit clock is ahead: ≈ 28 billionths of a second per day (computed from
ΔΦ/c²). Both get green checks: working perfectly, different amounts of time.
NIST, 2010: two optical clocks on a bench, one raised by 33 cm, with a teal
bracket. Boxed: time runs differently at different heights.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene22MountainClock(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "22")

    # --- 0. Gravity and time ----------------------------------------------------------------------------------
    stage = Stage(UP * 0.5, zoom=0.98, yaw=0.5, pitch=0.42, sway=0.03)
    lattice = ClockLattice(mass=1.0, tick=1.0)
    stage.add_body(lattice)
    lattice_mass(stage, (0.0, 0.0, 0.0), 0.42, cfg.EARTH_BLUE, glow=0.6)
    show(scene, stage, 1.2)
    time_tag = chip("what gravity does to time", cfg.NEAR_CLOCK, cfg.FONT["body"]).move_to(DOWN * 3.15)
    scene.play(FadeIn(time_tag, shift=UP * 0.15), *stage.turn(yaw=0.75), run_time=2.0)
    play_in(scene, t, 1, *stage.turn(yaw=0.95), run_time=4.0)

    # --- 1. Sea level and a mountaintop ------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.7, FadeOut(time_tag))
    sea = Rectangle(width=16.4, height=0.9, stroke_width=0, fill_color=cfg.EARTH_BLUE, fill_opacity=0.5).move_to(DOWN * 3.3)
    peak = Polygon([-6.4, -2.85, 0], [-1.6, 2.3, 0], [3.4, -2.85, 0], stroke_width=0, fill_color="#3F5566", fill_opacity=1)
    snow = Polygon([-2.45, 1.38, 0], [-1.6, 2.3, 0], [-0.62, 1.24, 0], stroke_width=0, fill_color=cfg.WHITE,
                   fill_opacity=0.9)
    tick = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, tick, 1.0)
    shown_gap = 0.12                       # picture rate difference (the real one is 3 parts in 10^13)
    low_at = RIGHT * 5.2 + DOWN * 1.7
    high_at = LEFT * 1.6 + UP * 3.15
    low = clock_face(low_at, 0.62, cfg.NEAR_CLOCK, lambda: 2.0 * (1 - shown_gap) * tick.value)
    high = clock_face(high_at, 0.62, cfg.FAR_CLOCK, lambda: 2.0 * tick.value)
    low_tag = txt("sea level", cfg.FONT["small"], cfg.NEAR_CLOCK).next_to(low, LEFT, buff=0.3)
    high_tag = txt(f"{pm.MOUNTAIN_HEIGHT:,.0f} m", cfg.FONT["small"], cfg.FAR_CLOCK).next_to(high, RIGHT, buff=0.3)
    scene.play(FadeIn(sea), FadeIn(peak), FadeIn(snow), run_time=1.0)
    scene.play(FadeIn(low), FadeIn(high), FadeIn(low_tag), FadeIn(high_tag), run_time=1.0)
    play_in(scene, t, 2, Indicate(high, color=cfg.WHITE, scale_factor=1.04), run_time=1.4)

    # --- 2. Bring them together: the mountain clock is ahead ------------------------------------------------
    beat(scene, t, 2)
    note = txt("rates exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 5.4 + UP * 3.3)
    scene.play(FadeIn(note), run_time=0.6)
    scene.wait(3.0)
    for f in (low, high):
        f.hand.clear_updaters()
    motor.clear_updaters()
    scene.play(FadeOut(VGroup(sea, peak, snow, low_tag, high_tag)), low.animate.scale(1.6).move_to(LEFT * 1.8 + UP * 0.9),
               high.animate.scale(1.6).move_to(RIGHT * 1.8 + UP * 0.9), run_time=1.2)
    gain = txt(f"+{fx(pm.mountain_gain_ns_per_day())} billionths of a second per day", cfg.FONT["body"], cfg.FAR_CLOCK)
    gain.move_to(DOWN * 1.4)
    fit_width(gain, 13.4)
    scene.play(FadeIn(gain, shift=UP * 0.15), run_time=0.9)
    play_in(scene, t, 3, Indicate(high, color=cfg.WHITE, scale_factor=1.05), run_time=1.4)

    # --- 3. Both worked perfectly -----------------------------------------------------------------------------
    beat(scene, t, 3)
    checks = VGroup(check_mark(0.42).next_to(low, UP, buff=0.25), check_mark(0.42).next_to(high, UP, buff=0.25))
    scene.play(Create(checks[0]), Create(checks[1]), run_time=0.8)
    lived = chip("different amounts of time", cfg.WHITE, cfg.FONT["body"]).move_to(DOWN * 2.8)
    scene.play(FadeIn(lived, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 4, Indicate(lived, color=cfg.GOLD, scale_factor=1.03), run_time=1.6)

    # --- 4. NIST, 2010: thirty-three centimetres ---------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(low, high, checks, gain, lived, note)), run_time=0.7)
    year = chip(str(pm.HISTORY["nist"]), cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.0)
    bench = RoundedRectangle(width=9.0, height=0.3, corner_radius=0.06, stroke_width=0, fill_color=cfg.STEEL,
                             fill_opacity=0.9).move_to(DOWN * 2.0)
    unit = 4.0                                        # screen units per metre (the 33 cm step drawn to scale)
    step = Rectangle(width=2.4, height=pm.NIST_HEIGHT * unit, stroke_width=0, fill_color=cfg.PANEL_2,
                     fill_opacity=1).next_to(bench, UP, buff=0).shift(RIGHT * 2.4)
    clock_box = lambda colour: VGroup(RoundedRectangle(width=2.0, height=1.25, corner_radius=0.12, stroke_color=colour,
                                                       stroke_width=4, fill_color=cfg.PANEL, fill_opacity=1),
                                      glow_dot(ORIGIN, colour, 0.16))
    left = clock_box(cfg.NEAR_CLOCK).next_to(bench, UP, buff=0).shift(LEFT * 2.4)
    right = clock_box(cfg.FAR_CLOCK).next_to(step, UP, buff=0)
    bracket = VGroup(Line(bench.get_top() + RIGHT * 4.0, step.get_top() + RIGHT * 2.8, stroke_width=0),
                     DoubleArrow([4.1, bench.get_top()[1], 0], [4.1, step.get_top()[1], 0], buff=0, stroke_color=cfg.MEASURE,
                                 stroke_width=4, tip_length=0.18))
    height_tag = txt(f"{fx(100 * pm.NIST_HEIGHT)} cm", cfg.FONT["body"], cfg.MEASURE).next_to(bracket[1], RIGHT, buff=0.25)
    scene.play(FadeIn(year), FadeIn(bench), FadeIn(left), run_time=0.8)
    scene.play(GrowFromEdge(step, DOWN), FadeIn(right, shift=UP * 0.3), run_time=1.2)
    scene.play(FadeIn(bracket), FadeIn(height_tag), run_time=0.8)
    play_in(scene, t, 5, Indicate(right, color=cfg.WHITE, scale_factor=1.04), run_time=1.4)

    # --- 5. Time runs differently at different heights ----------------------------------------------------------
    beat(scene, t, 5)
    verdict = boxed(txt("time runs differently at different heights", cfg.FONT["body"], cfg.GOLD)).move_to(UP * 2.4)
    fit_width(verdict, 13.0)
    scene.play(FadeOut(year), run_time=0.5)
    scene.play(FadeIn(verdict, scale=1.04), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(verdict.body, color=cfg.WHITE, scale_factor=1.02, run_time=s)])
