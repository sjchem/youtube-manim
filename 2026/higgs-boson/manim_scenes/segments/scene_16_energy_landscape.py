"""Sequence 16 — an energy landscape. A ball follows a computed damped path toward a low point. A 3D bowl then represents potential energy against field value. Its minimum has zero background, while the field and quantum fluctuations remain. A supported sphere rocks on the surface; local foreground wire fragments give the correct depth as the camera turns. An elevated three-quarter camera centres the whole bowl and reveals its minimum. Explanatory captions take turns below the model. Wobbles picture particle excitations, not literal waves in a material substance.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *
from manim_scenes.depth_occlusion import MeshFrontLayer


class Scene16EnergyLandscape(Scene):
    def construct(self) -> None:
        play_scene(self)


def hills(x: float) -> float:
    """A schematic hilly landscape (energy against position) with its lowest dip near x ≈ 0.9."""
    return 0.32 * np.cos(2.4 * x) + 0.16 * (x - 0.6) ** 2


def hills_slope(x: float) -> float:
    return -0.32 * 2.4 * np.sin(2.4 * x) + 0.32 * (x - 0.6)


def play_scene(scene: Scene) -> None:
    t = start(scene, "16")

    # --- 0. A ball rolls downhill -----------------------------------------------------------------------------------------------
    axes = plot_axes((-3.0, 3.0, 1), (-0.6, 2.4, 1), x_length=11.0, y_length=4.6, at=DOWN * 0.4, x_label=r"\text{position}",
                     y_label=r"\text{energy}", label_size=cfg.FONT["small"])
    ground = landscape_curve(axes, hills, -2.9, 2.9, cfg.STEEL)
    path = pm.roll_path(hills_slope, -2.5, 0.0, 6.0, damping=1.5, gain=8.0)
    roll = Knob(0.0)
    ball = bead(ORIGIN, cfg.HIGGS, 0.2, glow=0.7)

    def on_ground(m):
        x = pm.sample(path, roll.value)
        p = axes.c2p(x, hills(x))
        m.move_to(p + UP * 0.22)

    ball.add_updater(on_ground)
    title = txt("potential energy as a landscape", cfg.FONT["label"], cfg.WHITE).move_to(UP * 3.0)
    scene.play(FadeIn(axes), Create(ground), FadeIn(title), run_time=1.2)
    scene.add(ball)
    scene.play(roll.to(ball, 1.0, rate_func=linear), run_time=5.0)
    lowest = txt("lowest point", cfg.FONT["small"], cfg.HIGGS).next_to(ball, DOWN, buff=0.45)
    play_in(scene, t, 1, FadeIn(lowest, shift=UP * 0.1), run_time=0.7)

    # --- 1. An ordinary field: a bowl ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ball.clear_updaters()
    scene.play(FadeOut(VGroup(axes, ground, ball, title, lowest)), run_time=0.6)
    stage, mesh = hat_stage(DOWN * 1.6, zoom=1.08, yaw=0.3, pitch=0.85, shape=lambda r: 0.75 * pm.bowl(r), r_max=1.4,
                            color=cfg.LEPTON)
    mesh.keep_in_frame = True
    r, th = Knob(0.0), Knob(0.8)
    rider = Ball(on_hat(mesh, lambda: r.value, lambda: th.value, lift=0.2), 0.2, cfg.HIGGS)
    stage.add_body(rider)
    stage.add_body(MeshFrontLayer(mesh, (rider,)))
    rider.keep_in_frame = True
    name = txt("an ordinary field: a bowl", cfg.FONT["label"], cfg.LEPTON).move_to(UP * 3.3)
    show(scene, stage, 1.2, FadeIn(name, shift=DOWN * 0.1))
    zero = chip("zero background value", cfg.LEPTON, cfg.FONT["label"]).move_to(DOWN * 3.45)
    scene.play(FadeIn(zero, shift=DOWN * 0.1), *stage.turn(yaw=0.6), run_time=1.2)
    cue(scene, t, beat_time(scene, 1) + 6.0)
    empty = caption("lowest energy: the field still exists", cfg.WHITE, y=-3.45)
    fit_width(empty, 13.6)
    play_in(scene, t, 2, fade_through(zero, empty), *stage.turn(yaw=0.9), run_time=2.0)
    scene.remove(zero)

    # --- 2. A little energy: wobbles are particles --------------------------------------------------------------------------------
    beat(scene, t, 2)
    wob = Knob(0.0)
    driver = VGroup()
    driver.add_updater(lambda m: setattr(r, "value", 0.55 * np.exp(-0.12 * wob.value) * np.sin(2.6 * wob.value)))
    scene.add(driver)
    particles = chip("wobbles = the field's particles", cfg.LEPTON, cfg.FONT["label"]).move_to(DOWN * 3.45)
    scene.play(fade_through(empty, particles), wob.to(driver, 1.6, rate_func=linear), run_time=1.6)
    scene.remove(empty)
    finish(scene, t, stage, drift=0.2, fill=lambda s: [wob.to(driver, 1.6 + s, rate_func=linear)])
    driver.clear_updaters()
