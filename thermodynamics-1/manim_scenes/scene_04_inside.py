"""Scene 04 — What is hiding inside? The sealed cylinder stands on a wooden
table, its gas hidden: from outside it looks still. The molecules fade in and
the camera dives toward them; the shot becomes a close-up stage of seven
diatomic molecules (``Dumbbells``: centres on a seeded ``GasSim``) that fly
and collide — then, one switch at a time, start to spin and to vibrate, with
a chip naming each motion and a fourth for the pulls and pushes between
particles. All of it is named: internal energy, and the gold symbol U. Back
outside, the cylinder (gas live) beside a gold U account tank slides across
the table and is lifted onto a shelf while the tank's level does not move:
"U unchanged" — the motion of the whole container is not internal energy.
"""

from manim_scenes.lesson_flow import *


class Scene04Inside(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "What is hiding inside?")

    # --- 0. a cylinder on a table looks perfectly still ------------------------------------------------------------
    table = table_top(11.0, at=(-1.0, -2.55, 0))
    stage, cyl = cylinder_stage(at=[-1.0, -0.35, 0], zoom=1.0, yaw=0.3, pitch=0.22, litres=2.2)
    for body in cyl.gas.bodies:
        body.presence = 0.0
    scene.play(FadeIn(table), run_time=0.5)
    show(scene, stage, 0.9)
    still = txt("looks perfectly still", cfg.FONT["body"], cfg.MUTED).move_to([4.6, 0.8, 0])
    play_in(scene, t, 1, FadeIn(still, shift=LEFT * 0.1), run_time=0.7)

    # --- 1. inside, nothing is still: dive into the gas ---------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(still), *cyl.gas.fade(1.0), run_time=0.8)
    solid = [*cyl.glass, *cyl.edges, *cyl.rims, cyl.base, cyl.piston]
    for body in solid:
        body.keep_in_frame = False      # the camera dives through the glass on purpose; the walls fade as it does
    scene.play(stage.zoom_to(2.6), stage.glide([-1.0, 1.2, 0]), FadeOut(table), *cyl.fade(solid, 0.0), run_time=1.6)
    hide(scene, stage, 0.5)
    close = Stage(at=[0.0, -0.1, 0], zoom=1.3, yaw=0.2, pitch=0.18, distance=18)
    frame = [Segment(a, b, cfg.GLASS, 2.0, 0.25) for a, b in (([-4.2, -1.95, 0], [4.2, -1.95, 0]),
                                                               ([-4.2, 1.95, 0], [4.2, 1.95, 0]))]
    close.add_body(*frame)
    mols = Dumbbells(close, n=8, half=(4.0, 1.75, 1.3))
    show(scene, close, 0.8)
    fly = chip("fly · collide · hit the walls", cfg.WARM_GAS, cfg.FONT["body"]).move_to([0, 2.95, 0])
    play_in(scene, t, 2, FadeIn(fly, shift=DOWN * 0.1), run_time=0.7)

    # --- 2. spin, vibrate, pull and push ----------------------------------------------------------------------------
    beat(scene, t, 2)
    spin = chip("spin", cfg.CYAN, cfg.FONT["body"])
    vib = chip("vibrate", cfg.ROSE, cfg.FONT["body"])
    pull = chip("pull & push", cfg.PURPLE, cfg.FONT["body"])
    row = VGroup(spin, vib, pull).arrange(RIGHT, buff=0.6).move_to([0, -3.05, 0])
    scene.play(FadeOut(fly), mols.spin.to(close, 1.0), FadeIn(spin, shift=UP * 0.1), run_time=1.2)
    scene.wait(1.6)
    scene.play(mols.vibe.to(close, 1.0), FadeIn(vib, shift=UP * 0.1), run_time=1.2)
    scene.wait(1.4)
    play_in(scene, t, 3, FadeIn(pull, shift=UP * 0.1), *close.turn(yaw=0.5), run_time=1.6)

    # --- 3. all of it: internal energy, U -----------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(row), close.fade(close, 0.45), run_time=0.6)
    name = result_label("internal energy", cfg.U_COLOR, cfg.FONT["title"]).move_to([0, 0.9, 0])
    symbol = eq("U", cfg.FONT["hero"] * 1.4, cfg.U_COLOR).move_to([0, -0.7, 0])
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 4, Write(symbol), run_time=1.0)

    # --- 4. moving the whole cylinder doesn't change U -----------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, close, 0.5, FadeOut(name), FadeOut(symbol))
    table = table_top(9.0, at=(-2.6, -2.9, 0))
    shelf = table_top(4.6, at=(4.8, -0.9, 0), color="#4A3626")
    stage2, cyl2 = cylinder_stage(at=[-4.4, -1.34, 0], zoom=0.72, yaw=0.3, pitch=0.22, litres=2.2)
    tank = AccountTank(at=[-6.1, 1.5, 0], width=1.1, height=2.0, level=0.55)
    scene.play(FadeIn(table), FadeIn(shelf), run_time=0.5)
    show(scene, stage2, 0.6)
    scene.play(FadeIn(tank), run_time=0.6)
    level = tank.mark(cfg.WHITE)
    scene.add(level)
    scene.play(stage2.glide([-0.4, -1.34, 0]), run_time=2.2)
    scene.play(stage2.glide([-0.4, 0.95, 0]), run_time=1.1)
    scene.play(stage2.glide([4.7, 0.66, 0]), run_time=1.5)
    same = chip("U unchanged", cfg.RESULT, cfg.FONT["body"]).move_to([-4.9, -0.35, 0])
    scene.play(FadeIn(same, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, stage2)
