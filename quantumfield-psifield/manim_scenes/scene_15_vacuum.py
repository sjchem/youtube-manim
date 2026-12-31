"""Scene 15 — The restless vacuum. The apple, air and light fade away.
A purple 3D grid represents a field in its lowest-energy state. Three
modeled measurement samples appear in turn, with a pause to compare their
shapes. A final caption identifies the vacuum as the lowest-energy state.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene15Vacuum(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15")
    clock = Knob(0.0)

    # --- 0. Take everything away ----------------------------------------------------------------------------------------
    stage = Stage((0.0, 0.0, 0.0), zoom=1.08, yaw=-0.3, pitch=0.3, sway=0.03, distance=26)
    drive(stage, clock, 1.0)
    apple = Apple(stage, at=(0.0, 0.2, 0.0), size=1.5)
    apple.spin(0.4)
    rng = np.random.default_rng(cfg.SEED + 15)
    home, phase = rng.uniform([-6, -2.6, -2.5], [6, 3.0, 2.5], (240, 3)), rng.uniform(0, 6, (240, 3))
    air = GlowDots(lambda: home + 0.25 * np.sin(0.9 * clock.value + phase), "#BFD3E6", radius=0.03, reach=2.4, alpha=0.7)
    s = np.linspace(-7, 7, 260)
    ray = Curve(lambda: np.column_stack([s, 2.3 + 0.32 * np.sin(5 * s - 6 * clock.value), 0 * s - 1.0]), cfg.PHOTON, width=5)
    stage.add_body(air, ray)
    show(scene, stage, 0.9)
    cue(scene, t, 6 / PACE)
    scene.play(*apple.show_solid(0.0), apple.show_cloud(0.0), run_time=1.1)
    scene.play(stage.fade(air, 0.0), run_time=1.1)
    cue(scene, t, 14 / PACE)
    scene.play(stage.fade(ray, 0.0), run_time=1.0)

    # --- 1. The field itself stays ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    stage.drop(*apple.solid, apple.cloud, air, ray)
    fields = [pm.VacuumField(cfg.SEED + k) for k in range(4)]
    tremble, mix = Knob(0.0), Knob(0.0)

    def height(X, Z):
        k = int(np.floor(mix.value))
        f = mix.value - k
        w = f * f * (3 - 2 * f)
        a = fields[k].value(X, Z, 0.0)
        b = fields[k + 1].value(X, Z, 0.0) if f > 0 else a
        return tremble.value * 0.60 * ((1 - w) * a + w * b)

    sheet = field_sheet(stage, height, cfg.HIGGS, y0=-0.6, span_x=5.9, span_z=2.5, nx=61, nz=22, presence=0.0, heat_scale=0.85,
                        width=1.6)
    sheet.keep_in_frame = True
    stage.zoom = 1.12
    play_in(scene, t, 2, stage.fade(sheet, 1.0), *stage.turn(yaw=-0.2, pitch=0.42), run_time=4.0)

    # --- 2. Never perfectly still ---------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    cue(scene, t, beat_time(scene, 2) + 9 / PACE)
    scene.play(tremble.to(stage, 1.0), run_time=3.0, rate_func=smooth)
    play_in(scene, t, 3, *stage.turn(yaw=0.05, pitch=0.5), run_time=6.0)

    # --- 3. A different pattern each time ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    label = chip("simulated measurement samples", cfg.HIGGS).move_to(DOWN * 3.45)
    scene.play(FadeIn(label, shift=UP * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 12 / PACE)
    for k in (1, 2, 3):
        scene.play(mix.to(stage, k), run_time=0.8, rate_func=smooth)
        play_in(scene, t, 4, *stage.turn(yaw=stage.yaw + 0.05), run_time=0.7)

    beat(scene, t, 4)
    definition = chip("vacuum · lowest-energy state", cfg.HIGGS).move_to(DOWN * 3.45)
    scene.play(FadeOut(label), run_time=0.45)
    scene.play(FadeIn(definition), *stage.turn(yaw=-0.2, pitch=0.60), run_time=1.2)
    finish(scene, t, stage, drift=0.22)
