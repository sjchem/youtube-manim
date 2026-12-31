"""Scene 14 — The weight of an apple. A 3D balance gives way to a rotating
proton. A hundred tiles give its mass a scale. One rose tile represents the
sum of the quark masses. The other tiles light up as the field and the quarks'
motion appear. E = mc² connects the energy in the proton with its mass.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene14Weight(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14")

    # --- 0. The apple on a balance ----------------------------------------------------------------------------------------
    clock, tilt, drop = Knob(0.0), Knob(0.0), Knob(1.0)
    stage = Stage((0.0, -0.3, 0.0), zoom=1.05, yaw=-0.35, pitch=0.22, sway=0.03, distance=20)
    drive(stage, clock, 1.0)
    pivot = np.array([0.0, 1.9, 0.0])

    def arm(sign):
        return pivot + 2.7 * np.array([sign * np.cos(tilt.value), sign * np.sin(tilt.value), 0.0])

    def pan(sign):
        return arm(sign) + [0, -2.1, 0]

    stage.add_body(Drum((0, -1.9, 0), 0.9, 0.12, cfg.STEEL, axis=(0, 1, 0), sectors=2, stripe=cfg.STEEL),
                   Tube(np.array([[0, -1.9, 0], [0, 1.9, 0]]), cfg.STEEL, width=12),
                   Tube(lambda: np.array([arm(-1), arm(1)]), cfg.STEEL, width=11), Ball(pivot, 0.16, cfg.GOLD, layers=12))
    for sign in (-1, 1):
        stage.add_body(Drum(lambda s=sign: pan(s), 0.95, 0.05, cfg.GOLD, axis=(0, 1, 0), sectors=2, stripe=cfg.GOLD))
        for a in (0.5, 2.6, 4.7):
            stage.add_body(Segment(lambda s=sign: arm(s), lambda s=sign, a=a: pan(s) + 0.92 * np.array([np.cos(a), 0, np.sin(a)]),
                                   cfg.MUTED, width=2, opacity=0.7))
    apple = Apple(stage, size=0.72)
    for b in apple.solid:
        b.bias += 3
    keep = apple.place
    apple.place = lambda local: keep(local) + pan(-1) + [0, 0.68 + 1.6 * drop.value, 0]
    show(scene, stage, 0.9)
    scene.play(drop.to(stage, 0.0), run_time=1.0, rate_func=rate_functions.ease_in_quad)
    scene.play(tilt.to(stage, 0.24), run_time=1.0, rate_func=rate_functions.ease_out_back)
    play_in(scene, t, 1, *stage.turn(yaw=-0.1), run_time=4.2)

    # --- 1. Weigh the quarks -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    deep = Stage((0.0, 0.0, 0.0), zoom=1.7, yaw=-0.2, pitch=0.2, sway=0.05, distance=16)
    proton = Proton(deep, clock, size=1.1)
    drive(deep, clock, 1.0)
    for b in (*proton.strings, proton.sea):
        b.presence = 0.0
    dive(scene, stage, deep, run_time=1.6, out=1.2)
    rim = Halo(Ball((0, 0, 0), 1.0, cfg.QUARK), cfg.QUARK, reach=2.2, layers=14, peak=0.2)
    rim.presence, rim.bias = 0.0, -40
    deep.add_body(rim)
    scene.play(deep.fade(rim, 1.0), run_time=1.0)
    play_in(scene, t, 2, *deep.turn(yaw=0.4), run_time=8.0)

    # --- 2. One percent ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(deep.glide((-3.9, 0.1, 0.0)), deep.zoom_to(1.25), run_time=1.0)
    lit = int(round(pm.quark_mass_percent()))
    tiles = VGroup(*[
        Square(side_length=0.33, stroke_width=1.35,
               stroke_color=cfg.QUARK if i < lit else cfg.GRID,
               fill_color=cfg.QUARK if i < lit else cfg.PANEL_2, fill_opacity=0.95)
        for i in range(100)
    ]).arrange_in_grid(rows=10, cols=10, buff=0.07).move_to(RIGHT * 3.35 + DOWN * 0.06)
    heading = tracked("proton mass", 34, cfg.WHITE).move_to(RIGHT * 3.35 + UP * 2.85)
    share = chip(f"≈ {lit}%  ·  quark masses", cfg.QUARK).move_to(RIGHT * 3.35 + DOWN * 3.08)
    scene.play(FadeIn(tiles), FadeIn(heading), run_time=1.0)
    cue(scene, t, beat_time(scene, 2) + 14 / PACE)
    scene.play(FadeIn(share, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 3, *deep.turn(yaw=0.55), run_time=3.4)

    beat(scene, t, 3)
    rest = chip(f"≈ {100 - lit}%  ·  motion and fields", cfg.GLUON).move_to(share)
    scene.play(*proton.show(glue=1.0), FadeOut(share), run_time=1.0)
    rows = [VGroup(*tiles[max(lit, start):start + 10]) for start in range(0, 100, 10)]
    scene.play(LaggedStart(*[row.animate.set_fill(cfg.GLUON, opacity=0.85) for row in rows],
                           lag_ratio=0.18), run_time=3.1)
    scene.play(FadeIn(rest, shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 23 / PACE)
    law = boxed(eq(r"E = mc^2", cfg.FONT["title"]), cfg.GOLD).move_to(LEFT * 3.9 + UP * 3.1)
    scene.play(FadeIn(law, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 4, *deep.turn(yaw=0.9), run_time=4.2)

    # --- 4. Not stuff, but activity -----------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, deep, 0.7, FadeOut(tiles), FadeOut(heading), FadeOut(law), FadeOut(rest))
    glow_stage = Stage((0.0, 0.0, 0.0), zoom=1.15, yaw=-0.2, pitch=0.3, sway=0.04)
    drive(glow_stage, clock, 1.0)
    fruit = Apple(glow_stage, size=2.0, dots=900, dust_color=cfg.GLUON)
    fruit.spin(0.4)
    still = fruit.cloud.points
    rng = np.random.default_rng(cfg.SEED + 14)
    phase = rng.uniform(0, 6, (900, 3))
    fruit.cloud.points = lambda: still() + 0.07 * np.sin(9 * clock.value + phase)
    show(scene, glow_stage, 0.8)
    scene.play(*[glow_stage.fade(b, 0.32) for b in fruit.solid], fruit.show_cloud(1.0), run_time=2.4)
    scene.play(*glow_stage.turn(yaw=0.0, pitch=0.4), glow_stage.zoom_to(1.3), run_time=4.6)
    finish(scene, t, glow_stage, drift=0.2)
