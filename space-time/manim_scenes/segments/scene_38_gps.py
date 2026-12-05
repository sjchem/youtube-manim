"""Sequence 38 — relativity in your pocket. A phone with a map and a location
pin. The Earth with a ring of four GPS satellites, each carrying a small
atomic clock, at the computed height (≈ 20,000 km, labelled); a chip: clocks
set slightly slow before launch. A horizontal microseconds-per-day line: a
purple bar to the left, speed (special relativity) ≈ −7; an amber bar to the
right, weaker gravity (general relativity) ≈ +46; their computed sum, a
gold bar ≈ +38 μs fast per day. Light covers more than 11 km in that time:
on the map, the pin drifts away from the true spot day after day, with a
growing km readout (≈ 11 km per day, computed).
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene38Gps(Scene):
    def construct(self) -> None:
        play_scene(self)


def phone(at, height: float = 4.2) -> VGroup:
    body = RoundedRectangle(width=height * 0.5, height=height, corner_radius=0.3, stroke_color=cfg.STEEL, stroke_width=5,
                            fill_color=cfg.PANEL, fill_opacity=1).move_to(at)
    screen = RoundedRectangle(width=height * 0.44, height=height * 0.86, corner_radius=0.12, stroke_width=0,
                              fill_color="#16323F", fill_opacity=1).move_to(at)
    roads = VGroup(*[Line(screen.get_left() + UP * y, screen.get_right() + UP * (y + 0.5), stroke_color=cfg.GRID,
                          stroke_width=4) for y in (-1.2, -0.2, 0.9)],
                   *[Line(screen.get_bottom() + RIGHT * x, screen.get_top() + RIGHT * (x - 0.3), stroke_color=cfg.GRID,
                          stroke_width=4) for x in (-0.5, 0.45)])
    group = VGroup(body, screen, roads)
    group.screen = screen
    return group


def pin(at, color: str = cfg.CORAL, size: float = 0.36) -> VGroup:
    head = Circle(radius=size / 2, stroke_width=0, fill_color=color, fill_opacity=1)
    tip = Triangle(stroke_width=0, fill_color=color, fill_opacity=1).scale(size * 0.4).rotate(PI)
    tip.next_to(head, DOWN, buff=-size * 0.15)
    dot = Circle(radius=size * 0.16, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1).move_to(head)
    g = VGroup(tip, head, dot)
    g.shift(np.asarray(at, dtype=float) - tip.get_bottom())
    return g


def play_scene(scene: Scene) -> None:
    t = start(scene, "38")

    # --- 0. Satellite navigation --------------------------------------------------------------------------------
    device = phone(ORIGIN + DOWN * 0.1)
    here = pin(device.screen.get_center() + DOWN * 0.1)
    nav = txt("satellite navigation", cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * 4.2 + UP * 0.4)
    scene.play(FadeIn(device), run_time=0.8)
    scene.play(FadeIn(here, shift=DOWN * 0.3), FadeIn(nav), run_time=0.8)
    play_in(scene, t, 1, Indicate(here, color=cfg.WHITE, scale_factor=1.2), run_time=1.2)

    # --- 1. Satellites with atomic clocks -------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(device, here, nav)), run_time=0.6)
    earth_at = LEFT * 2.6 + DOWN * 0.3
    earth_r = 1.05
    orbit_r = earth_r * pm.GPS_ORBIT_RADIUS / pm.R_EARTH * 0.62           # orbit radius compressed to fit
    earth = earth_globe(earth_at, earth_r, glow=0.6)
    orbit = DashedVMobject(Circle(radius=orbit_r, stroke_color=cfg.MUTED, stroke_width=2).move_to(earth_at), num_dashes=60)
    spin = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, spin, 0.18)

    def sats():
        g = VGroup()
        for k in range(4):
            a = spin.value + k * PI / 2
            p = earth_at + orbit_r * np.array([np.cos(a), np.sin(a), 0])
            body = Square(0.26, stroke_width=0, fill_color=cfg.METAL, fill_opacity=1).move_to(p)
            wings = Rectangle(width=0.9, height=0.12, stroke_width=0, fill_color=cfg.FAR_CLOCK, fill_opacity=0.9).move_to(p)
            g.add(VGroup(wings, body, Dot(p, radius=0.05, color=cfg.GOLD)))
        return g

    satellites = always_redraw(sats)
    scene.play(FadeIn(earth), Create(orbit), run_time=1.0)
    scene.add(satellites)
    clocks = txt("atomic clocks on board", cfg.FONT["small"], cfg.GOLD).move_to(RIGHT * 3.8 + UP * 2.4)
    play_in(scene, t, 2, FadeIn(clocks), run_time=0.8)

    # --- 2. Height; set slow before launch -------------------------------------------------------------------
    beat(scene, t, 2)
    height_km = round((pm.GPS_ORBIT_RADIUS - pm.R_EARTH) / 1e3, -4)
    up = txt(f"≈ {height_km:,.0f} km up", cfg.FONT["body"], cfg.MEASURE).move_to(RIGHT * 3.8 + UP * 1.2)
    scene.play(FadeIn(up, shift=UP * 0.1), run_time=0.8)
    scene.wait(2.0)
    preset = chip("set to tick slightly slow before launch", cfg.WHITE, cfg.FONT["small"]).move_to(RIGHT * 3.6 + DOWN * 0.4)
    fit_width(preset, 6.6)
    scale_note = txt("orbit not to scale", cfg.FONT["tiny"], cfg.MUTED).move_to(LEFT * 2.6 + DOWN * 3.4)
    play_in(scene, t, 3, FadeIn(preset, shift=UP * 0.1), FadeIn(scale_note), run_time=0.9)

    # --- 3. Speed: −7 μs per day -----------------------------------------------------------------------------------
    beat(scene, t, 3)
    satellites.clear_updaters()
    motor.clear_updaters()
    scene.play(FadeOut(Group(earth, orbit, satellites, clocks, up, preset, scale_note)), run_time=0.7)
    per = 0.11                                                              # screen units per microsecond
    zero_x = -2.6
    axis = Line([zero_x - 2.0, -1.8, 0], [zero_x + 7.6, -1.8, 0], stroke_color=cfg.MUTED, stroke_width=3)
    zero = Line([zero_x, -1.95, 0], [zero_x, 2.3, 0], stroke_color=cfg.MUTED, stroke_width=2)
    unit = txt("microseconds per day", cfg.FONT["small"], cfg.MUTED).next_to(axis, DOWN, buff=0.25)
    loss, gain, net = pm.gps_speed_loss_us_per_day(), pm.gps_gravity_gain_us_per_day(), pm.gps_net_us_per_day()

    def bar(value: float, y: float, colour: str) -> Rectangle:
        r = Rectangle(width=abs(value) * per, height=0.6, stroke_width=0, fill_color=colour, fill_opacity=0.9)
        return r.move_to([zero_x + value * per / 2, y, 0])

    speed = bar(-loss, 1.4, cfg.PURPLE)
    speed_tag = txt(f"speed: −{round(loss)}", cfg.FONT["small"], cfg.PURPLE).next_to(speed, LEFT, buff=0.2)
    sr = txt("special relativity", cfg.FONT["tiny"], cfg.PURPLE).next_to(speed_tag, DOWN, buff=0.25).align_to(speed_tag, RIGHT)
    scene.play(Create(axis), Create(zero), FadeIn(unit), run_time=0.7)
    scene.play(GrowFromEdge(speed, RIGHT), FadeIn(speed_tag), FadeIn(sr), run_time=1.0)
    play_in(scene, t, 4, Indicate(speed, color=cfg.WHITE), run_time=1.0)

    # --- 4. Weaker gravity: +46 μs per day ------------------------------------------------------------------------
    beat(scene, t, 4)
    gravity = bar(gain, 0.3, cfg.FORCE)
    gravity_tag = txt(f"weaker gravity: +{round(gain)}", cfg.FONT["small"], cfg.FORCE).next_to(gravity, UP, buff=0.12)
    gravity_tag.align_to(gravity, RIGHT)
    gr = txt("general relativity", cfg.FONT["tiny"], cfg.FORCE).next_to(gravity, RIGHT, buff=0.2)
    scene.play(GrowFromEdge(gravity, LEFT), FadeIn(gravity_tag), FadeIn(gr), run_time=1.2)
    play_in(scene, t, 5, Indicate(gravity, color=cfg.WHITE), run_time=1.0)

    # --- 5. Net +38 μs per day: kilometres of error -------------------------------------------------------------
    beat(scene, t, 5)
    total = bar(net, -0.8, cfg.GOLD)
    total_tag = txt(f"net: +{int(net)} μs fast per day", cfg.FONT["small"], cfg.GOLD).next_to(total, RIGHT, buff=0.2)
    fit_width(total_tag, 3.6)
    scene.play(GrowFromEdge(total, LEFT), FadeIn(total_tag), run_time=1.0)
    scene.wait(1.6)
    scene.play(FadeOut(VGroup(axis, zero, unit, speed, speed_tag, sr, gravity, gravity_tag, gr)), run_time=0.5)
    scene.play(VGroup(total, total_tag).animate.move_to(UP * 3.0), run_time=0.5)
    device = phone(LEFT * 3.2 + DOWN * 0.5, height=4.8)
    true_spot = device.screen.get_center() + DOWN * 0.5
    days = Knob(0.0)
    drift = pm.gps_drift_km_per_day()
    km_to_screen = 0.06
    wrong = always_redraw(lambda: pin(true_spot + RIGHT * km_to_screen * drift * days.value * 0.7
                                       + UP * km_to_screen * drift * days.value * 0.7))
    truth = Circle(radius=0.12, stroke_color=cfg.GREEN, stroke_width=4).move_to(true_spot)
    readout_mob = always_redraw(lambda: txt(f"error ≈ {drift * days.value:.0f} km after {days.value:.0f} days",
                                            cfg.FONT["body"], cfg.CORAL).move_to(RIGHT * 2.8 + DOWN * 0.5))
    light = txt(f"light: more than {int(drift)} km a day", cfg.FONT["small"], cfg.WHITE).move_to(RIGHT * 2.8 + UP * 1.3)
    scene.play(FadeIn(device), FadeIn(truth), FadeIn(light), run_time=0.8)
    scene.add(wrong, readout_mob)
    scene.play(days.to(wrong, 3.0, rate_func=linear), run_time=3.6)
    wrong.clear_updaters()
    readout_mob.clear_updaters()
    finish(scene, t, fill=lambda s: [Indicate(readout_mob, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
