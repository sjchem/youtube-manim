"""Scene 14 — Inside, on, outside. Three points are put into x² + y² and compared
with 9. (3, 0) gives 9: a tick, on the circle. (2, 2) gives 8: before it is
placed, a countdown to guess; then it lands just inside. (3, 2) gives 13:
outside. The whole page is then sorted by the same sum: teal inside, muted
outside. Game players wander through a healing circle and light up exactly while
x² + y² < 9, with a live count. Last, a spinning line whose slope keeps changing
beside a spinning circle whose equation doesn't change at all.
"""

from manim_scenes.lesson_flow import *

T = pm.TESTS
RING = T.circle
P = Plane([-3.6, -0.25, 0], 0.95, (-3.9, 3.9), (-3.4, 3.4))
G = Plane([-2.7, -0.2, 0], 1.0, (-4.9, 4.9), (-3.4, 3.4), names=False)
SIDE = 4.4


class Scene14InsideOutside(Scene):
    def construct(self) -> None:
        play_scene(self)


def sorted_page() -> VGroup:
    """A lattice of points, coloured by comparing x² + y² with r²."""
    g = np.array([(x, y) for x in np.arange(-3.75, 3.8, 0.375) for y in np.arange(-3.375, 3.4, 0.375)])
    inside = RING.total(g[:, 0], g[:, 1]) < T.r ** 2
    return VGroup(dots(P.many(g[~inside]), cfg.MUTED, 0.045, 0.6), dots(P.many(g[inside]), cfg.TEAL, 0.06, 0.95))


