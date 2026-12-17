"""Scene 09 — The two Fourier equations. Two cycles of the opening sound,
labelled f(t), with a brace for one period T. Then, on its own screen, the
coefficient equation c_n = (1/T)∫₀ᵀ f(t) e^{−inω₀t} dt, labelled piece by
piece: the pattern (white), the backwards-turning camera (teal), the average
over one period (green). c_n becomes a gold clock: its length is the size,
its angle (rose arc) the starting angle (``EXAMPLE_CLOCK``, illustrative).
Then the rebuilding equation f(t) = Σ c_n e^{inω₀t} ("every clock", "its own
speed", "under mild conditions") beside the three clocks of the sound,
spinning and tracing. Then a mirror pair (``MIRROR``): two half-size clocks
turning opposite ways, whose joint tip only moves up and down — the sideways
parts cancel, leaving a sine. Then the textbook form with a_n, b_n and the
b_n recipe (multiply by the matching sine, average, double). The mystery sound
is fed in; bars read b₁…b₅ = 1, 0, 1/3, 0, 1/5 (``CHORD.b``) — the hidden
clocks. Last, a related idea: a radio locks onto one station's frequency and
the other stations average away.
"""

from manim_scenes.lesson_flow import *

C = pm.CHORD
EX = pm.EXAMPLE_CLOCK


class Scene09Equations(Scene):
    def construct(self) -> None:
        play_scene(self)


def tag_under(part: Mobject, words: str, color: str, direction=DOWN, edge: float | None = None,
              drop: float = 0.0) -> VGroup:
    """A brace on ``part``; ``edge`` (a y) keeps it clear of the whole formula; ``drop`` stacks labels."""
    brace = Brace(part, direction, buff=0.12, color=color)
    if edge is not None:
        brace.shift(UP * (edge - (brace.get_top()[1] if direction is DOWN else brace.get_bottom()[1])))
    label = txt(words, cfg.FONT["small"], color).next_to(brace, direction, buff=0.15 + drop)
    leader = Line(brace.get_bottom(), label.get_top(), stroke_color=color, stroke_width=2) if drop else VMobject()
    return VGroup(brace, leader, label)


