"""Scene 01 — The switch in empty space (cold open). A person made of glowing
dust stands on a violet ocean that runs to the horizon: the Higgs field. A
switch lights up above. It flips off, the ocean sinks and goes dark, and the
person's electrons stream away until nothing holds the figure together. The
switch flips back and everything returns. Then something strikes the ocean and
a bright ring races outward. The question arrives over the moving waves.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene01Switch(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")

    # --- 0. A switch ----------------------------------------------------------------------------------------
    clock, on = Knob(0.0), Knob(1.0)
    stage, ocean = ocean_stage((0.0, -2.65, 0.0), yaw=-0.16, pitch=0.24)
    drive(stage, clock, 1.0)
    person = Person(stage, clock, at=(-2.1, ocean.rise - 0.04, 0.6), size=1.08)
    show(scene, stage, 1.4)
    switch = toggle(on, width=2.5).move_to(RIGHT * 3.1 + UP * 2.1)
    scene.play(FadeIn(switch, scale=0.9), run_time=0.8)
    switch.add_updater(lambda m: m.follow())
    play_in(scene, t, 1, *stage.turn(yaw=0.04), stage.zoom_to(1.08), run_time=6.2, rate_func=smooth)

    # --- 1. Off ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(on.to(switch, 0.0), run_time=0.45, rate_func=rate_functions.ease_in_out_quad)
    scene.play(ocean.level.to(stage, 0.0), ocean.gleam.to(stage, 0.12), stage.fade(ocean, 0.42), run_time=1.5)
    scene.play(person.leave.to(stage, 1.0), *stage.turn(yaw=0.14), run_time=5.4, rate_func=rate_functions.ease_in_quad)
    play_in(scene, t, 2, person.crumble.to(stage, 1.0), stage.fade(person.body, 0.0), stage.fade(person.electrons, 0.0),
            run_time=3.6, rate_func=rate_functions.ease_in_quad)

    # --- 2. And back on ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(on.to(switch, 1.0), run_time=0.45, rate_func=rate_functions.ease_in_out_quad)
    person.leave.value = 0.45
    scene.play(ocean.level.to(stage, 1.0), ocean.gleam.to(stage, 1.0), stage.fade(ocean, 1.0), *person.show(1.0),
               person.crumble.to(stage, 0.0), person.leave.to(stage, 0.0), run_time=2.6, rate_func=smooth)
    switch.clear_updaters()
    scene.play(FadeOut(switch), run_time=0.6)
    play_in(scene, t, 3, *stage.turn(yaw=-0.12, pitch=0.30), stage.zoom_to(1.22), run_time=7.6, rate_func=smooth)

    # --- 3. Something answered --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(*stage.turn(yaw=0.0, pitch=0.24), stage.zoom_to(1.0), run_time=6.4, rate_func=smooth)
    ocean.strike(2.6, -2.6, amp=1.5)
    play_in(scene, t, 4, *stage.turn(yaw=0.08), run_time=6.6, rate_func=smooth)

    # --- 4. The question -----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    ocean.strike(2.6, -2.6, amp=0.8)
    question = title_card("What is it, really?", "the Higgs boson").scale(0.92).move_to(UP * 2.35)
    scene.play(*person.show(0.0), *stage.turn(yaw=0.0), run_time=1.0)
    scene.play(FadeIn(question, shift=UP * 0.15), run_time=1.0)
    ocean.strike(-2.8, -1.4, delay=1.2, amp=0.9)
    finish(scene, t, stage, fill=lambda s: [question.animate(rate_func=linear).scale(1.03)])
