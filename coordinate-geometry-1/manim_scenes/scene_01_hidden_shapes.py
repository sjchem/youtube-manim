"""Scene 01 — Every equation hides a shape. Darkness, and one glowing equation:
y = x. It shrinks to a corner while a faint grid opens and 670 points scatter
over the page (``Cloud``). A pale scanning line crosses the page and asks every
point one question, "height = distance across?". Points that fail go dark as it
passes; the few that pass light up blue and join into a straight line. The
equation turns into x² + y² = 9 and the same bright points run to a circle,
which closes in gold. The number grows, 9 → 16, and the circle swells and comes
back; then x becomes (x − 3) and the circle slides three to the right. The line
and the circle stand together under the question "How does an equation know
which shape to draw?". Title card over the dimmed pair.
"""

from manim_scenes.lesson_flow import *

C = pm.HOOK
P = Plane([0, 0, 0], 1.0, (-8, 8), (-4, 4), names=False)
EQ_AT = np.array([-5.3, 3.25, 0])


class Scene01HiddenShapes(Scene):
    def construct(self) -> None:
        play_scene(self)


def rule_card(latex, color: str) -> VGroup:
    return on_panel(eq(latex, cfg.FONT["section"], cfg.WHITE), color, 0.3, 0.96).move_to(EQ_AT)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")

    # --- 0. an equation in the dark ---------------------------------------------------------------------------------
    hero = eq("y = x", 110, cfg.WHITE).move_to(ORIGIN)
    glow = decorative(hero.copy().set_fill(opacity=0).set_stroke(cfg.LINE, width=16, opacity=0.16))
    scene.play(FadeIn(VGroup(glow, hero), scale=0.9), run_time=1.4)
    look = txt("don't solve it: look at it", cfg.FONT["body"], cfg.MUTED).move_to([0, -1.7, 0])
    play_in(scene, t, 1, FadeIn(look, shift=UP * 0.1), run_time=0.8)

    # --- 1. a question for every point ------------------------------------------------------------------------------
    beat(scene, t, 1)
    card = rule_card("y = x", cfg.LINE)
    scene.play(FadeOut(look), FadeOut(glow), run_time=0.4)
    fail = P.many(C.fail_points())
    order = np.argsort(fail[:, 0])
    fail = fail[order]
    on_line = P.many(C.line_points())
    on_circle = P.many(C.circle_points())
    front, travel, shift_x, grow = Knob(-9.0), Knob(0.0), Knob(0.0), Knob(C.r)

    def cloud() -> VGroup:
        n = int(np.searchsorted(fail[:, 0], front()))
        asked = on_line[:, 0] < front()
        s = travel()
        # the bright points leave the line and reach the circle one after another
        lag = np.linspace(0, 0.35, len(on_line))
        a = np.clip((s - lag) / 0.65, 0, 1)
        a = (a * a * (3 - 2 * a))[:, None]
        target = on_circle * [grow() / C.r, grow() / C.r, 0] + [shift_x(), 0, 0]
        now = on_line * (1 - a) + target * a
        color = mu.mix(cfg.LINE, cfg.CIRC, float(np.clip(s, 0, 1)))
        return VGroup(dots(fail[:n], cfg.MUTED, 0.035, 0.16), dots(fail[n:], cfg.WHITE, 0.042, 0.8),
                      dots(now[~asked], cfg.WHITE, 0.042, 0.8), glowing_dots(now[asked], color, 0.062))

    points = ghost(scene, cloud)
    scene.add(card.back)
    scene.bring_to_front(hero)
    scene.play(ReplacementTransform(hero, card.body), FadeIn(card.back), FadeIn(P.grid), points.fade_to(1.0), run_time=1.6)
    scene.bring_to_front(card.back, card.body)
    ask = chip("height = distance across?", cfg.WHITE, cfg.FONT["body"]).move_to([2.9, -3.3, 0])
    play_in(scene, t, 2, FadeIn(ask, shift=UP * 0.1), run_time=0.7)

    # --- 2. the scan ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    bar = LiveDraw(lambda: VGroup(Line([front(), -4.3, 0], [front(), 4.3, 0], stroke_color=cfg.WHITE, stroke_width=22, stroke_opacity=0.10),
                                  Line([front(), -4.3, 0], [front(), 4.3, 0], stroke_color=cfg.WHITE, stroke_width=4, stroke_opacity=0.8)))
    bar.alpha = 0.0
    front.value = -7.0
    scene.add(bar)
    scene.play(bar.fade_to(1.0), run_time=0.3)
    scene.play(front.to(bar, 7.2), run_time=3.6, rate_func=linear)
    scene.play(bar.fade_to(0.0), run_time=0.3)
    stop(bar)
    scene.remove(bar)
    straight = P.line(C.line, cfg.LINE, 7)
    play_in(scene, t, 3, Create(straight), FadeOut(ask), run_time=1.3)

    # --- 3. a new question, a circle --------------------------------------------------------------------------------
    beat(scene, t, 3)
    nine = rd.number_tex(C.r ** 2)
    left = eq(["x^2 + y^2", "="], cfg.FONT["section"], cfg.WHITE).move_to(EQ_AT + LEFT * 0.35)
    number = DecimalNumber(C.r ** 2, num_decimal_places=0, font_size=cfg.FONT["section"] * MATH_SCALE, color=cfg.CIRC)
    number.next_to(left, RIGHT, buff=0.2, aligned_edge=DOWN)
    new = VGroup(panel(4.7, 1.15, cfg.CIRC, 0.96).move_to(EQ_AT), left)
    scene.play(FadeOut(card.back), FadeOut(card.body), run_time=0.4)
    scene.play(FadeIn(new), FadeIn(number), FadeOut(straight), run_time=0.8)
    scene.play(travel.to(points, 1.0), run_time=3.6, rate_func=linear)
    ring = ghost(scene, lambda: P.circle(pm.Circle(shift_x() / P.unit, 0, grow()), cfg.CIRC, 6))
    play_in(scene, t, 4, ring.fade_to(1.0), run_time=0.9)

    # --- 4. change a number: grow, move -----------------------------------------------------------------------------
    beat(scene, t, 4)
    number.add_updater(lambda m: m.set_value(round(grow() ** 2)).next_to(left, RIGHT, buff=0.2, aligned_edge=DOWN))
    scene.play(Indicate(number, color=cfg.WHITE), run_time=0.6)
    scene.play(grow.to(ring, C.grown), run_time=1.6)
    scene.play(grow.to(ring, C.r), run_time=1.2)
    number.clear_updaters()
    slid = rule_card([rf"(x - {rd.number_tex(C.moved[0])})^2", "+ y^2 =", nine], cfg.CIRC)
    paint(slid.body, {0: cfg.XC, 2: cfg.CIRC})
    slid.shift(RIGHT * 0.35)
    scene.play(FadeOut(new), FadeOut(number), run_time=0.3)
    scene.play(FadeIn(slid), run_time=0.4)
    play_in(scene, t, 5, shift_x.to(ring, C.moved[0] * P.unit), run_time=2.0)

    # --- 5. the question ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(slid), shift_x.to(ring, 0.0), points.fade_to(0.35), run_time=1.0)
    straight = P.line(C.line, cfg.LINE, 7)
    scene.play(Create(straight), run_time=0.6)
    question = VGroup(txt("How does an equation know", cfg.FONT["title"], cfg.WHITE),
                      txt("which shape to draw?", cfg.FONT["title"], cfg.GOLD)).arrange(DOWN, buff=0.2)
    asked = on_panel(question, cfg.GOLD, 0.45, 0.95)
    play_in(scene, t, 6, FadeIn(asked, shift=UP * 0.15), run_time=0.9)

    # --- 6. title ----------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(asked), points.fade_to(0.0), ring.fade_to(0.3), straight.animate.set_stroke(opacity=0.25), run_time=0.6)
    title = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.35, 0])
    series = txt(f"{cfg.CHANNEL} · {cfg.PROJECT_PART}", cfg.FONT["small"], cfg.MUTED).next_to(title, DOWN, buff=0.45)
    scene.play(FadeIn(title, scale=1.04), run_time=1.2)
    scene.play(FadeIn(series, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [grow.to(ring, C.r + 0.5, rate_func=there_and_back)])
