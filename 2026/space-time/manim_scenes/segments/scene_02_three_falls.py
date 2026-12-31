"""Sequence 02 — three falls, one mystery. Three empty columns fill one by
one: an apple drops from a tree (constant acceleration), the Earth circles the
Sun on a live orbit, and a gold ray of starlight bends as it passes a distant
galaxy (the weak-field lens path, bend exaggerated and labelled). Chips under
them read "mass", "mass" and m₀ = 0 for the photon, and all three light up
together. The columns fold into one clock lattice around a mass, where the
same three motions are drawn as three paths through one geometry. Then the
surprise: an astronaut floats above the curve of the Earth while a teal
accelerometer reads exactly zero. A time axis from Newton's 1687 to 1915 hands
the story to Newton.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene02ThreeFalls(Scene):
    def construct(self) -> None:
        play_scene(self)


def tree(at) -> VGroup:
    at = np.asarray(at, dtype=float)
    trunk = RoundedRectangle(width=0.32, height=1.9, corner_radius=0.08, stroke_width=0, fill_color="#7A4A2A",
                             fill_opacity=1).move_to(at + DOWN * 0.95)
    crown = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=c, fill_opacity=1).move_to(at + off)
                     for r, c, off in ((0.85, "#3E8E52", UP * 0.45), (0.65, "#4FA463", LEFT * 0.55 + UP * 0.2),
                                       (0.6, "#4FA463", RIGHT * 0.6 + UP * 0.25))])
    return VGroup(trunk, crown)


def play_scene(scene: Scene) -> None:
    t = start(scene, "02")
    xs = (-4.8, 0.0, 4.8)
    y = 0.6
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Three things with nothing in common ----------------------------------------------------------
    frames = VGroup(*[RoundedRectangle(width=4.3, height=4.6, corner_radius=0.2, stroke_color=cfg.GRID,
                                       stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.5).move_to([x, y, 0])
                      for x in xs])
    play_in(scene, t, 1, LaggedStart(*[FadeIn(f, shift=UP * 0.2) for f in frames], lag_ratio=0.3), run_time=1.8)

    # --- 1. An apple, the Earth, starlight ---------------------------------------------------------------
    beat(scene, t, 1)
    oak = tree([xs[0] - 0.7, y + 1.1, 0])
    grass = Line([xs[0] - 1.9, y - 1.75, 0], [xs[0] + 1.9, y - 1.75, 0], stroke_color=cfg.EARTH_GREEN, stroke_width=6)
    fruit = apple(0.22).move_to([xs[0] + 0.55, y + 0.9, 0])
    scene.play(FadeIn(oak), Create(grass), FadeIn(fruit), run_time=0.8)
    scene.play(fruit.animate(rate_func=rate_functions.ease_in_quad).move_to([xs[0] + 0.55, y - 1.75 + 0.24, 0]),
               run_time=0.9)

    sun_c = np.array([xs[1], y, 0.0])
    sun = star_disc(sun_c, 0.5)
    ring = Circle(radius=1.55, stroke_color=cfg.GRID, stroke_width=2.5).move_to(sun_c)
    planet = earth_globe(sun_c + RIGHT * 1.55, 0.17, glow=0.5)
    planet.add_updater(lambda m: m.move_to(sun_c + 1.55 * np.array([np.cos(0.7 * clock.value),
                                                                     np.sin(0.7 * clock.value), 0])))
    scene.play(FadeIn(sun), Create(ring), FadeIn(planet), run_time=1.0)
    scene.wait(1.3)

    gal_c = np.array([xs[2], y - 0.35, 0.0])
    galaxy = glow_blob(gal_c, 1.5, 0.6, cfg.CYAN, peak=0.3, angle=0.25)
    path = pm.weak_lens_path(0.95, 0.5, np.linspace(-1.95, 1.95, 90))
    ray = VMobject(stroke_color=cfg.LIGHT, stroke_width=5).set_points_smoothly([gal_c + [x, yy, 0] for x, yy in path])
    ray_glow = ray.copy().set_stroke(cfg.LIGHT, width=14, opacity=0.18)
    straight = DashedLine(gal_c + [-1.95, 0.95, 0], gal_c + [1.95, 0.95, 0], stroke_color=cfg.MUTED, stroke_width=2.5,
                          dash_length=0.1)
    scene.play(FadeIn(galaxy), run_time=0.6)
    scene.play(Create(ray), Create(ray_glow), FadeIn(straight), run_time=1.6)
    note = txt("bend exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to([xs[2], y - 1.9, 0])
    play_in(scene, t, 2, FadeIn(note), run_time=0.6)

    # --- 2. Mass, mass, no rest mass: all steered ---------------------------------------------------------
    beat(scene, t, 2)
    marks = VGroup(chip("mass", cfg.MATTER, cfg.FONT["small"]), chip("mass", cfg.MATTER, cfg.FONT["small"]),
                   eq_chip(r"m_0 = 0", cfg.LIGHT, cfg.FONT["small"]))
    for m, x in zip(marks, xs):
        m.move_to([x, -2.35, 0])
    scene.play(FadeIn(marks[0], shift=UP * 0.15), run_time=0.6)
    scene.wait(1.1)
    scene.play(FadeIn(marks[1], shift=UP * 0.15), run_time=0.6)
    scene.wait(1.2)
    scene.play(FadeIn(marks[2], shift=UP * 0.15), FadeOut(note), run_time=0.6)
    scene.wait(2.6)
    play_in(scene, t, 3, LaggedStart(*[f.animate.set_stroke(cfg.SPACETIME, width=5) for f in frames], lag_ratio=0.2),
            run_time=1.4)

    # --- 3. One theory: three paths through one geometry --------------------------------------------------
    beat(scene, t, 3)
    planet.clear_updaters()
    scene.play(FadeOut(Group(frames, oak, grass, fruit, sun, ring, planet, galaxy, ray, ray_glow, straight, marks)),
               run_time=0.8)
    stage = Stage(UP * 0.7, zoom=0.98, yaw=0.45, pitch=0.4, sway=0.03)
    lattice = ClockLattice(mass=1.0)
    stage.add_body(lattice)
    lattice_mass(stage, (0.0, 0.0, 0.0), 0.45, cfg.STAR_SURFACE, glow=0.8)
    r_orbit = 2.2
    orbit_curves = orbit_ring(stage, r_orbit, width=3.5)
    orbiter = TexturedGlobe(lambda: (r_orbit * np.cos(0.6 * clock.value), 0.0, r_orbit * np.sin(0.6 * clock.value)), 0.15)
    drop_line = Curve([(0.0, y_, 0.0) for y_ in np.linspace(2.9, 0.55, 30)], cfg.SPACETIME, width=4.0)
    ray3d = Curve([(x_, yy, 1.0) for x_, yy in pm.weak_lens_path(1.4, 0.45, np.linspace(-3.6, 3.6, 80))], cfg.LIGHT,
                  width=4.5)
    for body in (*orbit_curves, drop_line, ray3d):
        body.presence = 0.0
    stage.add_body(orbiter, drop_line, ray3d)
    show(scene, stage, 1.0)
    scene.play(stage.fade(drop_line, 1.0), *[stage.fade(arc, 1.0) for arc in orbit_curves], stage.fade(ray3d, 1.0), run_time=1.6)
    one = chip("one geometry, three paths", cfg.SPACETIME, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(one, shift=UP * 0.15), *stage.turn(yaw=0.75), run_time=1.6)
    play_in(scene, t, 4, *stage.turn(yaw=0.95, pitch=0.48), run_time=3.0)

    # --- 4. Falling freely feels no force -----------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.8, FadeOut(one))
    planet_big = earth_globe(DOWN * 16.6, 13.0, glow=1.0)
    planet_big.keep_in_frame = False
    floater = astronaut(3.3).move_to(LEFT * 2.6 + UP * 0.6)
    reading = Knob(pm.ACCELEROMETER["orbiting"])
    meter = accelerometer(lambda: reading.value, radius=1.5).move_to(RIGHT * 3.9 + UP * 1.0)
    meter_label = txt("accelerometer", cfg.FONT["tiny"], cfg.MEASURE).next_to(meter, DOWN, buff=0.2)
    scene.play(FadeIn(planet_big, shift=UP * 0.4), run_time=1.2)
    scene.play(FadeIn(floater, shift=DOWN * 0.2), run_time=1.0)
    scene.play(FadeIn(meter), FadeIn(meter_label), run_time=1.0)
    scene.play(floater.animate.rotate(0.35).shift(UP * 0.25 + RIGHT * 0.3), run_time=3.2, rate_func=smooth)
    weightless = chip("weightless", cfg.MEASURE, cfg.FONT["body"]).move_to(UP * 3.3 + LEFT * 2.6)
    play_in(scene, t, 5, FadeIn(weightless, shift=UP * 0.15), floater.animate.rotate(0.15), run_time=1.4)

    # --- 5. Back to Newton --------------------------------------------------------------------------------
    beat(scene, t, 5)
    for part in meter.get_family():
        part.clear_updaters()
    scene.play(FadeOut(Group(planet_big, floater, meter, meter_label, weightless)), run_time=0.8)
    line = timeline([pm.HISTORY["newton"], pm.HISTORY["general_relativity"]], x0=-5.6, x1=5.6, y=-0.8)
    newton_dot = line.nodes[0]
    span = Line([line.xs[0], -0.8, 0], [line.xs[1], -0.8, 0], stroke_color=cfg.FORCE, stroke_width=10)
    reign = txt("Newton's gravity", cfg.FONT["body"], cfg.FORCE).move_to(UP * 0.4)
    scene.play(FadeIn(line), run_time=1.0)
    scene.play(Create(span), FadeIn(reign, shift=UP * 0.15), Indicate(newton_dot, color=cfg.WHITE), run_time=2.2)
    finish(scene, t, fill=lambda s: [Indicate(line.labels[1], color=cfg.WHITE, scale_factor=1.12, run_time=s)])
