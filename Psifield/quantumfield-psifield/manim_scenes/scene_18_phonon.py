"""Scene 18 — The sound that is a particle. A perfectly smooth glowing sheet
ripples; bright lumps ride it (phonons). The camera falls toward it and the
sheet turns out to be a crystal: 3D layers of atoms joined by springs, carrying
the same wave. A small round creature with two eyes sits inside, riding the
wave; the atoms fade and, from where it sits, only the smooth field is left.
Pull back until it is a speck on one wide, smooth sheet: could that be us?
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene18Phonon(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "18")
    clock = Knob(0.0)
    stage = Stage((0.0, -0.2, 0.0), zoom=1.0, yaw=-0.35, pitch=0.42, sway=0.02, distance=30)
    drive(stage, clock, 1.0)
    crystal = Crystal(stage, clock, nx=17, nz=7, layers=3)
    solid = [*crystal.atoms, *crystal.bonds]
    for part in solid:
        part.keep_in_frame = True
    half_span = float(crystal.X.max())
    hidden(*solid)
    smooth_sheet = field_sheet(stage, crystal.smooth_height, cfg.CYAN, span_x=half_span, span_z=float(crystal.Z.max()), nx=60, nz=17, heat_scale=0.42)
    smooth_sheet.bias = 40
    smooth_sheet.keep_in_frame = True

    # --- 0. Not so fast ---------------------------------------------------------------------------------------------------
    show(scene, stage, 1.2)
    play_in(scene, t, 1, *stage.turn(yaw=-0.25), run_time=3.8)

    # --- 1. It behaves just like a field --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(*stage.turn(yaw=-0.1, pitch=0.36), stage.zoom_to(1.1), run_time=3.4)
    k0, om = 0.9, 2 * np.sin(0.9 * 0.55 / 2) / 0.55

    def lumps():
        # Lumps sit on successive crests and travel with them.
        x = ((np.pi / 2 + om * clock.value + 2 * np.pi * np.arange(-3, 3)) / k0 + half_span) % (6 * 2 * np.pi / k0) - half_span
        x = np.where(np.abs(x) < half_span - 0.16, x, 50.0)
        return np.column_stack([x, crystal.smooth_height(x, 0) + 0.25, 0 * x])

    beads = GlowDots(lambda: lumps()[np.abs(lumps()[:, 0]) < 7], cfg.GOLD, radius=0.15, reach=3.4)
    beads.presence, beads.bias = 0.0, 60
    stage.add_body(beads)
    scene.play(stage.fade(beads, 1.0), run_time=1.0)
    cue(scene, t, beat_time(scene, 1) + 24 / PACE)
    name = tracked("phonons", 40, cfg.GOLD).move_to(UP * 3.2)
    scene.play(FadeIn(name), run_time=0.7)

    # --- 2. Zoom in: a crystal --------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(name), stage.fade(beads, 0.0), stage.zoom_to(1.23), run_time=1.6, rate_func=rate_functions.ease_in_quad)
    scene.play(stage.zoom_to(1.32), stage.fade(smooth_sheet, 0.0), *[stage.fade(b, 1.0) for b in solid], *stage.turn(yaw=0.15, pitch=0.3),
               run_time=2.4, rate_func=rate_functions.ease_out_quad)
    play_in(scene, t, 3, *stage.turn(yaw=0.35, pitch=0.24), stage.zoom_to(1.24), run_time=7.0)

    # --- 3. The creature inside ----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    perch = lambda: np.array([0.0, 0.42 + float(crystal.smooth_height(np.array(0.0), 0.0)), 0.55])  # noqa: E731
    body = Ball(perch, 0.33, cfg.GREEN, layers=26)
    eyes, pupils = [], []
    for s in (-1, 1):
        eyes.append(Ball(lambda s=s: perch() + [0.13 * s, 0.07, 0.29], 0.095, cfg.WHITE, layers=8))
        pupils.append(Ball(lambda s=s: perch() + [0.13 * s + 0.03 * np.sin(0.8 * clock.value), 0.07, 0.385], 0.046, "#0D111C",
                           layers=6))
    parts = [body, *eyes, *pupils]
    for i, b in enumerate(parts):
        b.presence, b.bias = 0.0, 70 + i
    stage.add_body(*parts)
    scene.play(*[stage.fade(b, 1.0) for b in parts], *stage.turn(yaw=0.0, pitch=0.22), run_time=1.2)
    cue(scene, t, beat_time(scene, 3) + 9 / PACE)
    scene.play(*[stage.fade(b, 0.0) for b in solid], stage.fade(smooth_sheet, 1.0), run_time=2.0)
    play_in(scene, t, 4, stage.zoom_to(1.28), *stage.turn(yaw=-0.15, pitch=0.32), run_time=5.4)

    # --- 4. Could we be that creature? ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    finish(scene, t, fill=lambda q: [stage.zoom_to(1.02, rate_func=smooth), *stage.turn(yaw=-0.35, pitch=0.46, rate_func=smooth)])
