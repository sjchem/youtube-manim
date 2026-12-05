"""Sequence 03 — Newton's universal law. Two worlds, split down the middle:
on the left, "the heavens", Mars drifts across a field of stars and loops
backwards (its computed retrograde track as seen from a moving Earth, latitude
stretched for visibility); on the right, "the Earth", a stone drops to the
ground. Newton's portrait (1687). The Earth with an apple on its surface and
the Moon above it: one amber arrow pulls the apple down and an identical one
pulls the Moon toward the Earth. The law appears in white, F = G m₁m₂ / r²,
and its parts are coloured as the narration names them (F amber, G teal, the
masses coral, r cyan) while two coral balls a distance r apart wear live amber
force arrows. Heavier balls: longer arrows; pull them apart: the arrows shrink
fast (computed 1/r²). A plot of force against distance marks one quarter at
twice the distance and one ninth at three times: the inverse-square law.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene03NewtonsLaw(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "03")

    # --- 0. Heavens and Earth, separate problems ----------------------------------------------------------
    divider = DashedLine(UP * 3.6, DOWN * 3.4, stroke_color=cfg.GRID, stroke_width=3, dash_length=0.18)
    heavens = chip("the heavens", cfg.CYAN, cfg.FONT["small"]).move_to(LEFT * 4.0 + UP * 3.2)
    earth_tag = chip("the Earth", cfg.EARTH_GREEN, cfg.FONT["small"]).move_to(RIGHT * 4.0 + UP * 3.2)
    rng = np.random.default_rng(cfg.SEED + 3)
    sky = VGroup(*[Dot([rng.uniform(-7.4, -0.6), rng.uniform(-2.6, 2.4), 0], radius=rng.uniform(0.015, 0.04),
                       color=cfg.WHITE, fill_opacity=rng.uniform(0.4, 0.9)) for _ in range(70)])
    track = pm.mars_sky_track(340, samples=320)
    lon, lat = track[:, 0], track[:, 1]
    sx = np.interp(lon, (lon.min(), lon.max()), (-6.6, -1.4))
    sy = 0.1 + (lat - lat.mean()) * 0.45          # latitude stretched for visibility
    mars_pts = [np.array([x, y_, 0.0]) for x, y_ in zip(sx, sy)]
    progress = Knob(0.0)

    def mars_point() -> np.ndarray:
        k = int(np.clip(progress.value, 0, 1) * (len(mars_pts) - 1))
        return mars_pts[k]

    trail = always_redraw(lambda: VMobject(stroke_color=cfg.CORAL, stroke_width=4, stroke_opacity=0.8)
                          .set_points_smoothly(mars_pts[:max(2, int(np.clip(progress.value, 0, 1) * (len(mars_pts) - 1)) + 1)]))
    mars = glow_dot(mars_point(), cfg.CORAL, 0.1)
    mars.add_updater(lambda m: m.move_to(mars_point()))
    ground = Line(RIGHT * 1.2 + DOWN * 2.2, RIGHT * 6.8 + DOWN * 2.2, stroke_color=cfg.EARTH_GREEN, stroke_width=7)
    stone = Circle(radius=0.22, stroke_width=0, fill_color=cfg.STEEL, fill_opacity=1).move_to(RIGHT * 4.0 + UP * 2.2)
    scene.play(Create(divider), FadeIn(heavens), FadeIn(earth_tag), FadeIn(sky), Create(ground), run_time=1.0)
    scene.add(trail, mars)
    scene.play(progress.to(trail, 1.0, rate_func=linear), FadeIn(stone), run_time=6.5)
    play_in(scene, t, 1, stone.animate(rate_func=rate_functions.ease_in_quad).move_to(RIGHT * 4.0 + DOWN * 1.98),
            run_time=1.0)

    # --- 1. Newton: one pull for the apple and the Moon ---------------------------------------------------
    beat(scene, t, 1)
    mars.clear_updaters()
    trail.clear_updaters()
    scene.play(FadeOut(VGroup(divider, heavens, earth_tag, sky, ground, stone, trail, mars)), run_time=0.7)
    newton = portrait("newton", "Isaac Newton", pm.HISTORY["newton"], height=3.4).move_to(LEFT * 4.9 + UP * 0.4)
    scene.play(FadeIn(newton, shift=RIGHT * 0.2), run_time=1.0)
    e_c = RIGHT * 1.6 + DOWN * 0.9
    world = earth_globe(e_c, 1.25)
    fruit = apple(0.22).move_to(e_c + UP * 1.55)
    moon = moon_disc(RIGHT * 5.4 + UP * 2.0, 0.34)
    a1 = VecArrow(e_c + UP * 2.0 + RIGHT * 0.55, e_c + UP * 1.35 + RIGHT * 0.55, cfg.FORCE, width=0.1, tip_len=0.28)
    to_earth = (e_c - moon.get_center()) / np.linalg.norm(e_c - moon.get_center())
    a2 = VecArrow(moon.get_center() + to_earth * 0.45, moon.get_center() + to_earth * 1.25, cfg.FORCE, width=0.1,
                  tip_len=0.28)
    scene.play(FadeIn(world), FadeIn(fruit), FadeIn(moon), run_time=0.9)
    scene.play(a1.grow_in(), a2.grow_in(), run_time=1.0)
    same = chip("the same pull", cfg.FORCE, cfg.FONT["body"]).move_to(RIGHT * 1.6 + DOWN * 3.1)
    play_in(scene, t, 2, FadeIn(same, shift=UP * 0.15), run_time=0.8)

    # --- 2. 1687: the law of universal gravitation -------------------------------------------------------
    beat(scene, t, 2)
    retire(scene, a1, a2)
    scene.play(FadeOut(Group(world, fruit, moon, same)), run_time=0.7)
    law = eq(["F", "=", "G", r"{m_1", "m_2", r"\over", "r^2}"], cfg.FONT["title"]).move_to(RIGHT * 1.8 + UP * 0.4)
    play_in(scene, t, 3, Write(law), run_time=2.2)

    # --- 3. What each symbol means ------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(newton), law.animate.move_to(UP * 2.4), run_time=0.9)
    mass = Knob(1.0)
    gap = Knob(4.2)
    y0 = -1.0

    def left_c():
        return np.array([-gap.value / 2, y0, 0.0])

    def right_c():
        return np.array([gap.value / 2, y0, 0.0])

    def ball_radius() -> float:
        return 0.38 * np.sqrt(mass.value)

    b1 = Circle(radius=0.38, stroke_width=0, fill_color=cfg.MATTER, fill_opacity=1)
    b2 = b1.copy()
    b1.add_updater(lambda m: m.set(width=2 * ball_radius()).move_to(left_c()))
    b2.add_updater(lambda m: m.set(width=2 * ball_radius()).move_to(right_c()))
    m1 = eq("m_1", cfg.FONT["label"], cfg.MATTER)
    m2 = eq("m_2", cfg.FONT["label"], cfg.MATTER)
    m1.add_updater(lambda m: m.next_to(b1, DOWN, buff=0.25))
    m2.add_updater(lambda m: m.next_to(b2, DOWN, buff=0.25))

    def force_len() -> float:
        return float(np.clip(1.3 * mass.value ** 2 * pm.inverse_square_ratio(gap.value / 4.2), 0.05, 2.4))

    f1 = VecArrow(lambda: left_c() + RIGHT * (ball_radius() + 0.08),
                  lambda: left_c() + RIGHT * (ball_radius() + 0.08 + force_len()), cfg.FORCE, width=0.1, tip_len=0.28)
    f2 = VecArrow(lambda: right_c() + LEFT * (ball_radius() + 0.08),
                  lambda: right_c() + LEFT * (ball_radius() + 0.08 + force_len()), cfg.FORCE, width=0.1, tip_len=0.28)
    ruler = always_redraw(lambda: VGroup(
        Line(left_c() + UP * 1.0, right_c() + UP * 1.0, stroke_color=cfg.SPACETIME, stroke_width=4),
        Line(left_c() + UP * 0.85, left_c() + UP * 1.15, stroke_color=cfg.SPACETIME, stroke_width=4),
        Line(right_c() + UP * 0.85, right_c() + UP * 1.15, stroke_color=cfg.SPACETIME, stroke_width=4)))
    r_label = eq("r", cfg.FONT["label"], cfg.SPACETIME)
    r_label.add_updater(lambda m: m.move_to(UP * (y0 + 1.42)))
    scene.add(b1, b2)
    scene.play(FadeIn(b1), FadeIn(b2), FadeIn(m1), FadeIn(m2), run_time=0.7)
    scene.play(f1.grow_in(), f2.grow_in(), law[0].animate.set_color(cfg.FORCE), run_time=1.0)
    scene.wait(0.8)
    scene.play(Indicate(law[2], color=cfg.MEASURE), run_time=1.0)
    scene.play(law[2].animate.set_color(cfg.MEASURE), run_time=0.4)
    scene.wait(1.2)
    scene.play(law[3].animate.set_color(cfg.MATTER), law[4].animate.set_color(cfg.MATTER), run_time=0.8)
    scene.wait(1.4)
    play_in(scene, t, 4, FadeIn(ruler), FadeIn(r_label), law[6].animate.set_color(cfg.SPACETIME), run_time=0.8)

    # --- 4. Bigger masses pull harder; distance weakens it fast ------------------------------------------
    beat(scene, t, 4)
    scene.play(mass.to(b1, 1.35, rate_func=smooth), run_time=2.0)
    scene.wait(1.0)
    scene.play(mass.to(b1, 1.0), run_time=1.0)
    play_in(scene, t, 5, gap.to(b1, 8.4, rate_func=smooth), run_time=3.2)

    # --- 5. The inverse-square law ------------------------------------------------------------------------
    beat(scene, t, 5)
    for mob in (b1, b2, m1, m2, ruler, r_label):
        mob.clear_updaters()
    retire(scene, f1, f2)
    scene.play(FadeOut(VGroup(b1, b2, m1, m2, ruler, r_label)), law.animate.scale(0.8).move_to(RIGHT * 4.6 + UP * 2.6),
               run_time=0.8)
    axes = plot_axes((0, 3.4, 1), (0, 1.15, 0.5), x_length=8.2, y_length=4.6, at=LEFT * 1.4 + DOWN * 0.45,
                     x_label="r", y_label="F", x_color=cfg.SPACETIME, y_color=cfg.FORCE)
    curve = curve_on(axes, lambda r: pm.inverse_square_ratio(r), 0.93, 3.3, cfg.FORCE)
    scene.play(FadeIn(axes), Create(curve), run_time=1.6)
    marks = VGroup()
    for k in (1, 2, 3):
        f = pm.inverse_square_ratio(k)
        dot = glow_dot(axes.c2p(k, f), cfg.WHITE, 0.09)
        label = eq(r"1" if k == 1 else rf"\tfrac{{1}}{{{k * k}}}", cfg.FONT["label"], cfg.WHITE)
        label.next_to(axes.c2p(k, f), UR, buff=0.15)
        drop = DashedLine(axes.c2p(k, 0), axes.c2p(k, f), stroke_color=cfg.MUTED, stroke_width=2.5, dash_length=0.1)
        marks.add(VGroup(drop, dot, label))
    scene.play(FadeIn(marks[0]), run_time=0.5)
    scene.play(FadeIn(marks[1]), run_time=0.8)
    scene.wait(1.6)
    scene.play(FadeIn(marks[2]), run_time=0.8)
    scene.wait(1.0)
    name = chip("inverse-square law", cfg.FORCE, cfg.FONT["body"]).move_to(RIGHT * 4.6 + UP * 1.0)
    scene.play(FadeIn(name, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(marks[1][2], color=cfg.GOLD, run_time=s)])
