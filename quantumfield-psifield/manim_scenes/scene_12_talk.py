"""Scene 12 — Fields that talk. Two sheets, the electron field below and the
light field above: a ripple shakes below, and rings of light run out above it,
joined by faint threads (the coupling). Then the collider: two bunches of
protons race round a glowing 3D ring in opposite directions and meet. Coloured
tracks burst out in every direction. Finally the sleeping Higgs field: one
tall purple ripple jumps up, and at once decays into two rays of light.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene12Talk(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12")

    # --- 0. Linked fields ---------------------------------------------------------------------------------------------
    clock, shake, answer, link = Knob(0.0), Knob(0.0), Knob(-1.0), Knob(0.0)
    stage = Stage((0.0, -0.1, 0.0), zoom=1.08, yaw=-0.35, pitch=0.36, sway=0.03, distance=45)
    drive(stage, clock, 1.0)
    rate = 5.0

    def lower(X, Z):
        size = 0.4 + 0.45 * shake.value
        return calm(X, Z, clock.value, 0.03) + size * packet(X, Z, 0.0, 0.9, k=2.4, width=0.6, phase=rate * clock.value)

    def upper(X, Z):
        return calm(X, Z, clock.value + 3, 0.03) + ring_wave(X, Z, answer.value, amp=0.55, k=3.0, speed=rate / 3.0)

    electron = field_sheet(stage, lower, cfg.ELECTRON, y0=-1.5, span_x=5.6, span_z=2.4, nx=68, nz=21, width=1.6)
    light = field_sheet(stage, upper, cfg.PHOTON, y0=1.4, span_x=5.6, span_z=2.4, nx=68, nz=21, width=1.6, heat_scale=0.3)
    spots = np.array([[x, 0, z] for x in np.linspace(-0.7, 0.7, 5) for z in (-0.4, 0.4)])

    def threads():
        pts = np.repeat(spots, 2, axis=0)
        pts[0::2, 1] = -1.4 + lower(spots[:, 0], spots[:, 2])
        pts[1::2, 1] = pts[0::2, 1] + (1.4 - pts[0::2, 1]) * link.value
        return pts

    ties = Needles(threads, cfg.WHITE, width=2.0, opacity=0.45)
    stage.add_body(ties)
    show(scene, stage, 1.0)
    names = [tracked("electron field", 30, cfg.ELECTRON, 1500).move_to([-5.2, -3.4, 0]),
             tracked("light field", 30, cfg.PHOTON, 1500).move_to([-5.6, 3.5, 0])]
    scene.play(*[FadeIn(n) for n in names], run_time=0.7)
    play_in(scene, t, 1, link.to(stage, 1.0), *stage.turn(yaw=-0.15), run_time=7.5)

    # --- 1. Shake one, the other answers ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(shake.to(stage, 1.0), run_time=1.4)
    answer.value = 0.0
    play_in(scene, t, 2, answer.to(stage, 8.2), *stage.turn(yaw=0.2), run_time=8.2, rate_func=linear)

    # --- 2. The collider ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6, *[FadeOut(n) for n in names])
    ring = Stage((0.0, -0.2, 0.0), zoom=1.15, yaw=-0.4, pitch=0.6, sway=0.0, distance=18)
    lap = Knob(0.0)
    a = np.linspace(0, 2 * np.pi, 121)
    R0 = 3.6
    ring.add_body(Tube(np.column_stack([R0 * np.cos(a), 0 * a, R0 * np.sin(a)]), cfg.STEEL, width=16, opacity=0.55))
    magnets = [Drum((R0 * np.cos(b), 0, R0 * np.sin(b)), 0.24, 0.42, cfg.COLD, axis=(-np.sin(b), 0, np.cos(b)), sectors=2)
               for b in np.linspace(0, 2 * np.pi, 20, endpoint=False) + 0.157]
    ring.add_body(*magnets)
    # Both beams start opposite the meeting point (angle pi/2, nearest the viewer) and meet there after whole laps.
    for sign, color in ((1, cfg.QUARK), (-1, cfg.WHITE)):
        def bunch(sign=sign):
            tail = np.linspace(0, 0.34, 14)
            b = -np.pi / 2 + sign * (lap.value - tail)
            return np.column_stack([R0 * np.cos(b), 0.0 * b + 0.06, R0 * np.sin(b)])
        dots = GlowDots(bunch, color, radius=0.09, reach=3.2)
        dots.bias = 8
        ring.add_body(dots)
    show(scene, ring, 0.7)
    left = time_left(scene, t, 3)
    scene.play(lap.to(ring, 7 * np.pi, rate_func=rate_functions.ease_in_quad), *ring.turn(yaw=0.0, pitch=0.5),
               run_time=left - 0.1)

    # --- 3. New ripples from pure energy -----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    burst = Stage((0.0, 0.0, 0.0), zoom=1.0, yaw=-0.5, pitch=0.25, sway=0.04, distance=16)
    tracks = Tracks(burst, count=44, reach=4.8)
    for c in tracks.curves:
        c.presence = 1.0
    flash = Knob(1.0)
    burst.add_body(GlowDots(np.zeros((1, 3)), cfg.WHITE, radius=0.3, reach=6.0, alpha=lambda: flash.value))
    scene.play(ring.fade(ring, 0.0), run_time=0.2)
    retire_stage(scene, ring)
    burst.refresh()
    scene.add(burst)
    scene.play(tracks.grow.to(burst, 1.0, rate_func=rate_functions.ease_out_cubic), flash.to(burst, 0.0), run_time=2.2)
    play_in(scene, t, 4, *burst.turn(yaw=0.5, pitch=0.35), burst.zoom_to(1.15), run_time=7.6)

    # --- 4. The Higgs ripple ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, burst, 0.6)
    higgs = Stage((0.0, -0.8, 0.0), zoom=1.12, yaw=-0.3, pitch=0.4, sway=0.03, distance=30)
    drive(higgs, clock, 1.0)
    rise, fly = Knob(0.0), Knob(0.0)

    def tall(X, Z):
        r2 = X * X + Z * Z
        return calm(X, Z, clock.value, 0.04) + rise.value * 2.3 * np.exp(-r2 / 0.5) * (0.85 + 0.15 * np.cos(9 * clock.value))

    field_sheet(higgs, tall, cfg.HIGGS, span_x=6.0, span_z=2.6, nx=80, nz=27, heat_scale=1.2)
    s = np.linspace(-0.9, 0.9, 70)
    rays = []
    for d in (mu.unit([1.0, 0.45, 0.2]), mu.unit([-1.0, 0.45, -0.2])):
        def ray(d=d):
            wave = 0.3 * np.exp(-(s / 0.42) ** 2) * np.cos(13 * s - 6 * clock.value)
            return np.array([0, 0.8, 0]) + d * 6.0 * fly.value + np.outer(s, d) + np.outer(wave, [0, 1, 0])
        rays.append(Curve(ray, cfg.PHOTON, width=6))
        rays[-1].presence, rays[-1].bias = 0.0, 15
    higgs.add_body(*rays)
    show(scene, higgs, 0.8)
    scene.play(rise.to(higgs, 1.0), run_time=0.9, rate_func=rate_functions.ease_out_back)
    note = psi_note(f"Higgs boson, {pm.HISTORY['higgs']}: {rd.fixed(pm.higgs_in_protons(), 0)} times a proton's mass", y=-3.35)
    scene.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 4) + 31 / PACE)
    scene.play(rise.to(higgs, 0.0), *[higgs.fade(r, 1.0) for r in rays], fly.to(higgs, 0.25), run_time=0.5, rate_func=linear)
    finish(scene, t, fill=lambda q: [fly.to(higgs, 1.2, rate_func=linear),
                                     *[higgs.fade(r, 0.0, rate_func=rate_functions.ease_in_cubic) for r in rays]])
