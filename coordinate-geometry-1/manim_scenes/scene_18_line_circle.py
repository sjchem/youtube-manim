"""Scene 18 — When a line meets a circle. Sunset over the sea: the sun touches
the horizon at one magenta point, crosses it at two, touches again and is gone;
the number of meeting points is shown live. Then the circle is held still and an
orange line rises. y = 2: x² = 5, two points at ±√5. y = 3: the points merge,
x² = 0, a tangent. y = 4: x² = −7, struck out, no meeting. Summary: three small
pictures over 2, 1 and 0.
"""

from manim_scenes.lesson_flow import *

X = pm.CROSS
RING = X.circle
P = Plane([-3.6, -0.55, 0], 0.78, (-4.6, 4.6), (-3.4, 4.4))
SIDE = 4.6
SEA = -0.7                   # the horizon on screen
SUN = 1.5                    # the sun's radius on screen


class Scene18LineCircle(Scene):
    def construct(self) -> None:
        play_scene(self)


def sun_contacts(height: float) -> list[np.ndarray]:
    """Meeting points of the sun's edge and the horizon, for a centre ``height`` above the sea."""
    if abs(height) > SUN + 1e-3:
        return []
    half = float(np.sqrt(max(SUN ** 2 - height ** 2, 0)))
    return [np.array([0, SEA, 0])] if half < 0.12 else [np.array([-half, SEA, 0]), np.array([half, SEA, 0])]


