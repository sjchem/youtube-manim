"""Scene 04 — Invisible lines. Two 3D bar magnets drift together, north to
north, and bounce apart across empty space. One magnet stays; computed field
lines grow out of it in a flat slice, with iron-filing needles turning to
follow them, and then the whole pattern wraps round the magnet in 3D as the
camera circles. Michael Faraday's portrait. A compass needle nearby turns as
the magnet swings: the field does the pushing.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene04Lines(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04")

    # --- 0. Two magnets push across nothing --------------------------------------------------------------------
    pair = Stage((0.0, 0.0, 0.0), zoom=1.35, yaw=-0.35, pitch=0.35, sway=0.04)
    gap = Knob(3.9)
    left = Magnet(pair, at=lambda: np.array([-gap.value, 0, 0]), wraps=0)
    right = Magnet(pair, at=lambda: np.array([gap.value, 0, 0]), wraps=0, flip=True)
    show(scene, pair, 1.0)
    scene.play(gap.to(pair, 1.75), run_time=2.0, rate_func=smooth)
    scene.play(gap.to(pair, 3.3), run_time=1.0, rate_func=rate_functions.ease_out_cubic)
    scene.play(gap.to(pair, 1.7), *pair.turn(yaw=0.0), run_time=1.8, rate_func=smooth)
    play_in(scene, t, 1, gap.to(pair, 3.5), run_time=1.6, rate_func=rate_functions.ease_out_cubic)

    # --- 1. Faraday: the space is full of lines --------------------------------------------------------------------
    beat(scene, t, 1)
    face = portrait("faraday", "Michael Faraday", "1830s", height=3.6).move_to(LEFT * 5.0 + UP * 0.2)
    stage = Stage((2.55, 0.0, 0.0), zoom=0.82, yaw=0.0, pitch=0.12, sway=0.02, distance=30)
    magnet = Magnet(stage, angles=(1.17, 1.44, 1.85), wraps=6, unit=1.16)
    for curve in magnet.slice + magnet.lines:
        curve.keep_in_frame = True
    hide(scene, pair, 0.7)
    show(scene, stage, 0.8, FadeIn(face, shift=RIGHT * 0.15))
    cue(scene, t, beat_time(scene, 1) + 17 / PACE)
    magnet.reach.value = 0.02
    for line in magnet.slice:
        line.presence = 1.0
    play_in(scene, t, 2, magnet.reach.to(stage, 1.0), run_time=3.2, rate_func=smooth)

    # --- 2. Filings on paper, then the whole space ---------------------------------------------------------------------
    beat(scene, t, 2)
    rng = np.random.default_rng(cfg.SEED + 4)
    filings = Knob(0.0)
    spots = [(x, y) for x, y in zip(rng.uniform(-3.9, 3.9, 210), rng.uniform(-2.95, 2.95, 210))
             if not (abs(x) < 1.5 and abs(y) < 0.45)]
    P = np.array(spots)
    fx, fy = pm.dipole_field(P[:, 0] / 1.3, P[:, 1] / 1.3)
    goal = np.arctan2(fy, fx)
    begin = goal + rng.uniform(-1.4, 1.4, len(goal))

    def needle_ends():
        a = begin + (goal - begin) * filings.value
        d = 0.10 * np.column_stack([np.cos(a), np.sin(a), 0 * a])
        c = np.column_stack([P, np.zeros(len(P))])
        pts = np.empty((2 * len(P), 3))
        pts[0::2], pts[1::2] = c - d, c + d
        return pts

    dust = Needles(needle_ends, "#C9D6E2", width=2.6)
    dust.presence = 0.0
    stage.add_body(dust)
    scene.play(FadeOut(face), stage.glide((0.0, 0.0, 0.0)), stage.zoom_to(1.12), *[stage.fade(c, 0.25) for c in magnet.slice],
               run_time=0.9)
    scene.play(stage.fade(dust, 1.0), run_time=0.6)
    scene.play(filings.to(stage, 1.0), *[stage.fade(c, 0.9) for c in magnet.slice], run_time=2.0)
    cue(scene, t, beat_time(scene, 2) + 18 / PACE)
    scene.play(stage.fade(dust, 0.0), *magnet.show_lines(0.8), *stage.turn(yaw=-0.5, pitch=0.35), stage.zoom_to(0.98),
               run_time=2.0)
    play_in(scene, t, 3, *stage.turn(yaw=-0.75, pitch=0.42), run_time=3.0)

    # --- 3. The field does the pushing ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(*stage.turn(yaw=-0.2, pitch=0.5), stage.zoom_to(0.9), run_time=9.0)
    swing = Knob(0.0)
    spot = np.array([0.0, 0.0, 2.8])

    def needle():
        a = np.pi + swing.value
        return 0.62 * np.array([np.cos(a), 0.0, np.sin(a)])

    hub = Ball(spot, 0.13, cfg.WHITE, layers=10)
    arrow = Vector(lambda: spot - needle(), lambda: spot + needle(), cfg.WHITE, width=0.13, tip=0.34)
    hidden(hub, arrow)
    stage.add_body(hub)
    stage.add_overlay(arrow)
    swing.value = 1.6
    scene.play(stage.fade(hub, 1.0), stage.fade(arrow, 1.0), *[stage.fade(c, 0.35) for c in magnet.lines], run_time=0.9)
    scene.play(swing.to(stage, -0.45), run_time=1.0, rate_func=smooth)
    scene.play(swing.to(stage, 0.2), run_time=0.8, rate_func=smooth)
    play_in(scene, t, 4, swing.to(stage, 0.0), *stage.turn(yaw=0.0), run_time=2.2, rate_func=smooth)

    # --- 4. The magnetic field --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    name = chip("the magnetic field", cfg.B_FIELD, cfg.FONT["body"]).move_to(DOWN * 3.25)
    scene.play(*[stage.fade(c, 0.85) for c in (*magnet.lines, *magnet.slice)], FadeIn(name), run_time=0.9)
    finish(scene, t, stage, drift=0.35)
