"""Scene 03 — A clock and its shadow. An indigo arrow turns steadily on its
circle (one clock, ``Clock(1, 1)``). A dashed projector carries the tip's
height across to a graph, where time slides past and the height is traced as
a white sine wave; the graph's vertical unit equals the clock's radius, so
the projector stays level. Then the 3D hero on a projected stage: seen end-on
the arrow turns on its circle; as the camera swings round, the tip's path
stretches along the time axis into a glowing spring (``SHADOW.helix_turns``
turns), and from the side the spring is the sine wave. The London Eye
follows: a wheel of radius 60 m turning once in about 30 min carries a
capsule whose height above the hub is traced against minutes
(``SHADOW.eye_height``). Finally the three settings, one at a time, on the
clock and its wave: size 1 → 1.6 (amplitude), speed 1 → 2 (frequency), a
quarter-turn head start shown by a rose arc (phase), each named by a chip.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Curve, Segment, Stage, Tag, Vector

Sh = pm.SHADOW
CLOCK = Plane([-4.7, 0.25, 0], 1.6)
WAVE = Graph([-2.35, 0.25, 0], x_unit=3.7, y_unit=CLOCK.unit, x_range=(0, 2.15), y_range=(-1.7, 1.7), x_label="t")
CYCLE_S = 3.4                       # seconds of screen time per cycle
K = 3.0                             # 3D: length of time axis per turn
R3 = 1.35                           # 3D: spring radius


class Scene03ClockShadow(Scene):
    def construct(self) -> None:
        play_scene(self)


def helix_point(s: float) -> np.ndarray:
    """World point of the tip at time s (cycles): time along x, height up, across toward depth."""
    L = K * Sh.helix_turns
    return np.array([K * s - L / 2, R3 * np.sin(pm.TAU * s), R3 * np.cos(pm.TAU * s)])


def axis_point(s: float) -> np.ndarray:
    L = K * Sh.helix_turns
    return np.array([K * s - L / 2, 0.0, 0.0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "A clock and its shadow")
    clock = ValueTracker(0.0)

    # --- 0. one clock -------------------------------------------------------------------------------------------
    ring = Circle(radius=CLOCK.unit, stroke_color=cfg.MUTED, stroke_width=3, stroke_opacity=0.6).move_to(CLOCK.p(0))
    hub = Dot(CLOCK.p(0), radius=0.06, fill_color=cfg.MUTED)
    hand = VecArrow(CLOCK.p(0), lambda: CLOCK.p(complex(pm.Clock(1, 1.0).at(clock.get_value()))), cfg.H1,
                    width=0.11, tip_len=0.32)
    tipdot = live(VGroup(), lambda: glow_dot(CLOCK.p(complex(pm.Clock(1, 1.0).at(clock.get_value()))), cfg.SUM, 0.08))
    scene.play(Create(ring), FadeIn(hub), run_time=0.8)
    scene.add(hand, tipdot)
    scene.play(hand.grow_in(), run_time=0.7)
    play_in(scene, t, 1, clock.animate(rate_func=linear).set_value(1.5), run_time=1.5 * CYCLE_S)
    scene.play(clock.animate(rate_func=smooth).set_value(2.0), run_time=1.2)
    clock.set_value(0.0)

    # --- 1. follow the height: a sine wave ----------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeIn(WAVE.axes), FadeIn(WAVE.names), run_time=0.6)
    height = lambda s: Sh.height(s)
    trace = WAVE.trace(height, clock.get_value, cfg.SUM, 6)
    proj = live(VMobject(), lambda: dashed_path(CLOCK.p(complex(pm.Clock(1, 1.0).at(clock.get_value()))),
                                                WAVE.p(clock.get_value(), height(clock.get_value())), cfg.MUTED,
                                                2.4, 0.7, count=16))
    head = live(VGroup(), lambda: glow_dot(WAVE.p(clock.get_value(), height(clock.get_value())), cfg.SUM, 0.08))
    scene.add(trace, proj, head)
    scene.play(clock.animate(rate_func=linear).set_value(2.0), run_time=2.0 * CYCLE_S)
    freeze(trace, proj, head, hand, tipdot)
    name = result_label("a sine wave", cfg.SUM, cfg.FONT["section"]).move_to([2.0, -2.45, 0])
    play_in(scene, t, 2, FadeIn(name, shift=UP * 0.1), FadeOut(proj), run_time=0.8)

    # --- 2. the 3D spring: end-on a circle, side-on a sine wave ----------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.6)
    stage = Stage(at=[0, -0.1, 0], zoom=1.15, yaw=PI / 2, pitch=0.12, distance=34)
    s3 = ValueTracker(0.0)
    L = K * Sh.helix_turns
    time_axis = Segment(np.array([-L / 2 - 0.4, 0, 0]), np.array([L / 2 + 0.6, 0, 0]), cfg.MUTED, 3, 0.7)
    spring = Curve(lambda: np.array([helix_point(s) for s in np.linspace(0, max(s3.get_value(), 1e-3), 400)]),
                   cfg.SUM, width=5)
    hand3 = Vector(lambda: axis_point(s3.get_value()), lambda: helix_point(s3.get_value()), cfg.H1, width=0.1, tip=0.3)
    t_tag = Tag(eq("t", cfg.FONT["label"], cfg.MUTED), np.array([L / 2 + 0.6, 0, 0]), RIGHT * 0.3)
    stage.add_body(time_axis, spring)
    t_tag.presence = 0.0
    stage.add_overlay(hand3, t_tag)
    show(scene, stage, 0.8)
    scene.play(s3.animate(rate_func=linear).set_value(1.0), run_time=2.4)
    scene.play(s3.animate(rate_func=linear).set_value(Sh.helix_turns), *stage.turn(yaw=0.75, pitch=0.32),
               run_time=4.6)
    side = txt("from the side: the sine wave", cfg.FONT["body"], cfg.SUM).move_to([0, -2.9, 0])
    scene.play(*stage.turn(yaw=0.0, pitch=0.0), stage.fade(t_tag, 1.0), run_time=2.2)
    play_in(scene, t, 3, FadeIn(side, shift=UP * 0.1), run_time=0.7)

    # --- 3. the London Eye ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.7, FadeOut(side))
    wheel_c = np.array([-4.6, -0.45, 0])
    wr = 2.75
    spokes = VGroup(*[Line(wheel_c, wheel_c + wr * np.array([np.cos(a), np.sin(a), 0]), stroke_color=cfg.MUTED,
                           stroke_width=1.5, stroke_opacity=0.45) for a in np.linspace(0, TAU, 32, endpoint=False)])
    rim = Circle(radius=wr, stroke_color=cfg.STEEL, stroke_width=5).move_to(wheel_c)
    legs = VGroup(Line(wheel_c, wheel_c + np.array([-1.2, -2.9, 0]), stroke_color=cfg.STEEL, stroke_width=5),
                  Line(wheel_c, wheel_c + np.array([1.2, -2.9, 0]), stroke_color=cfg.STEEL, stroke_width=5))
    minutes = ValueTracker(0.0)

    def capsule_at() -> np.ndarray:
        a = pm.TAU * minutes.get_value() / Sh.eye_turn_min
        return wheel_c + wr * np.array([np.cos(a), np.sin(a), 0])

    capsule = live(VGroup(), lambda: RoundedRectangle(width=0.42, height=0.3, corner_radius=0.1, stroke_color=cfg.WHITE,
                                                      stroke_width=2, fill_color=cfg.SKY, fill_opacity=0.9)
                   .move_to(capsule_at()))
    eye = Graph([-1.2, -0.45, 0], x_unit=0.13, y_unit=wr / Sh.eye_radius_m, x_range=(0, 60), y_range=(-66, 66),
                x_label=r"\text{min}", x_ticks=(15, 30, 45), y_ticks=(-Sh.eye_radius_m, Sh.eye_radius_m),
                y_tick_tex={Sh.eye_radius_m: rf"{Sh.eye_radius_m}\,\text{{m}}",
                            -Sh.eye_radius_m: rf"-{Sh.eye_radius_m}\,\text{{m}}"})
    facts = chip(f"London Eye: radius ≈ {Sh.eye_radius_m} m · one turn ≈ {Sh.eye_turn_min} min", cfg.SKY,
                 cfg.FONT["body"]).move_to([0.6, 3.25, 0])
    scene.play(FadeIn(VGroup(legs, spokes, rim)), FadeIn(eye.group), FadeIn(facts, shift=DOWN * 0.1), run_time=1.0)
    scene.add(capsule)
    eye_trace = eye.trace(lambda m: Sh.eye_height(m), minutes.get_value, cfg.SUM, 5, samples_per_unit=12)
    eye_proj = live(VMobject(), lambda: dashed_path(capsule_at(), eye.p(minutes.get_value(),
                                                    float(Sh.eye_height(minutes.get_value()))), cfg.MUTED, 2.2, 0.6,
                                                    count=18))
    scene.add(eye_trace, eye_proj)
    play_in(scene, t, 4, minutes.animate(rate_func=linear).set_value(60), run_time=8.5)
    freeze(capsule, eye_trace, eye_proj)

    # --- 4–6. the three settings ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    size, speed, phase = ValueTracker(1.0), ValueTracker(1.0), ValueTracker(0.0)

    def start_arm() -> complex:
        return size.get_value() * np.exp(1j * phase.get_value())

    ring2 = live(VGroup(), lambda: Circle(radius=size.get_value() * CLOCK.unit, stroke_color=cfg.MUTED, stroke_width=3,
                                          stroke_opacity=0.6).move_to(CLOCK.p(0)))
    hand2 = VecArrow(CLOCK.p(0), lambda: CLOCK.p(start_arm()), cfg.H1, width=0.11, tip_len=0.32)
    wave2 = live(VGroup(), lambda: WAVE.curve(lambda s: Sh.height(s, size.get_value(), speed.get_value(),
                                                                  phase.get_value()), 0, 2.0, cfg.SUM, 6, samples=600))
    scene.add(ring2, wave2, hand2)
    scene.play(FadeIn(WAVE.axes), FadeIn(WAVE.names), FadeIn(ring2), FadeIn(wave2), run_time=0.8)
    panel = chip("size → amplitude", cfg.H1, cfg.FONT["body"]).move_to([1.6, -2.9, 0])
    scene.play(FadeIn(panel, shift=UP * 0.1), run_time=0.6)
    scene.play(size.animate.set_value(Sh.sizes[1]), run_time=1.6)
    play_in(scene, t, 5, size.animate.set_value(Sh.sizes[0]), run_time=1.4)

    beat(scene, t, 5)
    panel = replace_panel(scene, panel, chip("speed → frequency (pitch)", cfg.H2, cfg.FONT["body"]).move_to([1.6, -2.9, 0]))
    scene.play(speed.animate.set_value(Sh.speeds[1]), run_time=1.8)
    scene.wait(1.0)
    play_in(scene, t, 6, speed.animate.set_value(Sh.speeds[0]), run_time=1.4)

    beat(scene, t, 6)
    panel = replace_panel(scene, panel, chip("starting angle → phase", cfg.ANGLE, cfg.FONT["body"]).move_to([1.6, -2.9, 0]))
    arc = live(VGroup(), lambda: Arc(radius=0.62, start_angle=0, angle=max(phase.get_value(), 1e-3), arc_center=CLOCK.p(0),
                                     stroke_color=cfg.ANGLE, stroke_width=7))
    scene.add(arc)
    scene.play(phase.animate.set_value(Sh.head_start), run_time=2.2)
    quarter = txt("a quarter turn", cfg.FONT["label"], cfg.ANGLE).next_to(CLOCK.p(0), DOWN, buff=1.95)
    scene.play(FadeIn(quarter, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(quarter, color=cfg.ANGLE, scale_factor=1.06)])
