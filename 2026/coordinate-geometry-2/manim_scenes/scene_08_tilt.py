"""Scene 08 — Why the number is fixed. The ball's golden ring spreads into a level
sheet; where it meets the glass a pale straight line appears: the directrix.
Seen exactly from the side, P has two slides down to that same level: the
golden one along the cone (PT, equal to PF) and the pale one along the glass
(PM), with the same dashed drop. P travels and the ratio of the two bars
holds still. The angles α (axis, glass) and β (axis, side) appear, and
e = cos α / cos β. Then Part 2's double cone returns: the glass tilts, the
ball swells and shrinks, and e runs from 0 through 1 to above 1. Last, the
same e draws the fire-and-river curve beside the cone.
"""

from manim_scenes.conic_props import *

S, C = pm.SCOOP, pm.CONE
TILT = S.ellipse_tilt
F, RING, ED = S.focus(TILT), S.ring_height(TILT), S.directrix_u(TILT)
SIDE = 4.7


class Scene08Tilt(Scene):
    def construct(self) -> None:
        play_scene(self)


def line_point(w: float) -> np.ndarray:
    """A point of the directrix, w across the glass."""
    return S.in_space([(ED, w)], TILT)[0]


def live_ratio(value, at) -> Callable[[], VGroup]:
    def build() -> VGroup:
        word = txt("ratio", cfg.FONT["section"], cfg.WHITE).move_to(at, aligned_edge=LEFT)
        number = DecimalNumber(value(), num_decimal_places=2, font_size=72, color=cfg.ELLI).next_to(word, RIGHT, buff=0.35)
        return VGroup(word, number)
    return build


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "Why the number is fixed")
    stage = Stage(at=[-2.7, -3.1, 0], zoom=1.45, yaw=0.5, pitch=0.24, distance=26, sway=0.0)
    ball = TouchBall(lambda: S.ball(TILT), cfg.FOCUS)
    glass = Glass(S, TILT, lambda _t: (ED - 0.35, 1.85), 1.35, occlusion=(S, (0.0, S.height)))
    cut, ring = dandelin_cut(stage, S, TILT, cfg.ELLI), ring_curve(stage, S, RING)
    spread = Knob(0.0)

    def level():
        s = spread()
        r = S.k * RING
        x0, x1, z = -r - (1.0 + 0.35) * s, r + 0.35 * s, r + (1.35 - r) * s
        return [(x0, RING, -z), (x1, RING, -z), (x1, RING, z), (x0, RING, z)]
    sheet = hidden(Face(level, cfg.GOLD, 0.16, 0.6))
    sheet.bias = GLASS - 5
    line = hidden(on_top(Segment(line_point(-1.35), line_point(1.35), cfg.DIRECTRIX, 9, 1.0)))
    f_dot = spot(F, cfg.FOCUS, 0.12)
    back, front = Shell(S, False, nappes=(False, True)), Shell(S, True, nappes=(False, True))
    stage.add_body(back, ball, sheet, glass, front, line)
    stage.add_overlay(f_dot)
    show(scene, stage, 0.8)

    # --- 0. the river ---------------------------------------------------------------------------------------------------------
    cue(scene, t, 2.2)
    scene.play(stage.fade(sheet, 1.0), spread.to(stage, 1.0), run_time=2.0)
    cue(scene, t, 6.4)
    scene.play(stage.fade(line, 1.0), run_time=0.8)
    word = txt("directrix", cfg.FONT["section"], cfg.DIRECTRIX).move_to([SIDE, 0.6, 0])
    cue(scene, t, 9.4)
    play_in(scene, t, 1, FadeIn(word), run_time=0.6)

    # --- 1. from the side -------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    q = Knob(0.0)
    P = lambda: S.on_ellipse(TILT, q())
    T = lambda: S.down_the_side(P(), RING)
    M = lambda: line_point(P()[2])
    foot = lambda: np.array([P()[0], RING, P()[2]])
    cone_way, glass_way = way(P, T, cfg.GOLD, 9), way(P, M, cfg.DIRECTRIX, 9)
    drop = on_top(Segment(P, foot, cfg.WHITE, 5, 0.8, dashed=True))
    marks = [spot(P, cfg.WHITE, 0.12), named("P", P, (0.5, -0.2, 0)), spot(T, cfg.GOLD, 0.1), named("T", T, (0.42, -0.3, 0), cfg.GOLD),
             spot(M, cfg.DIRECTRIX, 0.1), named("M", M, (-0.35, -0.64, 0), cfg.DIRECTRIX)]
    hidden(cone_way, glass_way, drop, *marks)
    stage.add_body(cone_way, glass_way, drop)
    stage.add_overlay(*marks)
    scene.play(FadeOut(word), stage.fade(f_dot, 0.0), stage.fade(cut, 0.3), *stage.turn(yaw=0.0, pitch=0.0), stage.zoom_to(1.62), stage.glide([-2.5, -3.3, 0]), run_time=1.8)
    scene.play(*[stage.fade(m, 1.0) for m in marks[:2]], run_time=0.4)
    cue(scene, t, beat_time(scene, 1) + 5.6)
    scene.play(stage.fade(cone_way, 1.0), *[stage.fade(m, 1.0) for m in marks[2:4]], run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 7.6)
    scene.play(stage.fade(glass_way, 1.0), *[stage.fade(m, 1.0) for m in marks[4:]], run_time=0.8)

    # --- 2. same drop, same ratio --------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    x0 = SIDE - 2.3
    long = lambda: (np.linalg.norm(P() - T()), np.linalg.norm(P() - M()))
    meter = ghost(scene, lambda: length_bars([(long()[0], 1.5, cfg.GOLD), (long()[1], 0.3, cfg.DIRECTRIX)], x0, 1.5))
    names = VGroup(txt("along the cone", cfg.FONT["small"], cfg.GOLD).move_to([x0, 2.1, 0], aligned_edge=LEFT),
                   txt("along the glass", cfg.FONT["small"], cfg.DIRECTRIX).move_to([x0, 0.9, 0], aligned_edge=LEFT))
    ratio = ghost(scene, live_ratio(lambda: long()[0] / long()[1], [SIDE - 2.3, -1.2, 0]))
    scene.play(stage.fade(drop, 1.0), meter.fade_to(1.0), FadeIn(names), run_time=0.6)
    scene.play(ratio.fade_to(1.0), stage.fade(cut, 1.0), *stage.turn(yaw=0.42, pitch=0.2), run_time=1.1)
    play_in(scene, t, 3, q.to(stage, TAU, rate_func=smooth), run_time=time_left(scene, t, 3) - 0.1)

    # --- 3. two angles ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(meter.fade_to(0.0), ratio.fade_to(0.0), FadeOut(names), stage.fade(drop, 0.0), stage.fade(ball, 0.0), stage.fade(sheet, 0.0), stage.fade(cut, 0.0), stage.fade(ring, 0.0),
               stage.fade(back, 0.5), stage.fade(front, 0.5), *stage.turn(yaw=0.0, pitch=0.0), run_time=1.0)
    axis = hidden(on_top(Segment((0, 0, 0), (0, S.height, 0), cfg.WHITE, 5, 0.9, dashed=True)))
    stage.add_body(axis)
    formula = eq(["e", "=", r"{\cos\alpha", r"\over", r"\cos\beta}"], cfg.FONT["title"])
    paint(formula, {0: cfg.ELLI, 2: cfg.DIRECTRIX, 4: cfg.GOLD})
    formula = boxed(formula, buff=0.35).move_to([SIDE, 0.7, 0])
    scene.play(stage.fade(axis, 1.0), *[stage.fade(m, 0.0) for m in marks], run_time=0.4)
    crossing = stage.screen_point((*S.pivot, 0))
    tip = stage.screen_point((0, 0, 0))
    alpha = Arc(radius=1.15, start_angle=PI + TILT * DEG, angle=S.alpha(TILT) * DEG, arc_center=crossing, stroke_color=cfg.ANGLE, stroke_width=8)
    beta = Arc(radius=1.9, start_angle=PI / 2, angle=-S.beta * DEG, arc_center=tip, stroke_color=cfg.ANGLE, stroke_width=8)
    a_name = eq(r"\alpha", cfg.FONT["section"], cfg.ANGLE).move_to(crossing + 1.62 * np.array([np.cos(4.2), np.sin(4.2), 0]))
    b_name = eq(r"\beta", cfg.FONT["section"], cfg.ANGLE).move_to(tip + 2.35 * np.array([np.cos(PI / 2 - 0.19), np.sin(PI / 2 - 0.19), 0]))
    cue(scene, t, beat_time(scene, 3) + 5.2)
    scene.play(Create(alpha), FadeIn(a_name), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 8.2)
    scene.play(Create(beta), FadeIn(b_name), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 10.6)
    scene.play(FadeIn(formula), run_time=0.7)

    # --- 4. tilt and watch e ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.5, *[FadeOut(m) for m in (alpha, beta, a_name, b_name, formula)])
    stage = Stage(at=[-3.0, -0.3, 0], zoom=1.16, yaw=0.55, pitch=0.3, distance=26, sway=0.04)
    tilt = Knob(0.0)
    e = lambda: C.e(tilt())
    parts = cone_stage(stage, C, tilt, sheet_reach, lambda: hue(e()), depth=True)
    parts.glass.presence = parts.cut.presence = 1.0
    stage.add_body(TouchBall(lambda: C.ball(tilt()), cfg.FOCUS))
    show(scene, stage, 0.6)
    number = ghost(scene, e_readout(e, [SIDE - 1.65, 1.5, 0], size=96))
    scale = ghost(scene, e_scale(e, [SIDE, 0.0, 0]))
    scene.play(number.fade_to(1.0), scale.fade_to(1.0), run_time=0.5)
    kind = curve_name("circle", [SIDE, -1.9, 0])
    scene.play(FadeIn(kind), run_time=0.4)
    for name, angle, when, run in (("ellipse", C.tilt_for(0.6), 4.0, 1.6), ("parabola", C.parabola_tilt, 7.0, 1.7), ("hyperbola", C.hyperbola_tilt, 11.0, 1.8)):
        cue(scene, t, beat_time(scene, 4) + when)
        scene.play(FadeOut(kind), run_time=0.25)
        scene.play(tilt.to(stage, angle), run_time=run)
        kind = curve_name(name, [SIDE, -1.9, 0])
        scene.play(FadeIn(kind), run_time=0.35)

    # --- 5. the same story ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    field = Plane([3.6, -0.2, 0], 0.62, (-6.4, 6.0), (-5.0, 5.0), grid=False, names=False)
    walk = lambda: pm.FIRE.curve(max(e(), 0.05))
    view = ghost(scene, lambda: VGroup(directrix_line(field, walk().directrix), focal_curve(field, walk()), two_ways(field, walk().point(1.9), walk()),
                                       focus_dot(field, walk().focus)))
    scene.play(FadeOut(kind), number.fade_to(0.0), scale.fade_to(0.0), run_time=0.4)
    scene.play(view.fade_to(1.0), run_time=0.5)
    finish(scene, t, fill=lambda left: [tilt.to(stage, C.tilt_for(0.62), rate_func=smooth)])
