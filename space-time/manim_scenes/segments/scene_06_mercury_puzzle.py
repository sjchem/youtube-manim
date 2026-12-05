"""Sequence 06 — Mercury's stubborn orbit. The Sun, and Mercury tracing a
computed ellipse whose long axis turns a little every orbit, leaving a faint
rosette (turning exaggerated, labelled). A white perihelion marker rides the
closest point and its direction line rotates. The perihelion budget as two
bars (Clemence's values): the other planets' Newtonian tugs explain the long
amber bar; a short red bar is left over: 43″ per century (computed from
general relativity's 6πGM/(a(1−e²)c²)). The leftover as an angle: an eye, a
thin teal wedge and a coin 115 m away. Newton's stage: a rigid lattice of
rulers and clocks that all flash together, "absolute space, absolute time".
A mass appears and the same lattice bends, its clocks falling out of step and
turning purple near the mass: "gravity → geometry". The lattice turns, and a
cyan chip names it: spacetime.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene06MercuryPuzzle(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "06")

    # --- 0. Mercury's ellipse slowly turns ------------------------------------------------------------------
    centre = LEFT * 2.2 + UP * 0.2
    unit = 2.25
    shift = 0.3                         # radians per orbit: exaggerated for visibility
    turns = 3.4
    orbit_pts = pm.precessing_orbit(turns, e=0.5, shift_per_orbit=shift, samples=1400)
    pts = [centre + unit * np.array([x, y_, 0.0]) for x, y_ in orbit_pts]
    sun = star_disc(centre, 0.42)
    progress = Knob(0.0)

    def index() -> int:
        return int(np.clip(progress.value, 0, 1) * (len(pts) - 1))

    trail = always_redraw(lambda: VMobject(stroke_color=cfg.SPACETIME, stroke_width=3.5, stroke_opacity=0.75)
                          .set_points_smoothly(pts[:max(2, index() + 1)]))
    mercury = glow_dot(pts[0], "#C7B8A6", 0.11)
    mercury.add_updater(lambda m: m.move_to(pts[index()]))
    note = txt("turning exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 4.4 + DOWN * 3.1)
    scene.play(FadeIn(sun), FadeIn(note), run_time=0.8)
    scene.add(trail, mercury)
    play_in(scene, t, 1, progress.to(trail, 0.62, rate_func=linear), run_time=8.6)

    # --- 1. The perihelion --------------------------------------------------------------------------------
    beat(scene, t, 1)

    def perihelion_angle() -> float:
        k = (1 - shift / (2 * np.pi))
        phi = np.linspace(0, 2 * np.pi * turns, len(pts))[index()]
        return np.floor(k * phi / (2 * np.pi) + 1e-9) * 2 * np.pi / k

    def perihelion_point() -> np.ndarray:
        a = perihelion_angle()
        r = 1.0 / (1 + 0.5)
        return centre + unit * r * np.array([np.cos(a), np.sin(a), 0])

    axis_line = always_redraw(lambda: DashedLine(centre, centre + (perihelion_point() - centre) * 2.0,
                                                 stroke_color=cfg.WHITE, stroke_width=3, dash_length=0.12))
    marker = Dot(perihelion_point(), radius=0.1, color=cfg.WHITE)
    marker.add_updater(lambda m: m.move_to(perihelion_point()))
    label = txt("perihelion", cfg.FONT["small"], cfg.WHITE).move_to(RIGHT * 4.4 + UP * 2.6)
    scene.add(axis_line)
    scene.play(FadeIn(marker), FadeIn(label), progress.to(trail, 0.8, rate_func=linear), run_time=2.6)
    play_in(scene, t, 2, progress.to(trail, 1.0, rate_func=linear), run_time=3.4)

    # --- 2. Newton explains most of it; a sliver is left over ------------------------------------------------
    beat(scene, t, 2)
    for mob in (trail, mercury, axis_line, marker):
        mob.clear_updaters()
    scene.play(VGroup(sun, trail, mercury, axis_line, marker).animate.scale(0.5).move_to(LEFT * 5.2 + UP * 0.6), FadeOut(note),
               FadeOut(label), run_time=1.0)
    budget = pm.MERCURY_BUDGET
    leftover = pm.mercury_arcsec_per_century()
    scale = 7.0 / budget["observed"]
    x0 = -1.2
    planets = Rectangle(width=budget["planets"] * scale, height=0.7, stroke_width=0, fill_color=cfg.FORCE,
                        fill_opacity=0.9).move_to([x0 + budget["planets"] * scale / 2, 1.0, 0])
    extra = Rectangle(width=leftover * scale, height=0.7, stroke_width=0, fill_color=cfg.WARNING,
                      fill_opacity=0.95).next_to(planets, RIGHT, buff=0.04)
    p_label = txt("other planets' tugs", cfg.FONT["small"], cfg.FORCE).next_to(planets, UP, buff=0.22)
    p_label.align_to(planets, LEFT)
    e_label = txt(f"{fx(leftover)}″ per century", cfg.FONT["body"], cfg.WARNING).next_to(extra, DOWN, buff=0.45)
    e_label.align_to(extra, RIGHT)
    pointer = Line(extra.get_bottom(), e_label.get_top() + UP * 0.05, stroke_color=cfg.WARNING, stroke_width=3)
    scene.play(GrowFromEdge(planets, LEFT), FadeIn(p_label), run_time=1.6)
    scene.wait(3.0)
    scene.play(GrowFromEdge(extra, LEFT), run_time=0.8)
    play_in(scene, t, 3, Create(pointer), FadeIn(e_label, shift=UP * 0.1), run_time=1.0)

    # --- 3. A coin seen from more than a hundred metres -------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(sun, trail, mercury, axis_line, marker, planets, extra, p_label, pointer)),
               run_time=0.6)
    scene.play(e_label.animate.move_to(UP * 2.9), run_time=0.5)
    eye_at = LEFT * 6.0 + DOWN * 0.4
    eye = VGroup(Ellipse(width=0.9, height=0.5, stroke_color=cfg.WHITE, stroke_width=4),
                 Circle(radius=0.15, stroke_width=0, fill_color=cfg.MEASURE, fill_opacity=1)).move_to(eye_at)
    coin_at = RIGHT * 6.0 + DOWN * 0.4
    coin = VGroup(Circle(radius=0.32, stroke_color="#B88A2E", stroke_width=4, fill_color=cfg.GOLD, fill_opacity=0.9),
                  Circle(radius=0.22, stroke_color="#B88A2E", stroke_width=2)).move_to(coin_at)
    wedge = Polygon(eye_at + RIGHT * 0.45, coin_at + UP * 0.32, coin_at + DOWN * 0.32, stroke_color=cfg.MEASURE,
                    stroke_width=2, fill_color=cfg.MEASURE, fill_opacity=0.2)
    distance = pm.coin_distance_for(leftover)
    span = DoubleArrow(eye_at + DOWN * 0.9, coin_at + DOWN * 0.9, stroke_color=cfg.MUTED, stroke_width=3, buff=0,
                       tip_length=0.2)
    dist_label = txt(f"{fx(distance)} m", cfg.FONT["body"], cfg.WHITE).next_to(span, DOWN, buff=0.2)
    scene.play(FadeIn(eye), FadeIn(coin), run_time=0.8)
    scene.play(Create(wedge), run_time=1.2)
    scene.play(GrowFromCenter(span), FadeIn(dist_label), run_time=1.0)
    scene.wait(3.0)
    nobody = chip("unexplained", cfg.WARNING, cfg.FONT["body"]).move_to(DOWN * 3.15)
    play_in(scene, t, 4, FadeIn(nobody, shift=UP * 0.15), run_time=0.8)

    # --- 4. Newton's stage: absolute space, one clock for everyone ------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(eye, coin, wedge, span, dist_label, e_label, nobody)), run_time=0.8)
    stage = Stage(UP * 0.5, zoom=0.98, yaw=0.5, pitch=0.4, sway=0.02)
    lattice = ClockLattice(mass=0.0, tick=0.7)
    lattice.phase = np.zeros_like(lattice.phase)            # every clock in step: Newton's one time
    stage.add_body(lattice)
    show(scene, stage, 1.2)
    stage_tag = chip("absolute space, absolute time", cfg.MUTED, cfg.FONT["body"]).move_to(DOWN * 3.15)
    scene.play(FadeIn(stage_tag, shift=UP * 0.15), *stage.turn(yaw=0.7), run_time=1.6)
    play_in(scene, t, 5, *stage.turn(yaw=0.95), run_time=6.0)

    # --- 5. Einstein: woven together, shaped by what they contain -------------------------------------------
    beat(scene, t, 5)
    mass = lattice_mass(stage, (0.0, 0.0, 0.0), 0.01, cfg.STAR_SURFACE, glow=0.8)
    scene.play(set_attr(stage, mass.ball, "radius", 0.45), set_attr(stage, lattice, "mass", 1.0, rate_func=smooth),
               Param(stage, lambda: lattice.phase, lambda v: setattr(lattice, "phase", v),
                     np.random.default_rng(cfg.SEED).uniform(0, 1, len(lattice.P0)), mode="vector"),
               run_time=3.2)
    geometry = VGroup(txt("gravity", cfg.FONT["body"], cfg.WHITE), eq(r"\rightarrow", cfg.FONT["body"], cfg.MUTED),
                      txt("geometry", cfg.FONT["body"], cfg.GEOMETRY)).arrange(RIGHT, buff=0.3).move_to(DOWN * 3.15)
    play_in(scene, t, 6, fade_through(stage_tag, geometry), *stage.turn(yaw=1.2), run_time=1.6)

    # --- 6. Spacetime ----------------------------------------------------------------------------------------
    beat(scene, t, 6)
    name = chip("spacetime", cfg.SPACETIME, cfg.FONT["section"]).move_to(DOWN * 3.1)
    scene.play(fade_through(geometry, name), run_time=0.8)
    finish(scene, t, stage)
