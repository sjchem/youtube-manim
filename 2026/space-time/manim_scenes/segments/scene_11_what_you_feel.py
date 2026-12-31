"""Sequence 11 — what you actually feel. The Earth with the space station on
its orbit (altitude to scale against the Earth's radius); a chip reads that
gravity there is still ≈ 90% of its surface value (computed g(R+h)/g(R)). The
station and the astronaut inside it ride the same orbit: everything falls
together. Four panels, standing, falling, orbiting and a rocket, each with a
live teal accelerometer whose needle swings to its reading: 9.81, 0, 0, 9.81
m/s². Zoom on a foot on the floor: two rows of atoms, and short amber arrows
where the floor's atoms push electrically on the foot's. A spacetime diagram
(height across, time up): the cyan free-fall worldline curves away (computed
½gt²), while the standing worldline goes straight up, held off its natural
path by an amber push from the ground. Boxed: weight is being prevented from
falling.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene11WhatYouFeel(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "11")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. The station: gravity still about 90% ---------------------------------------------------------
    centre = LEFT * 2.6 + DOWN * 0.2
    R = 2.6
    altitude = R * pm.ISS_ALTITUDE / pm.R_EARTH
    orbit_r = R + max(altitude, 0.16)
    planet = earth_globe(centre, R)
    ring = Circle(radius=orbit_r, stroke_color=cfg.SPACETIME, stroke_width=3, stroke_opacity=0.7).move_to(centre)

    def iss_at() -> np.ndarray:
        a = 0.35 * clock.value + 1.2
        return centre + orbit_r * np.array([np.cos(a), np.sin(a), 0])

    station = VGroup(Rectangle(width=0.8, height=0.14, stroke_width=0, fill_color=cfg.METAL, fill_opacity=1),
                     Rectangle(width=0.14, height=0.6, stroke_width=0, fill_color=cfg.BLUE, fill_opacity=1).shift(LEFT * 0.32),
                     Rectangle(width=0.14, height=0.6, stroke_width=0, fill_color=cfg.BLUE, fill_opacity=1).shift(RIGHT * 0.32))
    station.add_updater(lambda m: m.move_to(iss_at()))
    frac = pm.iss_gravity_fraction()
    strength = chip(f"gravity ≈ {fx(round(100 * frac, -1))}%", cfg.FORCE, cfg.FONT["body"]).move_to(RIGHT * 4.4 + UP * 1.6)
    scene.play(FadeIn(planet), Create(ring), FadeIn(station), run_time=1.2)
    scene.wait(1.4)
    scene.play(FadeIn(strength, shift=LEFT * 0.2), run_time=0.8)
    pull = VecArrow(lambda: iss_at() + (centre - iss_at()) / orbit_r * 0.25,
                    lambda: iss_at() + (centre - iss_at()) / orbit_r * 1.05, cfg.FORCE, width=0.08, tip_len=0.22)
    play_in(scene, t, 1, pull.grow_in(), run_time=0.8)

    # --- 1. Everything falls together ---------------------------------------------------------------------
    beat(scene, t, 1)
    together = chip("all falling together", cfg.SPACETIME, cfg.FONT["body"]).move_to(RIGHT * 4.4 + DOWN * 0.4)
    crew = astronaut(1.6).move_to(RIGHT * 4.4 + DOWN * 2.4)
    scene.play(FadeIn(together, shift=LEFT * 0.2), FadeIn(crew), run_time=1.0)
    scene.play(crew.animate.rotate(0.4).shift(UP * 0.15), run_time=3.0, rate_func=smooth)
    play_in(scene, t, 2, crew.animate.rotate(0.2), run_time=2.0)

    # --- 2–3. An accelerometer in four situations ------------------------------------------------------------
    beat(scene, t, 2)
    station.clear_updaters()
    retire(scene, pull)
    scene.play(FadeOut(Group(planet, ring, station, strength, together, crew)), run_time=0.7)
    names = ("standing", "falling", "orbiting", "rocket")
    xs = (-5.4, -1.8, 1.8, 5.4)
    knobs = [Knob(0.0) for _ in names]
    meters, frames, tags = VGroup(), VGroup(), VGroup()
    for name, x, k in zip(names, xs, knobs):
        frames.add(panel(3.4, 5.0).move_to([x, 0.2, 0]))
        meters.add(accelerometer(lambda k=k: k.value, radius=1.05).move_to([x, 1.2, 0]))
        tags.add(txt(name, cfg.FONT["small"], cfg.WHITE).move_to([x, -2.75, 0]))
    icons = VGroup(person(1.3).move_to([xs[0], -1.15, 0]), person(1.3).rotate(0.3).move_to([xs[1], -1.0, 0]),
                   astronaut(1.2).move_to([xs[2], -1.05, 0]), rocket_icon(1.5).rotate(PI / 2).move_to([xs[3], -1.05, 0]))
    ground = Line([xs[0] - 1.2, -1.85, 0], [xs[0] + 1.2, -1.85, 0], stroke_color=cfg.EARTH_GREEN, stroke_width=5)
    scene.play(FadeIn(frames), FadeIn(meters), FadeIn(tags), FadeIn(icons), Create(ground), run_time=1.0)
    scene.play(knobs[0].to(meters[0], pm.ACCELEROMETER["standing"], rate_func=smooth), run_time=1.6)
    play_in(scene, t, 3, Indicate(tags[0], color=cfg.MEASURE), run_time=1.2)

    beat(scene, t, 3)
    scene.play(Indicate(meters[1], color=cfg.WHITE, scale_factor=1.04), run_time=1.0)
    scene.wait(0.6)
    scene.play(Indicate(meters[2], color=cfg.WHITE, scale_factor=1.04), run_time=1.0)
    scene.wait(0.8)
    play_in(scene, t, 4, knobs[3].to(meters[3], pm.ACCELEROMETER["rocket"], rate_func=smooth), run_time=1.6)

    # --- 4. What you feel is the ground pushing ----------------------------------------------------------------
    beat(scene, t, 4)
    for m in meters:
        for part in m.get_family():
            part.clear_updaters()
    scene.play(FadeOut(VGroup(frames, meters, tags, icons, ground)), run_time=0.7)
    rows = VGroup()
    foot = VGroup(*[Circle(radius=0.32, stroke_width=0, fill_color=cfg.SKIN, fill_opacity=0.9).move_to([x, 0.55, 0])
                    for x in np.arange(-4.8, 4.81, 0.8)])
    floor_atoms = VGroup(*[Circle(radius=0.32, stroke_width=0, fill_color=cfg.STEEL, fill_opacity=0.9).move_to([x, -0.55, 0])
                           for x in np.arange(-4.8, 4.81, 0.8)])
    rows.add(foot, floor_atoms)
    labels = VGroup(txt("your foot", cfg.FONT["small"], cfg.SKIN).move_to(UP * 1.5),
                    txt("the floor", cfg.FONT["small"], cfg.STEEL).move_to(DOWN * 1.5))
    scene.play(FadeIn(foot, shift=DOWN * 0.3), FadeIn(floor_atoms, shift=UP * 0.3), FadeIn(labels), run_time=1.2)
    pushes = VGroup(*[VecArrow([x, -0.18, 0], [x, 0.42, 0], cfg.FORCE, width=0.06, tip_len=0.16, live=False)
                      for x in np.arange(-4.4, 4.41, 1.6)])
    scene.play(LaggedStart(*[FadeIn(a, shift=UP * 0.1) for a in pushes], lag_ratio=0.12), run_time=1.6)
    electric = chip("electric push", cfg.FORCE, cfg.FONT["body"]).move_to(DOWN * 3.0)
    scene.play(FadeIn(electric, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 5, Wiggle(foot, scale_value=1.02), run_time=1.6)

    # --- 5. Pushed off your natural path through spacetime ---------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(rows, labels, pushes, electric)), run_time=0.7)
    d = Diagram(LEFT * 1.2 + DOWN * 3.0, unit=1.1, x_range=(-4.2, 3.2), t_range=(0, 5.4), x_label="height",
                t_label="ct", grid=True)
    g = 0.32                                                     # picture units: height falls as ½ g t²
    free = [(-0.5 * g * s * s, s) for s in np.linspace(0, 4.6, 60)]
    natural = d.path(free, cfg.SPACETIME, 5)
    held = d.path([(0, 0), (0, 4.8)], cfg.WHITE, 6)
    ground_line = Line(d.c2p(0.12, 0), d.c2p(0.12, 4.8), stroke_color=cfg.EARTH_GREEN, stroke_width=4)
    push_arrow = VecArrow(d.c2p(-1.1, 2.4), d.c2p(-0.12, 2.4), cfg.FORCE, width=0.09, tip_len=0.26)
    tag_free = txt("falling freely", cfg.FONT["small"], cfg.SPACETIME).next_to(d.c2p(*free[-1]), UP, buff=0.2)
    tag_held = txt("standing", cfg.FONT["small"], cfg.WHITE).next_to(d.c2p(0.12, 3.6), RIGHT, buff=0.3)
    scene.play(FadeIn(d), run_time=0.8)
    scene.play(Create(natural), FadeIn(tag_free), run_time=1.6)
    scene.play(Create(held), FadeIn(tag_held), run_time=1.2)
    scene.play(push_arrow.grow_in(), run_time=0.8)
    weight = boxed(VGroup(txt("weight =", cfg.FONT["body"], cfg.GOLD),
                          txt("being stopped", cfg.FONT["body"], cfg.GOLD),
                          txt("from falling", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.18)).move_to(RIGHT * 4.6 + UP * 0.6)
    scene.play(FadeIn(weight, scale=1.04), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(natural, color=cfg.WHITE, run_time=s)])
