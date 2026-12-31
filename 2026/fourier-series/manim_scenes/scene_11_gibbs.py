"""Scene 11 — The stubborn overshoot. Two cycles of the 20-wave square sum;
a red box frames the rising edge at t = 1 and grows into a zoomed panel. In
the zoom (t from just before the jump to the middle of the step), the 5-wave
sum rises past the gold step level: a red level marks its first peak at
t = 1/(4N) (``SQUARE.peak_time``) and a red bracket the overshoot, "≈ 9 % of
the jump" beside a gold bracket for the jump itself (``SQUARE.overshoot``).
Then 20 waves and 100 waves: the peak stays as high (the readout stays at
9 %) while the ripple squeezes toward the jump. "the Gibbs phenomenon" names
it; a probe away from the jump shows every sum settling on the step. Then
its cousin: a bright square rebuilt from only its lowest 2D frequencies
(``RINGING``, illustrative) rings beside every edge. Last, Taylor against
Fourier on one cycle of the square wave: Taylor's cyan lens at the middle of
the top step draws a flat line through the whole cycle (every derivative
there is zero) and misses the jump; Fourier's amber sweep covers the whole
cycle and its 100-wave sum follows both steps. Chips: local knowledge vs
global knowledge.
"""

from manim_scenes.lesson_flow import *

S = pm.SQUARE
RG = pm.RINGING
OVER = Graph([-6.0, 0.0, 0], x_unit=5.6, y_unit=1.9, x_range=(0, 2.05), y_range=(-1.1, 1.1), x_label="t")
EDGE = 1.0
Z = Graph([-2.6, -0.55, 0], x_unit=34.0, y_unit=2.45, x_range=(-0.05, 0.17), y_range=(-0.95, 1.12), x_label="",
          arrows=False)
SIDE_X = 5.2


class Scene11Gibbs(Scene):
    def construct(self) -> None:
        play_scene(self)


def zoom_curve(terms: int, color: str = cfg.SUM, width: float = 6, opacity: float = 1.0) -> VGroup:
    return Z.curve(lambda s: S.partial(terms, s), Z.x_range[0], Z.x_range[1], color, width, samples=2400,
                   opacity=opacity)


