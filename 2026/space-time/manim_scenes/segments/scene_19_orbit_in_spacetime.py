"""Sequence 19 — an orbit in spacetime. Newton's view: the Earth circles the
Sun with an amber force arrow bending its path. Einstein's view: the arrow
fades and the Sun sits in the clock lattice; the Earth rides its circle
through the geometry, chip "falling freely". Add time: a 3D stage draws the
Earth's worldline as a computed helix winding up around the Sun's straight
worldline. "Drawn to scale": the helix pitch stretches until the spiral is
nearly a straight line, with chips ≈ 17 light-minutes across, one light-year
long, more than 30,000 times longer than wide (computed). Chip: nearly
straight. Two columns compare the pictures: Newton (mass → force →
acceleration, amber) and Einstein (matter & energy → geometry → geodesic,
cyan).
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene19OrbitInSpacetime(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "19")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Newton: a force bends the path --------------------------------------------------------------------
    centre = UP * 0.2
    R = 3.0
    sun = star_disc(centre, 0.75)
    ring = Ellipse(width=2 * R, height=2 * R * 0.6, stroke_color=cfg.GRID, stroke_width=3).move_to(centre)

    def earth_at() -> np.ndarray:
        a = 0.5 * clock.value
        return centre + R * np.array([np.cos(a), 0.6 * np.sin(a), 0])

    earth = earth_globe(earth_at(), 0.24)
    earth.add_updater(lambda m: m.move_to(earth_at()))
    pull = VecArrow(lambda: earth_at() + (centre - earth_at()) / np.linalg.norm(centre - earth_at()) * 0.3,
                    lambda: earth_at() + (centre - earth_at()) / np.linalg.norm(centre - earth_at()) * 1.4, cfg.FORCE,
                    width=0.09, tip_len=0.26)
    newton = chip("Newton: a force", cfg.FORCE, cfg.FONT["body"]).move_to(UP * 3.2)
    scene.play(FadeIn(sun), Create(ring), FadeIn(earth), run_time=1.0)
    scene.play(pull.grow_in(), FadeIn(newton), run_time=0.8)
    play_in(scene, t, 1, Indicate(pull.body, color=cfg.WHITE, scale_factor=1.0), run_time=2.0)

    # --- 1. Einstein: geometry, and free fall -------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(pull.fade_to(0.0), run_time=0.8)
    retire(scene, pull)
    earth.clear_updaters()
    scene.play(FadeOut(Group(sun, ring, earth, newton)), run_time=0.6)
    stage = Stage(UP * 0.6, zoom=1.0, yaw=0.5, pitch=0.45, sway=0.03)
    lattice = ClockLattice(mass=1.0)
    stage.add_body(lattice)
    lattice_mass(stage, (0.0, 0.0, 0.0), 0.45, cfg.STAR_SURFACE, glow=0.8)
    r_orbit = 2.3
    path = orbit_ring(stage, r_orbit, width=3.5)
    planet = TexturedGlobe(lambda: (r_orbit * np.cos(0.6 * clock.value), 0.0, r_orbit * np.sin(0.6 * clock.value)), 0.17)
    stage.add_body(planet)
    show(scene, stage, 1.0)
    einstein = chip("Einstein: falling freely", cfg.GEOMETRY, cfg.FONT["body"]).move_to(DOWN * 3.15)
    scene.play(FadeIn(einstein, shift=UP * 0.15), *stage.turn(yaw=0.8), run_time=2.0)
    play_in(scene, t, 2, *stage.turn(yaw=1.0), run_time=3.0)

    # --- 2. Add time: a helix around the Sun's worldline ------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.7, FadeOut(einstein))
    space = Stage(DOWN * 0.1 + LEFT * 1.0, zoom=1.05, yaw=0.5, pitch=0.25, sway=0.02)
    grow = Knob(0.0)
    squeeze = Knob(1.0)
    turns = 2.6
    radius = 1.6

    def helix() -> np.ndarray:
        """The Earth's worldline: a circle in space, carried up the time axis (picture pitch)."""
        pts = pm.earth_helix(turns * max(grow.value, 0.02), 4.4 / turns, radius * squeeze.value, 300)
        pts[:, 1] -= 2.2
        return pts

    sun_line = Curve(np.array([(0.0, -2.2, 0.0), (0.0, 2.4, 0.0)]), cfg.STAR_SURFACE, width=7.0)
    sun_line.bias = -1.0
    worldline = Curve(lambda: helix(), cfg.SPACETIME, width=5.0)
    worldline.bias = 2.0
    time_axis = Tag(txt("time", cfg.FONT["small"], cfg.MUTED), np.array([0.0, 2.7, 0.0]), UP * 0.1)
    space.add_body(sun_line, worldline)
    space.add_overlay(time_axis)
    show(scene, space, 0.8)
    scene.play(grow.to(space, 1.0, rate_func=linear), *space.turn(yaw=0.9), run_time=4.0)
    helix_tag = chip("a helix in spacetime", cfg.SPACETIME, cfg.FONT["body"]).move_to(RIGHT * 4.6 + UP * 3.1)
    play_in(scene, t, 3, FadeIn(helix_tag, shift=LEFT * 0.2), run_time=0.8)

    # --- 3. To scale: astonishingly stretched -----------------------------------------------------------------
    beat(scene, t, 3)
    scale_tag = chip("drawn to scale", cfg.WHITE, cfg.FONT["body"]).move_to(RIGHT * 4.6 + UP * 3.1)
    scene.play(fade_through(helix_tag, scale_tag), run_time=0.8)
    width_tag = txt(f"≈ {fx(pm.helix_width_light_minutes())} light-minutes across", cfg.FONT["small"], cfg.SPACETIME)
    length_tag = txt("1 light-year per loop", cfg.FONT["small"], cfg.SPACETIME)
    ratio_tag = txt(f"> {int(pm.helix_stretch() // 10000 * 10000):,}× longer than wide", cfg.FONT["small"], cfg.GOLD)
    tags = VGroup(width_tag, length_tag, ratio_tag).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 4.5 + UP * 0.6)
    fit_width(tags, 6.2)
    scene.play(FadeIn(width_tag, shift=LEFT * 0.2), run_time=0.7)
    scene.wait(1.4)
    scene.play(FadeIn(length_tag, shift=LEFT * 0.2), run_time=0.7)
    scene.play(squeeze.to(space, 4.4 / (turns * 2 * radius * pm.helix_stretch()), rate_func=smooth), run_time=3.6)
    scene.play(FadeIn(ratio_tag, shift=LEFT * 0.2), run_time=0.7)
    play_in(scene, t, 4, *space.turn(yaw=1.1), run_time=2.0)

    # --- 4. Very nearly straight ------------------------------------------------------------------------------
    beat(scene, t, 4)
    nearly = chip("very nearly straight", cfg.GEOMETRY, cfg.FONT["body"]).move_to(DOWN * 3.15)
    scene.play(FadeIn(nearly, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 5, *space.turn(yaw=1.1, pitch=0.15), run_time=4.0)

    # --- 5. Two pictures ----------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, space, 0.7, FadeOut(VGroup(scale_tag, tags, nearly)))
    left = VGroup(txt("Newton", cfg.FONT["section"], cfg.FORCE),
                  *[chip(s, cfg.FORCE, cfg.FONT["body"]) for s in ("mass", "force", "acceleration")])
    right = VGroup(txt("Einstein", cfg.FONT["section"], cfg.GEOMETRY),
                   *[chip(s, cfg.GEOMETRY, cfg.FONT["body"]) for s in ("matter & energy", "geometry", "geodesic motion")])
    for col in (left, right):
        col.arrange(DOWN, buff=0.45)
    left.move_to(LEFT * 3.6 + UP * 0.2)
    right.move_to(RIGHT * 3.6 + UP * 0.2)
    scene.play(FadeIn(left[0]), FadeIn(right[0]), run_time=0.6)
    for k in range(1, 4):
        scene.play(FadeIn(left[k], shift=DOWN * 0.1), run_time=0.5)
    for k in range(1, 4):
        scene.play(FadeIn(right[k], shift=DOWN * 0.1), run_time=0.5)
    finish(scene, t, fill=lambda s: [Indicate(right[2], color=cfg.WHITE, scale_factor=1.04, run_time=s)])
