"""Scene 17 — One sign changes everything. x²/25 + y²/9 = 1: a point runs round
the cyan ellipse while two shares, blue for x and teal for y, trade places
inside one gold frame of length 1. A countdown, then plus flips to minus. The
curve breaks open into a magenta hyperbola: both shares now grow without
limit, and only the gold piece between their ends stays 1. Last, both curves
together: one point keeps coming home, the other leaves for good.
"""

from manim_scenes.conic_props import *

N = pm.FLIP
E, H = N.closed, N.open
P = Plane([-3.35, -0.05, 0], 0.5, (-8.6, 8.6), (-7.0, 7.0), grid=False, names=False)
SIDE = 4.5
FAR = 1.12


class Scene17OneSign(Scene):
    def construct(self) -> None:
        play_scene(self)


def equation(sign: str, color: str) -> MathTex:
    line = eq([r"{x^2", r"\over", f"{number_tex(N.a ** 2)}}}", sign, r"{y^2", r"\over", f"{number_tex(N.b ** 2)}}}", "=", "1"], 80)
    return paint(line, {0: cfg.XC, 2: cfg.XC, 3: color, 4: cfg.YC, 6: cfg.YC}).move_to([SIDE, 2.4, 0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "17", "One sign changes everything")
    axes = VGroup(P.seg((-8.6, 0), (8.6, 0), cfg.GRID, 3), P.seg((0, -7), (0, 7), cfg.GRID, 3))
    closed = P.curve(E.points(), cfg.ELLI, 7)
    plus = equation("+", cfg.WHITE)

    # --- 0. two squares that add up ------------------------------------------------------------------------------------------------
    scene.play(FadeIn(axes), Create(closed.core), FadeIn(closed[0]), run_time=1.4)
    cue(scene, t, 4.1)
    scene.play(FadeIn(plus), run_time=0.7)
    u = Knob(0.55)
    walker = ghost(scene, lambda: P.dot(E.point(u()), cfg.WHITE, 0.14))
    x0, k = SIDE - 2.5, 5.0
    shares = ghost(scene, lambda: split_bar(*E.shares(u()), 1.0, [SIDE, -0.2, 0], k, 0.62, cfg.XC, cfg.YC))
    names = VGroup(eq("x", cfg.FONT["section"], cfg.XC).move_to([x0 + 0.2, 0.55, 0]), eq("y", cfg.FONT["section"], cfg.YC).move_to([x0 + k - 0.2, 0.55, 0]))
    one = eq("1", cfg.FONT["title"], cfg.GOLD).move_to([SIDE, -1.05, 0])
    play_in(scene, t, 1, walker.fade_to(1.0), shares.fade_to(1.0), FadeIn(names), FadeIn(one), run_time=0.7)

    # --- 1. trapped --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(u.to(walker, 0.55 + TAU, rate_func=smooth), run_time=time_left(scene, t, 2) - 1.0)
    trapped = txt("trapped", cfg.FONT["section"], cfg.ELLI).move_to([SIDE, -2.2, 0])
    play_in(scene, t, 2, FadeIn(trapped), run_time=0.6)

    # --- 2. change one sign ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(names, one, trapped)), shares.fade_to(0.0), walker.fade_to(0.0), run_time=0.5)
    minus = equation("-", cfg.HYPE)
    cue(scene, t, beat_time(scene, 2) + 1.6)
    scene.play(FadeOut(plus[3], scale=1.6), run_time=0.4)
    scene.play(FadeIn(minus[3], scale=0.4), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) - 3.3)
    countdown(scene, [SIDE, -0.2, 0], 3)

    # --- 3. the curve breaks open ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    halves = []
    top = H.branch(1, FAR)
    for side in (1, -1):
        arm = VGroup(P.curve(top[120:] * [side, 1], cfg.HYPE, 7), P.curve(top[120::-1] * [side, 1], cfg.HYPE, 7))
        halves.append(arm)
    scene.play(FadeOut(closed), *[Create(piece.core) for arm in halves for piece in arm], *[FadeIn(piece[0]) for arm in halves for piece in arm], run_time=1.6)
    v = Knob(0.15)
    scale = 1.75
    left = SIDE - 2.7

    def grown() -> VGroup:
        """The two shares from one line; the gold piece is their difference, always 1."""
        x2, y2 = H.shares(v())
        out = length_bars([(x2, 0.35, cfg.XC), (y2, -0.7, cfg.YC)], left, scale, 0.58)
        gap = length_bars([(x2 - y2, -0.7, cfg.GOLD)], left + y2 * scale, scale, 0.58)
        gap[0].set_fill(opacity=0.22).set_stroke(cfg.GOLD, 4)
        return out.add(gap)
    walker2 = ghost(scene, lambda: P.dot(H.point(v()), cfg.WHITE, 0.14))
    meter = ghost(scene, grown)
    always = VGroup(txt("difference", cfg.FONT["body"], cfg.GOLD), eq("= 1", cfg.FONT["section"], cfg.GOLD)).arrange(RIGHT, buff=0.25).move_to([SIDE, -1.9, 0])
    scene.play(walker2.fade_to(1.0), meter.fade_to(1.0), FadeIn(always), run_time=0.5)
    play_in(scene, t, 4, v.to(walker2, FAR, rate_func=smooth), run_time=time_left(scene, t, 4) - 0.2)

    # --- 4. home, or not ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(meter.fade_to(0.0), FadeOut(always), walker2.fade_to(0.0), FadeIn(closed), run_time=0.5)
    first, second = equation("+", cfg.ELLI), equation("-", cfg.HYPE)
    home = VGroup(first.copy().scale(0.85), txt("comes home", cfg.FONT["section"], cfg.ELLI)).arrange(DOWN, buff=0.3).move_to([SIDE, 1.95, 0])
    away = VGroup(second.copy().scale(0.85), txt("never does", cfg.FONT["section"], cfg.HYPE)).arrange(DOWN, buff=0.3).move_to([SIDE, -1.65, 0])
    rest = VGroup(*[plus[i] for i in range(9) if i != 3], minus[3])
    u.value, v.value = 0.0, -FAR
    scene.play(FadeOut(rest), run_time=0.3)
    scene.play(FadeIn(home), FadeIn(away), walker.fade_to(1.0), walker2.fade_to(1.0), run_time=0.5)
    finish(scene, t, fill=lambda left_: [u.to(walker, 1.0 * TAU, rate_func=linear), v.to(walker2, FAR, rate_func=linear)])
