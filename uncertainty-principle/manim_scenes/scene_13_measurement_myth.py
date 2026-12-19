"""Scene 13 — Is it caused by looking? The popular story, acted out: an
electron sits under a microscope; an orange light wiggle flies in, strikes
it, and the electron is kicked away along a dashed track ("popular
explanation: the light kicks it"). The verdict on the story: "the kick is
real" / "but not the root". The packet returns (wave above, wavenumber
spread below, Δx and Δk brackets) under the chip "before any light, before any
instrument". The factory (``PILES``, illustrative units, ħ = 1): a box of
identical electrons streams them right; half go up to "measure position", half
down to "measure momentum", and two seeded histograms pile up (360 each). Each
pile gets its bracket at one standard deviation: Δx = 1.0 (teal) and Δp = 0.5
(gold), and the green floor returns: Δx Δp ≥ ħ/2 — met, not beaten. The three
suspect cards from the opening return with verdicts: clumsy instruments ✗
"no", looking disturbs it "real, not the reason", nature itself ✓ "yes"; the
third card glows. Close: "the limit belongs to the state" and "no better
microscope will remove it".
"""

from manim_scenes.lesson_flow import *

PI_ = pm.PILES
SEED = cfg.SEED
POS_G = Graph([3.6, 0.55, 0], x_unit=0.75, y_unit=1.0, x_range=(-PI_.half_range_x, PI_.half_range_x), y_range=(0, 1.6),
              x_label="x", y_axis=False)
MOM_G = Graph([3.6, -2.65, 0], x_unit=0.75, y_unit=1.0, x_range=(-PI_.half_range_x, PI_.half_range_x),
              y_range=(0, 1.6), x_label="p", y_axis=False)


class Scene13MeasurementMyth(Scene):
    def construct(self) -> None:
        play_scene(self)


