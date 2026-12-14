"""Scene 12 — The secret inside your calculator. A calculator body on the
left, its display reading "sin(0.5) = ?", and a chip naming the arithmetic tools used in this demonstration. On the right the four nonzero terms of the
sine series at x = 0.5 arrive one by one (rose 3!, 5!, 7!). Then the
display runs the partial sums ``CALC.shown(k)`` to seven decimals; digits
that already match sin 0.5 (``CALC.locked(k)``: 0, 3, 5, then all 7) turn
green, the term being added glows, and the true value waits underneath in
muted grey. A boxed result: seven correct decimals, error about five
billionths (``CALC.error``). A chip: this is an illustrative calculation,
hard function → plus and times. Finally a timeline: Madhava of
Sangamagrama, Kerala, around 1400, and Brook Taylor, 1715, about three
centuries apart (``HISTORY``).
"""

from manim_scenes.lesson_flow import *

K, H = pm.CALC, pm.HISTORY
BODY_AT = np.array([-3.7, -0.35, 0.0])
MONO = "DejaVu Sans Mono"
KEYS = ["7", "8", "9", "÷", "4", "5", "6", "×", "1", "2", "3", "−", "0", ".", "=", "+"]


class Scene12Calculator(Scene):
    def construct(self) -> None:
        play_scene(self)


def calculator() -> VGroup:
    """A calculator, built at the origin: body, display window and a decorative keypad."""
    body = RoundedRectangle(width=4.5, height=6.0, corner_radius=0.35, stroke_color=cfg.MUTED, stroke_width=3,
                            fill_color="#14273A", fill_opacity=1)
    screen = RoundedRectangle(width=3.9, height=1.75, corner_radius=0.16, stroke_color=cfg.APPROX, stroke_width=2,
                              stroke_opacity=0.6, fill_color="#0B1A16", fill_opacity=1).move_to(UP * 1.85)
    keys = VGroup()
    for k, face in enumerate(KEYS):
        cap = RoundedRectangle(width=0.78, height=0.62, corner_radius=0.1, stroke_width=0,
                               fill_color="#22384F" if k % 4 < 3 else "#2E4A63", fill_opacity=1)
        keys.add(VGroup(cap, Text(face, font=MONO, font_size=30, color=cfg.MUTED).move_to(cap)))
    keys.arrange_in_grid(rows=4, cols=4, buff=(0.16, 0.16)).move_to(DOWN * 1.05)
    group = VGroup(body, screen, decorative(keys))
    group.screen = screen
    return group


