"""Scene 16 — The hidden connection.

The question again, "Where does voltage come from?", over a shaded copper strip
with "not from a metal alone". Then four recap cards arrive one at a time
in a 2 × 2 grid: the double layer (a row of − charges in the metal facing a row of
+ ions), the hydrogen scale (E° = 0.00 V for H⁺/H₂), energy (ΔG = −nFE) and
the Nernst equation (E = E° − (RT/nF) ln Q, "concentration → voltage"). The
cards leave for the Part 3 teaser: a box of water with ions jiggling and slowly
drifting (``DriftPanel`` over ``pm.ION_DRIFT``: cations right, anions left, along a
field arrow) — "voltage pushes · ions carry the charge". Three Part 3 questions
on the right, one at a time. Last: "Next · Part 3 · How Does Electricity Move
Through Water?" and the subscribe card.
"""

from manim_scenes.lesson_flow import *


class Scene16Connection(Scene):
    def construct(self) -> None:
        play_scene(self)


def card(title: str, color: str, body: Mobject) -> VGroup:
    frame = RoundedRectangle(width=6.2, height=2.5, corner_radius=0.2, stroke_color=color, stroke_width=3,
                             fill_color=cfg.PANEL, fill_opacity=0.9)
    head = txt(title, cfg.FONT["small"], color).move_to(frame.get_top() + DOWN * 0.42)
    body.move_to(frame.get_center() + DOWN * 0.3)
    if body.width > 5.6:
        body.scale_to_fit_width(5.6)
    return VGroup(frame, head, body)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "The hidden connection")
    D = pm.ION_DRIFT

    # --- 0. where does voltage come from? not from a metal alone ------------------------------------------------------------
    q = txt("Where does voltage come from?", cfg.FONT["section"], cfg.GOLD).move_to([0, 2.2, 0])
    coupon = Stage(at=[-.2, -.55, 0], yaw=.36, pitch=.24, distance=16)
    coupon.add_body(Block(ORIGIN, (.84, 2.7, .23), cfg.COPPER, edge="#EFBA82"))
    strip = coupon.world
    alone = txt("a metal alone", cfg.FONT["body"], cfg.COPPER).next_to(strip, RIGHT, buff=0.6)
    scene.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.8)
    scene.play(FadeIn(strip), FadeIn(alone), run_time=0.7)
    scene.wait(0.6)
    play_in(scene, t, 1, Create(strike(alone)), run_time=0.6)

    # --- 1. recap: double layer, hydrogen scale, ΔG = −nFE ----------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    minus = VGroup(*[eq("-", cfg.FONT["body"], cfg.MINUS) for _ in range(5)]).arrange(RIGHT, buff=0.35)
    plus = VGroup(*[eq("+", cfg.FONT["body"], cfg.PLUS) for _ in range(5)]).arrange(RIGHT, buff=0.28)
    layer = VGroup(minus, plus).arrange(DOWN, buff=0.2)
    cards = [card("the double layer", cfg.CYAN, layer),
             card("the hydrogen scale", cfg.VOLTAGE,
                  eq(rf"E^\circ(\mathrm{{H^+/H_2}}) = {rd.fixed(pm.E_STD['H'], 2)}\ \mathrm{{V}}", cfg.FONT["body"], cfg.VOLTAGE)),
             card("energy", cfg.GIBBS, eq(r"\Delta G = -nFE", cfg.FONT["section"], cfg.GIBBS)),
             card("concentration → voltage", cfg.GOLD,
                  eq(r"E = E^\circ - \frac{RT}{nF}\ln Q", cfg.FONT["body"], cfg.WHITE))]
    grid = VGroup(*cards).arrange_in_grid(2, 2, buff=(0.5, 0.45)).move_to([0, -0.15, 0])
    for c in cards[:3]:
        scene.play(FadeIn(c, shift=UP * 0.12), run_time=0.7)
        scene.wait(2.6)
    play_in(scene, t, 2, Indicate(cards[2][2], color=cfg.GIBBS), run_time=0.8)

    # --- 2. the Nernst equation: concentration alone can make electricity ----------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeIn(cards[3], shift=UP * 0.12), run_time=0.7)
    play_in(scene, t, 3, Indicate(cards[3][2], color=cfg.GOLD, scale_factor=1.06), run_time=1.0)

    # --- 3. voltage alone ≠ current: ions must carry the charge -----------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    clock = ValueTracker(0.0)
    box = DriftPanel(D, clock.get_value, at=[-3.5, -0.3, 0], scale=1.2, pos_color=cfg.CATION, neg_color=cfg.ANION)
    field = Arrow(box.frame.get_corner(UL) + UP * 0.45, box.frame.get_corner(UR) + UP * 0.45, buff=0,
                  color=cfg.VOLTAGE, stroke_width=6, max_tip_length_to_length_ratio=0.06)
    f_tag = txt("push from the voltage", cfg.FONT["small"], cfg.VOLTAGE).next_to(field, UP, buff=0.18)
    keys = VGroup(VGroup(Dot(radius=0.11, color=cfg.CATION), txt("+ ions", cfg.FONT["small"], cfg.CATION)).arrange(RIGHT, buff=0.2),
                  VGroup(Dot(radius=0.11, color=cfg.ANION), txt("− ions", cfg.FONT["small"], cfg.ANION)).arrange(RIGHT, buff=0.2))
    keys.arrange(RIGHT, buff=0.7).next_to(box.frame, DOWN, buff=0.3)
    scene.play(FadeIn(box), run_time=0.7)
    scene.play(clock.animate.set_value(2.5), GrowArrow(field), FadeIn(f_tag), FadeIn(keys), run_time=2.5, rate_func=linear)
    carry = lines("ions carry", "the charge", color=cfg.WHITE, size=cfg.FONT["body"]).move_to([4.0, -0.3, 0])
    scene.play(clock.animate.set_value(4.0), FadeIn(carry), run_time=1.5, rate_func=linear)
    play_in(scene, t, 4, clock.animate(rate_func=linear).set_value(4.0 + time_left(scene, t, 4)), run_time=time_left(scene, t, 4))

    # --- 4. three questions for Part 3 ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(carry), clock.animate(rate_func=linear).increment_value(0.5), run_time=0.5)
    qs = VGroup(lines("Why does a pinch of salt", "make water conduct?", color=cfg.WHITE, size=cfg.FONT["small"]),
                lines("Why does dilution help each ion", "but hurt the whole?", color=cfg.WHITE, size=cfg.FONT["small"]),
                lines("What decides how easily", "ions move?", color=cfg.WHITE, size=cfg.FONT["small"]))
    qs.arrange(DOWN, buff=0.5).move_to([3.7, -0.6, 0])
    asks = txt("Part 3 asks", cfg.FONT["body"], cfg.GOLD).next_to(qs, UP, buff=0.5)
    scene.play(FadeIn(asks), run_time=0.4)
    for m in qs:
        scene.play(FadeIn(m, shift=LEFT * 0.1), clock.animate(rate_func=linear).increment_value(0.8), run_time=0.8)
        scene.play(clock.animate(rate_func=linear).increment_value(3.2), run_time=3.2)
    play_in(scene, t, 5, clock.animate(rate_func=linear).increment_value(time_left(scene, t, 5)),
            run_time=time_left(scene, t, 5))

    # --- 5. next: Part 3; subscribe ----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    box.clear_updaters()
    clear(scene, run_time=0.5)
    nxt = VGroup(txt("Next", cfg.FONT["small"], cfg.MUTED), txt(cfg.NEXT_EPISODE, cfg.FONT["body"], cfg.CYAN)).arrange(DOWN, buff=0.2)
    fit_width(nxt[1], 13.4)
    nxt.move_to([0, 2.3, 0])
    scene.play(FadeIn(nxt, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.6)
    end = subscribe_card().scale(0.8).move_to([0, -0.9, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -3.4, 0])
    scene.play(FadeIn(end, scale=1.04), FadeIn(brand), run_time=1.0)
    finish(scene, t, fill=lambda left: [end.subscribe.animate(rate_func=there_and_back).scale(1.05)])
