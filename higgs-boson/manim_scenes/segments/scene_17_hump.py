"""Sequence 17 — zero becomes unstable. A 3D bowl smoothly develops a central hump and a circular valley. A gold ball follows the computed slope into the valley, supported along the surface normal. Wire fragments are clipped against the ball's visible hemisphere. Short labels explain height as potential energy and distance from the centre as field value. The nonzero minimum replaces the advanced potential formula. An elevated three-quarter view exposes the central hump and circular valley; the framing follows the changing surface so the full landscape remains centred. The approximate 246 GeV background value closes the sequence.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *
from manim_scenes.depth_occlusion import MeshFrontLayer


class Scene17Hump(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "17")

    # --- 0. A hump rises in the middle ---------------------------------------------------------------------------------------------
    s = Knob(0.0)
    stage, mesh = hat_stage(DOWN * 1.6, zoom=1.08, yaw=0.9, pitch=0.85, shape=lambda r: 0.75 * pm.landscape(r, s.value),
                            r_max=1.4, color=cfg.HIGGS, scale_y=1.5)
    mesh.keep_in_frame = True
    r, th = Knob(0.0), Knob(0.8)
    rider = Ball(on_hat(mesh, lambda: r.value, lambda: th.value, lift=0.2), 0.2, cfg.GOLD)
    stage.add_body(rider)
    stage.add_body(MeshFrontLayer(mesh, (rider,)))
    rider.keep_in_frame = True
    show(scene, stage, 1.0)
    shape = txt("the Higgs field's landscape", cfg.FONT["label"], cfg.HIGGS).move_to(UP * 3.3)
    scene.play(FadeIn(shape, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 1, s.to(stage, 1.0, rate_func=smooth), *stage.turn(yaw=0.6), stage.glide(UP * 0.1), run_time=4.0)

    # --- 1. Zero sits on top of the hill ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    balanced = chip("zero field: balanced on top", cfg.GOLD, cfg.FONT["label"]).move_to(UP * 3.3)
    scene.play(fade_through(shape, balanced), run_time=0.9)
    scene.remove(shape)
    cue(scene, t, beat_time(scene, 1) + 4.2)
    unstable = chip("like the pencil: unstable", cfg.RED, cfg.FONT["label"]).move_to(DOWN * 3.45)
    play_in(scene, t, 2, FadeIn(unstable, shift=DOWN * 0.1), *stage.turn(yaw=0.4, pitch=0.85), run_time=2.0)

    # --- 2. The ball rolls off into the valley ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    path = pm.roll_path(lambda x: 0.75 * (4 * x**3 - 4 * x), 0.02, 0.0, 6.0, damping=0.9, gain=4.0)
    roll = Knob(0.0)
    driver = VGroup()
    driver.add_updater(lambda m: setattr(r, "value", pm.sample(path, roll.value)))
    scene.add(driver)
    scene.play(FadeOut(VGroup(balanced, unstable)), roll.to(driver, 0.5, rate_func=linear), run_time=3.0)
    scene.play(roll.to(driver, 1.0, rate_func=linear), run_time=3.0)
    driver.clear_updaters()
    marker = Segment(on_hat(mesh, lambda: 0.0, lambda: th.value, lift=0.02),
                     on_hat(mesh, lambda: r.value, lambda: th.value, lift=0.0), cfg.WHITE, width=4, opacity=0.9,
                     dashed=True)
    stage.add_body(marker)
    hidden(marker)
    notzero = chip("lowest energy: not at zero", cfg.HIGGS, cfg.FONT["label"]).move_to(UP * 3.3)
    play_in(scene, t, 3, stage.fade(marker, 1.0), FadeIn(notzero, shift=DOWN * 0.1), run_time=1.0)

    # --- 3. Read the landscape: height is energy; radius is field value ------------------------------------------------------
    beat(scene, t, 3)
    potential = txt("height = potential energy", cfg.FONT["label"], cfg.WHITE).move_to(UP * 3.3)
    down = txt("centre: unstable", cfg.FONT["small"], cfg.GOLD).move_to(LEFT * 3.0 + DOWN * 3.45)
    up = txt("valley: lowest energy", cfg.FONT["small"], cfg.HIGGS).move_to(RIGHT * 3.1 + DOWN * 3.45)
    scene.play(fade_through(notzero, potential), run_time=0.8)
    scene.remove(notzero)
    cue(scene, t, beat_time(scene, 3) + 3.0)
    scene.play(FadeIn(down), FadeIn(up), run_time=0.8)
    play_in(scene, t, 4, *stage.turn(yaw=0.2, pitch=0.85), run_time=3.0)

    # --- 4. The valley: about 246 GeV --------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(potential, down, up)), run_time=0.6)
    value = boxed(eq(rf"\text{{valley}} \approx {fx(pm.vev_gev(), 0)}\ \text{{GeV}}", cfg.FONT["section"], cfg.HIGGS))
    value.move_to(UP * 3.3)
    scene.play(FadeIn(value, scale=1.06), run_time=0.9)
    finish(scene, t, stage, drift=0.3)
