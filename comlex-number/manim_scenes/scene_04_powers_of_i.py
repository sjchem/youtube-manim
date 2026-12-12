"""Scene 04 — The powers of i. On the left a ladder builds row by row:
i⁰ = 1, i¹ = i, i² = −1, i³ = i²·i = −i, i⁴ = (−i)·i = 1, each value painted
cyan if real and purple if imaginary, with a small "× i" between rows; the
last row glows green — back to 1. On the right the same four values sit on a
cycle wheel (1 right, i top, −1 left, −i bottom) joined by curved "× i"
arrows. The rule "iⁿ: divide n by 4, keep the remainder" replaces the
ladder. Worked: 35 = 4·8 + 3, so i³⁵ = i³ = −i (boxed; the −i node lights).
Challenge: "i²⁰²⁶ = ?" with a three-second countdown, then
2026 = 4·506 + 2 ⇒ i²⁰²⁶ = i² = −1 (boxed; the −1 node lights). Preview: the
wheel gains a real and an imaginary axis, and a gold arrow from 0 turns a
quarter at a time through 1, i, −1, −i and home, marked "why?". Values from ``complex_models.I_35`` and
``I_CHALLENGE``.
"""

from manim_scenes.complex_props import *

WHEEL_C = np.array([3.7, -0.35, 0.0])
WHEEL_R = 2.0
VALUES = [1, 1j, -1, -1j]


def node_point(k: int) -> np.ndarray:
    return WHEEL_C + WHEEL_R * np.array([np.cos(k * PI / 2), np.sin(k * PI / 2), 0.0])


def value_color(v: complex) -> str:
    return cfg.REAL if complex(v).imag == 0 else cfg.IMAG


class Scene04PowersOfI(Scene):
    def construct(self) -> None:
        play_scene(self)


