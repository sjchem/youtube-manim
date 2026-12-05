"""Sequence 21 — light and tides in curved spacetime. Three gold light rays
pass a dark mass; each is an exact Schwarzschild null geodesic (u'' + u =
3/2 r_s u²), bending more the closer it passes, with a chip "m₀ = 0, still
bent". A small gold marker below one ray reads c, locally. The film's lensed
black hole fades in with its photon ring: lenses and rings of light. Two
coasting spacecraft in a spacetime diagram: in flat spacetime their
worldlines stay parallel. Beside a mass, the same two free worldlines drift
together (computed fall from Newton's law, drawn in the diagram) with
"no force felt". The geodesic deviation equation, with the Riemann tensor in
cyan, and the boxed line: tides are curvature you can measure.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene21LightAndTides(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "21")

    # --- 0. Light travels through spacetime too ---------------------------------------------------------------
    centre = RIGHT * 0.6 + DOWN * 0.2
    unit = 0.34                                        # screen units per r_s
    mass = VGroup(halo(0.9, cfg.HORIZON, layers=6, peak_opacity=0.12), Circle(radius=unit, stroke_color=cfg.HORIZON,
                                                                              stroke_width=3, fill_color=cfg.VOID,
                                                                              fill_opacity=1)).move_to(centre)
    rays = VGroup()
    for b in (9.0, 5.2, 3.6):
        pts = pm.null_geodesic(b, x_start=-18.0)
        world = [centre + unit * np.array([x, y_, 0]) for x, y_ in pts if abs(centre[0] + unit * x) < 7.6
                 and -1.9 < centre[1] + unit * y_ < 3.3]
        rays.add(VMobject(stroke_color=cfg.LIGHT, stroke_width=5).set_points_smoothly(world))
    scene.play(FadeIn(mass), run_time=0.8)
    scene.play(LaggedStart(*[Create(r, rate_func=linear) for r in rays], lag_ratio=0.3), run_time=3.0)
    no_mass = eq_chip(r"m_0 = 0", cfg.LIGHT, cfg.FONT["body"]).move_to(LEFT * 5.0 + DOWN * 0.7)
    play_in(scene, t, 1, FadeIn(no_mass), run_time=0.8)

    # --- 1. Locally c; bent seen from afar ---------------------------------------------------------------------
    beat(scene, t, 1)
    path = rays[2]
    ticks = VGroup(*[eq("c", cfg.FONT["tiny"], cfg.GOLD).move_to(path.point_from_proportion(s) + DOWN * 0.4)
                     for s in (0.30,)])
    scene.play(LaggedStart(*[FadeIn(k, scale=1.2) for k in ticks], lag_ratio=0.3), run_time=1.6)
    local = chip("locally: always c", cfg.LIGHT, cfg.FONT["body"]).move_to(DOWN * 3.15 + LEFT * 3.0)
    far = chip("from afar: bent", cfg.WHITE, cfg.FONT["body"]).move_to(DOWN * 3.15 + RIGHT * 3.4)
    scene.play(FadeIn(local, shift=UP * 0.15), run_time=0.8)
    scene.wait(1.6)
    play_in(scene, t, 2, FadeIn(far, shift=UP * 0.15), run_time=0.8)

    # --- 2. Lenses and rings ---------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(mass, rays, ticks, no_mass, local, far)), run_time=0.6)
    hole, stars = hero(scene, UP * 0.2, zoom=0.42, inclination=1.36, stars=True, r_out=9.0)
    scene.play(hole.tween("presence", 1.0), stars.tween("presence", 1.0), run_time=1.6)
    rings = chip("lenses and rings of light", cfg.LIGHT, cfg.FONT["body"]).move_to(DOWN * 3.15)
    play_in(scene, t, 3, FadeIn(rings, shift=UP * 0.15), run_time=0.8)

    # --- 3. Two coasting spacecraft in flat spacetime ---------------------------------------------------------
    beat(scene, t, 3)
    scene.play(hole.tween("presence", 0.0), stars.tween("presence", 0.0), FadeOut(rings), run_time=0.8)
    retire(scene, hole, stars)
    flat = Diagram(LEFT * 3.8 + DOWN * 2.9, unit=1.0, x_range=(-2.8, 2.8), t_range=(0, 5.2), x_label="x",
                   t_label="ct")
    pair = VGroup(flat.path([(-0.8, 0), (-0.8, 4.6)], cfg.SPACETIME, 5), flat.path([(0.8, 0), (0.8, 4.6)], cfg.SPACETIME, 5))
    flat_tag = txt("flat", cfg.FONT["body"], cfg.WHITE).move_to(LEFT * 6.2 + UP * 1.8)
    scene.play(FadeIn(flat), FadeIn(flat_tag), run_time=0.8)
    play_in(scene, t, 4, Create(pair), run_time=2.0)

    # --- 4. In curved spacetime they drift together ----------------------------------------------------------
    beat(scene, t, 4)
    curved = Diagram(RIGHT * 3.4 + DOWN * 2.9, unit=1.0, x_range=(-2.8, 2.8), t_range=(0, 5.2), x_label="x",
                     t_label="ct")
    side = pm.tidal_pair((0.8, 0.0), centre_distance=7.0, duration=2.0)
    steps = np.linspace(0, len(side) - 1, 50).astype(int)
    drift = VGroup(*[curved.path([(side[k, i, 0], 4.6 * k / (len(side) - 1)) for k in steps], cfg.SPACETIME, 5)
                     for i in range(2)])
    curved_tag = txt("near a mass", cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * 6.0 + UP * 2.6)
    scene.play(FadeIn(curved), FadeIn(curved_tag), run_time=0.8)
    scene.play(Create(drift), run_time=2.4)
    feel = chip("no force felt", cfg.MEASURE, cfg.FONT["body"]).move_to(RIGHT * 6.0 + UP * 1.6)
    scene.play(FadeIn(feel, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 5, Indicate(drift, color=cfg.WHITE), run_time=1.2)

    # --- 5. The Riemann tensor: tides are curvature -------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(flat, pair, flat_tag, curved, drift, curved_tag, feel)), run_time=0.7)
    deviation = eq([r"{D^2 \xi^\mu", r"\over", r"d\tau^2}", "=", "-", r"R^\mu{}_{\nu\rho\sigma}", r"\,u^\nu \xi^\rho u^\sigma"],
                   cfg.FONT["title"]).move_to(UP * 1.2)
    paint(deviation, {5: cfg.GEOMETRY})
    riemann = txt("Riemann curvature tensor", cfg.FONT["body"], cfg.GEOMETRY).next_to(deviation, DOWN, buff=0.5)
    scene.play(Write(deviation), run_time=2.0)
    scene.play(FadeIn(riemann, shift=UP * 0.15), run_time=0.8)
    scene.wait(1.6)
    tides = boxed(txt("tides are curvature you can measure", cfg.FONT["body"], cfg.GOLD)).move_to(DOWN * 2.2)
    fit_width(tides, 12.0)
    scene.play(FadeIn(tides, scale=1.04), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(deviation[5], color=cfg.WHITE, scale_factor=1.06, run_time=s)])
