"""Scene 16 — A circle in disguise. x² + y² − 4x + 2y − 4 = 0 sits under a question
mark. Tiles: y² is a green square, 2y is two strips, each one unit wide. The
strips slide onto two sides, and a dashed gap shows the one missing corner. A
gold tile drops in: (y + 1)². For the x part, the big square x² loses two strips of width
two; their corner was taken away twice, so four gold tiles give it back. What is added on the left is added on the
right: 4 + 4 + 1 = 9, and the circle, centre (2, −1), radius 3, is drawn.
"Completing the square" is named last: messy equation → picture.
"""

from manim_scenes.lesson_flow import *

H = pm.HIDDEN
GOAL = H.circle
U = 0.72                    # one unit on screen
S = 2.75                    # the side y on screen (any length would do)
CORNER = np.array([-6.6, -2.3, 0])
P = Plane([-4.6, 0.35, 0], 0.72, (-2.4, 5.6), (-4.4, 2.6))


class Scene16Disguise(Scene):
    def construct(self) -> None:
        play_scene(self)


def tile(x0: float, y0: float, w: float, h: float, color: str, opacity: float = 0.45) -> Rectangle:
    """A rectangle with its lower-left corner at (x0, y0) on screen."""
    return Rectangle(width=w, height=h, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=opacity).move_to([x0 + w / 2, y0 + h / 2, 0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "A circle in disguise")
    a, b, c = (rd.signed_tex(v) for v in (H.d, H.e, H.f))
    messy = paint(eq(["x^2", "+", "y^2", rf"{a}x", rf"{b}y", c, "=", "0"], cfg.FONT["title"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC, 3: cfg.XC, 4: cfg.YC})

    # --- 0. in disguise ---------------------------------------------------------------------------------------------------------------
    messy.move_to([0, 1.6, 0])
    scene.play(FadeIn(messy, shift=UP * 0.1), run_time=0.8)
    mask = VGroup(DashedVMobject(Circle(radius=1.25, stroke_color=cfg.CIRC, stroke_width=5), num_dashes=26), eq("?", cfg.FONT["hero"], cfg.CIRC)).move_to([0, -1.3, 0])
    play_in(scene, t, 1, FadeIn(mask, scale=0.9), run_time=0.9)

    # --- 1. tiles for the y part ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(mask), messy.animate.scale(0.8).move_to([0, 3.2, 0]), run_time=0.7)
    x0, y0 = CORNER[0], CORNER[1]
    square = tile(x0, y0, S, S, cfg.YC)
    sq_name = eq("y^2", cfg.FONT["title"], cfg.WHITE).move_to(square)
    scene.play(FadeIn(square), FadeIn(sq_name), run_time=0.7)
    strips = VGroup(tile(-1.9, y0, U, S, cfg.TEAL), tile(-0.7, y0, U, S, cfg.TEAL))
    one = VGroup(*[eq("1", cfg.FONT["small"], cfg.TEAL).next_to(s, DOWN, buff=0.14) for s in strips])
    tall = VGroup(*[eq("y", cfg.FONT["body"], cfg.WHITE).move_to(s) for s in strips])
    plus = eq("+", cfg.FONT["title"], cfg.WHITE).move_to([-2.85, y0 + S / 2, 0])
    head = paint(eq(["y^2", "+", "2y"], cfg.FONT["title"], cfg.WHITE), {0: cfg.YC, 2: cfg.TEAL}).move_to([4.2, 1.4, 0])
    cue(scene, t, beat_time(scene, 1) + 3.4)
    scene.play(FadeIn(plus), LaggedStart(*[FadeIn(VGroup(s, n)) for s, n in zip(strips, tall)], lag_ratio=0.4), run_time=1.0)
    scene.play(FadeIn(one), FadeIn(head), run_time=0.6)

    # --- 2. almost a square ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(plus), FadeOut(one), FadeOut(tall), run_time=0.4)
    scene.play(strips[0].animate.move_to([x0 + S + U / 2, y0 + S / 2, 0]), run_time=1.0)
    scene.play(strips[1].animate.rotate(PI / 2).move_to([x0 + S / 2, y0 + S + U / 2, 0]), run_time=1.2)
    gap = DashedVMobject(Square(side_length=U, stroke_color=cfg.MISS, stroke_width=5), num_dashes=12).move_to([x0 + S + U / 2, y0 + S + U / 2, 0])
    cue(scene, t, beat_time(scene, 2) + 4.2)
    scene.play(Create(gap), run_time=0.6)
    missing = txt("one missing", cfg.FONT["body"], cfg.MISS).next_to(gap, RIGHT, buff=0.35)
    scene.play(FadeIn(missing), run_time=0.4)

    # --- 3. add one tile; add four --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    gold = tile(x0 + S, y0 + S, U, U, cfg.GOLD, 0.95)
    home = gold.get_center()
    gold.shift(UP * 0.6 + RIGHT * 1.6)
    scene.play(FadeOut(missing), run_time=0.25)
    scene.play(FadeIn(gold), run_time=0.3)
    scene.play(gold.animate.move_to(home), FadeOut(gap, rate_func=late(0.3)), run_time=0.8)
    done = paint(eq(["y^2 + 2y", "+", "1", "=", "(y + 1)^2"], cfg.FONT["section"], cfg.WHITE), {0: cfg.YC, 2: cfg.GOLD, 4: cfg.YC}).move_to([4.0, 1.4, 0])
    scene.play(FadeOut(head), run_time=0.25)
    scene.play(FadeIn(done), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 5.4)
    scene.play(FadeOut(VGroup(square, sq_name, strips, gold)), run_time=0.4)
    big, two = 3.5, 2 * U
    left = tile(x0, y0, big - two, big - two, cfg.XC)
    gone = VGroup(tile(x0 + big - two, y0, two, big, cfg.MISS, 0.12), tile(x0, y0 + big - two, big, two, cfg.MISS, 0.12))
    names = VGroup(eq("(x-2)^2", cfg.FONT["small"], cfg.WHITE).move_to(left), eq("-2x", cfg.FONT["small"], cfg.MISS).move_to([x0 + big - two / 2, y0 + (big - two) / 2, 0]),
                   eq("-2x", cfg.FONT["small"], cfg.MISS).move_to([x0 + (big - two) / 2, y0 + big - two / 2, 0]))
    scene.play(FadeIn(left), FadeIn(gone), FadeIn(names), run_time=0.6)
    four = VGroup(*[tile(x0 + big - two + i * U, y0 + big - two + j * U, U, U, cfg.GOLD, 0.95) for j in (0, 1) for i in (0, 1)])
    done_x = paint(eq(["x^2 - 4x", "+", rd.number_tex(H.add_x), "=", "(x - 2)^2"], cfg.FONT["section"], cfg.WHITE), {0: cfg.XC, 2: cfg.GOLD, 4: cfg.XC}).move_to([4.0, 0.0, 0])
    play_in(scene, t, 4, LaggedStart(*[FadeIn(f, shift=DOWN * 0.3) for f in four], lag_ratio=0.2), FadeIn(done_x), run_time=1.2)

    # --- 4. 4 + 4 + 1 = 9, and the circle ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(left, gone, names, four)), FadeOut(done), FadeOut(done_x), run_time=0.4)
    line1 = paint(eq(["(x - 2)^2", "+", "(y + 1)^2", "=", rd.number_tex(-H.f), "+", rd.number_tex(H.add_x), "+", rd.number_tex(H.add_y)], cfg.FONT["section"], cfg.WHITE),
                  {0: cfg.XC, 2: cfg.YC, 6: cfg.GOLD, 8: cfg.GOLD})
    fit_width(line1, 6.4).move_to([4.1, 1.5, 0])
    scene.play(FadeIn(line1), run_time=0.7)
    line2 = boxed(paint(eq(["(x - 2)^2", "+", "(y + 1)^2", "=", rd.number_tex(H.right)], cfg.FONT["section"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC, 4: cfg.CIRC}), cfg.GOLD, 0.26).move_to([4.1, 0.0, 0])
    cue(scene, t, beat_time(scene, 4) + 4.2)
    scene.play(FadeIn(line2.body), Create(line2.frame), run_time=0.8)
    cue(scene, t, beat_time(scene, 4) + 6.6)
    scene.play(FadeIn(P.group), run_time=0.4)
    ring = P.circle(GOAL, cfg.CIRC, 6.5)
    centre = P.dot(GOAL.centre, cfg.SPECIAL, 0.12)
    tag = P.tag(GOAL.centre, side=DOWN, color=cfg.SPECIAL, buff=0.2)
    scene.play(FadeIn(centre, scale=2), FadeIn(tag), run_time=0.5)
    radius = P.seg(GOAL.centre, GOAL.point(0.6), cfg.CIRC, 6)
    three = eq(rd.number_tex(GOAL.r), cfg.FONT["body"], cfg.CIRC).next_to(radius.get_center(), UL, buff=0.08)
    scene.play(Create(radius), FadeIn(three), run_time=0.5)
    scene.play(Create(ring), run_time=1.2)

    # --- 5. the name ------------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(line1), run_time=0.3)
    name = txt("completing the square", cfg.FONT["section"], cfg.GOLD).move_to([4.1, 1.6, 0])
    scene.play(FadeIn(name), run_time=0.6)
    finish(scene, t, fill=lambda rest: [Indicate(ring.core, color=cfg.WHITE, scale_factor=1.03)])