def remainder_line(p: pm.PowerOfI) -> MathTex:
    return eq(rf"{p.n} = 4 \cdot {p.fours} + {p.remainder}", cfg.FONT["section"], cfg.WHITE)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "The powers of i")

    # --- 0. keep multiplying ------------------------------------------------------------------------------------------------
    nodes = VGroup(*[glow_dot(node_point(k), value_color(v), 0.13) for k, v in enumerate(VALUES)])
    labels = VGroup()
    for k, v in enumerate(VALUES):
        tag = eq(ctex(v), cfg.FONT["section"], value_color(v))
        # Diagonal offsets keep every label off both axes in the closing preview.
        offset = [RIGHT * 0.5 + UP * 0.42, UP * 0.5 + RIGHT * 0.42, LEFT * 0.55 + UP * 0.42, DOWN * 0.5 + RIGHT * 0.5][k]
        tag.move_to(node_point(k) + offset)
        labels.add(tag)
    hops = VGroup(*[turn_arrow(WHEEL_C, WHEEL_R, k * PI / 2 + 0.22, PI / 2 - 0.44, cfg.ZVEC, 5, tip=0.24)
                    for k in range(4)])
    hop_tags = VGroup(*[eq(r"\times i", cfg.FONT["tiny"], cfg.ZVEC).move_to(
        WHEEL_C + (WHEEL_R + 0.55) * np.array([np.cos(k * PI / 2 + PI / 4), np.sin(k * PI / 2 + PI / 4), 0]))
        for k in range(4)])
    scene.play(FadeIn(nodes[0], scale=1.4), FadeIn(labels[0]), run_time=0.8)

    # --- 1. the ladder ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    rows_tex = [r"i^0 = 1", r"i^1 = i", r"i^2 = -1", r"i^3 = i^2\cdot i = -i", r"i^4 = (-i)\cdot i = 1"]
    ladder = VGroup()
    for k, body in enumerate(rows_tex):
        row = eq(body, cfg.FONT["body"], value_color(VALUES[k % 4]))
        ladder.add(row)
    ladder.arrange(DOWN, buff=0.42, aligned_edge=LEFT).move_to([-3.9, -0.4, 0])
    for k, row in enumerate(ladder):
        anims = [FadeIn(row, shift=UP * 0.1)]
        if 0 < k < 4:
            anims += [FadeIn(nodes[k], scale=1.4), FadeIn(labels[k]), Create(hops[k - 1]), FadeIn(hop_tags[k - 1])]
        if k == 4:
            anims += [Create(hops[3]), FadeIn(hop_tags[3])]
        scene.play(*anims, run_time=1.1)
        scene.wait(1.9)
    back = SurroundingRectangle(ladder[4], color=cfg.OUT, buff=0.12, corner_radius=0.12)
    play_in(scene, t, 2, Create(back), Indicate(nodes[0], color=cfg.OUT, scale_factor=1.6), run_time=1.0)

    # --- 2. every four steps ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    rule = VGroup(eq(r"i^n", cfg.FONT["section"], cfg.IMAG),
                  txt("divide n by 4,", cfg.FONT["body"], cfg.WHITE),
                  txt("keep the remainder", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.25)
    rule.move_to([-3.9, 1.3, 0])
    cycle = VGroup(txt("repeats", cfg.FONT["small"], cfg.ZVEC), txt("every 4", cfg.FONT["small"], cfg.ZVEC))
    cycle.arrange(DOWN, buff=0.12).move_to(WHEEL_C)
    scene.play(FadeOut(VGroup(ladder, back)), run_time=0.6)
    scene.play(FadeIn(rule, shift=UP * 0.1), FadeIn(cycle), run_time=1.0)
    play_in(scene, t, 3, Rotate(hops, -TAU, about_point=WHEEL_C, rate_func=smooth), run_time=2.4)

    # --- 3. worked: i^35 ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    P = pm.I_35
    split = remainder_line(P).move_to([-3.9, -0.6, 0])
    ans = boxed(eq(rf"i^{{{P.n}}} = i^{P.remainder} = {ctex(P.value)}", cfg.FONT["section"], cfg.RESULT))
    ans.move_to([-3.9, -2.2, 0])
    scene.play(rule.animate.scale(0.8).move_to([-3.9, 2.3, 0]), FadeIn(split, shift=UP * 0.1), run_time=1.0)
    scene.play(Indicate(split[0][-1], color=cfg.ZVEC, scale_factor=1.6), run_time=0.8)
    hit = Circle(radius=0.36, stroke_color=cfg.RESULT, stroke_width=6).move_to(node_point(P.remainder))
    play_in(scene, t, 4, FadeIn(ans, scale=1.05), Create(hit), run_time=1.2)

    # --- 4. challenge: i^2026 -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    C = pm.I_CHALLENGE
    question = eq(rf"i^{{{C.n}}} = \ ?", cfg.FONT["hero"], cfg.ZVEC).move_to([-3.9, -0.6, 0])
    scene.play(FadeOut(VGroup(split, ans, hit)), run_time=0.5)
    scene.play(FadeIn(question, scale=1.1), run_time=0.9)
    scene.wait(max(time_left(scene, t, 5) - 3.15, 0.05))
    countdown(scene, [-3.9, -2.55, 0], 3)

    # --- 5. the answer --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    split2 = remainder_line(C).move_to([-3.9, -0.6, 0])
    ans2 = boxed(eq(rf"i^{{{C.n}}} = i^{C.remainder} = {ctex(C.value)}", cfg.FONT["section"], cfg.RESULT))
    ans2.move_to([-3.9, -2.2, 0])
    hit2 = Circle(radius=0.36, stroke_color=cfg.RESULT, stroke_width=6).move_to(node_point(C.remainder))
    scene.play(fade_through(question, split2), run_time=0.9)
    scene.play(Indicate(split2[0][-1], color=cfg.ZVEC, scale_factor=1.6), run_time=0.8)
    play_in(scene, t, 6, FadeIn(ans2, scale=1.05), Create(hit2), run_time=1.2)

    # --- 6. preview: × i is a quarter turn ---------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(rule, split2, ans2, hit2, cycle, hop_tags)), run_time=0.6)
    wheel = VGroup(nodes, labels, hops)
    scene.play(wheel.animate.shift(ORIGIN - WHEEL_C + DOWN * 0.15), run_time=1.0)
    centre = ORIGIN + DOWN * 0.15
    axes = VGroup(Arrow(centre + LEFT * 3.4, centre + RIGHT * 3.4, buff=0, stroke_color=mu.mix(cfg.REAL, cfg.MUTED, 0.45),
                        stroke_width=3, tip_length=0.2),
                  Arrow(centre + DOWN * 2.9, centre + UP * 2.9, buff=0, stroke_color=mu.mix(cfg.IMAG, cfg.MUTED, 0.45),
                        stroke_width=3, tip_length=0.2))
    axes.set_z_index(-1)
    angle = ValueTracker(0.0)
    arrow = VecArrow(centre, lambda: centre + WHEEL_R * np.array([np.cos(angle.get_value()), np.sin(angle.get_value()), 0]),
                     cfg.ZVEC, width=0.1, tip_len=0.32)
    note = chip("why?", cfg.MUTED, cfg.FONT["tiny"]).move_to([-4.3, -2.7, 0])
    turn_tag = txt("× i = quarter turn", cfg.FONT["body"], cfg.ZVEC).move_to([-4.6, 2.3, 0])
    scene.play(FadeIn(axes), FadeOut(hops), run_time=0.8)
    scene.add(arrow)
    scene.play(arrow.grow_in(), FadeIn(turn_tag), FadeIn(note), run_time=1.0)
    for k in range(1, 5):
        scene.play(angle.animate.set_value(k * PI / 2), run_time=1.3)
        scene.wait(0.5)
    finish(scene, t, fill=lambda s: [angle.animate(rate_func=linear).set_value(TAU + PI / 2)])
