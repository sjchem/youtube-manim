"""Scene 27 — where the radiation comes from. The popular picture first: a dark
disc with a purple horizon, and pairs of glowing dots popping up beside it —
one partner falls in, the other flies away. An orange "cartoon" stamp marks
it as a heuristic. Then the real story on a computed Eddington–Finkelstein
diagram (radius across, time up): outgoing light rays launched ever closer to
the horizon (each 0.32 times closer) hug the purple horizon line and peel away
one after another at evenly spaced later times — traced back, late outgoing
waves are squeezed exponentially against the horizon. Two panels contrast
"past: vacuum" (a calm purple wave) with "far future: a flow of particles".
A computed Planck spectrum appears with its greybody-filtered version
(dashed purple, schematic), with a separate legend above the curves. Finally the horizon ring with arrows pointing only
inward: nothing escapes from inside.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene27OriginOfRadiation(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "27")
    centre = LEFT * 1.0 + DOWN * 0.1

    # --- 0. The popular cartoon -----------------------------------------------------------------------------
    disc = Circle(radius=1.5, stroke_color=cfg.HORIZON, stroke_width=6, fill_color=cfg.VOID, fill_opacity=1).move_to(centre)
    scene.play(FadeIn(disc), run_time=0.8)
    rng = np.random.default_rng(cfg.SEED + 27)
    for k, a in enumerate(rng.uniform(0, 2 * np.pi, 4)):
        d = np.array([np.cos(a), np.sin(a), 0])
        side = np.array([-d[1], d[0], 0])
        p = centre + d * 1.75
        inner = glow_dot(p, cfg.QUANTUM, 0.08)
        outer = glow_dot(p, cfg.INFO, 0.08)
        scene.play(FadeIn(inner, scale=2), FadeIn(outer, scale=2), inner.animate.shift(side * 0.18), outer.animate.shift(-side * 0.18),
                   run_time=0.5)
        scene.play(inner.animate.move_to(centre + d * 0.9).set_opacity(0), outer.animate.move_to(centre + d * 4.6).set_opacity(0.2),
                   run_time=1.3)
        scene.remove(inner, outer)
    play_in(scene, t, 1, Wait(0.1), run_time=0.1)

    # --- 1. Treat it as a cartoon ---------------------------------------------------------------------------
    beat(scene, t, 1)
    stamp = VGroup(cross_mark(0.22), txt("a cartoon, not the calculation", cfg.FONT["body"], cfg.ORANGE)).arrange(RIGHT, buff=0.3)
    stamp.move_to(RIGHT * 3.4 + UP * 2.6)
    play_in(scene, t, 2, FadeIn(stamp, shift=DOWN * 0.15), run_time=0.8)

    # --- 2. Modes squeezed against the horizon (computed) -----------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(disc), FadeOut(stamp), run_time=0.6)
    X0, SX, Y0, SY = -5.6, 2.7, -2.9, 0.245

    def screen(r: float, ts: float) -> np.ndarray:
        return np.array([X0 + SX * (r - 0.75), Y0 + SY * ts, 0.0])

    horizon = Line(screen(1.0, 0), screen(1.0, 25), stroke_color=cfg.HORIZON, stroke_width=6)
    hz = txt("horizon", cfg.FONT["small"], cfg.HORIZON).next_to(horizon, UP, buff=0.1)
    up = Arrow(screen(0.6, 2), screen(0.6, 9), buff=0, color=cfg.MUTED, stroke_width=4)
    up_tag = txt("time", cfg.FONT["small"], cfg.MUTED).next_to(up, LEFT, buff=0.15)
    scene.play(Create(horizon), FadeIn(hz), GrowArrow(up), FadeIn(up_tag), run_time=0.8)
    rays = VGroup()
    for k, ray in enumerate(pm.peeling_rays(7, 1.0, 0.32)):
        pts = [screen(r, ts) for ts, r in ray if r < 4.6 and ts < 25]
        color = mu.mix(cfg.GOLD, cfg.CORAL, k / 6)
        rays.add(VMobject(stroke_color=color, stroke_width=4).set_points_smoothly(pts))
    scene.play(LaggedStart(*[Create(r) for r in rays], lag_ratio=0.35), run_time=5.0)
    squeeze = chip("traced back: squeezed against the horizon", cfg.GOLD, cfg.FONT["small"]).move_to(RIGHT * 3.0 + UP * 3.2)
    play_in(scene, t, 3, FadeIn(squeeze, shift=DOWN * 0.15), run_time=0.8)

    # --- 3. A vacuum in the past, particles in the far future --------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(horizon, hz, up, up_tag, rays, squeeze)), run_time=0.6)
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)
    left = panel(6.2, 3.6, cfg.QUANTUM).move_to(LEFT * 3.5 + DOWN * 0.1)
    right = panel(6.2, 3.6, cfg.GOLD).move_to(RIGHT * 3.5 + DOWN * 0.1)
    calm_wave = always_redraw(lambda: wave_curve(lambda x: 0.12 * np.sin(2.2 * x - 1.5 * clock.value), -6.2, -0.8, cfg.QUANTUM,
                                                 y0=-0.1, width=4))
    rng2 = np.random.default_rng(cfg.SEED + 271)
    lanes = rng2.uniform(-1.2, 1.0, 16)
    offs = rng2.uniform(0, 1, 16)
    flow = VGroup(*[glow_dot(ORIGIN, cfg.GOLD, 0.06) for _ in lanes])
    flow.add_updater(lambda m: [d.move_to([0.8 + 5.4 * ((o + 0.18 * clock.value) % 1.0), y, 0]) for d, y, o in zip(m, lanes, offs)])
    past = txt("past: a vacuum", cfg.FONT["body"], cfg.QUANTUM).next_to(left, UP, buff=0.25)
    future = txt("far future: particles", cfg.FONT["body"], cfg.GOLD).next_to(right, UP, buff=0.25)
    arrow = Arrow(LEFT * 0.35, RIGHT * 0.35, buff=0, color=cfg.WHITE, stroke_width=6).move_to(DOWN * 0.1)
    scene.play(FadeIn(left), FadeIn(past), FadeIn(calm_wave), run_time=0.9)
    scene.wait(4.4)
    scene.play(GrowArrow(arrow), FadeIn(right), FadeIn(future), FadeIn(flow), run_time=1.0)
    play_in(scene, t, 4, Wait(0.1), run_time=0.1)

    # --- 4. A thermal spectrum, filtered by the geometry --------------------------------------------------------
    beat(scene, t, 4)
    calm_wave.clear_updaters()
    flow.clear_updaters()
    scene.play(FadeOut(VGroup(left, right, past, future, arrow, calm_wave, flow)), run_time=0.6)
    axes = plot_axes((0, 10, 2), (0, 1.15, 0.5), x_length=8.4, y_length=3.8, at=DOWN * 0.3, x_label=r"h\nu / k T_H",
                     y_label=r"\text{flux}", x_color=cfg.MUTED, y_color=cfg.GOLD)
    planck = curve_on(axes, lambda x: float(pm.planck_spectrum(np.array([x]))[0]), 0.01, 10, cfg.GOLD)
    filtered = DashedVMobject(curve_on(axes, lambda x: float(pm.planck_spectrum(np.array([x]))[0] * pm.greybody(np.array([x]))[0]),
                                       0.01, 10, cfg.QUANTUM, glow=False).core, num_dashes=60)
    # Keep identification above the plot rather than over its descending tails.
    therm = VGroup(Line(ORIGIN, RIGHT * 0.7, color=cfg.GOLD, stroke_width=4),
                   txt("thermal", cfg.FONT["small"], cfg.GOLD)).arrange(RIGHT, buff=0.25)
    grey = VGroup(DashedLine(ORIGIN, RIGHT * 0.7, color=cfg.QUANTUM, stroke_width=4, dash_length=0.09),
                  txt("filtered (schematic)", cfg.FONT["small"], cfg.QUANTUM)).arrange(RIGHT, buff=0.25)
    VGroup(therm, grey).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 3.7 + UP * 2.25)
    scene.play(Create(axes), Create(planck), FadeIn(therm), run_time=1.4)
    play_in(scene, t, 5, Create(filtered), FadeIn(grey), run_time=1.2)

    # --- 5. Nothing escapes from inside ------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(axes, planck, filtered, therm, grey)), run_time=0.5)
    ring = Circle(radius=1.6, stroke_color=cfg.HORIZON, stroke_width=6, fill_color=cfg.VOID, fill_opacity=1).move_to(UP * 0.2)
    inward = VGroup(*[Arrow(UP * 0.2 + 2.7 * np.array([np.cos(a), np.sin(a), 0]), UP * 0.2 + 1.75 * np.array([np.cos(a), np.sin(a), 0]),
                            buff=0, color=cfg.GOLD, stroke_width=5) for a in np.linspace(0, 2 * np.pi, 8, endpoint=False)])
    one_way = chip("the horizon stays one-way", cfg.HORIZON, cfg.FONT["body"]).move_to(DOWN * 3.0)
    scene.play(FadeIn(ring), LaggedStart(*[GrowArrow(a) for a in inward], lag_ratio=0.08), FadeIn(one_way), run_time=1.4)
    finish(scene, t, fill=lambda s: [Rotate(inward, angle=0.4, about_point=UP * 0.2, run_time=s)])
