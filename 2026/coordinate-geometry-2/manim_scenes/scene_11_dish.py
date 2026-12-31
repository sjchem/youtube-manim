"""Scene 11 — How a dish listens. Ten parallel white rays arrive from the right
and stop at a green mirror; a countdown asks where they go. One ray shows its
equal angles either side of the dashed normal, then all of them bounce and
every one passes through the orange focus. A flat wavefront of pulses folds up
and reaches the focus in the same instant. Why: each way to the focus is as
long as the way straight on to the directrix, so every total is the same. The
curve spins into a real 3D dish with rays falling in from all round.
"""

from dataclasses import replace

from manim_scenes.conic_props import *

M = pm.DISH
P = Plane([-4.9, 0.0, 0], 1.0, (-1.9, 6.2), (-3.5, 3.5), grid=False, names=False)
SIDE = 4.75
YS = M.heights
MIRROR_Y = np.linspace(-M.rim, M.rim, 120)
WHOLE = M.path_length(0.0)


class Scene11Dish(Scene):
    def construct(self) -> None:
        play_scene(self)


def ray(y: float, s: float) -> np.ndarray:
    """A ray's path after a distance s, as model points."""
    leg = M.start - float(M.x(y))
    pts = [(M.start, y)]
    if s > leg:
        pts.append((float(M.x(y)), y))
    return np.array([*pts, M.front(y, s)])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "How a dish listens")
    mirror = P.curve(np.column_stack([M.x(MIRROR_Y), MIRROR_Y]), cfg.PARA, 9, clip=False)
    scene.play(Create(mirror.core), FadeIn(mirror[0]), run_time=0.9)

    # --- 0. where will they go? -----------------------------------------------------------------------------------------------
    s = Knob(0.0)
    bent = Knob(0.0)          # 0: rays stop at the mirror, 1: they travel on
    limit = lambda y: s() if bent() else min(s(), M.start - float(M.x(y)))
    rays = ghost(scene, lambda: VGroup(*[polyline(P.many(ray(y, max(limit(y), 1e-3))), cfg.WHITE, 4.5, 0.85) for y in YS],
                                       dots(P.many(np.array([M.front(y, limit(y)) for y in YS])), cfg.WHITE, 0.08)))
    cue(scene, t, 2.4)
    scene.play(rays.fade_to(1.0), run_time=0.3)
    scene.play(s.to(rays, M.start, rate_func=linear), run_time=3.4)
    ask = txt("where will they go?", cfg.FONT["body"], cfg.WHITE).move_to([SIDE, 0.9, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) - 3.3)
    countdown(scene, [SIDE, -0.5, 0], 3)

    # --- 1. equal angles --------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    y1 = float(YS[-2])
    hit = np.array([float(M.x(y1)), y1])
    normal = np.array([1.0, -y1 / (2 * M.p)])
    normal /= np.linalg.norm(normal)
    a_n = np.arctan2(normal[1], normal[0])
    out = M.bounce(y1)
    a_o = np.arctan2(out[1], out[0])
    guide = P.seg(hit, hit + 1.7 * normal, cfg.ANGLE, 4, dashed=9)
    arcs = VGroup(Arc(radius=0.9, start_angle=a_n, angle=-a_n, arc_center=P.p(hit), stroke_color=cfg.ANGLE, stroke_width=7),
                  Arc(radius=0.75, start_angle=a_o, angle=a_n - a_o, arc_center=P.p(hit), stroke_color=cfg.ANGLE, stroke_width=7))
    one = P.seg(hit, M.front(y1, WHOLE), cfg.WHITE, 5)
    scene.play(FadeOut(ask), rays.fade_to(0.35), FadeIn(guide), run_time=0.5)
    scene.play(Create(one), run_time=0.8)
    equal = txt("equal angles", cfg.FONT["body"], cfg.ANGLE).move_to([SIDE, 0.9, 0])
    scene.play(Create(arcs[0]), Create(arcs[1]), FadeIn(equal), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 4.8)
    scene.play(FadeOut(VGroup(guide, arcs, one, equal)), rays.fade_to(1.0), run_time=0.4)
    bent.value = 1.0
    scene.play(s.to(rays, WHOLE, rate_func=linear), run_time=1.8)
    focus = focus_dot(P, (M.p, 0), cfg.FOCUS, 0.15)
    f_name = txt("focus", cfg.FONT["section"], cfg.FOCUS).move_to([SIDE, 0.9, 0])
    play_in(scene, t, 2, FadeIn(focus), FadeIn(f_name), run_time=0.7)

    # --- 2. at the same moment -----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(rays.fade_to(0.0), FadeOut(f_name), run_time=0.4)
    w = Knob(0.0)
    fine = np.linspace(YS[0], YS[-1], 41)

    def wave() -> VGroup:
        """The wavefront: every pulse has travelled the same distance."""
        now = P.many(np.array([M.front(y, w()) for y in fine]))
        faint_rays = VGroup(*[polyline(P.many(ray(y, max(w(), 1e-3))), cfg.WHITE, 2.4, 0.25) for y in YS])
        return VGroup(faint_rays, polyline(now, cfg.CYAN, 6, 0.9), glowing_dots(np.array([P.p(M.front(y, w())) for y in YS]), cfg.WHITE, 0.08))
    front = ghost(scene, wave)
    scene.play(front.fade_to(1.0), run_time=0.3)
    scene.play(w.to(front, WHOLE, rate_func=linear), run_time=4.2)
    ring = Circle(radius=0.2, stroke_color=cfg.FOCUS, stroke_width=8).move_to(P.p(M.p, 0))
    together = txt("all together", cfg.FONT["section"], cfg.WHITE).move_to([SIDE, 0.9, 0])
    play_in(scene, t, 3, ring.animate.scale(5).set_stroke(opacity=0), FadeIn(together), run_time=0.8)
    scene.remove(ring)

    # --- 3. why --------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    line = directrix_line(P, -M.p)
    scene.play(front.fade_to(0.0), FadeOut(together), FadeIn(line), run_time=0.5)
    fold = Knob(1.0)          # 1: the way to the focus, 0: straight on to the directrix
    shown = [YS[k] for k in (1, 3, 6, 8)]

    def unfolded() -> VGroup:
        out = VGroup()
        for y in shown:
            x = float(M.x(y))
            tip = np.array([M.p, 0.0]) - np.array([x, y])
            back = np.array([-1.0, 0.0])
            length = np.linalg.norm(tip)
            a0, a1 = np.arctan2(tip[1], tip[0]), np.arctan2(back[1], back[0])
            if y > 0:
                a1 -= TAU
            a = a1 + (a0 - a1) * fold()
            end = np.array([x, y]) + length * np.array([np.cos(a), np.sin(a)])
            out.add(P.seg((M.start, y), (x, y), cfg.WHITE, 4.5, opacity=0.8), P.seg((x, y), end, cfg.FOCUS, 7), P.dot(end, cfg.FOCUS, 0.08))
        return out
    view = ghost(scene, unfolded)
    scene.play(view.fade_to(1.0), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) + 2.8)
    scene.play(fold.to(view, 0.0), run_time=2.4)
    total = VGroup(txt("every path:", cfg.FONT["body"], cfg.WHITE), txt("same total length", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.18).move_to([SIDE, 0.9, 0])
    cue(scene, t, beat_time(scene, 3) + 8.4)
    scene.play(FadeIn(total), run_time=0.6)
    play_in(scene, t, 4, fold.to(view, 1.0), run_time=2.0)

    # --- 4. a real dish -----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    turn = Knob(0.02)
    stage = Stage(at=[-2.6, -1.9, 0], zoom=1.16, yaw=0.5, pitch=0.35, distance=26, spin=0.12)
    # the axis of the dish points up in the model: (x along the axis) → height
    r = np.linspace(0.02, M.rim, 9)

    def bowl() -> np.ndarray:
        a = np.linspace(0, TAU * turn(), 41)
        rr, aa = np.meshgrid(r, a, indexing="ij")
        return np.stack([rr * np.cos(aa), rr ** 2 / (4 * M.p), rr * np.sin(aa)], axis=-1)
    dish = stage.add_body(Mesh(bowl, cfg.PARA, width=2.4, opacity=0.75, bins=2))
    dish.bias = BACK
    curve3 = np.column_stack([MIRROR_Y, M.x(MIRROR_Y), 0 * MIRROR_Y])
    stage.add_body(Curve(curve3, cfg.PARA, width=6, bias=BACK + 1))
    v = Knob(0.0)
    where = [(y, a) for y in (1.0, 2.0, 3.0) for a in np.arange(6) * TAU / 6 + y]
    # a taller sky than the flat picture, same mirror
    tall = replace(M, start=4.6)

    def pulses() -> np.ndarray:
        out = []
        for shift in (0.0, 1 / 3, 2 / 3):
            d = ((v() + shift) % 1.0) * (tall.start + tall.p)
            for y, a in where:
                x, rad = tall.front(y, d)
                out.append((rad * np.cos(a), x, rad * np.sin(a)))
        return np.array(out)
    drops = stage.add_body(Dots(pulses, cfg.WHITE, radius=0.06))
    drops.bias = TOP
    hot = stage.add_overlay(spot((0, M.p, 0), cfg.FOCUS, 0.17))
    hidden(drops, hot)
    show(scene, stage, 0.5)
    scene.play(turn.to(stage, 1.0), run_time=2.0)
    names = VGroup(*[txt(w_, cfg.FONT["body"], cfg.WHITE) for w_ in ("satellite dish", "radio telescope", "car headlight")]).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([SIDE + 0.2, 0.4, 0])
    scene.play(stage.fade(drops, 1.0), stage.fade(hot, 1.0), v.to(stage, 0.45, rate_func=linear), run_time=1.4)
    for name in names:
        scene.play(FadeIn(name, shift=LEFT * 0.1), v.to(stage, v() + 0.45, rate_func=linear), run_time=1.35)
    # the headlight: the same paths, run backwards
    finish(scene, t, stage, drift=0.1, fill=lambda left: [v.to(stage, v() - 0.32 * left, rate_func=linear)])
