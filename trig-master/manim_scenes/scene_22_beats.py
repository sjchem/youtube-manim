"""Scene 22 — beats and the sum-to-product formula (NCERT Class 11, 3.4 identities).
Two speakers labelled 440 Hz (cyan) and 442 Hz (green); on the right a ring
that swells and fades twice per second (the beat you hear). Then three
stacked graphs of a slowed copy (10 and 12 cycles per second over one
second): wave 1 in cyan, wave 2 in green, with a gold band where they line up
(reinforce) and a red band where they oppose (cancel); their sum in gold on
the third axes, then the dashed white outline ±2|cos(2π·1·t)|. The identity:
sin(A + B) and sin(A − B) expanded, the cos A sin B terms cancel, giving
2 sin A cos B; with x = A + B, y = A − B the boxed sum-to-product formula.
Braces read it: a fast sine at the average frequency times a slow cosine at
half the difference — the outline, shown again under the formula. Real
numbers: 441 Hz tone, 2 beats per second = 442 − 440. Finally tuning by ear:
the second frequency slides down to the first, the outline stretches and the
live readout of beats per second falls to zero. Values from ``trig_models.BEATS``.
"""

from manim_scenes.trig_props import *
from manim_scenes.legacy import speaker_icon

B = pm.BEATS
AX_X = 0.55
AX_W = 11.8


class Scene22Beats(Scene):
    def construct(self) -> None:
        play_scene(self)


def wave_axes(y: float, height: float, amp: float) -> Axes:
    return trig_axes([0, 1], [-amp, amp], AX_W, height, at=[AX_X, y, 0])


def envelope_points(axes: Axes, f2: float, samples: int = 200) -> tuple[list, list]:
    """Upper and lower outline ±2|cos(pi (f2 - f1) t)| on ``axes`` — read by the contract audit."""
    ts = np.linspace(0, 1, samples)
    half = abs(f2 - B.show_f1) / 2
    env = 2 * np.abs(np.cos(2 * PI * half * ts))
    return [axes.c2p(t, e) for t, e in zip(ts, env)], [axes.c2p(t, -e) for t, e in zip(ts, env)]


def sum_curve(axes: Axes, f2: float, color: str = cfg.GOLD, width: float = 4) -> VMobject:
    ts = np.linspace(0, 1, 700)
    ys = np.sin(2 * PI * B.show_f1 * ts) + np.sin(2 * PI * f2 * ts)
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly([axes.c2p(t, y) for t, y in zip(ts, ys)])


