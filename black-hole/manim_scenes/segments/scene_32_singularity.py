"""Scene 32 — the singularity. A recap row of the film's icons lights up in
turn — an apple, a curved grid, a star, a horizon, a clock, a ψ — then gives
way to a single glowing purple point. Rings of curvature brighten toward the
centre while a speck spirals in. K = R_μνρσR^μνρσ, and for Schwarzschild
K = 48G²M²/c⁴r⁶ boxed. A computed plot of log K against r/r_s: a finite
green point at the horizon, a red climb without limit as r → 0. Then a
computed Penrose diagram: the exterior diamond and the black-hole interior,
with the singularity as a horizontal purple zig-zag across the top — a moment,
not a place. Infalling worldlines (computed through the horizon) all end on
it, each with a small red mark: geodesic incompleteness. Two chips close the
scene: infinite density? or the edge of our mathematics?
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene32Singularity(Scene):
    def construct(self) -> None:
        play_scene(self)


S = 3.5                       # screen units per radian of the Penrose diagram
ORIGIN_PD = LEFT * 3.4 + DOWN * 0.35


def pd(time: float, space: float) -> np.ndarray:
    return ORIGIN_PD + S * np.array([space, time, 0.0])


def play_scene(scene: Scene) -> None:
    t = start(scene, "32")

    # --- 0. The journey so far — and the deepest mystery ---------------------------------------------------
    icons = VGroup(
        VGroup(Circle(radius=0.32, stroke_width=0, fill_color="#E5484D", fill_opacity=1),
               Line(UP * 0.32, UP * 0.5, stroke_color="#7A4A2A", stroke_width=5)),
        VGroup(*[Arc(radius=r, start_angle=PI + 0.3, angle=PI - 0.6, stroke_color=cfg.SPACETIME, stroke_width=3) for r in (0.3, 0.5)]),
        star_disc(ORIGIN, 0.4, glow=0.6),
        VGroup(Circle(radius=0.38, stroke_color=cfg.HORIZON, stroke_width=5, fill_color=cfg.VOID, fill_opacity=1)),
        clock_face(ORIGIN, 0.4, cfg.FAR_CLOCK, lambda: 1.0),
        Text("ψ", font_size=64, color=cfg.QUANTUM, weight=BOLD),
    ).arrange(RIGHT, buff=0.9).scale(1.4).move_to(UP * 0.4)
    fit_width(icons, 12.6)
    icons[4].hand.clear_updaters()
    for icon in icons:
        scene.play(FadeIn(icon, scale=0.8), run_time=0.5)
        scene.wait(1.0)
    point = glow_dot(ORIGIN + UP * 0.2, cfg.HORIZON, 0.16)
    name = result_label("the singularity", cfg.HORIZON, cfg.FONT["title"]).move_to(DOWN * 2.0)
    scene.play(FadeOut(icons), run_time=0.6)
    play_in(scene, t, 1, FadeIn(point, scale=3), FadeIn(name, scale=1.05), run_time=1.2)

    # --- 1. Curvature without limit ---------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(name), run_time=0.4)
    rings = VGroup(*[Circle(radius=r, stroke_color=mu.mix(cfg.SPACETIME, cfg.WHITE, 1 - r / 3.2),
                            stroke_width=2 + 6 * (1 - r / 3.2), stroke_opacity=0.4 + 0.6 * (1 - r / 3.2)).move_to(UP * 0.2)
                     for r in np.geomspace(0.25, 3.2, 10)])
    speck = glow_dot(UP * 0.2 + RIGHT * 3.0, cfg.GOLD, 0.07)
    scene.play(LaggedStart(*[Create(r) for r in rings[::-1]], lag_ratio=0.1), FadeIn(speck), run_time=1.6)
    spiral = ParametricFunction(lambda u: UP * 0.2 + 3.0 * (1 - u) * np.array([np.cos(5 * u), np.sin(5 * u), 0]), t_range=[0, 1])
    play_in(scene, t, 2, MoveAlongPath(speck, spiral), run_time=3.6, rate_func=rush_into)

    # --- 2. The Kretschmann scalar -------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(rings, speck, point)), run_time=0.5)
    general = eq(r"K = R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}", cfg.FONT["title"]).move_to(UP * 1.6)
    invariant = txt("coordinate independent", cfg.FONT["small"], cfg.MUTED).next_to(general, DOWN, buff=0.3)
    kerr = boxed(eq(r"K = \frac{48\,G^2M^2}{c^4\,r^6}", cfg.FONT["title"], cfg.WHITE)).move_to(DOWN * 1.4)
    scene.play(Write(general), FadeIn(invariant), run_time=1.6)
    scene.wait(4.0)
    play_in(scene, t, 3, Write(kerr.body), FadeIn(kerr.frame), run_time=1.6)

    # --- 3. Finite at the horizon, infinite at r = 0 ---------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(general, invariant)), run_time=0.3)
    scene.play(kerr.animate.scale(0.6).to_corner(UR, buff=0.45), run_time=0.4)
    ref = float(pm.kretschmann(1.0))
    axes = plot_axes((0, 3, 1), (0, 6, 2), x_length=7.6, y_length=4.2, at=LEFT * 0.6 + DOWN * 0.5, x_label=r"r / r_s",
                     y_label=r"\log K", x_color=cfg.MUTED, y_color=cfg.HORIZON, x_ticks=(1, 2, 3))
    curve = curve_on(axes, lambda r: float(np.clip(np.log10(pm.kretschmann(r) / ref) + 2.0, 0, 6.0)), 0.185, 3.0, cfg.HORIZON,
                     samples=200)
    finite = glow_dot(axes.c2p(1, 2.0), cfg.GREEN, 0.12)
    finite_tag = txt("finite at the horizon", cfg.FONT["small"], cfg.GREEN).next_to(finite, UR, buff=0.2)
    blowup = VecArrow(axes.c2p(0.35, 4.2), axes.c2p(0.35, 6.2), cfg.WARNING, width=0.08)
    inf = eq(r"\infty", cfg.FONT["section"], cfg.WARNING).next_to(axes.c2p(0.35, 6.0), RIGHT, buff=0.4)
    scene.play(Create(axes), Create(curve), run_time=1.6)
    scene.play(FadeIn(finite, scale=2), FadeIn(finite_tag), run_time=0.8)
    play_in(scene, t, 4, blowup.grow_in(), FadeIn(inf), run_time=1.0)

    # --- 4. A moment, not a place: the Penrose diagram ------------------------------------------------------
    beat(scene, t, 4)
    blowup.clear_updaters()
    scene.play(FadeOut(VGroup(axes, curve, finite, finite_tag, blowup, inf, kerr)), run_time=0.6)
    q = PI / 4
    exterior = Polygon(pd(0, 0), pd(q, q), pd(0, 2 * q), pd(-q, q), stroke_color=cfg.SPACETIME, stroke_width=3,
                       fill_color=cfg.SPACETIME, fill_opacity=0.06)
    interior = Polygon(pd(0, 0), pd(q, q), pd(q, -q), stroke_color=cfg.HORIZON, stroke_width=3, fill_color=cfg.HORIZON,
                       fill_opacity=0.08)
    zig = VMobject(stroke_color=cfg.HORIZON, stroke_width=6)
    xs = np.linspace(-q, q, 25)
    zig.set_points_as_corners([pd(q + (0.03 if k % 2 else 0.0), x) for k, x in enumerate(xs)])
    horizon_line = Line(pd(0, 0), pd(q, q), stroke_color=cfg.HORIZON, stroke_width=6)
    shells = VGroup(*[polyline([pd(a, b) for a, b in pm.penrose_constant_r(r, 160, 9.0)], cfg.SPACETIME, width=2, opacity=0.5)
                      for r in (1.4, 2.5)])
    scene.play(FadeIn(exterior), FadeIn(interior), Create(horizon_line), Create(shells), run_time=1.2)
    scene.play(Create(zig), run_time=0.8)
    moment = chip("a future boundary", cfg.HORIZON, cfg.FONT["small"]).move_to(RIGHT * 4.3 + UP * 2.4)
    world = pm.penrose_infall(4.0, 300, shift=3.0)
    infall = polyline([pd(a, b) for a, b in world], cfg.WHITE, width=5)
    play_in(scene, t, 5, Create(infall), FadeIn(moment, shift=DOWN * 0.15), run_time=2.0)

    # --- 5. Geodesics that end: incompleteness ---------------------------------------------------------------
    beat(scene, t, 5)
    more = VGroup()
    ends = VGroup()
    for shift in (-1.5, 6.0, 9.0):
        w = pm.penrose_infall(4.0, 300, shift=shift)
        more.add(polyline([pd(a, b) for a, b in w], cfg.WHITE, width=3, opacity=0.7))
        ends.add(cross_mark(0.1).move_to(pd(*w[-1])))
    ends.add(cross_mark(0.1).move_to(pd(*world[-1])))
    incomplete = chip("geodesic incompleteness", cfg.WARNING, cfg.FONT["small"]).move_to(RIGHT * 4.3 + UP * 1.1)
    scene.play(LaggedStart(*[Create(m) for m in more], lag_ratio=0.3), run_time=2.0)
    scene.play(FadeIn(ends, scale=1.5), FadeIn(incomplete), run_time=0.8)
    play_in(scene, t, 6, Wait(0.1), run_time=0.1)

    # --- 6. Infinite density — or the edge of our mathematics? ---------------------------------------------
    beat(scene, t, 6)
    density = chip("literal infinity?", cfg.MUTED, cfg.FONT["small"]).move_to(RIGHT * 4.3 + DOWN * 0.3)
    edge = chip("classical theory ends?", cfg.GOLD, cfg.FONT["small"]).move_to(RIGHT * 4.3 + DOWN * 1.6)
    scene.play(FadeIn(density, shift=UP * 0.15), run_time=0.7)
    scene.wait(5.0)
    scene.play(FadeIn(edge, shift=UP * 0.15), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(zig, color=cfg.WHITE, scale_factor=1.0, run_time=s)])
