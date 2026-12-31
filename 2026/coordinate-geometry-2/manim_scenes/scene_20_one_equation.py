"""Scene 20 — One equation for all of them (the answer). Three equations in their
curves' colours, and a question mark. The fire-and-river rule is written with
the focus at (0, 0): PF = e · PM, so x² + y² = e²(x + d)². Collected, the
number in front of x² is 1 − e². A knob runs e through 0.6, 1 and 1.4 while
that number goes from plus through zero to minus and the drawn curve goes from
ellipse through parabola to hyperbola. The answer: one rule, only one number
changes, above four named curves with their values of e. The circle is shown
as the limit e → 0 at fixed size.
"""

from manim_scenes.conic_props import *

G = pm.FIRE
P = Plane([-2.35, -0.15, 0], 0.6, (-8.8, 5.2), (-5.6, 5.6), grid=False, names=False)
SIDE = 4.45


class Scene20OneEquation(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "20", "One equation for all of them")

    # --- 0. three equations --------------------------------------------------------------------------------------------------------
    three = VGroup(eq("y^2 = 4px", cfg.FONT["title"], cfg.PARA), eq(r"{x^2 \over a^2} + {y^2 \over b^2} = 1", cfg.FONT["title"], cfg.ELLI),
                   eq(r"{x^2 \over a^2} - {y^2 \over b^2} = 1", cfg.FONT["title"], cfg.HYPE)).arrange(RIGHT, buff=1.1)
    fit_width(three, 13.6).move_to([0, 1.2, 0])
    scene.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in three], lag_ratio=0.4), run_time=1.8)
    ask = txt("one for all?", cfg.FONT["title"], cfg.GOLD).move_to([0, -1.5, 0])
    cue(scene, t, 4.6)
    play_in(scene, t, 1, FadeIn(ask), run_time=0.6)

    # --- 1. the rule ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    e = Knob(G.walks[0])
    curve = lambda: G.curve(e())
    s = Knob(1.2)
    view = ghost(scene, lambda: VGroup(directrix_line(P, curve().directrix), focal_curve(P, curve(), width=7), focus_dot(P, curve().focus)))
    ways = ghost(scene, lambda: two_ways(P, curve().point(s()), curve()))
    scene.play(FadeOut(three), FadeOut(ask), run_time=0.45)
    scene.play(view.fade_to(1.0), ways.fade_to(1.0), run_time=0.6)
    rule = eq(["PF", "=", "e", r"\cdot", "PM"], 76)
    paint(rule, {0: cfg.FOCUS, 2: cfg.GOLD, 4: cfg.DIRECTRIX}).move_to([SIDE, 2.6, 0])
    cue(scene, t, beat_time(scene, 1) + 3.6)
    scene.play(FadeIn(rule), run_time=0.7)
    play_in(scene, t, 2, s.to(ways, 1.2 + TAU, rate_func=smooth), run_time=time_left(scene, t, 2) - 0.2)

    # --- 2. squared -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    squared = eq(["x^2 + y^2", "=", "e^2", "(x+d)^2"], cfg.FONT["section"])
    paint(squared, {0: cfg.FOCUS, 2: cfg.GOLD, 3: cfg.DIRECTRIX}).move_to([SIDE, 1.2, 0])
    scene.play(FadeIn(squared), run_time=0.6)
    collected = VGroup(eq("(1-e^2)", cfg.FONT["title"], cfg.GOLD), eq("x^2 + y^2", cfg.FONT["title"], cfg.WHITE)).arrange(RIGHT, buff=0.35)
    collected.add(eq(r"-\,2e^2d\,x - e^2d^2 = 0", cfg.FONT["section"], cfg.MUTED).next_to(collected, DOWN, buff=0.45))
    collected.move_to([SIDE, -0.9, 0])
    cue(scene, t, beat_time(scene, 2) + 3.0)
    scene.play(FadeIn(collected), run_time=0.7)
    cue(scene, t, beat_time(scene, 2) + 6.0)
    frame = glow_frame(collected[0], cfg.GOLD, 0.16)
    play_in(scene, t, 3, FadeIn(frame), run_time=0.6)

    # --- 3. everything depends on its sign ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    front = VGroup(collected[0], frame)
    scene.play(FadeOut(VGroup(rule, squared, *collected[1:])), ways.fade_to(0.0), run_time=0.35)
    scene.play(front.animate.move_to([SIDE, 2.7, 0]), run_time=0.55)

    def value() -> VGroup:
        """1 − e², live, with its sign."""
        v = curve().x2_coefficient
        v = 0.0 if abs(v) < 0.005 else v
        return VGroup(DecimalNumber(v, num_decimal_places=2, include_sign=abs(v) > 0, font_size=110, color=hue(e()))).move_to([SIDE, 1.1, 0])
    number = ghost(scene, value)
    scale = ghost(scene, e_scale(e, [SIDE, -0.6, 0]))
    e_name = eq("e", cfg.FONT["section"], cfg.WHITE).move_to([SIDE - 3.4, -0.6, 0])
    scene.play(number.fade_to(1.0), scale.fade_to(1.0), FadeIn(e_name), run_time=0.5)
    label = curve_name("ellipse", [SIDE, -2.2, 0])
    cue(scene, t, beat_time(scene, 3) + 4.2)
    scene.play(FadeIn(label), run_time=0.4)
    for kind, target, when in (("parabola", G.walks[1], 6.2), ("hyperbola", G.walks[2], 12.0)):
        cue(scene, t, beat_time(scene, 3) + when)
        scene.play(FadeOut(label), run_time=0.25)
        scene.play(e.to(view, target, rate_func=smooth), run_time=2.0)
        label = curve_name(kind, [SIDE, -2.2, 0])
        scene.play(FadeIn(label), run_time=0.4)
    play_in(scene, t, 4, e.to(view, 1.7, rate_func=there_and_back), run_time=2.6)

    # --- 4. the answer ---------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    xs = (-5.7, -1.95, 1.95, 5.7)
    row = family_row(0.67, -0.40, xs=xs, names=False)
    names = VGroup()
    values = VGroup()
    for kind, value, x in zip(pm.TABLE.names, pm.TABLE.e, xs):
        names.add(curve_name(kind, [x, -2.02, 0], cfg.FONT["small"]))
        formula = r"e \to 0" if kind == "circle" else value
        values.add(eq(formula, cfg.FONT["section"], HUES[kind]).move_to([x, -2.68, 0]))
    limit = note("limit at fixed size", [xs[0], -3.38, 0], cfg.FONT["label"])
    one = eq(["PF", "=", "e", r"\cdot", "PM"], 96)
    paint(one, {0: cfg.FOCUS, 2: cfg.GOLD, 4: cfg.DIRECTRIX}).move_to([0, 3.1, 0])
    answer = VGroup(txt("one rule", cfg.FONT["title"], cfg.WHITE), txt("one number changes", cfg.FONT["title"], cfg.GOLD)).arrange(RIGHT, buff=0.9).move_to([0, 1.7, 0])
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in row], lag_ratio=0.2), run_time=1.2)
    cue(scene, t, beat_time(scene, 4) + 4.6)
    scene.play(FadeIn(one), FadeIn(answer[0]), run_time=0.7)
    cue(scene, t, beat_time(scene, 4) + 6.4)
    scene.play(FadeIn(answer[1]), FadeIn(names), FadeIn(values), FadeIn(limit), run_time=0.7)
    finish(scene, t, fill=lambda left: [LaggedStart(*[Indicate(v, color=cfg.WHITE, scale_factor=1.12) for v in values], lag_ratio=0.3)])
