"""Scene 10 — Building a square wave. The opening sound's sizes return as bars
1, 1/3, 1/5; faint bars 1/7, 1/9, … follow, "forever". Prediction: smooth
waves beside a red sharp jump with a "?" and a countdown. Then the build on a
two-cycle graph with the target step dashed: the partial sum of 1, 5, 20 and
100 odd harmonics (``SQUARE.cases``, ``SQUARE.partial``) morphs from a smooth
wave to an almost perfect square, a readout counting the waves. The recipe —
odd harmonics only, sizes 1/n — sits above, and gold dashed levels mark the
step at ±π/4. At the jump every sine is zero, so a green dot sits on the
midpoint (``SQUARE.at_jump``). The challenge: at the middle of the top step
(t = ¼) the sines are +1, −1, +1, −1, …; after a countdown, a number line
shows the partial sums 1, 1 − ⅓, … zig-zagging in on π/4
(``SQUARE.at_middle``), and the boxed series names it (Madhava–Leibniz).
"""

from manim_scenes.lesson_flow import *

S = pm.SQUARE
G = Graph([-6.0, -0.55, 0], x_unit=5.6, y_unit=2.2, x_range=(0, 2.05), y_range=(-1.15, 1.15), x_label="t")
SAMPLES = 4000


class Scene10SquareWave(Scene):
    def construct(self) -> None:
        play_scene(self)


