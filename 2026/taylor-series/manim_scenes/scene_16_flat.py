"""Scene 16 — Smooth is not enough. The white curve y = e^(−1/x²) with
f(0) = 0 (``taylor_models.flat``) on equal-aspect axes. A zoom readout
climbs while the window around 0 shrinks through ``FLAT.zooms``: the curve
flattens onto the axis each time. At x = 0.1 the value is written out,
0.000…000372, with a brace counting 43 zeros (``FLAT.zeros_after_point``).
Then the Taylor series at 0 is shown as 0 + 0x + 0x² + ⋯ and drawn as a green
flat line along the axis; red gaps open between the line and the curve on
both sides. Last, a definition panel: analytic = equals its Taylor series
near every point, with green ticks for sin, cos and eˣ, and for this curve a
tick for smooth and a red cross for analytic.
"""

from manim_scenes.lesson_flow import *

F = pm.FLAT
ORIGIN_AT = np.array([0.0, -2.0, 0.0])
HALF_SCREEN = 6.2                      # screen half-width of the plotting window


class Scene16Flat(Scene):
    def construct(self) -> None:
        play_scene(self)


def window_curve(W: float, color: str = cfg.TRUE, width: float = 6) -> VGroup:
    """The curve over [−W, W], drawn at equal aspect: one unit = HALF_SCREEN / W screen units."""
    k = HALF_SCREEN / W
    xs = np.linspace(-W, W, 401)
    ys = pm.flat(xs)
    pts = [ORIGIN_AT + np.array([x * k, y * k, 0]) for x, y in zip(xs, ys) if y * k < 4.6]
    core = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0).set_points_as_corners(pts)
    return VGroup(core.copy().set_stroke(color, width=width * 3, opacity=0.13), core)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "Smooth is not enough")
    axis = Arrow(ORIGIN_AT + LEFT * (HALF_SCREEN + 0.2), ORIGIN_AT + RIGHT * (HALF_SCREEN + 0.4), buff=0,
                 stroke_color=cfg.MUTED, stroke_width=3.2, tip_length=0.22, max_tip_length_to_length_ratio=0.04)
    upright = Line(ORIGIN_AT + DOWN * 0.3, ORIGIN_AT + UP * 4.3, stroke_color=cfg.MUTED, stroke_width=3)
    W = ValueTracker(F.zooms[0])
    curve = live(VGroup(), lambda: window_curve(W.get_value()))

    # --- 0. meet the curve -------------------------------------------------------------------------------------------------------
    scene.play(Create(axis), Create(upright), run_time=0.8)
    scene.play(Create(curve), run_time=1.6)
    name = eq(r"y = e^{-1/x^2}", cfg.FONT["section"], cfg.TRUE).move_to([-4.3, 2.0, 0])
    at0 = eq(r"f(0) = 0", cfg.FONT["body"], cfg.MUTED).next_to(name, DOWN, buff=0.35)
    origin_dot = glow_dot(ORIGIN_AT, cfg.ANCHOR, 0.12)
    scene.play(FadeIn(name), run_time=0.7)
    scene.play(FadeIn(at0), FadeIn(origin_dot, scale=1.4), run_time=0.7)
    play_in(scene, t, 1, Wait(), run_time=0.5)

    # --- 1. zoom: flatter and flatter -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    zoom = live(VGroup(), lambda: eq(rf"\text{{zoom}} \times {F.zooms[0] / W.get_value():.0f}", cfg.FONT["body"],
                                     cfg.ANCHOR).move_to([5.2, 3.1, 0]))
    scene.play(FadeIn(zoom), FadeOut(VGroup(name, at0)), run_time=0.5)
    for half in F.zooms[1:]:
        scene.play(W.animate.set_value(half), run_time=1.8)
        scene.wait(0.6)
    zoom.clear_updaters()
    digits = f"{F.value:.2e}".split("e")[0].replace(".", "")
    tiny = eq([rf"f({fx(F.probe, 1)}) = 0.", r"\underbrace{000\cdots000}", digits], cfg.FONT["section"], cfg.TRUE)
    brace_tag = txt(f"{F.zeros_after_point} zeros", cfg.FONT["body"], cfg.MISS)
    tiny[1].set_color(cfg.MISS)
    block = VGroup(tiny, brace_tag.next_to(tiny[1], DOWN, buff=0.35)).move_to([0, 0.5, 0])
    backing = panel(block.width + 0.7, block.height + 0.5, opacity=0.97).move_to(block)
    scene.play(FadeIn(backing), FadeIn(tiny, shift=UP * 0.1), run_time=0.9)
    scene.play(FadeIn(brace_tag, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 2, Wait(), run_time=0.5)

    # --- 2. every derivative is zero: the series is a flat line -------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(block), FadeOut(backing), FadeOut(zoom), W.animate.set_value(F.zooms[0]), run_time=1.4)
    curve.clear_updaters()
    series = eq([r"0", r"+\,0\,x", r"+\,0\,x^2", r"+\,0\,x^3", r"+\cdots"], cfg.FONT["section"], cfg.APPROX).move_to([0, 3.05, 0])
    scene.play(Write(series), run_time=1.4)
    line = Line(ORIGIN_AT + LEFT * HALF_SCREEN, ORIGIN_AT + RIGHT * HALF_SCREEN, stroke_color=cfg.APPROX, stroke_width=8)
    play_in(scene, t, 3, Create(line), run_time=1.4)

    # --- 3. the gap: positive everywhere except at 0 -----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    k = HALF_SCREEN / F.zooms[0]
    gaps = VGroup(*[Line(ORIGIN_AT + RIGHT * x * k, ORIGIN_AT + np.array([x * k, float(pm.flat(x)) * k, 0]),
                         stroke_color=cfg.MISS, stroke_width=5) for x in np.linspace(-F.zooms[0], F.zooms[0], 17)
                    if abs(x) > 0.3])
    scene.play(LaggedStart(*[Create(g) for g in gaps], lag_ratio=0.08), run_time=1.6)
    blind = txt("the instant knows nothing", cfg.FONT["body"], cfg.MISS).move_to([0, 1.8, 0])
    play_in(scene, t, 4, FadeIn(blind, shift=UP * 0.1), run_time=0.8)

    # --- 4. analytic ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    head = VGroup(txt("analytic", cfg.FONT["title"], cfg.RESULT),
                  txt("= equals its Taylor series near every point", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.3)
    fit_width(head, 12.5)
    head.move_to([0, 2.1, 0])
    scene.play(FadeIn(head[0], scale=1.05), run_time=0.7)
    scene.play(FadeIn(head[1], shift=UP * 0.1), run_time=0.7)
    good = VGroup(eq(r"\sin x,\ \cos x,\ e^x", cfg.FONT["section"], cfg.TRUE), check_mark(0.4))
    good.arrange(RIGHT, buff=0.5).move_to([0, 0.0, 0])
    bad = VGroup(eq(r"e^{-1/x^2}", cfg.FONT["section"], cfg.TRUE),
                 VGroup(txt("smooth", cfg.FONT["body"], cfg.APPROX), check_mark(0.32)).arrange(RIGHT, buff=0.2),
                 VGroup(txt("analytic", cfg.FONT["body"], cfg.MISS), cross_mark(0.3)).arrange(RIGHT, buff=0.2))
    bad.arrange(RIGHT, buff=0.7).move_to([0, -1.7, 0])
    scene.play(FadeIn(good, shift=UP * 0.1), run_time=0.8)
    scene.wait(0.6)
    scene.play(FadeIn(bad[0]), FadeIn(bad[1]), run_time=0.8)
    scene.play(FadeIn(bad[2], scale=1.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(bad[2], color=cfg.MISS, scale_factor=1.06)])
