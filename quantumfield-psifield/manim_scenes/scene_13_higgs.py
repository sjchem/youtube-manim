"""Scene 13 — The field that's switched on. Two sheets over a faint zero level:
the electron field rests on it; the purple Higgs field floats steadily above
it, never at zero. A 3D hill-in-a-valley landscape: a ball balances on the
hill, rolls off and settles in the round valley. An electron ripple stays tied
to the Higgs sheet by glowing threads. The threads are cut: an atom's
electrons stream away and only the nucleus is left. The apple returns with a
question about its weight.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene13Higgs(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13")

    # --- 0. Never at zero -----------------------------------------------------------------------------------------------
    clock, level, ripple, tie = Knob(0.0), Knob(0.0), Knob(0.0), Knob(0.0)
    stage = Stage((0.0, -0.3, 0.0), zoom=1.08, yaw=-0.35, pitch=0.3, sway=0.03, distance=40)
    drive(stage, clock, 1.0)
    stage.add_body(Grid((0, -1.35, 0), (1, 0, 0), (0, 0, 1), (-6, 6), (-2.4, 2.4), step=1.2, opacity=0.35))
    x_of = lambda: -3.0 + 0.55 * max(clock.value - 24.0, 0.0)  # noqa: E731

    def electrons(X, Z):
        return calm(X, Z, clock.value, 0.03) + ripple.value * packet(X, Z, x_of(), 0.7, k=2.8, width=0.65, phase=3 * clock.value)

    def higgs(X, Z):
        return calm(X, Z, clock.value + 2, 0.03) + 0.28 * tie.value * np.exp(-((X - x_of()) ** 2 + Z ** 2) / 0.7)

    blue = field_sheet(stage, electrons, cfg.ELECTRON, y0=-1.3, span_x=5.8, span_z=2.3, nx=64, nz=17, presence=0.0)
    purple = field_sheet(stage, higgs, cfg.HIGGS, y0=lambda: -1.3 + 2.9 * level.value, span_x=5.8, span_z=2.3, nx=64, nz=17,
                         presence=0.0)
    scene.add(stage)
    scene.play(stage.fade(blue, 1.0), run_time=1.2)
    zero = Tag(txt("zero", cfg.FONT["small"], cfg.MUTED), (5.4, -1.35, -2.4), offset=UP * 0.35)
    zero.presence = 0.0
    stage.add_overlay(zero)
    scene.play(stage.fade(zero, 1.0), stage.fade(purple, 1.0), run_time=1.0)
    name = tracked("the Higgs field", 34, cfg.HIGGS).move_to(UP * 3.45)
    scene.play(level.to(stage, 1.0), FadeIn(name), run_time=2.0, rate_func=smooth)
    play_in(scene, t, 1, *stage.turn(yaw=-0.1, pitch=0.24), run_time=5.4)

    # --- 1. The hill and the valley ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(stage.fade(stage, 0.0), FadeOut(name), run_time=0.6)
    land = Stage((0.0, -1.35, 0.0), zoom=1.55, yaw=-0.3, pitch=0.42, sway=0.03, distance=16)
    r, a = np.meshgrid(np.linspace(0.0, 1.42, 24), np.linspace(0, 2 * np.pi, 61))
    unit, lift = 2.0, 1.75
    H = pm.mexican_hat(r)
    surface = np.stack([unit * r * np.cos(a), lift * H, unit * r * np.sin(a)], axis=-1)
    hat = Mesh(surface, cfg.HIGGS, heat=np.clip(1 - H, 0, 1) * 0.7, width=1.8, opacity=0.75)
    out, around = Knob(0.0), Knob(1.1)

    def ball_at():
        s = out.value
        return np.array([unit * s * np.cos(around.value), lift * pm.mexican_hat(s) + 0.2, unit * s * np.sin(around.value)])

    ball = Ball(ball_at, 0.2, cfg.GOLD, layers=20)
    shine = Halo(ball, cfg.GOLD, reach=2.8, peak=0.35)
    ball.bias, shine.bias = 4, 3.9
    land.add_body(hat, shine, ball)
    show(scene, land, 0.8)
    sketch = chip("energy landscape, schematic", cfg.MUTED, cfg.FONT["tiny"]).move_to(LEFT * 4.9 + UP * 3.5)
    scene.play(FadeIn(sketch), *land.turn(yaw=-0.1), run_time=1.0)
    cue(scene, t, beat_time(scene, 1) + 23 / PACE)
    scene.play(out.to(land, 0.06), run_time=0.8, rate_func=rate_functions.ease_in_quad)
    scene.play(out.to(land, 1.2), run_time=0.9, rate_func=rate_functions.ease_in_quad)
    scene.play(out.to(land, 0.88), run_time=0.5, rate_func=smooth)
    scene.play(out.to(land, 1.0), run_time=0.4, rate_func=smooth)
    play_in(scene, t, 2, around.to(land, 2.6), *land.turn(yaw=0.15), run_time=3.2, rate_func=smooth)

    # --- 2. The electron feels it ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, land, 0.6, FadeOut(sketch))
    offsets = np.array([[dx, dz] for dx in np.linspace(-0.6, 0.6, 5) for dz in (-0.35, 0.35)])

    def threads():
        x = x_of() + offsets[:, 0]
        z = offsets[:, 1]
        pts = np.zeros((2 * len(x), 3))
        pts[0::2] = np.column_stack([x, -1.3 + electrons(x, z), z])
        pts[1::2] = np.column_stack([x, 1.6 + higgs(x, z), z])
        return pts

    ties = Needles(threads, cfg.HIGGS, width=3.0, opacity=0.8)
    ties.presence = 0.0
    stage.add_body(ties)
    zero.presence = 0.0
    clock.value = 24.0
    stage.yaw, stage.pitch = -0.3, 0.3
    scene.play(stage.fade(stage, 1.0), run_time=0.8)
    scene.play(ripple.to(stage, 1.0), run_time=1.0)
    scene.play(stage.fade(ties, 1.0), tie.to(stage, 1.0), run_time=1.0)
    mass = chip("this link is the electron's mass", cfg.WHITE).move_to(DOWN * 3.45)
    scene.play(FadeIn(mass, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 3, *stage.turn(yaw=0.1), run_time=9.6)

    # --- 3. Without it -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.6, FadeOut(mass))
    lone = Stage((0.0, 0.0, 0.0), zoom=1.7, yaw=-0.3, pitch=0.3, sway=0.04, distance=18)
    drive(lone, clock, 1.0)
    atom = Atom(lone, clock, size=1.35, dots=420)
    burst = Knob(0.0)
    base = atom._cloud / np.linalg.norm(atom._cloud, axis=1, keepdims=True)
    inner = atom.cloud.points
    atom.cloud.points = lambda: inner() + base * 9.0 * burst.value
    halo_field = Halo(Ball((0, 0, 0), 1.0, cfg.HIGGS), cfg.HIGGS, reach=2.3, layers=16, peak=0.4)
    halo_field.bias = -50
    lone.add_body(halo_field)
    show(scene, lone, 0.7)
    scene.play(*lone.turn(yaw=0.0), run_time=1.3)
    scene.play(lone.fade(halo_field, 0.0), run_time=0.8)
    play_in(scene, t, 4, burst.to(lone, 1.0), lone.fade(atom.cloud, 0.0, rate_func=rate_functions.ease_in_expo),
            run_time=5.0, rate_func=rate_functions.ease_in_quad)

    # --- 4. And the apple's weight? ------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, lone, 0.4)
    fruit = Stage((0.0, 0.2, 0.0), zoom=1.1, yaw=-0.2, pitch=0.3, sway=0.03)
    apple = Apple(fruit, size=1.9)
    apple.spin(0.45)
    show(scene, fruit, 0.7)
    idea = chip("weight = Higgs?", cfg.HIGGS, cfg.FONT["body"]).move_to(DOWN * 3.2 + LEFT * 0.4)
    scene.play(FadeIn(idea, shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 4) + 14 / PACE)
    scene.play(Create(cross_mark(0.36).next_to(idea, RIGHT, buff=0.35)), run_time=0.6)
    finish(scene, t, fruit, fill=lambda q: [fruit.zoom_to(1.2)])
