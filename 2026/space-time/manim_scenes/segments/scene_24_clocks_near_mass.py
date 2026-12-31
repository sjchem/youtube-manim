"""Sequence 24 — clocks near a mass. Schwarzschild's portrait (1916) and his
exact rate for a hovering clock, dτ = dt √(1 − 2GM/(rc²)), with dτ purple
(the local clock), dt cyan (the far clock), M coral and r teal, each named in
turn. A logarithmic bar chart of how much slower a surface clock runs, from
the computed values: the Earth (< one billionth), the Sun, a white dwarf, a
neutron star. Two clocks tick side by side, far away and on a neutron star
at its computed ≈ 80% rate. A plot of the hovering rate √(1 − r_s/r) against
r falls to zero at the horizon while a purple marker slides inward. Then a
freely falling astronaut crosses a purple horizon line with their own
wristwatch ticking steadily: the hovering formula doesn't describe them.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene24ClocksNearMass(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "24")

    # --- 0. Schwarzschild's exact rate ----------------------------------------------------------------------
    karl = portrait("schwarzschild", "Karl Schwarzschild", pm.HISTORY["schwarzschild"], height=3.3)
    karl.move_to(LEFT * 5.0 + UP * 0.4)
    law = eq([r"d\tau", "=", "dt", r"\sqrt{1 - {2G", "M", r"\over", "r", r"c^2}}"], cfg.FONT["title"])
    law.move_to(RIGHT * 2.4 + UP * 0.4)
    scene.play(FadeIn(karl, shift=RIGHT * 0.2), run_time=1.0)
    scene.play(Write(law), run_time=2.4)
    play_in(scene, t, 1, Indicate(law, color=cfg.WHITE, scale_factor=1.02), run_time=1.4)

    # --- 1. The symbols -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(karl), law.animate.move_to(UP * 1.8), run_time=0.8)
    names = [(0, cfg.NEAR_CLOCK, "local clock"), (2, cfg.FAR_CLOCK, "far-away clock"), (4, cfg.MATTER, "mass"),
             (6, cfg.MEASURE, "distance from the centre")]
    tags = VGroup()
    for idx, colour, label in names:
        tag = VGroup(eq(law[idx].get_tex_string(), cfg.FONT["label"], colour), txt(label, cfg.FONT["small"], cfg.WHITE))
        tag.arrange(RIGHT, buff=0.25)
        tags.add(tag)
    tags.arrange_in_grid(rows=2, cols=2, buff=(1.2, 0.5), col_alignments="ll").move_to(DOWN * 1.2)
    fit_width(tags, 13.6)
    for (idx, colour, _), tag in zip(names, tags):
        scene.play(law[idx].animate.set_color(colour), FadeIn(tag, shift=UP * 0.1), run_time=0.8)
        scene.wait(1.6)
    play_in(scene, t, 2, Indicate(law[6], color=cfg.WHITE), run_time=1.0)

    # --- 2. Earth, Sun, white dwarf, neutron star --------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(tags), law.animate.scale(0.7).move_to(UP * 3.1), run_time=0.8)
    rates = pm.surface_rates()
    order = ["Earth", "Sun", "white dwarf", "neutron star"]
    left_x, length = -3.6, 6.4
    axis = log_axis(-10, 0, length=length, at=[left_x + length / 2, -2.2, 0], tick_every=2, label_size=32)
    bars = VGroup()
    for k, name in enumerate(order):
        frac = (np.log10(rates[name]) + 10) / 10
        bar = Rectangle(width=length * frac, height=0.5, stroke_width=0,
                        fill_color=mu.mix(cfg.FAR_CLOCK, cfg.NEAR_CLOCK, k / 3), fill_opacity=0.9)
        bar.move_to([left_x + length * frac / 2, 1.5 - 0.9 * k, 0])
        label = txt(name, cfg.FONT["small"], cfg.WHITE)
        label.move_to([left_x - 0.25 - label.width / 2, bar.get_y(), 0])
        bars.add(VGroup(bar, label))
    slower = txt("how much slower", cfg.FONT["small"], cfg.MUTED).next_to(axis, DOWN, buff=0.15)
    scene.play(FadeIn(axis), FadeIn(slower), run_time=0.6)
    scene.play(LaggedStart(*[GrowFromEdge(b[0], LEFT) for b in bars], lag_ratio=0.25),
               LaggedStart(*[FadeIn(b[1]) for b in bars], lag_ratio=0.25), run_time=2.4)
    tick = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, tick, 1.0)
    ns_rate = pm.neutron_star_rate()
    far = clock_face(RIGHT * 5.0 + UP * 1.6, 0.62, cfg.FAR_CLOCK, lambda: 2.0 * tick.value, label="far away")
    near = clock_face(RIGHT * 5.0 + DOWN * 0.8, 0.62, cfg.NEAR_CLOCK, lambda: 2.0 * ns_rate * tick.value, label="neutron star")
    pct = txt(f"≈ {fx(round(100 * ns_rate, -1))}%", cfg.FONT["body"], cfg.NEAR_CLOCK).move_to(RIGHT * 5.0 + DOWN * 2.9)
    scene.play(FadeIn(far), FadeIn(near), run_time=0.8)
    scene.wait(1.2)
    play_in(scene, t, 3, FadeIn(pct, shift=UP * 0.1), run_time=0.8)

    # --- 3. Near a horizon --------------------------------------------------------------------------------
    beat(scene, t, 3)
    for f in (far, near):
        f.hand.clear_updaters()
    scene.play(FadeOut(VGroup(axis, slower, bars, far, near, pct)), run_time=0.6)
    axes = plot_axes((0, 6.2, 1), (0, 1.1, 0.5), x_length=9.0, y_length=4.4, at=LEFT * 0.6 + DOWN * 0.6, x_label="r/r_s",
                     y_label=r"d\tau/dt", x_color=cfg.MEASURE, y_color=cfg.NEAR_CLOCK)
    curve = curve_on(axes, lambda x: float(pm.clock_rate(x)), 1.0, 6.0, cfg.NEAR_CLOCK)
    horizon = DashedLine(axes.c2p(1, 0), axes.c2p(1, 1.05), stroke_color=cfg.HORIZON, stroke_width=4)
    hz = txt("horizon", cfg.FONT["small"], cfg.HORIZON).next_to(horizon.get_top(), RIGHT, buff=0.2)
    where = Knob(6.0)
    marker = always_redraw(lambda: glow_dot(axes.c2p(where.value, float(pm.clock_rate(where.value))), cfg.WHITE, 0.11))
    scene.play(FadeIn(axes), Create(curve), Create(horizon), FadeIn(hz), run_time=1.6)
    scene.add(marker)
    play_in(scene, t, 4, where.to(marker, 1.03, rate_func=rate_functions.ease_in_quad), run_time=4.4)

    # --- 4. A freely falling observer notices nothing special ---------------------------------------------------
    beat(scene, t, 4)
    marker.clear_updaters()
    scene.play(FadeOut(VGroup(axes, curve, horizon, hz, marker, law)), run_time=0.6)
    line = DashedLine(UP * 3.4 + RIGHT * 0.4, DOWN * 3.4 + RIGHT * 0.4, stroke_color=cfg.HORIZON, stroke_width=6,
                      dash_length=0.2)
    line_tag = txt("horizon", cfg.FONT["small"], cfg.HORIZON).next_to(line, UP, buff=0.05).shift(RIGHT * 0.9)
    diver = astronaut(1.6).move_to(LEFT * 4.6 + UP * 0.4)
    watch = clock_face(LEFT * 4.6 + DOWN * 1.8, 0.6, cfg.FAR_CLOCK, lambda: 2.0 * tick.value, label="own clock")
    scene.play(Create(line), FadeIn(line_tag), FadeIn(diver), FadeIn(watch), run_time=1.0)
    group = VGroup(diver, watch)
    scene.play(group.animate(rate_func=linear).shift(RIGHT * 8.4), run_time=5.0)
    normal = chip("ticks normally", cfg.FAR_CLOCK, cfg.FONT["body"]).move_to(LEFT * 3.6 + UP * 3.0)
    scene.play(FadeIn(normal, shift=UP * 0.15), run_time=0.8)
    hover = chip("the formula is for hovering clocks", cfg.MUTED, cfg.FONT["small"]).move_to(DOWN * 3.2 + LEFT * 2.6)
    scene.play(FadeIn(hover, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(watch.ring, color=cfg.WHITE, scale_factor=1.04, run_time=s)])
