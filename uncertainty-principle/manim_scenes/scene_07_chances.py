"""Scene 07 — What the wave tells us. The packet (``DETECT.packet``: Δx = 1)
in white inside its teal envelope, top. The trap first: a soft blue blob of
"electron jelly" spread along the packet, labelled and struck with a red
cross. Then the meaning: the packet's size squared becomes a purple hill
below it, |ψ(x)|², named "probability density: where it is likely to
be found". The detector: electrons arrive one at a time as purple dots on a
strip under the hill (``DETECT.hits``, 320 seeded detections), and a purple
histogram grows on the hill's axis, its expected height matching the hill.
"Many" at the middle, "few" in the tails. The price: forty coloured bars of
wavenumber (``BUILD``'s bell) appear beneath the packet; the axis label k
turns into the gold p = ħk. The verdict: "gained: position" (teal) and
"paid: momentum" (gold), and the first glimpse of the uncertainty principle.
"""

from manim_scenes.lesson_flow import *

DT = pm.DETECT
PK = DT.packet
BU = pm.BUILD
TOPG = Graph([0, 2.2, 0], x_unit=1.55, y_unit=0.95, x_range=(-4.3, 4.3), y_range=(-1.1, 1.1), x_label="x", y_axis=False,
             arrows=False)
DEN = Graph([0, -1.55, 0], x_unit=1.55, y_unit=2.2, x_range=(-4.3, 4.3), y_range=(0, 1.1), x_label="x", y_axis=False)
STRIP_Y = -2.55


