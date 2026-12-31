"""Sequence 08 — events and the interval. Minkowski's portrait (1908) beside
an empty spacetime diagram: space across, time up, light at 45° in gold. A
meeting: a map pin for the place and a clock for the time merge into one
glowing event, labelled with its four numbers (ct, x, y, z). Pythagoras in
space: a right triangle with legs dx and dy and hypotenuse dl, then
dl² = dx² + dy² + dz². The interval in flat spacetime, with its minus sign
in gold; side by side, all points one unit from a centre form a circle in
space, while all events at the same interval from an event form a computed
hyperbola in spacetime. The worked example on a gridded diagram: an event
five seconds and three light-seconds from the origin; the teal axes of a ship
at 0.6 c tilt in (computed boost) until its time axis passes straight through
the event: same place, four seconds. Lab and ship chips disagree on space and
time, but a green hyperbola τ = 4 through the event and a boxed "interval: 4"
show what both agree on.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene08Interval(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "08")

    # --- 0. Minkowski: one four-dimensional whole ---------------------------------------------------------
    minkowski = portrait("minkowski", "Hermann Minkowski", pm.HISTORY["minkowski"], height=3.4)
    minkowski.move_to(LEFT * 5.0 + UP * 0.5)
    diagram = Diagram(RIGHT * 0.6 + DOWN * 2.6, unit=0.9, x_range=(-3.2, 3.6), t_range=(0, 5.9), x_label="x",
                      t_label="ct")
    cone = diagram.light_cone((0.0, 0.0), 3.0)
    scene.play(FadeIn(minkowski, shift=RIGHT * 0.2), run_time=1.0)
    scene.play(FadeIn(diagram), run_time=1.2)
    play_in(scene, t, 1, FadeIn(cone), run_time=1.2)

    # --- 1. An event needs a place and a time -------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(minkowski), FadeOut(cone), diagram.animate.shift(RIGHT * 2.2), run_time=0.8)
    pin = VGroup(Circle(radius=0.32, stroke_width=0, fill_color=cfg.CORAL, fill_opacity=1),
                 Triangle(stroke_width=0, fill_color=cfg.CORAL, fill_opacity=1).scale(0.28).rotate(PI).shift(DOWN * 0.38),
                 Circle(radius=0.12, stroke_width=0, fill_color=cfg.BG, fill_opacity=1)).move_to(LEFT * 5.4 + UP * 1.2)
    place = txt("place", cfg.FONT["small"], cfg.CORAL).next_to(pin, DOWN, buff=0.25)
    timer = clock_face(LEFT * 3.0 + UP * 1.2, 0.6, cfg.SPACETIME, lambda: 2.0)
    when = txt("time", cfg.FONT["small"], cfg.SPACETIME).next_to(timer, DOWN, buff=0.25)
    scene.play(FadeIn(pin, shift=DOWN * 0.2), FadeIn(place), run_time=0.8)
    scene.wait(1.0)
    scene.play(FadeIn(timer), FadeIn(when), run_time=0.8)
    scene.wait(1.0)
    event_at = diagram.c2p(1.4, 3.2)
    event = glow_dot(event_at, cfg.GOLD, 0.14)
    scene.play(ReplacementTransform(VGroup(pin, timer), event), FadeOut(place), FadeOut(when), run_time=1.2)
    four = eq(r"(ct,\ x,\ y,\ z)", cfg.FONT["section"], cfg.WHITE).move_to(LEFT * 4.2 + UP * 1.0)
    link = dashed_path(four.get_right() + RIGHT * 0.15, event_at + LEFT * 0.2, cfg.MUTED)
    play_in(scene, t, 2, FadeIn(four, shift=RIGHT * 0.2), Create(link), run_time=1.0)

    # --- 2. Pythagoras in space ----------------------------------------------------------------------------
    beat(scene, t, 2)
    timer.hand.clear_updaters()
    scene.play(FadeOut(VGroup(diagram, event, four, link)), run_time=0.7)
    a = LEFT * 6.2 + DOWN * 1.6
    b = a + RIGHT * 3.6
    c = b + UP * 2.4
    tri = Polygon(a, b, c, stroke_color=cfg.MEASURE, stroke_width=5, fill_color=cfg.MEASURE, fill_opacity=0.08)
    hyp = Line(a, c, stroke_color=cfg.WHITE, stroke_width=7)
    dx = eq("dx", cfg.FONT["label"], cfg.MEASURE).next_to(Line(a, b), DOWN, buff=0.2)
    dy = eq("dy", cfg.FONT["label"], cfg.MEASURE).next_to(Line(b, c), RIGHT, buff=0.2)
    dl = eq("dl", cfg.FONT["label"], cfg.WHITE).move_to((a + c) / 2 + UL * 0.4)
    scene.play(Create(tri), run_time=1.0)
    scene.play(Create(hyp), FadeIn(dx), FadeIn(dy), FadeIn(dl), run_time=1.0)
    space = eq(["dl^2", "=", "dx^2", "+", "dy^2", "+", "dz^2"], cfg.FONT["section"]).move_to(RIGHT * 3.0 + UP * 0.4)
    paint(space, {2: cfg.MEASURE, 4: cfg.MEASURE, 6: cfg.MEASURE})
    play_in(scene, t, 3, Write(space), run_time=2.0)

    # --- 3. The interval: one minus sign -------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(tri, hyp, dx, dy, dl)), space.animate.move_to(UP * 2.6), run_time=0.8)
    interval = eq(["ds^2", "=", "-", "c^2 dt^2", "+", "dx^2", "+", "dy^2", "+", "dz^2"], cfg.FONT["section"])
    paint(interval, {3: cfg.SPACETIME, 5: cfg.MEASURE, 7: cfg.MEASURE, 9: cfg.MEASURE})
    interval.move_to(DOWN * 0.2)
    scene.play(Write(interval), run_time=2.4)
    play_in(scene, t, 4, interval[2].animate.set_color(cfg.GOLD), Indicate(interval[2], color=cfg.GOLD, scale_factor=1.6),
            run_time=1.0)

    # --- 4. Time is a dimension unlike the others: circle vs hyperbola ---------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(space), run_time=0.4)
    scene.play(interval.animate.scale(0.75).move_to(UP * 3.0), run_time=0.6)
    circle = Circle(radius=1.5, stroke_color=cfg.MEASURE, stroke_width=5).move_to(LEFT * 4.0 + DOWN * 0.6)
    centre_dot = Dot(circle.get_center(), radius=0.07, color=cfg.WHITE)
    in_space = txt("space", cfg.FONT["small"], cfg.MEASURE).next_to(circle, DOWN, buff=0.3)
    small = Diagram(RIGHT * 3.0 + DOWN * 2.2, unit=0.75, x_range=(-3.0, 3.0), t_range=(0, 4.0), x_label="x",
                    t_label="ct")
    hyp_curve = hyperbola(small, 1.6, 2.3, cfg.GREEN)
    in_spacetime = txt("spacetime", cfg.FONT["small"], cfg.SPACETIME).move_to(RIGHT * 3.0 + DOWN * 2.9)
    scene.play(Create(circle), FadeIn(centre_dot), FadeIn(in_space), run_time=1.0)
    scene.play(FadeIn(small), Create(hyp_curve), FadeIn(in_spacetime), run_time=1.4)
    play_in(scene, t, 5, Indicate(hyp_curve, color=cfg.WHITE), run_time=1.2)

    # --- 5. Two events: 5 s and 3 light-seconds apart; a ship at 0.6 c ---------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(circle, centre_dot, in_space, small, hyp_curve, in_spacetime, interval)), run_time=0.7)
    dt_, dx_ = pm.INTERVAL_EVENT
    v = pm.BOOST_SPEED
    lab = Diagram(LEFT * 3.6 + DOWN * 3.0, unit=1.05, x_range=(-1.2, 4.4), t_range=(0, 5.9), x_label="x",
                  t_label="ct", grid=True)
    origin = glow_dot(lab.c2p(0, 0), cfg.WHITE, 0.1)
    target = glow_dot(lab.c2p(dx_, dt_), cfg.GOLD, 0.13)
    lab_coords = VGroup(txt(f"{fx(dt_)} s", cfg.FONT["body"], cfg.SPACETIME),
                        txt(f"{fx(dx_)} light-seconds", cfg.FONT["body"], cfg.MEASURE)).arrange(DOWN, buff=0.25,
                                                                                               aligned_edge=LEFT)
    lab_title = txt("lab", cfg.FONT["small"], cfg.MUTED)
    lab_box = VGroup(lab_title, lab_coords).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 4.3 + UP * 1.9)
    scene.play(FadeIn(lab), FadeIn(origin), FadeIn(target), run_time=1.0)
    scene.play(FadeIn(lab_box, shift=LEFT * 0.2), run_time=0.8)
    tilt = Knob(0.0)
    axes = always_redraw(lambda: boosted_axes(lab, tilt.value, length=6.2, color=cfg.MEASURE))
    scene.add(axes)
    scene.play(tilt.to(axes, v, rate_func=smooth), run_time=2.4)
    t2, x2 = pm.boost(dt_, dx_, v)
    ship_coords = VGroup(txt(f"{fx(float(t2))} s", cfg.FONT["body"], cfg.SPACETIME),
                         txt(f"same place", cfg.FONT["body"], cfg.MEASURE)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
    ship_title = txt(f"ship at {fx(100 * v)}% of c", cfg.FONT["small"], cfg.MEASURE)
    ship_box = VGroup(ship_title, ship_coords).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 4.3 + DOWN * 1.2)
    play_in(scene, t, 6, FadeIn(ship_box, shift=LEFT * 0.2), Indicate(target, color=cfg.WHITE), run_time=1.2)

    # --- 6. Everyone measures four ----------------------------------------------------------------------------
    beat(scene, t, 6)
    axes.clear_updaters()
    scene.play(Indicate(lab_coords[1], color=cfg.WHITE), Indicate(ship_coords[1], color=cfg.WHITE), run_time=1.0)
    scene.play(Indicate(lab_coords[0], color=cfg.WHITE), Indicate(ship_coords[0], color=cfg.WHITE), run_time=1.0)
    tau = pm.proper_time(dt_, dx_)
    curve = lab.path([(x, float(np.sqrt(tau * tau + x * x))) for x in np.linspace(-1.1, 3.6, 80)], cfg.GREEN, 5)
    agree = boxed(txt(f"interval: {fx(tau)}", cfg.FONT["section"], cfg.GREEN), cfg.GREEN)
    agree.move_to(RIGHT * 4.3 + DOWN * 3.0)
    scene.play(Create(curve), FadeOut(ship_box), FadeOut(lab_box), run_time=1.2)
    scene.play(FadeIn(agree, scale=1.04), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(curve, color=cfg.WHITE, run_time=s)])
