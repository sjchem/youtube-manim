"""Scene 03 — A spark in the dark. Hertz (portrait) and his bench: a big spark gap
on the left, a small receiver ring on the right. Ordinary light (gold arcs) and
ultraviolet (pale violet arcs) spread from the big spark; the receiver sparks
well. A sheet of glass slides in: only the gold arcs pass, and the small spark
grows weak. Then Hallwachs's zinc plate: the leaves of an electroscope stand
apart, ultraviolet falls on the plate, electrons leave, and the leaves fall.
"""

from manim_scenes.photo_props import *

BIG = np.array([-4.55, 0.3, 0.0])
RING = np.array([4.3, 0.3, 0.0])
GAP = RING + LEFT * 1.25
GLASS_X = 0.15
BRASS = "#D8AC63"
INSULATOR = "#52738F"

class Scene03SparkInTheDark(Scene):
    def construct(self) -> None:
        play_scene(self)


def arcs(stage: Stage, t: float, color: str, stop: float, phase: float = 0.0) -> VGroup:
    """A section of each spreading wavefront, projected with the apparatus."""
    out = VGroup()
    span = 7.4
    for k in range(6):
        r = ((t * 2.4 + phase + k * span / 6) % span) + 0.5
        if BIG[0] + r > stop:
            continue
        fade = min((r - 0.5) / 0.6, 1.0) * max(1 - r / (span + 1.2), 0.15)
        half = min(0.42, 1.4 / r)
        a = np.linspace(-half, half, 35)
        front = BIG + r * np.column_stack([np.cos(a), np.sin(a), np.zeros_like(a)])
        screen = stage.project(front)[0]
        out.add(polyline(screen, color, 12, 0.14 * fade), polyline(screen, color, 3.8, 0.85 * fade))
    return out


def bench() -> Stage:
    """A mounted spark gap and a split wire receiver on an optical bench."""
    stage = Stage(at=[0, 0.35, 0], zoom=1.04, yaw=0.25, pitch=0.31, distance=24)
    stage.add_body(Block((0, -1.88, 0), (11.8, 0.29, 2.85), "#283D50", edge="#47637A"))
    stage.add_body(Block((GLASS_X, -1.59, 0), (0.34, 0.29, 2.30), "#425C70"))
    for x in (BIG[0], RING[0]):
        stage.add_body(Drum((x, -1.64, 0), 0.55, 0.095, INSULATOR, axis=UP))
    stage.add_body(Drum((BIG[0], -0.99, 0), 0.115, 0.57, BRASS, axis=UP))
    support = BIG[0] - 0.62
    stage.add_body(Drum((support, -0.13, -0.38), 0.13, 1.60, INSULATOR, axis=UP))
    bracket = np.array([BIG[0] - 0.31, 1.40, -0.19])
    span = np.array([0.62, 0, 0.38])
    stage.add_body(Drum(bracket, 0.085, np.linalg.norm(span) / 2, BRASS, axis=span))
    stage.add_body(Drum((BIG[0], 1.25, 0), 0.09, 0.19, BRASS, axis=UP))
    for sign in (-1, 1):
        stage.add_body(Ball(BIG + sign * UP * 0.55, 0.29, BRASS, layers=18))
    stage.add_body(Drum((RING[0], -1.29, 0), 0.10, 0.31, INSULATOR, axis=UP))
    angles = np.linspace(np.pi + 0.14, 3 * np.pi - 0.14, 85)
    loop = RING + 1.25 * np.column_stack([np.cos(angles), np.sin(angles), np.zeros_like(angles)])
    stage.add_body(Curve(loop, "#744E2F", width=10, glow=False))
    stage.add_body(Curve(loop, BRASS, width=4.4, glow=False, bias=0.015))
    for end in (loop[0], loop[-1]):
        stage.add_body(Ball(end, 0.12, BRASS, layers=14))
    return stage