def sunset(height: float, when: float) -> VGroup:
    out = VGroup()
    glow = float(np.clip((height + 2.2) / 4, 0.1, 1))
    bands, tall = 26, 0.19
    for i in range(bands):                           # warm air above the horizon
        u = i / (bands - 1)
        out.add(Rectangle(width=19, height=tall, stroke_width=0, fill_color=mu.mix("#E8743B", "#1B2E57", u), fill_opacity=0.5 * (1 - u) * glow).move_to([0, SEA + tall * (i + 0.5), 0]))
    centre = np.array([0, SEA + height, 0])
    out.add(halo(2.7, cfg.ORANGE, 6, 0.16).move_to(centre))
    out.add(Circle(radius=SUN, stroke_color=cfg.GOLD, stroke_width=6, fill_color="#FF9E42", fill_opacity=1).move_to(centre))
    out.add(Rectangle(width=19, height=4.6, stroke_width=0, fill_color="#0A2740", fill_opacity=1).move_to([0, SEA - 2.3, 0]))
    for i in range(9):                               # glitter path on the water
        w = (1.7 - 0.12 * i) * (0.75 + 0.25 * np.sin(1.7 * when + 2.1 * i)) * glow
        x = 0.10 * np.sin(1.3 * when + i)
        out.add(Line([x - w, SEA - 0.3 - 0.32 * i, 0], [x + w, SEA - 0.3 - 0.32 * i, 0], stroke_color="#FFB265", stroke_width=5, stroke_opacity=(0.6 - 0.05 * i) * glow))
    out.add(Line([-9.2, SEA, 0], [9.2, SEA, 0], stroke_color=cfg.LINE2, stroke_width=5))
    for p in sun_contacts(height):
        out.add(glow_dot(p, cfg.SPECIAL, 0.15))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "18", "When a line meets a circle")

    # --- 0. sunset ------------------------------------------------------------------------------------------------------------------
    height, clock = Knob(2.6), Knob(0.0)
    sky = ghost(scene, lambda: sunset(height(), clock()))
    number = ghost(scene, lambda: Integer(len(sun_contacts(height())), font_size=150, color=cfg.SPECIAL).move_to([5.4, 1.6, 0]))
    scene.play(sky.fade_to(1.0), run_time=0.8)
    scene.play(number.fade_to(1.0), run_time=0.4)
    long = beat_time(scene, 1) - 0.6
    clock_time = lambda rt: clock.to(sky, clock() + rt, rate_func=linear)
    stops = ((SUN, 1.9, 0.8), (0.0, 1.6, 0.4), (-SUN, 1.6, 0.6), (-2.3, 1.2, 0.0))
    for value, move, hold in stops:
        scene.play(height.to(sky, value), clock_time(move), run_time=move)
        if hold:
            scene.play(clock_time(hold), run_time=hold)
    rest = long - (scene.time - t)
    if rest > 0.3:
        scene.play(clock_time(rest), run_time=rest)

    # --- 1. hold the circle, move the line ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    stop(sky, number)
    clear(scene, run_time=0.5)
    y = Knob(-1.5)
    ring = P.circle(RING, cfg.CIRC, 6.5)

    def cutting() -> VGroup:
        line = pm.Line(0, 1, -y())
        return VGroup(P.line(line, cfg.LINE2, 7), *[P.dot(p, cfg.SPECIAL, 0.14) for p in RING.meets(line)])
    cut = ghost(scene, cutting)
    scene.play(FadeIn(P.group), FadeIn(ring), run_time=0.6)
    scene.play(cut.fade_to(1.0), run_time=0.4)
    play_in(scene, t, 2, y.to(cut, 0.6), run_time=1.6)

    # --- 2. height two: two answers -----------------------------------------------------------------------------------------------------------
    def sums(value: float, color: str) -> VGroup:
        top = paint(eq(["x^2", "+", rd.number_tex(value ** 2), "=", rd.number_tex(X.r ** 2)], cfg.FONT["title"], cfg.WHITE), {0: cfg.XC, 2: cfg.LINE2, 4: cfg.CIRC})
        low = paint(eq(["x^2", "=", rd.number_tex(X.x_squared(value))], cfg.FONT["title"], cfg.WHITE), {0: cfg.XC, 2: color})
        top.move_to([SIDE, 1.5, 0])
        low.move_to([SIDE, 0.4, 0])
        return VGroup(top, low)

    def tag(value: float) -> MathTex:
        return eq(["y", "=", rd.number_tex(value)], cfg.FONT["title"], cfg.LINE2).move_to([SIDE, 2.8, 0])

    beat(scene, t, 2)
    two, three, four = X.heights
    label = tag(two)
    scene.play(y.to(cut, two), FadeIn(label), run_time=0.9)
    work = sums(two, cfg.SPECIAL)
    scene.play(FadeIn(work[0], shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 2) + 4.4)
    scene.play(FadeIn(work[1], shift=UP * 0.1), run_time=0.6)
    roots = eq(r"x = \pm\sqrt{" + rd.number_tex(X.x_squared(two)) + "}", cfg.FONT["title"], cfg.SPECIAL).move_to([SIDE, -0.8, 0])
    cue(scene, t, beat_time(scene, 2) + 6.4)
    scene.play(FadeIn(roots), run_time=0.6)
    drops = VGroup(*[P.seg(p, (p[0], 0), cfg.SPECIAL, 3.5, dashed=9) for p in RING.meets(pm.Line(0, 1, -two))])
    scene.play(Create(drops), run_time=0.6)

    # --- 3. they merge: a tangent -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(work), FadeOut(roots), FadeOut(label), FadeOut(drops), run_time=0.4)
    scene.play(y.to(cut, three, rate_func=smooth), run_time=3.0)
    label, work = tag(three), sums(three, cfg.SPECIAL)
    scene.play(FadeIn(label), FadeIn(work[1]), Flash(P.p(0, X.r), color=cfg.SPECIAL, line_length=0.3, flash_radius=0.3), run_time=0.7)
    name = result_label("tangent", cfg.LINE2, cfg.FONT["title"]).move_to([SIDE, -1.1, 0])
    cue(scene, t, beat_time(scene, 4) - 4.2)
    scene.play(FadeIn(name, scale=1.05), run_time=0.6)

    # --- 4. the line has missed ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(work[1]), FadeOut(label), FadeOut(name), run_time=0.3)
    label, work = tag(four), sums(four, cfg.MISS)
    scene.play(y.to(cut, four), FadeIn(label), run_time=0.9)
    cue(scene, t, beat_time(scene, 4) + 2.2)
    scene.play(FadeIn(work[1]), run_time=0.6)
    cue(scene, t, beat_time(scene, 4) + 4.4)
    scene.play(Create(strike(work[1])), run_time=0.5)
    none = txt("no meeting", cfg.FONT["section"], cfg.MISS).move_to([SIDE, -0.8, 0])
    scene.play(FadeIn(none), run_time=0.5)

    # --- 5. the algebra counts ----------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stop(cut)
    clear(scene, run_time=0.4)
    minis = VGroup()
    for value, x0 in zip(X.heights, (-5.0, 0.0, 5.0)):
        M = Plane([x0, 0.4, 0], 0.52, (-3.6, 3.6), (-3.2, 4.2), grid=False, names=False)
        line = pm.Line(0, 1, -value)
        minis.add(VGroup(M.circle(RING, cfg.CIRC, 6), M.line(line, cfg.LINE2, 6), *[M.dot(p, cfg.SPECIAL, 0.13) for p in RING.meets(line)],
                         eq(str(X.count(value)), cfg.FONT["hero"], cfg.SPECIAL if X.count(value) else cfg.MISS).move_to([x0, -2.4, 0])))
    scene.play(LaggedStart(*[FadeIn(m, shift=UP * 0.12) for m in minis], lag_ratio=0.5), run_time=2.2)
    finish(scene, t, fill=lambda rest: [LaggedStart(*[Indicate(m[-1], color=cfg.WHITE) for m in minis], lag_ratio=0.5)])
