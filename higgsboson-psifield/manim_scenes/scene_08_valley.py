"""Scene 08 — The hill and the valley. A pencil stands on its tip on a dark
table and falls; five more fall, every one in a different direction. A blue
bowl appears: the energy landscape of an ordinary field, with a gold ball at
rest in the middle. The bowl turns violet, its centre rises and it becomes the
Mexican hat with the ball now stranded on top. The ball rolls off, computed
with friction, and settles in the glowing round valley, away from zero.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene08Valley(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08")
    clock = Knob(0.0)

    # --- 0. On its tip ------------------------------------------------------------------------------------------------
    table = Stage((0.0, -1.5, 0.0), zoom=1.2, yaw=-0.3, pitch=0.42, sway=0.03, distance=18)
    drive(table, clock, 1.0)
    table.add_body(Grid((0, 0, 0), (1, 0, 0), (0, 0, 1), (-5.4, 5.4), (-3.6, 3.6), step=0.9, opacity=0.28))
    a = np.linspace(0, 2 * PI, 90)
    circle = Curve(2.9 * np.column_stack([np.cos(a), 0 * a, np.sin(a)]), cfg.CYAN, width=2.4, opacity=0.5)
    table.add_body(circle)
    fall = pm.pencil_fall(0.012, 1.0)
    ways = (0.55, 1.75, 2.9, 4.0, 5.1, 6.05)
    drop = [Knob(0.0) for _ in ways]
    shiver = Knob(1.0)
    pencils = []
    for k, (way, knob) in enumerate(zip(ways, drop)):
        tilt = lambda knob=knob, k=k: pm.sample(fall, knob.value) + (0.016 * shiver.value * np.sin(7 * clock.value) if k == 0 else 0)  # noqa: E731
        p = pencil_body(table, tilt, lambda way=way: way, length=2.9)
        if k:
            hidden(*p.items)
        pencils.append(p)
    show(scene, table, 1.0)
    play_in(scene, t, 1, *table.turn(yaw=0.1), shiver.to(table, 2.4), run_time=6.0, rate_func=smooth)

    # --- 1. One direction ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    shiver.value = 0.0
    scene.play(drop[0].to(table, 1.0, rate_func=linear), run_time=1.5)
    cue(scene, t, beat_time(scene, 1) + 10 / PACE)
    for k in range(1, len(ways)):
        for item in pencils[k].items:
            item.presence = 1.0
        scene.play(drop[k].to(table, 1.0, rate_func=linear), run_time=0.72)
    play_in(scene, t, 2, *table.turn(yaw=0.35, pitch=0.7), run_time=2.6, rate_func=smooth)

    # --- 2. A map of energy ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, table, 0.6)
    morph = Knob(0.0)
    r_max = 1.5
    grid = np.linspace(0, r_max, 300)

    def shape(r):
        """The bowl-to-hat family with its lowest point at 0 and its rim at 1."""
        v = pm.landscape(grid, morph.value)
        return (pm.landscape(r, morph.value) - v.min()) / (pm.landscape(r_max, morph.value) - v.min())

    land = Stage((0.0, -1.55, 0.0), zoom=1.28, yaw=-0.4, pitch=0.40, sway=0.03, distance=18)
    bowl = Hat(land, shape, color=cfg.ELECTRON, out=0.0, r_max=r_max)
    hat = Hat(land, shape, color=cfg.HIGGS, out=0.0, r_max=r_max)
    hidden(*bowl.bodies(), *hat.bodies())
    scene.add(land)
    scene.play(land.fade(bowl.mesh, 1.0), run_time=1.2)
    out = Vector((0, 0.0, 0), (4.4, 0.0, 0), cfg.WHITE, width=0.07, tip=0.26)
    rise = Vector((-4.55, 0.0, 0), (-4.55, 2.5, 0), cfg.WHITE, width=0.07, tip=0.26)
    out_tag = Tag(txt("stronger field", cfg.FONT["small"], cfg.WHITE), (4.0, 0, 0), offset=RIGHT * 0.2 + DOWN * 0.55)
    up_tag = Tag(txt("energy", cfg.FONT["small"], cfg.WHITE), (-4.55, 2.5, 0), offset=UP * 0.4)
    hidden(out, rise, out_tag, up_tag)
    land.add_overlay(out, rise, out_tag, up_tag)
    scene.play(land.fade(rise, 1.0), land.fade(up_tag, 1.0), run_time=0.8)
    cue(scene, t, beat_time(scene, 2) + 16 / PACE)
    scene.play(land.fade(out, 1.0), land.fade(out_tag, 1.0), run_time=0.8)
    play_in(scene, t, 3, *land.turn(yaw=-0.15), run_time=5.4, rate_func=smooth)

    # --- 3. An ordinary field rests at zero --------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    rock = Knob(0.0)
    swing = lambda: 0.95 * np.exp(-0.62 * rock.value) * np.cos(3.0 * rock.value)  # noqa: E731
    bowl.ball.pos = on_hat(bowl.mesh, swing, bowl.around, lift=0.21)
    scene.play(*stage_fade(land, (out, out_tag, rise, up_tag), 0.0), land.fade(bowl.ball, 1.0), land.fade(bowl.shine, 1.0),
               land.fade(bowl.front, 1.0), run_time=0.7)
    zero = chip("rests at zero", cfg.ELECTRON).move_to(DOWN * 3.35)
    scene.play(rock.to(land, 4.2, rate_func=linear), run_time=3.8)
    scene.play(FadeIn(zero, shift=UP * 0.1), rock.to(land, 5.0, rate_func=linear), run_time=0.7)
    play_in(scene, t, 4, rock.to(land, 8.0, rate_func=linear), run_time=2.6)

    # --- 4. The hat ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(zero), run_time=0.3)
    rock.value = 40.0
    scene.play(*[land.fade(b, 0.0) for b in bowl.bodies()], *[land.fade(b, 1.0) for b in hat.bodies()], run_time=0.9)
    scene.play(morph.to(land, 1.0), *land.turn(yaw=0.0, pitch=0.34), run_time=2.6, rate_func=smooth)
    name = tracked("the Mexican hat", 36, cfg.HIGGS).move_to(UP * 3.6)
    cue(scene, t, beat_time(scene, 4) + 19 / PACE)
    scene.play(FadeIn(name), run_time=0.6)
    play_in(scene, t, 5, *land.turn(yaw=0.35), run_time=6.6, rate_func=smooth)

    # --- 5. Rolling off --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    path = pm.roll_path(lambda x: 4 * x**3 - 4 * x, 0.012, 0.0, 6.0, damping=0.85, gain=1.6)
    move = Knob(0.0)
    hat.ball.pos = on_hat(hat.mesh, lambda: pm.sample(path, move.value), hat.around, lift=0.21)
    scene.play(FadeOut(name), run_time=0.4)
    scene.play(move.to(land, 1.0, rate_func=linear), run_time=5.4)
    on = chip("lowest energy: the field is on", cfg.HIGGS).move_to(DOWN * 3.35)
    scene.play(FadeIn(on, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, land, fill=lambda q: [hat.around.to(land, hat.around.value + 0.35 * q, rate_func=smooth)])
