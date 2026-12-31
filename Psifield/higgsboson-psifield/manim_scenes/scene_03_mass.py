"""Scene 03 — How hard is it to move? A bowling ball and a table tennis ball
float among stars. Two equal pushes: the little ball streaks away and the
bowling ball barely drifts. The camera dives into the bowling ball: an atom
with a shimmering cloud, then a single electron. A race down a glowing track:
the photon always pulls ahead of the electron. The electron hangs alone with
nothing inside it. Measured masses line up as plain numbers without a reason.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene03Mass(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03")
    clock = Knob(0.0)

    # --- 0. Two balls in deep space ------------------------------------------------------------------------------
    space = Stage((0.0, 0.0, 0.0), zoom=1.0, yaw=-0.2, pitch=0.12, sway=0.05, distance=20)
    drive(space, clock, 1.0)
    sky(space, count=230)
    big_x, small_x = Knob(-2.7), Knob(-2.7)
    big_at = lambda: np.array([big_x.value, 1.35 + 0.06 * np.sin(0.8 * clock.value), 0.0])  # noqa: E731
    small_at = lambda: np.array([small_x.value, -2.0 + 0.06 * np.sin(1.1 * clock.value + 1), 0.0])  # noqa: E731
    bowling_ball(space, big_at, 1.35, lambda: mu.rotation_y(0.25 * np.sin(0.4 * clock.value)) @ mu.rotation_x(0.1 * clock.value % 0.6))
    little = Ball(small_at, 0.30, "#F4F1E6", layers=26)
    little.keep_in_frame = False
    space.add_body(little)
    show(scene, space, 1.3)
    play_in(scene, t, 1, *space.turn(yaw=0.0), space.zoom_to(1.06), run_time=7.6, rate_func=smooth)

    # --- 1. The same push ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    pushes = [VecArrow(lambda: space.screen_point(big_at()) + LEFT * 3.15, lambda: space.screen_point(big_at()) + LEFT * 1.6,
                       cfg.GOLD, width=0.16, tip_len=0.42),
              VecArrow(lambda: space.screen_point([-2.7, small_at()[1], 0]) + LEFT * 2.05,
                       lambda: space.screen_point([-2.7, small_at()[1], 0]) + LEFT * 0.5,
                       cfg.GOLD, width=0.16, tip_len=0.42)]
    scene.add(*pushes)
    scene.play(*[p.grow_in() for p in pushes], run_time=0.9)
    same = tracked("the same push", 32, cfg.GOLD).move_to(LEFT * 3.7 + DOWN * 0.45)
    scene.play(FadeIn(same), run_time=0.5)
    trail = Curve(lambda: np.array([[-2.7, small_at()[1], 0], small_at()]), "#F4F1E6", width=3.0, opacity=0.5)
    trail.keep_in_frame = False
    space.add_body(trail)
    scene.play(small_x.to(space, 15.0, rate_func=linear), big_x.to(space, -2.62, rate_func=linear),
               *[p.fade_to(0.0) for p in pushes], FadeOut(same), run_time=1.5)
    scene.remove(*pushes)
    space.drop(trail)
    meaning = chip("mass: how hard it is to change the motion", cfg.WHITE).move_to(DOWN * 2.9)
    scene.play(FadeIn(meaning, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 2, big_x.to(space, -2.2, rate_func=linear), run_time=8.0)

    # --- 2. Into the ball: atoms, then an electron -----------------------------------------------------------------------
    beat(scene, t, 2)
    inside = Stage((0.0, 0.0, 0.0), zoom=1.75, yaw=-0.3, pitch=0.25, sway=0.05, distance=16)
    drive(inside, clock, 1.0)
    atom = Atom(inside, clock, size=1.35, dots=440)
    scene.play(FadeOut(meaning), space.glide((2.6, -1.45, 0.0)), space.zoom_to(1.25), run_time=1.3, rate_func=smooth)
    dive(scene, space, inside, run_time=1.7, out=1.9)
    scene.play(*inside.turn(yaw=0.2), run_time=4.2, rate_func=smooth)
    lone = Stage((0.0, 0.5, 0.0), zoom=1.5, yaw=-0.2, pitch=0.2, sway=0.05, distance=16)
    drive(lone, clock, 1.0)
    electron = Ball((0, 0, 0), 0.62, cfg.ELECTRON, layers=36)
    aura = Halo(electron, cfg.ELECTRON, reach=3.2, layers=16, peak=0.22)
    lone.add_body(aura, electron)
    dive(scene, inside, lone, run_time=1.6, out=1.5)
    tag = tracked("electron", 34, cfg.ELECTRON).move_to(DOWN * 3.1)
    play_in(scene, t, 3, FadeIn(tag), lone.zoom_to(1.62), run_time=2.4)

    # --- 3. The race light always wins ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, lone, 0.5, FadeOut(tag))
    track = Stage((0.0, -0.4, 0.0), zoom=1.12, yaw=-0.42, pitch=0.34, sway=0.02, distance=17)
    drive(track, clock, 1.0)
    track.add_body(Grid((0, -0.75, 0), (1, 0, 0), (0, 0, 1), (-9.0, 9.0), (-2.4, 2.4), step=1.2, color=cfg.CYAN, opacity=0.24))
    run = Knob(0.0)
    s = np.linspace(-1.15, 1.15, 90)
    env = np.exp(-(s / 0.5) ** 2)
    light_x, slow_x = (lambda: -6.2 + 11.6 * run.value), (lambda: -6.2 + 11.6 * 0.72 * run.value)
    wave = Curve(lambda: np.column_stack([light_x() + s, 0.62 * env * np.cos(9 * s - 7 * clock.value), 1.2 + 0 * s]), cfg.PHOTON, width=5)
    racer = Ball(lambda: np.array([slow_x(), -0.35, -1.2]), 0.30, cfg.ELECTRON, layers=24)
    shine = Halo(racer, cfg.ELECTRON, reach=2.6, peak=0.25)
    trails = [Curve(lambda: np.array([[-6.4, -0.72, 1.2], [light_x(), -0.72, 1.2]]), cfg.PHOTON, width=3, opacity=0.7),
              Curve(lambda: np.array([[-6.4, -0.72, -1.2], [slow_x(), -0.72, -1.2]]), cfg.ELECTRON, width=3, opacity=0.7)]
    track.add_body(*trails, wave, shine, racer)
    show(scene, track, 0.7)
    lanes = VGroup(chip("photon · no mass", cfg.PHOTON), chip("electron · a little mass", cfg.ELECTRON)).arrange(RIGHT, buff=0.6)
    lanes.move_to(DOWN * 3.05)
    scene.play(FadeIn(lanes[0], shift=UP * 0.1), FadeIn(lanes[1], shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 4, run.to(track, 1.0, rate_func=linear), *track.turn(yaw=-0.1, rate_func=smooth), run_time=8.4)

    # --- 4. Nothing inside -----------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, track, 0.5, FadeOut(lanes))
    alone = Stage((0.0, 0.55, 0.0), zoom=1.45, yaw=0.0, pitch=0.3, sway=0.05, distance=16)
    drive(alone, clock, 1.0)
    core = Ball((0, 0, 0), 0.62, cfg.ELECTRON, layers=36)
    glow = Halo(core, cfg.ELECTRON, reach=3.2, layers=16, peak=0.22)
    a = np.linspace(0, 2 * np.pi, 80)
    rings = [Curve(lambda k=k: 1.75 * np.column_stack([np.cos(a), np.sin(a), 0 * a]) @ mu.rotation_y(0.6 * clock.value + k * PI / 3).T
                   @ mu.rotation_x(0.5).T, cfg.CYAN, width=1.8, opacity=0.35, glow=False) for k in range(3)]
    alone.add_body(glow, core, *rings)
    show(scene, alone, 0.8)
    empty = chip("nothing inside · so why is it heavy?", cfg.WHITE).move_to(DOWN * 3.2)
    scene.play(FadeIn(empty, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 5, alone.zoom_to(1.6), run_time=4.0)

    # --- 5. Just some numbers -----------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, alone, 0.5, FadeOut(empty))
    kinds = (("electron", cfg.ELECTRON), ("muon", cfg.ELECTRON), ("W", cfg.WEAK), ("top", cfg.QUARK))
    shelf = Stage((0.0, 0.85, 0.0), zoom=1.0, yaw=-0.12, pitch=0.15, sway=0.06, distance=18)
    xs = np.linspace(-5.4, 5.4, 4)
    for x, (_, color) in zip(xs, kinds):
        b = Ball((x, 0, 0), 0.52, color, layers=30)
        shelf.add_body(Halo(b, color, reach=2.4, peak=0.18), b)
    show(scene, shelf, 0.7)
    values = VGroup(*[VGroup(txt(k if k != "top" else "top quark", cfg.FONT["label"], c),
                             txt(f"{pm.MASS_MEV[k]:,.{places}f}".replace(",", " "),
                                 cfg.FONT["body"], cfg.WHITE), txt("MeV", cfg.FONT["tiny"], cfg.MUTED)).arrange(DOWN, buff=0.2)
                      .move_to([x, -1.55, 0]) for x, (k, c), places in zip(xs, kinds, (3, 1, 0, 0))])
    scene.play(LaggedStart(*[FadeIn(v, shift=UP * 0.12) for v in values], lag_ratio=0.25), run_time=1.8)
    shrug = tracked("numbers without a reason", 34, cfg.RED).move_to(DOWN * 3.25)
    cue(scene, t, beat_time(scene, 5) + 4.6)
    scene.play(FadeIn(shrug), run_time=0.7)
    finish(scene, t, shelf, drift=0.3)
