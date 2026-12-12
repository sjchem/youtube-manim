"""Scene 20 — A rotating point, its 3D helix, and two wave projections.
The circle and shadows lead; Euler's identity names the half turn afterward.
Adding one is animated as a step from -1 to zero. No exponential product
calculation is needed to follow the scene.
"""

from manim_scenes.lesson_flow import *
from fractions import Fraction
from typing import Callable

from manim_scenes.stage3d import Ball, Body, Segment, Stage, Tag

E = pm.EULER
CENTER = np.array([-3.4, -0.35, 0.0])
UNIT = 2.05
PANEL_X = 4.0
TURN = 2 * pm.PI
K, RAD = 0.62, 1.3                     # stage scale: θ per unit along the axis, radius of the helix
END_ON, OBLIQUE, SIDE, ABOVE = (-PI / 2, 0.0), (-0.62, 0.28), (0.0, 0.0), (0.0, PI / 2)


class Scene20EulerIdentity(Scene):
    def construct(self) -> None:
        play_scene(self)


def make_plane() -> ComplexPlane:
    return ComplexPlane(CENTER, UNIT, (-1.45, 1.45), (-1.45, 1.45), ticks=(1,), i_ticks=(1,))


def world(theta: float) -> np.ndarray:
    """Stage coordinates of the helix point: θ along x, Im up, Re toward the top-view's up (−z)."""
    th, re, im = pm.helix(theta)
    return np.array([(th - PI) * K, RAD * im, -RAD * re])


class Curve(Body):
    """A polyline through 3D points given by a function (a growing helix)."""

    def __init__(self, points: Callable[[], np.ndarray], color: str, width: float = 6.0, opacity: float = 1.0) -> None:
        super().__init__()
        self.points, self.opacity = points, opacity
        self.line = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
        self.mob = VGroup(self.line)

    def place(self, stage: Stage, R: np.ndarray, visibility: float) -> None:
        pts = np.asarray(self.points(), dtype=float)
        if len(pts) < 2:
            pts = np.vstack([pts, pts + 1e-4])
        screen, _, depth = stage.project(pts, R)
        self.line.set_points_as_corners(screen)
        self.depth_key = float(depth.mean())
        self.line.set_stroke(opacity=self.opacity * visibility)


