"""Scene 21 — Name it without drawing it. The long equation A x² + B xy + C y² + …
= 0 appears. The ellipse x² + 4y² = 9 turns by 35° and its three numbers A, B,
C run live: B, zero at first, wakes up. B² − 4AC is boxed and stays at −16
through every turn. Its sign names the curve (ordinary curves only). The
viewer's turn: x·y = 1, with a countdown. A = 0, C = 0, B = 1 give 1, and the
magenta hyperbola appears with its axis at 45°.
"""

from manim_scenes.conic_props import *

T = pm.TURNED
P = Plane([-3.75, -0.42, 0], 0.92, (-3.7, 3.7), (-3.2, 3.2), grid=True)
SIDE = 4.4
COLORS = {"A": cfg.XC, "B": cfg.GOLD, "C": cfg.YC}


class Scene21NameIt(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "21", "Name it without drawing it")

    # --- 0. x times y wakes up -----------------------------------------------------------------------------------------------------
    turn = Knob(0.0)
    G = lambda: T.start.turned(turn())
    general = eq(["A", "x^2", "+", "B", "xy", "+", "C", "y^2"], cfg.FONT["title"])
    paint(general, {0: cfg.XC, 3: cfg.GOLD, 4: cfg.GOLD, 6: cfg.YC}).move_to([SIDE, 2.72, 0])
    tail = eq("+\\,Dx + Ey + F = 0", cfg.FONT["body"], cfg.MUTED).move_to([SIDE, 1.8, 0])
    shape = ghost(scene, lambda: P.curve(T.points(turn()), cfg.ELLI))
    scene.play(FadeIn(P.group), shape.fade_to(1.0), run_time=0.8)
    cue(scene, t, 2.2)
    scene.play(FadeIn(general), FadeIn(tail), run_time=0.7)

    def numbers() -> VGroup:
        """A, B and C of the turning curve, live."""
        g = G()
        out = VGroup()
        for name, v, y in zip("ABC", (g.a, g.b, g.c), (0.9, 0.08, -0.74)):
            v = 0.0 if abs(v) < 5e-3 else v
            head = eq(f"{name} =", cfg.FONT["section"], COLORS[name]).move_to([SIDE - 1.7, y, 0], aligned_edge=LEFT)
            out.add(head, DecimalNumber(v, num_decimal_places=2, font_size=62, color=COLORS[name]).next_to(head, RIGHT, buff=0.3))
        return out
    live_abc = ghost(scene, numbers)
    scene.play(live_abc.fade_to(1.0), run_time=0.5)
    cue(scene, t, 5.0)
    play_in(scene, t, 1, turn.to(shape, T.angle, rate_func=smooth), run_time=3.8)

    # --- 1. three numbers ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    test = eq(["B^2", "- 4", "A", "C"], 56)
    paint(test, {0: cfg.GOLD, 2: cfg.XC, 3: cfg.YC})
    test = boxed(test, buff=0.3).move_to([SIDE - 1.3, -2.2, 0])
    scene.play(*[Indicate(general[i], color=cfg.WHITE, scale_factor=1.3) for i in (0, 3, 6)], run_time=1.2)
    cue(scene, t, beat_time(scene, 1) + 4.4)
    scene.play(FadeIn(test), run_time=0.7)
    value = ghost(scene, lambda: VGroup(eq("=", 56, cfg.WHITE), DecimalNumber(G().test, num_decimal_places=0, font_size=72, color=cfg.ELLI))
                  .arrange(RIGHT, buff=0.3).next_to(test, RIGHT, buff=0.3))
    scene.play(value.fade_to(1.0), run_time=0.5)
    play_in(scene, t, 2, turn.to(shape, 145, rate_func=smooth), run_time=time_left(scene, t, 2) - 0.2)

    # --- 2. three signs --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(P.group), shape.fade_to(0.0), live_abc.fade_to(0.0), value.fade_to(0.0), FadeOut(general), FadeOut(tail), run_time=0.35)
    scene.play(test.animate.move_to([-4.6, 0.5, 0]), run_time=0.45)
    rows = VGroup()
    for sign, names, color, y in ((r"< 0", "ellipse or circle", cfg.ELLI, 2.1), (r"= 0", "parabola", cfg.PARA, 0.5), (r"> 0", "hyperbola", cfg.HYPE, -1.1)):
        rows.add(VGroup(eq(sign, 80, color).move_to([-0.9, y, 0]), txt(names, cfg.FONT["title"], color).move_to([0.7, y, 0], aligned_edge=LEFT)))
    for row, when in zip(rows, (0.8, 2.8, 4.3)):
        cue(scene, t, beat_time(scene, 2) + when)
        scene.play(FadeIn(row, shift=LEFT * 0.12), run_time=0.6)
    small = note("ordinary curves only: not a point, not a pair of lines", [0, -3.0, 0], cfg.FONT["small"])
    play_in(scene, t, 3, FadeIn(small), run_time=0.5)

    # --- 3. your turn -------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(rows), FadeOut(small), run_time=0.3)
    scene.play(test.animate.move_to([0, -1.0, 0]), run_time=0.4)
    quiz = eq("xy = 1", 130, cfg.WHITE).move_to([0, 1.6, 0])
    scene.play(FadeIn(quiz, scale=1.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 4) - 4.0)
    countdown(scene, [4.6, 0.2, 0], 3)

    # --- 4. a hyperbola, turned --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    Q = T.quiz
    found = VGroup(*[eq(f"{n} = {number_tex(v)}", cfg.FONT["title"], COLORS[n]) for n, v in (("A", Q.a), ("C", Q.c), ("B", Q.b))]).arrange(RIGHT, buff=0.55)
    fit_width(found, 6.2).move_to([SIDE, 1.2, 0])
    scene.play(quiz.animate.scale(0.6).move_to([SIDE, 2.7, 0]), test.animate.move_to([SIDE - 1.55, -0.4, 0]), run_time=0.7)
    for item, when in zip(found, (0.9, 1.9, 2.9)):
        cue(scene, t, beat_time(scene, 4) + when)
        scene.play(FadeIn(item), run_time=0.45)
    answer = eq(f"= {number_tex(Q.test)} > 0", cfg.FONT["section"], cfg.HYPE).next_to(test, RIGHT, buff=0.3)
    cue(scene, t, beat_time(scene, 4) + 4.6)
    scene.play(FadeIn(answer), run_time=0.5)
    arms = [P.curve(T.quiz_branch(s), cfg.HYPE) for s in (1, -1)]
    cue(scene, t, beat_time(scene, 4) + 6.2)
    scene.play(FadeIn(P.group), *[Create(a.core) for a in arms], *[FadeIn(a[0]) for a in arms], FadeIn(curve_name("hyperbola", [SIDE, -2.0, 0])), run_time=1.4)
    axis = P.seg((-3.1, -3.1), (3.1, 3.1), cfg.ANGLE, 4, dashed=26)
    arc = angle_arc(P, (0, 0), PI / 4, 0.7)
    name = eq(r"45^\circ", cfg.FONT["body"], cfg.ANGLE).move_to(P.p(1.75, 2.62))
    cue(scene, t, beat_time(scene, 4) + 9.4)
    scene.play(FadeIn(axis), Create(arc), FadeIn(name), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(name, color=cfg.WHITE, scale_factor=1.15)])
