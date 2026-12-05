"""Sequence 01 — every moment of your life. A faint starfield fades up and
the film's hero appears: a sparse clock lattice, a 3D grid of rulers whose nodes
are clocks, all ticking together in cyan. Four computed vignettes name what
gravity does: a person standing on the curve of the Earth, shaded Earth and Moon
on a depth-sorted 3D orbit, a differentially rotating spiral galaxy, and the film's lensed black
hole. "gravity". The old picture: the Moon circles the Earth while an amber
force arrow reaches across empty space toward it. Einstein's portrait (1915);
the arrow fades and the clock lattice returns around the Earth: the mass is
switched on, the rulers are drawn inward (schematic) and the clocks nearest
the Earth slow and turn purple (computed √(1 − r_s/r)); the Moon rides a
circle through the lattice with no arrow at all. Near and far clock faces make
the different rates visible beside the model, labelled schematic. Three short question chips
replace one another, an apple falls beside the lattice, and the film's title
card appears over it.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene01EveryMoment(Scene):
    def construct(self) -> None:
        play_scene(self)


def lattice_stage(at=ORIGIN, *, zoom: float = 0.95, yaw: float = 0.5, pitch: float = 0.42, mass: float = 0.0,
                  counts=(5, 3, 5)) -> tuple[Stage, ClockLattice]:
    stage = Stage(at, zoom=zoom, yaw=yaw, pitch=pitch, sway=0.03)
    lattice = ClockLattice(counts=counts, spacing=1.2, mass=mass, opacity=0.52, width=1.8)
    lattice.phase[:] = 0.0  # equal-rate clocks start in step
    lattice.keep_in_frame = True
    stage.add_body(lattice)
    return stage, lattice


def play_scene(scene: Scene) -> None:
    t = start(scene, "01")
    stars = Starfield(presence=0.0, drift=0.03)
    scene.add(stars)

    # --- 0. The hero: a flat lattice of rulers and clocks ----------------------------------------------
    stage, lattice = lattice_stage(UP * 0.35, zoom=1.22, pitch=0.5)
    scene.play(stars.tween("presence", 0.7), run_time=1.2)
    show(scene, stage, 2.0)
    play_in(scene, t, 1, *stage.turn(yaw=0.85), run_time=4.6, rate_func=smooth)

    # --- 1. Feet, Moon, galaxies, black holes ---------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.8)
    xs = (-5.4, -1.8, 1.8, 5.4)
    y = 0.45
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    ground = Arc(radius=6.0, start_angle=PI / 2 - 0.27, angle=0.54, stroke_color=cfg.EARTH_GREEN, stroke_width=9)
    ground.move_arc_center_to([xs[0], y - 7.3, 0])
    walker = person(2.5, cfg.WHITE).move_to([xs[0], y - 1.3 + 1.25 + 0.02, 0])
    feet = VGroup(ground, walker)

    moon_tile = Stage([xs[1], y, 0], zoom=0.96, yaw=0.35, pitch=0.65, presence=0.0)
    earth = TexturedGlobe((0.0, 0.0, 0.0), 0.52)
    moon = Ball(lambda: (1.45 * np.cos(0.9 * clock.value), 0.0, 1.45 * np.sin(0.9 * clock.value)),
                0.19, "#C9D3DA")
    orbit_ring(moon_tile, 1.45, cfg.CYAN, width=2.0, opacity=0.55)
    moon_tile.add_body(Halo(earth, cfg.EARTH_BLUE, peak=0.08), earth, moon)
    scene.add(moon_tile)

    galaxy = Stage([xs[2], y, 0], zoom=0.5, yaw=0.3, pitch=0.95, sway=0.0, presence=0.0)
    base = galaxy_points(700, cfg.SEED + 2, radius=3.2)
    radius = np.linalg.norm(base[:, [0, 2]], axis=1)
    galaxy.add_body(GlowDots(lambda: spin_y(base, 0.35 * clock.value / np.sqrt(0.3 + radius)), cfg.CYAN,
                             radius=0.035, reach=2.4))
    scene.add(galaxy)

    hole, _ = hero(scene, [xs[3], y, 0], zoom=0.18, inclination=1.36, stars=False, r_out=9.0)
    names = ("your feet", "the Moon", "galaxies", "black holes")
    labels = VGroup(*[txt(n, cfg.FONT["tiny"], cfg.MUTED).move_to([x, y - 2.2, 0]) for n, x in zip(names, xs)])
    scene.play(FadeIn(feet, shift=UP * 0.2), FadeIn(labels[0]), run_time=1.0)
    scene.wait(1.6)
    scene.play(moon_tile.fade(moon_tile, 1.0), FadeIn(labels[1]), run_time=1.0)
    scene.wait(1.8)
    scene.play(galaxy.fade(galaxy, 1.0), FadeIn(labels[2]), run_time=1.0)
    scene.wait(2.2)
    play_in(scene, t, 2, hole.tween("presence", 1.0), FadeIn(labels[3]), run_time=1.4)

    # --- 2. We call it gravity ----------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(feet), moon_tile.fade(moon_tile, 0.0), FadeOut(labels), galaxy.fade(galaxy, 0.0),
               hole.tween("presence", 0.0), run_time=0.8)
    retire(scene, galaxy, hole, moon_tile)
    word = txt("gravity", cfg.FONT["hero"], cfg.WHITE).move_to(UP * 0.3)
    play_in(scene, t, 3, FadeIn(word, scale=1.08), run_time=1.0)

    # --- 3. The old picture: a force across empty space ----------------------------------------------
    beat(scene, t, 3)
    centre = LEFT * 1.4 + UP * 0.2
    big_earth = earth_globe(centre, 1.0)
    R = 4.6

    def moon_at() -> np.ndarray:
        a = 0.35 * clock.value + 0.6
        return centre + R * np.array([np.cos(a), 0.62 * np.sin(a), 0])

    big_orbit = Ellipse(width=2 * R, height=2 * R * 0.62, stroke_color=cfg.GRID, stroke_width=2.5).move_to(centre)
    big_moon = moon_disc(moon_at(), 0.36)
    big_moon.add_updater(lambda m: m.move_to(moon_at()))

    def pull_tip() -> np.ndarray:
        p = moon_at()
        d = centre - p
        return p + d / np.linalg.norm(d) * 2.0

    pull = VecArrow(lambda: moon_at() + (centre - moon_at()) / np.linalg.norm(centre - moon_at()) * 0.45, pull_tip,
                    cfg.FORCE, width=0.13, tip_len=0.38)
    old = chip("an invisible pull?", cfg.FORCE, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeOut(word), FadeIn(big_earth), Create(big_orbit), FadeIn(big_moon), run_time=1.0)
    scene.play(pull.grow_in(), FadeIn(old), run_time=1.0)
    play_in(scene, t, 4, Indicate(pull.body, color=cfg.WHITE, scale_factor=1.0), run_time=1.4)

    # --- 4. Einstein, 1915: the Moon follows geometry ---------------------------------------------------
    beat(scene, t, 4)
    einstein = portrait("einstein", "Albert Einstein", pm.HISTORY["general_relativity"], height=3.2)
    einstein.move_to(RIGHT * 5.6 + UP * 0.9)
    scene.play(FadeIn(einstein, shift=LEFT * 0.2), run_time=1.0)
    scene.wait(3.0)
    no_pull = cross_mark(0.36).move_to(pull.body.get_center())
    scene.play(Create(no_pull), run_time=0.6)
    scene.play(pull.fade_to(0.0), FadeOut(no_pull), FadeOut(old), run_time=0.8)
    scene.wait(1.4)
    # The same Earth and Moon, now inside the lattice.
    big_moon.clear_updaters()
    retire(scene, pull)
    scene.play(FadeOut(Group(big_earth, big_orbit, big_moon)), FadeOut(einstein), run_time=0.9)
    stage, lattice = lattice_stage(LEFT * 1.2 + UP * 0.7, zoom=1.05, yaw=0.55, pitch=0.55, mass=0.0)
    earth_ball = lattice_mass(stage, (0.0, 0.0, 0.0), 0.42, cfg.EARTH_BLUE, glow=0.6)
    orbit_r = 2.35
    moon_path = orbit_ring(stage, orbit_r, width=3.0)
    for arc in moon_path:
        arc.presence = 0.0
    moon_ball = Ball(lambda: (orbit_r * np.cos(0.55 * clock.value), 0.0, orbit_r * np.sin(0.55 * clock.value)), 0.17,
                     "#C9D3DA")
    stage.add_body(moon_ball)
    show(scene, stage, 1.0)
    play_in(scene, t, 5, set_attr(stage, lattice, "mass", 1.0, rate_func=smooth),
            *[stage.fade(arc, 1.0) for arc in moon_path], run_time=3.0)

    # --- 5. Matter shapes geometry; geometry decides the motion ----------------------------------------
    beat(scene, t, 5)
    flow = VGroup(txt("matter", cfg.FONT["body"], cfg.MATTER), eq(r"\rightarrow", cfg.FONT["body"], cfg.MUTED),
                  txt("geometry", cfg.FONT["body"], cfg.GEOMETRY), eq(r"\rightarrow", cfg.FONT["body"], cfg.MUTED),
                  txt("motion", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3).move_to(DOWN * 3.15)
    near_rate, far_rate = lattice.rates(np.array([[0.75, 0, 0], [2.4, 1.2, 2.4]]))
    clocks = VGroup(clock_face(RIGHT * 5.4 + UP * 1.9, 0.58, cfg.NEAR_CLOCK,
                              lambda: 1.8 * near_rate * clock.value, label="near"),
                    clock_face(RIGHT * 5.4 + DOWN * 0.4, 0.58, cfg.FAR_CLOCK,
                              lambda: 1.8 * far_rate * clock.value, label="far"))
    schematic = txt("schematic", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 5.4 + DOWN * 2.2)
    scene.play(*stage.turn(yaw=0.95, pitch=0.55), FadeIn(flow[:3], shift=UP * 0.15),
               FadeIn(clocks), FadeIn(schematic), run_time=2.0)
    play_in(scene, t, 6, FadeIn(flow[3:], shift=UP * 0.15), *stage.turn(yaw=1.15), run_time=2.0)

    # --- 6. Deeper questions -------------------------------------------------------------------------
    beat(scene, t, 6)
    questions = [chip(q, cfg.WHITE, cfg.FONT["body"]).move_to(DOWN * 3.1)
                 for q in ("bend what, exactly?", "into another dimension?", "why would time make things fall?")]
    scene.play(fade_through(flow, questions[0]), FadeOut(clocks), FadeOut(schematic), run_time=0.8)
    scene.wait(2.4)
    scene.play(fade_through(questions[0], questions[1]), *stage.turn(yaw=1.35), run_time=1.0)
    scene.wait(2.0)
    scene.play(fade_through(questions[1], questions[2]), run_time=0.8)
    fruit = apple(0.26).move_to(RIGHT * 5.6 + UP * 2.6)
    scene.play(FadeIn(fruit), run_time=0.5)
    drop = (DOWN * 1.9)[1] - fruit.get_center()[1]
    play_in(scene, t, 7, fruit.animate(rate_func=rate_functions.ease_in_quad).shift(UP * drop), run_time=1.0)

    # --- 7. The title ---------------------------------------------------------------------------------
    beat(scene, t, 7)
    card = film_title().move_to(UP * 0.1)
    scene.play(FadeOut(questions[2]), FadeOut(fruit), stage.fade(stage, 0.35), stars.tween("presence", 0.5),
               FadeIn(card, scale=1.04), run_time=1.4)
    finish(scene, t, stage)