def gibbs_marks(terms: int) -> VGroup:
    peak_t, peak = S.peak_time(terms), S.peak(terms)
    level = Z.hline(peak, cfg.MISS, 3, 0.9, x0=0, x1=Z.x_range[1])
    x_b = Z.x_range[1] + 0.006
    over = BraceBetweenPoints(Z.p(x_b, S.height), Z.p(x_b, peak), direction=RIGHT, color=cfg.MISS, buff=0.05)
    dot_ = glow_dot(Z.p(peak_t, peak), cfg.MISS, 0.09)
    return VGroup(level, over, dot_)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "The stubborn overshoot")

    # --- 0. look closely at the edge -----------------------------------------------------------------------------------
    whole = OVER.curve(lambda s: S.partial(S.gibbs_cases[1], s), 0, 2.0, cfg.SUM, 5, samples=3000)
    scene.play(FadeIn(OVER.axes), Create(whole), run_time=1.4)
    box = Rectangle(width=0.22 * OVER.xu * 1.2, height=2.6 * OVER.yu * 0.9, stroke_color=cfg.MISS, stroke_width=5)
    box.move_to(OVER.p(EDGE + 0.06, 0.05))
    scene.play(Create(box), run_time=0.7)
    scene.wait(0.8)
    zoom_frame = Rectangle(width=(Z.x_range[1] - Z.x_range[0]) * Z.xu + 0.4, height=(Z.y_range[1] - Z.y_range[0]) * Z.yu + 0.3,
                           stroke_color=cfg.MISS, stroke_width=3, stroke_opacity=0.6)
    zoom_frame.move_to(Z.p((Z.x_range[0] + Z.x_range[1]) / 2, (Z.y_range[0] + Z.y_range[1]) / 2))
    scene.play(FadeOut(whole), FadeOut(OVER.axes), ReplacementTransform(box, zoom_frame), run_time=1.0)
    step = VGroup(Z.hline(-S.height, cfg.GOLD, 4, 0.9, x0=Z.x_range[0], x1=0, dashed=False),
                  Line(Z.p(0, -S.height), Z.p(0, S.height), stroke_color=cfg.GOLD, stroke_width=4, stroke_opacity=0.9),
                  Z.hline(S.height, cfg.GOLD, 4, 0.9, x0=0, x1=Z.x_range[1], dashed=False))
    curve = zoom_curve(S.gibbs_cases[1])
    play_in(scene, t, 1, FadeIn(step), Create(curve), run_time=1.0)

    # --- 1. five waves: about 9 % of the jump ---------------------------------------------------------------------------
    beat(scene, t, 1)
    jump_brace = BraceBetweenPoints(Z.p(Z.x_range[0], S.height), Z.p(Z.x_range[0], -S.height), direction=LEFT,
                                    color=cfg.GOLD, buff=0.1)
    jump_tag = txt("jump", cfg.FONT["small"], cfg.GOLD).next_to(jump_brace, LEFT, buff=0.12)
    count = ValueTracker(S.gibbs_cases[0])
    counter = VGroup(txt(fx(S.gibbs_cases[0]), cfg.FONT["title"], cfg.SUM), txt("waves", cfg.FONT["body"], cfg.MUTED)) \
        .arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to([SIDE_X, 2.5, 0])
    scene.play(Transform(curve, zoom_curve(S.gibbs_cases[0])), FadeIn(counter), FadeIn(jump_brace), FadeIn(jump_tag),
               run_time=1.0)
    marks = gibbs_marks(S.gibbs_cases[0])
    percent = VGroup(txt(f"≈ {fx(S.overshoot_percent(S.gibbs_cases[0]))} %", cfg.FONT["title"], cfg.MISS),
                     txt("of the jump", cfg.FONT["small"], cfg.MISS)).arrange(DOWN, buff=0.15).move_to([SIDE_X, 0.6, 0])
    scene.play(Create(marks[0]), FadeIn(marks[2]), run_time=0.6)
    scene.play(GrowFromCenter(marks[1]), FadeIn(percent, shift=LEFT * 0.1), run_time=0.7)
    beat(scene, t, 2)

    # --- 2. twenty, one hundred: narrower, never lower ---------------------------------------------------------------------
    for terms in S.gibbs_cases[1:]:
        new_counter = VGroup(txt(fx(terms), cfg.FONT["title"], cfg.SUM), txt("waves", cfg.FONT["body"], cfg.MUTED)) \
            .arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to(counter)
        new_percent = VGroup(txt(f"≈ {fx(S.overshoot_percent(terms))} %", cfg.FONT["title"], cfg.MISS),
                             txt("still", cfg.FONT["small"], cfg.MISS)).arrange(DOWN, buff=0.15).move_to(percent)
        new_marks = gibbs_marks(terms)
        scene.play(Transform(curve, zoom_curve(terms)), Transform(counter, new_counter), Transform(marks, new_marks),
                   Transform(percent, new_percent), run_time=1.6)
        narrower = txt("narrower", cfg.FONT["body"], cfg.GOLD).move_to([SIDE_X, -1.3, 0])
        scene.play(FadeIn(narrower, shift=LEFT * 0.15), run_time=0.5)
        scene.wait(1.6)
        scene.play(FadeOut(narrower), run_time=0.3)
    beat(scene, t, 3)

    # --- 3. the Gibbs phenomenon ---------------------------------------------------------------------------------------
    ghosts = VGroup(zoom_curve(S.gibbs_cases[0], cfg.H1, 3, 0.55), zoom_curve(S.gibbs_cases[1], cfg.H3, 3, 0.6))
    name = result_label("the Gibbs phenomenon", cfg.MISS, cfg.FONT["section"]).move_to([0.0, 3.1, 0])
    scene.play(FadeOut(counter), FadeOut(percent), run_time=0.35)
    scene.play(FadeIn(name, shift=DOWN * 0.1), FadeIn(ghosts), run_time=0.7)
    lines = VGroup(txt("every finite sum", cfg.FONT["small"], cfg.WHITE), txt("overshoots", cfg.FONT["small"], cfg.MISS),
                   txt("away from the jump,", cfg.FONT["small"], cfg.WHITE), txt("it settles", cfg.FONT["small"], cfg.AVERAGE)) \
        .arrange(DOWN, buff=0.18).move_to([SIDE_X + 0.3, 0.3, 0])
    scene.play(FadeIn(lines[:2]), run_time=0.6)
    scene.wait(1.6)
    probe_t = 0.12
    probe = DashedLine(Z.p(probe_t, -0.9), Z.p(probe_t, 1.05), stroke_color=cfg.AVERAGE, stroke_width=4)
    probe_dot = glow_dot(Z.p(probe_t, S.height), cfg.AVERAGE, 0.11)
    scene.play(Create(probe), FadeIn(probe_dot), FadeIn(lines[2:]), run_time=0.8)
    play_in(scene, t, 4, Indicate(probe_dot, color=cfg.AVERAGE, scale_factor=1.4), run_time=1.0)

    # --- 4. its cousin: ringing beside sharp edges ------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    sharp = image_from(RG.shown(RG.original), 4.2, scale=4).move_to([-3.3, -0.3, 0])
    ringing = image_from(RG.shown(RG.rebuilt), 4.2, scale=4).move_to([3.3, -0.3, 0])
    tag_a = txt("sharp edges", cfg.FONT["body"], cfg.WHITE).next_to(sharp, UP, buff=0.3)
    tag_b = txt("only a few waves kept", cfg.FONT["body"], cfg.MISS).next_to(ringing, UP, buff=0.3)
    arrow = Arrow([-0.8, -0.3, 0], [0.8, -0.3, 0], buff=0, stroke_width=8, color=cfg.MUTED)
    scene.play(FadeIn(sharp), FadeIn(tag_a), run_time=0.6)
    scene.play(GrowArrow(arrow), FadeIn(ringing), FadeIn(tag_b), run_time=0.8)
    ripple_note = VGroup(txt("ripples beside every edge", cfg.FONT["small"], cfg.GOLD), note("illustrative")) \
        .arrange(DOWN, buff=0.15).next_to(ringing, DOWN, buff=0.3)
    play_in(scene, t, 5, FadeIn(ripple_note), run_time=0.6)

    # --- 5. Taylor at the middle of a step: a flat line ---------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    W = Graph([-5.8, -0.6, 0], x_unit=9.0, y_unit=2.0, x_range=(0, 1.05), y_range=(-1.15, 1.15), x_label="t")
    square = VGroup(W.hline(S.height, cfg.SUM, 6, 1.0, dashed=False, x0=0, x1=0.5),
                    Line(W.p(0.5, S.height), W.p(0.5, -S.height), stroke_color=cfg.SUM, stroke_width=6),
                    W.hline(-S.height, cfg.SUM, 6, 1.0, dashed=False, x0=0.5, x1=1.0))
    scene.play(FadeIn(W.axes), Create(square), run_time=0.9)
    lens = VGroup(Circle(radius=0.42, stroke_color=cfg.CYAN, stroke_width=6), glow_dot(ORIGIN, cfg.CYAN, 0.08))
    lens.move_to(W.p(S.middle, S.height))
    taylor_name = txt("Taylor", cfg.FONT["section"], cfg.CYAN).next_to(lens, UP, buff=0.3)
    scene.play(FadeIn(lens, scale=1.4), FadeIn(taylor_name), run_time=0.7)
    flat = W.curve(lambda s: np.full_like(np.asarray(s, dtype=float), S.height), 0, 1.0, cfg.CYAN, 5)
    scene.play(Create(flat), run_time=1.4)
    why = VGroup(txt("every derivative here is zero", cfg.FONT["small"], cfg.CYAN),
                 txt("→ it never learns about the jump", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15)
    why.move_to([2.6, 2.4, 0])
    miss = VGroup(cross_mark(0.3), txt("missed", cfg.FONT["small"], cfg.MISS)).arrange(RIGHT, buff=0.2) \
        .move_to(W.p(0.78, 0.15))
    scene.play(FadeIn(why, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 6, FadeIn(miss, scale=1.2), run_time=0.6)

    # --- 6. Fourier looks at the whole cycle -------------------------------------------------------------------------------
    beat(scene, t, 6)
    sweep = ValueTracker(0.0)
    band = live(Rectangle(), lambda: Rectangle(width=max(sweep.get_value(), 0.001) * W.xu, height=2.3 * W.yu,
                                               stroke_width=0, fill_color=cfg.AMBER, fill_opacity=0.12)
                .move_to(W.p(sweep.get_value() / 2, 0)))
    fourier = W.trace(lambda s: S.partial(S.cases[-1], s), sweep.get_value, cfg.AMBER, 4, samples_per_unit=2400)
    scene.play(FadeOut(why), FadeOut(miss), flat.animate.set_stroke(opacity=0.3), run_time=0.4)
    scene.add(band, fourier)
    scene.play(sweep.animate(rate_func=linear).set_value(1.0), run_time=2.4)
    chips = VGroup(chip("Taylor: local", cfg.CYAN, cfg.FONT["body"]), chip("Fourier: global", cfg.AMBER, cfg.FONT["body"])) \
        .arrange(RIGHT, buff=0.6).move_to([0.5, 2.55, 0])
    scene.play(FadeOut(taylor_name), run_time=0.3)
    scene.play(FadeIn(chips, shift=DOWN * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(chips[1], color=cfg.AMBER, scale_factor=1.06)])
