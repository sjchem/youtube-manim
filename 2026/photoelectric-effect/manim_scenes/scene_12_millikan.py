"""Scene 12 — The man who did not believe it. Millikan's portrait. A graph of
stopping voltage against frequency: Einstein's prediction is a straight line, and
measured points drop onto it, each in the colour of its light. A second metal,
sodium, gives a parallel line further right. A slope triangle slides from one line
to the other unchanged: the slope is h/e, and h follows. The Nobel sentence ends it.
"""

from manim_scenes.photo_props import *

M = pm.MILLIKAN
CS, NA = pm.CAESIUM, pm.SODIUM
F0, F1 = 4.6, 8.6


def make_axes() -> Axes:
    return plot_axes((F0, F1), (0, 1.35), x_length=9.4, y_length=5.0, at=[-1.6, 0.2, 0], x_label="", y_label="", x_ticks=(5, 6, 7, 8), y_ticks=(0.5, 1.0), tick_size=30)


def line_for(axes: Axes, metal: pm.Metal, color: str) -> VGroup:
    hi = min(F1 - 0.15, metal.threshold + 1.28 / (pm.H_EV * 1e14))
    return curve_on(axes, lambda f: M.volts(f, metal), metal.threshold, hi, color, 5.5, samples=12)


class Scene12MillikansLine(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "The man who did not believe it")
    # --- 0. Millikan ------------------------------------------------------------------------------------------------------------
    face = portrait("millikan", "Robert Millikan", "photo: 1923", 3.3, [-3.9, 0.0, 0])
    cue(scene, t, 1.2)
    scene.play(FadeIn(face), run_time=0.9)
    ten = txt("about ten years of tests", cfg.FONT["body"], cfg.WHITE).move_to([3.1, -0.5, 0])
    doubt = txt("sure that Einstein is wrong", cfg.FONT["body"], cfg.RED).move_to([3.1, 0.8, 0])
    cue(scene, t, 2.8)
    scene.play(FadeIn(doubt), run_time=0.6)
    cue(scene, t, 6.2)
    scene.play(FadeIn(ten), run_time=0.6)

    # --- 1. the prediction ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    axes = make_axes()
    x_name = VGroup(txt("frequency", cfg.FONT["small"], cfg.CYAN), eq(r"\nu\ (10^{14}\ \text{Hz})", cfg.FONT["tiny"], cfg.CYAN)).arrange(RIGHT, buff=0.25).next_to(axes.x_axis, DOWN, buff=0.62)
    y_name = VGroup(txt("stopping voltage", cfg.FONT["small"], cfg.VOLTS), eq(r"V_0\ (\text{V})", cfg.FONT["tiny"], cfg.VOLTS)).arrange(RIGHT, buff=0.25)
    y_name.move_to([axes.y_axis.get_end()[0] + y_name.width / 2 + 0.3, axes.y_axis.get_end()[1] + 0.1, 0])
    scene.play(FadeIn(axes), run_time=0.7)
    scene.play(FadeIn(x_name), FadeIn(y_name), run_time=0.6)
    line = line_for(axes, CS, cfg.WHITE)
    guess = dashed_path(axes.c2p(CS.threshold, 0), line.core.get_end(), cfg.WHITE, 5, 0.7, dash=0.16)
    claim = txt("Einstein: a straight line", cfg.FONT["small"], cfg.WHITE).move_to([4.7, -0.9, 0])
    cue(scene, t, beat_time(scene, 1) + 9.0)
    scene.play(Create(guess), FadeIn(claim), run_time=1.4)

    # --- 2. and they did ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    pts = VGroup(*[glow_dot(axes.c2p(f, v), rgb_hex(nm), 0.15) for (f, v), nm in zip(M.points(CS), M.waves)])
    scene.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.6) for p in pts], lag_ratio=0.35), run_time=2.4)
    play_in(scene, t, 3, FadeIn(line), FadeOut(guess), run_time=0.7)

    # --- 3. another metal ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(claim), run_time=0.3)
    one = txt("caesium", cfg.FONT["small"], cfg.CAESIUM).next_to(line.core.point_from_proportion(0.72), UL, buff=0.22)
    scene.play(FadeIn(one), line.core.animate.set_stroke(cfg.CAESIUM), run_time=0.5)
    other = line_for(axes, NA, cfg.SODIUM)
    moving = line.copy()
    scene.play(ReplacementTransform(moving, other), run_time=1.6)
    pts2 = VGroup(*[glow_dot(axes.c2p(f, v), rgb_hex(nm), 0.13) for (f, v), nm in zip(M.points(NA), M.sodium_waves)])
    two = txt("sodium", cfg.FONT["small"], cfg.SODIUM).next_to(other.core.get_end(), UP, buff=0.18)
    scene.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.4) for p in pts2], lag_ratio=0.25), FadeIn(two), run_time=1.4)
    same = txt("same slope", cfg.FONT["body"], cfg.GOLD).move_to([5.75, 1.7, 0])
    play_in(scene, t, 4, FadeIn(same), run_time=0.7)

    # --- 4. the slope is h over e -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    s = pm.H_EV * 1e14
    tri = lambda metal: VGroup(*[Line(axes.c2p(*a), axes.c2p(*b), stroke_color=c, stroke_width=7) for a, b, c in
                                 (((metal.threshold + 0.6, 0.6 * s), (metal.threshold + 1.6, 0.6 * s), cfg.CYAN),
                                  ((metal.threshold + 1.6, 0.6 * s), (metal.threshold + 1.6, 1.6 * s), cfg.VOLTS))])
    step = tri(CS)
    scene.play(FadeOut(pts), FadeOut(pts2), FadeIn(step), run_time=0.7)
    scene.play(step.animate.move_to(tri(NA)), run_time=1.6)
    slope = boxed(eq([r"\text{slope}", "=", r"\frac{h}{e}"], cfg.FONT["body"]), cfg.GOLD).move_to([5.75, 0.15, 0])
    cue(scene, t, beat_time(scene, 4) + 3.4)
    scene.play(FadeIn(slope), run_time=0.7)
    const = VGroup(txt("Planck's constant", cfg.FONT["tiny"], cfg.WHITE), eq(rf"h = {pm.H * 1e34:.2f}\times 10^{{-34}}\ \text{{J s}}", cfg.FONT["tiny"], cfg.GOLD)).arrange(DOWN, buff=0.2).move_to([5.5, -1.75, 0])
    cue(scene, t, beat_time(scene, 4) + 8.0)
    scene.play(FadeIn(const, shift=UP * 0.1), run_time=0.7)

    # --- 5. the best evidence ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    him = portrait("millikan", "Millikan", "", 2.6, [-4.0, 0.9, 0])
    albert = portrait("einstein", "Einstein", "", 2.6, [4.0, 0.9, 0])
    scene.play(FadeIn(him), FadeIn(albert), run_time=0.8)
    proof = VMobject(stroke_color=cfg.GOLD, stroke_width=8).set_points_as_corners([[-2.0, 0.6, 0], [2.0, 1.9, 0]])
    beads = VGroup(*[glow_dot([x, 0.6 + 1.3 * (x + 2) / 4, 0], rgb_hex(nm), 0.13) for x, nm in zip(np.linspace(-1.7, 1.7, 6), M.waves)])
    scene.play(Create(proof), LaggedStart(*[FadeIn(b) for b in beads], lag_ratio=0.2), run_time=1.4)
    nobel = VGroup(txt("Nobel Prize in Physics 1921", cfg.FONT["body"], cfg.GOLD), txt("“the law of the photoelectric effect”", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.22).move_to([0, -2.75, 0])
    cue(scene, t, beat_time(scene, 5) + 5.4)
    scene.play(FadeIn(nobel, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [LaggedStart(*[b.animate(rate_func=there_and_back).scale(1.35) for b in beads], lag_ratio=0.2)])
