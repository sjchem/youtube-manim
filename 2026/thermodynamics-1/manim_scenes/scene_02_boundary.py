"""Scene 02 — First, draw a boundary. The hero cylinder (2 L of live gas under
a steel piston) turns slowly on the projected 3D stage. A teal outline draws
itself around the gas only — floor ring, piston ring and the two silhouette
lines — and a teal "system" tag sits on the gas while the right-hand side
lists the surroundings in muted chips (the piston, the room, your hand,
everything else). Two muted arrows cross the outline, in and out: "energy in?
energy out?" — the boundary is imaginary but decides the bookkeeping. Then
the two kinds of boundary: the walls glow as a fixed boundary, and the piston
moves up and down with the outline's top ring riding on it — a moving
boundary. Closing chip: system · boundary · surroundings.
"""

from manim_scenes.lesson_flow import *


class Scene02Boundary(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "First, draw a boundary")

    # --- 0. what are we watching? the gas in this cylinder ----------------------------------------------------------
    stage, cyl = cylinder_stage(at=[-3.2, -0.7, 0], zoom=1.35, yaw=0.2, pitch=0.3, litres=2.0)
    show(scene, stage, 1.0)
    play_in(scene, t, 1, *stage.turn(yaw=0.6), run_time=5.0)

    # --- 1. the gas is the system; everything else is the surroundings -----------------------------------------------
    beat(scene, t, 1)
    tag = Tag(chip("system", cfg.BOUNDARY, cfg.FONT["body"]), cyl.gas_centre, offset=[0.0, 0.0, 0])
    tag.presence = 0.0
    stage.add_overlay(tag)
    scene.play(*cyl.fade(cyl.boundary, 1.0), run_time=1.4)
    scene.play(stage.fade(tag, 1.0), run_time=0.6)
    items = VGroup(*[chip(w, cfg.MUTED, cfg.FONT["body"]) for w in ("the piston", "the room", "your hand",
                                                                       "everything else")])
    items.arrange(DOWN, buff=0.3).move_to([3.9, -0.3, 0])
    head = txt("surroundings", cfg.FONT["section"], cfg.MUTED).next_to(items, UP, buff=0.48)
    scene.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 2, LaggedStart(*[FadeIn(c, shift=LEFT * 0.1) for c in items], lag_ratio=0.3), run_time=2.0)

    # --- 2. an imaginary line that decides the bookkeeping -----------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(head), FadeOut(items), stage.fade(tag, 0.0), run_time=0.6)
    line = result_label("the boundary", cfg.BOUNDARY, cfg.FONT["title"]).move_to([3.9, 1.9, 0])
    imaginary = txt("imaginary, but it decides…", cfg.FONT["body"], cfg.WHITE).move_to([3.9, 0.8, 0])
    fit_width(imaginary, 6.6)
    scene.play(FadeIn(line, shift=DOWN * 0.1), run_time=0.7)
    scene.play(FadeIn(imaginary), run_time=0.6)
    side = cyl.gas_centre() + np.array([0.0, 0.0, 0.0])
    inward = Vector(side + np.array([-2.6, 0.3, 0.0]), side + np.array([-0.6, 0.3, 0.0]), cfg.MUTED, width=0.1)
    outward = Vector(side + np.array([0.6, -0.3, 0.0]), side + np.array([2.6, -0.3, 0.0]), cfg.MUTED, width=0.1)
    hidden(inward, outward)
    stage.add_overlay(inward, outward)
    io = VGroup(txt("energy in?", cfg.FONT["body"], cfg.WHITE), txt("energy out?", cfg.FONT["body"], cfg.WHITE))
    io.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([3.9, -0.8, 0])
    scene.play(stage.fade(inward, 1.0), FadeIn(io[0], shift=LEFT * 0.1), run_time=0.8)
    play_in(scene, t, 3, stage.fade(outward, 1.0), FadeIn(io[1], shift=LEFT * 0.1), run_time=0.8)

    # --- 3. a boundary can stay still, or move -----------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(line), FadeOut(imaginary), FadeOut(io), stage.fade(inward, 0.0), stage.fade(outward, 0.0),
               run_time=0.6)
    fixed = chip("fixed: rigid walls", cfg.BOUNDARY, cfg.FONT["body"]).move_to([3.9, 1.2, 0])
    walls = [cyl.boundary[2], cyl.boundary[3], cyl.boundary[0]]
    scene.play(FadeIn(fixed, shift=LEFT * 0.1), *[stage.fade(p, 0.35) for p in (cyl.boundary[1],)], run_time=0.7)
    scene.play(*[Indicate(fixed, color=cfg.WHITE, scale_factor=1.04)], run_time=1.2)
    scene.wait(1.6)
    moving = chip("moving: the piston", cfg.WORK, cfg.FONT["body"]).move_to([3.9, -0.4, 0])
    scene.play(FadeIn(moving, shift=LEFT * 0.1), stage.fade(cyl.boundary[1], 1.0), run_time=0.7)
    scene.play(cyl.to_litres(2.7, rate_func=smooth), run_time=1.6)
    play_in(scene, t, 4, cyl.to_litres(1.6, rate_func=smooth), run_time=2.0)
    del walls

    # --- 4. draw the line, then keep the books -----------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(fixed), FadeOut(moving), run_time=0.4)
    trio = chip("system · boundary · surroundings", cfg.BOUNDARY, cfg.FONT["body"]).move_to([3.6, 0.2, 0])
    fit_width(trio, 7.0)
    scene.play(FadeIn(trio, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, stage, fill=lambda left: [cyl.to_litres(2.0, run_time=left)])