def display(value: str, locked: int) -> Text:
    """The digits, matching decimals green, the rest white (no spaces, so glyph i is character i)."""
    digits = Text(value, font=MONO, font_size=50, color=cfg.TRUE)
    point = value.index(".")
    for i in range(point + 1, point + 1 + locked):
        digits[i].set_color(cfg.APPROX)
    if locked:
        digits[:point + 1].set_color(cfg.APPROX)
    return digits


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "The secret inside your calculator")

    # --- 0. ordinary arithmetic as our demonstration tools ----------------------------------------------------------------------------------
    calc = calculator().move_to(BODY_AT)
    screen_at = calc.screen.get_center()
    ask = eq(rf"\sin({fx(K.x, 1)})", cfg.FONT["body"], cfg.MUTED).move_to(screen_at + UP * 0.48)
    shown = Text("?", font=MONO, font_size=50, color=cfg.TRUE).move_to(screen_at + DOWN * 0.3)
    scene.play(FadeIn(calc, shift=UP * 0.2), run_time=1.0)
    scene.play(FadeIn(ask), FadeIn(shown), run_time=0.6)
    only = chip("our tools:  +  −  ×  ÷", cfg.LAYER[1], cfg.FONT["body"]).move_to([3.5, 0.6, 0])
    play_in(scene, t, 1, FadeIn(only, shift=UP * 0.1), run_time=0.8)

    # --- 1. the series, term by term ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    x = fx(K.x, 1)
    terms_tex = [x] + [rf"{'-' if k % 2 else '+'}\,\frac{{{x}^{{{2 * k + 1}}}}}{{{2 * k + 1}!}}" for k in range(1, K.terms)]
    rows = VGroup(*[eq(tex, cfg.FONT["body"], cfg.TRUE) for tex in terms_tex])
    for row in rows[1:]:
        row[0][-2:].set_color(cfg.FACT)
    rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.4, 0.75, 0])
    scene.play(FadeOut(only), run_time=0.5)
    for row in rows:
        scene.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.7)
        scene.wait(1.6)
    true_line = VGroup(txt("true", cfg.FONT["small"], cfg.MUTED),
                       Text(K.shown(), font=MONO, font_size=40, color=cfg.MUTED)).arrange(RIGHT, buff=0.3)
    true_line.move_to([3.4, -3.05, 0])
    play_in(scene, t, 2, FadeIn(true_line), run_time=0.7)

    # --- 2. watch the digits lock in -------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    for k in range(1, K.terms + 1):
        new = display(K.shown(k), K.locked(k)).move_to(screen_at + DOWN * 0.3)
        glow = SurroundingRectangle(rows[k - 1], color=cfg.APPROX, buff=0.12, corner_radius=0.1, stroke_width=3)
        scene.play(fade_through(shown, new), Create(glow), rows[k - 1].animate.set_color(cfg.APPROX), run_time=0.75)
        scene.wait(0.38)
        scene.play(FadeOut(glow), run_time=0.25)
        shown = new
    play_in(scene, t, 3, Indicate(shown, color=cfg.APPROX, scale_factor=1.08), run_time=0.8)

    # --- 3. seven decimals, five billionths -------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    verdict = VGroup(txt(f"{K.shown_decimals} correct decimals", cfg.FONT["section"], cfg.APPROX),
                     eq(rf"\text{{error}} \approx {K.error:.9f}", cfg.FONT["body"], cfg.TRUE)).arrange(DOWN, buff=0.4)
    verdict = boxed(verdict).move_to([3.4, 0.4, 0])
    scene.play(FadeOut(rows), FadeOut(true_line), run_time=0.5)
    play_in(scene, t, 4, FadeIn(verdict, scale=1.04), run_time=1.0)

    # --- 4. the principle --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hard = eq(r"\sin,\ \cos,\ e^x,\ \ln", cfg.FONT["section"], cfg.TRUE)
    easy = txt("+  and  ×", cfg.FONT["section"], cfg.APPROX)
    arrow = Arrow(LEFT, RIGHT, color=cfg.LAYER[1], stroke_width=6, buff=0).scale(0.7)
    principle = VGroup(hard, arrow, easy).arrange(DOWN, buff=0.35).move_to([3.4, 0.7, 0])
    tuned = chip("illustrative calculation", cfg.MUTED, cfg.FONT["body"]).move_to([3.4, -2.0, 0])
    scene.play(FadeOut(verdict), run_time=0.5)
    scene.play(FadeIn(hard), run_time=0.6)
    scene.play(GrowArrow(arrow), FadeIn(easy, shift=DOWN * 0.15), run_time=0.9)
    play_in(scene, t, 5, FadeIn(tuned, shift=UP * 0.1), run_time=0.8)

    # --- 5. older than Taylor -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    y0, span = -0.6, (H.madhava - 60, H.taylor + 60)
    to_x = lambda year: -6.0 + 12.0 * (year - span[0]) / (span[1] - span[0])
    line = Line([-6.4, y0, 0], [6.4, y0, 0], stroke_color=cfg.MUTED, stroke_width=4)
    scene.play(Create(line), run_time=0.9)
    people = []
    for year, who, place, colour, prefix in ((H.madhava, "Madhava", "Kerala", cfg.LAYER[1], "c. "),
                                              (H.taylor, "Brook Taylor", "England", cfg.CYAN, "")):
        at = np.array([to_x(year), y0, 0])
        dot = glow_dot(at, colour, 0.14)
        tag = VGroup(txt(who, cfg.FONT["section"], colour), txt(place, cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15)
        tag.next_to(at, UP, buff=0.5)
        year_tag = txt(f"{prefix}{year}", cfg.FONT["body"], colour).next_to(at, DOWN, buff=0.4)
        scene.play(FadeIn(dot, scale=1.5), FadeIn(tag, shift=DOWN * 0.1), FadeIn(year_tag), run_time=0.9)
        scene.wait(1.4)
        people.append(at)
    bridge = ArcBetweenPoints(people[0] + DOWN * 1.3, people[1] + DOWN * 1.3, angle=PI / 5, stroke_color=cfg.FACT,
                              stroke_width=4)
    gap = txt(f"about {H.centuries} centuries", cfg.FONT["body"], cfg.FACT).next_to(bridge, DOWN, buff=0.3)
    scene.play(Create(bridge), FadeIn(gap, shift=UP * 0.1), run_time=1.2)
    finish(scene, t, fill=lambda s: [Indicate(gap, color=cfg.FACT, scale_factor=1.05)])
