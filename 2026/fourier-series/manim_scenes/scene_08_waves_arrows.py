"""Scene 08 — Waves are arrows. A white wave morphs into an arrow. On a grid,
the arrow ``ARROW`` (3 across, 2 up) grows; a dashed drop to the across axis
leaves a green shadow of length 3 (``ARROW.project``). The tip then slides up
and down while the shadow does not change: across and up are perpendicular
(right-angle mark). Then waves: an indigo 1× wave and a gold 3× wave on one
graph; a scan line multiplies them point by point and draws their product
below; the product's lobes are shaded green above zero and red below, and a
dashed green level marks the average, ``product_average(1, 3)`` = 0 —
"perpendicular". A 3× wave times itself is never negative; its average is ½.
Then the opening sound (white) against a 2× wave: average 0, "no 2×
ingredient"; against a 3× wave: average 1/6 = half of the hidden size 1/3
(``CHORD.project``). Last, a projected 3D corner with three perpendicular axes (1×, 3×, 5×)
holds the sound as a point with coordinates 1, 1/3, 1/5: finding an
ingredient is reading a coordinate.
"""

from manim_scenes.lesson_flow import *

A = pm.ARROW
C = pm.CHORD
PL = Plane([-4.6, -2.45, 0], 1.25)
TOP = Graph([-5.9, 1.45, 0], x_unit=6.4, y_unit=0.9, x_range=(0, 1), y_range=(-1.25, 1.25), x_label="t")
BOT = Graph([-5.9, -1.95, 0], x_unit=6.4, y_unit=1.15, x_range=(0, 1), y_range=(-1.15, 1.15), x_label="t")
SIDE = np.array([4.0, 0.0, 0.0])


class Scene08WavesArrows(Scene):
    def construct(self) -> None:
        play_scene(self)


def sine(n: int):
    return lambda s: np.sin(TAU * n * np.asarray(s, dtype=float))


def product_run(scene: Scene, f, g, color_f: str, color_g: str, tag_f: str, tag_g: str, scan_time: float,
                upto_t=None) -> SimpleNamespace:
    """Draw f and g on TOP, scan across, draw f·g on BOT, then shade it and mark its average."""
    curve_f = TOP.curve(f, 0, 1, color_f, 5, samples=500)
    curve_g = TOP.curve(g, 0, 1, color_g, 5, samples=500)
    tags = VGroup(txt(tag_f, cfg.FONT["body"], color_f), txt("×", cfg.FONT["body"], cfg.MUTED),
                  txt(tag_g, cfg.FONT["body"], color_g)).arrange(RIGHT, buff=0.25).move_to(SIDE + UP * 2.3)
    scene.play(Create(curve_f), Create(curve_g), FadeIn(tags), run_time=1.0)
    s = ValueTracker(0.0)
    prod = lambda x: f(x) * g(x)
    trace = BOT.trace(prod, s.get_value, cfg.SUM, 5)
    scan = live(VGroup(), lambda: VGroup(
        Line(TOP.p(s.get_value(), 1.2), BOT.p(s.get_value(), -1.1), stroke_color=cfg.MUTED, stroke_width=2,
             stroke_opacity=0.6),
        glow_dot(TOP.p(s.get_value(), float(f(s.get_value()))), color_f, 0.07),
        glow_dot(TOP.p(s.get_value(), float(g(s.get_value()))), color_g, 0.07),
        glow_dot(BOT.p(s.get_value(), float(prod(s.get_value()))), cfg.SUM, 0.08)))
    scene.add(trace, scan)
    scene.play(s.animate(rate_func=linear).set_value(1.0), run_time=scan_time)
    freeze(trace, scan)
    scene.remove(scan)
    area = BOT.area(prod, 0, 1, cfg.GREEN, cfg.RED, 0.42)
    scene.play(FadeIn(area), run_time=0.6)
    return SimpleNamespace(curves=VGroup(curve_f, curve_g), tags=tags, trace=trace, area=area, prod=prod)


