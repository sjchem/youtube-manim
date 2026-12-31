"""Scene 05 — A wave in nothing. James Clerk Maxwell's portrait. A charge
shakes, and a 3D electromagnetic wave runs off to the right: yellow electric
arrows standing up, teal magnetic arrows lying flat, both travelling together.
The speed appears. Then two familiar waves with their stuff visible (water
surface, squeezed air) beside light with a question mark. The Michelson-Morley
interferometer turns in a supposed ether wind that is not there. The ether
fades and the wave keeps running alone.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene05Light(Scene):
    def construct(self) -> None:
        play_scene(self)


def em_wave(stage: Stage, clock: Knob, front: Knob, *, x0: float = -5.0, x1: float = 6.0, amp: float = 1.35,
            k: float = 1.9, arrows: int = 34) -> list:
    """E (yellow, vertical) and B (teal, horizontal) in phase, travelling along +x, filled in up to ``front``."""
    xs = np.linspace(x0, x1, 200)

    def level(x):
        reach = x0 + (x1 - x0) * front.value
        return amp * np.sin(k * (x - x0) - 3.0 * clock.value) / (1 + np.exp(np.clip((x - reach) / 0.12, -40, 40)))

    bodies = [Curve(lambda: np.column_stack([xs, level(xs), 0 * xs]), cfg.E_FIELD, width=5),
              Curve(lambda: np.column_stack([xs, 0 * xs, level(xs)]), cfg.B_FIELD, width=5),
              Needles(lambda: stems(np.linspace(x0, x1, arrows), level, 1), cfg.E_FIELD, width=2.6, opacity=0.6),
              Needles(lambda: stems(np.linspace(x0, x1, arrows), level, 2), cfg.B_FIELD, width=2.6, opacity=0.6)]
    stage.add_body(*bodies)
    return bodies


def stems(xs, level, axis: int) -> np.ndarray:
    pts = np.zeros((2 * len(xs), 3))
    pts[:, 0] = np.repeat(xs, 2)
    pts[1::2, axis] = level(xs)
    return pts


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05")

    # --- 0. Maxwell ------------------------------------------------------------------------------------------------
    clock, front = Knob(0.0), Knob(0.0)
    face = portrait("maxwell", "James Clerk Maxwell", pm.HISTORY["maxwell"], height=4.0).move_to(LEFT * 4.4 + UP * 0.3)
    lines = Stage((2.6, 0.2, 0.0), zoom=0.62, yaw=-0.5, pitch=0.35, sway=0.05, distance=30)
    magnet = Magnet(lines, angles=(1.17, 1.44, 1.85), wraps=6, unit=1.16)
    for curve in magnet.slice + magnet.lines:
        curve.keep_in_frame = True
    for c in (*magnet.lines, *magnet.slice):
        c.presence = 0.8
    show(scene, lines, 1.0, FadeIn(face, shift=RIGHT * 0.15))
    play_in(scene, t, 1, *lines.turn(yaw=0.1), run_time=4.6)

    # --- 1. Shake a charge -------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    stage = Stage((0.0, 0.0, 0.0), zoom=1.12, yaw=-0.45, pitch=0.3, sway=0.03, distance=24)
    for body in em_wave(stage, clock, front, arrows=24):
        body.keep_in_frame = True
    charge = Ball(lambda: np.array([-5.0, 0.55 * np.sin(-3.0 * clock.value), 0.0]), 0.24, cfg.ELECTRON, layers=16)
    stage.add_body(Halo(charge, cfg.ELECTRON, reach=3.0), charge)
    drive(stage, clock, 1.0)
    hide(scene, lines, 0.6, FadeOut(face))
    show(scene, stage, 0.8)
    scene.play(front.to(stage, 1.0), run_time=6.0, rate_func=linear)
    play_in(scene, t, 2, *stage.turn(yaw=-0.75, pitch=0.42), run_time=5.0)

    # --- 2. The speed of light ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(*stage.turn(yaw=-0.3, pitch=0.25), run_time=3.2)
    speed = VGroup(eq(rf"{int(round(pm.c_from_maxwell() / 1e6, -1))}\,000", cfg.FONT["title"], cfg.PHOTON),
                   txt("km per second", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.35).move_to(DOWN * 3.1)
    scene.play(FadeIn(speed, shift=UP * 0.12), run_time=0.8)
    play_in(scene, t, 3, *stage.turn(yaw=0.15), run_time=7.0)

    # --- 3. A ripple in what? ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(speed), stage.zoom_to(0.49), stage.glide((4.6, 0.7, 0.0)), stage.fade(charge, 0.0),
               *stage.turn(yaw=-0.5), run_time=1.2)
    for body in stage.bodies[-2:]:
        body.presence = 0.0
    media = Stage((-2.7, 0.7, 0.0), zoom=1.0, yaw=-0.3, pitch=0.45, sway=0.02, distance=30)
    water = field_sheet(media, lambda X, Z: 0.28 * np.sin(2.6 * X - 2.4 * clock.value) + 0.05 * np.sin(3 * Z + clock.value),
                        cfg.COLD, span_x=1.7, span_z=1.0, nx=34, nz=11, centre=(-2.75, 0.0), presence=0.0)
    gx, gy, gz = np.meshgrid(np.linspace(0.75, 3.35, 22), np.linspace(-0.55, 0.55, 4), np.linspace(-0.7, 0.7, 4))
    air = GlowDots(lambda: np.column_stack([(gx + 0.13 * np.sin(3.6 * gx - 3.2 * clock.value)).ravel(), gy.ravel(), gz.ravel()]),
                   cfg.WHITE, radius=0.035, reach=2.2)
    air.presence = 0.0
    media.add_body(air)
    scene.add(media)
    labels = [tracked("water", 30, cfg.COLD, 1500).move_to([-5.4, -1.6, 0]), tracked("air", 30, cfg.WHITE, 1500).move_to([-0.6, -1.6, 0]),
              txt("?", 96, cfg.PHOTON).move_to([4.6, -1.75, 0])]
    scene.play(media.fade(water, 1.0), FadeIn(labels[0]), run_time=0.8)
    scene.play(media.fade(air, 1.0), FadeIn(labels[1]), run_time=0.8)
    scene.play(FadeIn(labels[2], scale=0.8), run_time=0.6)
    play_in(scene, t, 4, *media.turn(yaw=0.0), *stage.turn(yaw=-0.2), run_time=7.5)

    # --- 4. No ether ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(media.fade(media, 0.0), stage.fade(stage, 0.0), *[FadeOut(x) for x in labels], run_time=0.7)
    retire_stage(scene, media)
    lab = Stage((0.0, -0.1, 0.0), zoom=1.25, yaw=-0.5, pitch=0.62, sway=0.0, distance=24)
    lab_clock, table, wind = Knob(0.0), Knob(0.0), Knob(1.0)
    drive(lab, lab_clock, 1.0)
    interferometer(lab, lab_clock, table)
    rng = np.random.default_rng(cfg.SEED + 5)
    gusts = rng.uniform([-7, -0.6, -4], [7, 1.2, 4], (70, 3))

    def streaks():
        head = gusts.copy()
        head[:, 0] = (gusts[:, 0] + 2.2 * lab_clock.value + 7) % 14 - 7
        pts = np.empty((140, 3))
        pts[0::2], pts[1::2] = head, head - [0.7, 0, 0]
        return pts

    ether = Needles(streaks, cfg.HIGGS, width=2.4, opacity=0.55)
    lab.add_body(ether)
    show(scene, lab, 0.8)
    tag = chip("ether wind?", cfg.HIGGS).move_to(UP * 3.45)
    scene.play(FadeIn(tag), table.to(lab, np.pi / 2), run_time=4.4, rate_func=smooth)
    cross = cross_mark(0.34).next_to(tag, RIGHT, buff=0.3)
    scene.play(Create(cross), lab.fade(ether, 0.0), run_time=1.0)
    play_in(scene, t, 5, table.to(lab, np.pi), run_time=4.6, rate_func=smooth)

    # --- 5. The field is the thing ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, lab, 0.7, FadeOut(tag), FadeOut(cross))
    stage.zoom, stage.yaw, stage.pitch = 1.1, -0.65, 0.3
    stage.anchor.move_to(ORIGIN)
    scene.play(stage.fade(stage, 1.0), run_time=1.0)
    scene.play(*stage.turn(yaw=-0.1, pitch=0.36), stage.zoom_to(1.14), run_time=4.0)
    line = result_label("The field is the thing.", cfg.WHITE).move_to(DOWN * 3.25)
    scene.play(FadeIn(line, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, stage, drift=0.3)