def ipi(f: Fraction) -> str:
    return rf"i\pi/{f.denominator}" if f.numerator == 1 else rf"i{f.numerator}\pi/{f.denominator}"


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "20", "One turn, two waves")
    plane = make_plane()
    theta = ValueTracker(0.0)

    # --- 0. e^{iθ} runs round the circle --------------------------------------------------------------------------------------
    circle = plane.circle(1.0, cfg.UNIT, 3, 0.5)
    runner = plane.arrow(lambda: cmath.exp(1j * theta.get_value()), cfg.ZVEC)
    arc = angle_arc(plane, 0.0, lambda: max(theta.get_value(), 1e-3), radius=0.45, color=cfg.ANGLE, width=6)
    head = txt("one rotating point", cfg.FONT["body"], cfg.ZVEC).move_to([PANEL_X, 1.3, 0])
    rad = readout(r"\theta =", theta.get_value, 2, "rad", cfg.ANGLE, size=44).move_to([PANEL_X, -0.3, 0])
    scene.play(FadeIn(plane.group), Create(circle), run_time=1.0)
    scene.add(runner, arc)
    scene.play(runner.grow_in(), FadeIn(head), FadeIn(rad), run_time=0.9)
    play_in(scene, t, 1, theta.animate(rate_func=linear).set_value(TURN), run_time=6.5)

    # --- 1. the helix: one rotation, two waves --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    for m in (runner, arc):
        m.clear_updaters()
    rad.clear_updaters()
    scene.play(FadeOut(VGroup(plane.group, circle, runner, arc, head, rad)), run_time=0.7)
    lift = ValueTracker(0.0)
    stage = Stage(at=[-3.3, -0.2, 0], zoom=1.35, yaw=END_ON[0], pitch=END_ON[1], distance=40)
    x0, x1 = world(0)[0], world(TURN)[0]
    stage.add_body(Segment([x0, 0, 0], [x1 + 0.5, 0, 0], cfg.WHITE, 3, 0.7),
                   Segment([x0, 0, RAD + 0.35], [x0, 0, -RAD - 0.35], cfg.REAL, 4, 0.9),
                   Segment([x0, -RAD - 0.35, 0], [x0, RAD + 0.35, 0], cfg.IMAG, 4, 0.9),
                   Curve(lambda: np.array([[x0, RAD * np.sin(s), -RAD * np.cos(s)] for s in np.linspace(0, TURN, 90)]),
                         cfg.UNIT, 2, 0.4),
                   Curve(lambda: np.array([world(s) for s in np.linspace(0, max(lift.get_value(), 1e-3), 160)]),
                         cfg.ZVEC, 6, 1.0),
                   Ball(lambda: world(lift.get_value()), 0.13, cfg.ZVEC))
    section = Curve(lambda: np.array([[world(lift.get_value())[0], RAD * np.sin(s), -RAD * np.cos(s)]
                                      for s in np.linspace(0, TURN, 90)]), cfg.UNIT, 2, 0.3)
    spoke = Segment(lambda: np.array([world(lift.get_value())[0], 0., 0.]),
                    lambda: world(lift.get_value()), cfg.ZVEC, 3, 0.65)
    section.presence = spoke.presence = 0.0
    section.keep_in_frame = spoke.keep_in_frame = True
    stage.add_body(section, spoke)
    im_tag = Tag(txt("Im", cfg.FONT["small"], cfg.IMAG), [x0, RAD + 0.65, 0])
    re_tag = Tag(txt("Re", cfg.FONT["small"], cfg.REAL), [x0, 0, -RAD - 0.7])
    th_tag = Tag(eq(r"\theta", cfg.FONT["body"], cfg.WHITE), [x1 + 0.85, 0, 0])
    th_tag.presence = 0.0
    stage.add_overlay(th_tag, re_tag, im_tag)
    early = dict(rate_func=lambda a: min(1.0, 3 * a))
    late = dict(rate_func=lambda a: max(0.0, 3 * a - 2))
    side = eq(r"\text{from the side: }\sin\theta", cfg.FONT["body"], cfg.IMAG).move_to([PANEL_X, 0.9, 0])
    above = eq(r"\text{from above: }\cos\theta", cfg.FONT["body"], cfg.REAL).move_to([PANEL_X, -0.4, 0])
    waves = txt("one rotation, two waves", cfg.FONT["small"], cfg.RESULT).move_to([PANEL_X, -1.8, 0])
    show(scene, stage, 0.8)
    scene.play(lift.animate(rate_func=linear).set_value(PI / 2), run_time=1.0)
    scene.play(lift.animate(rate_func=linear).set_value(TURN), *stage.turn(yaw=OBLIQUE[0], pitch=OBLIQUE[1]),
               stage.fade(th_tag, 1.0, **late), stage.fade(section, 1.0), stage.fade(spoke, 1.0), run_time=2.8)
    scene.play(*stage.turn(yaw=SIDE[0], pitch=SIDE[1]), stage.fade(re_tag, 0.0, **early), stage.fade(section, 0.0, **early), stage.fade(spoke, 0.0, **early), run_time=1.8)
    scene.play(FadeIn(side, shift=UP * 0.1), run_time=0.7)
    scene.wait(0.8)
    scene.play(*stage.turn(yaw=ABOVE[0], pitch=ABOVE[1]), stage.fade(im_tag, 0.0, **early), stage.fade(re_tag, 1.0, **late),
               run_time=2.0)
    scene.play(FadeIn(above, shift=UP * 0.1), run_time=0.7)
    scene.wait(0.6)
    play_in(scene, t, 2, *stage.turn(yaw=OBLIQUE[0], pitch=OBLIQUE[1]), FadeIn(waves),
            stage.fade(im_tag, 1.0, **late), run_time=1.6)

    # --- 2. stop at π: e^{iπ} = −1 -----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.7, FadeOut(VGroup(side, above, waves)))
    theta.set_value(0.0)
    runner = plane.arrow(lambda: cmath.exp(1j * theta.get_value()), cfg.ZVEC)
    arc = angle_arc(plane, 0.0, lambda: max(theta.get_value(), 1e-3), radius=0.45, color=cfg.ANGLE, width=6)
    pi_tag = eq(r"\pi", cfg.FONT["body"], cfg.ANGLE).move_to(plane.p(0.42j) + UP * 0.22)
    minus = plane.dot(-1, cfg.OUT, 0.13)
    m_tag = eq(ctex(-1), cfg.FONT["body"], cfg.OUT).next_to(plane.p(-1), DL, buff=0.12)
    result = boxed(eq(r"e^{i\pi} = -1", cfg.FONT["title"], cfg.RESULT)).move_to([PANEL_X, 1.2, 0])
    scene.play(FadeIn(plane.group), Create(circle), run_time=0.8)
    scene.add(runner, arc)
    scene.play(runner.grow_in(), run_time=0.6)
    scene.play(theta.animate.set_value(pm.PI), run_time=2.2)
    scene.play(FadeIn(minus, scale=1.4), FadeIn(m_tag), FadeIn(pi_tag), run_time=0.7)
    play_in(scene, t, 3, FadeIn(result, scale=1.05), run_time=1.0)

    # --- 3. e^{iπ} + 1 = 0 ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    identity = eq([r"e", r"^{", r"i", r"\pi", r"}", r"+", r"1", r"=", r"0"], cfg.FONT["hero"], cfg.WHITE)
    paint(identity, {0: cfg.ZVEC, 2: cfg.IMAG, 3: cfg.ANGLE, 6: cfg.REAL, 8: cfg.WHITE})
    identity.move_to([PANEL_X, 0.9, 0])
    five = VGroup(*[eq_chip(s, c, cfg.FONT["body"]) for s, c in
                    ((r"e", cfg.ZVEC), (r"i", cfg.IMAG), (r"\pi", cfg.ANGLE), (r"1", cfg.REAL), (r"0", cfg.WHITE))])
    five.arrange(RIGHT, buff=0.3).move_to([PANEL_X, -0.75, 0])
    scene.play(FadeOut(result), run_time=0.5)
    scene.play(Write(identity), run_time=1.6)
    scene.wait(0.8)
    play_in(scene, t, 4, LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in five], lag_ratio=0.3), run_time=1.8)

    # --- 4. Adding one means one step right, from -1 to zero.
    beat(scene, t, 4)
    freeze(runner, arc)
    scene.play(FadeOut(VGroup(five, runner, arc, pi_tag)), run_time=0.4)
    step = Arrow(plane.p(-1), plane.p(0), buff=0, color=cfg.OUT, stroke_width=6)
    plus = eq("+1", cfg.FONT["body"], cfg.OUT).next_to(step, DOWN, buff=0.35)
    zero = plane.dot(0, cfg.OUT, 0.13)
    endpoint = minus.copy()
    scene.add(endpoint)
    scene.play(Create(step), FadeIn(plus), run_time=1.0)
    scene.play(endpoint.animate.move_to(plane.p(0)), run_time=1.6)
    scene.play(FadeIn(zero), run_time=0.5)

    beat(scene, t, 5)
    half = txt("half a turn, then one step right", cfg.FONT["small"], cfg.RESULT).move_to([PANEL_X, -1.3, 0])
    fit_width(half, 6.3)
    scene.play(FadeIn(half), run_time=0.8)
    finish(scene,t,fill=lambda s:[Indicate(identity,color=cfg.RESULT,scale_factor=1.02)])
