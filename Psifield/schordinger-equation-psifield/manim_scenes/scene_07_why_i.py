"""Scene 07 — Why is there an i? An ordinary wave between two walls, seen flat on: up, down, and for one frozen moment
nothing at all. Three arrows ask where it can go: up, down, or sideways. The camera swings round and the flat wave
turns out to be the shadow of a turning rope; its two shadows, cyan on the back wall and violet on the floor, take
turns to shrink. Then the walls go, each piece turns a little later than its neighbour, and the rope winds up into
the corkscrew. The camera flies along its axis. (Everything is one exact family of solutions.)
"""

from manim_scenes.wave_props import *


class Scene07WhyI(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07")
    clock = Clock(scene)
    L = 5.0
    space = psi_space(scene, zoom=1.12, yaw=0.0, pitch=0.0, distance=26, sway=0.0)
    turn, waves, free = Knob(0.0), Knob(1.0), Knob(0.0)
    half = Knob(L)

    def psi(x):
        # sin(kx)·e^(−iωt) is two equal corkscrews running against each other; ``free`` removes one of them.
        s = (np.asarray(x) + L) / (2 * L)
        there = np.exp(2j * np.pi * waves() * s) / 1j
        back = np.exp(-2j * np.pi * waves() * s) / 1j
        size = 0.5 * (there * (1 + free()) - back * (1 - free()))
        ends = np.clip((half() - np.abs(x)) / (0.02 + 1.6 * free()), 0, 1)
        return size * ends * np.exp(-2j * np.pi * turn())
    rope = Corkscrew(space, psi, -9.0, 9.0, height=1.75, samples=1500, ribs=180, lift=0.0)
    rope.axis.points = np.array([[-L, 0, 0], [L, 0, 0]])
    rope.mask = lambda x: np.clip((half() + 0.01 - np.abs(x)) / 0.02, 0, 1)
    walls = [w for x in (-L, L) for w in wall_sheet(space, x - 0.06, x + 0.06, tall=2.2, deep=1.9, lines=9, power=0.7)]
    spin = Knob(0.0)
    drive(space.stage, turn, spin)

    # --- 0. up and down ------------------------------------------------------------------------------------------
    scene.play(*space.light(1.0), run_time=0.9)
    left = time_left(scene, t, 1) - 0.04
    scene.play(turn.to(space.stage, 2.0, rate_func=linear), run_time=left)

    # --- 1. flat -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(turn.to(space.stage, 2.25, rate_func=rush_from), run_time=2.3)
    empty = txt("nothing, anywhere", cfg.FONT["title"], cfg.WHITE).move_to(DOWN * 3.05)
    cue(scene, t, beat_time(scene, 1) + 3.4)
    scene.play(FadeIn(empty), *[space.fade(w, 0.45) for w in walls], run_time=0.7)
    where = txt("Where is the electron?", cfg.FONT["title"], cfg.GOLD).move_to(DOWN * 3.05)
    cue(scene, t, beat_time(scene, 1) + 7.6)
    scene.play(fade_through(empty, where), run_time=0.8)
    scene.remove(empty)
    fill_to(scene, t, 2, space.zoom(1.2))

    # --- 2. somewhere else to go ---------------------------------------------------------------------------------
    beat(scene, t, 2)
    t2 = beat_time(scene, 2)
    scene.play(FadeOut(where), *[space.fade(w, 1.0) for w in walls], space.zoom(1.05), run_time=0.8)
    up = space.arrow([-2.5, 0, 0], [-2.5, 1.7, 0], cfg.WAVE)
    down = space.arrow([-2.5, 0, 0], [-2.5, -1.7, 0], cfg.WAVE)
    side = space.arrow([-2.5, 0, 0], [-2.5, 0, 2.6], cfg.SIDE, width=0.13, tip=0.4)
    cue(scene, t, t2 + 5.9)
    scene.play(space.stage.fade(up, 1.0), run_time=0.4)
    scene.play(space.stage.fade(down, 1.0), run_time=0.4)
    rope.lift = 1.0
    cue(scene, t, t2 + 7.5)
    play_in(scene, t, 3, space.stage.fade(up, 0.25), space.stage.fade(down, 0.25), space.stage.fade(side, 1.0), *space.turn(yaw=-0.28, pitch=0.10), run_time=1.6)

    # --- 3. it was turning ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    t3 = beat_time(scene, 3)
    scene.play(*[space.stage.fade(a, 0.0) for a in (up, down, side)], *space.turn(yaw=-0.62, pitch=0.30), run_time=2.6)
    scene.play(spin.to(space.stage, 0.28), run_time=0.8)
    same = note("like a skipping rope", [0, -3.45, 0], cfg.FONT["small"])
    cue(scene, t, t3 + 5.0)
    scene.play(FadeIn(same), *space.turn(yaw=-0.66, rate_func=linear), run_time=0.6)
    back, floor = rope.shadows(-3.0, -2.6)
    cue(scene, t, t3 + 7.0)
    scene.play(space.fade(back, 1.0), *space.turn(yaw=-0.70, rate_func=linear), run_time=1.0)
    fill_to(scene, t, 4, *space.turn(yaw=-0.78, rate_func=linear))

    # --- 4. two shadows ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(same), space.fade(floor, 1.0), run_time=0.8)
    a, b = txt("up and down", cfg.FONT["label"], cfg.WAVE).move_to([5.2, 3.0, 0]), txt("sideways", cfg.FONT["label"], cfg.SIDE).move_to([-5.3, -3.5, 0])
    scene.play(FadeIn(a), FadeIn(b), run_time=0.7)
    fill_to(scene, t, 5, *space.turn(yaw=-0.62, pitch=0.36))

    # --- 5. the corkscrew ----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    t5 = beat_time(scene, 5)
    scene.play(FadeOut(a), FadeOut(b), *[space.fade(w, 0.0) for w in walls], space.fade(back, 0.35), space.fade(floor, 0.35), run_time=0.9)
    rope.axis.points = np.array([[-7.6, 0, 0], [7.6, 0, 0]])
    cue(scene, t, t5 + 1.8)
    scene.play(free.to(space.stage, 1.0), half.to(space.stage, 7.6), space.zoom(0.92), run_time=2.6)
    scene.play(waves.to(space.stage, 5.0), *space.turn(yaw=-0.45, pitch=0.24), run_time=3.2)
    fill_to(scene, t, 6, *space.turn(yaw=-0.88, pitch=0.18), space.zoom(0.96), space.fade(back, 0.0), space.fade(floor, 0.0))

    # --- 6. along the axis ---------------------------------------------------------------------------------------
    beat(scene, t, 6)
    t6 = beat_time(scene, 6)
    scene.play(*space.turn(yaw=-1.34, pitch=0.12), space.zoom(1.06), space.glide([1.85, 0.20, 0]), run_time=4.2)
    letter = eq("i", 170, cfg.SIDE).move_to([-5.3, 1.5, 0])
    means = txt("a quarter turn", cfg.FONT["section"], cfg.WHITE).move_to([-5.0, -0.1, 0])
    cue(scene, t, t6 + 6.4)
    scene.play(FadeIn(letter, scale=1.15), run_time=0.7)
    scene.play(FadeIn(means), run_time=0.6)
    finish(scene, t, fill=lambda s: [*space.turn(yaw=-1.27), spin.to(space.stage, 0.4)])
