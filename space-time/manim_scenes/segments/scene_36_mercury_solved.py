"""Sequence 36 — Mercury, solved. "How do we know?" in gold. Mercury's orbit
around the Sun, computed with its axis turning a little each time round
(shift exaggerated, labelled), its perihelion marked with a growing trail.
General relativity's extra turn per orbit, Δφ = 6πGM / (a(1 − e²)c²), with a
bracketed on the ellipse (teal) and e named. The computed sum for Mercury:
≈ 43″ per century. The budget bars return: observed 574″, planets 532″, and
a green 43″ block from general relativity closes the gap, with a check:
an early success. Einstein's portrait with a chip: beside himself with joy.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene36MercurySolved(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "36")

    # --- 0. How do we know? Mercury -------------------------------------------------------------------------
    ask = txt("How do we know?", cfg.FONT["title"], cfg.GOLD).move_to(UP * 0.4)
    scene.play(FadeIn(ask, scale=1.04), run_time=0.9)
    scene.wait(2.0)
    scene.play(FadeOut(ask), run_time=0.5)
    sun_at = LEFT * 3.2 + DOWN * 0.2
    unit = 1.55
    e, shift = 0.42, 0.4
    sun = star_disc(sun_at, 0.26, glow=0.6)
    turns = Knob(0.0)
    period = 2 * PI / (1 - shift / (2 * PI))

    def orbit_points(upto: float) -> list:
        pts = pm.precessing_orbit(max(upto, 0.02), e=e, shift_per_orbit=shift, samples=max(20, int(400 * upto)))
        return [sun_at + unit * np.array([x, y, 0]) for x, y in pts]

    trail = always_redraw(lambda: VMobject(stroke_color=cfg.SPACETIME, stroke_width=3, stroke_opacity=0.8)
                          .set_points_smoothly(orbit_points(turns.value)))
    planet = always_redraw(lambda: Dot(orbit_points(turns.value)[-1], radius=0.12, color=cfg.MUTED))
    note = txt("shift exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(LEFT * 3.2 + DOWN * 3.3)
    scene.play(FadeIn(sun), FadeIn(note), run_time=0.6)
    scene.add(trail, planet)
    play_in(scene, t, 1, turns.to(planet, 1.5, rate_func=linear), run_time=3.0)

    # --- 1. The extra turn per orbit ------------------------------------------------------------------------
    beat(scene, t, 1)
    law = eq([r"\Delta\phi", "=", r"{6\pi G M", r"\over", "a", r"(1 - e^2)", r"c^2}"], cfg.FONT["title"])
    paint(law, {0: cfg.SPACETIME, 4: cfg.MEASURE}).move_to(RIGHT * 3.4 + UP * 1.4)
    fit_width(law, 6.4)
    scene.play(Write(law), turns.to(planet, 3.0, rate_func=linear), run_time=3.0)
    play_in(scene, t, 2, turns.to(planet, 4.0, rate_func=linear), run_time=3.0)

    # --- 2. a, e and the sum for Mercury --------------------------------------------------------------------
    beat(scene, t, 2)
    trail.clear_updaters()
    planet.clear_updaters()
    p_a = 1.0 / (1 - e * e)                       # semi-major axis for semi-latus rectum 1
    peri = sun_at + unit * np.array([1 / (1 + e), 0, 0])
    apo = sun_at + unit * np.array([-1 / (1 - e), 0, 0])
    axis_line = DoubleArrow(apo + DOWN * 0.0, peri, buff=0, stroke_color=cfg.MEASURE, stroke_width=3, tip_length=0.14)
    half = Brace(Line(apo, (apo + peri) / 2), DOWN, buff=0.15, color=cfg.MEASURE)
    a_tag = eq("a", cfg.FONT["label"], cfg.MEASURE).next_to(half, DOWN, buff=0.1)
    names = VGroup(txt("a: semi-major axis", cfg.FONT["small"], cfg.MEASURE),
                   txt("e: eccentricity", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    names.move_to(RIGHT * 3.4 + DOWN * 0.4)
    scene.play(GrowFromCenter(axis_line), GrowFromCenter(half), FadeIn(a_tag), FadeIn(names), run_time=1.2)
    scene.wait(2.0)
    total = round(pm.mercury_arcsec_per_century())
    sum_tag = txt(f"Mercury: ≈ {total}″ per century", cfg.FONT["body"], cfg.SPACETIME).move_to(RIGHT * 3.4 + DOWN * 2.2)
    fit_width(sum_tag, 6.6)
    scene.play(FadeIn(sum_tag, shift=UP * 0.15), run_time=0.9)
    play_in(scene, t, 3, Indicate(sum_tag, color=cfg.WHITE, scale_factor=1.04), run_time=1.2)

    # --- 3. The leftover, explained -------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(sun, trail, planet, note, axis_line, half, a_tag, names, law)), run_time=0.5)
    scene.play(sum_tag.animate.move_to(UP * 3.0), run_time=0.5)
    budget = pm.MERCURY_BUDGET
    scale = 9.0 / budget["observed"]
    left = -4.6
    observed = Rectangle(width=budget["observed"] * scale, height=0.7, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.85)
    observed.move_to([left + observed.width / 2, 1.1, 0])
    planets = Rectangle(width=budget["planets"] * scale, height=0.7, stroke_width=0, fill_color=cfg.FORCE, fill_opacity=0.9)
    planets.move_to([left + planets.width / 2, -0.4, 0])
    gr = Rectangle(width=pm.mercury_arcsec_per_century() * scale, height=0.7, stroke_width=0, fill_color=cfg.GREEN,
                   fill_opacity=0.95)
    gr.move_to([planets.get_right()[0] + gr.width / 2, -0.4, 0])
    labels = VGroup(txt(f"observed {fx(budget['observed'])}″", cfg.FONT["small"], cfg.WHITE).next_to(observed, UP, buff=0.15)
                    .align_to(observed, LEFT),
                    txt(f"planets {fx(budget['planets'])}″", cfg.FONT["small"], cfg.FORCE).next_to(planets, DOWN, buff=0.15)
                    .align_to(planets, LEFT),
                    txt(f"+ {total}″ general relativity", cfg.FONT["small"], cfg.GREEN).next_to(gr, DOWN, buff=0.15)
                    .align_to(gr, RIGHT))
    scene.play(GrowFromEdge(observed, LEFT), FadeIn(labels[0]), run_time=0.8)
    scene.play(GrowFromEdge(planets, LEFT), FadeIn(labels[1]), run_time=0.8)
    scene.play(GrowFromEdge(gr, LEFT), FadeIn(labels[2]), run_time=1.0)
    success = VGroup(check_mark(0.4), txt("an early success", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.25)
    success.move_to(DOWN * 2.6)
    play_in(scene, t, 4, FadeIn(success, shift=UP * 0.15), run_time=0.8)

    # --- 4. Beside himself with joy ------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(observed, planets, gr, labels, success, sum_tag)), run_time=0.6)
    einstein = portrait("einstein", "Albert Einstein", pm.HISTORY["general_relativity"], height=3.6).move_to(LEFT * 3.0)
    joy = chip("beside himself with joy, for days", cfg.GOLD, cfg.FONT["body"]).move_to(RIGHT * 2.8 + UP * 0.3)
    fit_width(joy, 7.2)
    scene.play(FadeIn(einstein, shift=RIGHT * 0.2), run_time=0.9)
    scene.play(FadeIn(joy, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(joy, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
