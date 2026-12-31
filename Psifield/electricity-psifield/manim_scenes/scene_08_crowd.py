"""Scene 08 — The fastest crowd. Pauli (1925): two electrons drift toward the
same glowing seat; the second is turned away to the level above. A stadium
(labelled analogy) fills from the lowest row upward. The picture becomes a
3D sphere of electron velocities in copper, filled to the brim and turning
(Ψ note: the top ones move at about 1,600 km/s). Arrows fan out in every
direction and cancel. Switch on: the whole sphere slides a hair to one side
(shift exaggerated) and a small net arrow appears. The chip compares the
crowd's speed with the drift: about twenty billion times slower.
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *

R = 2.4


class Scene08Crowd(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08")

    # --- 0. Pauli: no two the same ------------------------------------------------------------------------------
    pauli = portrait("pauli", "Wolfgang Pauli", pm.HISTORY["pauli"], height=3.2).move_to(LEFT * 4.6)
    levels = VGroup(*[Line(LEFT * 1.6, RIGHT * 1.6, stroke_color=cfg.MUTED, stroke_width=4, stroke_opacity=0.7)
                      .move_to(RIGHT * 2.6 + UP * (y - 1.2)) for y in (0, 1.2, 2.4)])
    seat = levels[0].get_center() + UP * 0.22
    first = electron_dot(seat + LEFT * 3.0 + UP * 1.6, 0.16)
    second = electron_dot(seat + RIGHT * 3.0 + UP * 1.6, 0.16)
    scene.play(FadeIn(pauli, shift=RIGHT * 0.2), FadeIn(levels), run_time=1.0)
    scene.play(FadeIn(first), FadeIn(second), run_time=0.5)
    scene.play(first.animate.move_to(seat), run_time=1.0)
    scene.play(second.animate(rate_func=rate_functions.ease_out_back).move_to(levels[1].get_center() + UP * 0.22),
               run_time=1.4)
    play_in(scene, t, 1, Indicate(second, scale_factor=1.3, color=cfg.ELECTRON), run_time=1.0)

    # --- 1. A stadium filling up (analogy) ---------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.7)
    rows = VGroup()
    seats = []
    for r in range(7):
        y = -2.6 + 0.78 * r
        half = 2.4 + 0.75 * r
        rows.add(Line([-half, y - 0.18, 0], [half, y - 0.18, 0], stroke_color=cfg.MUTED, stroke_width=3,
                      stroke_opacity=0.55))
        for x in np.linspace(-half + 0.3, half - 0.3, 6 + 2 * r):
            seats.append((r, np.array([x, y, 0.0])))
    tag = chip("analogy", cfg.MUTED).move_to(UP * 3.45)
    scene.play(FadeIn(rows), FadeIn(tag), run_time=0.8)
    fans = VGroup(*[electron_dot(p, 0.12) for _, p in seats])
    scene.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.25) for f in fans], lag_ratio=0.02), run_time=7.0)
    play_in(scene, t, 2, Indicate(VGroup(*fans[-20:]), scale_factor=1.08, color=cfg.WHITE), run_time=1.2)

    # --- 2. The Fermi sea: a sphere of velocities -------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.7)
    stage = Stage((0.0, 0.1, 0.0), zoom=1.22, yaw=0.3, pitch=0.35, sway=0.03)
    pts = pm.fermi_sphere_points(5.0)
    pts = pts / np.abs(pts).max() * R
    shift = Knob(0.0)
    sea = GlowDots(lambda: pts + np.array([shift.value, 0.0, 0.0]), cfg.ELECTRON, radius=0.045, reach=2.2, alpha=0.85)
    angles = np.linspace(0, 2 * np.pi, 73)
    shells = []
    for axis in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        f = mu.frame_from_axis(axis)
        ring = (np.outer(np.cos(angles), f[:, 0]) + np.outer(np.sin(angles), f[:, 1])) * R * 1.03
        shells.append(Curve(lambda rr=ring: rr + np.array([shift.value, 0, 0]), cfg.CYAN, width=2.4, glow=True,
                            opacity=0.6))
    stage.add_body(sea, *shells)
    show(scene, stage, 1.2)
    scene.play(*stage.turn(yaw=0.9, pitch=0.45), run_time=3.0)
    note = psi_note(f"the fastest: about {round(pm.FERMI.v_F_km_s, -2):,.0f} km per second")
    play_in(scene, t, 3, FadeIn(note, shift=UP * 0.1), *stage.turn(yaw=1.6), run_time=6.0)

    # --- 3. Every direction at once: no current ----------------------------------------------------------------------
    beat(scene, t, 3)
    dirs = mu.fibonacci_sphere(10) if hasattr(mu, "fibonacci_sphere") else None
    if dirs is None:
        gold = np.pi * (3 - np.sqrt(5))
        k = np.arange(10)
        y = 1 - 2 * (k + 0.5) / 10
        rad = np.sqrt(1 - y * y)
        dirs = np.column_stack([np.cos(gold * k) * rad, y, np.sin(gold * k) * rad])
    arrows = [Vector(lambda: np.array([shift.value, 0, 0]), lambda d=d: d * R + np.array([shift.value, 0, 0]),
                     cfg.ELECTRON, width=0.06, tip=0.22) for d in dirs]
    for a in arrows:
        a.presence = 0.0
    stage.add_overlay(*arrows)
    scene.play(FadeOut(note), LaggedStart(*[stage.fade(a, 1.0) for a in arrows], lag_ratio=0.1), stage.fade(sea, 0.45),
               run_time=2.5)
    zero = chip("total: zero", cfg.WHITE).move_to(DOWN * 3.1)
    play_in(scene, t, 4, FadeIn(zero, shift=UP * 0.1), *stage.turn(yaw=2.2), run_time=6.0)

    # --- 4. Switch on: the crowd tilts --------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(*[stage.fade(a, 0.0) for a in arrows], stage.fade(sea, 0.85), FadeOut(zero), *stage.turn(yaw=0.0, pitch=0.2),
               run_time=1.5)
    net = Vector((0, 0, 0), lambda: np.array([3.2 * shift.value + 1e-3, 0, 0]), cfg.GOLD, width=0.12, tip=0.36)
    stage.add_overlay(net)
    exaggerated = chip("shift exaggerated", cfg.MUTED).move_to(UP * 3.4)
    scene.play(shift.to(stage, 0.45, rate_func=smooth), FadeIn(exaggerated), run_time=2.5)
    play_in(scene, t, 5, *stage.turn(yaw=0.25), run_time=4.0)

    # --- 5. Twenty billion times slower --------------------------------------------------------------------------------
    beat(scene, t, 5)
    ratio = chip(f"drift ≈ {fx(round(pm.fermi_to_drift() / 1e10) * 10)} billion × slower than the crowd", cfg.GOLD)
    ratio.move_to(DOWN * 3.1)
    scene.play(FadeIn(ratio, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, stage, drift=0.4)
