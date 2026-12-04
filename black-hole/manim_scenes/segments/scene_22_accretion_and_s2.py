"""Scene 22 — glowing whirlpools and an unseen mass. The lensed black hole
glows in its starfield. On a 3D stage, gas in Keplerian orbit (inner rings
faster) swirls into a flat accretion disk and creeps inward, hottest and
whitest at the inner edge, where bright blue-white X-ray flecks flicker; chips
note turbulence and magnetic stresses, millions of degrees, X-rays. A blue
supergiant companion appears beside it and a stream of gas arcs from the star
onto the disk: Cygnus X-1. Then the centre of the Milky Way: stars on
Keplerian ellipses around an empty point. One orbit lights up — S2, e = 0.886,
moving with the computed Kepler timing, slow far out and whipping through
pericentre; chips give ≈ 16 years and thousands of km/s. Kepler's law
M = a³/P² gives ≈ 4 million Suns (computed), and a small lensed black hole
appears at the focus: Sagittarius A*.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene22AccretionAndS2(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "22")
    clock = Knob(0.0)

    # --- 0. The surroundings talk -----------------------------------------------------------------------------
    hole, stars = hero(scene, UP * 0.2, zoom=0.5, inclination=1.36)
    play_in(scene, t, 1, hole.tween("presence", 1.0), stars.tween("presence", 1.0), run_time=2.0)

    # --- 1. An accretion disk ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(hole.tween("presence", 0.0), stars.tween("presence", 0.3), run_time=0.8)
    retire(scene, hole)
    stage = Stage(DOWN * 0.2, zoom=1.0, yaw=0.0, pitch=0.42, sway=0.03)
    drive(stage, clock, 1.0)
    dark_sphere(stage, (0, 0, 0), 0.55)
    gas = disk_swirl(stage, clock, r_in=0.85, r_out=4.6, count=900, inflow=1.0, speed=1.6, radius=0.03, bands=5)
    show(scene, stage, 1.0)
    play_in(scene, t, 2, *stage.turn(yaw=0.5), run_time=6.0)

    # --- 2. Heat and X-rays ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    rng = np.random.default_rng(cfg.SEED + 222)
    ang = rng.uniform(0, 2 * np.pi, 60)
    rad = rng.uniform(0.85, 1.25, 60)
    xray = GlowDots(lambda: np.column_stack([rad * np.cos(ang + 1.6 * clock.value / rad ** 1.5), rng.normal(0, 0.0, 60),
                                             rad * np.sin(ang + 1.6 * clock.value / rad ** 1.5)]),
                    "#CFE9FF", radius=0.05, reach=3.4, alpha=lambda: 0.4 + 0.6 * np.abs(np.sin(5 * clock.value + ang)))
    xray.presence = 0.0
    stage.add_body(xray)
    stress = chip("angular momentum → outward", cfg.CYAN, cfg.FONT["body"]).move_to(UP * 3.1)
    hot = chip("hot gas · X-rays", "#CFE9FF", cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(stress, shift=DOWN * 0.15), run_time=0.7)
    scene.wait(4.0)
    play_in(scene, t, 3, stage.fade(xray, 1.0), FadeIn(hot, shift=UP * 0.15), *stage.turn(yaw=0.9), run_time=2.4)

    # --- 3. Cygnus X-1 -----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    companion = Ball((-4.9, 0.6, -0.6), 1.2, "#9CC8FF")
    stream_seed = rng.uniform(0, 1, 120)

    def stream() -> np.ndarray:
        s = (stream_seed + 0.25 * clock.value) % 1.0
        p0, p2 = np.array([-3.8, 0.5, -0.4]), np.array([3.6 * np.cos(2.2), 0.0, 3.6 * np.sin(2.2)])
        p1 = np.array([-2.6, 0.9, 2.0])
        return ((1 - s) ** 2)[:, None] * p0 + (2 * (1 - s) * s)[:, None] * p1 + (s ** 2)[:, None] * p2

    flow = GlowDots(stream, "#9CC8FF", radius=0.035)
    for body in (companion, flow):
        body.presence = 0.0
    stage.add_body(Halo(companion, "#9CC8FF", reach=1.6, peak=0.2), companion, flow)
    cyg = chip("Cygnus X-1", cfg.GOLD, cfg.FONT["section"]).move_to(UP * 3.1)
    scene.play(fade_through(stress, cyg), FadeOut(hot), stage.zoom_to(0.8), stage.glide(RIGHT * 1.2 + DOWN * 0.2),
               stage.fade(companion, 1.0), stage.fade(flow, 1.0), run_time=1.6)
    play_in(scene, t, 4, *stage.turn(yaw=0.6), run_time=4.0)

    # --- 4. Stars orbiting something unseen ----------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.7, FadeOut(cyg))
    focus = RIGHT * 2.6 + DOWN * 0.1
    rng2 = np.random.default_rng(cfg.SEED + 223)
    orbits = VGroup()
    movers = VGroup()
    start_clock = clock.value
    for k in range(9):
        a = rng2.uniform(1.2, 2.8)
        e = rng2.uniform(0.2, 0.75)
        rot = rng2.uniform(0, 2 * np.pi)
        period = 6.0 * a ** 1.5
        R = np.array([[np.cos(rot), -np.sin(rot)], [np.sin(rot), np.cos(rot)]])
        pts = pm.kepler_orbit(np.linspace(0, 1, 160), e, a) @ R.T
        orbits.add(polyline([focus + np.array([x, y, 0]) for x, y in pts], cfg.GRID, width=2, opacity=0.6))
        star = glow_dot(focus, cfg.WHITE, 0.06)
        offset = rng2.uniform(0, 1)
        star.add_updater(lambda m, a=a, e=e, R=R, period=period, offset=offset: m.move_to(
            focus + np.append(pm.kepler_orbit(np.array([offset + (clock.value - start_clock) / period]), e, a)[0] @ R.T, 0)))
        movers.add(star)
    unseen = txt("?", 72, cfg.MUTED).move_to(focus + UP * 0.05)
    scene.play(Create(orbits), FadeIn(movers), run_time=1.6)
    play_in(scene, t, 5, FadeIn(unseen), run_time=0.8)

    # --- 5. S2 ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    a_s2 = 3.0
    rot = 2.4
    R = np.array([[np.cos(rot), -np.sin(rot)], [np.sin(rot), np.cos(rot)]])
    s2_path = pm.kepler_orbit(np.linspace(0, 1, 300), pm.S2_ECCENTRICITY, a_s2) @ R.T
    s2_orbit = polyline([focus + np.array([x, y, 0]) for x, y in s2_path], cfg.GOLD, width=4)
    s2 = glow_dot(focus, cfg.GOLD, 0.11)
    s2_start = clock.value
    s2.add_updater(lambda m: m.move_to(focus + np.append(
        pm.kepler_orbit(np.array([0.55 + (clock.value - s2_start) / 7.0]), pm.S2_ECCENTRICITY, a_s2)[0] @ R.T, 0)))
    trail = TracedPath(s2.get_center, stroke_color=cfg.GOLD, stroke_width=6, dissipating_time=1.2)
    period = chip(f"S2: ≈ {fx(round(pm.S2_PERIOD_YR))} years per orbit", cfg.GOLD, cfg.FONT["body"]).move_to(LEFT * 4.2 + UP * 2.6)
    fast = chip("thousands of km/s", cfg.WHITE, cfg.FONT["body"]).next_to(period, DOWN, buff=0.4, aligned_edge=LEFT)
    scene.play(orbits.animate.set_stroke(opacity=0.25), Create(s2_orbit), FadeIn(s2), run_time=1.2)
    scene.add(trail)
    scene.play(FadeIn(period, shift=RIGHT * 0.2), run_time=0.7)
    scene.wait(3.0)
    play_in(scene, t, 6, FadeIn(fast, shift=RIGHT * 0.2), run_time=0.7)

    # --- 6. Four million Suns: Sagittarius A* -----------------------------------------------------------------
    beat(scene, t, 6)
    kepler = eq(r"M = \frac{a^3}{P^2}", cfg.FONT["title"]).move_to(LEFT * 4.2 + DOWN * 0.4)
    units = txt("AU · years · Suns", cfg.FONT["tiny"], cfg.MUTED).next_to(kepler, DOWN, buff=0.25)
    mass = chip(f"≈ {fx(round(pm.s2_mass_msun() / 1e6))} million Suns", cfg.HORIZON, cfg.FONT["section"])
    mass.move_to(LEFT * 4.2 + DOWN * 2.4)
    scene.play(Write(kepler), FadeIn(units), run_time=1.2)
    sgr, _ = hero(scene, focus, zoom=0.1, inclination=1.3, stars=False)
    scene.play(FadeIn(mass, scale=1.05), FadeOut(unseen), sgr.tween("presence", 1.0), run_time=1.2)
    name = txt("Sagittarius A*", cfg.FONT["small"], cfg.GOLD).move_to(focus + DOWN * 0.75)
    scene.play(FadeIn(name), run_time=0.5)
    finish(scene, t, fill=lambda s: [sgr.tween("zoom", 0.13, run_time=s), Indicate(mass, color=cfg.WHITE, scale_factor=1.03,
                                                                                run_time=s)])