def outline(axes: Axes, f2: float) -> VGroup:
    up, down = envelope_points(axes, f2)
    return VGroup(*[DashedVMobject(VMobject(stroke_color=cfg.WHITE, stroke_width=3).set_points_smoothly(pts),
                                   num_dashes=46) for pts in (up, down)])


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "22", "Beats and sum-to-product")
    hz = lambda f: rf"{fx(f)}\ \text{{Hz}}"

    # --- 0. two notes, one swelling tone --------------------------------------------------------------------------------
    spk1 = speaker_icon([-5.4, 1.3, 0], 0.62)
    spk2 = speaker_icon([-5.4, -1.5, 0], 0.62)
    n1 = eq(hz(B.f1), cfg.FONT["body"], cfg.SIN).next_to(spk1, RIGHT, buff=0.4)
    n2 = eq(hz(B.f2), cfg.FONT["body"], cfg.COS).next_to(spk2, RIGHT, buff=0.4)
    clock = ValueTracker(0.0)
    ring_c = np.array([3.6, -0.1, 0])

    def ring() -> VGroup:
        swell = abs(np.cos(PI * B.beat_rate * clock.get_value()))
        rings = VGroup()
        for k, r in enumerate((0.55, 1.0, 1.45)):
            rings.add(Circle(radius=r * (0.55 + 0.6 * swell), stroke_color=cfg.GOLD, stroke_width=6 - k,
                             stroke_opacity=0.15 + 0.8 * swell * (1 - 0.25 * k)).move_to(ring_c))
        return rings
    pulse = live(VGroup(), ring)
    hear = txt("you hear one tone that swells", cfg.FONT["small"], cfg.GOLD).move_to([3.6, -2.75, 0])
    beats_word = txt("beats", cfg.FONT["section"], cfg.GOLD).move_to(ring_c + UP * 2.05)
    scene.play(FadeIn(spk1), FadeIn(n1), run_time=0.8)
    scene.play(FadeIn(spk2), FadeIn(n2), run_time=0.8)
    scene.add(pulse)
    scene.play(FadeIn(hear), clock.animate.set_value(2.0), run_time=2.0, rate_func=linear)
    left = time_left(scene, t, 1) - 1.0
    if left > 0.5:
        scene.play(clock.animate.set_value(2.0 + left), FadeIn(beats_word), run_time=left, rate_func=linear)
    pulse.clear_updaters()
    play_in(scene, t, 1, FadeOut(VGroup(spk1, spk2, n1, n2, pulse, hear, beats_word)), run_time=0.8)

    # --- 1. two slowed waves, in and out of step ------------------------------------------------------------------------
    beat(scene, t, 1)
    ax1, ax2 = wave_axes(2.05, 1.25, 1.2), wave_axes(0.45, 1.25, 1.2)
    w1 = curve_on(ax1, lambda u: np.sin(2 * PI * B.show_f1 * u), 0, 1, cfg.SIN, 4, samples=400, glow=False)
    w2 = curve_on(ax2, lambda u: np.sin(2 * PI * B.show_f2 * u), 0, 1, cfg.COS, 4, samples=400, glow=False)
    tag1 = eq(r"f_1", cfg.FONT["body"], cfg.SIN).next_to(ax1, LEFT, buff=0.3)
    tag2 = eq(r"f_2", cfg.FONT["body"], cfg.COS).next_to(ax2, LEFT, buff=0.3)
    slow = txt("slowed down", cfg.FONT["tiny"], cfg.MUTED).next_to(ax1, UP, buff=0.12).align_to(ax1, RIGHT)
    period = 1 / (B.show_f2 - B.show_f1)  # the slowed waves line up again after one beat period
    in_t, out_t = period, period / 2
    def band(tt, color):
        top, bot = ax1.c2p(tt, 1.2), ax2.c2p(tt, -1.2)
        return Rectangle(width=0.45, height=top[1] - bot[1], stroke_width=0, fill_color=color, fill_opacity=0.2).move_to(
            [(top[0] + bot[0]) / 2, (top[1] + bot[1]) / 2, 0])
    good, bad = band(in_t, cfg.GOLD), band(out_t, cfg.RED)
    good_tag = txt("reinforce", cfg.FONT["small"], cfg.GOLD).next_to(good, DOWN, buff=0.15)
    bad_tag = txt("cancel", cfg.FONT["small"], cfg.RED).next_to(bad, DOWN, buff=0.15)
    scene.play(Create(ax1), Create(ax2), FadeIn(tag1), FadeIn(tag2), FadeIn(slow), run_time=0.9)
    scene.play(Create(w1), Create(w2), run_time=2.0)
    scene.play(FadeIn(good), FadeIn(good_tag), run_time=0.8)
    play_in(scene, t, 2, FadeIn(bad), FadeIn(bad_tag), run_time=0.8)

    # --- 2. their sum and its outline ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    ax3 = wave_axes(-2.15, 2.3, 2.2)
    total = sum_curve(ax3, B.show_f2)
    tag3 = eq(r"f_1{+}f_2", cfg.FONT["small"], cfg.GOLD).next_to(ax3, LEFT, buff=0.15)
    env = outline(ax3, B.show_f2)
    ask = txt("where does the outline come from?", cfg.FONT["small"], cfg.WHITE).move_to([AX_X, -3.65, 0])
    scene.play(FadeOut(VGroup(good_tag, bad_tag)), Create(ax3), FadeIn(tag3), run_time=0.7)
    scene.play(Create(total), run_time=2.0)
    scene.play(Create(env), run_time=1.2)
    play_in(scene, t, 3, FadeIn(ask), run_time=0.8)

    # --- 3. the identity ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(ax1, ax2, w1, w2, tag1, tag2, slow, good, bad, ax3, total, tag3, env, ask)), run_time=0.8)
    size = cfg.FONT["section"]
    r1 = eq([r"\sin(A+B) =", r"\sin A\cos B", "+", r"\cos A\sin B"], size)
    r2 = eq([r"\sin(A-B) =", r"\sin A\cos B", "-", r"\cos A\sin B"], size)
    rows = VGroup(r1, r2).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, 1.6, 0])
    paint(r1, {1: cfg.SIN, 3: cfg.COS})
    paint(r2, {1: cfg.SIN, 3: cfg.COS})
    rule = Line([-5.0, 0.35, 0], [5.0, 0.35, 0], stroke_color=cfg.MUTED, stroke_width=3)
    added = boxed(eq(r"\sin(A+B) + \sin(A-B) = 2\sin A\cos B", size, cfg.RESULT)).move_to([0, -0.7, 0])
    scene.play(FadeIn(r1, shift=DOWN * 0.1), run_time=1.0)
    scene.play(FadeIn(r2, shift=DOWN * 0.1), run_time=1.0)
    cuts = VGroup(cancel(r1[3]), cancel(r2[3]))
    scene.play(Create(cuts), Create(rule), run_time=0.9)
    play_in(scene, t, 4, FadeIn(added, scale=1.05), run_time=1.0)

    # --- 4. rename: the sum-to-product formula --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    names = VGroup(eq(r"x = A+B,\qquad y = A-B", cfg.FONT["section"], cfg.PHASE),
                   eq(r"A = \frac{x+y}{2},\qquad B = \frac{x-y}{2}", cfg.FONT["section"], cfg.PHASE))
    names.arrange(DOWN, buff=0.3).move_to([0, 0.5, 0])
    stp = eq([r"\sin x + \sin y =", r"2\sin\frac{x+y}{2}", r"\cos\frac{x-y}{2}"], cfg.FONT["section"])
    paint(stp, {1: cfg.SIN, 2: cfg.COS})
    stp_box = boxed(stp).move_to([0, -2.1, 0])
    scene.play(FadeOut(VGroup(r1, r2, cuts, rule)), run_time=0.5)
    scene.play(added.animate.move_to([0, 2.7, 0]).scale(0.8), run_time=0.5)
    scene.play(FadeIn(names, shift=DOWN * 0.1), run_time=1.4)
    play_in(scene, t, 5, FadeIn(stp_box, scale=1.05), run_time=1.2)

    # --- 5. read it physically ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(added, names)), run_time=0.5)
    scene.play(stp_box.animate.move_to([0, 2.45, 0]), run_time=0.5)
    fast_brace = Brace(stp[1], DOWN, color=cfg.SIN, buff=0.12)
    slow_brace = Brace(stp[2], DOWN, color=cfg.COS, buff=0.12)
    fast = txt("fast: average", cfg.FONT["small"], cfg.SIN).next_to(fast_brace, DOWN, buff=0.1).shift(LEFT * 1.4)
    slow_t = txt("slow: half the difference", cfg.FONT["small"], cfg.COS).next_to(slow_brace, DOWN, buff=0.1)
    slow_t.shift(RIGHT * 1.0)
    ax4 = wave_axes(-2.0, 2.4, 2.2)
    total4 = sum_curve(ax4, B.show_f2)
    env4 = outline(ax4, B.show_f2).set_color(cfg.COS)
    scene.play(GrowFromCenter(fast_brace), FadeIn(fast), run_time=0.9)
    scene.play(GrowFromCenter(slow_brace), FadeIn(slow_t), run_time=0.9)
    scene.play(Create(ax4), Create(total4), run_time=1.6)
    play_in(scene, t, 6, Create(env4), run_time=1.0)

    # --- 6. the real notes -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    real = VGroup(
        eq(rf"\frac{{{fx(B.f1)} + {fx(B.f2)}}}{{2}} = {hz(B.mean)}", cfg.FONT["body"], cfg.SIN),
        eq(rf"{fx(B.f2)} - {fx(B.f1)} = {fx(B.beat_rate)}\ \text{{beats per second}}", cfg.FONT["body"], cfg.COS),
    ).arrange(DOWN, buff=0.3)
    fit_width(real, 12.8)
    real.move_to([0, 0.35, 0])
    back = BackgroundRectangle(real, color=cfg.BG, fill_opacity=0.85, buff=0.15)
    scene.play(FadeOut(VGroup(fast, slow_t)), run_time=0.5)
    scene.play(FadeIn(back), FadeIn(real[0], shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 7, FadeIn(real[1], shift=UP * 0.1), Indicate(env4, color=cfg.WHITE), run_time=1.4)

    # --- 7. tuning by ear ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    f2 = ValueTracker(B.show_f2)
    live_sum = live(VMobject(), lambda: sum_curve(ax4, f2.get_value()))
    live_env = live(VGroup(), lambda: outline(ax4, f2.get_value()).set_color(cfg.COS))
    rate = always_redraw(lambda: VGroup(
        txt("beats per second", cfg.FONT["body"], cfg.COS),
        DecimalNumber(f2.get_value() - B.show_f1, num_decimal_places=1, font_size=64, color=cfg.COS),
    ).arrange(RIGHT, buff=0.35).move_to([0, -0.05, 0]))
    scene.play(FadeOut(VGroup(real, back, fast_brace, slow_brace)), run_time=0.6)
    scene.remove(total4, env4)
    scene.add(live_sum, live_env, rate)
    scene.play(f2.animate.set_value(B.show_f1), run_time=6.5, rate_func=smooth)
    for m in (live_sum, live_env, rate):
        m.clear_updaters()
    tuned = chip("beats stop: the frequencies match", cfg.GOLD).move_to([0, 0.95, 0])
    scene.play(FadeIn(tuned, scale=1.05), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(stp_box, color=cfg.WHITE, scale_factor=1.03)])
