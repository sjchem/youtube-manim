"""Scene 05 — A fire and a river. A flat field: a flickering campfire (orange) and
a straight river (pale blue). A small walker strolls freely; the orange way to
the fire and the pale way straight across to the river change, and two bars
compare them. The rule: keep both equal. After a countdown the walker follows
it, the bars stay level, and a green trail grows: a parabola. The picture turns
into mathematics: fire → focus F, river → directrix, and e = distance to
F ÷ distance to the directrix, which reads 1.00 along the whole walk.
"""

from manim_scenes.conic_props import *

G = pm.FIRE
P = Plane([-4.2, 0.0, 0], 0.98, (-3.4, 4.9), (-3.9, 3.9), grid=False, names=False)
WALK = G.curve(1.0)
SIDE = 4.9


class Scene05FireRiver(Scene):
    def construct(self) -> None:
        play_scene(self)


def fire(clock: float) -> VGroup:
    """A small flickering campfire at the focus."""
    out = VGroup(halo(0.75, cfg.FOCUS, 6, 0.20))
    for w, h, color, k in ((0.23, 0.62, "#FF7A33", 7.0), (0.15, 0.44, "#FFB84D", 9.0), (0.08, 0.26, "#FFF0B8", 11.0)):
        tip = np.array([0.05 * np.sin(k * clock), h * (1 + 0.10 * np.sin(1.7 * k * clock)), 0])
        flame = VMobject(stroke_width=0, fill_color=color, fill_opacity=1)
        flame.set_points_smoothly([np.array([0, -0.12, 0]), np.array([w, 0.06, 0]), tip * 0.62 + np.array([w * 0.35, 0, 0]), tip,
                                   tip * 0.62 - np.array([w * 0.35, 0, 0]), np.array([-w, 0.06, 0]), np.array([0, -0.12, 0])])
        out.add(flame)
    logs = VGroup(*[Line([-0.25, -0.16, 0], [0.25, -0.08, 0], stroke_color="#8A5A3A", stroke_width=9).rotate(s, about_point=[0, -0.12, 0]) for s in (0.0, -0.32)])
    return out.add(logs).shift(P.p(G.curve(1).focus))


def river(clock: float) -> VGroup:
    """The river: its near bank is exactly the directrix."""
    x = WALK.directrix
    y0, y1 = P.y_range
    ys = np.linspace(y0, y1, 60)
    out = VGroup(Polygon(P.p(x - 0.9, y0), P.p(x, y0), P.p(x, y1), P.p(x - 0.9, y1), stroke_width=0, fill_color="#1E5E8C", fill_opacity=0.75))
    for k in range(3):
        pts = np.column_stack([x - 0.25 - 0.22 * k + 0.05 * np.sin(2.4 * ys - 2.2 * clock + 1.7 * k), ys])
        out.add(polyline(P.many(pts), "#8FD3FF", 2.6, 0.45))
    return out.add(Line(P.p(x, y0), P.p(x, y1), stroke_color=cfg.DIRECTRIX, stroke_width=5))


