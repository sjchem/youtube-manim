"""Scene 20 — spinning black holes. Three wireframe bodies turn on a 3D stage:
a blue planet, a golden star and a two-armed galaxy of glowing points. A
spinning disc of gas then contracts: its radius shrinks to a third and its
sector pattern whirls nine times faster (computed from a fixed angular
momentum, I ∝ r²), like a skater pulling in their arms. Roy Kerr's medallion
(1963). a* = cJ/GM² and 0 ≤ |a*| ≤ 1 appear, then the outer horizon
r₊ = (GM/c²)(1 + √(1 − a*²)). Finally a slider drives a* from 0 to 0.998: the
dark horizon sphere shrinks from the dashed Schwarzschild size toward half of
it, with live computed readouts of a* and r₊.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene20SpinningBlackHoles(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "20")
    clock = Knob(0.0)

    # --- 0. Planets, stars, galaxies all rotate --------------------------------------------------------------
    stage = Stage(UP * 0.2, zoom=0.95, yaw=0.0, pitch=0.35, sway=0.02)
    drive(stage, clock, 1.0)
    sphere_mesh(stage, (-5.0, 0, 0), 1.2, cfg.EARTH_BLUE, lat=9, lon=18, spin=lambda: 0.9 * clock.value, opacity=0.85)
    sphere_mesh(stage, (0.0, 0, 0), 1.6, cfg.STAR_SURFACE, lat=11, lon=22, spin=lambda: 0.5 * clock.value, opacity=0.85)
    base = galaxy_points(420, cfg.SEED + 20, radius=1.9)
    radius = np.linalg.norm(base[:, [0, 2]], axis=1)
    stage.add_body(GlowDots(lambda: spin_y(base, 0.6 * clock.value / np.sqrt(0.3 + radius)) + np.array([5.0, 0, 0]),
                            cfg.CYAN, radius=0.03, reach=2.4))
    show(scene, stage, 1.2)
    play_in(scene, t, 1, *stage.turn(pitch=0.5), run_time=2.6)

    # --- 1. Collapse spins it up, like a skater ------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.6)
    size = Knob(1.0)
    phase = Knob(0.0)
    disc_stage = Stage(LEFT * 2.6 + UP * 0.2, zoom=1.0, yaw=0.0, pitch=0.55)
    drive(disc_stage, phase, lambda: 1.2 * float(pm.skater_spin(size.value)))
    disc = Drum((0, 0, 0), 2.2, 0.12, cfg.AMBER, axis=(0, 1, 0), spin=lambda: phase.value, sectors=8, stripe=cfg.WHITE)
    disc_stage.add_body(disc)
    show(scene, disc_stage, 0.8)
    spin_up = readout(r"\omega / \omega_0 =", lambda: float(pm.skater_spin(size.value)), 1, "", cfg.GOLD, size=56)
    spin_up.move_to(RIGHT * 4.0 + UP * 0.6)
    radius_tag = readout(r"r / r_0 =", lambda: size.value, 2, "", cfg.CYAN, size=56).move_to(RIGHT * 4.0 + DOWN * 0.6)
    scene.play(FadeIn(spin_up), FadeIn(radius_tag), run_time=0.6)
    scene.play(size.to(disc_stage, 1 / 3, rate_func=smooth), set_attr(disc_stage, disc, "radius", 2.2 / 3, rate_func=smooth),
               run_time=4.0)
    skater = chip("angular momentum conserved", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 3.1)
    play_in(scene, t, 2, FadeIn(skater, shift=UP * 0.15), run_time=0.8)

    # --- 2. Roy Kerr, 1963 ---------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, disc_stage, 0.6, FadeOut(VGroup(spin_up, radius_tag, skater)))
    spin_up.clear_updaters()
    radius_tag.clear_updaters()
    kerr = portrait("kerr", "Roy Kerr", pm.HISTORY["kerr"], height=3.2).move_to(UP * 0.3)
    play_in(scene, t, 3, FadeIn(kerr, shift=UP * 0.2), run_time=1.0)

    # --- 3. The spin parameter -------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(kerr.animate.scale(0.7).move_to(LEFT * 5.4 + UP * 1.6), run_time=0.8)
    spin = eq([r"a_*", r"=", r"\frac{c\,J}{G M^2}"], cfg.FONT["title"])
    paint(spin, {0: cfg.GOLD}).move_to(RIGHT * 1.0 + UP * 1.4)
    j_tag = txt("J: angular momentum", cfg.FONT["small"], cfg.MUTED).next_to(spin, DOWN, buff=0.4)
    scene.play(Write(spin), run_time=1.6)
    scene.play(FadeIn(j_tag), run_time=0.6)
    scene.wait(3.4)
    bounds = eq(r"0 \le |a_*| \le 1", cfg.FONT["title"], cfg.GOLD).move_to(RIGHT * 1.0 + DOWN * 1.4)
    play_in(scene, t, 4, Write(bounds), run_time=1.4)

    # --- 4. The outer horizon -------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(spin, j_tag, bounds)), FadeOut(kerr), run_time=0.6)
    horizon = boxed(eq(r"r_+ = \frac{GM}{c^2}\left(1 + \sqrt{1 - a_*^2}\right)", cfg.FONT["title"])).move_to(UP * 0.4)
    bl = txt("coordinate radius", cfg.FONT["small"], cfg.MUTED).next_to(horizon, DOWN, buff=0.35)
    scene.play(Write(horizon.body), run_time=2.0)
    play_in(scene, t, 5, FadeIn(horizon.frame), FadeIn(bl), run_time=0.8)

    # --- 5. Spin it up: the horizon shrinks to half ---------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(bl), horizon.animate.scale(0.62).to_edge(UP, buff=0.35), run_time=0.7)
    a = Knob(0.0)
    k = 1.25
    view = Stage(LEFT * 2.4 + DOWN * 0.4, zoom=1.0, pitch=0.3, sway=0.02)
    drive(view, clock, 1.0)
    ball = Ball((0, 0, 0), k * 2.0, "#0A0F1C")
    ball_rim = FacingRing((0, 0, 0), lambda: ball.radius, cfg.HORIZON, width=4)
    schwarz = Curve(np.array([[2 * k * np.cos(u), 2 * k * np.sin(u), 0] for u in np.linspace(0, 2 * np.pi, 80)]), cfg.MUTED,
                    width=3, glow=False, dashed=True)
    sphere_mesh(view, (0, 0, 0), lambda: ball.radius * 1.01, cfg.HORIZON, lat=9, lon=18,
                        spin=lambda: 2.0 * a.value * clock.value, opacity=0.35)
    view.add_body(Halo(ball, cfg.HORIZON, reach=1.5, peak=0.14), ball, ball_rim, schwarz)
    show(scene, view, 0.6)
    a_read = readout(r"a_* =", lambda: a.value, 3, "", cfg.GOLD, size=60).move_to(RIGHT * 4.0 + UP * 0.6)
    r_read = readout(r"r_+ =", lambda: pm.kerr_horizon(a.value), 2, "GM/c²", cfg.HORIZON, size=60).move_to(RIGHT * 4.0 + DOWN * 0.7)
    coordinate = txt("coordinate radius", cfg.FONT["small"], cfg.MUTED).next_to(r_read, DOWN, buff=0.35)
    scene.play(FadeIn(a_read), FadeIn(r_read), FadeIn(coordinate), run_time=0.6)
    scene.play(a.to(view, 0.998, rate_func=smooth), set_attr(view, ball, "radius", k * pm.kerr_horizon(0.998), rate_func=smooth),
               run_time=5.0)
    finish(scene, t, view, drift=0.4)