def players(when: float) -> VGroup:
    xy = T.positions(when)
    inside = RING.total(xy[:, 0], xy[:, 1]) < T.r ** 2
    out = VGroup(G.circle(RING, cfg.CIRC, 6, fill=0.10))
    for (x, y), healed in zip(xy, inside):
        body = friend(cfg.TEAL if healed else "#5C7285", 0.62).shift(G.p(x, y) + DOWN * 0.28)
        out.add(halo(0.4, cfg.TEAL, 3, 0.18).move_to(G.p(x, y)) if healed else VGroup(), body)
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Inside, on, outside")

    def total_row(p, color, y=1.2) -> MathTex:
        a, b = (rd.number_tex(v) for v in p)
        return paint(eq([rf"{a}^2", "+", rf"{b}^2", "=", rd.number_tex(RING.total(*p))], cfg.FONT["title"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC, 4: color}).move_to([SIDE, y, 0])

    # --- 0. (3, 0): on ----------------------------------------------------------------------------------------------------------
    ring = P.circle(RING, cfg.CIRC, 6.5)
    scene.play(FadeIn(P.group), Create(ring), run_time=1.0)
    rule = paint(eq(["x^2", "+", "y^2", "=", rd.number_tex(T.r ** 2)], cfg.FONT["title"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC, 4: cfg.CIRC}).move_to([SIDE, 2.7, 0])
    scene.play(FadeIn(rule), run_time=0.5)
    on = P.dot(T.on, cfg.CIRC, 0.13)
    on_tag = P.tag(T.on, side=UR, buff=0.16)
    cue(scene, t, 3.6)
    scene.play(FadeIn(on, scale=2.5), FadeIn(on_tag), run_time=0.6)
    row = total_row(T.on, cfg.CIRC)
    scene.play(FadeIn(row), run_time=0.6)
    tick = VGroup(verdict(True, 0.3), txt("on the circle", cfg.FONT["body"], cfg.CIRC)).arrange(RIGHT, buff=0.3).move_to([SIDE, 0.0, 0])
    play_in(scene, t, 1, FadeIn(tick), run_time=0.5)

    # --- 1. (2, 2): predict ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(row), FadeOut(tick), run_time=0.3)
    row = total_row(T.inside, cfg.TEAL)
    scene.play(FadeIn(row), run_time=0.7)
    ask = txt("where is it?", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 0.0, 0])
    cue(scene, t, beat_time(scene, 2) - 4.4)
    scene.play(FadeIn(ask), run_time=0.4)
    countdown(scene, [SIDE, -1.4, 0], 3)

    # --- 2. inside; and (3, 2) outside -------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), run_time=0.3)
    inside = P.dot(T.inside, cfg.TEAL, 0.13)
    in_tag = P.tag(T.inside, side=DL, buff=0.14)
    less = paint(eq([rd.number_tex(RING.total(*T.inside)), "<", rd.number_tex(T.r ** 2)], cfg.FONT["title"], cfg.WHITE), {0: cfg.TEAL, 2: cfg.CIRC}).move_to([SIDE, 0.0, 0])
    scene.play(FadeIn(inside, scale=3), FadeIn(in_tag), FadeIn(less), run_time=0.7)
    cue(scene, t, beat_time(scene, 2) + 3.2)
    scene.play(FadeOut(row), FadeOut(less), run_time=0.3)
    outside = P.dot(T.outside, cfg.MISS, 0.13)
    out_tag = P.tag(T.outside, side=UP, buff=0.18).shift(RIGHT * 0.15)
    row = total_row(T.outside, cfg.MISS)
    more = paint(eq([rd.number_tex(RING.total(*T.outside)), ">", rd.number_tex(T.r ** 2)], cfg.FONT["title"], cfg.WHITE), {0: cfg.MISS, 2: cfg.CIRC}).move_to([SIDE, 0.0, 0])
    scene.play(FadeIn(outside, scale=3), FadeIn(out_tag), FadeIn(row), run_time=0.7)
    scene.play(FadeIn(more), run_time=0.5)

    # --- 3. one equation sorts the page; the healing circle ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(on, on_tag, inside, in_tag, outside, out_tag)), FadeOut(row), FadeOut(more), run_time=0.4)
    page = sorted_page()
    scene.play(FadeIn(page, lag_ratio=0.2), run_time=1.0)
    cue(scene, t, beat_time(scene, 3) + 3.2)
    clear(scene, run_time=0.4)
    clock = Knob(0.0)
    field = RoundedRectangle(width=9.8, height=6.9, corner_radius=0.2, stroke_color=cfg.MUTED, stroke_width=2, fill_color="#0B2A2C", fill_opacity=0.55).move_to(G.p(0, 0))
    scene.play(FadeIn(field), run_time=0.3)
    game = ghost(scene, lambda: players(clock()))
    test = paint(eq(["x^2", "+", "y^2", "<", rd.number_tex(T.r ** 2)], cfg.FONT["section"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC, 4: cfg.CIRC}).move_to([5.2, 1.9, 0])
    healing = lambda: int(np.sum(RING.total(*T.positions(clock()).T) < T.r ** 2))
    count = ghost(scene, lambda: Integer(healing(), font_size=150, color=cfg.TEAL).move_to([5.2, 0.0, 0]))
    healed = txt("healing now", cfg.FONT["small"], cfg.TEAL).move_to([5.2, -1.1, 0])
    scene.play(game.fade_to(1.0), FadeIn(test), count.fade_to(1.0), FadeIn(healed), run_time=0.5)
    left = time_left(scene, t, 4) - 0.2
    scene.play(clock.to(game, 0.85 * left, rate_func=linear), run_time=left)

    # --- 4. spin them ------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    stop(game, count)
    clear(scene, run_time=0.4)
    A = Plane([-4.0, 0.35, 0], 0.78, (-3.5, 3.5), (-3.2, 3.2), grid=False, names=False)
    B = Plane([4.0, 0.35, 0], 0.78, (-3.5, 3.5), (-3.2, 3.2), grid=False, names=False)
    ang = Knob(15.0)
    disc = ghost(scene, lambda: VGroup(B.circle(RING, cfg.CIRC, 7), B.seg((0, 0), RING.point(ang() * DEG), cfg.CIRC, 3, dashed=14, opacity=0.7)))
    scene.play(FadeIn(A.axes), FadeIn(B.axes), disc.fade_to(1.0), run_time=0.5)
    fixed_rule = paint(eq(["x^2", "+", "y^2", "=", rd.number_tex(T.r ** 2)], cfg.FONT["section"], cfg.WHITE), {0: cfg.XC, 2: cfg.YC, 4: cfg.CIRC}).move_to([4.0, -3.0, 0])
    scene.play(FadeIn(fixed_rule), ang.to(disc, 100, rate_func=linear), run_time=2.4)
    tilt = Knob(-50.0)
    spun = ghost(scene, lambda: A.line(pm.Line.point_angle((0, 0), tilt() * DEG), cfg.LINE, 7))
    slope = readout("m =", lambda: float(np.clip(pm.TURN.slope(tilt()) or 0, -99, 99)), 1, "", cfg.LINE, size=66).move_to([-4.0, -3.0, 0])
    scene.play(spun.fade_to(1.0), FadeIn(slope), run_time=0.5)
    finish(scene, t, fill=lambda rest: [tilt.to(spun, 62, rate_func=linear), ang.to(disc, 212, rate_func=linear)])
