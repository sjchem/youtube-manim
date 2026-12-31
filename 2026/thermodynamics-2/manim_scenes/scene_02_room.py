"""Scene 02 — A reaction needs room. Part 1's rule returns first, painted by
quantity (ΔU gold, q orange, w blue). Then the hero cylinder (``Cylinder``)
holds a reacting gas under a free piston; periwinkle arrows press down on the
piston: the air's steady pressure. "Predict" with a 3-2-1 ring. The reaction
runs: the drawn molecules grow from 30 to 60 (``ROOM``, illustrative) and the
piston rises with them, 1 L → 2 L, because at constant p and T the volume
follows the amount of gas (``follow_count``); the gas briefly warms, a blue
arrow rises from the piston ("pushes the air back = work"). Then orange
arrows carry heat out through the floor and the gas cools back. Panel:
"heat collected ≠ ΔU" and w = −pΔV. Last, the rearranged first law on its own
line: q_p = ΔU + pΔV.
"""

from manim_scenes.lesson_flow import *

R = pm.ROOM
WARM = 360.0          # illustrative peak temperature of the reacting gas (K)


class Scene02Room(Scene):
    def construct(self) -> None:
        play_scene(self)


def air_arrows(cyl, xs=(-0.8, 0.8)) -> list[Vector]:
    """The atmosphere pressing on the piston (periwinkle, following the piston top)."""
    return [Vector(lambda x=x: cyl.piston_top() + np.array([x, 1.45, 0.3]),
                   lambda x=x: cyl.piston_top() + np.array([x, 0.55, 0.3]), cfg.PEXT, width=0.08, tip=0.24) for x in xs]


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "A reaction needs room")

    # --- 0. part one's rule ---------------------------------------------------------------------------------------
    law = paint(eq([r"\Delta U", "=", "q", "+", "w"], cfg.FONT["hero"]), {0: cfg.U_COLOR, 2: cfg.HEAT, 4: cfg.WORK})
    law.move_to([0, 0.6, 0])
    tag = txt("from part one", cfg.FONT["small"], cfg.MUTED).next_to(law, UP, buff=0.45)
    scene.play(FadeIn(tag), Write(law), run_time=1.4)
    doors = VGroup(chip("heat", cfg.HEAT, cfg.FONT["body"]), chip("work", cfg.WORK, cfg.FONT["body"])).arrange(RIGHT, buff=0.8)
    doors.next_to(law, DOWN, buff=0.7)
    scene.wait(3.0)
    scene.play(FadeIn(doors, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.6)
    scene.play(FadeOut(tag), FadeOut(doors), run_time=0.4)
    play_in(scene, t, 1, law.animate.scale(0.75).move_to([4.3, 2.9, 0]), run_time=0.8)

    # --- 1. a reaction under a free piston ------------------------------------------------------------------------
    beat(scene, t, 1)
    stage, cyl = cylinder_stage(at=[-3.7, 0.15, 0], zoom=1.4, yaw=0.3, pitch=0.26, litres=R.v1, n=R.molecules_after,
                                count=R.molecules_before, glass_top=height_of(R.v2) + PISTON_T + 0.35)
    cyl.follow_count(R.litres_for)
    air = air_arrows(cyl)
    hidden(*air)
    stage.add_overlay(*air)
    show(scene, stage, 1.0)
    react = chip("reacting gas", cfg.WARM_GAS, cfg.FONT["body"]).move_to([3.6, 1.4, 0])
    scene.play(FadeIn(react, shift=LEFT * 0.1), run_time=0.6)
    scene.wait(1.2)
    scene.play(*[stage.fade(v, 1.0) for v in air], run_time=0.8)
    airchip = chip("the air: steady pressure", cfg.PEXT, cfg.FONT["body"]).move_to([3.6, 0.1, 0])
    fit_width(airchip, 6.6)
    play_in(scene, t, 2, FadeIn(airchip, shift=LEFT * 0.1), run_time=0.7)

    # --- 2. predict -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(react), FadeOut(airchip), run_time=0.4)
    ask = VGroup(txt("more gas made…", cfg.FONT["body"], cfg.WHITE), txt("the piston?", cfg.FONT["section"], cfg.GOLD))
    ask.arrange(DOWN, buff=0.3).move_to([3.6, 0.9, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    scene.wait(2.0)
    countdown(scene, [3.6, -1.3, 0], 3)

    # --- 3. it rises: more gas pushes the air back ------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), run_time=0.4)
    lift = hidden(work_vector(cyl, down=False, length=1.0))
    lift.start = lambda: cyl.piston_top() + np.array([0.0, 0.12, 0.3])
    lift.end = lambda: cyl.piston_top() + np.array([0.0, 1.15, 0.3])
    stage.add_overlay(lift)
    number = Integer(cyl.gas.n_shown(), font_size=cfg.FONT["section"] * 1.1, color=cfg.WARM_GAS)
    count = VGroup(txt("molecules drawn:", cfg.FONT["body"], cfg.WHITE), number).arrange(RIGHT, buff=0.3)
    count.move_to([3.6, 1.9, 0])
    number.add_updater(lambda m: m.set_value(cyl.gas.n_shown()))
    scene.play(FadeIn(count), stage.fade(lift, 1.0), run_time=0.6)
    scene.play(cyl.gas.count.to(stage, R.molecules_after, rate_func=smooth),
               cyl.to_temp(WARM, rate_func=there_and_back_with_pause), *stage.turn(yaw=0.45), run_time=4.2)
    rises = result_label("it rises", cfg.GOLD, cfg.FONT["section"]).move_to([3.6, 0.9, 0])
    pushes = txt("pushing the air back = work", cfg.FONT["body"], cfg.WORK).move_to([3.6, -0.2, 0])
    fit_width(pushes, 6.8)
    scene.play(FadeIn(rises, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 4, FadeIn(pushes, shift=UP * 0.1), run_time=0.6)

    # --- 4. heat leaves too; work is −pΔV ----------------------------------------------------------------------------
    beat(scene, t, 4)
    number.clear_updaters()
    scene.play(FadeOut(rises), FadeOut(pushes), FadeOut(count), stage.fade(lift, 0.0), run_time=0.5)
    out = heat_vectors(cyl, inward=False)
    hidden(*out)
    stage.add_overlay(*out)
    cyl.temp.value = WARM
    scene.play(*[stage.fade(v, 1.0) for v in out], cyl.to_temp(pm.START.t), run_time=1.8)
    collected = VGroup(txt("heat collected", cfg.FONT["body"], cfg.HEAT), eq(r"\neq\ \Delta U", cfg.FONT["section"], cfg.U_COLOR))
    collected.arrange(RIGHT, buff=0.3).move_to([3.6, 1.2, 0])
    scene.play(FadeIn(collected, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.2)
    work = paint(eq(["w", "=", "-", "p", r"\Delta V"], cfg.FONT["title"]), {0: cfg.WORK, 3: cfg.PEXT, 4: cfg.VOLUME})
    work.move_to([3.6, -0.5, 0])
    play_in(scene, t, 5, Write(work), run_time=1.0)

    # --- 5. the first law, rearranged at constant pressure ----------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.6, FadeOut(collected), FadeOut(work), FadeOut(law))
    rule = paint(eq([r"q_p", "=", r"\Delta U", "+", r"p\,\Delta V"], cfg.FONT["hero"]),
                 {0: cfg.HEAT, 2: cfg.U_COLOR, 4: cfg.PEXT}).move_to([0, 0.5, 0])
    under = VGroup(txt("heat at constant pressure", cfg.FONT["small"], cfg.HEAT).next_to(rule[0], DOWN, buff=0.5),
                   txt("energy spent making room", cfg.FONT["small"], cfg.PEXT).next_to(rule[4], DOWN, buff=0.5))
    scene.play(Write(rule), run_time=1.4)
    scene.play(FadeIn(under, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [Indicate(rule[4], color=cfg.WHITE, scale_factor=1.05)])
