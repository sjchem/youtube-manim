"""Sequence 42 — what spacetime really is. Newton's portrait and the old
picture: the Moon and the Earth joined by an amber force arrow across empty
space. Einstein's portrait: space and time take part. The cycle as a
triangle of chips, matter and energy → geometry → motion → back, with a
gold pulse running round it. A row of five small recaps: a falling apple,
an orbit, a bent beam of light, two merging black holes, and a ticking
clock. The film's hero returns: the clock lattice around a mass, its near
clocks slow and purple; question chips about quantum spacetime appear and
the camera glides in toward a single node (the Planck length, far below).
The lattice dims and the film's title card returns.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene42Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "42")
    stars = Starfield(presence=0.0, drift=0.03)
    scene.add(stars)

    # --- 0. Newton: an invisible force ----------------------------------------------------------------------
    newton = portrait("newton", "Isaac Newton", pm.HISTORY["newton"], height=3.4).move_to(LEFT * 4.6 + UP * 0.3)
    earth = earth_globe(RIGHT * 0.6 + DOWN * 0.2, 0.8, glow=0.6)
    moon = moon_disc(RIGHT * 5.0 + UP * 0.6, 0.32)
    pull = Arrow(moon.get_center() + LEFT * 0.4, earth.get_center() + RIGHT * 1.1 + UP * 0.2, buff=0, stroke_color=cfg.FORCE,
                 stroke_width=7, tip_length=0.3)
    scene.play(stars.tween("presence", 0.5), FadeIn(newton, shift=RIGHT * 0.2), run_time=1.0)
    scene.play(FadeIn(earth), FadeIn(moon), run_time=0.8)
    play_in(scene, t, 1, GrowArrow(pull), run_time=1.0)

    # --- 1. Einstein: space and time take part -----------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(Group(newton, pull)), run_time=0.6)
    einstein = portrait("einstein", "Albert Einstein", pm.HISTORY["general_relativity"], height=3.4).move_to(LEFT * 4.6 + UP * 0.3)
    scene.play(FadeIn(einstein, shift=RIGHT * 0.2), run_time=0.9)
    grid = warped_grid(lambda: [(earth.get_center(), 1.2)], centre=RIGHT * 2.4 + DOWN * 0.2, width=8.0, height=5.4,
                       lines=17, strength=0.8, reach=1.6, opacity=0.5)
    grid.clear_updaters()
    scene.play(FadeIn(grid), run_time=1.2)
    scene.bring_to_front(earth, moon)
    part = chip("space and time take part", cfg.GEOMETRY, cfg.FONT["body"]).move_to(RIGHT * 2.4 + DOWN * 3.2)
    play_in(scene, t, 2, FadeIn(part, shift=UP * 0.15), run_time=0.8)

    # --- 2. The cycle -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(Group(einstein, earth, moon, grid, part)), run_time=0.7)
    spots = [UP * 1.9, RIGHT * 3.6 + DOWN * 1.6, LEFT * 3.6 + DOWN * 1.6]
    nodes = VGroup(chip("matter & energy", cfg.MATTER, cfg.FONT["body"]).move_to(spots[0]),
                   chip("geometry", cfg.GEOMETRY, cfg.FONT["body"]).move_to(spots[1]),
                   chip("motion", cfg.WHITE, cfg.FONT["body"]).move_to(spots[2]))
    links = VGroup(*[CurvedArrow(nodes[i].get_center(), nodes[(i + 1) % 3].get_center(), angle=-PI / 5,
                                 stroke_color=cfg.MUTED, stroke_width=4, tip_length=0.2) for i in range(3)])
    for link, a, b in zip(links, nodes, [nodes[1], nodes[2], nodes[0]]):
        link.put_start_and_end_on(a.get_center() + (b.get_center() - a.get_center()) * 0.28,
                                  a.get_center() + (b.get_center() - a.get_center()) * 0.72)
    for k in range(3):
        scene.play(FadeIn(nodes[k], scale=1.05), Create(links[k]), run_time=0.9)
        scene.wait(0.5)
    pulse = Dot(radius=0.12, color=cfg.GOLD).move_to(links[0].get_start())
    play_in(scene, t, 3, *[Succession(*[MoveAlongPath(pulse, l, rate_func=linear) for l in links])], run_time=2.2)

    # --- 3. Every apple, orbit, beam, merger and clock -----------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(nodes, links, pulse)), run_time=0.6)
    xs = (-5.5, -2.75, 0.0, 2.75, 5.5)
    y = 0.4
    fruit = apple(0.34).move_to([xs[0], y + 0.8, 0])
    orbit = Group(Ellipse(width=1.9, height=1.2, stroke_color=cfg.SPACETIME, stroke_width=3).move_to([xs[1], y, 0]),
                   star_disc([xs[1] - 0.3, y, 0], 0.16, glow=0.4), earth_globe([xs[1] + 0.95, y, 0], 0.08))
    beam_pts = pm.weak_lens_path(0.45, 0.35, np.linspace(-1.1, 1.1, 60))
    beam = VGroup(VMobject(stroke_color=cfg.LIGHT, stroke_width=4).set_points_smoothly(
        [np.array([xs[2] + x, y + y_ - 0.1, 0]) for x, y_ in beam_pts]), star_disc([xs[2], y - 0.1, 0], 0.18, glow=0.4))
    merger = VGroup(*[Circle(radius=0.26, stroke_color=cfg.HORIZON, stroke_width=3, fill_color=cfg.VOID, fill_opacity=1)
                      .move_to([xs[3] + s * 0.36, y, 0]) for s in (-1, 1)],
                    *[Arc(radius=r, start_angle=0, angle=2 * PI, stroke_color=cfg.LIGHT, stroke_width=2,
                          stroke_opacity=0.6 - 0.15 * k).move_to([xs[3], y, 0]) for k, r in enumerate((0.85, 1.1))])
    tick = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, tick, 1.0)
    clock = clock_face([xs[4], y, 0], 0.6, cfg.NEAR_CLOCK, lambda: 1.6 * tick.value)
    words = ["falling\napple", "orbit", "bending\nlight", "merging\nblack holes", "your own\ntime"]
    icons = [fruit, orbit, beam, merger, clock]
    labels = VGroup(*[txt(w, cfg.FONT["small"], cfg.WHITE).move_to([x, y - 1.7, 0]) for w, x in zip(words, xs)])
    for icon, label in zip(icons, labels):
        scene.play(FadeIn(icon, scale=0.9), FadeIn(label), run_time=0.6)
        scene.wait(0.9)
    scene.play(fruit.animate(rate_func=rate_functions.ease_in_quad).shift(DOWN * 0.8), run_time=0.6)
    play_in(scene, t, 4, Indicate(labels[4], color=cfg.WHITE, scale_factor=1.1), run_time=1.0)

    # --- 4. The hero returns; quantum questions ---------------------------------------------------------------
    beat(scene, t, 4)
    clock.hand.clear_updaters()
    motor.clear_updaters()
    scene.play(FadeOut(Group(fruit, orbit, beam, merger, clock, labels)), run_time=0.7)
    stage = Stage(UP * 0.6, zoom=0.98, yaw=0.55, pitch=0.42, sway=0.03)
    lattice = ClockLattice(counts=(7, 5, 7), mass=1.0)
    stage.add_body(lattice)
    lattice_mass(stage, (0.0, 0.0, 0.0), 0.42, cfg.EARTH_BLUE, glow=0.6)
    show(scene, stage, 1.4)
    asks = [chip(q, cfg.WHITE, cfg.FONT["body"]).move_to(DOWN * 3.15)
            for q in ("must spacetime obey quantum mechanics?", "infinitely divisible?", "or does it break down?")]
    for a in asks:
        fit_width(a, 12.4)
    scene.play(FadeIn(asks[0], shift=UP * 0.15), *stage.turn(yaw=0.75), run_time=1.6)
    scene.wait(2.4)
    scene.play(fade_through(asks[0], asks[1]), *stage.turn(yaw=0.95), run_time=1.0)
    scene.wait(2.0)
    scene.play(fade_through(asks[1], asks[2]), run_time=0.8)
    play_in(scene, t, 5, *stage.turn(yaw=1.1), run_time=2.0)

    # --- 5. Down to the Planck length; the title returns -------------------------------------------------------
    beat(scene, t, 5)
    down = chip("down to the Planck length", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 3.15)
    scene.play(fade_through(asks[2], down), stage.zoom_to(1.7, rate_func=smooth), run_time=3.0)
    scene.wait(2.4)
    card = film_title().move_to(UP * 0.1)
    scene.play(FadeOut(down), stage.fade(stage, 0.3), stars.tween("presence", 0.4), FadeIn(card, scale=1.04), run_time=1.6)
    finish(scene, t, stage)
