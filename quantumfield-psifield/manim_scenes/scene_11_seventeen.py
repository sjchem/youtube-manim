"""Scene 11 — Four color-coded 3D sheets introduce the particle families in
the Standard Model. The count changes as each family comes into focus. In a
second view, the ripples share the same patch of space. The families needed
for ordinary matter remain as a familiar apple comes into view.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *

GROUPS = (
    ("quarks", "quarks", cfg.QUARK),
    ("leptons", "electron\n& relatives", cfg.ELECTRON),
    ("forces", "force carriers", cfg.PHOTON),
    ("higgs", "Higgs", cfg.HIGGS),
)


class Scene11Seventeen(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11")
    clock, spread = Knob(0.0), Knob(0.24)
    stage = Stage((-1.7, 0.05, 0.0), zoom=0.98, yaw=-0.42, pitch=0.27, sway=0.02, distance=35)
    drive(stage, clock, 1.0)

    sheets = []
    for index, (_, _, color) in enumerate(GROUPS):
        level = 1.5 - index

        def height(X, Z, k=index):
            x = 1.8 * np.sin(0.33 * clock.value + k)
            return calm(X, Z, clock.value + k, 0.025) + packet(X, Z, x, 0.37, width=0.72, phase=2 * clock.value)

        sheet = field_sheet(stage, height, color, y0=lambda level=level: level * 1.47 * spread.value,
                            span_x=4.35, span_z=1.28, nx=42, nz=9, width=1.6, opacity=0.82)
        sheet.keep_in_frame = True
        sheets.append(sheet)

    show(scene, stage, 0.9)
    scene.play(spread.to(stage, 1.0), *stage.turn(yaw=-0.28), run_time=3.0, rate_func=smooth)
    number = VGroup(txt(str(pm.particle_kinds()), 122, cfg.WHITE),
                    txt("particle kinds", cfg.FONT["body"], cfg.MUTED)).arrange(DOWN, buff=0.18)
    number.move_to(RIGHT * 5.35)
    scene.play(FadeIn(number), run_time=0.8)
    play_in(scene, t, 1, *stage.turn(yaw=-0.15), run_time=5.0)

    beat(scene, t, 1)
    shown = number
    for chosen, ((name, label, color), offset) in enumerate(zip(GROUPS, (0.25, 6 / PACE + 0.2, 17 / PACE + 0.2, 27 / PACE + 0.4))):
        cue(scene, t, beat_time(scene, 1) + offset)
        count = len(pm.STANDARD_MODEL[name])
        key = VGroup(txt(str(count), 108, color), txt(label, cfg.FONT["body"], cfg.WHITE))
        key.arrange(DOWN, buff=0.2).move_to(RIGHT * 5.35)
        scene.play(FadeOut(shown), run_time=0.25)
        scene.play(FadeIn(key), *[stage.fade(sheet, 1.0 if i == chosen else 0.18)
                                 for i, sheet in enumerate(sheets)], run_time=0.6)
        shown = key
    play_in(scene, t, 2, *stage.turn(yaw=0.04), run_time=1.7)

    beat(scene, t, 2)
    scene.play(FadeOut(shown), *[stage.fade(sheet, 0.65) for sheet in sheets],
               stage.glide((0.0, 0.05, 0.0)), run_time=1.0)
    cue(scene, t, beat_time(scene, 2) + 10 / PACE)
    scene.play(spread.to(stage, 0.16), *stage.turn(yaw=0.16, pitch=0.37), run_time=2.2)
    hide(scene, stage, 0.55)

    shared = Stage((0.0, -0.65, 0.0), zoom=1.12, yaw=0.12, pitch=0.43, sway=0.02, distance=30)
    drive(shared, clock, 1.0)
    plane = field_sheet(shared, lambda X, Z: 0.0, cfg.MUTED, span_x=5.2, span_z=1.95,
                        nx=28, nz=8, width=1.2, opacity=0.46)
    plane.keep_in_frame = True
    packets = []
    for index, ((_, _, color), (x, z)) in enumerate(zip(GROUPS, ((-3.1, 0.42), (-1.0, -0.45), (1.0, 0.45), (3.2, -0.42)))):
        def wave(X, Z, x=x, z=z, k=index):
            return 0.055 + packet(X, Z, x + 0.25 * np.sin(clock.value + k),
                                  0.52, z0=z, width=0.64, phase=2.3 * clock.value + k)

        patch = field_sheet(shared, wave, color, span_x=0.96, span_z=0.77, nx=20, nz=9,
                            centre=(x, z), width=1.9)
        patch.keep_in_frame = True
        packets.append(patch)
    caption = chip("same space · schematic", cfg.MUTED).move_to(UP * 3.42)
    show(scene, shared, 0.7, FadeIn(caption))
    play_in(scene, t, 3, *shared.turn(yaw=0.33, pitch=0.47), run_time=3.1)

    beat(scene, t, 3)
    apple = Apple(shared, at=(0.0, 1.52, 0.0), size=1.22, sheet_y=0.06, span=(4.1, 1.48), dots=420)
    hidden(*apple.solid)
    apple.dust.value = 1.0
    apple.spin(0.4)
    scene.play(FadeOut(caption), shared.fade(packets[-1], 0.18),
               *[shared.fade(patch, 0.34) for patch in packets[:-1]], run_time=0.8)
    scene.play(apple.show_cloud(0.82), run_time=0.65)
    scene.play(apple.dust.to(shared, 0.0), *shared.turn(yaw=-0.05, pitch=0.34),
               run_time=3.4, rate_func=smooth)
    scene.play(*apple.show_solid(1.0), apple.show_cloud(0.0), run_time=1.2)
    finish(scene, t, shared, drift=-0.2)
