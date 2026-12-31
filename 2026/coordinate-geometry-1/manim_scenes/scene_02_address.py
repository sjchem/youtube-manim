"""Scene 02 — An address for every point. A fly wanders over a dark ceiling,
its trail fading behind it ("a legend, probably"). It stops. A speech chip says
"over there!" and is crossed out: which "there"? An origin lights up, the
x-axis runs out both ways, then the y-axis, and a grid spreads from the origin.
The fly now has an address: a blue arrow of three steps across, a green arrow
of two steps up, and the label (3, 2). It flies left to (−4, 1) and then down
to (−2, −2), and each time the two arrows and the live address follow. Last,
"geometry" and "algebra" slide together over 1637, Descartes and Fermat.
"""

from manim_scenes.lesson_flow import *

A = pm.ADDRESS
P = Plane([0, -0.1, 0], 1.0, (-7, 7), (-3, 3), x_ticks=(-4, -2, 3), y_ticks=(), names=True)


def wander(u: float) -> np.ndarray:
    """The fly's walk for u in 0..1: a loose loop that ends exactly at its first address."""
    end = P.p(A.fly)
    ease = (1 - u) ** 1.5
    return end + ease * np.array([-7.2 + 2.2 * np.sin(5.0 * u), 2.6 * np.sin(8.5 * u + 0.4) - 1.8, 0])


