"""Scene 10 — Anchor anywhere. A wide white sine wave with the cyan anchor
point a on it (a dashed drop marks a on the axis). An orange matching
parabola — the degree-2 Taylor polynomial ``taylor_models.sin_quadratic(a, x)``
— slides with the anchor from the left to the right and settles at a = 1.2,
always sharing height, slope and bend at the anchor. On its own screen the
local recipe is shown in three plain-language steps, followed by its name:
Taylor polynomial. Continuing the corrections gives a Taylor series,
with a question: does its sum match the curve? Then four animated graphics show a clock, thermometer, speaker wave and
neural-network control. Short captions name the input without boxed text.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.input_graphics import input_examples

AN = pm.ANCHOR
GRAPH = dict(origin=[0, 0.45, 0], x_unit=0.98, x_range=(-6.8, 6.8), y_unit=1.2, y_range=(-1.75, 1.75))
HALF = 2.1                                  # the parabola is drawn over [a − HALF, a + HALF]


class Scene10Anchor(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_graph() -> Graph:
    return Graph(**GRAPH, x_label="x", y_label="", grid=False)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "Anchor anywhere")
    g = make_graph()
    wave = g.curve(np.sin, *GRAPH["x_range"], cfg.TRUE, 6, samples=300)
    a = ValueTracker(0.0)

    # --- 0. the anchor can be anywhere -------------------------------------------------------------------------------------------
    scene.play(FadeIn(g.group), Create(wave), run_time=1.6)
    anchor = live(VGroup(), lambda: g.dot(a.get_value(), np.sin(a.get_value()), cfg.ANCHOR, 0.11))
    drop = live(VGroup(), lambda: VGroup(
        dashed_path(g.p(a.get_value(), np.sin(a.get_value())), g.p(a.get_value(), 0), cfg.ANCHOR, 2.5, 0.8, count=8),
        eq("a", cfg.FONT["body"], cfg.ANCHOR).next_to(g.p(a.get_value(), 0), DOWN if np.sin(a.get_value()) >= 0 else UP,
                                                       buff=0.2)))
    scene.play(FadeIn(anchor, scale=1.4), FadeIn(drop), run_time=0.8)
    play_in(scene, t, 1, a.animate.set_value(-1.0), run_time=2.0)

    # --- 1. the matching parabola slides -------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    bowl = g.live_curve(lambda: (lambda x: pm.sin_quadratic(a.get_value(), x), a.get_value() - HALF,
                                 a.get_value() + HALF), cfg.LAYER[2], 6)
    copy = words_panel("same height, slope and bend", cfg.LAYER[2], size=cfg.FONT["body"], at=(0, -2.6, 0), width=11)
    scene.add(bowl)
    scene.bring_to_front(anchor)
    scene.play(FadeIn(copy), run_time=0.7)
    scene.play(a.animate.set_value(AN.a_from), run_time=2.6)
    scene.play(a.animate.set_value(AN.a_to), run_time=5.0)
    play_in(scene, t, 2, a.animate.set_value(AN.a_shown), run_time=2.0)

    # --- 2. the Taylor polynomial, named ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    for m in (anchor, drop, bowl):
        m.clear_updaters()
    clear(scene, run_time=0.6)
    recipe = VGroup(*[chip(w, c, cfg.FONT["section"]) for w, c in (
        ("start at the known height", cfg.ANCHOR),
        ("follow the slope", cfg.LAYER[1]),
        ("correct for the bend, then more…", cfg.LAYER[2]))])
    recipe.arrange(DOWN, buff=0.35).move_to([0, 0.9, 0])
    box = recipe
    name = txt("Taylor polynomial: a finite local model", cfg.FONT["body"], cfg.RESULT).move_to([0, -1.5, 0])
    scene.play(FadeIn(box, scale=1.04), run_time=1.2)
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.7)
    scene.wait(2.0)
    mac = chip("a = 0:  Maclaurin polynomial", cfg.MUTED, cfg.FONT["body"]).move_to([0, -2.7, 0])
    play_in(scene, t, 3, FadeIn(mac, shift=UP * 0.1), run_time=0.8)

    # --- 3. forever: the Taylor series, and a question -----------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(box, name, mac)), run_time=0.5)
    series = VGroup(txt("Keep adding corrections…", cfg.FONT["section"], cfg.APPROX),
                    txt("Does the sum match the curve?", cfg.FONT["body"], cfg.MISS),
                    chip("Taylor series", cfg.RESULT, cfg.FONT["section"]))
    series.arrange(DOWN, buff=0.5)
    series.move_to([0, 0.9, 0])
    called = txt("A question worth testing", cfg.FONT["body"], cfg.MUTED).move_to([0, -1.6, 0])
    scene.play(Write(series), run_time=1.4)
    play_in(scene, t, 4, FadeIn(called), Indicate(series[1], color=cfg.MISS, scale_factor=1.3), run_time=1.0)

    # --- 4. any input at all --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(called), series.animate.shift(UP * 1.0), run_time=0.6)
    inputs = input_examples()
    for graphic, motion in inputs:
        scene.play(FadeIn(graphic, shift=UP * 0.12), run_time=0.6)
        scene.play(*motion(), run_time=0.45)
    finish(scene, t, fill=lambda seconds: [
        Indicate(series[2], color=cfg.APPROX, scale_factor=1.04),
        *(animation for _, motion in inputs for animation in motion()),
    ])
