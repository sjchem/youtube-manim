"""Scene 06 — Same reaction, new path.

Side by side: the 3D beaker of zinc in copper sulfate (left,
``reaction_beaker_stage``) and the 3D Daniell cell with its bulb lit (right,
``cell_stage``). One boxed equation spans both: Zn + Cu²⁺ → Zn²⁺ + Cu, with
"same reaction" under it. The paths: at the zinc strip a tiny gold arc flashes
("a short hop"); in the cell the gold electrons run the long way round the
wire ("a long detour"). The energy follows the path: captions identify warming in the beaker and useful
work in the cell. A cutaway shows a bulb, a spinning motor, and a charging
phone. The cell returns and the recipe builds on the left:
"① separate oxidation from reduction", "② give the electrons a route",
"③ spontaneous reaction → electrical work", then "every galvanic cell".
"""

from manim_scenes.lesson_flow import *
from manim_scenes.opening_devices import SpinningMotor, device_plate


class Scene06NewPath(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "Same reaction, new path")

    # --- 0. side by side: the same equation ---------------------------------------------------------------------------------------
    stage, bk = reaction_beaker_stage(at=[-4.25, -0.32, 0], zoom=1.15, yaw=0.35, pitch=0.26)
    bk.clock.value = 0.35
    cell, ns = cell_stage(at=[3.25, -0.48, 0], zoom=0.87, yaw=0.14, pitch=0.24, bulb_height=1.48)
    ns.rate, ns.running = 0.02, True
    ns.current.value = 1.0
    ns.e_on.value = 0.0
    show(scene, stage, 0.8)
    show(scene, cell, 0.8)
    whole = half_equation([r"\mathrm{Zn}", "+", r"\mathrm{Cu^{2+}}"], [r"\mathrm{Zn^{2+}}", "+", r"\mathrm{Cu}"], None)
    box = VGroup(whole, boxed(whole, cfg.RESULT)).scale(0.9).move_to([0, 3.22, 0])
    names = VGroup(note("in a beaker").move_to([-4.25, -3.18, 0]), note("in a cell").move_to([3.34, -3.18, 0]))
    scene.play(FadeIn(names), *cell.turn(yaw=0.2), run_time=1.6)          # the heading retires first
    scene.play(FadeIn(box, shift=DOWN * 0.1), run_time=0.8)
    same = txt("same reaction", cfg.FONT["small"], cfg.RESULT).next_to(box, DOWN, buff=0.23)
    play_in(scene, t, 1, FadeIn(same), run_time=0.5)

    # --- 1. only the electrons' path changed ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(same), FadeOut(names), run_time=0.4)
    a = stage.screen_point(np.array([0.36, 0.25, 0.1]))
    hop = ArcBetweenPoints(a + LEFT * 0.05, a + RIGHT * 0.32 + DOWN * 0.08, angle=-PI * 0.8, color=cfg.ELECTRON,
                           stroke_width=6)
    hop_t = txt("a short hop", cfg.FONT["small"], cfg.ELECTRON).move_to(names[0])
    scene.play(Create(hop), Flash(a, color=cfg.ELECTRON, flash_radius=0.35), FadeIn(hop_t), run_time=0.9)
    scene.play(FadeOut(hop), run_time=0.4)
    scene.wait(0.5)
    long_t = txt("a long detour", cfg.FONT["small"], cfg.ELECTRON).move_to(names[1])
    play_in(scene, t, 2, ns.e_on.to(cell, 1.0), FadeIn(long_t), run_time=0.9)

    # --- 2. the energy follows the path -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    heat_t = chip("warms the solution", cfg.HEAT, cfg.FONT["small"]).move_to([-4.25, -3.34, 0])
    work_t = chip("delivers electrical work", cfg.GIBBS, cfg.FONT["small"]).move_to([3.25, -3.34, 0])
    scene.play(FadeOut(hop_t), FadeOut(long_t), run_time=0.4)
    scene.play(FadeIn(heat_t), bk.clock.to(stage, 0.8, rate_func=linear), run_time=1.4)
    scene.play(FadeIn(work_t), run_time=1.2)
    hide(scene, stage, 0.4, cell.fade(cell, 0.0), FadeOut(box), FadeOut(heat_t), FadeOut(work_t))

    bulb = device_plate("bulb", [-4.02, 0.65, 0], 3.60, powered=True)
    motor = SpinningMotor([0.0, 0.65, 0], 2.65)
    phone = device_plate("phone", [4.02, 0.65, 0], 3.30)
    labels = VGroup(*[
        txt(label, cfg.FONT["body"], cfg.WHITE).move_to([x, -1.68, 0])
        for label, x in (("Light", -4.02), ("Motion", 0.0), ("Charging", 4.02))
    ])
    for prop, label in zip((bulb, motor, phone), labels):
        scene.play(FadeIn(prop, scale=0.9), FadeIn(label), run_time=0.5)
        if prop is motor:
            motor.start_spin()
    charging = device_plate("charging-phone", [4.02, 0.65, 0], 3.30, powered=True)
    play_in(scene, t, 3, Transform(phone, charging), run_time=1.0)

    # --- 3. the principle -------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    motor.clear_updaters()
    scene.play(FadeOut(Group(bulb, motor, phone, labels)), run_time=0.6)
    scene.play(cell.glide([3.5, -0.3, 0]), cell.zoom_to(0.95), cell.fade(cell, 1.0), run_time=0.8)
    steps = VGroup(
        lines("① separate oxidation", "    from reduction", color=cfg.WHITE, size=cfg.FONT["body"]),
        lines("② give the electrons", "    a route", color=cfg.ELECTRON, size=cfg.FONT["body"]),
        lines("③ spontaneous reaction", "    → electrical work", color=cfg.GIBBS, size=cfg.FONT["body"]),
    )
    for s in steps:
        for row in s:
            row.align_to(s, LEFT)
    steps.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([-3.9, 0.35, 0])
    for s in steps:
        scene.play(FadeIn(s, shift=RIGHT * 0.15), run_time=0.6)
        scene.wait(0.5)
    every = result_label("every galvanic cell", cfg.GOLD, cfg.FONT["section"]).move_to([-3.9, -2.75, 0])
    scene.play(FadeIn(every, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, cell, drift=0.18)
