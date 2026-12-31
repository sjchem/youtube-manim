"""Scene 23 — bending light, ringing spacetime. A black disc of radius r_s
with its purple horizon and a dashed gold photon sphere at 1.5 r_s. Exact
Schwarzschild light rays (u'' + u = 3u²/2) arrive from the left one after
another: wide ones bend and leave, rays inside the critical impact parameter
(3√3/2) r_s spiral into the horizon. A photon circles on the photon sphere;
two rays launched just above and below the critical value wind round and
then split — one escapes, one falls: the orbit is unstable. Then a LIGO chip
(14 September 2015): two black holes spiral together over a wireframe sheet,
radiating a computed quadrupole wave pattern, and merge (≈ 3 Suns of energy
carried away). A gold chirp waveform (leading-order inspiral) is drawn across
the bottom, lasting ≈ 0.2 s.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene23LightAndWaves(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "23")
    centre = RIGHT * 1.2 + DOWN * 0.1
    k = 0.85                                         # screen units per r_s

    def ray(b: float, color: str, width: float = 4, max_phi: float = 4 * np.pi) -> VMobject:
        pts = pm.null_geodesic(b, x_start=-10.5, max_phi=max_phi, steps=8000)
        world = [centre + k * np.array([x, y, 0]) for x, y in pts]
        world = [p for p in world if abs(p[0]) < 8.2 and abs(p[1]) < 4.3]
        line = VMobject(stroke_color=color, stroke_width=width)
        return line.set_points_smoothly(world) if len(world) > 2 else line

    # --- 0. The hole and its photon sphere -------------------------------------------------------------------
    disc = Circle(radius=k, stroke_color=cfg.HORIZON, stroke_width=5, fill_color=cfg.VOID, fill_opacity=1).move_to(centre)
    sphere = DashedVMobject(Circle(radius=k * pm.PHOTON_SPHERE, stroke_color=cfg.GOLD, stroke_width=4), num_dashes=40)
    sphere.move_to(centre)
    play_in(scene, t, 1, FadeIn(disc), run_time=1.2)

    # --- 1. Photon sphere at 1.5 r_s ---------------------------------------------------------------------------
    beat(scene, t, 1)
    ph_tag = eq(r"r_{\text{ph}} = \tfrac{3}{2}\,r_s", cfg.FONT["section"], cfg.GOLD).move_to(RIGHT * 5.4 + UP * 2.8)
    scene.play(Create(sphere), Write(ph_tag), run_time=1.4)
    rays = VGroup(*[ray(b * pm.CRITICAL_IMPACT, cfg.GOLD if b > 1 else cfg.CORAL, 3.5)
                    for b in (1.7, 1.35, 1.12, 1.03, 0.93, 0.75, 0.45)])
    play_in(scene, t, 2, LaggedStart(*[Create(r) for r in rays], lag_ratio=0.25), run_time=5.6)

    # --- 2. Unstable orbits ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(rays.animate.set_stroke(opacity=0.25), run_time=0.5)
    orbiting = glow_dot(centre + RIGHT * k * pm.PHOTON_SPHERE, cfg.GOLD, 0.1)
    scene.add(orbiting)
    scene.play(Rotate(orbiting, angle=2 * PI, about_point=centre), run_time=2.4, rate_func=linear)
    out = ray(1.002 * pm.CRITICAL_IMPACT, cfg.GREEN, 5, max_phi=6 * np.pi)
    fall = ray(0.995 * pm.CRITICAL_IMPACT, cfg.WARNING, 5, max_phi=6 * np.pi)
    unstable = chip("unstable: escape or fall", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(Create(out), Create(fall), FadeOut(orbiting), run_time=3.4)
    play_in(scene, t, 3, FadeIn(unstable, shift=UP * 0.15), run_time=0.7)

    # --- 3. LIGO, 14 September 2015 ---------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(disc, sphere, ph_tag, rays, out, fall, unstable)), run_time=0.6)
    month, day, year = pm.LIGO_DATE
    ligo = chip(f"LIGO · {day} {month} {year}", cfg.GOLD, cfg.FONT["section"]).move_to(UP * 3.2)
    play_in(scene, t, 4, FadeIn(ligo, shift=DOWN * 0.15), run_time=0.8)

    # --- 4. Two black holes merge ----------------------------------------------------------------------------
    beat(scene, t, 4)
    clock = Knob(0.0)
    binary = Inspiral(merge_at=10.0, a0=1.8, omega0=1.2)
    stage = Stage(DOWN * 0.5, zoom=1.0, yaw=0.0, pitch=0.48, sway=0.03)
    drive(stage, clock, 1.0)
    field_sheet(stage, lambda X, Z: spiral_wave(X, Z, binary.phase, clock.value, amp=0.45), cfg.SPACETIME, y0=-1.0,
                span_x=7.2, span_z=4.0, nx=64, nz=30, heat_scale=0.5, opacity=0.7)

    def where(sign: float):
        def pos():
            a = binary.separation(clock.value) / 2
            phi = float(binary.phase(clock.value))
            return np.array([sign * a * np.cos(phi), 0.2, sign * a * np.sin(phi)])
        return pos

    one = Ball(where(1), 0.42, "#0A0F1C")
    two = Ball(where(-1), 0.36, "#0A0F1C")
    rims = [FacingRing(one.pos, 0.42, cfg.HORIZON, width=3), FacingRing(two.pos, 0.36, cfg.HORIZON, width=3)]
    merged = Ball((0, 0.2, 0), 0.0, "#0A0F1C")
    merged_rim = FacingRing((0, 0.2, 0), lambda: merged.radius, cfg.HORIZON, width=3)
    stage.add_body(Halo(one, cfg.HORIZON), one, Halo(two, cfg.HORIZON), two, *rims, merged, merged_rim)
    show(scene, stage, 0.8)
    scene.wait(8.6)
    for body in (one, two, *rims):
        body.presence = 0.0
    flash = glow_dot(stage.screen_point((0, 0.2, 0)), cfg.WHITE, 0.2)
    scene.add(flash)
    scene.play(set_attr(stage, merged, "radius", 0.6), flash.animate.scale(4).set_opacity(0), run_time=0.8)
    scene.remove(flash)
    energy = chip(f"≈ {fx(pm.gw150914_radiated_msun())} Suns of energy → waves", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(energy, shift=UP * 0.15), run_time=0.7)
    play_in(scene, t, 5, *stage.turn(yaw=0.4), run_time=3.0)

    # --- 5. The chirp ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(energy), FadeOut(ligo), stage.glide(UP * 0.8), run_time=0.6)
    ts = np.linspace(0, 1.15, 900)
    strain, _ = pm.chirp(ts, t_merge=1.0, f0=6.0)
    strain = strain / np.abs(strain).max()
    wave = VMobject(stroke_color=cfg.GOLD, stroke_width=4).set_points_smoothly(
        [np.array([-6.4 + 12.8 * x / 1.15, -2.6 + 0.75 * y, 0]) for x, y in zip(ts, strain)])
    glow = wave.copy().set_stroke(cfg.GOLD, width=12, opacity=0.15)
    seconds = txt(f"≈ {fx(pm.GW150914['duration_s'], 1)} s", cfg.FONT["body"], cfg.GOLD).move_to(RIGHT * 5.6 + DOWN * 1.6)
    scene.play(Create(glow), Create(wave), FadeIn(seconds), run_time=2.4)
    finish(scene, t, stage)