def average_mark(scene: Scene, value: float, words: str, color: str = cfg.AVERAGE) -> VGroup:
    level = BOT.hline(value, color, 4, 0.95)
    shown = size_tex(value)
    number = txt(shown, cfg.FONT["section"], color) if shown.lstrip("-").isdigit() else eq(shown, cfg.FONT["section"], color)
    label = VGroup(txt("average", cfg.FONT["small"], cfg.MUTED), number) \
        .arrange(RIGHT, buff=0.25).move_to(SIDE + DOWN * 0.95)
    verdict = txt(words, cfg.FONT["body"], color).next_to(label, DOWN, buff=0.4)
    scene.play(Create(level), FadeIn(label, shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(verdict, shift=UP * 0.1), run_time=0.5)
    return VGroup(level, label, verdict)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "Waves are arrows")

    # --- 0. a wave is an arrow ----------------------------------------------------------------------------------------
    wave_ = Graph([-3.0, 0.0, 0], x_unit=6.0, y_unit=1.2).curve(sine(2), 0, 1, cfg.SUM, 6)
    scene.play(Create(wave_), run_time=1.4)
    scene.wait(1.6)
    arrow_ = Arrow([-2.6, -1.2, 0], [2.6, 1.4, 0], buff=0, stroke_width=12, color=cfg.SUM, max_tip_length_to_length_ratio=0.12)
    play_in(scene, t, 1, ReplacementTransform(wave_, arrow_), run_time=1.4)

    # --- 1. an ordinary arrow and its shadow ---------------------------------------------------------------------------
    beat(scene, t, 1)
    grid = VGroup(*[Line(PL.p(x), PL.p(x + 3.6j), stroke_color=cfg.GRID, stroke_width=1.2, stroke_opacity=0.45)
                    for x in range(1, 5)],
                  *[Line(PL.p(y * 1j), PL.p(4.6 + y * 1j), stroke_color=cfg.GRID, stroke_width=1.2, stroke_opacity=0.45)
                    for y in range(1, 4)])
    axes = VGroup(Arrow(PL.p(0), PL.p(4.8), buff=0, stroke_width=4, color=cfg.MUTED, max_tip_length_to_length_ratio=0.04),
                  Arrow(PL.p(0), PL.p(3.8j), buff=0, stroke_width=4, color=cfg.MUTED, max_tip_length_to_length_ratio=0.05))
    names = VGroup(txt("across", cfg.FONT["small"], cfg.MUTED).next_to(PL.p(4.8), DOWN, buff=0.2),
                   txt("up", cfg.FONT["small"], cfg.MUTED).next_to(PL.p(3.8j), LEFT, buff=0.2))
    ticks = VGroup(*[txt(str(k), 30, cfg.MUTED).next_to(PL.p(k), DOWN, buff=0.15) for k in range(1, 5)],
                   *[txt(str(k), 30, cfg.MUTED).next_to(PL.p(k * 1j), LEFT, buff=0.15) for k in range(1, 4)])
    scene.play(FadeOut(arrow_), FadeIn(grid), FadeIn(axes), FadeIn(names), FadeIn(ticks), run_time=0.8)
    up = ValueTracker(float(A.up))
    tip = lambda: PL.p(A.across + 1j * up.get_value())
    vec = VecArrow(PL.p(0), tip, cfg.SUM, width=0.1)
    scene.add(vec)
    coords = eq_chip(rf"({A.across},\ {A.up})", cfg.SUM, cfg.FONT["body"]).next_to(tip(), UR, buff=0.15)
    scene.play(vec.grow_in(), FadeIn(coords), run_time=1.0)
    scene.wait(1.0)
    drop = live(VMobject(), lambda: dashed_path(tip(), PL.p(A.across), cfg.MUTED, 3, 0.8))
    shadow = VecArrow(PL.p(0), PL.p(A.project((1, 0))), cfg.AVERAGE, width=0.12)
    scene.add(drop)
    scene.play(Create(drop), run_time=0.6)
    scene.add(shadow)
    scene.play(shadow.grow_in(), run_time=0.9)
    value = VGroup(txt("across part", cfg.FONT["body"], cfg.MUTED), txt(fx(A.project((1, 0))), cfg.FONT["title"], cfg.AVERAGE)) \
        .arrange(RIGHT, buff=0.35).move_to(SIDE + UP * 1.4)
    play_in(scene, t, 2, FadeIn(value, shift=UP * 0.1), run_time=0.6)

    # --- 2. perpendicular: up never changes across ------------------------------------------------------------------------
    beat(scene, t, 2)
    corner = VGroup(Line(PL.p(A.across - 0.22), PL.p(A.across - 0.22 + 0.22j), stroke_color=cfg.ANGLE, stroke_width=4),
                    Line(PL.p(A.across - 0.22 + 0.22j), PL.p(A.across + 0.22j), stroke_color=cfg.ANGLE, stroke_width=4))
    perp = VGroup(txt("across ⟂ up", cfg.FONT["section"], cfg.ANGLE),
                  txt("moving up never", cfg.FONT["small"], cfg.WHITE),
                  txt("changes across", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.22).move_to(SIDE + DOWN * 0.8)
    scene.play(FadeOut(coords), Create(corner), FadeIn(perp[0]), run_time=0.7)
    scene.play(up.animate.set_value(A.up + 1.0), FadeIn(perp[1:]), run_time=1.6)
    scene.play(up.animate.set_value(A.up - 1.2), run_time=1.8)
    play_in(scene, t, 3, up.animate.set_value(float(A.up)), run_time=1.2)

    # --- 3. waves: multiply point by point, then average ----------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.6)
    frame = VGroup(TOP.axes, BOT.axes, BOT.names, TOP.names,
                   txt("product", cfg.FONT["small"], cfg.SUM).next_to(BOT.p(0, 1.15), RIGHT, buff=0.2))
    recipe = VGroup(txt("multiply point by point,", cfg.FONT["small"], cfg.MUTED),
                    txt("then average", cfg.FONT["small"], cfg.AVERAGE)).arrange(DOWN, buff=0.15).move_to(SIDE + UP * 1.1)
    scene.play(FadeIn(frame), FadeIn(recipe), run_time=0.6)
    run = product_run(scene, sine(1), sine(3), cfg.H1, cfg.H3, "1×", "3×", 4.6)
    beat(scene, t, 4)

    # --- 4. equal amounts above and below: perpendicular ---------------------------------------------------------------
    mark = average_mark(scene, pm.product_average(1, 3), "perpendicular!")
    scene.play(run.area.animate(rate_func=there_and_back).set_fill(opacity=0.75), run_time=1.0)
    beat(scene, t, 5)

    # --- 5. a wave times itself: one half -----------------------------------------------------------------------------
    scene.play(*[FadeOut(m) for m in (run.curves, run.tags, run.trace, run.area, mark)], run_time=0.5)
    run = product_run(scene, sine(3), sine(3), cfg.H3, cfg.H3, "3×", "3×", 2.8)
    mark = average_mark(scene, pm.product_average(3, 3), "never negative", cfg.AVERAGE)
    beat(scene, t, 6)

    # --- 6. test the opening sound ------------------------------------------------------------------------------------
    sound = lambda s: C.wave(s)
    scene.play(*[FadeOut(m) for m in (run.curves, run.tags, run.trace, run.area, mark)], run_time=0.45)
    run = product_run(scene, sound, sine(2), cfg.SUM, cfg.H2, "sound", "2×", 2.4)
    mark = average_mark(scene, C.project(2), "no 2× ingredient", cfg.MISS)
    scene.wait(0.6)
    scene.play(*[FadeOut(m) for m in (run.curves, run.tags, run.trace, run.area, mark)], run_time=0.45)
    run = product_run(scene, sound, sine(3), cfg.SUM, cfg.H3, "sound", "3×", 2.4)
    mark = average_mark(scene, C.project(3), "half of the hidden size", cfg.AVERAGE)
    half = eq_chip(rf"{size_tex(C.project(3))} = \tfrac12 \times {size_tex(C.size_of(3))}", cfg.H3,
                   cfg.FONT["body"]).move_to(SIDE + DOWN * 2.95)
    play_in(scene, t, 7, FadeIn(half, shift=UP * 0.1), run_time=0.6)

    # --- 7. each harmonic is a direction ------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.6)
    # Project actual orthogonal axes and one point in their shared 3D space.
    space = Stage(at=[-3.75, -0.75, 0], yaw=-0.69, pitch=0.44, distance=24)
    project = space.screen_point
    axis_length = 3.7
    axes = np.eye(3)
    origin = project(ORIGIN)
    corner_axes = VGroup()
    directions = (1, 3, 5)
    for n, axis, label_side in zip(directions, axes, (DOWN, UP, DOWN)):
        end = project(axis * axis_length)
        arrow = Arrow(origin, end, buff=0, stroke_width=5, color=cfg.harmonic_color(n),
                      max_tip_length_to_length_ratio=0.07)
        tag = txt(f"{n}× direction", cfg.FONT["small"], cfg.harmonic_color(n)).next_to(end, label_side, buff=0.18)
        corner_axes.add(VGroup(arrow, tag))

    floor_size = axis_length * 0.85
    floor = Polygon(*[project(p) for p in ([0, 0, 0], [floor_size, 0, 0],
                                           [floor_size, 0, floor_size], [0, 0, floor_size])],
                    stroke_color=cfg.MUTED, stroke_width=1.5, stroke_opacity=0.28,
                    fill_color=cfg.SKY, fill_opacity=0.07)
    coordinates = 3.05 * np.array([C.size_of(n) for n in directions])
    x, y, z = coordinates
    foot, corner, point = map(project, ([x, 0, 0], [x, 0, z], [x, y, z]))
    edges = VGroup(dashed_path(foot, corner, cfg.H5, 4, .85), dashed_path(corner, point, cfg.H3, 4, .85))
    vector = Arrow(origin, point, buff=0.04, stroke_width=5, color=cfg.SUM, max_tip_length_to_length_ratio=0.08)
    dot_ = glow_dot(point, cfg.SUM, 0.12)
    sound_name = txt("the mix", cfg.FONT["body"], cfg.SUM).next_to(dot_, UR, buff=0.24)
    coords = VGroup(*[eq(size_tex(C.size_of(n)), cfg.FONT["section"], cfg.harmonic_color(n)) for n in directions])
    coords.arrange(RIGHT, buff=0.6)
    coord_row = VGroup(txt("coordinates:", cfg.FONT["body"], cfg.MUTED), coords).arrange(RIGHT, buff=0.4) \
        .move_to(SIDE + UP * 1.9)
    scene.play(FadeIn(floor), LaggedStart(*[FadeIn(m) for m in corner_axes], lag_ratio=0.2), run_time=1.2)
    scene.play(Create(edges), GrowArrow(vector), FadeIn(dot_, scale=1.5), FadeIn(sound_name), run_time=1.2)
    scene.play(FadeIn(coord_row, shift=UP * 0.1), run_time=0.6)
    reading = result_label("ingredient = coordinate", cfg.AVERAGE, cfg.FONT["section"]).move_to(SIDE + DOWN * 3.05)
    scene.play(FadeIn(reading, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [Indicate(dot_, color=cfg.SUM, scale_factor=1.3)])