def radio_icon(at) -> VGroup:
    body = RoundedRectangle(width=2.6, height=1.7, corner_radius=0.25, stroke_color=cfg.MUTED, stroke_width=4,
                            fill_color=cfg.PANEL, fill_opacity=1).move_to(at)
    grille = VGroup(*[Circle(radius=r, stroke_color=cfg.MUTED, stroke_width=2.5).move_to(body.get_center() + LEFT * 0.55)
                      for r in (0.2, 0.38, 0.55)])
    knob = Circle(radius=0.3, stroke_color=cfg.GOLD, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=1)
    knob.move_to(body.get_center() + RIGHT * 0.75)
    pointer = Line(knob.get_center(), knob.get_center() + UP * 0.26 + RIGHT * 0.1, stroke_color=cfg.GOLD, stroke_width=4)
    antenna = Line(body.get_corner(UR) + LEFT * 0.35, body.get_corner(UR) + LEFT * 0.35 + UP * 1.0 + RIGHT * 0.45,
                   stroke_color=cfg.MUTED, stroke_width=4)
    return VGroup(antenna, body, grille, knob, pointer)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "The two Fourier equations")

    # --- 0. the pattern f(t), period T -----------------------------------------------------------------------------------
    g = Graph([-5.6, -0.2, 0], x_unit=5.4, y_unit=1.7, x_range=(0, 2.05), y_range=(-1.2, 1.2), x_label="t")
    sound = g.curve(C.wave, 0, 2.0, cfg.SUM, 6, samples=800)
    name = eq("f(t)", cfg.FONT["section"], cfg.SUM).move_to(g.p(0.25, 1.05) + UP * 0.2)
    period = BraceBetweenPoints(g.p(1, -1.15), g.p(0, -1.15), color=cfg.GOLD)
    period_tag = eq("T", cfg.FONT["section"], cfg.GOLD).next_to(period, DOWN, buff=0.15)
    scene.play(FadeIn(g.axes), FadeIn(g.names), Create(sound), run_time=1.6)
    scene.play(FadeIn(name), run_time=0.5)
    play_in(scene, t, 1, GrowFromCenter(period), FadeIn(period_tag), run_time=0.8)

    # --- 1. the coefficient equation, piece by piece ------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    formula = eq([r"c_n", r"=", r"\frac{1}{T}\int_0^T", r"f(t)", r"\,e^{-in\omega_0 t}", r"\,dt"], cfg.FONT["hero"])
    paint(formula, {0: cfg.GOLD, 2: cfg.AVERAGE, 3: cfg.SUM, 4: cfg.CAMERA, 5: cfg.AVERAGE})
    formula.move_to([0, 0.7, 0])
    scene.play(FadeIn(formula, shift=UP * 0.1), run_time=0.8)
    low = formula.get_bottom()[1] - 0.12
    pattern = tag_under(formula[3], "the pattern", cfg.SUM, edge=low)
    camera = tag_under(formula[4], "backwards-turning camera", cfg.CAMERA, edge=low, drop=0.75)
    camera[2].shift(RIGHT * 0.9)
    camera[1].put_start_and_end_on(camera[0].get_bottom(), camera[2].get_top())
    average = tag_under(VGroup(formula[2]), "average over one period", cfg.AVERAGE, UP, edge=formula.get_top()[1] + 0.3)
    omega = note(r"ω₀ = 2π/T: one turn per period").move_to([0, -2.9, 0])
    scene.play(FadeIn(pattern), run_time=0.5)
    scene.wait(0.8)
    scene.play(FadeIn(camera), FadeIn(omega), run_time=0.6)
    scene.wait(1.6)
    play_in(scene, t, 2, FadeIn(average), run_time=0.6)

    # --- 2. c_n is a clock -------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(pattern), FadeOut(camera), FadeOut(average), FadeOut(omega), run_time=0.4)
    scene.play(formula.animate.scale(0.72).move_to([0, 2.55, 0]), run_time=0.6)
    O = np.array([-2.4, -1.0, 0.0])
    R = 1.75
    rim = Circle(radius=R * EX.size, stroke_color=cfg.MUTED, stroke_width=2.5, stroke_opacity=0.6).move_to(O)
    axis = DashedLine(O, O + RIGHT * (R + 0.5), stroke_color=cfg.MUTED, stroke_width=2.5)
    tip = O + R * EX.size * np.array([np.cos(EX.phase), np.sin(EX.phase), 0.0])
    arm = VecArrow(O, tip, cfg.GOLD, width=0.1)
    angle_arc = Arc(radius=0.75, start_angle=0, angle=EX.phase, arc_center=O, stroke_color=cfg.ANGLE, stroke_width=6)
    cn = eq("c_n", cfg.FONT["section"], cfg.GOLD).next_to(tip, UR, buff=0.12)
    scene.play(Indicate(formula[0], color=cfg.GOLD), Create(rim), FadeIn(axis), run_time=0.8)
    scene.add(arm)
    scene.play(arm.grow_in(), FadeIn(cn), run_time=0.8)
    size_line = VGroup(txt("length", cfg.FONT["body"], cfg.GOLD), txt("→ the size", cfg.FONT["body"], cfg.WHITE)) \
        .arrange(RIGHT, buff=0.3)
    angle_line = VGroup(txt("angle", cfg.FONT["body"], cfg.ANGLE), txt("→ the starting angle", cfg.FONT["body"], cfg.WHITE)) \
        .arrange(RIGHT, buff=0.3)
    VGroup(size_line, angle_line).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([3.4, -0.6, 0])
    scene.play(FadeIn(size_line, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.0)
    scene.play(Create(angle_arc), FadeIn(angle_line, shift=UP * 0.1), run_time=0.8)
    illus = note("illustrative clock").move_to(O + DOWN * (R + 0.55))
    play_in(scene, t, 3, FadeIn(illus), run_time=0.5)

    # --- 3. rebuilding: every clock spinning, added -------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    rebuild = eq([r"f(t)", r"=", r"\sum_{n=-\infty}^{\infty}", r"c_n", r"\,e^{+in\omega_0 t}"], cfg.FONT["hero"])
    paint(rebuild, {0: cfg.SUM, 2: cfg.WHITE, 3: cfg.GOLD, 4: cfg.H3})
    rebuild.move_to([0, 2.05, 0])
    low = rebuild.get_bottom()[1] - 0.12
    every = tag_under(rebuild[2], "add every clock", cfg.WHITE, edge=low)
    own = tag_under(rebuild[4], "each at its own speed", cfg.H3, edge=low)
    scene.play(FadeIn(rebuild, shift=UP * 0.1), run_time=0.8)
    scene.play(FadeIn(every), FadeIn(own), run_time=0.6)
    P = Plane([-4.6, -2.0, 0], 0.95)
    W = Graph([-2.6, -2.0, 0], x_unit=3.2, y_unit=P.unit, x_range=(0, 2.0), y_range=(-1.2, 1.2), x_label="", arrows=False)
    clock = ValueTracker(0.0)
    chain_ = ClockChain(P, C.clocks, clock.get_value, arm_width=0.06, tip_radius=0.045)
    trace = W.trace(C.wave, clock.get_value, cfg.SUM, 5)
    beam = live(VMobject(), lambda: dashed_path(P.p(chain_.tip()), W.p(clock.get_value(), float(C.wave(clock.get_value()))),
                                                cfg.MUTED, 2, 0.6, count=14))
    scene.add(chain_, trace, beam)
    scene.play(FadeIn(chain_), FadeIn(W.axes), run_time=0.5)
    mild = note("under mild conditions, the sum is the pattern").move_to([3.3, -3.45, 0])
    play_in(scene, t, 4, clock.animate(rate_func=linear).set_value(2.0), FadeIn(mild), run_time=7.0)

    # --- 4. mirror pairs: a real sound only moves up and down --------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    M = Plane([-3.3, -0.3, 0], 2.6)
    mt = ValueTracker(0.06)
    pair = ClockChain(M, pm.MIRROR, mt.get_value, colors=[cfg.H1, mu.mix(cfg.H1, cfg.WHITE, 0.45)], arm_width=0.09)
    guide = DashedLine(M.p(-1.15j), M.p(1.15j), stroke_color=cfg.MUTED, stroke_width=2.5)
    path = Trail(M, lambda ts: pm.MIRROR[0].at(ts) + pm.MIRROR[1].at(ts), mt.get_value, cfg.SUM, start=0.06, width=6)
    turns = VGroup(turn_arrow(M.p(0), 0.55 * M.unit + 0.35, 0.3, 1.1, cfg.H1, 5, 0.22),
                   turn_arrow(M.p(0), 0.55 * M.unit + 0.35, PI - 0.3, -1.1, mu.mix(cfg.H1, cfg.WHITE, 0.45), 5, 0.22))
    scene.add(guide, path, pair)
    scene.play(FadeIn(pair), FadeIn(guide), FadeIn(turns), run_time=0.7)
    words = VGroup(txt("a mirror pair", cfg.FONT["section"], cfg.H1),
                   txt("opposite turns", cfg.FONT["body"], cfg.WHITE),
                   txt("sideways parts cancel", cfg.FONT["body"], cfg.MUTED),
                   txt("→ only up and down: a sine", cfg.FONT["body"], cfg.SUM)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    words.move_to([3.4, 0.0, 0])
    scene.play(FadeIn(words[0]), FadeIn(words[1]), mt.animate(rate_func=linear).set_value(0.6), run_time=2.6)
    scene.play(FadeOut(turns), FadeIn(words[2]), mt.animate(rate_func=linear).set_value(1.2), run_time=3.2)
    play_in(scene, t, 5, FadeIn(words[3]), mt.animate(rate_func=linear).set_value(2.0), run_time=4.0)

    # --- 5. the textbook form ----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    textbook = eq(r"f(t) = a_0 + \sum_{n\ge 1}\big(a_n\cos n\omega_0 t + b_n\sin n\omega_0 t\big)", cfg.FONT["title"])
    textbook.move_to([0, 1.9, 0])
    bn = eq([r"b_n", r"=", r"\frac{2}{T}", r"\int_0^T", r"f(t)\,\sin(n\omega_0 t)", r"\,dt"], cfg.FONT["title"])
    paint(bn, {0: cfg.GOLD, 2: cfg.GOLD, 3: cfg.AVERAGE, 4: cfg.H3, 5: cfg.AVERAGE})
    bn.move_to([0, -0.55, 0])
    steps = VGroup(txt("multiply by the matching sine", cfg.FONT["small"], cfg.H3), txt("·", cfg.FONT["small"], cfg.MUTED),
                   txt("average", cfg.FONT["small"], cfg.AVERAGE), txt("·", cfg.FONT["small"], cfg.MUTED),
                   txt("double", cfg.FONT["small"], cfg.GOLD)).arrange(RIGHT, buff=0.25).move_to([0, -2.1, 0])
    scene.play(FadeIn(textbook, shift=UP * 0.1), run_time=0.8)
    scene.wait(2.0)
    scene.play(FadeIn(bn, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 6, LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.3), run_time=1.6)

    # --- 6. feed in the mystery sound ---------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    small = Graph([-6.4, 0.2, 0], x_unit=2.4, y_unit=1.0, x_range=(0, 1.0), y_range=(-1.2, 1.2), x_label="", arrows=False)
    tiny = small.curve(C.wave, 0, 1.0, cfg.SUM, 5)
    feed = Arrow([-3.6, 0.2, 0], [-2.4, 0.2, 0], buff=0, stroke_width=8, color=cfg.MUTED)
    machine = eq_chip(r"b_n", cfg.GOLD, cfg.FONT["body"]).next_to(feed, UP, buff=0.25)
    scene.play(FadeIn(small.axes), Create(tiny), run_time=0.9)
    scene.play(GrowArrow(feed), FadeIn(machine), run_time=0.6)
    bars = VGroup()
    values = VGroup()
    names = VGroup()
    base_y = -1.7
    for k, m in enumerate(range(1, 6)):
        b = C.b(m)
        x = -1.4 + 1.55 * k
        h = 3.4 * abs(b)
        bar = Rectangle(width=0.85, height=max(h, 0.03), stroke_width=0, fill_color=cfg.harmonic_color(m),
                        fill_opacity=0.92 if h > 0.01 else 0.4).move_to([x, base_y + max(h, 0.03) / 2, 0])
        bars.add(bar)
        shown = size_tex(b)
        values.add((txt(shown, cfg.FONT["section"], cfg.harmonic_color(m)) if shown.isdigit()
                    else eq(shown, cfg.FONT["section"], cfg.harmonic_color(m))).next_to(bar, UP, buff=0.2))
        names.add(eq(rf"b_{m}", cfg.FONT["small"], cfg.MUTED).move_to([x, base_y - 0.45, 0]))
    floor = Line([-2.1, base_y, 0], [5.4, base_y, 0], stroke_color=cfg.MUTED, stroke_width=3)
    scene.play(FadeIn(floor), FadeIn(names), run_time=0.4)
    for bar, value in zip(bars, values):
        scene.play(GrowFromEdge(bar, DOWN), FadeIn(value, shift=UP * 0.1), run_time=0.55)
        scene.wait(0.35)
    hid = VGroup(check_mark(0.34), txt("exactly the clocks we hid", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.3)
    hid.move_to([2.5, 2.8, 0])
    play_in(scene, t, 7, FadeIn(hid, shift=UP * 0.1), run_time=0.6)

    # --- 7. a related idea: the radio ---------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    radio = radio_icon([0.2, -0.4, 0])
    station_colors = (cfg.SKY, cfg.GOLD, cfg.SALMON)
    feeds = VGroup()
    for k, (speed, color) in enumerate(zip(pm.RADIO_STATIONS, station_colors)):
        gg = Graph([-6.4, 1.3 - 1.25 * k, 0], x_unit=4.2, y_unit=0.3, x_range=(0, 1), y_range=(-1, 1), x_label="", arrows=False)
        feeds.add(gg.curve(lambda s, n=speed: np.sin(TAU * n * s), 0, 1, color, 4))
    out = Graph([2.2, -0.4, 0], x_unit=3.8, y_unit=0.45, x_range=(0, 1), y_range=(-1, 1), x_label="", arrows=False) \
        .curve(lambda s: np.sin(TAU * pm.RADIO_TUNED * s), 0, 1, cfg.GOLD, 5)
    related = chip("a related idea", cfg.MUTED, cfg.FONT["small"]).move_to([0, 2.75, 0])
    scene.play(FadeIn(related), FadeIn(radio), LaggedStart(*[Create(f) for f in feeds], lag_ratio=0.2), run_time=1.8)
    tuned = pm.RADIO_STATIONS.index(pm.RADIO_TUNED)
    scene.play(Create(out), *[f.animate.set_stroke(opacity=0.15)
                              for k, f in enumerate(feeds) if k != tuned], run_time=1.8)
    words = VGroup(txt("locks onto one station", cfg.FONT["body"], cfg.GOLD),
                   txt("the others average away", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.2).move_to([3.9, -2.3, 0])
    scene.play(FadeIn(words, shift=UP * 0.1), FadeIn(note("illustrative").move_to([5.6, 2.75, 0])), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(words[0], color=cfg.GOLD, scale_factor=1.06)])
