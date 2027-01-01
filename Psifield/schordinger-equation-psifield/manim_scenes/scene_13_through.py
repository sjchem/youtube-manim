"""Scene 13 — Through the wall. A ball bounces off the red wall. The corkscrew arrives, the camera closes in, and inside
the wall the curls stop and the wave fades; a small part comes out on the far side (one exact computed film). Gold
mist shows the chance on both sides. Five electrons are sent: back, back, back, back, through. Then the thin wall of a
memory cell, a thick wall that lets nothing out, and a front door.
"""

from manim_scenes.wave_props import *


class Scene13Through(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13")
    clock = Clock(scene)

    # --- 0. a ball, and a wave -----------------------------------------------------------------------------------
    hall = psi_space(scene, zoom=1.0, yaw=-0.25, pitch=0.2)
    shot = WallShot(hall, u=0.0, height=1.9)
    shot.rope.hidden()
    X = shot.model.thick / shot.UNIT
    scene.play(*hall.light(1.0), *hall.turn(yaw=-0.45), run_time=1.4)
    cue(scene, t, 2.9)
    scene.play(*shot.rope.fade(1.0), shot.run(0.06), run_time=1.0)
    scene.play(shot.run(0.16), *hall.turn(yaw=-0.55, rate_func=linear), run_time=3.2)
    where = Knob(-8.5)
    ball = hall.add(Orb(lambda: np.array([[where(), 0, 1.2]]), cfg.WHITE, 0.42, heat=0.1), presence=0.0)
    cue(scene, t, 8.2)
    scene.play(*shot.rope.fade(0.22), hall.fade(ball, 1.0), run_time=0.5)
    scene.play(where.to(hall.stage, -0.42, rate_func=linear), run_time=1.3)
    boom = Flash(hall, (-0.05, 0, 1.2), cfg.WALL, 0.22)
    scene.play(where.to(hall.stage, -9.5, rate_func=linear), boom.go(), run_time=1.9)
    fill_to(scene, t, 1, *shot.rope.fade(1.0), hall.fade(ball, 0.0))

    # --- 1. the wave goes on -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    t1 = beat_time(scene, 1)
    scene.play(shot.run(0.36), *hall.turn(yaw=-0.42), hall.zoom(1.13), run_time=3.0)
    scene.play(shot.run(0.50), hall.zoom(1.26), *hall.turn(yaw=-0.28, pitch=0.16), run_time=4.2)
    scene.play(shot.run(0.57), hall.zoom(1.29), *hall.turn(yaw=-0.22, rate_func=linear), run_time=3.4)
    fill_to(scene, t, 2, shot.run(0.86), hall.zoom(1.02), *hall.turn(yaw=-0.34, pitch=0.2))
    del t1

    # --- 2. a little chance --------------------------------------------------------------------------------------
    beat(scene, t, 2)
    t2 = beat_time(scene, 2)
    over = pm.WALL.passed()
    near = txt(f"{fx(100 * (1 - over))}% back", cfg.FONT["section"], cfg.CHANCE).move_to([-4.2, -3.1, 0])
    far = txt(f"{fx(100 * over)}% through", cfg.FONT["section"], cfg.CHANCE).move_to([4.2, -3.1, 0])
    scene.play(hall.fade(shot.gold, 1.6), *shot.rope.fade(0.45), shot.run(0.89), run_time=1.6)
    cue(scene, t, t2 + 3.6)
    scene.play(FadeIn(near), shot.run(0.91), run_time=0.7)
    scene.play(FadeIn(far), shot.run(0.93), run_time=0.7)
    fill_to(scene, t, 3, shot.run(0.97), *hall.turn(yaw=-0.24, rate_func=linear))

    # --- 3. one after another ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    t3 = beat_time(scene, 3)
    tries = pm.WALL.tries(5)
    dot = hall.add(Sparks(lambda: np.array([[where(), 0, 0]]), cfg.ELECTRON, 0.15, 1.3), presence=0.0)
    where.value = -8.8
    scene.play(FadeOut(near), FadeOut(far), hall.fade(shot.gold, 0.0), *shot.rope.fade(0.0), hall.fade(dot, 1.0), run_time=0.9)
    honest = note("schematic", [6.0, 3.4, 0])
    tally = VGroup(honest)
    scene.add(honest)
    for k, through in enumerate(tries[:4]):
        cue(scene, t, t3 + 1.5 + 1.75 * k)
        where.value = -8.8
        scene.play(where.to(hall.stage, -0.14, rate_func=linear), run_time=0.75)
        word = txt("through" if through else "back", cfg.FONT["label"], cfg.CHANCE if through else cfg.MUTED).move_to([-6.6 + 1.6 * k, -3.3, 0])
        tally.add(word)
        scene.play(where.to(hall.stage, 9.4 if through else -8.8, rate_func=linear), FadeIn(word), run_time=0.8)
    where.value = -8.8
    fill_to(scene, t, 4, where.to(hall.stage, -0.5, rate_func=linear), *hall.turn(yaw=-0.3))

    # --- 4. through ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    t4 = beat_time(scene, 4)
    assert tries[4]
    boom = Flash(hall, (X, 0, 0), cfg.CHANCE, 0.24)
    word = result_label("through", cfg.CHANCE, cfg.FONT["title"]).move_to([4.2, -3.2, 0])
    where.value = X + 0.1
    scene.play(boom.go(), where.to(hall.stage, 4.4, rate_func=linear), FadeIn(word, rate_func=early(0.5)), run_time=1.2)
    scene.play(where.to(hall.stage, 5.4, rate_func=linear), run_time=max(t4 + 8.8 - (scene.time - t), 0.4))
    scene.play(hall.fade(shot.gold, 1.6), *shot.rope.fade(0.6), hall.fade(dot, 0.0), shot.run(0.99), run_time=1.6)
    fill_to(scene, t, 5, *hall.turn(yaw=-0.2, rate_func=linear))

    # --- 5. thin walls and thick ones ----------------------------------------------------------------------------
    beat(scene, t, 5)
    t5 = beat_time(scene, 5)
    cell = psi_space(scene, at=(0, 0.35, 0), zoom=1.08, yaw=-0.5, pitch=0.32)

    def box(y0, y1, color, power):
        c = np.array([[x, y, z] for x in (-3, 3) for y in (y0, y1) for z in (-1.3, 1.3)], dtype=float)
        edges = [[c[i], c[j]] for i in range(8) for j in range(i + 1, 8) if (c[i] != c[j]).sum() == 1]
        cell.add(Strand(np.array(edges), color, power))
        r = rng_of(int(y0 * 10) + 200)
        cell.add(Motes(np.column_stack([r.uniform(-3, 3, 6000), r.uniform(y0, y1, 6000), r.uniform(-1.3, 1.3, 6000)]), color, 5 * power))
    box(-2.0, -0.55, cfg.MUTED, 0.5)
    box(-0.55, -0.15, cfg.WALL, 1.1)
    box(-0.15, 1.1, cfg.CHANCE, 0.45)
    r = rng_of(131)
    x0, z0, when = r.uniform(-2.6, 2.6, 34), r.uniform(-1.0, 1.0, 34), r.uniform(0, 1, 34)
    rise = lambda: np.clip((clock() * 0.28 + when) % 1.0 * 1.15, 0, 1)                 # noqa: E731
    cell.add(Sparks(lambda: np.column_stack([x0, -1.7 + 2.5 * rise(), z0]), cfg.ELECTRON, 0.07, lambda: 0.9 * np.clip(6 * (1 - rise()) + 0.15, 0, 1)))
    dissolve(scene, cell, hall, run_time=0.9, others=[FadeOut(tally, rate_func=early(0.5)), FadeOut(word, rate_func=early(0.5))])
    name = txt("a memory cell", cfg.FONT["section"]).move_to([0, 3.3, 0])
    size = txt(f"wall: about {fx(pm.HISTORY.flash_wall_nm)} nm", cfg.FONT["label"], cfg.WALL).move_to([0, -3.35, 0])
    scene.play(FadeIn(name), *cell.turn(yaw=-0.4, rate_func=linear), run_time=0.7)
    cue(scene, t, t5 + 4.6)
    scene.play(FadeIn(size), *cell.turn(yaw=-0.3, rate_func=linear), run_time=0.7)
    scene.play(*cell.turn(yaw=-0.1, rate_func=linear), run_time=max(t5 + 8.0 - (scene.time - t), 0.3))
    thick = psi_space(scene, zoom=1.15, yaw=-0.45, pitch=0.2)
    stop = WallShot(thick, u=0.20, model=pm.THICK_WALL, height=1.9)
    dissolve(scene, thick, cell, run_time=0.8, others=[FadeOut(name, rate_func=early(0.5)), FadeOut(size, rate_func=early(0.5)), stop.run(0.26)])
    scene.play(stop.run(0.80), *thick.turn(yaw=-0.3, rate_func=linear), run_time=max(t5 + 13.4 - (scene.time - t), 0.5))

    porch = psi_space(scene, at=(0, -0.1, 0), zoom=1.0, yaw=-0.5, pitch=0.08)
    frames = [(-1.55, 1.55, -3.0, 3.1), (-1.38, 1.38, -3.0, 2.93), (-1.0, -0.12, 0.5, 2.5), (0.12, 1.0, 0.5, 2.5), (-1.0, -0.12, -2.5, 0.0), (0.12, 1.0, -2.5, 0.0)]
    for k, (a, b, c, d) in enumerate(frames):
        porch.add(Strand(np.array([[a, c, 0], [b, c, 0], [b, d, 0], [a, d, 0], [a, c, 0]]), cfg.WALL, 1.0 if k < 2 else 0.6))
    r = rng_of(132)
    porch.under(Motes(np.column_stack([r.uniform(-1.38, 1.38, 26000), r.uniform(-3, 2.93, 26000), r.normal(0, 0.05, 26000)]), cfg.WALL, 4.5))
    porch.add(Sparks(np.array([[1.17, 0.1, 0.15]]), cfg.CHANCE, 0.11))
    dissolve(scene, porch, thick, run_time=0.8)
    finish(scene, t, fill=lambda s: [*porch.turn(yaw=0.1), porch.zoom(1.12)])
