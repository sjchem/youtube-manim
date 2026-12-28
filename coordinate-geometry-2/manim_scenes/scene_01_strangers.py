"""Scene 01 — Four strangers. Four small living pictures appear one after another:
a planet runs round its star (equal areas in equal times), signals fall into a
dish and meet at its focus, a comet swings past the star with its tail
pointing away, and a raindrop spreads rings on a pond. The objects fade and
only four glowing curves stay: ellipse (cyan), parabola (green), hyperbola
(magenta, first one piece, then its second piece) and circle (gold). A grey
double cone rises between them, and the same four colours light up as cuts
on it. The cone moves to the left of the question "How can four different
curves be one family?" before the title card.
"""

from manim_scenes.conic_props import *

H = pm.HOOK
AT = {"ellipse": (-4.7, 2.0), "parabola": (4.7, 2.0), "hyperbola": (-4.7, -2.0), "circle": (4.7, -2.0)}
E = Plane([*AT["ellipse"], 0], 1.0, (-2.7, 2.7), (-1.85, 1.85), grid=False, names=False)
D = Plane([AT["parabola"][0] - 2.0, AT["parabola"][1], 0], 1.0, (-0.3, 4.4), (-1.7, 1.7), grid=False, names=False)
B = Plane([*AT["hyperbola"], 0], 1.0, (-2.8, 2.8), (-1.75, 1.75), grid=False, names=False)
O = Plane([*AT["circle"], 0], 1.0, (-2.4, 2.4), (-1.8, 1.8), grid=False, names=False)
MIRROR = pm.Dish(p=H.dish_p, rim=1.7, start=4.3, rays=5)


class Scene01Strangers(Scene):
    def construct(self) -> None:
        play_scene(self)


def star(point, size: float = 0.2) -> VGroup:
    return VGroup(halo(size * 3.4, cfg.GOLD, 6, 0.26), Circle(radius=size, stroke_width=0, fill_color="#FFE9A8", fill_opacity=1)).move_to(point)


def orbit_view(clock: float) -> VGroup:
    p = E.p(H.planet(0.13 * clock))
    tail = glow_path([np.array([E.p(H.planet(0.13 * (clock - s))) for s in np.linspace(0, 1.6, 24)])], cfg.ELLI, 4, True, 0.7)
    return VGroup(star(E.p(H.orbit.foci[0])), tail, bead(p, "#4FA3FF", 0.17, 1.0))


def dish_view(clock: float) -> VGroup:
    out = VGroup()
    ys = np.linspace(-1.35, 1.35, 6)
    whole = MIRROR.start + MIRROR.p
    for shift in (0.0, 0.5):
        s = whole * ((clock * 0.32 + shift) % 1.0)
        for y in ys:
            trail = np.array([D.p(MIRROR.front(y, max(s - b, 0))) for b in np.linspace(0, 0.75, 9)])
            out.add(polyline(trail, cfg.WHITE, 3.4, 0.55), Dot(trail[0], radius=0.055, color=cfg.WHITE))
    return out.add(glow_dot(D.p(MIRROR.p, 0), cfg.FOCUS, 0.11))


def comet_view(clock: float) -> VGroup:
    m = ((clock - 4.4) * 0.95 % 5.4) - 2.7
    p = np.array(H.comet(m))
    sun = np.array(H.flyby.foci[0])
    away = (p - sun) / np.linalg.norm(p - sun)
    side = np.array([-away[1], away[0]])
    size = 1.25 / (0.8 + 0.35 * np.linalg.norm(p - sun))
    out = VGroup(star(B.p(sun), 0.17))
    if abs(p[1]) < 1.7:
        for w, op in ((0.20, 0.16), (0.11, 0.30)):
            out.add(Polygon(B.p(p + side * w * 0.4), B.p(p + away * size + side * w), B.p(p + away * size - side * w), B.p(p - side * w * 0.4),
                            stroke_width=0, fill_color="#BFE7FF", fill_opacity=op))
        out.add(glow_dot(B.p(p), "#DFF4FF", 0.1))
    return out


def pond_view(clock: float) -> VGroup:
    out = VGroup()
    for k in range(3):
        u = (clock * 0.38 + k / 3) % 1.0
        out.add(Circle(radius=max(1.75 * u, 0.02), stroke_color="#8FD3FF", stroke_width=5 * (1 - u) + 1, stroke_opacity=0.85 * (1 - u) ** 0.7).move_to(O.p(0, 0)))
    return out.add(glow_dot(O.p(0, 0), "#BFE7FF", 0.06))


