"""Sequence 25 — time makes things fall. A chip asks whether warped time
explains falling. The weak-field time part of the metric, g₀₀ ≈ −(1 + 2Φ/c²),
appears with Φ amber, beside a plot of Newton's potential −GM/r. Working out
slow motion in that geometry gives a = −∇Φ (boxed, green check: Newton's
gravity, exactly). The wristwatch principle, computed: a family of arcs z(t)
of different heights between the same two events; a live plot of the proper
time each one collects, (2/3)ghT − (8/3)h²/T, has a maximum, and the arc at
that maximum (h = gT²/8, exactly free fall) glows green while a ball flies
along it. The metric cells then show the time cell glowing for everyday
gravity; for light, two rays past a mass: time warping alone gives half the
bend (dashed), time and space together the full bend (exaggerated). Chip:
time is part of the geometry. The question returns in gold: what creates
this curvature?
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene25TimeMakesThingsFall(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "25")

    # --- 0. Could warped time explain falling? -----------------------------------------------------------
    ask = chip("warped time → falling?", cfg.WHITE, cfg.FONT["section"]).move_to(UP * 0.3)
    play_in(scene, t, 1, FadeIn(ask, scale=1.04), run_time=1.0)

    # --- 1. g00 in weak gravity ---------------------------------------------------------------------------
    beat(scene, t, 1)
    g00 = eq([r"g_{00}", r"\approx", r"-\Big(1 + {2", r"\Phi", r"\over", r"c^2}\Big)"], cfg.FONT["title"])
    paint(g00, {0: cfg.SPACETIME, 3: cfg.FORCE}).move_to(UP * 1.8)
    scene.play(FadeOut(ask), Write(g00), run_time=2.0)
    axes = plot_axes((0.3, 5.0, 1), (-1.6, 0.2, 0.5), x_length=7.0, y_length=3.2, at=DOWN * 1.6, x_label="r",
                     y_label=r"\Phi", x_color=cfg.MEASURE, y_color=cfg.FORCE)
    well = curve_on(axes, lambda r: -0.55 / r, 0.36, 4.9, cfg.FORCE)
    scene.play(FadeIn(axes), Create(well), run_time=1.6)
    play_in(scene, t, 2, Indicate(g00[3], color=cfg.WHITE), run_time=1.2)

    # --- 2. Out comes Newton ------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(axes, well)), g00.animate.scale(0.75).move_to(UP * 3.0), run_time=0.8)
    newton = boxed(eq(["a", "=", r"-\nabla", r"\Phi"], cfg.FONT["title"])).move_to(UP * 0.4)
    paint(newton.body, {3: cfg.FORCE})
    scene.play(FadeIn(newton, scale=1.05), run_time=1.0)
    exactly = VGroup(check_mark(0.4), txt("Newton's gravity, exactly", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.25)
    exactly.move_to(DOWN * 1.4)
    play_in(scene, t, 3, FadeIn(exactly, shift=UP * 0.15), run_time=0.8)

    # --- 3. The wristwatch principle: maximum proper time ------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(newton, exactly, g00)), run_time=0.6)
    T, g = 1.0, 1.0
    best = pm.best_height(T, g)
    paths = plot_axes((0, 1.05, 0.5), (0, 0.32, 0.1), x_length=6.0, y_length=4.2, at=LEFT * 3.6 + DOWN * 0.6,
                      x_label="t", y_label="z", x_color=cfg.SPACETIME, y_color=cfg.MEASURE)
    score = plot_axes((0, 0.27, 0.1), (0, 0.06, 0.02), x_length=5.2, y_length=4.2, at=RIGHT * 3.8 + DOWN * 0.6,
                      x_label="h", y_label=r"\tau", x_color=cfg.MEASURE, y_color=cfg.SPACETIME)
    score_curve = curve_on(score, lambda h: float(pm.proper_time_excess(h, T, g)), 0.0, 0.25, cfg.SPACETIME)
    family = VGroup(*[VMobject(stroke_color=cfg.MUTED, stroke_width=3, stroke_opacity=0.6).set_points_smoothly(
        [paths.c2p(x, y_) for x, y_ in pm.throw_path(h, T)]) for h in (0.03, 0.07, 0.19, 0.25)])
    scene.play(FadeIn(paths), FadeIn(score), run_time=0.8)
    scene.play(LaggedStart(*[Create(f) for f in family], lag_ratio=0.2), run_time=1.6)
    h = Knob(0.02)
    live_path = always_redraw(lambda: VMobject(stroke_color=cfg.WHITE, stroke_width=5).set_points_smoothly(
        [paths.c2p(x, y_) for x, y_ in pm.throw_path(h.value, T)]))
    live_dot = always_redraw(lambda: glow_dot(score.c2p(h.value, float(pm.proper_time_excess(h.value, T, g))), cfg.WHITE,
                                              0.1))
    scene.add(live_path, live_dot)
    scene.play(Create(score_curve), run_time=1.2)
    scene.play(h.to(live_path, 0.25, rate_func=linear), run_time=3.2)
    scene.play(h.to(live_path, best, rate_func=smooth), run_time=2.0)
    live_path.clear_updaters()
    live_dot.clear_updaters()
    winner = VMobject(stroke_color=cfg.GREEN, stroke_width=7).set_points_smoothly(
        [paths.c2p(x, y_) for x, y_ in pm.throw_path(best, T)])
    peak = glow_dot(score.c2p(best, float(pm.proper_time_excess(best, T, g))), cfg.GREEN, 0.13)
    most = chip("most time on its own clock", cfg.GREEN, cfg.FONT["small"]).move_to(RIGHT * 3.8 + UP * 2.4)
    scene.play(FadeOut(live_path), FadeOut(live_dot), Create(winner), FadeIn(peak), FadeIn(most), run_time=1.0)
    ball = Dot(paths.c2p(0, 0), radius=0.12, color=cfg.CORAL)
    scene.play(MoveAlongPath(ball, winner, rate_func=linear), run_time=1.6)
    thrown = chip("the arc of a thrown ball", cfg.CORAL, cfg.FONT["small"]).move_to(LEFT * 3.6 + UP * 2.4)
    play_in(scene, t, 4, FadeIn(thrown, shift=UP * 0.1), run_time=0.8)

    # --- 4. Time warping does most of the work -----------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(paths, score, score_curve, family, winner, peak, most, ball, thrown)), run_time=0.7)
    T_, S_, O_ = cfg.SPACETIME, cfg.MEASURE, cfg.GRID
    cells = matrix_cells([["g_{00}", "", "", ""], ["", "g_{11}", "", ""], ["", "", "g_{22}", ""], ["", "", "", "g_{33}"]],
                         [[T_, O_, O_, O_], [O_, S_, O_, O_], [O_, O_, S_, O_], [O_, O_, O_, S_]], cell=1.2, at=LEFT * 3.0)
    scene.play(FadeIn(cells), run_time=0.8)
    for i in range(1, 4):
        cells.cells[i][i].set_opacity(0.3)
    scene.play(cells.cells[0][0].animate.scale(1.12), run_time=0.8)
    everyday = chip("everyday gravity: mostly time", cfg.SPACETIME, cfg.FONT["label"])
    fit_width(everyday, 6.0)
    everyday.move_to(RIGHT * 3.7 + UP * 0.4)
    play_in(scene, t, 5, FadeIn(everyday, shift=LEFT * 0.2), run_time=0.8)

    # --- 5. Light needs the warping of space too ------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(cells, everyday)), run_time=0.6)
    mass = star_disc(LEFT * 0.4 + DOWN * 0.4, 0.5)
    xs = np.linspace(-7.0, 7.0, 120)
    alpha = 0.42                                                 # exaggerated full bend
    half = pm.weak_lens_path(1.6, alpha / 2, xs)
    full = pm.weak_lens_path(1.6, alpha, xs)
    to_screen = lambda pts: [LEFT * 0.4 + DOWN * 0.4 + np.array([x, y_, 0]) for x, y_ in pts if abs(y_ - 0.4) < 4.2]
    time_only = DashedVMobject(VMobject(stroke_color=cfg.SPACETIME, stroke_width=5).set_points_smoothly(to_screen(half)),
                               num_dashes=50)
    both = VMobject(stroke_color=cfg.LIGHT, stroke_width=6).set_points_smoothly(to_screen(full))
    labels = VGroup(txt("time warping only: half", cfg.FONT["small"], cfg.SPACETIME),
                    txt("time + space: full bend", cfg.FONT["small"], cfg.LIGHT)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
    labels.move_to(LEFT * 3.8 + DOWN * 2.6)
    note = txt("bend exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 5.2 + UP * 3.2)
    scene.play(FadeIn(mass), FadeIn(note), run_time=0.6)
    scene.play(Create(time_only), FadeIn(labels[0]), run_time=1.6)
    scene.play(Create(both), FadeIn(labels[1]), run_time=1.6)
    play_in(scene, t, 6, Indicate(both, color=cfg.WHITE), run_time=1.0)

    # --- 6. Time is part of the geometry; what creates the curvature? -----------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(mass, time_only, both, labels, note)), run_time=0.6)
    part = chip("time is part of the geometry", cfg.GEOMETRY, cfg.FONT["body"]).move_to(UP * 1.4)
    scene.play(FadeIn(part, shift=UP * 0.15), run_time=0.8)
    scene.wait(3.2)
    question = txt("What creates this curvature?", cfg.FONT["title"], cfg.GOLD).move_to(DOWN * 0.6)
    fit_width(question, 13.0)
    scene.play(FadeIn(question, scale=1.04), run_time=1.2)
    finish(scene, t, fill=lambda s: [Indicate(question, color=cfg.WHITE, scale_factor=1.02, run_time=s)])
