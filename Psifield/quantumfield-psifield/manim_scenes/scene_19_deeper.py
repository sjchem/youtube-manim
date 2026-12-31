"""Scene 19 — Something deeper? Two pictures that do not join: a heavy sphere
sagging a smooth grid (gravity) and a jittering quantum sheet, with a dark gap
between them. The camera falls into a sheet and finds closed loops of string,
each vibrating in its own pattern. A cloud of loose quantum links knits itself
into a smooth waving sheet. Both ideas stand side by side, marked "not yet
tested". Last, a bright tested sheet over darkness.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene19Deeper(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "19")
    clock = Knob(0.0)

    # --- 0. Gravity does not fit ------------------------------------------------------------------------------------------------
    split = Stage((0.0, -0.2, 0.0), zoom=1.08, yaw=-0.2, pitch=0.42, sway=0.03, distance=28)
    drive(split, clock, 1.0)
    gap = Knob(0.9)
    vacuum = pm.VacuumField(cfg.SEED + 19)

    def shifted(sign):
        return lambda: sign * (gap.value + 2.6)

    sag = Knob(0.0)
    X, Z = np.meshgrid(np.linspace(-2.6, 2.6, 34), np.linspace(-2.4, 2.4, 31))

    def smooth_grid():
        y = -sag.value * 1.5 / np.sqrt(1 + (X ** 2 + Z ** 2) / 0.45)
        return np.stack([X + shifted(-1)(), y, Z], axis=-1)

    def rough_grid():
        y = 0.75 * vacuum.value(X * 1.2, Z, 0.6 * clock.value)
        return np.stack([X + shifted(1)(), y, Z], axis=-1)

    calm_mesh = Mesh(smooth_grid, cfg.TEAL, width=1.7, opacity=0.7, heat=lambda: np.zeros(X.shape))
    wild_mesh = Mesh(rough_grid, cfg.HIGGS, width=1.7, opacity=0.75,
                     heat=lambda: np.abs(vacuum.value(X * 1.2, Z, 0.6 * clock.value)) / 1.1)
    planet = Ball(lambda: np.array([shifted(-1)(), 0.75 - 1.32 * sag.value, 0.0]), 0.62, "#7FB2D9", layers=30)
    planet.bias = 6
    calm_mesh.keep_in_frame = wild_mesh.keep_in_frame = True
    split.add_body(calm_mesh, wild_mesh, planet)
    show(scene, split, 0.9)
    names = [tracked("gravity", 34, cfg.TEAL).move_to([-4.2, -3.3, 0]), tracked("quantum fields", 34, cfg.HIGGS).move_to([4.2, -3.3, 0])]
    scene.play(sag.to(split, 1.0), *[FadeIn(n) for n in names], run_time=1.6, rate_func=smooth)
    scene.play(gap.to(split, 0.12), run_time=2.0, rate_func=rate_functions.ease_in_quad)
    scene.play(gap.to(split, 0.8), run_time=0.8, rate_func=rate_functions.ease_out_cubic)
    play_in(scene, t, 1, *split.turn(yaw=0.05), run_time=5.6)

    # --- 1. Strings ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    loops = Stage((0.0, 0.0, 0.0), zoom=1.0, yaw=-0.3, pitch=0.15, sway=0.06, distance=18)
    drive(loops, clock, 1.0)
    kinds = [((2, 0.16), (3, 0.08)), ((3, 0.20),), ((5, 0.12), (2, 0.08)), ((4, 0.16),), ((6, 0.09), (3, 0.10))]
    places = [(0, 0, 1.2), (-4.2, 1.5, -1.0), (4.3, 1.2, -0.6), (-3.6, -1.9, 0.2), (3.9, -2.0, 0.0)]
    colors = (cfg.HIGGS, cfg.ELECTRON, cfg.PHOTON, cfg.QUARK, cfg.GLUON)
    strings = []
    for i, (modes, at, color) in enumerate(zip(kinds, places, colors)):
        strings.append(Curve(string_loop(clock, at=at, radius=1.5 if i == 0 else 0.95, modes=modes, tilt=0.35 + 0.25 * i,
                                         phase=1.3 * i), color, width=6 if i == 0 else 4.5))
    for string in strings:
        string.keep_in_frame = True
    loops.add_body(*strings)
    dive(scene, split, loops, *[FadeOut(n) for n in names], run_time=1.8, out=1.14)
    proposed = chip("string theory · speculative", cfg.HIGGS).move_to(UP * 3.45)
    scene.play(*loops.turn(yaw=0.0), FadeIn(proposed), run_time=3.6)
    note = psi_note("if a string were Planck-sized, a building on this scale", y=-3.4)
    cue(scene, t, beat_time(scene, 1) + 16 / PACE)
    scene.play(FadeIn(note, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 2, *loops.turn(yaw=0.35), loops.zoom_to(1.1), run_time=6.0)

    # --- 2. Woven from quantum links ---------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, loops, 0.6, FadeOut(note), FadeOut(proposed))
    web_stage = Stage((0.0, -0.1, 0.0), zoom=1.1, yaw=-0.35, pitch=0.38, sway=0.03, distance=26)
    drive(web_stage, clock, 1.0)
    web = LinkWeb(web_stage, clock)
    proposed_web = chip("emergent space · speculative", cfg.HIGGS).move_to(UP * 3.45)
    show(scene, web_stage, 0.9, FadeIn(proposed_web))
    scene.play(*web_stage.turn(yaw=-0.25), run_time=2.2)
    scene.play(web.order.to(web_stage, 1.0), *web_stage.turn(yaw=0.0), run_time=4.4, rate_func=smooth)
    play_in(scene, t, 3, *web_stage.turn(yaw=0.15), run_time=2.2)

    # --- 3. No experiment yet --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    side = Stage((-4.1, 0.3, 0.0), zoom=1.05, yaw=-0.2, pitch=0.15, sway=0.06, distance=18)
    drive(side, clock, 1.0)
    side.add_body(Curve(string_loop(clock, radius=1.6, modes=((3, 0.18), (5, 0.07)), tilt=0.5), cfg.HIGGS, width=6))
    scene.play(web_stage.zoom_to(0.5), web_stage.glide((3.9, 0.2, 0.0)), FadeOut(proposed_web), run_time=1.1)
    show(scene, side, 0.7)
    tags = [chip("strings", cfg.HIGGS).move_to([-4.1, -2.5, 0]), chip("quantum links", cfg.HIGGS).move_to([3.9, -2.5, 0])]
    scene.play(*[FadeIn(x) for x in tags], run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 11 / PACE)
    open_tag = chip("no experiment has confirmed either", cfg.ORANGE).move_to(UP * 3.4)
    scene.play(FadeIn(open_tag, shift=DOWN * 0.1), run_time=0.6)

    # --- 4. Tested above, open below --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(web_stage.fade(web_stage, 0.0), side.fade(side, 0.0), *[FadeOut(x) for x in (*tags, open_tag)], run_time=0.6)
    retire_stage(scene, web_stage)
    retire_stage(scene, side)
    last = Stage((0.0, 1.2, 0.0), zoom=1.1, yaw=-0.25, pitch=0.3, sway=0.03, distance=28)
    drive(last, clock, 1.0)
    field_sheet(last, lambda A, B: calm(A, B, clock.value, 0.05) + packet(A, B, -2.5 + 0.5 * (clock.value % 10), 0.6, phase=2 * clock.value),
                cfg.ELECTRON, span_x=6.4, span_z=2.6, nx=72, nz=21)
    show(scene, last, 0.8)
    tested = VGroup(check_mark(0.24), txt("tested", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.3).move_to(UP * 3.5)
    below = txt("?", 170, cfg.HIGGS).move_to(DOWN * 2.35)
    scene.play(FadeIn(tested), run_time=0.6)
    scene.play(FadeIn(below, scale=0.85), run_time=1.0)
    finish(scene, t, last, fill=lambda q: [below.animate(rate_func=there_and_back).scale(1.08)], drift=0.2)
