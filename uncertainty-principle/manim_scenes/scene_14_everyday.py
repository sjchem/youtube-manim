"""Scene 14 — Why we never notice it. A cricket ball rolls down a strip of
pitch, tracked by a trail of dots ("tracked perfectly well"). ħ's size, as
the screen sees it: a long row of zeros slides in until 1055 appears at its
end, then the compact form "ħ ≈ 1.055 × 10⁻³⁴ J s" (``HBAR``, CODATA 2018).
The rule for speeds: p = mv, so the smallest velocity spread is
Δv = ħ / 2mΔx (boxed, kept small in the corner from then on).
The worked ball (``EVERYDAY``): 160 g pinned to 1 μm → Δv ≈ 3 × 10⁻²⁸ m/s,
boxed; a dot inching across one atom, the year counter climbing to "≈ 10
billion years". The electron: a luminous 3D position distribution at Δx = 0.1 nm.
The minimum velocity spread is 580,000 m/s, boxed;
two speed bars: Parker Solar Probe (191,700 m/s, the fastest machine) and the
electron, "≈ × 3"; "at atomic scales, the spread matters". The
challenge: a proton with 1836 times the mass and the same position spread: "Δv = ?" with a
5-second countdown and the hint "same Δx, 1836 × the mass". The answer:
≈ 315 m/s, boxed; the proton's bar is a sliver beside the electron's;
"same position spread, smaller velocity bound" and "same law for everything".
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Curve, Face, Segment, Stage

E = pm.EVERYDAY
BALL_G = round(E.ball_mass * 1000)
DX_UM = round(E.ball_dx * 1e6)
DV_E = int(rd.round_to(E.electron_dv, 1e4))
YEARS_B = int(rd.round_to(E.drift_years, 1e9) / 1e9)
RATIO = int(round(E.parker_ratio))
MASS_X = int(round(E.mass_ratio))
DV_P = int(round(E.proton_dv))
DV_RULE = r"\Delta v \ge \frac{\hbar}{2m\,\Delta x}"


def hbar_row() -> tuple[str, str]:
    """ħ written out in full: '0.000…0001055' and its significant digits (from the model)."""
    m, e = rd.mantissa_exponent(pm.HBAR, 3)
    digits = rd.fixed(m, 3).replace(".", "")
    return "0." + "0" * (-e - 1) + digits, digits


class Scene14Everyday(Scene):
    def construct(self) -> None:
        play_scene(self)


def position_spread() -> Stage:
    """The same scaled position distribution for both particles."""
    stage = Stage(at=[-3.65, -0.15, 0], yaw=-0.26, pitch=0.32, distance=24)
    xs = np.linspace(-2.2, 2.2, 220)
    curve = np.column_stack([xs, 1.65 * pm.Packet(sigma=0.66).density(xs) - 0.7, np.zeros_like(xs)])
    area = np.vstack([[-2.2, -0.7, 0], curve, [2.2, -0.7, 0]])
    stage.add_body(
        Face([[-2.3, -0.7, -1.05], [2.3, -0.7, -1.05], [2.3, -0.7, 1.05], [-2.3, -0.7, 1.05]],
             cfg.X_COLOR, opacity=0.11, edge_opacity=0.42),
        Segment([-2.3, -0.7, 0], [2.3, -0.7, 0], cfg.X_COLOR, 2.2, 0.64),
        Curve(area, cfg.PROB, width=0, glow=False, fill=cfg.PROB, fill_opacity=0.28),
        Curve(curve, cfg.PROB, width=4.2, bias=0.03),
    )
    return stage


def speed_bar(y: float, value: float, top: float, color: str, name: str, number: str) -> VGroup:
    length = 8.0 * value / top
    bar = Rectangle(width=max(length, 0.04), height=0.55, stroke_width=0, fill_color=color, fill_opacity=0.9)
    bar.move_to([-5.8 + max(length, 0.04) / 2, y, 0])
    label = txt(name, cfg.FONT["small"], cfg.WHITE).next_to(bar, UP, buff=0.12).align_to(bar, LEFT)
    value_tag = txt(number, cfg.FONT["small"], color).next_to(bar, RIGHT, buff=0.25)
    group = VGroup(bar, label, value_tag)
    group.bar = bar
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Why we never notice it")

    # --- 0. a cricket ball, tracked perfectly -------------------------------------------------------------------------------------
    pitch = Rectangle(width=12.0, height=1.3, stroke_width=0, fill_color="#C8B27A", fill_opacity=0.28).move_to([0, -1.2, 0])
    crease = VGroup(*[Line([x, -1.85, 0], [x, -0.55, 0], stroke_color=cfg.WHITE, stroke_width=3, stroke_opacity=0.6)
                      for x in (-5.2, 5.2)])
    ball = cricket_ball([-5.6, -1.2, 0], 0.4)
    scene.play(FadeIn(pitch), FadeIn(crease), FadeIn(ball), run_time=0.6)
    trail = VGroup()
    track = TracedPath(ball.get_center, stroke_color=cfg.X_COLOR, stroke_width=4, dissipating_time=None)
    scene.add(track)
    ball.add_updater(lambda m, dt: m.rotate(-dt * 7.0))
    scene.play(ball.animate.move_to([5.2, -1.2, 0]), run_time=2.6, rate_func=linear)
    ball.clear_updaters()
    for x in np.linspace(-5.2, 5.2, 11):
        trail.add(Dot([x, -1.2, 0], radius=0.07, color=cfg.X_COLOR))
    tracked = txt("tracked perfectly well", cfg.FONT["body"], cfg.X_COLOR).move_to([0, 0.3, 0])
    play_in(scene, t, 1, FadeIn(trail), FadeIn(tracked), run_time=0.6)

    # --- 1. ħ is incredibly small -----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    track.clear_updaters()
    clear(scene, run_time=0.5)
    zeros, digits = hbar_row()
    row = txt(zeros, cfg.FONT["small"], cfg.WHITE)
    row[-len(digits):].set_color(cfg.GOLD)
    row.move_to([0, 1.2, 0])
    scene.play(FadeIn(row, shift=LEFT * 2.5), run_time=1.6)
    unit_row = txt("joule seconds", cfg.FONT["small"], cfg.MUTED).next_to(row, DOWN, buff=0.3)
    scene.play(FadeIn(unit_row), run_time=0.4)
    scene.wait(0.8)
    hbar = eq(r"\hbar \approx " + rd.sci_tex(pm.HBAR, 3) + r"\ \mathrm{J\,s}", cfg.FONT["title"], cfg.GOLD)
    hbar.move_to([0, -0.9, 0])
    scene.play(FadeIn(hbar, shift=UP * 0.15), run_time=0.8)
    tiny = txt("incredibly small", cfg.FONT["body"], cfg.MUTED).move_to([0, -2.4, 0])
    play_in(scene, t, 2, FadeIn(tiny), run_time=0.5)

    # --- 2. p = mv → the smallest velocity spread -------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    pmv = paint(eq([r"p", "=", r"m", r"v"], cfg.FONT["title"], cfg.WHITE), {0: cfg.P_COLOR, 3: cfg.P_COLOR})
    pmv.move_to([0, 1.5, 0])
    scene.play(FadeIn(pmv, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.4)
    rule = boxed(eq(DV_RULE, cfg.FONT["title"], cfg.WHITE), cfg.RESULT).move_to([0, -0.6, 0])
    scene.play(FadeIn(rule.body, shift=UP * 0.15), Create(rule.frame), run_time=1.0)
    small_rule = eq(DV_RULE, cfg.FONT["label"], cfg.WHITE).move_to([-5.0, 2.85, 0])
    play_in(scene, t, 3, FadeOut(pmv), ReplacementTransform(rule.body, small_rule), FadeOut(rule.frame), run_time=0.9)

    # --- 3. the cricket ball, pinned to a micrometre -----------------------------------------------------------------------------------
    beat(scene, t, 3)
    ball = cricket_ball([-3.6, 0.3, 0], 1.0)
    pin = bracket([-4.6, -1.0, 0], [-2.6, -1.0, 0], cfg.X_COLOR)
    givens = VGroup(eq(rf"m = {BALL_G}\ \mathrm{{g}}", cfg.FONT["section"], cfg.WHITE),
                    eq(rf"\Delta x = {DX_UM}\ \mu\mathrm{{m}}", cfg.FONT["section"], cfg.X_COLOR))
    givens.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([2.6, 1.1, 0])
    scene.play(FadeIn(ball, scale=0.8), run_time=0.6)
    scene.play(FadeIn(givens[0]), run_time=0.5)
    scene.wait(0.8)
    scene.play(FadeIn(pin), FadeIn(givens[1]), run_time=0.6)
    drawn = note("not to scale").next_to(pin, DOWN, buff=0.2)
    scene.play(FadeIn(drawn), run_time=0.3)
    scene.wait(1.8)
    ans = boxed(eq(r"\Delta v_{\min} \approx " + rd.sci_tex(E.ball_dv, 0) + r"\ \mathrm{m/s}", cfg.FONT["section"], cfg.GOLD),
                cfg.RESULT).move_to([2.6, -1.2, 0])
    play_in(scene, t, 4, FadeIn(ans.body, shift=UP * 0.1), Create(ans.frame), run_time=0.9)

    # --- 4. ten billion years to cross one atom ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ball), FadeOut(pin), FadeOut(drawn), FadeOut(givens), run_time=0.4)
    scene.play(ans.animate.move_to([3.6, 2.85, 0]).scale(0.8), run_time=0.5)
    atom = VGroup(Circle(radius=1.5, stroke_color=cfg.SKY, stroke_width=3, stroke_opacity=0.6),
                  Circle(radius=0.95, stroke_color=cfg.SKY, stroke_width=2, stroke_opacity=0.35),
                  Dot(radius=0.12, color=cfg.SKY)).move_to([-2.6, -0.4, 0])
    one_atom = bracket(atom.get_left() + DOWN * 1.85, atom.get_right() + DOWN * 1.85, cfg.X_COLOR)
    one_tag = txt("one atom", cfg.FONT["small"], cfg.X_COLOR).next_to(one_atom, DOWN, buff=0.15)
    crawler = Dot(atom.get_left(), radius=0.1, color=cfg.GOLD)
    years = Knob(0.0)
    counter = VGroup(txt("years:", cfg.FONT["body"], cfg.MUTED),
                     DecimalNumber(0, num_decimal_places=1, font_size=60, color=cfg.GOLD),
                     txt("billion", cfg.FONT["body"], cfg.GOLD)).arrange(RIGHT, buff=0.25).move_to([3.4, -0.4, 0])

    def tick(m):
        m[1].set_value(years())
        m[1].next_to(m[0], RIGHT, buff=0.25)
        m[2].next_to(m[1], RIGHT, buff=0.25)
    counter.add_updater(tick)
    scene.play(FadeIn(atom), FadeIn(one_atom), FadeIn(one_tag), FadeIn(crawler), FadeIn(counter), run_time=0.6)
    scene.play(crawler.animate.move_to(atom.get_right()), years.to(counter, float(YEARS_B)), run_time=3.6,
               rate_func=linear)
    counter.clear_updaters()
    about = txt(f"≈ {YEARS_B} billion years", cfg.FONT["section"], cfg.GOLD).move_to([3.4, -1.7, 0])
    play_in(scene, t, 5, FadeIn(about, shift=UP * 0.1), run_time=0.6)

    # --- 5. an electron in an atom-sized box ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, small_rule, run_time=0.5)
    spread = position_spread()
    density = txt("position probability", cfg.FONT["small"], cfg.PROB).move_to([-3.65, 1.37, 0])
    size = eq(rf"\Delta x = {rd.fixed(E.electron_dx * 1e9, 1)}\ \mathrm{{nm}}", cfg.FONT["body"],
              cfg.X_COLOR).move_to([-3.65, -2.05, 0])
    show(scene, spread, 0.7, FadeIn(density), FadeIn(size))
    scene.play(*spread.turn(yaw=-0.43, pitch=0.45), run_time=3.0)
    res = boxed(eq(r"\Delta v_{\min} \approx " + rd.grouped(DV_E) + r"\ \mathrm{m/s}",
                   cfg.FONT["section"], cfg.GOLD), cfg.RESULT).move_to([3.05, -0.2, 0])
    scene.play(FadeIn(res.body, shift=UP * 0.1), Create(res.frame), run_time=1.0)
    play_in(scene, t, 6, *spread.turn(yaw=-0.34, pitch=0.40), run_time=3.0)

    # --- 6. faster than the fastest machine --------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, spread, 0.5, FadeOut(density), FadeOut(size), FadeOut(res))
    top = E.electron_dv
    probe = speed_bar(1.3, E.parker, top, cfg.STEEL, "Parker Solar Probe · record speed",
                      rd.grouped(int(round(E.parker))) + " m/s")
    elec = speed_bar(-0.7, E.electron_dv, top, cfg.SKY, "electron · minimum velocity spread", rd.grouped(DV_E) + " m/s")
    for g in (probe, elec):
        scene.play(GrowFromEdge(g.bar, LEFT), FadeIn(g[1]), run_time=0.8)
        scene.play(FadeIn(g[2]), run_time=0.3)
    times = eq(rf"\approx \times {RATIO}", cfg.FONT["title"], cfg.SKY).move_to([4.2, 2.6, 0])
    scene.play(FadeIn(times, scale=1.2), run_time=0.6)
    scene.wait(0.8)
    every = chip("at atomic scales, the spread matters", cfg.GOLD, cfg.FONT["body"]).move_to([0, -2.6, 0])
    play_in(scene, t, 7, FadeIn(every, shift=UP * 0.1), run_time=0.6)

    # --- 7. your turn: a proton -------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, small_rule, run_time=0.5)
    turn = result_label("Your turn", cfg.GOLD, cfg.FONT["section"]).move_to([0, 2.9, 0])
    proton_spread = position_spread()
    size2 = eq(r"\text{same } \Delta x", cfg.FONT["body"], cfg.X_COLOR).move_to([-3.65, -2.05, 0])
    heavy = eq(rf"\text{{proton: }} {MASS_X} \times \text{{ the mass}}", cfg.FONT["body"],
               cfg.SALMON).move_to([2.9, 1.2, 0])
    ask = eq(r"\Delta v_{\min} = \ ?", cfg.FONT["hero"], cfg.WHITE).move_to([2.9, -0.4, 0])
    show(scene, proton_spread, 0.8, FadeIn(turn), FadeIn(size2))
    scene.play(FadeIn(heavy), *proton_spread.turn(yaw=-0.37, pitch=0.39), run_time=0.7)
    scene.play(FadeIn(ask, scale=1.1), run_time=0.7)
    scene.wait(2.6)
    countdown(scene, [2.9, -2.4, 0], 5)
    play_in(scene, t, 8, FadeOut(turn), run_time=0.4)

    # --- 8. the answer: about 315 m/s ---------------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    answer = boxed(eq(r"\Delta v_{\min} \approx " + str(DV_P) + r"\ \mathrm{m/s}", cfg.FONT["title"], cfg.GOLD),
                   cfg.RESULT).move_to([2.9, -0.4, 0])
    scene.play(FadeOut(ask), run_time=0.3)
    scene.play(FadeIn(answer.body, scale=1.1), Create(answer.frame), run_time=0.9)
    scene.wait(0.8)
    why = eq(rf"m \times {MASS_X} \;\Rightarrow\; \Delta v_{{\min}} \div {MASS_X}", cfg.FONT["body"], cfg.SALMON)
    why.move_to([2.9, -1.9, 0])
    scene.play(FadeIn(why, shift=UP * 0.1), run_time=0.7)
    scene.wait(2.0)
    hide(scene, proton_spread, 0.5, FadeOut(size2), FadeOut(heavy), FadeOut(why))
    scene.play(answer.animate.scale(0.8).move_to([3.6, 2.85, 0]), run_time=0.6)
    elec2 = speed_bar(0.9, E.electron_dv, top, cfg.SKY, "electron · minimum spread", rd.grouped(DV_E) + " m/s")
    prot2 = speed_bar(-0.9, E.proton_dv, top, cfg.SALMON, "proton · minimum spread", str(DV_P) + " m/s")
    scene.play(GrowFromEdge(elec2.bar, LEFT), FadeIn(elec2[1:]), run_time=1.0)
    scene.play(GrowFromEdge(prot2.bar, LEFT), FadeIn(prot2[1:]), run_time=1.0)
    less = chip("same position spread, smaller velocity bound", cfg.SALMON, cfg.FONT["body"]).move_to([0, -2.45, 0])
    scene.play(FadeIn(less, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.5)
    law = txt("same law for everything · it matters most for the very small", cfg.FONT["small"], cfg.MUTED)
    law.move_to([0, -3.35, 0])
    scene.play(FadeIn(law), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(prot2.bar, color=cfg.SALMON, scale_factor=1.6)])
