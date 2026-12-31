"""Scene 01 — The apple (cold open). A lit 3D apple turns in the dark. The
camera falls into it, scale by scale: drifting water molecules, one atom with
its shimmering electron cloud and tiny nucleus, then a proton with three
quarks tied by gluon strings. Then the pieces run out: a wide blue field sheet
opens and particles turn out to be ripples running across it. The film's
question arrives over the moving sheet.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene01Apple(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")

    # --- 0. An apple in the dark -------------------------------------------------------------------------
    stage = Stage((0.0, -0.1, 0.0), zoom=1.15, yaw=-0.4, pitch=0.30, sway=0.03)
    apple = Apple(stage, size=1.9)
    apple.spin(0.45)
    show(scene, stage, 1.6)
    play_in(scene, t, 1, *stage.turn(pitch=0.42), stage.zoom_to(1.4), run_time=5.8, rate_func=smooth)

    # --- 1. Molecules, then atoms --------------------------------------------------------------------------
    beat(scene, t, 1)
    clock = Knob(0.0)
    wet = Stage((0.0, 0.0, 0.0), zoom=1.0, yaw=-0.3, pitch=0.2, sway=0.05)
    molecules(wet, clock)
    drive(wet, clock, 1.0)
    scene.play(*stage.turn(yaw=0.0), stage.zoom_to(1.7), run_time=1.2)
    dive(scene, stage, wet, run_time=1.6, out=1.35)
    play_in(scene, t, 2, *wet.turn(yaw=0.25), wet.zoom_to(1.2), run_time=2.6)
    beat_clock = Knob(0.0)
    inside = Stage((0.0, 0.0, 0.0), zoom=1.5, yaw=-0.3, pitch=0.25, sway=0.04)
    atom = Atom(inside, beat_clock, size=1.35, dots=420)
    atom.cloud.keep_in_frame = True
    drive(inside, beat_clock, 1.0)
    left = time_left(scene, t, 2)
    dive(scene, wet, inside, run_time=min(1.6, left - 0.1), out=1.18)

    # --- 2. Electrons, nucleus, quarks -----------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(*inside.turn(yaw=0.2), inside.zoom_to(1.58), run_time=3.0)
    scene.play(inside.fade(atom.cloud, 0.24), inside.zoom_to(1.64), run_time=2.0)
    quark_clock = Knob(0.0)
    deep = Stage((0.0, 0.0, 0.0), zoom=1.55, yaw=-0.2, pitch=0.2, sway=0.05)
    Proton(deep, quark_clock, size=1.1)
    drive(deep, quark_clock, 1.0)
    dive(scene, inside, deep, run_time=1.5, out=1.06)
    play_in(scene, t, 3, *deep.turn(yaw=0.5), deep.zoom_to(1.75), run_time=4.6)

    # --- 3. Ripples in a field ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(*deep.turn(yaw=0.7), deep.zoom_to(2.0), run_time=3.6)
    wave = Knob(0.0)
    sheet_stage = Stage((0.0, -0.3, 0.0), zoom=1.1, yaw=-0.45, pitch=0.42, sway=0.03, distance=30)
    amp = Knob(0.0)

    def height(X, Z):
        s = wave.value
        return (calm(X, Z, s) + amp.value * (packet(X, Z, -3.0 + 0.45 * s, 0.62, z0=0.7, phase=4 * s)
                                            + packet(X, Z, 3.6 - 0.40 * s, 0.55, z0=-0.8, phase=-4 * s)))

    sheet = field_sheet(sheet_stage, height, cfg.ELECTRON, span_x=6.15, span_z=2.65, nx=68, nz=19)
    sheet.keep_in_frame = True
    drive(sheet_stage, wave, 1.0)
    dive(scene, deep, sheet_stage, run_time=1.8, out=1.20)
    scene.play(amp.to(sheet_stage, 1.0), run_time=1.6)
    play_in(scene, t, 4, *sheet_stage.turn(yaw=-0.05, pitch=0.5), sheet_stage.zoom_to(1.09), run_time=7.4)

    # --- 4. The question -----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    question = title_card("What is the field\nmade of?", "the child's last question").scale(0.90).move_to(UP * 1.65)
    scene.play(sheet_stage.fade(sheet_stage, 0.45), sheet_stage.glide((0.0, -1.55, 0.0)), run_time=0.9)
    scene.play(FadeIn(question, shift=UP * 0.15), run_time=1.0)
    finish(scene, t, sheet_stage, fill=lambda s: [question.animate(rate_func=linear).scale(1.03)])
