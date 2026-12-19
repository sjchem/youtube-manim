"""Scene 10 — The third law. The hero is a projected 3D perfect crystal
(``crystal_stage``, a 4 × 4 × 4 lattice) whose atoms jiggle with an
amplitude from ``pm.CRYSTAL``, beside a kelvin thermometer at 298 K. The
crystal cools: the jiggling calms, the atoms turn blue, and a gold "ways"
meter (schematic) drains. At 0 K the thermometer reads 0 with
"0 K = −273.15 °C" and a big gold "Ω = 1". Its name: S = k_B ln 1 = 0,
boxed, with "the third law: a perfect crystal, S → 0 as T → 0". The camera
moves in: the atoms still tremble a little, "zero-point motion (quantum)".
Last, water's absolute entropy is drawn from 0 K to 420 K (``EntropyPlot``,
``pm.ABSOLUTE``, approximate model): a smooth rise, a jump at melting, a
taller jump at boiling, labelled, with "absolute entropy: measured from a
true zero".
"""

from manim_scenes.lesson_flow import *

C, A = pm.CRYSTAL, pm.ABSOLUTE


class Scene10ThirdLaw(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "The third law")

    # --- 0. a perfect crystal at room temperature ---------------------------------------------------------------------------
    xtal, cx = crystal_stage(at=[-2.6, -0.2, 0], zoom=1.25, yaw=0.5, pitch=0.35)
    therm = Thermometer(cx.temp, at=[2.8, 0.0, 0], height=3.6, low=0.0, high=320.0, unit="K", label="T")
    show(scene, xtal, 0.9, FadeIn(therm))
    name = lines("a perfect crystal", "at room temperature", size=cfg.FONT["body"]).move_to([-2.6, -3.05, 0])
    scene.play(FadeIn(name, shift=UP * 0.1), *xtal.turn(yaw=0.62), run_time=1.0)
    play_in(scene, t, 1, *xtal.turn(yaw=0.72), run_time=2.0)

    # --- 1. cool it: fewer ways ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ways = bar_meter(lambda: max((cx.temp() / C.t_room) ** 0.7, 0.04), 1.0, at=[5.9, 0.2, 0], height=3.2, color=cfg.COUNT,
                     label=r"\Omega")
    ways_note = note("ways (schematic)").next_to(ways, DOWN, buff=0.15).shift(DOWN * 0.35)
    scene.play(FadeOut(name), FadeIn(ways), FadeIn(ways_note), run_time=0.6)
    scene.play(cx.temp.to(xtal, 60.0, rate_func=smooth), *xtal.turn(yaw=0.85), run_time=5.5)
    play_in(scene, t, 2, *xtal.turn(yaw=0.9), run_time=1.0)

    # --- 2. absolute zero: one microstate -------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(cx.temp.to(xtal, 0.0, rate_func=smooth), *xtal.turn(yaw=0.96), run_time=3.2)
    zero = VGroup(txt("0 K", cfg.FONT["section"], cfg.ICE), txt("=", cfg.FONT["section"], cfg.WHITE),
                  txt(f"{rd.signed(-pm.ZERO_C, 2)} °C", cfg.FONT["section"], cfg.WHITE)).arrange(RIGHT, buff=0.25)
    zero.move_to([-2.6, 3.1, 0])
    scene.play(FadeIn(zero, shift=DOWN * 0.1), run_time=0.7)
    scene.wait(2.4)
    omega = eq([r"\Omega", "=", "1"], cfg.FONT["hero"], cfg.COUNT).move_to([-2.6, -3.0, 0])
    play_in(scene, t, 3, FadeIn(omega, scale=1.15), Indicate(ways.frame, color=cfg.COUNT), run_time=0.9)

    # --- 3. S = k ln 1 = 0: the third law --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(therm), FadeOut(ways), FadeOut(ways_note), FadeOut(zero), xtal.zoom_to(0.95), run_time=0.6)
    scene.play(*xtal.turn(yaw=1.0), xtal.anchor.animate.move_to([-4.0, 0.4, 0]),
               omega.animate.scale(0.7).move_to([-4.0, -2.9, 0]), run_time=0.8)
    law = eq(["S", "=", r"k_B", r"\ln 1", "=", "0"], cfg.FONT["hero"], cfg.WHITE)
    paint(law, {0: cfg.ENTROPY, 3: cfg.COUNT, 5: cfg.RESULT})
    law_box = boxed(law, cfg.RESULT).move_to([2.6, 1.1, 0])
    scene.play(FadeIn(law, scale=1.05), Create(law_box.frame), run_time=1.0)
    scene.wait(1.8)
    third = VGroup(txt("the third law", cfg.FONT["section"], cfg.GOLD),
                   txt("a perfect crystal:", cfg.FONT["body"], cfg.WHITE),
                   eq(r"S \to 0 \ \text{ as } \ T \to 0", cfg.FONT["section"], cfg.ENTROPY)).arrange(DOWN, buff=0.25)
    third.move_to([2.6, -1.9, 0])
    play_in(scene, t, 4, FadeIn(third, shift=UP * 0.1), run_time=0.8)

    # --- 4. never perfectly still: zero-point motion ----------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(law_box), FadeOut(third), FadeOut(omega), run_time=0.5)
    scene.play(xtal.anchor.animate.move_to([-2.4, 0.1, 0]), xtal.zoom_to(1.75), *xtal.turn(yaw=0.8, pitch=0.28), run_time=1.6)
    zpm = lines("still a tiny jiggle:", "zero-point", "motion (quantum)", size=cfg.FONT["body"]).move_to([4.3, 0.1, 0])
    zpm[1:].set_color(cfg.ICE)
    scene.play(FadeIn(zpm, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 5, *xtal.turn(yaw=0.7), run_time=1.5)

    # --- 5. absolute entropy: warming water from 0 K -------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, xtal, 0.5, FadeOut(zpm))
    plot = EntropyPlot(at=[-0.6, -0.2, 0], x_length=8.6, y_length=4.8)
    plot.t.value = 0.0
    note_m = note("water · approximate model").move_to([-0.6, 3.2, 0])
    scene.add(plot)
    scene.play(FadeIn(plot.axes), FadeIn(note_m), run_time=0.6)
    scene.play(plot.t.to(plot, A.t_melt, rate_func=linear), run_time=2.6)
    melt = txt("melting", cfg.FONT["small"], cfg.ICE).next_to(plot.axes.c2p(A.t_melt, A.entropy(A.t_melt) + A.jump_melt / 2), LEFT, buff=0.2)
    scene.play(FadeIn(melt), run_time=0.4)
    scene.play(plot.t.to(plot, A.t_boil, rate_func=linear), run_time=2.0)
    boil = txt("boiling", cfg.FONT["small"], cfg.HEAT).next_to(plot.axes.c2p(A.t_boil, A.entropy(A.t_boil) + A.jump_boil / 2), LEFT, buff=0.2)
    scene.play(FadeIn(boil), run_time=0.4)
    scene.play(plot.t.to(plot, A.t_end, rate_func=linear), run_time=1.0)
    absolute = VGroup(result_label("absolute entropy", cfg.ENTROPY, cfg.FONT["body"]),
                      txt("measured from a true zero", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.2)
    absolute.move_to([-1.7, 1.5, 0])
    scene.play(FadeIn(absolute, shift=UP * 0.1), run_time=0.7)
    plot.clear_updaters()
    finish(scene, t, fill=lambda left: [Indicate(absolute[0], color=cfg.ENTROPY, scale_factor=1.04)])
