"""Scene 17 — the astronaut who never arrives. A computed curve of the thrust
needed to hover (log scale) climbs without limit toward the horizon's red
dashed asymptote: no ship can hover on it. An astronaut falls toward a lensed
black hole, sending a gold flash at regular ticks of their own clock. Along
the bottom, a "seen far away" timeline receives the flashes at the computed
arrival times of radial free fall from rest at infinity: ever wider apart,
shifting from gold to coral to deep red and fading with the computed
redshift, while the astronaut dims. Two clocks follow: the astronaut's own
(purple) ticks steadily; the far view of it (cyan) slows toward a standstill.
"Both are right." Then GPS: a satellite circles a 3D Earth, with the orbit
split into depth-sorted arcs in front of and behind the planet; computed chips
show +46 μs/day from weaker gravity, −7 μs/day from speed, and the ≈ 12 km
per day position error if uncorrected. Black holes take it to the extreme.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene17InfallingAstronaut(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "17")
    motor = VGroup()
    scene.add(motor)

    # --- 0. Hovering needs ever more thrust ---------------------------------------------------------------------
    ref = float(pm.hover_acceleration(np.array([6.0]))[0])
    axes = plot_axes((1, 6, 1), (0, 3.8, 1), x_length=9.0, y_length=4.4, at=DOWN * 0.2, x_label=r"r / r_s",
                     y_label=r"\text{thrust}", x_color=cfg.MUTED, y_color=cfg.WARNING, x_ticks=(1, 2, 4, 6))
    thrust = curve_on(axes, lambda x: float(np.log10(pm.hover_acceleration(np.array([x]))[0] / ref)), 1.0003, 6.0,
                      cfg.WARNING, samples=300)
    wall = DashedLine(axes.c2p(1, 0), axes.c2p(1, 3.8), color=cfg.HORIZON, dash_length=0.15, stroke_width=4)
    log_note = txt("log scale", cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(6, 3.8), DOWN, buff=0.1).shift(LEFT * 0.6)
    scene.play(Create(axes), FadeIn(log_note), run_time=1.0)
    scene.play(Create(thrust, rate_func=rate_functions.ease_in_sine), Create(wall), run_time=3.0)
    never = chip("hovering is impossible here", cfg.WARNING, cfg.FONT["body"]).move_to(UP * 3.2)
    play_in(scene, t, 1, FadeIn(never, shift=DOWN * 0.15), run_time=0.8)

    # --- 1. Falling freely, flashing at regular ticks ------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(axes, thrust, wall, log_note, never)), run_time=0.6)
    hole, stars = hero(scene, LEFT * 4.7 + UP * 0.6, zoom=0.3, inclination=1.42)
    hole.keep_in_frame = True
    signals = pm.infall(5.0, 13, 0.62)
    tau = Knob(0.0)
    hx = hole.centre()[0]
    x_of_r = lambda r: hx + pm.SHADOW_RADIUS * 0.3 + (r - 1.0) * 2.4  # noqa: E731
    r_of_tau = lambda tt: (5.0 ** 1.5 - 1.5 * tt) ** (2 / 3)  # noqa: E731
    person = astronaut(1.1)
    person.add_updater(lambda m: m.move_to([x_of_r(r_of_tau(min(tau.value, signals["tau"][-1]))), 0.6, 0]))
    person.update()
    scene.play(hole.tween("presence", 1.0), stars.tween("presence", 0.5), FadeIn(person), run_time=1.0)
    eye = VGroup(Circle(radius=0.32, stroke_color=cfg.CYAN, stroke_width=4),
                 Circle(radius=0.12, stroke_width=0, fill_color=cfg.CYAN, fill_opacity=1)).move_to(RIGHT * 6.6 + UP * 0.6)
    eye_tag = txt("far away", cfg.FONT["small"], cfg.CYAN).next_to(eye, UP, buff=0.25)
    scene.play(FadeIn(eye), FadeIn(eye_tag), run_time=0.6)
    drive(motor, tau, 0.62 / 0.9)                    # one flash every 0.9 s of screen time
    flashes = VGroup()

    def emit(k: int) -> None:
        ring = Circle(radius=0.15, stroke_color=cfg.GOLD, stroke_width=4).move_to(person.get_center())
        flashes.add(ring)
        scene.add(ring)
        scene.play(ring.animate.scale(3.2).set_stroke(opacity=0), run_time=0.45)
        scene.remove(ring)

    emitted = 0
    while float(scene.time) - t < beat_time(scene, 2) - 0.5 and emitted < 6:
        emit(emitted)
        emitted += 1
        scene.wait(0.45)
    play_in(scene, t, 2, Wait(0.1), run_time=0.1)

    # --- 2. Later and later, redder and redder --------------------------------------------------------------
    beat(scene, t, 2)
    y_line = -2.2
    line = Line([-6.4, y_line, 0], [6.6, y_line, 0], stroke_color=cfg.MUTED, stroke_width=3)
    line_tag = txt("received flashes", cfg.FONT["small"], cfg.MUTED).next_to(line, DOWN, buff=0.5)
    scene.play(Create(line), FadeIn(line_tag), run_time=0.6)
    span = 12.4 / signals["arrive"][-1]
    marks = VGroup()
    for k, (arr, ratio) in enumerate(zip(signals["arrive"], signals["ratio"])):
        shade = (ratio - signals["ratio"].min()) / (signals["ratio"].max() - signals["ratio"].min())
        color = mu.mix("#9B1C1C", cfg.GOLD, float(shade))
        mark = Line([-6.2 + arr * span, y_line - 0.3, 0], [-6.2 + arr * span, y_line + 0.3, 0], stroke_color=color,
                    stroke_width=7, stroke_opacity=float(0.35 + 0.65 * shade))
        marks.add(mark)
    scene.play(LaggedStart(*[FadeIn(m, scale=1.5) for m in marks], lag_ratio=0.35),
               person.animate.set_opacity(0.15), run_time=5.0, rate_func=linear)
    redder = chip("later · redder · dimmer", cfg.CORAL, cfg.FONT["body"]).move_to(UP * 3.2)
    play_in(scene, t, 3, FadeIn(redder), run_time=0.7)

    # --- 3. Their own clock keeps ticking ---------------------------------------------------------------------
    beat(scene, t, 3)
    person.clear_updaters()
    motor.clear_updaters()
    scene.play(FadeOut(VGroup(person, eye, eye_tag, line, line_tag, marks, redder)), hole.tween("presence", 0.0),
               stars.tween("presence", 0.0), run_time=0.7)
    retire(scene, hole, stars)
    clock = Knob(0.0)
    drive(motor, clock, 1.0)
    own = clock_face(LEFT * 3.2 + UP * 0.4, 1.4, cfg.NEAR_CLOCK, lambda: 1.6 * clock.value, label="their own clock")
    seen = clock_face(RIGHT * 3.2 + UP * 0.4, 1.4, cfg.FAR_CLOCK, lambda: 1.6 * 2.2 * (1 - np.exp(-clock.value / 2.2)),
                      label="as seen far away")
    scene.play(FadeIn(own), FadeIn(seen), run_time=0.8)
    scene.wait(5.0)
    finite = chip("finite proper time", cfg.GREEN, cfg.FONT["body"]).move_to(DOWN * 2.6 + LEFT * 3.2)
    frozen = chip("distant coordinates", cfg.CYAN, cfg.FONT["body"]).move_to(DOWN * 2.6 + RIGHT * 3.2)
    scene.play(FadeIn(frozen), run_time=0.7)
    scene.wait(1.2)
    play_in(scene, t, 4, FadeIn(finite), run_time=0.7)

    # --- 4. Both are right ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    both = chip("one spacetime · two descriptions", cfg.GREEN, cfg.FONT["section"]).move_to(UP * 3.1)
    play_in(scene, t, 5, FadeIn(both, scale=1.05), run_time=0.8)

    # --- 5. GPS: measured on Earth -----------------------------------------------------------------------------
    beat(scene, t, 5)
    for face in (own, seen):
        face.hand.clear_updaters()
    scene.play(FadeOut(VGroup(own, seen, finite, frozen, both)), run_time=0.6)
    orbit = Stage(LEFT * 3.9 + DOWN * 0.2, zoom=0.94, yaw=0.3, pitch=0.42, sway=0.03)
    drive(orbit, clock, 0.0)
    earth = Ball((0, 0, 0), 1.3, cfg.EARTH_BLUE)
    a = 2.9
    # A full ellipse has one mean depth, so it can disappear wholly behind Earth.
    # Sort short arcs separately to reveal the near side across the planet.
    arcs = []
    for start_angle in np.linspace(0, 2 * np.pi, 48, endpoint=False):
        angles = np.linspace(start_angle, start_angle + 2 * np.pi / 48, 6)
        points = np.column_stack((a * np.cos(angles), 0.35 * a * np.sin(angles), a * np.sin(angles)))
        arc = Curve(points, cfg.MUTED, width=2.5, glow=False, opacity=0.85)
        arc.keep_in_frame = True
        arcs.append(arc)
    sat = Ball(lambda: np.array([a * np.cos(0.8 * clock.value), 0.35 * a * np.sin(0.8 * clock.value),
                                 a * np.sin(0.8 * clock.value)]), 0.14, cfg.GOLD)
    orbit.add_body(Halo(earth, cfg.CYAN, reach=1.6, peak=0.12), earth, *arcs, sat, Halo(sat, cfg.GOLD, reach=2.4))
    show(scene, orbit, 1.0)
    gain = chip(f"+{fx(round(pm.gps_gravity_gain_us_per_day()))} μs/day  weaker gravity", cfg.CYAN, cfg.FONT["body"])
    loss = chip(f"−{fx(round(pm.gps_speed_loss_us_per_day()))} μs/day  speed", cfg.ORANGE, cfg.FONT["body"])
    drift = chip(f"uncorrected: ≈ {fx(round(pm.gps_drift_km_per_day()))} km per day", cfg.WARNING, cfg.FONT["body"])
    VGroup(gain, loss, drift).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(RIGHT * 3.4 + UP * 0.4)
    gps = txt("GPS", cfg.FONT["section"], cfg.GOLD).move_to(RIGHT * 3.4 + UP * 2.9)
    scene.play(FadeIn(gps), run_time=0.6)
    scene.wait(4.0)
    scene.play(FadeIn(gain, shift=LEFT * 0.2), run_time=0.7)
    scene.wait(2.4)
    scene.play(FadeIn(loss, shift=LEFT * 0.2), run_time=0.7)
    scene.wait(2.6)
    play_in(scene, t, 6, FadeIn(drift, shift=LEFT * 0.2), run_time=0.7)

    # --- 6. Black holes take it to the extreme -------------------------------------------------------------------
    beat(scene, t, 6)
    finish(scene, t, orbit, drift=0.6)
