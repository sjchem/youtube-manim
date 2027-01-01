"""Scene 01 — The Sun shouldn't shine. A computed, boiling Sun fills the frame; the camera dives through its
surface into the core, where orange protons fly through hot fog. Two protons rush together, slow down and turn
back; a red wall appears between them. The Sun goes dark. Then it blazes up again, and we see what gets through:
a glowing corkscrew meets a red wall and a small part of it comes out on the other side (a real solution of
Schrödinger's equation). One line of mathematics appears above it.
"""

from manim_scenes.wave_props import *


class Scene01Sun(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    clock = Clock(scene)

    # --- 0. the Sun ----------------------------------------------------------------------------------------------
    sky = deep(scene, zoom=0.82, yaw=-0.25, pitch=0.12, stars=1.0)
    sun = SunBall(sky, clock)
    scene.play(*sky.light(1.0), sky.zoom(0.95, rate_func=linear), run_time=1.6)
    fill_to(scene, t, 1, sky.zoom(1.22, rate_func=smooth), *sky.turn(yaw=0.05))

    # --- 1. dive into the core -----------------------------------------------------------------------------------
    beat(scene, t, 1)
    core = deep(scene, zoom=0.62, yaw=0.0, pitch=0.1, stars=0, distance=18)
    hot_fog(core, clock, presence=1.0)
    core_sea(core, clock, presence=1.0, count=170)
    scene.play(sky.zoom(9.0, rate_func=rush_into), *core.light(1.0, rate_func=late(0.45)), run_time=2.6)
    sky.close()
    heat = psi_note(f"The Sun's core: about {fx(pm.SUN.core / 1e6, 1)} million degrees")
    scene.play(core.zoom(1.0, rate_func=rush_from), *core.turn(yaw=0.25), FadeIn(heat, shift=UP * 0.15), run_time=2.2)
    fill_to(scene, t, 2, core.zoom(1.12, rate_func=linear), *core.turn(yaw=0.55, rate_func=linear))

    # --- 2. two protons ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    pair = deep(scene, zoom=1.10, yaw=0.0, pitch=0.12, stars=0)
    hot_fog(pair, clock, presence=0.35, seed=9)
    began = clock()
    period = 3.1
    gap = lambda: meeting(clock() - began, period, 1.9, 10.6)                       # noqa: E731
    push = pair.add(Motes(rng_of(71).normal(0, [0.20, 0.75, 0.75], (9000, 3)), cfg.WALL, lambda: 15 * np.clip((3.6 / gap()) ** 2 - 0.25, 0, 3.2)))
    pair.add(Orb(lambda: np.array([[-gap() / 2, 0, 0], [gap() / 2, 0, 0]]), cfg.PROTON, 0.55, heat=0.3))
    dissolve(scene, pair, core, run_time=0.9, others=[FadeOut(heat, rate_func=early(0.5))])
    fill_to(scene, t, 3, *pair.turn(yaw=-0.45, pitch=0.22))

    # --- 3. the wall ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    wall = wall_sheet(pair, -0.14, 0.14, tall=1.9, deep=1.9, presence=0.0)
    barrier = txt("electric repulsion", cfg.FONT["label"], cfg.WHITE).move_to(DOWN * 3.25)
    scene.play(*[pair.fade(w, 1.0) for w in wall], pair.fade(push, 0.25), FadeIn(barrier), run_time=1.0)
    fill_to(scene, t, 4, *pair.turn(yaw=-0.65, pitch=0.22), pair.zoom(1.15))

    # --- 4. it should go out -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    sky = deep(scene, zoom=1.05, yaw=-0.25, pitch=0.12, stars=1.0)
    sun = SunBall(sky, clock)
    dissolve(scene, sky, pair, run_time=0.9, others=[FadeOut(barrier, rate_func=early(0.5))])
    scene.play(sky.set(sun, "heat", 0.03), sky.set(sun, "corona", 0.35), sky.zoom(0.95), run_time=3.0)
    fill_to(scene, t, 5, sky.zoom(0.9, rate_func=linear))

    # --- 5. but it shines ----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(sky.set(sun, "heat", 1.15, rate_func=rush_from), sky.set(sun, "corona", 1.5, rate_func=rush_from), sky.zoom(1.05), run_time=1.3)
    # Show the wave travelling left to right alongside the slab's visible thickness.
    hero = psi_space(scene, zoom=1.0, yaw=-0.29, pitch=0.17, sway=0.0)
    shot = WallShot(hero, u=0.03, height=1.65, slab=False)
    thickness = shot.model.thick / shot.UNIT
    tall, depth = 2.45, 1.8
    wall_sheet(hero, 0.0, thickness, tall=tall, deep=depth, lines=8, power=0.30)
    transmission = wall_transmission(0.0, thickness, tall=tall, deep=depth)
    for strand in (shot.rope.rope, shot.rope.inner, shot.rope.ribs):
        strand.transmission = transmission
    shot.rope.axis.power = 0.045
    dissolve(scene, hero, sky, run_time=1.0, others=[shot.run(0.10)])
    fill_to(scene, t, 6, shot.run(0.66), *hero.turn(yaw=-0.16, pitch=0.13), hero.zoom(1.10))

    # --- 6. one line of mathematics ------------------------------------------------------------------------------
    beat(scene, t, 6)
    line = equation(cfg.FONT["section"]).move_to([0, 3.15, 0])
    scene.play(shot.run(0.74), hero.glide([0, -0.85, 0]), FadeIn(line, shift=DOWN * 0.2), run_time=1.6)
    year = txt(str(pm.HISTORY.first_paper[0]), cfg.FONT["section"], cfg.GOLD).move_to([-6.6, 3.15, 0])
    scene.play(FadeIn(year), shot.run(0.79), run_time=0.9)
    finish(scene, t, fill=lambda s: [shot.run(0.99), *hero.turn(yaw=-0.20)])
