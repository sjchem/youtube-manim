"""Scene 22 — Throw something at the sky. Newton's cannon stands on a mountain so
high that it leaves the air behind. Four shots, each a computed flight under
one inverse-square pull, each a little faster: a golden circle, a cyan ellipse
with the planet at one focus, a green parabola and a magenta hyperbola; the
last two never come back. Then three real travellers, each round its own Sun:
the Earth (e ≈ 0.02), Halley's comet (0.97) and the 2017 visitor from another
star (1.2). Sizes are not to scale.
"""

from manim_scenes.conic_props import *

N = pm.CANNON
P = Plane([-3.0, 1.75, 0], 1.18, (-4.0, 4.3), (-4.75, 1.75), grid=False, names=False)
SIDE = 5.1


class Scene22Cannon(Scene):
    def construct(self) -> None:
        play_scene(self)


def planet() -> VGroup:
    """The planet, its thin air, the mountain and the cannon. The muzzle is at (0, 1)."""
    r = N.planet * P.unit
    c = P.p(0, 0)
    out = VGroup(halo(r * 1.35, "#6FC3FF", 6, 0.22).move_to(c), Circle(radius=r, stroke_color="#8FD3FF", stroke_width=3, fill_color="#1F6FB2", fill_opacity=1).move_to(c))
    for a, w, h in ((0.6, 0.62, 0.36), (2.5, 0.5, 0.44), (4.4, 0.66, 0.3)):
        out.add(Ellipse(width=w, height=h, stroke_width=0, fill_color="#4FA36B", fill_opacity=0.95).rotate(a).move_to(c + 0.5 * r * np.array([np.cos(a), np.sin(a), 0])))
    foot, top = P.p(0, N.planet * 0.97), P.p(0, 0.955)
    out.add(Polygon(foot + LEFT * 0.24, top + LEFT * 0.04, top + RIGHT * 0.04, foot + RIGHT * 0.24, stroke_width=0, fill_color="#B9A58A", fill_opacity=1))
    return out.add(RoundedRectangle(width=0.3, height=0.13, corner_radius=0.05, stroke_width=0, fill_color="#D5DEE6", fill_opacity=1).move_to(P.p(0, 1) + LEFT * 0.12))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "22", "Throw something at the sky")
    colors = [hue(e) for e in N.shots]
    spans = [N.period(N.shots[0]), N.period(N.shots[1]), 14.0, 9.0]
    paths = [N.flight(e, T, 0.01)[:, 1:] for e, T in zip(N.shots, spans)]
    gone = [Knob(0.0) for _ in paths]

    def shot(i: int) -> VGroup:
        k = max(int(gone[i]() * (len(paths[i]) - 1)), 1)
        out = P.curve(paths[i][:k + 1:4] if k > 8 else paths[i][:k + 1], colors[i], 6)
        x, y = paths[i][k]
        x0, x1, y0, y1 = P.window
        if x0 < x < x1 and y0 < y < y1:
            out.add(bead(P.p(x, y), cfg.WHITE, 0.12, 1.0))
        return out
    flights = [ghost(scene, lambda i=i: shot(i)) for i in range(4)]
    world = planet()
    scene.play(FadeIn(world), run_time=1.0)
    truth = note("not to scale", [6.3, -3.55, 0])
    scene.play(FadeIn(truth), run_time=0.4)
    labels = [VGroup(txt(k, cfg.FONT["section"], HUES[k]), txt(w, cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.18).move_to([SIDE, 1.6, 0])
              for k, w in zip(pm.TABLE.names, ("just the right speed", "faster", "just enough to escape", "faster still"))]

    # --- 0. a circle ------------------------------------------------------------------------------------------------------------------
    cue(scene, t, 6.4)
    fire = lambda i, secs, rate=linear: (flights[i].fade_to(1.0, rate_func=early(0.05)), gone[i].to(flights[i], 1.0, rate_func=rate))
    scene.play(FadeIn(labels[0]), run_time=0.5)
    play_in(scene, t, 1, *fire(0, 0), run_time=time_left(scene, t, 1) - 1.6)

    # --- 1. an ellipse -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(labels[0]), run_time=0.3)
    scene.play(FadeIn(labels[1]), run_time=0.4)
    play_in(scene, t, 2, *fire(1, 0), run_time=time_left(scene, t, 2) - 1.4)
    focus = focus_dot(P, (0, 0), cfg.FOCUS, 0.12)
    f_name = txt("focus", cfg.FONT["small"], cfg.FOCUS).move_to(P.p(0, -1.42))
    play_in(scene, t, 2, FadeIn(focus), FadeIn(f_name), run_time=0.6)

    # --- 2. escape --------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(labels[1]), FadeOut(f_name), run_time=0.3)
    scene.play(FadeIn(labels[2]), *fire(2, 0), run_time=4.4)
    cue(scene, t, beat_time(scene, 2) + 5.4)
    scene.play(FadeOut(labels[2]), run_time=0.3)
    scene.play(FadeIn(labels[3]), *fire(3, 0), run_time=3.6)

    # --- 3. three real travellers -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, truth, run_time=0.5)
    size = 1.75
    suns = []
    earth, halley = pm.Ellipse.fixed_a(size, N.earth), pm.Ellipse.fixed_a(2.15, N.halley)
    guest_a = 0.55
    guest = pm.Hyperbola(guest_a, guest_a * np.sqrt(N.oumuamua ** 2 - 1))
    runs = (pm.Hook(orbit=earth), pm.Hook(orbit=halley), pm.Hook(flyby=guest))
    planes = [Plane([x, 0.75, 0], 1.0, (-2.4, 2.4), (-2.3, 2.3), grid=False, names=False) for x in (-5.0, 0.0, 5.0)]
    planes[2] = Plane([6.3, 0.75, 0], 1.0, (-3.9, 0.6), (-2.3, 2.3), grid=False, names=False)
    curves = [planes[0].curve(earth.points(), hue(N.earth)), planes[1].curve(halley.points(400), hue(N.halley - 0.04)),
              planes[2].curve(guest.branch(-1, 3.4), hue(N.oumuamua))]
    centres = [(-earth.c, 0), (-halley.c, 0), guest.foci[0]]
    clock = Knob(0.0)
    movers = [lambda: runs[0].planet(0.16 * clock()), lambda: runs[1].planet(0.13 * clock() + 0.30), lambda: runs[2].comet(-3.4 + 0.85 * (clock() - 9.6))]
    names = ("the Earth", "Halley's comet", "2017 visitor")
    values = (rd.fixed(N.earth, 2), rd.fixed(N.halley, 2), rd.fixed(N.oumuamua, 1))
    tones = (cfg.CIRC, cfg.ELLI, cfg.HYPE)
    live_ = ghost(scene, lambda: VGroup(*[bead(planes[i].p(movers[i]()), cfg.WHITE, 0.12, 1.0) for i in range(len(suns)) if abs(movers[i]()[1]) < 2.3]))
    live_.alpha = 1.0
    for i, when in enumerate((0.7, 5.0, 8.6)):
        cue_drive(scene, t, beat_time(scene, 3) + when, clock, live_)
        sun = VGroup(halo(0.5, cfg.GOLD, 6, 0.3), Circle(radius=0.15, stroke_width=0, fill_color="#FFE9A8", fill_opacity=1)).move_to(planes[i].p(centres[i]))
        x = (-5.0, 0.0, 5.0)[i]
        row = VGroup(txt(names[i], cfg.FONT["body"], cfg.WHITE), eq(rf"e \approx {values[i]}", cfg.FONT["title"], tones[i])).arrange(DOWN, buff=0.22).move_to([x, -2.35, 0])
        scene.play(FadeIn(sun), Create(curves[i].core), FadeIn(curves[i][0]), FadeIn(row), clock.to(live_, clock() + 1.0, rate_func=linear), run_time=1.0)
        suns.append(sun)
    finish(scene, t, fill=lambda left: [clock.to(live_, clock() + left, rate_func=linear)])


def cue_drive(scene: Scene, t: float, when: float, clock: Knob, holder: Mobject) -> None:
    """Hold until ``when`` with the little orbits still running."""
    left = when - (float(scene.time) - t)
    if left > 0.1:
        scene.play(clock.to(holder, clock() + left, rate_func=linear), run_time=left)