class Scene02Address(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "An address for every point")

    # --- 0. a fly on the ceiling -------------------------------------------------------------------------------------
    walk = Knob(0.0)
    boards = VGroup(*[Line([-8.4, y, 0], [8.4, y, 0], stroke_color=cfg.WOOD, stroke_width=2, stroke_opacity=0.35) for y in np.arange(-4.2, 4.6, 0.84)])
    pos = {"p": lambda: wander(walk())}

    def draw_fly() -> VGroup:
        here = pos["p"]()
        bug = fly(ORIGIN, 1.15, np.sin(60 * walk() + 9 * scene.time))
        ahead = pos["p"]() if walk() >= 1 else wander(min(walk() + 0.01, 1.0))
        d = ahead - here
        if np.linalg.norm(d) > 1e-6:
            draw_fly.angle = float(np.arctan2(d[1], d[0]))
        return bug.rotate(draw_fly.angle, about_point=ORIGIN).shift(here)

    draw_fly.angle = 0.0
    trail = LiveDraw(lambda: VGroup(*[Line(wander(max(walk() - 0.018 * (k + 1), 0)), wander(max(walk() - 0.018 * k, 0)) + RIGHT * 1e-4, stroke_color=cfg.MUTED,
                                           stroke_width=4, stroke_opacity=0.5 * (1 - k / 16)) for k in range(16)]), alpha=0.0)
    bug = LiveDraw(draw_fly, alpha=0.0)
    scene.add(trail, bug)
    legend = note("a legend, probably").move_to([-5.6, -3.4, 0])
    scene.play(FadeIn(boards), bug.fade_to(1.0), trail.fade_to(1.0), FadeIn(legend), run_time=0.8)
    play_in(scene, t, 1, walk.to(bug, 1.0, rate_func=linear), run_time=8.6)

    # --- 1. "over there" is not an address ---------------------------------------------------------------------------
    beat(scene, t, 1)
    there = chip("over there!", cfg.WHITE, cfg.FONT["body"]).move_to([-3.4, 0.6, 0])
    scene.play(trail.fade_to(0.0), FadeIn(there, shift=RIGHT * 0.2), run_time=0.7)
    scene.wait(1.6)
    cross = strike(there.label)
    play_in(scene, t, 2, Create(cross), run_time=0.6)

    # --- 2. origin, axes, grid ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    stop(trail)
    scene.remove(trail)
    scene.play(FadeOut(there), FadeOut(cross), FadeOut(legend), boards.animate.set_stroke(opacity=0.1), run_time=0.5)
    origin = P.dot((0, 0), cfg.WHITE, 0.12)
    tag = txt("origin", cfg.FONT["small"], cfg.WHITE).next_to(P.p(0, 0), DL, buff=0.2)
    scene.play(FadeIn(origin, scale=2), FadeIn(tag), run_time=0.8)
    scene.wait(0.6)
    halves = [Line(P.p(0, 0), P.p(x, 0), stroke_color=cfg.XC, stroke_width=5) for x in (-7, 7)]
    ups = [Line(P.p(0, 0), P.p(0, y), stroke_color=cfg.YC, stroke_width=5) for y in (-3, 3)]
    scene.play(*[Create(h) for h in halves], run_time=1.2)
    scene.play(FadeIn(P.names[0]), run_time=0.3)
    scene.play(*[Create(h) for h in ups], run_time=1.0)
    scene.play(FadeIn(P.names[1]), run_time=0.3)
    grid = VGroup(*sorted(P.grid, key=lambda m: abs(m.get_center()[0]) + abs(m.get_center()[1])))
    play_in(scene, t, 3, LaggedStart(*[Create(g) for g in grid], lag_ratio=0.05), FadeOut(boards), FadeOut(tag),
            FadeIn(P.axes), run_time=1.8)
    scene.remove(*halves, *ups)
    scene.bring_to_front(bug)

    # --- 3. three across, two up -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    at = SimpleNamespace(x=Knob(A.fly[0]), y=Knob(A.fly[1]))
    gx, gy = Knob(0.0), Knob(0.0)

    def path() -> VGroup:
        x, y = at.x() * gx(), at.y() * gy()
        out = VGroup()
        if abs(x) > 0.05:
            out.add(Arrow(P.p(0, 0), P.p(x, 0), buff=0, stroke_color=cfg.XC, stroke_width=9, tip_length=0.28, max_tip_length_to_length_ratio=0.4))
        if abs(y) > 0.05:
            out.add(Arrow(P.p(x, 0), P.p(x, y), buff=0, stroke_color=cfg.YC, stroke_width=9, tip_length=0.28, max_tip_length_to_length_ratio=0.4))
        return out

    arrows = LiveDraw(path)
    scene.add(arrows)
    scene.bring_to_front(bug)
    three = txt("3 across", cfg.FONT["small"], cfg.XC).next_to(P.p(1.5, 0), DOWN, buff=0.3)
    two = txt("2 up", cfg.FONT["small"], cfg.YC).next_to(P.p(3, 1), RIGHT, buff=0.25)
    scene.play(gx.to(arrows, 1.0), run_time=1.1)
    scene.play(FadeIn(three), run_time=0.4)
    scene.play(gy.to(arrows, 1.0), run_time=0.9)
    scene.play(FadeIn(two), run_time=0.4)
    label = P.tag(A.fly, side=UP, size=cfg.FONT["section"], buff=0.42)
    play_in(scene, t, 4, FadeIn(label, scale=1.2), run_time=0.6)

    # --- 4. negative addresses ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(three), FadeOut(two), FadeOut(label), run_time=0.35)
    pos["p"] = lambda: P.p(at.x(), at.y())
    live_tag = LiveDraw(coord_tag(P, lambda: (at.x(), at.y()), side=UP, size=50, buff=0.42), alpha=0.0)
    scene.add(live_tag)
    scene.play(live_tag.fade_to(1.0), run_time=0.3)
    draw_fly.angle = np.pi
    scene.play(at.x.to(bug, A.left[0]), at.y.to(bug, A.left[1]), run_time=2.0)
    scene.wait(1.7)
    draw_fly.angle = -1.0
    play_in(scene, t, 5, at.x.to(bug, A.down[0]), at.y.to(bug, A.down[1]), run_time=1.6)

    # --- 5. 1637: one language ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stop(arrows, live_tag, bug)
    scene.play(FadeOut(arrows), FadeOut(live_tag), FadeOut(bug), FadeOut(origin), run_time=0.5)
    year = txt(str(A.year), 96, cfg.GOLD).move_to([0, 1.7, 0])
    names = txt("René Descartes  ·  Pierre de Fermat", cfg.FONT["body"], cfg.WHITE).move_to([0, 0.55, 0])
    back = panel(12.4, 5.2, cfg.GOLD, 0.95).move_to([0, 0.15, 0])
    scene.play(FadeIn(back), FadeIn(year, scale=0.9), run_time=0.8)
    scene.play(FadeIn(names, shift=UP * 0.1), run_time=0.7)
    geo = chip("geometry", cfg.CIRC, cfg.FONT["section"]).move_to([-4.2, -1.3, 0])
    alg = chip("algebra", cfg.LINE, cfg.FONT["section"]).move_to([4.2, -1.3, 0])
    scene.play(FadeIn(geo), FadeIn(alg), run_time=0.8)
    gap = 0.12
    w = geo.width + alg.width + gap
    finish(scene, t, fill=lambda left: [geo.animate(rate_func=early(0.45)).move_to([-w / 2 + geo.width / 2, -1.3, 0]),
                                        alg.animate(rate_func=early(0.45)).move_to([w / 2 - alg.width / 2, -1.3, 0])])
