"""Scene 13 — One simple rule: a circle. A line and its fixed direction, then a
question: what if we fix a distance? A pin, a string and a pencil: the pencil
walks round and a gold curve grows behind it. Gold spokes flash out, all equal,
r. The plane fades in and the string becomes the long side of a right triangle,
x (blue) across and y (green) up: x² + y² = r². Then the pencil moves while two
real squares, x² (blue) and y² (green), grow and shrink; a bar under them, blue
+ green, always totals exactly 9. Last, the answer to the film's question, side
by side: a fixed direction through a point gives a line, and a fixed distance from a centre gives a circle.
"""

from manim_scenes.lesson_flow import *

R = pm.TESTS.r
RING = pm.TESTS.circle
P = Plane([-3.7, -0.25, 0], 0.95, (-3.7, 3.7), (-3.4, 3.4))
SIDE = 4.2
BAR = (1.1, 7.3, -2.3)          # the total bar: left, right, height on screen


class Scene13CircleRule(Scene):
    def construct(self) -> None:
        play_scene(self)


def string_and_pencil(angle: float, start: float) -> VGroup:
    """The curve drawn so far, the tight string, the pin and the pencil."""
    tip = P.p(RING.point(angle))
    out = VGroup()
    if angle - start > 0.01:
        for width, op in ((20, 0.14), (6.5, 1.0)):
            out.add(Arc(radius=R * P.unit, start_angle=start, angle=min(angle - start, TAU), arc_center=P.p(0, 0), stroke_color=cfg.CIRC, stroke_width=width, stroke_opacity=op))
    return out.add(Line(P.p(0, 0), tip, stroke_color=cfg.WHITE, stroke_width=4), push_pin(P.p(0, 0)), pencil(1.0).shift(tip))


