"""Sequence 05 — the cosmic speed limit. A gold pulse of light streaks
across the dark. Einstein's portrait (1905) and the limit itself: v ≤ c with
c ≈ 300,000 km/s, and three chips (cause, signal, information) that all stop
at the gold line. Newton's Sun and Earth: when the Sun is nudged, the amber
force arrow re-aims in the same instant ("instantaneous"). The thought
experiment, labelled as one: the Sun vanishes. In Newton's picture the Earth
leaves its orbit at once, along the tangent, while the gold light front from
the old Sun is still on its way. In relativity the same moment is replayed:
a gold light front and a cyan gravity front expand together at c, the Earth
keeps circling until both arrive, and a teal timer counts the computed
8 min 20 s. Two chips, "Newton's gravity" and "special relativity", with a
red ≠ between them.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene05SpeedLimit(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "05")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. A discovery about light ------------------------------------------------------------------------
    pulse = glow_dot(LEFT * 8.5 + UP * 0.4, cfg.LIGHT, 0.13)
    streak = Line(LEFT * 8.5 + UP * 0.4, RIGHT * 8.5 + UP * 0.4, stroke_color=cfg.LIGHT, stroke_width=5)
    scene.play(Create(streak, rate_func=linear), pulse.animate(rate_func=linear).move_to(RIGHT * 8.5 + UP * 0.4),
               run_time=2.2)
    scene.remove(pulse)
    play_in(scene, t, 1, streak.animate.set_stroke(opacity=0.25), run_time=1.0)

    # --- 1. Einstein, 1905: a universal speed limit -----------------------------------------------------------
    beat(scene, t, 1)
    einstein = portrait("einstein", "Albert Einstein", pm.HISTORY["special_relativity"], height=3.3)
    einstein.move_to(LEFT * 5.0 + UP * 0.6)
    scene.play(FadeIn(einstein, shift=RIGHT * 0.2), FadeOut(streak), run_time=1.0)
    limit_x = 4.6
    wall = Line([limit_x, 2.4, 0], [limit_x, -2.2, 0], stroke_color=cfg.LIGHT, stroke_width=7)
    wall_glow = wall.copy().set_stroke(cfg.LIGHT, width=22, opacity=0.18)
    c_tag = eq_chip(r"v \le c", cfg.LIGHT, cfg.FONT["body"]).move_to([limit_x, 3.0, 0])
    things = VGroup(*[chip(n, cfg.WHITE, cfg.FONT["small"]) for n in ("cause", "signal", "information")])
    things.arrange(DOWN, buff=0.55, aligned_edge=RIGHT).move_to([-0.2, 0.1, 0])
    scene.play(Create(wall), FadeIn(wall_glow), FadeIn(c_tag), run_time=1.0)
    scene.play(LaggedStart(*[FadeIn(th, shift=RIGHT * 0.3) for th in things], lag_ratio=0.3), run_time=1.4)
    scene.play(*[th.animate.shift(RIGHT * (limit_x - 0.25 - th.get_right()[0])) for th in things], run_time=2.0,
               rate_func=rush_into)
    speed = txt(f"c ≈ {round(pm.light_speed_km_s(), -3):,.0f} km/s", cfg.FONT["body"], cfg.LIGHT).move_to(DOWN * 3.1)
    play_in(scene, t, 2, FadeIn(speed, shift=UP * 0.15), run_time=0.8)

    # --- 2. Newton: the force depends on where the Sun is right now -------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(wall, wall_glow, c_tag, things, speed)), FadeOut(einstein), run_time=0.8)
    sun_pos = Knob(0.0)
    sun_c = lambda: LEFT * 3.0 + UP * (0.3 + sun_pos.value)
    sun = star_disc(sun_c(), 0.7)
    sun.add_updater(lambda m: m.move_to(sun_c()))
    R = 4.4
    phase = Knob(0.4)
    drive(motor, phase, 0.2)
    earth_at = lambda: LEFT * 3.0 + UP * 0.3 + R * np.array([np.cos(phase.value), 0.62 * np.sin(phase.value), 0])
    orbit = Ellipse(width=2 * R, height=2 * R * 0.62, stroke_color=cfg.GRID, stroke_width=2.5).move_to(LEFT * 3.0 + UP * 0.3)
    earth = earth_globe(earth_at(), 0.25)
    earth.add_updater(lambda m: m.move_to(earth_at()))

    def pull_end() -> np.ndarray:
        p = earth_at()
        d = sun_c() - p
        return p + d / np.linalg.norm(d) * 1.5

    pull = VecArrow(lambda: earth_at() + (sun_c() - earth_at()) / np.linalg.norm(sun_c() - earth_at()) * 0.3, pull_end,
                    cfg.FORCE, width=0.09, tip_len=0.26)
    scene.play(FadeIn(sun), Create(orbit), FadeIn(earth), run_time=1.0)
    scene.play(pull.grow_in(), run_time=0.7)
    scene.play(sun_pos.to(sun, 1.2, rate_func=there_and_back), run_time=2.4)
    instant = chip("instantaneous", cfg.FORCE, cfg.FONT["body"]).move_to(RIGHT * 4.4 + UP * 3.0)
    play_in(scene, t, 3, FadeIn(instant, shift=UP * 0.15), run_time=0.8)

    # --- 3. A thought experiment: the Sun's gravity changes ---------------------------------------------------
    beat(scene, t, 3)
    thought = chip("thought experiment", cfg.MUTED, cfg.FONT["body"]).move_to(RIGHT * 4.4 + UP * 3.0)
    scene.play(fade_through(instant, thought), run_time=0.8)
    play_in(scene, t, 4, Indicate(sun, color=cfg.WHITE, scale_factor=1.15), run_time=1.6)

    # --- 4. Newton: the Earth reacts at once; old light still in flight --------------------------------------
    beat(scene, t, 4)
    motor.clear_updaters()
    drive(motor, clock, 1.0)
    stop = phase.value
    p0 = earth_at()
    tangent = np.array([-np.sin(stop), 0.62 * np.cos(stop), 0.0])
    tangent /= np.linalg.norm(tangent)
    earth.clear_updaters()
    sun.clear_updaters()
    retire(scene, pull)
    front = Circle(radius=0.75, stroke_color=cfg.LIGHT, stroke_width=5).move_to(sun.get_center())
    scene.play(FadeOut(sun), earth.animate(rate_func=linear).move_to(p0 + tangent * 2.0),
               front.animate(rate_func=linear).scale(2.6), run_time=2.0)
    at_once = chip("Newton: at once", cfg.FORCE, cfg.FONT["body"]).move_to(RIGHT * 4.4 + UP * 3.0)
    scene.play(fade_through(thought, at_once), earth.animate(rate_func=linear).shift(tangent * 1.0),
               front.animate(rate_func=linear).scale(1.15), run_time=1.6)
    play_in(scene, t, 5, FadeOut(front), run_time=0.6)

    # --- 5. Relativity: the change travels at the speed of light ----------------------------------------------
    beat(scene, t, 5)
    sun2 = star_disc(LEFT * 3.0 + UP * 0.3, 0.7)
    phase2 = Knob(stop - 1.3)
    drive(motor, phase2, 0.2)
    earth2_at = lambda: LEFT * 3.0 + UP * 0.3 + R * np.array([np.cos(phase2.value), 0.62 * np.sin(phase2.value), 0])
    scene.play(FadeOut(earth), FadeOut(at_once), FadeIn(sun2), run_time=0.8)
    earth2 = earth_globe(earth2_at(), 0.25)
    earth2.add_updater(lambda m: m.move_to(earth2_at()))
    scene.play(FadeIn(earth2), run_time=0.6)
    centre = LEFT * 3.0 + UP * 0.3
    radius = Knob(0.7)
    light_front = always_redraw(lambda: Circle(radius=radius.value, stroke_color=cfg.LIGHT, stroke_width=5,
                                               stroke_opacity=0.9).move_to(centre))
    grav_front = always_redraw(lambda: DashedLine(ORIGIN, ORIGIN).set_opacity(0) if radius.value < 0.8 else
                               DashedVMobject(Circle(radius=radius.value + 0.12, stroke_color=cfg.SPACETIME,
                                                     stroke_width=4).move_to(centre), num_dashes=60))
    delay = round(pm.sunlight_delay_s() / 10) * 10
    timer = readout(r"\Delta t", lambda: (radius.value - 0.7) / (np.linalg.norm(earth2_at() - centre) - 0.7) * delay / 60
                    if radius.value < np.linalg.norm(earth2_at() - centre) else delay / 60, 1, "min",
                    cfg.MEASURE).move_to(RIGHT * 4.6 + UP * 3.0)
    scene.add(light_front, grav_front)
    scene.play(FadeOut(sun2), FadeIn(timer), run_time=0.6)
    reach = float(np.linalg.norm(earth2_at() - centre))
    scene.play(radius.to(light_front, reach + 0.3, rate_func=linear), run_time=4.6)
    timer.clear_updaters()
    final = txt(f"≈ {delay // 60} min {delay % 60} s", cfg.FONT["body"], cfg.MEASURE).move_to(RIGHT * 4.6 + UP * 3.0)
    earth2.clear_updaters()
    p1 = earth2.get_center()
    tan2 = np.array([-np.sin(phase2.value), 0.62 * np.cos(phase2.value), 0.0])
    tan2 /= np.linalg.norm(tan2)
    motor.clear_updaters()
    drive(motor, clock, 1.0)
    scene.play(fade_through(timer, final), earth2.animate(rate_func=linear).move_to(p1 + tan2 * 1.6),
               radius.to(light_front, reach + 1.5, rate_func=linear), run_time=1.4)
    light_front.clear_updaters()
    grav_front.clear_updaters()
    play_in(scene, t, 6, FadeOut(light_front), FadeOut(grav_front), run_time=0.6)

    # --- 6. They cannot both be right -------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(Group(earth2, orbit, final)), run_time=0.6)
    left = chip("Newton's gravity", cfg.FORCE, cfg.FONT["section"])
    right = chip("special relativity", cfg.LIGHT, cfg.FONT["section"])
    clash = eq(r"\neq", 90, cfg.WARNING)
    row = VGroup(left, clash, right).arrange(RIGHT, buff=0.6).move_to(UP * 0.3)
    fit_width(row, 14.0)
    scene.play(FadeIn(left, shift=RIGHT * 0.3), FadeIn(right, shift=LEFT * 0.3), run_time=1.0)
    scene.play(FadeIn(clash, scale=1.3), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(clash, color=cfg.WHITE, scale_factor=1.12, run_time=s)])
