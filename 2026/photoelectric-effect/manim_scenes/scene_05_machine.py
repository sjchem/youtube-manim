"""Scene 05 — The machine. A glass tube in 3D with a caesium plate and a steel
plate. A violet beam falls on the caesium; electrons cross the empty tube, run
back through the wire and move the needle of a meter. Three knobs, one for each
promise, brightness, colour and voltage, come up on the right and are tried once.
"""

from manim_scenes.photo_props import *

SIDE = 5.1


class Scene05TheMachine(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "The machine")
    cell = Photocell(scene, at=(-2.6, 0.85, 0), zoom=1.22, bright=0.0)
    stage = cell.stage
    hidden(cell.beam, cell.photons, cell.electrons, cell.lamp, cell.lens)
    stage.yaw, stage.pitch = 0.62, 0.36

    # --- 0. a tube and two plates ---------------------------------------------------------------------------------------------
    cue(scene, t, 1.4)
    show(scene, stage, 1.0)
    one = stage.add_overlay(Tag(txt("caesium", cfg.FONT["small"], cfg.CAESIUM), cell.hit, [0.2, -2.15, 0]))
    two = stage.add_overlay(Tag(txt("collector", cfg.FONT["small"], cfg.STEEL), (cell.GAP, 0, 0), [0.0, -2.15, 0]))
    empty = txt("no air inside", cfg.FONT["small"], cfg.MUTED).move_to([SIDE, 0.85, 0])
    hidden(one, two)
    scene.play(FadeIn(empty), *stage.turn(yaw=0.32, pitch=0.22), run_time=1.5)
    scene.play(stage.fade(one, 1.0), stage.fade(two, 1.0), run_time=0.7)

    # --- 1. light in, electrons across, a current ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(empty), stage.fade(cell.lamp, 1.0), stage.fade(cell.lens, 1.0), stage.fade(cell.beam, 1.0), stage.fade(cell.photons, 1.0), run_time=0.6)
    cell.clock.t = 3.0
    scene.play(cell.bright.to(stage, 0.7), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 2.4)
    cell.electrons.presence = 1.0
    cue(scene, t, beat_time(scene, 1) + 5.0)
    circuit = cell.circuit(2.95)
    scene.play(stage.fade(one, 0.0), stage.fade(two, 0.0), FadeIn(circuit.wire), run_time=0.7)
    beads, meter = ghost(scene, circuit.beads, circuit.meter)
    scene.play(beads.fade_to(1.0), meter.fade_to(1.0), run_time=0.8)
    flow = txt("photocurrent", cfg.FONT["body"], cfg.CURRENT).move_to([circuit.centre[0], circuit.centre[1] - 0.98, 0])
    cue(scene, t, beat_time(scene, 1) + 11.2)
    scene.play(FadeIn(flow, shift=UP * 0.1), run_time=0.7)

    # --- 2. three knobs -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    spectral = lambda: (cell.nm() - 640) / (400 - 640)
    knobs = ghost(scene, dial("brightness", cell.bright, cfg.WHITE, [SIDE, 2.2, 0]), dial("colour", spectral, cell.tint, [SIDE, 0.55, 0]),
                  dial("voltage", lambda: 0.5 + cell.volts() / 2, cfg.VOLTS, [SIDE, -1.1, 0]))
    for k in knobs:
        scene.play(k.fade_to(1.0), run_time=0.45)
        cue(scene, t, beat_time(scene, 2) + 1.35 * (knobs.index(k) + 1))
    third = max((time_left(scene, t, 3) - 0.2) / 3, 0.5)
    scene.play(cell.bright.to(stage, 1.0, rate_func=there_and_back), run_time=third)
    scene.play(cell.nm.to(stage, 500, rate_func=there_and_back), run_time=third)
    scene.play(cell.volts.to(stage, 0.8, rate_func=there_and_back), run_time=third)
    finish(scene, t, stage, drift=0)