class Scene07Chances(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "What the wave tells us")

    # --- 0. not a cloud of jelly --------------------------------------------------------------------------------------------
    wave = TOPG.curve(PK.wave, cfg.PSI, 4.5, samples=900)
    env = VGroup(TOPG.path(PK.envelope, samples=300).set_stroke(cfg.X_COLOR, 3, 0.85),
                 TOPG.path(lambda x: -PK.envelope(x), samples=300).set_stroke(cfg.X_COLOR, 3, 0.85))
    scene.play(Create(wave), Create(env), run_time=1.2)
    blob = VGroup(*[Ellipse(width=2 * 1.55 * 1.8 * f, height=1.3 * f, stroke_width=0, fill_color=cfg.SKY,
                            fill_opacity=0.12).move_to([0, -0.9, 0]) for f in (1.0, 0.8, 0.6, 0.4)])
    jelly = txt("the electron, smeared like jelly?", cfg.FONT["body"], cfg.SKY).move_to([0, -2.6, 0])
    scene.play(FadeIn(blob, scale=0.8), FadeIn(jelly), run_time=0.9)
    no = cross_mark(0.55).move_to([0, -0.9, 0])
    play_in(scene, t, 1, Create(no), jelly.animate.set_color(cfg.RED), run_time=0.7)

    # --- 1. a recipe for chances: P = |ψ|² ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(blob, no, jelly)), run_time=0.4)
    hill = VGroup(DEN.fill(PK.density, cfg.PROB, 0.32), DEN.curve(PK.density, cfg.PROB, 4.5, samples=400))
    scene.play(FadeIn(DEN.axes), TransformFromCopy(env, hill), run_time=1.6)
    law = eq_chip(r"|\psi(x)|^2", cfg.PROB, cfg.FONT["section"]).move_to([4.7, 0.55, 0])
    scene.play(FadeIn(law, shift=LEFT * 0.1), run_time=0.7)
    meaning = VGroup(txt("probability density:", cfg.FONT["small"], cfg.PROB),
                     txt("where it is likely to be found", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.12)
    meaning.move_to([-4.7, 0.55, 0])
    play_in(scene, t, 2, FadeIn(meaning), run_time=0.6)

    # --- 2. detections, one at a time --------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(meaning), FadeOut(law), run_time=0.4)
    hits = DT.hits(cfg.SEED)
    jitter = np.random.default_rng(cfg.SEED + 2).uniform(-0.17, 0.17, len(hits))
    strip = RoundedRectangle(width=2 * 4.3 * 1.55 + 0.4, height=0.5, corner_radius=0.12, stroke_color=cfg.MUTED,
                             stroke_width=2, fill_color=cfg.PANEL, fill_opacity=0.9).move_to([0, STRIP_Y, 0])
    detector = txt("detector", cfg.FONT["tiny"], cfg.MUTED).next_to(strip, DOWN, buff=0.12)
    scene.play(FadeIn(strip), FadeIn(detector), run_time=0.4)
    count = ValueTracker(0)
    bw = 2 * DT.half_range / DT.bins
    top = DT.count * bw * float(PK.density_pdf(0.0))       # expected tallest column = hill height 1

    def arrived() -> VGroup:
        n = int(count.get_value())
        dots = VGroup(*[Dot([DEN.p(x, 0)[0], STRIP_Y + j, 0], radius=0.045, color=cfg.PROB) for x, j in
                        zip(hits[:n], jitter[:n])])
        counts, edges = np.histogram(hits[:n], bins=np.linspace(-DT.half_range, DT.half_range, DT.bins + 1))
        cols = histogram_bars(DEN, counts, edges, cfg.PROB, top=top, opacity=0.55)
        return VGroup(cols, dots)

    live_hits = LiveDraw(arrived)
    scene.add(live_hits)
    scene.bring_to_front(hill)
    scene.play(count.animate(rate_func=lambda a: a ** 1.6).set_value(DT.count), run_time=5.9)
    play_in(scene, t, 3, Indicate(hill, color=cfg.PROB, scale_factor=1.0), run_time=0.6)

    # --- 3. many where high, few where low -----------------------------------------------------------------------------------
    beat(scene, t, 3)
    stop(live_hits)
    many = txt("many", cfg.FONT["body"], cfg.PROB).move_to(DEN.p(1.35, 0.88))
    few = VGroup(txt("few", cfg.FONT["body"], cfg.MUTED).move_to(DEN.p(-3.2, 0.42)),
                 txt("few", cfg.FONT["body"], cfg.MUTED).move_to(DEN.p(3.2, 0.42)))
    scene.play(FadeIn(many, shift=DOWN * 0.1), run_time=0.5)
    scene.play(FadeIn(few), run_time=0.5)
    each = txt("each lands in one spot; together they follow the wave", cfg.FONT["small"], cfg.WHITE).move_to([0, -3.4, 0])
    scene.play(FadeOut(detector), run_time=0.2)
    play_in(scene, t, 4, FadeIn(each), run_time=0.6)

    # --- 4. the price: many wavenumbers = many momenta ------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(live_hits, hill, DEN.axes, DEN.names, many, few, each, strip)), run_time=0.5)
    SB = Graph([0, -2.6, 0], x_unit=1.0, y_unit=1.9, x_range=(-4.5, 4.5), y_range=(0, 1.1), x_label="", y_axis=False)
    n = BU.bell
    bars = spectrum_bars(SB, BU.ks(n), BU.sizes(n), k0=BU.k0, top=BU.sizes(n).max(), height=1.0, bar_width=0.14)
    k_name = eq("k", cfg.FONT["section"], cfg.K_COLOR).next_to(SB.x_axis.get_end(), DOWN, buff=0.15) \
        .align_to(SB.x_axis.get_end(), RIGHT)
    many_k = txt("many wavenumbers", cfg.FONT["body"], cfg.WHITE).move_to([0, -0.05, 0])
    scene.play(FadeIn(SB.axes), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.03), FadeIn(k_name),
               FadeIn(many_k), run_time=1.6)
    scene.wait(1.0)
    p_name = eq(r"p = \hbar k", cfg.FONT["section"], cfg.P_COLOR).next_to(SB.x_axis.get_end(), DOWN, buff=0.15) \
        .align_to(SB.x_axis.get_end(), RIGHT)
    many_p = txt("many momenta", cfg.FONT["body"], cfg.P_COLOR).move_to([0, -0.05, 0])
    scene.play(FadeOut(many_k), FadeOut(k_name), run_time=0.35)
    play_in(scene, t, 5, FadeIn(p_name), FadeIn(many_p), run_time=0.7)

    # --- 5. gained position, paid momentum --------------------------------------------------------------------------------------
    beat(scene, t, 5)
    gained = VGroup(txt("gained:", cfg.FONT["body"], cfg.MUTED), txt("position", cfg.FONT["body"], cfg.X_COLOR)).arrange(RIGHT, buff=0.2)
    paid = VGroup(txt("paid:", cfg.FONT["body"], cfg.MUTED), txt("momentum", cfg.FONT["body"], cfg.P_COLOR)).arrange(RIGHT, buff=0.2)
    pair = VGroup(gained, paid).arrange(RIGHT, buff=1.4).move_to([0, -0.05, 0])
    scene.play(FadeOut(many_p), run_time=0.3)
    scene.play(FadeIn(gained, shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(paid, shift=UP * 0.1), run_time=0.6)
    glimpse = chip("first glimpse of the uncertainty principle", cfg.GOLD, cfg.FONT["small"]).move_to([0, 0.72, 0])
    scene.play(FadeIn(glimpse, scale=1.05), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(glimpse, color=cfg.GOLD, scale_factor=1.0)])