def pile(graph: Graph, samples: np.ndarray, n: int, color: str, top: float) -> VGroup:
    edges = np.linspace(-PI_.half_range_x, PI_.half_range_x, PI_.bins + 1)
    counts, _ = np.histogram(samples[:n], bins=edges)
    return histogram_bars(graph, counts, edges, color, top=top, opacity=0.7)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "Is it caused by looking?")

    # --- 0. the popular story: light kicks the electron --------------------------------------------------------------------------
    scope = microscope_icon(cfg.MUTED, 1.7).move_to([0.1, 1.75, 0])
    e = electron([0.0, -0.4, 0], 0.16)
    scene.play(FadeIn(scope), FadeIn(e, scale=0.6), run_time=0.8)
    pop = chip("popular explanation", cfg.MUTED, cfg.FONT["small"]).move_to([-4.6, 2.75, 0])
    scene.play(FadeIn(pop), run_time=0.4)
    xs = np.linspace(-1.6, 0.0, 120)
    wig = VMobject(stroke_color=cfg.PHOTON, stroke_width=6).set_points_smoothly(
        [np.array([x, 0.16 * np.sin(14 * x), 0]) for x in xs])
    wig.move_to([-5.6, -0.4, 0])
    light = txt("light", cfg.FONT["small"], cfg.PHOTON).move_to([-5.6, -1.0, 0])
    scene.play(Create(wig), FadeIn(light), run_time=0.6)
    scene.play(wig.animate.move_to([-0.95, -0.4, 0]), light.animate.move_to([-0.95, -1.0, 0]), run_time=1.3,
               rate_func=rate_functions.ease_in_sine)
    kick_to = np.array([3.4, 1.0, 0])
    track = DashedLine([0.0, -0.4, 0], kick_to, stroke_color=cfg.SKY, stroke_width=3, dash_length=0.14)
    scene.play(Flash(e.get_center(), color=cfg.PHOTON, line_length=0.35, num_lines=12), FadeOut(wig), FadeOut(light),
               e.animate.move_to(kick_to), Create(track), run_time=0.9)
    kicks = txt("the light kicks it", cfg.FONT["body"], cfg.PHOTON).move_to([3.4, -1.3, 0])
    play_in(scene, t, 1, FadeIn(kicks, shift=UP * 0.1), run_time=0.6)

    # --- 1. real, but not the root ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    real = txt("the kick is real", cfg.FONT["body"], cfg.WHITE).move_to([0, -2.5, 0])
    root = txt("but not the root", cfg.FONT["body"], cfg.GOLD).move_to([0, -3.25, 0])
    scene.play(FadeIn(real, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.4)
    play_in(scene, t, 2, FadeIn(root, shift=UP * 0.1), run_time=0.6)

    # --- 2. the spreads were already there ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    pair = SqueezePair(top=(0, 0.9, 0), bottom=(0, -2.55, 0), sigma=1.0, k_height=1.25)
    wave, spec = pair.wave(), pair.spectrum()
    dxb, dkb = pair.dx_bracket(-1.25), pair.dk_bracket(-0.3)
    for live in (wave, spec, dxb, dkb):
        live.alpha = 0.0
    scene.add(wave, spec, dxb, dkb)
    before = chip("before any light, before any instrument", cfg.GREEN, cfg.FONT["body"]).move_to([0, 3.05, 0])
    scene.play(FadeIn(pair.top.group), FadeIn(pair.bottom.group), wave.fade_to(1.0), spec.fade_to(1.0), run_time=1.0)
    scene.play(FadeIn(before, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(0.6)
    play_in(scene, t, 3, dxb.fade_to(1.0), dkb.fade_to(1.0), run_time=0.8)

    # --- 3. identical electrons, two measurements -----------------------------------------------------------------------------------
    beat(scene, t, 3)
    stop(wave, spec, dxb, dkb)
    clear(scene, run_time=0.6)
    box = VGroup(RoundedRectangle(width=2.3, height=1.6, corner_radius=0.2, stroke_color=cfg.SKY, stroke_width=4,
                                  fill_color=cfg.PANEL, fill_opacity=1))
    box.add(wave_icon(cfg.PSI, 0.85).move_to(box[0].get_center() + UP * 0.2),
            txt("same state", cfg.FONT["tiny"], cfg.SKY).move_to(box[0].get_center() + DOWN * 0.45))
    box.move_to([-5.5, -1.05, 0])
    stations = VGroup(
        VGroup(txt("measure", cfg.FONT["tiny"], cfg.MUTED), txt("position", cfg.FONT["small"], cfg.X_COLOR))
        .arrange(DOWN, buff=0.08).move_to([-0.9, 1.4, 0]),
        VGroup(txt("measure", cfg.FONT["tiny"], cfg.MUTED), txt("momentum", cfg.FONT["small"], cfg.P_COLOR))
        .arrange(DOWN, buff=0.08).move_to([-0.9, -1.8, 0]))
    upper = VMobject().set_points_smoothly([box.get_right(), [-3.2, 0.2, 0], [-2.3, 1.0, 0], [-1.9, 1.0, 0]])
    lower = VMobject().set_points_smoothly([box.get_right(), [-3.2, -2.2, 0], [-2.3, -2.6, 0], [-1.9, -2.6, 0]])
    for lane in (upper, lower):
        lane.set_stroke(cfg.MUTED, 2.5, 0.5)
    scene.play(FadeIn(box), run_time=0.6)
    scene.play(Create(upper), Create(lower), FadeIn(stations), FadeIn(POS_G.group), FadeIn(MOM_G.group), run_time=0.9)

    n = Knob(0.0)
    clock = Knob(0.0)
    xs_s, ps_s = PI_.positions(SEED), PI_.momenta(SEED)
    top = float(max(np.histogram(xs_s, bins=PI_.bins, range=(-PI_.half_range_x, PI_.half_range_x))[0].max(),
                    np.histogram(ps_s, bins=PI_.bins, range=(-PI_.half_range_x, PI_.half_range_x))[0].max())) / 1.5

    def stream() -> VGroup:
        dots = VGroup()
        if n() <= 0.5 or n() >= PI_.count - 0.5:
            return dots
        for lane in (upper, lower):
            for j in range(6):
                u = (clock() + j / 6) % 1.0
                dots.add(Dot(lane.point_from_proportion(u), radius=0.07, color=cfg.SKY))
        return dots

    flow = LiveDraw(stream)
    piles = LiveDraw(lambda: VGroup(pile(POS_G, xs_s, int(n()), cfg.X_COLOR, top),
                                    pile(MOM_G, ps_s, int(n()), cfg.P_COLOR, top)))
    scene.add(flow, piles)
    scene.play(n.to(flow, float(PI_.count), rate_func=rate_functions.ease_in_out_sine),
               clock.to(flow, 7.0, rate_func=linear), run_time=5.6)
    each = note(f"{PI_.count} electrons each · illustrative units").move_to([3.6, 2.6, 0])
    play_in(scene, t, 4, FadeIn(each), run_time=0.5)

    # --- 4. each pile has a spread; the product meets the floor ---------------------------------------------------------------------
    beat(scene, t, 4)
    stop(flow, piles)
    bx = bracket(POS_G.p(-PI_.dx, -0.3), POS_G.p(PI_.dx, -0.3), cfg.X_COLOR, r"\Delta x", label_side=LEFT,
                 size=cfg.FONT["body"])
    bp = bracket(MOM_G.p(-PI_.dp, -0.3), MOM_G.p(PI_.dp, -0.3), cfg.P_COLOR, r"\Delta p", label_side=LEFT,
                 size=cfg.FONT["body"])
    bx.tag.shift(LEFT * 0.35)
    bp.tag.shift(LEFT * 0.75)
    scene.play(FadeIn(bx), run_time=0.7)
    scene.wait(1.0)
    scene.play(FadeIn(bp), run_time=0.7)
    scene.wait(1.6)
    floor = boxed(paint(eq([r"\Delta x", r"\,\Delta p", r"\ge", r"\frac{\hbar}{2}"], cfg.FONT["title"], cfg.WHITE),
                        {0: cfg.X_COLOR, 1: cfg.P_COLOR, 3: cfg.FLOOR}), cfg.RESULT)
    floor.move_to([-4.3, 2.4, 0])
    scene.play(FadeOut(each), FadeIn(floor.body, shift=DOWN * 0.1), Create(floor.frame), run_time=0.9)
    scene.wait(0.6)
    met = txt("never below the floor", cfg.FONT["small"], cfg.FLOOR).next_to(floor, DOWN, buff=0.25)
    play_in(scene, t, 5, FadeIn(met), run_time=0.5)

    # --- 5. the suspects: verdicts -------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    cards = suspect_cards(y=0.75)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards], lag_ratio=0.25), run_time=1.1)
    marks = [(r"\times", "no", cfg.MISS), (r"\sim", "real, not the reason", cfg.PHOTON),
             (r"\checkmark", "yes", cfg.GREEN)]
    verdicts = VGroup()
    for card, (sym, word, color) in zip(cards, marks):
        stamp = eq(sym, cfg.FONT["hero"], color).next_to(card.back, UP, buff=0.25)
        tag = txt(word, cfg.FONT["small"], color).next_to(card.back, DOWN, buff=0.3)
        verdicts.add(VGroup(stamp, tag))
    for i, v in enumerate(verdicts):
        scene.play(FadeIn(v[0], scale=1.4), FadeIn(v[1], shift=UP * 0.1), run_time=0.6)
        scene.wait(1.0 if i < 2 else 0.4)
    glow = cards[2].back.copy().set_stroke(cfg.GREEN, 7, 1.0).set_fill(opacity=0)
    scene.play(Create(glow), run_time=0.7)
    state = result_label("the limit belongs to the state", cfg.RESULT, cfg.FONT["section"]).move_to([0, -2.55, 0])
    scene.play(FadeIn(state, shift=UP * 0.1), run_time=0.7)
    scope_note = txt("no better microscope will remove it", cfg.FONT["small"], cfg.MUTED).move_to([0, -3.35, 0])
    scene.play(FadeIn(scope_note), run_time=0.5)
    finish(scene, t, fill=lambda left: [Indicate(glow, color=cfg.GREEN, scale_factor=1.0)])
