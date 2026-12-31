"""Scene 01 — A secret inside waves. The Fourier lesson's recap: a white square
wave built from 1, 2, 3, 5 and 12 odd waves (``SQUARE``), with a counter. It
melts into one glowing wave packet (``Packet``) that tilts with its luminous profile plane. An electron streaks across
empty space with a fading trail and stops: a teal chip asks "where exactly?",
a gold arrow and chip ask "what momentum?" (p = mv). A cricket ball flies the
same path; both of its chips get green ticks. Then the hero: the squeeze pair
— the packet above (teal envelope and position bracket) and its gold momentum
spread below. Teal arrows press the packet narrow (Δx 1.4 → 0.45) and the
gold spread widens; pinning the momentum (Δx → 1.6) does the opposite. The
name "Heisenberg's uncertainty principle" and the central question. Three
suspect cards (clumsy instruments, looking disturbs it, nature itself) with
a 3-2-1 countdown. Two coloured waves slide into one white sum ("the answer
is in waves"), then the title card over the packet.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Curve, Face, Segment, Stage

SQ = pm.SQUARE
G = Graph([-5.6, -0.2, 0], x_unit=5.6, y_unit=2.05, x_range=(0, 2.0), y_range=(-1.2, 1.2), x_label="", y_axis=False,
          arrows=False)
SQUEEZE = (1.0, 0.45, 1.6, 1.0)          # Δx: start, squeezed, momentum pinned, back


class Scene01SecretInWaves(Scene):
    def construct(self) -> None:
        play_scene(self)


def counter(terms: int) -> VGroup:
    n = txt(str(terms), cfg.FONT["section"], cfg.WHITE)
    word = txt("wave" if terms == 1 else "waves", cfg.FONT["body"], cfg.MUTED)
    return VGroup(n, word).arrange(RIGHT, buff=0.22, aligned_edge=DOWN).move_to([4.6, 2.55, 0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01", "A secret inside waves")

    # --- 0. last time: waves built a square ------------------------------------------------------------------------------
    stages = SQ.stages
    wave = G.curve(lambda x: SQ.partial(stages[0], x), cfg.SUM, 5, samples=1200)
    count = counter(stages[0])
    scene.play(FadeIn(G.axes), Create(wave), FadeIn(count), run_time=1.4)
    for n in stages[1:]:
        new_count = counter(n)
        scene.play(Transform(wave, G.curve(lambda x, n=n: SQ.partial(n, x), cfg.SUM, 5, samples=1200)),
                   FadeOut(count, run_time=0.3), run_time=0.8)
        scene.play(FadeIn(new_count), run_time=0.25)
        count = new_count
    square = chip("smooth curves → a sharp square", cfg.MUTED, cfg.FONT["small"]).move_to([0, -2.9, 0])
    play_in(scene, t, 1, FadeIn(square, shift=UP * 0.1), run_time=0.6)

    # --- 1. today: something stranger ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    packet = pm.Packet(sigma=0.8, k0=7.0)
    PG = Graph([0, -0.2, 0], x_unit=1.0, y_unit=2.0, x_range=(-6.4, 6.4), y_range=(-1.1, 1.1), x_label="", y_axis=False,
               arrows=False)
    glow = PG.curve(packet.wave, cfg.PSI, 5, samples=1200)
    scene.play(FadeOut(square), FadeOut(count), FadeOut(G.axes), run_time=0.4)
    scene.play(ReplacementTransform(wave, glow), run_time=1.6)

    profile = Stage(at=[0, -0.2, 0], distance=30)
    xs = np.linspace(-6.4, 6.4, 600)
    profile.add_body(
        Face([[-6.4, 0, -3.2], [6.4, 0, -3.2], [6.4, 0, 1.8], [-6.4, 0, 1.8]], cfg.X_COLOR,
             opacity=0.06, edge_opacity=0.22),
        *[Segment([x, 0, -3.2], [x, 0, 1.8], cfg.GRID, 2, 0.52) for x in np.linspace(-6.4, 6.4, 9)],
        Segment([-6.4, 0, 0], [6.4, 0, 0], cfg.X_COLOR, 2, 0.30),
        Curve(np.column_stack([xs, 2 * packet.wave(xs), np.zeros_like(xs)]), cfg.PSI, width=5, bias=0.05),
        *[Curve(np.column_stack([xs, sign * 2 * packet.envelope(xs), np.zeros_like(xs)]), cfg.X_COLOR,
                width=2.5, glow=False, opacity=0.8) for sign in (-1, 1)],
    )
    show(scene, profile, 1.2, FadeOut(glow), *profile.turn(yaw=-0.28, pitch=0.43))
    limit = txt("a limit on quantum precision", cfg.FONT["body"], cfg.GOLD).move_to([0, 2.65, 0])
    play_in(scene, t, 2, FadeIn(limit, shift=DOWN * 0.1), *profile.turn(yaw=-0.37, pitch=0.49), run_time=1.25)

    # --- 2. an electron: where? what momentum? ---------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, profile, 0.5, FadeOut(limit))
    path_y = 0.3
    along = ValueTracker(-7.4)
    e = electron([-7.4, path_y, 0], 0.13)
    e.add_updater(lambda m: m.move_to([along.get_value(), path_y, 0]))
    trail = LiveDraw(lambda: VGroup(*[Line([along.get_value() - 0.35 * (k + 1), path_y, 0],
                                           [along.get_value() - 0.35 * k, path_y, 0], stroke_color=cfg.SKY,
                                           stroke_width=6 - k * 0.45, stroke_opacity=0.5 * (1 - k / 12))
                                      for k in range(12)]))
    scene.add(trail, e)
    scene.play(along.animate.set_value(-0.6), run_time=1.8, rate_func=rate_functions.ease_out_cubic)
    scene.play(trail.fade_to(0.0), run_time=0.4)
    stop(e, trail)
    scene.remove(trail)
    where = chip("where exactly?", cfg.X_COLOR, cfg.FONT["body"]).move_to([-3.6, 2.0, 0])
    pin = DashedLine([-0.6, path_y + 0.35, 0], [-0.6, 1.45, 0], stroke_color=cfg.X_COLOR, stroke_width=3)
    scene.play(FadeIn(where, shift=DOWN * 0.1), Create(pin), run_time=0.8)
    v = VecArrow([-0.35, path_y, 0], [1.9, path_y, 0], cfg.P_COLOR, width=0.11)
    scene.add(v)
    scene.play(v.grow_in(), run_time=0.8)
    mom = VGroup(chip("what momentum?", cfg.P_COLOR, cfg.FONT["body"]), eq_chip(r"p = m\,v", cfg.P_COLOR, cfg.FONT["body"]))
    mom.arrange(RIGHT, buff=0.35).move_to([3.0, -1.5, 0])
    scene.play(FadeIn(mom[0], shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 3, FadeIn(mom[1], shift=UP * 0.1), run_time=0.6)

    # --- 3. a cricket ball: both answered ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    stop(v)
    scene.play(FadeOut(e), FadeOut(v), FadeOut(pin), FadeOut(mom[1]), run_time=0.4)
    ball = cricket_ball([-7.0, path_y, 0], 0.5)
    roll = ValueTracker(-7.0)
    last = [-7.0]

    def rolling(m):
        x = roll.get_value()
        m.shift(RIGHT * (x - last[0]))
        m.rotate(-(x - last[0]) / 0.5)
        last[0] = x

    ball.add_updater(rolling)
    scene.add(ball)
    scene.play(roll.animate.set_value(-0.6), run_time=1.6, rate_func=rate_functions.ease_out_cubic)
    ball.clear_updaters()
    ticks = VGroup(check_mark(0.28).next_to(where, RIGHT, buff=0.25), check_mark(0.28).next_to(mom[0], RIGHT, buff=0.25))
    scene.play(LaggedStart(*[Create(c) for c in ticks], lag_ratio=0.4), run_time=0.9)
    both = txt("both, as precisely as our instruments allow", cfg.FONT["small"], cfg.MUTED).move_to([0, -2.9, 0])
    play_in(scene, t, 4, FadeIn(both), run_time=0.6)

    # --- 4. the hero: squeeze position, momentum spreads ------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    pair = SqueezePair(top=(0, 1.3, 0), bottom=(0, -2.75, 0), sigma=SQUEEZE[0], labels=False)
    wave_live, spec_live = pair.wave(), pair.spectrum()
    dx_live, dk_live = pair.dx_bracket(-1.28, None), pair.dk_bracket(-0.3, None)
    for live_mob in (wave_live, spec_live, dx_live, dk_live):
        live_mob.alpha = 0.0
        scene.add(live_mob)
    tags = VGroup(txt("position spread", cfg.FONT["body"], cfg.X_COLOR).move_to([-5.2, 2.3, 0]),
                  txt("momentum spread", cfg.FONT["body"], cfg.P_COLOR).move_to([-5.2, -1.1, 0]))
    scene.play(*[m.fade_to(1.0) for m in (wave_live, spec_live, dx_live, dk_live)], FadeIn(tags), run_time=1.2)
    press = squeeze_arrows(pair.top.p(0, 0), SQUEEZE[0] * 2.2, cfg.X_COLOR)
    scene.play(FadeIn(press), run_time=0.4)
    scene.play(pair.knob.to(wave_live, SQUEEZE[1]),
               press.animate.become(squeeze_arrows(pair.top.p(0, 0), SQUEEZE[1] * 2.2, cfg.X_COLOR)),
               run_time=3.0)
    scene.wait(0.8)
    pins = squeeze_arrows(pair.bottom.p(0, 0.55), 1 / (2 * SQUEEZE[1]) * pair.bottom.xu, cfg.P_COLOR)
    scene.play(FadeOut(press), FadeIn(pins), run_time=0.4)
    scene.play(pair.knob.to(wave_live, SQUEEZE[2]),
               pins.animate.become(squeeze_arrows(pair.bottom.p(0, 0.55), 1 / (2 * SQUEEZE[2]) * pair.bottom.xu,
                                                  cfg.P_COLOR)),
               run_time=3.2)
    scene.wait(0.6)
    play_in(scene, t, 5, FadeOut(pins), pair.knob.to(wave_live, SQUEEZE[3]), run_time=1.6)

    # --- 5. the name, and the question -------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    name = result_label("Heisenberg's uncertainty principle", cfg.GOLD, cfg.FONT["title"]).move_to([0, 1.5, 0])
    scene.play(FadeIn(name, shift=DOWN * 0.1), run_time=0.8)
    question = VGroup(txt("Why can't an electron have a sharp position", cfg.FONT["body"], cfg.WHITE),
                      txt("and a sharp momentum at once?", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.16)
    question.move_to([0, -0.6, 0])
    question_back = on_panel(question, cfg.GOLD, 0.35, 0.97)
    play_in(scene, t, 6, FadeIn(question_back, shift=UP * 0.1), run_time=0.8)

    # --- 6. pick a suspect -----------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    cards = suspect_cards(y=0.15)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards], lag_ratio=0.35), run_time=1.6)
    pick = txt("pick one", cfg.FONT["body"], cfg.GOLD).move_to([-1.6, -2.75, 0])
    scene.play(FadeIn(pick), run_time=0.4)
    countdown(scene, [1.2, -2.75, 0], 3)
    play_in(scene, t, 7, FadeOut(pick), run_time=0.4)

    # --- 7. the answer is in waves -----------------------------------------------------------------------------------------
    beat(scene, t, 7)
    small = faint(cards.copy().scale(0.55).move_to([0, 2.4, 0]), 0.45)
    scene.play(Transform(cards, small), run_time=0.9)
    WG = Graph([-5.6, -0.9, 0], x_unit=1.0, y_unit=0.55, x_range=(0, 11.2), y_range=(-2.2, 2.2), x_label="", y_axis=False,
               arrows=False)
    shift_ = ValueTracker(1.6)
    a = LiveDraw(lambda: WG.curve(lambda x: np.cos(1.6 * x), cfg.INDIGO, 4, samples=500)
                 .shift(UP * shift_.get_value()))
    b = LiveDraw(lambda: WG.curve(lambda x: np.cos(1.9 * x), cfg.AMBER, 4, samples=500)
                 .shift(DOWN * shift_.get_value()))
    a.alpha = b.alpha = 0.0
    scene.add(a, b)
    scene.play(a.fade_to(1.0), b.fade_to(1.0), run_time=0.6)
    scene.play(shift_.animate.set_value(0.0), a.fade_to(0.0), b.fade_to(0.0), run_time=1.6)
    stop(a, b)
    scene.remove(a, b)
    total = WG.curve(lambda x: np.cos(1.6 * x) + np.cos(1.9 * x), cfg.SUM, 5, samples=700)
    scene.play(FadeIn(total), run_time=0.5)
    together = txt("waves, coming together", cfg.FONT["body"], cfg.WHITE).move_to([0, -2.85, 0])
    play_in(scene, t, 8, FadeIn(together, shift=UP * 0.1), run_time=0.6)

    # --- 8. title ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    clear(scene, run_time=0.5)
    back = pm.Packet(sigma=1.1, k0=6.0)
    TG = Graph([0, -2.0, 0], x_unit=1.05, y_unit=1.0, x_range=(-6.6, 6.6), y_range=(-1.1, 1.1), x_label="", y_axis=False,
               arrows=False)
    behind = TG.curve(back.wave, cfg.PSI, 4, samples=1200, opacity=0.55)
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 1.25, 0])
    series = txt(f"{cfg.CHANNEL} · {cfg.SERIES_LABEL}", cfg.FONT["small"], cfg.MUTED).next_to(card, DOWN, buff=0.4)
    scene.play(Create(behind), FadeIn(card, scale=1.04), run_time=1.4)
    scene.play(FadeIn(series, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [behind.animate(rate_func=there_and_back).shift(RIGHT * 0.25)])