def areas(angle: float) -> VGroup:
    """x² and y² as true squares (same unit as the plane), and their total as one bar."""
    x, y = RING.point(angle)
    base = -1.45
    left, right, bar_y = BAR
    full = right - left
    out = VGroup()
    for value, x0, color in ((x, left, cfg.XC), (y, left + 3.35, cfg.YC)):
        side = max(abs(value) * P.unit, 0.02)
        out.add(Rectangle(width=side, height=side, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.35).move_to([x0 + side / 2, base + side / 2, 0]))
    cut = left + full * x * x / R ** 2
    for a, b, color in ((left, cut, cfg.XC), (cut, right, cfg.YC)):
        out.add(Rectangle(width=max(b - a, 0.004), height=0.42, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to([(a + b) / 2, bar_y, 0]))
    out.add(Rectangle(width=full, height=0.42, stroke_color=cfg.GOLD, stroke_width=5).move_to([(left + right) / 2, bar_y, 0]))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "One simple rule: a circle")

    # --- 0. direction fixed; now a distance? --------------------------------------------------------------------------------
    first = pm.PAIR.first
    line = P.line(first, cfg.LINE, 7)
    chevrons = VGroup(*[legs(P, (x, first.y(x)), (x + 1, first.y(x + 1)), 5, 0.12) for x in (-3.4, -1.2, 1.0)])
    scene.play(Create(line), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(c) for c in chevrons], lag_ratio=0.3), run_time=0.9)
    fixed_dir = txt("same direction", cfg.FONT["section"], cfg.LINE).move_to([SIDE, 1.0, 0])
    scene.play(FadeIn(fixed_dir), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) - 3.4)
    ask = txt("same distance?", cfg.FONT["section"], cfg.GOLD).move_to([SIDE, -0.4, 0])
    play_in(scene, t, 1, FadeIn(ask), run_time=0.5)

    # --- 1. pin, string, pencil ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(line, chevrons)), FadeOut(fixed_dir), FadeOut(ask), run_time=0.4)
    a0 = 0.35
    q = Knob(a0)
    pin = push_pin(P.p(0, 0))
    scene.play(FadeIn(pin, scale=2), run_time=0.5)
    tool = ghost(scene, lambda: string_and_pencil(q(), a0))
    scene.play(tool.fade_to(1.0), run_time=0.7)
    scene.remove(pin)
    scene.wait(1.0)
    play_in(scene, t, 2, q.to(tool, a0 + TAU, rate_func=smooth), run_time=max(time_left(scene, t, 2) - 0.2, 3.0))

    # --- 2. every point, the same distance --------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    ring = P.circle(RING, cfg.CIRC, 6.5)
    scene.add(ring)
    scene.play(tool.fade_to(0.0), run_time=0.4)
    stop(tool)
    scene.remove(tool)
    pin = push_pin(P.p(0, 0))
    spokes = VGroup(*[P.seg((0, 0), RING.point(a), cfg.CIRC, 4, opacity=0.75) for a in np.linspace(0, TAU, 24, endpoint=False)])
    scene.play(FadeIn(pin), LaggedStart(*[Create(s) for s in spokes], lag_ratio=0.08), run_time=2.0)
    radius = VGroup(txt("radius", cfg.FONT["section"], cfg.GOLD), eq("r", cfg.FONT["hero"], cfg.GOLD)).arrange(RIGHT, buff=0.4).move_to([SIDE, 0.6, 0])
    cue(scene, t, beat_time(scene, 3) - 3.8)
    scene.play(FadeIn(radius), run_time=0.6)

    # --- 3. the triangle and the equation --------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.add(P.group)
    scene.bring_to_back(P.group)
    scene.play(FadeIn(P.group), FadeOut(spokes), FadeOut(radius), run_time=0.7)
    q2 = Knob(0.72)

    def triangle() -> VGroup:
        p = RING.point(q2())
        return VGroup(legs(P, (0, 0), p, 8, 0.12), P.seg((0, 0), p, cfg.CIRC, 8), P.dot(p, cfg.WHITE, 0.12))
    tri = ghost(scene, triangle)
    x, y = RING.point(q2())
    names = VGroup(eq("x", cfg.FONT["section"], cfg.XC).next_to(P.p(x / 2, 0), DOWN, buff=0.18),
                   eq("y", cfg.FONT["section"], cfg.YC).next_to(P.p(x, y / 2), LEFT, buff=0.16),
                   eq("r", cfg.FONT["section"], cfg.CIRC).next_to(P.p(x / 2, y / 2), UL, buff=0.1))
    scene.play(tri.fade_to(1.0), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 4.2)
    scene.play(FadeIn(names, lag_ratio=0.4), run_time=1.0)
    rule = paint(eq(["x^2", "+", "y^2", "=", "r^2"], cfg.FONT["hero"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC, 4: cfg.CIRC})
    box = boxed(rule, cfg.GOLD, 0.3)
    fit_width(box, 5.2).move_to([SIDE, 1.6, 0])
    cue(scene, t, beat_time(scene, 3) + 7.6)
    scene.play(FadeIn(box.body, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 4, Create(box.frame), run_time=0.6)

    # --- 4. two squares, one total ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    nine = paint(eq(["x^2", "+", "y^2", "=", rd.number_tex(R ** 2)], cfg.FONT["title"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC, 4: cfg.CIRC}).move_to([SIDE, 2.7, 0])
    scene.play(FadeOut(names), FadeOut(box), run_time=0.4)
    tiles = ghost(scene, lambda: areas(q2()))
    total = eq(rd.number_tex(R ** 2), cfg.FONT["section"], cfg.GOLD).move_to([SIDE, BAR[2] - 0.62, 0])
    scene.play(tiles.fade_to(1.0), FadeIn(nine), FadeIn(total), run_time=0.7)
    turn_time = max(time_left(scene, t, 5) - 0.6, 4.0)
    scene.play(q2.to(tri, 0.72 + 0.75 * TAU, rate_func=smooth), run_time=turn_time)

    # --- 5. the answer ------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stop(tiles, tri)
    clear(scene, run_time=0.5)
    ask = txt("how does it know?", cfg.FONT["title"], cfg.WHITE).move_to([0, 3.0, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    cue(scene, t, beat_time(scene, 5) + 4.0)
    keep = txt("it keeps something fixed", cfg.FONT["title"], cfg.GOLD).move_to([0, 3.0, 0])
    scene.play(FadeOut(ask), run_time=0.3)
    scene.play(FadeIn(keep), run_time=0.5)
    A, B = Plane([-4.0, 0.0, 0], 0.8, (-3, 3), (-2.2, 2.2), grid=False, names=False), Plane([4.0, 0.0, 0], 0.68, (-3.4, 3.4), (-3.2, 3.2), grid=False, names=False)
    u, w = Knob(0.0), Knob(0.3)
    base = pm.Line.slope_intercept(0.6, 0)
    left = ghost(scene, lambda: VGroup(A.line(base, cfg.LINE, 7), A.dot((0, 0), cfg.LINE, 0.13),
                                       VecArrow(A.p(-1.9 + u(), base.y(-1.9 + u())),
                                                A.p(-0.5 + u(), base.y(-0.5 + u())), cfg.WHITE, width=0.1)))
    right = ghost(scene, lambda: VGroup(B.circle(RING, cfg.CIRC, 7), B.seg((0, 0), RING.point(w()), cfg.WHITE, 6),
                                        push_pin(B.p(0, 0)), B.dot(RING.point(w()), cfg.WHITE, 0.12)))
    d_name = VGroup(txt("line", cfg.FONT["section"], cfg.LINE),
                    txt("fixed direction through a point", cfg.FONT["small"], cfg.LINE))
    c_name = VGroup(txt("circle", cfg.FONT["section"], cfg.CIRC),
                    txt("fixed distance from a centre", cfg.FONT["small"], cfg.CIRC))
    d_name.arrange(DOWN, buff=0.20).move_to([-4.0, -2.96, 0])
    c_name.arrange(DOWN, buff=0.20).move_to([4.0, -2.96, 0])
    cue(scene, t, beat_time(scene, 5) + 5.8)
    scene.play(left.fade_to(1.0), FadeIn(d_name), run_time=0.5)
    scene.play(u.to(left, 2.2), run_time=1.8)
    scene.play(right.fade_to(1.0), FadeIn(c_name), run_time=0.5)
    finish(scene, t, fill=lambda rest: [w.to(right, 0.3 + TAU), u.to(left, 0.6)])