def shapes() -> dict[str, VGroup]:
    """The bare curves, exactly where the pictures drew them."""
    dish_y = np.linspace(-1.7, 1.7, 90)
    t = np.linspace(0, TAU, 160)
    return {"ellipse": E.curve(H.orbit.points(), cfg.ELLI), "parabola": D.curve(np.column_stack([MIRROR.x(dish_y), dish_y]), cfg.PARA),
            "hyperbola": B.curve(H.flyby.branch(-1, 2.0), cfg.HYPE), "circle": O.curve(H.ring * np.column_stack([np.cos(t), np.sin(t)]), cfg.CIRC)}


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    clock = ValueTracker(0.0)
    clock.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(clock)
    now = clock.get_value

    # --- 0. four living pictures ----------------------------------------------------------------------------------------
    curves = shapes()
    views = {}
    for kind, view, when in (("ellipse", orbit_view, 0.2), ("parabola", dish_view, 2.2), ("hyperbola", comet_view, 4.6), ("circle", pond_view, 8.0)):
        views[kind] = ghost(scene, lambda view=view: view(now()))
        cue(scene, t, when)
        extra = [] if kind == "circle" else [Create(curves[kind].core, rate_func=smooth), FadeIn(curves[kind][0])]
        scene.play(views[kind].fade_to(1.0), *extra, run_time=1.3)

    # --- 1. only the curves ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.wait(0.6)
    scene.play(*[v.fade_to(0.0) for v in views.values()], FadeIn(curves["circle"]), run_time=1.6)
    stop(*views.values())
    scene.remove(*views.values())
    label_at_ = {"ellipse": (-4.7, 0.05 + 2.0), "parabola": (5.0, 2.0), "hyperbola": (-4.7 + 0.9, -2.0), "circle": (4.7, -2.0)}
    labels = {k: txt(k, cfg.FONT["body"], HUES[k]).move_to([*label_at_[k], 0]) for k in curves}
    for kind, when in (("ellipse", 5.2), ("parabola", 6.2), ("hyperbola", 7.2), ("circle", 8.3)):
        cue(scene, t, beat_time(scene, 1) + when)
        scene.play(FadeIn(labels[kind]), run_time=0.5)

    # --- 2. strangers --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    cue(scene, t, beat_time(scene, 2) + 1.4)
    pulse = lambda k: curves[k].core.animate(rate_func=there_and_back).set_stroke(width=14)
    scene.play(pulse("ellipse"), pulse("circle"), run_time=1.2)
    scene.play(pulse("parabola"), run_time=1.0)
    second = B.curve(H.flyby.branch(1, 2.0), cfg.HYPE)
    scene.play(FadeOut(labels["hyperbola"]), run_time=0.3)
    play_in(scene, t, 3, Create(second.core), FadeIn(second[0]), run_time=1.2)
    curves["hyperbola"].add(second)

    # --- 3. all four in one cone ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    C = pm.CONE
    stage = Stage(at=[0, 0.0, 0], zoom=1.12, yaw=-0.9, pitch=0.34, distance=26, spin=0.10)
    stage.add_body(Shell(C, False), Shell(C, True))
    cuts = {k: hidden(Cut(C, tilt, HUES[k], 0.0)) for k, tilt in zip(C.names, C.tilts)}
    stage.add_body(*cuts.values())
    rest = VGroup(labels["ellipse"], labels["parabola"], labels["circle"])
    show(scene, stage, 1.2, FadeOut(rest))
    cue(scene, t, beat_time(scene, 3) + 3.6)
    for kind in ("circle", "ellipse", "parabola", "hyperbola"):
        scene.play(stage.fade(cuts[kind], 1.0), pulse(kind) if kind != "hyperbola" else Indicate(second.core, color=cfg.HYPE, scale_factor=1.0), run_time=0.9)

    # --- 4. the question --------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    question = VGroup(txt("How can four different", cfg.FONT["title"], cfg.WHITE),
                      txt("curves be one family?", cfg.FONT["title"], cfg.GOLD)).arrange(DOWN, buff=0.25)
    fit_width(question, 6.6).move_to([3.55, 0.15, 0])
    scene.play(*[FadeOut(c) for c in curves.values()], run_time=0.35)
    play_in(scene, t, 5, stage.glide([-3.45, 0, 0]),
            FadeIn(question, shift=UP * 0.12, rate_func=late(0.67)), run_time=1.4)

    # --- 5. title ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.7, FadeOut(question))
    title = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.35, 0])
    series = txt(f"{cfg.CHANNEL} · {cfg.PROJECT_PART}", cfg.FONT["small"], cfg.MUTED).next_to(title, DOWN, buff=0.45)
    scene.play(FadeIn(title, scale=1.04), run_time=1.2)
    scene.play(FadeIn(series, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda rest: [title.animate(rate_func=there_and_back).scale(1.025)])
