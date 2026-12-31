"""Scene 01 — The switch (cold open). The film's hero, a 3D circuit (battery,
copper loop, lever switch, glass bulb), rises out of the dark. The lever
drops with a click and the bulb blooms at once while the camera circles. The
everyday picture follows: a stream of blue electrons racing round the loop
like water (chip: "the usual picture"). One electron is marked gold, and the
camera dives into a glowing copper wire: a swarm of electrons shakes
furiously, and the gold one barely creeps. The film holds the question on its own: what travels to the bulb?
"""

from manim_scenes.common import *
from manim_scenes.electric_props import *


class Scene01Switch(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")

    # --- 0. Out of the dark: click, light -----------------------------------------------------------
    stage = Stage((0.0, -0.3, 0.0), zoom=1.2, yaw=-0.75, pitch=0.36, sway=0.03)
    floor(stage, -0.6, reach=6.5, opacity=0.12)
    circuit = Circuit3D(stage, electrons=70)
    circuit.electrons.presence = 0.0
    show(scene, stage, 1.6)
    scene.play(*stage.turn(yaw=-0.45), stage.zoom_to(1.32), run_time=1.2)
    scene.play(circuit.close(rate_func=rate_functions.ease_in_quad), run_time=0.45)
    scene.play(*circuit.light(1.0, rate_func=rate_functions.ease_out_expo), run_time=0.45)
    play_in(scene, t, 1, *stage.turn(yaw=-0.2, pitch=0.42), run_time=3.4, rate_func=smooth)

    # --- 1. Something raced from the switch to the bulb ---------------------------------------------
    beat(scene, t, 1)
    play_in(scene, t, 2, *stage.turn(yaw=0.35, pitch=0.5), stage.zoom_to(1.4), run_time=7.2, rate_func=smooth)

    # --- 2. The usual picture: electrons rushing like water ------------------------------------------
    beat(scene, t, 2)
    usual = chip("the usual picture", cfg.MUTED).move_to(UP * 3.45)
    drive(stage, circuit.flow, 0.11)
    scene.play(stage.fade(circuit.electrons, 1.0), FadeIn(usual, shift=DOWN * 0.1), run_time=1.0)
    play_in(scene, t, 3, *stage.turn(yaw=0.05, pitch=0.62), stage.zoom_to(1.4), run_time=4.0)
    focus = Ball(lambda: along_loop(0.62 - circuit.flow.value), 0.11, cfg.GOLD, layers=12)
    focus.bias = 8.0
    focus_glow = Halo(focus, cfg.GOLD, reach=4.0, peak=0.4)
    focus.presence = focus_glow.presence = 0.0
    stage.add_body(focus_glow, focus)
    play_in(scene, t, 3, stage.fade(focus, 1.0), stage.fade(focus_glow, 1.0), FadeOut(usual), run_time=1.0)
    play_in(scene, t, 3, *stage.turn(yaw=-0.08, pitch=0.56), run_time=2.1)

    # --- 3. Inside the copper: it shakes but barely moves ---------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.5)
    wire = Stage((0.0, 0.0, 0.0), zoom=1.15, yaw=-0.5, pitch=0.3, sway=0.03)
    swarm = WireSwarm(wire, radius=1.2, length=9.0, count=105, seed=1, jiggle=0.17, dot_radius=0.06)
    marked = Ball(lambda: swarm.where()[0], 0.15, cfg.GOLD, layers=14)
    marked.bias = 60
    wire.add_body(Halo(marked, cfg.GOLD, reach=4.2, peak=0.4), marked)
    swarm.run(1.0)
    drive(wire, swarm.drift, 0.03)
    show(scene, wire, 1.0)
    play_in(scene, t, 4, *wire.turn(yaw=-0.15, pitch=0.22), wire.zoom_to(1.39), run_time=10.0, rate_func=smooth)

    # --- 4. The question ------------------------------------------------------------------------------
    beat(scene, t, 4)
    question = title_card("What travels\nto the bulb?", "when you flip a switch")
    question.move_to(ORIGIN)
    hide(scene, wire, 0.8)
    scene.play(FadeIn(question, shift=UP * 0.15), run_time=1.0)
    finish(scene, t, fill=lambda s: [question.animate(rate_func=linear).scale(1.04)])