def bars(p) -> VGroup:
    """The two distances as bars from one starting line, same scale."""
    x0, k = SIDE - 2.35, 0.78
    out = VGroup()
    for value, y, color in ((WALK.to_focus(p), 1.75, cfg.FOCUS), (WALK.to_directrix(p), 0.55, cfg.DIRECTRIX)):
        w = max(value * k, 0.02)
        out.add(Rectangle(width=w, height=0.42, stroke_width=0, fill_color=color, fill_opacity=0.95).move_to([x0 + w / 2, y, 0]))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "A fire and a river")
    clock = ValueTracker(0.0)
    clock.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(clock)
    water = ghost(scene, lambda: river(clock.get_value()))
    camp = ghost(scene, lambda: fire(clock.get_value()))

    # --- 0. the field -------------------------------------------------------------------------------------------------------
    cue(scene, t, 3.6)
    scene.play(camp.fade_to(1.0), run_time=0.8)
    cue(scene, t, 5.8)
    scene.play(water.fade_to(1.0), run_time=0.8)

    # --- 1. two distances ------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    s = Knob(0.0)
    here = {"at": lambda: G.wander(s())}
    ways = ghost(scene, lambda: two_ways(P, here["at"](), WALK))
    scene.play(ways.fade_to(1.0), run_time=0.6)
    meter = ghost(scene, lambda: bars(here["at"]()))
    names = VGroup(txt("to the fire", cfg.FONT["small"], cfg.FOCUS).move_to([SIDE - 2.35, 2.32, 0], aligned_edge=LEFT),
                   txt("to the river", cfg.FONT["small"], cfg.DIRECTRIX).move_to([SIDE - 2.35, 1.12, 0], aligned_edge=LEFT))
    scene.play(s.to(ways, 0.25), run_time=2.2)
    scene.play(meter.fade_to(1.0), FadeIn(names), run_time=0.6)
    play_in(scene, t, 2, s.to(ways, 1.0, rate_func=smooth), run_time=time_left(scene, t, 2) - 0.2)

    # --- 2. keep them equal: predict ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    same = txt("always equal", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, -0.6, 0])
    cue(scene, t, beat_time(scene, 2) + 2.2)
    scene.play(FadeIn(same), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) - 3.5)
    countdown(scene, [SIDE, -2.2, 0], 3)

    # --- 3. the walk -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    lo, hi = 1.15, TAU - 1.15
    a = Knob(lo)
    done = Knob(lo)                       # how much of the walk has left a trail
    trail = ghost(scene, lambda: P.curve(np.array([WALK.point(v) for v in np.linspace(lo, max(done(), lo + 1e-3), 140)]), cfg.PARA, 7))
    scene.play(ways.fade_to(0.0), meter.fade_to(0.0), run_time=0.25)
    here["at"] = lambda: WALK.point(a())
    trail.alpha = 1.0
    scene.play(ways.fade_to(1.0), meter.fade_to(1.0), run_time=0.25)
    scene.play(a.to(ways, hi, rate_func=smooth), done.to(trail, hi, rate_func=smooth), run_time=max(time_left(scene, t, 4) - 1.6, 4.0))
    name = curve_name("parabola", [SIDE, -2.0, 0])
    play_in(scene, t, 4, FadeIn(name), run_time=0.6)

    # --- 4. the proper names ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(name), FadeOut(same), FadeOut(names), meter.fade_to(0.0), a.to(ways, 1.62), run_time=0.6)
    dot = focus_dot(P, WALK.focus)
    f_name = txt("focus", cfg.FONT["body"], cfg.FOCUS).next_to(P.p(WALK.focus), RIGHT, buff=0.35)
    line = directrix_line(P, WALK.directrix)
    d_name = txt("directrix", cfg.FONT["body"], cfg.DIRECTRIX).rotate(PI / 2).next_to(P.p(WALK.directrix, 1.9), LEFT, buff=0.25)
    scene.play(camp.fade_to(0.0), FadeIn(dot), FadeIn(f_name), run_time=0.7)
    cue(scene, t, beat_time(scene, 4) + 2.4)
    scene.play(water.fade_to(0.0), FadeIn(line), FadeIn(d_name), run_time=0.7)
    ratio = eq([r"e", "=", r"{\text{to the focus}", r"\over", r"\text{to the directrix}}"], cfg.FONT["section"], cfg.WHITE)
    paint(ratio, {2: cfg.FOCUS, 4: cfg.DIRECTRIX})
    fit_width(ratio, 5.4).move_to([SIDE, 1.9, 0])
    cue(scene, t, beat_time(scene, 4) + 5.2)
    scene.play(FadeIn(ratio[2:], shift=UP * 0.1), run_time=0.8)
    cue(scene, t, beat_time(scene, 5) - 4.2)
    word = txt("eccentricity", cfg.FONT["section"], cfg.GOLD).move_to([SIDE, 0.2, 0])
    scene.play(FadeIn(word), FadeIn(ratio[:2]), run_time=0.7)

    # --- 5. exactly one -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    number = ghost(scene, e_readout(lambda: WALK.ratio(here["at"]()), [SIDE - 1.6, -1.5, 0]))
    scene.play(number.fade_to(1.0), run_time=0.5)
    finish(scene, t, fill=lambda left: [a.to(ways, 4.6)])