def partial_curve(terms: int, color: str = cfg.SUM) -> VGroup:
    return G.curve(lambda s: S.partial(terms, s), 0, 2.0, color, 6, samples=SAMPLES)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "Building a square wave")

    # --- 0. the sizes continue: 1, 1/3, 1/5, 1/7, 1/9, ... ---------------------------------------------------------------
    base_y = -1.6
    bars = VGroup()
    labels = VGroup()
    for k in range(7):
        n = S.harmonic(k)
        h = 3.6 / n
        x = -4.8 + 1.6 * k
        bar = Rectangle(width=0.9, height=h, stroke_width=0, fill_color=cfg.harmonic_color(n),
                        fill_opacity=0.92 if k < 3 else 0.5).move_to([x, base_y + h / 2, 0])
        bars.add(bar)
        labels.add(eq(size_tex(1 / n), cfg.FONT["section"], cfg.harmonic_color(n)).next_to(bar, UP, buff=0.18))
    names = VGroup(*[txt(f"{S.harmonic(k)}×", 30, cfg.MUTED).move_to([-4.8 + 1.6 * k, base_y - 0.4, 0]) for k in range(7)])
    floor = Line([-5.6, base_y, 0], [6.3, base_y, 0], stroke_color=cfg.MUTED, stroke_width=3)
    dots = txt("… forever", cfg.FONT["section"], cfg.MUTED).move_to([4.0, 1.3, 0])
    scene.play(FadeIn(floor), *[GrowFromEdge(b, DOWN) for b in bars[:3]], *[FadeIn(l) for l in labels[:3]],
               FadeIn(names[:3]), run_time=1.0)
    scene.wait(2.2)
    scene.play(LaggedStart(*[AnimationGroup(GrowFromEdge(b, DOWN), FadeIn(l), FadeIn(nm))
                             for b, l, nm in zip(bars[3:], labels[3:], names[3:])], lag_ratio=0.35), run_time=2.0)
    play_in(scene, t, 1, FadeIn(dots, shift=LEFT * 0.2), run_time=0.6)

    # --- 1. predict: can smooth waves build a sharp jump? -------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    smooth_g = Graph([-6.0, 0.2, 0], x_unit=4.4, y_unit=0.55, x_range=(0, 1), y_range=(-1, 1), x_label="", arrows=False)
    smooth_waves = VGroup(*[smooth_g.curve(lambda s, n=n: np.sin(TAU * n * s), 0, 1, cfg.harmonic_color(n), 4,
                                           opacity=0.85).shift(UP * (1.2 - 1.2 * i))
                            for i, n in enumerate((1, 3, 5))])
    jump_g = Graph([1.6, -0.2, 0], x_unit=4.0, y_unit=1.4, x_range=(0, 1), y_range=(-1, 1), x_label="", arrows=False)
    jump = jump_g.curve(lambda s: np.where(s < 0.5, 1.0, -1.0), 0, 1, cfg.MISS, 6, samples=801)
    plus = txt("→", cfg.FONT["hero"], cfg.MUTED).move_to([-0.6, 0.0, 0])
    ask = txt("a sharp jump?", cfg.FONT["section"], cfg.GOLD).move_to([3.6, 2.2, 0])
    scene.play(LaggedStart(*[Create(w) for w in smooth_waves], lag_ratio=0.25), run_time=1.4)
    scene.play(FadeIn(plus), Create(jump), FadeIn(ask), run_time=1.0)
    countdown(scene, [3.6, -2.4, 0], 3)
    beat(scene, t, 2)

    # --- 2. watch: 1, 5, 20, 100 waves ----------------------------------------------------------------------------------
    clear(scene, run_time=0.5)
    target = VGroup(*[dashed_path(G.p(a, y), G.p(b, y), cfg.MUTED, 3, 0.5)
                      for a, b, y in ((0, 0.5, S.height), (0.5, 1.0, -S.height), (1.0, 1.5, S.height), (1.5, 2.0, -S.height))],
                    *[dashed_path(G.p(x, -S.height), G.p(x, S.height), cfg.MUTED, 3, 0.5) for x in (0.5, 1.0, 1.5)])
    count = ValueTracker(S.cases[0])
    counter = live(VGroup(), lambda: VGroup(txt(fx(count.get_value()), cfg.FONT["title"], cfg.SUM),
                                            txt("wave" if round(count.get_value()) == 1 else "waves", cfg.FONT["body"], cfg.MUTED))
                   .arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to([3.6, 2.55, 0]))
    curve = partial_curve(S.cases[0])
    scene.play(FadeIn(G.axes), FadeIn(G.names), FadeIn(target), Create(curve), FadeIn(counter), run_time=1.2)
    scene.wait(1.0)
    for terms, word in zip(S.cases[1:], ("the tops flatten", "the sides get steep", "almost a perfect square")):
        new = partial_curve(terms)
        scene.play(Transform(curve, new), count.animate.set_value(terms), run_time=1.3)
        tag = txt(word, cfg.FONT["body"], cfg.GOLD).move_to([-1.4, 2.6, 0])
        scene.play(FadeIn(tag, shift=UP * 0.1), run_time=0.4)
        scene.wait(0.9)
        scene.play(FadeOut(tag), run_time=0.3)
    beat(scene, t, 3)

    # --- 3. the recipe; the step at pi/4 ---------------------------------------------------------------------------------
    freeze(counter)
    recipe = eq(r"\sin t + \tfrac13\sin 3t + \tfrac15\sin 5t + \tfrac17\sin 7t + \cdots", cfg.FONT["section"], cfg.SUM)
    recipe.move_to([0, 2.65, 0])
    odd = txt("odd harmonics only · sizes 1/n", cfg.FONT["small"], cfg.GOLD).next_to(recipe, DOWN, buff=0.25)
    scene.play(FadeOut(counter), FadeIn(recipe, shift=DOWN * 0.1), run_time=0.7)
    scene.play(FadeIn(odd), run_time=0.5)
    levels = VGroup(G.hline(S.height, cfg.GOLD, 4, 0.95, x0=0, x1=2.0), G.hline(-S.height, cfg.GOLD, 4, 0.95, x0=0, x1=2.0))
    quarter = VGroup(eq(r"\tfrac{\pi}{4}", cfg.FONT["section"], cfg.GOLD).next_to(G.p(2.0, S.height), RIGHT, buff=0.2),
                     eq(r"-\tfrac{\pi}{4}", cfg.FONT["section"], cfg.GOLD).next_to(G.p(2.0, -S.height), RIGHT, buff=0.2))
    play_in(scene, t, 4, Create(levels), FadeIn(quarter), run_time=1.0)

    # --- 4. right at the jump: the midpoint --------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(recipe), FadeOut(odd), run_time=0.4)
    jump_x = 0.5
    mid = glow_dot(G.p(jump_x, S.at_jump(S.cases[-1])), cfg.AVERAGE, 0.12)
    ring = Circle(radius=0.5, stroke_color=cfg.AVERAGE, stroke_width=5).move_to(mid)
    zero = VGroup(txt("every sine is zero here", cfg.FONT["body"], cfg.WHITE),
                  txt("→ the midpoint", cfg.FONT["body"], cfg.AVERAGE)).arrange(RIGHT, buff=0.3).move_to([0, 2.65, 0])
    scene.play(Create(ring), FadeIn(mid, scale=1.5), run_time=0.7)
    scene.play(FadeIn(zero, shift=DOWN * 0.1), run_time=0.6)
    halfway = txt("halfway", cfg.FONT["small"], cfg.AVERAGE).next_to(ring, RIGHT, buff=0.15)
    play_in(scene, t, 5, FadeIn(halfway), run_time=0.5)

    # --- 5. challenge: the middle of the top step ---------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(zero), FadeOut(ring), FadeOut(mid), FadeOut(halfway), run_time=0.4)
    probe = DashedLine(G.p(S.middle, -1.1), G.p(S.middle, 1.1), stroke_color=cfg.ANGLE, stroke_width=4)
    probe_dot = glow_dot(G.p(S.middle, S.partial(S.cases[-1], S.middle)), cfg.ANGLE, 0.11)
    signs = [int(round(np.sin(TAU * S.harmonic(k) * S.middle))) for k in range(4)]
    sign_row = VGroup(txt("sines here:", cfg.FONT["body"], cfg.MUTED),
                      *[txt(("+1" if v > 0 else "−1") + ("," if k < 3 else ", …"), cfg.FONT["body"],
                            cfg.harmonic_color(S.harmonic(k))) for k, v in enumerate(signs)]).arrange(RIGHT, buff=0.3)
    sign_row.move_to([0.6, 2.65, 0])
    scene.play(Create(probe), FadeIn(probe_dot), run_time=0.7)
    scene.play(FadeIn(sign_row, shift=DOWN * 0.1), run_time=0.7)
    scene.wait(1.2)
    your = txt("your turn: what does it add up to?", cfg.FONT["body"], cfg.GOLD).move_to([0.6, -3.1, 0])
    scene.play(FadeIn(your, shift=UP * 0.1), run_time=0.5)
    countdown(scene, [-5.2, 2.3, 0], 3)
    beat(scene, t, 6)

    # --- 6. 1 − 1/3 + 1/5 − … → pi/4 ------------------------------------------------------------------------------------
    clear(scene, run_time=0.5)
    lo, hi = 0.62, 1.04
    L = lambda v: np.array([-5.6 + (v - lo) / (hi - lo) * 11.2, -0.6, 0.0])
    line = Line(L(lo), L(hi), stroke_color=cfg.MUTED, stroke_width=4)
    pi_mark = Line(L(S.height) + DOWN * 0.3, L(S.height) + UP * 0.3, stroke_color=cfg.GOLD, stroke_width=6)
    pi_tag = eq(r"\tfrac{\pi}{4}", cfg.FONT["section"], cfg.GOLD).next_to(pi_mark, DOWN, buff=0.2)
    one_tag = txt("1", cfg.FONT["body"], cfg.MUTED).next_to(L(1.0), DOWN, buff=0.35)
    scene.play(Create(line), FadeIn(pi_mark), FadeIn(pi_tag), FadeIn(one_tag), run_time=0.8)
    series = eq([r"1", r"-\tfrac13", r"+\tfrac15", r"-\tfrac17", r"+\tfrac19", r"-\tfrac1{11}", r"+\cdots"],
                cfg.FONT["title"], cfg.SUM)
    total = eq(r"= \tfrac{\pi}{4}", cfg.FONT["title"], cfg.GOLD).next_to(series, RIGHT, buff=0.3)
    whole = VGroup(series, total).move_to([0, 2.3, 0])
    prev = None
    hops = VGroup()
    for k in range(S.challenge_terms):
        value = S.at_middle(k + 1)
        dot_ = Dot(L(value) + UP * 0.0, radius=0.1, fill_color=cfg.harmonic_color(S.harmonic(k)))
        anims = [FadeIn(series[k], shift=DOWN * 0.1)]
        if prev is not None:
            arc = ArcBetweenPoints(L(prev) + UP * 0.12, L(value) + UP * 0.12, angle=PI / 2.2 if value < prev else -PI / 2.2,
                                   stroke_color=cfg.harmonic_color(S.harmonic(k)), stroke_width=4)
            hops.add(arc)
            anims.append(Create(arc))
        scene.play(*anims, FadeIn(dot_, scale=1.6), run_time=0.75)
        hops.add(dot_)
        prev = value
    scene.play(FadeIn(series[S.challenge_terms:]), run_time=0.4)
    scene.play(FadeIn(total, shift=LEFT * 0.1), run_time=0.6)
    frame = glow_frame(whole, cfg.GOLD)
    scene.play(Create(frame), run_time=0.6)
    name = chip("the Madhava–Leibniz series for π", cfg.GOLD, cfg.FONT["small"]).move_to([0, -2.4, 0])
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(pi_mark, color=cfg.GOLD, scale_factor=1.3)])