def electroscope(spread: Knob) -> Stage:
    """The zinc disk is connected to two gold leaves inside a glass enclosure."""
    stage = Stage(at=[-1.45, -1.63, 0], zoom=1.16, yaw=0.33, pitch=0.29, distance=21)
    stage.add_body(GlassTube(0.92, 0.99, upright=True))
    stage.add_body(Drum((0, -0.97, 0), 1.04, 0.12, "#314A60", axis=UP))
    stage.add_body(Drum((0, 0.93, 0), 1.02, 0.065, "#46647A", axis=UP))
    stage.add_body(Drum((0, 0.80, 0), 0.075, 0.47, BRASS, axis=UP))
    stage.add_body(Drum((0, 1.27, 0), 1.28, 0.085, "#A4BDCE", axis=UP, rim=cfg.ICE_BLUE))

    def leaf(sign: int) -> np.ndarray:
        angle = sign * spread() / 2
        corners = np.array([[-0.037, 0, -0.14], [0.037, 0, 0.14],
                            [0.07, -0.84, 0.16], [-0.04, -0.84, -0.16]])
        return corners @ mu.rotation_about(OUT, angle).T + [sign * 0.035, 0.33, 0]

    for sign in (-1, 1):
        stage.add_body(Face(lambda sign=sign: leaf(sign), BRASS, 0.96, 0.9))
    return stage


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "A spark in the dark")
    clock = Clock(scene)

    # --- 0. Hertz ---------------------------------------------------------------------------------------------------------
    face = portrait("hertz", "Heinrich Hertz", "1887", 3.1, [-4.9, -0.1, 0])
    cue(scene, t, 2.2)
    scene.play(FadeIn(face), run_time=1.0)
    wave = ghost(scene, lambda: VGroup(*[polyline([[x, 0.7 * np.sin(2.6 * (x - 2.2 * clock())) * min((x + 1.6) / 1.2, 1, (6.6 - x) / 1.2), 0]
                                                   for x in np.linspace(-1.6, 6.6, 90)], cfg.WAVE, w, o) for w, o in ((20, 0.14), (6, 1.0))]))
    says = txt("light is a wave", cfg.FONT["section"], cfg.WAVE).move_to([2.5, -1.7, 0])
    cue(scene, t, 6.0)
    scene.play(wave.fade_to(1.0), FadeIn(says), run_time=0.9)
    cue(scene, t, beat_time(scene, 1) - 0.6)
    scene.play(FadeOut(face), FadeOut(says), wave.fade_to(0.0), run_time=0.5)

    # --- 1. two sparks and a sheet of glass ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    parts = bench()
    project = parts.screen_point
    small = Knob(1.0)
    inserted = Knob(0.0)
    pane = parts.add_body(Block(lambda: [GLASS_X, 0.16 + 1.1 * (1 - inserted()), 0],
                                (0.19, 3.22, 2.24), "#6DB8D9", opacity=0.23, edge=cfg.ICE_BLUE))
    hidden(pane)
    stop = lambda: GLASS_X - 0.1 if inserted() > 0.8 else GAP[0] - 0.1
    tick = lambda: int(clock() * 13)
    ordinary = lambda: arcs(parts, clock(), cfg.GOLD, GAP[0] - 0.1, 0.55)
    ultra = lambda: arcs(parts, clock(), cfg.UV, stop())

    def sparks() -> VGroup:
        out = VGroup(spark(project(BIG + UP * 0.27), project(BIG + DOWN * 0.27), tick(), jitter=0.23, width=5.5))
        if small() > 0.6 or tick() % 7 == 0:
            out.add(spark(project(GAP + UP * 0.10), project(GAP + DOWN * 0.10), tick(),
                          strands=2, jitter=0.12 * small(), width=1.5 + 4 * small(), seed=5))
            out.add(halo(0.25 + 0.75 * small(), cfg.UV, 5, 0.10 + 0.16 * small()).move_to(project(GAP)))
        return out

    show(scene, parts, 0.7)
    light, uv, fire = ghost(scene, ordinary, ultra, sparks)
    scene.play(light.fade_to(1.0), uv.fade_to(1.0), fire.fade_to(1.0), run_time=0.6)
    big_name = txt("big spark", cfg.FONT["small"], cfg.WHITE).move_to([-4.65, -3.18, 0])
    small_name = txt("receiver", cfg.FONT["small"], cfg.WHITE).move_to([4.65, -3.18, 0])
    scene.play(FadeIn(big_name), FadeIn(small_name), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 8.0)
    pane_name = txt("glass", cfg.FONT["small"], cfg.ICE_BLUE).move_to([0.1, -3.18, 0])
    scene.play(parts.fade(pane, 1.0), inserted.to(parts, 1.0), run_time=0.9)
    play_in(scene, t, 2, small.to(fire, 0.25), FadeIn(pane_name), run_time=0.9)

    # --- 2. ultraviolet ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    a = txt("ordinary light passes", cfg.FONT["small"], cfg.GOLD).move_to([2.6, 3.3, 0])
    b = txt("ultraviolet stops", cfg.FONT["small"], cfg.UV).move_to([-2.4, 3.3, 0])
    scene.play(FadeIn(a), run_time=0.6)
    cue(scene, t, beat_time(scene, 2) + 2.6)
    scene.play(FadeIn(b), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) - 0.6)
    scene.play(light.fade_to(0.0), uv.fade_to(0.0), fire.fade_to(0.0), parts.fade(parts, 0.0), *[FadeOut(m) for m in (pane_name, big_name, small_name, a, b)], run_time=0.55)

    # --- 3. Hallwachs's plate -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    spread = Knob(1.15)
    left = Knob(0.0)         # share of the extra electrons already gone
    scope = electroscope(spread)
    name = VGroup(txt("Wilhelm Hallwachs", cfg.FONT["label"], cfg.WHITE), txt("1888", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.12).move_to([4.9, 2.2, 0])
    count = 10
    spots = np.column_stack([np.linspace(-1.07, 1.07, count), np.full(count, 1.45), 0.24 * np.cos(np.arange(count) * 2.4)])

    def charges() -> VGroup:
        out = VGroup()
        for k, spot in enumerate(spots):
            go = np.clip(left() * (count + 3) - ((k * 7) % count), 0, 3) / 3
            p = scope.screen_point([spot[0] * (1 + 0.8 * go), spot[1] + 2.5 * go, spot[2]])
            dim = 1 - go ** 3
            out.add(dots([p], cfg.ELECTRON, 0.24, 0.12 * dim), dots([p], cfg.ELECTRON, 0.10, dim),
                    Line(p + LEFT * 0.052, p + RIGHT * 0.052, stroke_color=cfg.BG, stroke_width=3.6, stroke_opacity=dim))
        return out
    extra = ghost(scene, charges)
    show(scene, scope, 0.8, FadeIn(name))
    scene.bring_to_front(extra)
    cue(scene, t, beat_time(scene, 3) + 3.0)
    scene.play(extra.fade_to(1.0), run_time=0.8)
    zinc = txt("zinc plate", cfg.FONT["small"], cfg.ICE_BLUE).move_to([-4.3, -0.05, 0])
    scene.play(FadeIn(zinc), run_time=0.4)
    source = np.array([-3.7, 3.55, 0.3])
    direction = mu.unit(np.array([0, 1.39, 0]) - source)
    housing = scope.add_body(Drum(source - direction * 0.29, 0.21, 0.29, "#546E86", axis=direction))
    lens = scope.add_body(Drum(source, 0.17, 0.025, cfg.UV, axis=direction))
    hidden(housing, lens)
    lamp = scope.screen_point(source)
    hits = [scope.screen_point((x, 1.39, z)) for x, z in ((-0.8, -0.16), (-0.3, 0.25), (0.36, -0.06), (0.88, 0.04))]
    rays = ghost(scene, lambda: VGroup(*[_ray(lamp, hit, clock(), k) for k, hit in enumerate(hits)]))
    uv_name = txt("ultraviolet", cfg.FONT["small"], cfg.UV).move_to([-3.1, 3.55, 0])
    cue(scene, t, beat_time(scene, 3) + 5.2)
    scene.play(rays.fade_to(1.0), scope.fade(housing, 1.0), scope.fade(lens, 1.0), FadeIn(uv_name), run_time=0.6)
    scene.play(left.to(extra, 1.0, rate_func=linear), spread.to(scope, 0.12, rate_func=linear), run_time=time_left(scene, t, 4) - 0.1)

    # --- 4. the name -------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    effect = VGroup(txt("light in,", cfg.FONT["section"], cfg.UV), txt("electrons out", cfg.FONT["section"], cfg.ELECTRON)).arrange(DOWN, buff=0.18).move_to([4.9, 0.1, 0])
    scene.play(FadeIn(effect, shift=UP * 0.1), run_time=0.8)
    title = boxed(txt("photoelectric effect", cfg.FONT["body"], cfg.GOLD)).move_to([4.7, -1.8, 0])
    cue(scene, t, beat_time(scene, 4) + 3.0)
    scene.play(FadeIn(title), run_time=0.7)
    finish(scene, t, fill=lambda s: [title.animate(rate_func=there_and_back).scale(1.05)])


def _ray(a, b, t: float, k: int) -> VGroup:
    """A wavy ultraviolet ray from the lamp to the plate, its ripples moving down it."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    d = b - a
    n = np.linalg.norm(d)
    side = np.array([-d[1], d[0], 0]) / n
    s = np.linspace(0, 1, 70)
    pts = a + d * s[:, None] + side * (0.10 * np.sin(2 * np.pi * (s * n * 1.7 - 1.6 * t + 0.2 * k)))[:, None]
    return VGroup(polyline(pts, cfg.UV, 11, 0.12), polyline(pts, cfg.UV, 3.6, 0.85))
