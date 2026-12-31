"""Scene 14 — Electrolysis at work.

One application at a time, each with its name on top.
Electroplating (``PlatingMini``): a steel key hangs as the cathode in blue
copper-ion solution, a copper bar is the anode, a battery symbol between their
wires; blue Cu²⁺ ions stream to the key and a copper coat thickens round its
outline. Refining (``RefiningMini``): an impure copper anode (grey specks)
shrinks, a thin pure-copper cathode thickens, the specks drop to the floor as
"sludge". Splitting water (``WaterMini``, ``pm.WATER``): two inverted tubes over
the electrodes, "H₂ at the cathode (−)", "O₂ at the anode (+)"; prediction "Which
tube fills faster?" with a countdown; then bubbles rise and the hydrogen
column grows twice as tall as the oxygen one: "2 H₂ : 1 O₂" and
2H₂O → 2H₂ + O₂. Last, a phone on a charger (``PhoneMini``, ``pm.PHONE``,
illustrative 20 % → 100 %): "the charger drives the reactions backward"; then
"chemistry ⇄ electricity" in gold.
"""

from manim_scenes.lesson_flow import *


class Scene14Applications(Scene):
    def construct(self) -> None:
        play_scene(self)


def charger(at) -> VGroup:
    brick = RoundedRectangle(width=1.1, height=0.9, corner_radius=0.12, stroke_color=cfg.MUTED, stroke_width=3,
                             fill_color=cfg.PANEL_2, fill_opacity=1).move_to(at)
    prongs = VGroup(*[Line(brick.get_left() + UP * dy, brick.get_left() + UP * dy + LEFT * 0.3, stroke_color=cfg.STEEL,
                           stroke_width=6) for dy in (0.18, -0.18)])
    bolt = Polygon([0.05, 0.3, 0], [-0.15, -0.02, 0], [0.02, -0.02, 0], [-0.06, -0.3, 0], [0.16, 0.06, 0],
                   [-0.01, 0.06, 0], stroke_width=0, fill_color=cfg.ELECTRON, fill_opacity=1).move_to(brick)
    return VGroup(prongs, brick, bolt)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14")
    W, P = pm.WATER, pm.PHONE
    clock = ValueTracker(0.0)
    clock.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(clock)

    # --- 0. electroplating a key --------------------------------------------------------------------------------------------
    coat = ValueTracker(0.0)
    plating = PlatingMini(coat.get_value, clock.get_value, at=[-0.6, -0.9, 0])
    name = result_label("electroplating", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.0, 0])
    key_t = lines("steel key", "= cathode", color=cfg.REDUCTION, size=cfg.FONT["small"]).next_to(plating.bath, RIGHT, buff=0.4)
    bar_t = lines("copper bar", "= anode", color=cfg.OXIDATION, size=cfg.FONT["small"]).next_to(plating.bath, LEFT, buff=0.4)
    scene.play(FadeIn(plating), FadeIn(key_t), FadeIn(bar_t), FadeIn(name, shift=DOWN * 0.1), run_time=1.4)
    scene.play(coat.animate(rate_func=linear).set_value(0.4), run_time=2.2)
    scene.play(coat.animate(rate_func=linear).set_value(0.55), run_time=0.7)
    scene.play(coat.animate(rate_func=linear).set_value(1.0), run_time=2.8)
    play_in(scene, t, 1, Indicate(plating.layer, color=cfg.COPPER, scale_factor=1.04), run_time=0.8)

    # --- 1. refining copper ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    plating.ions.clear_updaters()
    plating.layer.clear_updaters()
    scene.play(FadeOut(VGroup(plating, key_t, bar_t, name)), run_time=0.5)
    prog = ValueTracker(0.0)
    refine = RefiningMini(prog.get_value, at=[-0.6, -0.9, 0])
    name = result_label("refining copper", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.0, 0])
    imp_t = lines("impure copper", "= anode", color=cfg.OXIDATION, size=cfg.FONT["small"]).next_to(refine.bath, LEFT, buff=0.4)
    pure_t = lines("pure copper", "= cathode", color=cfg.REDUCTION, size=cfg.FONT["small"]).next_to(refine.bath, RIGHT, buff=0.4)
    scene.play(FadeIn(refine), FadeIn(name, shift=DOWN * 0.1), FadeIn(imp_t), FadeIn(pure_t), run_time=0.8)
    scene.play(prog.animate(rate_func=linear).set_value(1.0), run_time=4.6)
    mud = note("impurities → sludge", cfg.MUTED).next_to(refine.bath, DOWN, buff=0.25)
    play_in(scene, t, 2, FadeIn(mud), run_time=0.6)

    # --- 2. splitting water: predict ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    refine.anode.clear_updaters()
    scene.play(FadeOut(VGroup(refine, imp_t, pure_t, name, mud)), run_time=0.5)
    charge = ValueTracker(0.0)
    water = WaterMini(charge.get_value, clock.get_value, at=[-0.6, -1.4, 0])
    name = result_label("splitting water", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.15, 0])
    h_t = lines("H₂ at the", "cathode (−)", color=cfg.HYDROGEN, size=cfg.FONT["small"])
    o_t = lines("O₂ at the", "anode (+)", color=cfg.OXYGEN, size=cfg.FONT["small"])
    h_t.next_to(water.bath, LEFT, buff=0.4)
    o_t.next_to(water.bath, RIGHT, buff=0.4)
    scene.play(FadeIn(water), FadeIn(name, shift=DOWN * 0.1), FadeIn(h_t), FadeIn(o_t), run_time=0.8)
    ask = lines("Which tube", "fills faster?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([5.0, 1.6, 0])
    scene.play(FadeIn(ask, shift=LEFT * 0.1), run_time=0.6)
    countdown(scene, [5.0, 0.2, 0], 3)
    beat(scene, t, 3)

    # --- 3. hydrogen, twice as fast -------------------------------------------------------------------------------------------
    # 9 mol e⁻ is only a drawing extent; the 2 : 1 heights come from the model
    scene.play(FadeOut(ask), charge.animate(rate_func=linear).set_value(9.0), run_time=4.4)
    ratio = txt(f"{W.h2} H₂ : {W.o2} O₂", cfg.FONT["section"], cfg.WHITE).move_to([5.0, 1.4, 0])
    eqn = eq(r"2\mathrm{H_2O} \longrightarrow 2\mathrm{H_2} + \mathrm{O_2}", cfg.FONT["body"], cfg.WHITE)
    eqn.next_to(ratio, DOWN, buff=0.4)
    play_in(scene, t, 4, FadeIn(ratio, shift=UP * 0.1), FadeIn(eqn), run_time=0.7)

    # --- 4. charging a phone ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    water.gases[0].clear_updaters()
    scene.play(FadeOut(VGroup(water, h_t, o_t, name, ratio, eqn)), run_time=0.5)
    level = ValueTracker(P.start)
    phone = PhoneMini(level.get_value, at=[-1.2, -0.3, 0])
    plug = charger([2.6, -0.3, 0])
    cable = CubicBezier(phone.body.get_bottom(), phone.body.get_bottom() + DOWN * 0.9,
                        plug[1].get_bottom() + DOWN * 1.2, plug[1].get_bottom(),
                        stroke_color=cfg.WIRE, stroke_width=6)
    scene.play(FadeIn(phone), FadeIn(plug), Create(cable), run_time=0.8)
    back = lines("the charger drives", "the reactions backward", color=cfg.WHITE, size=cfg.FONT["small"])
    back.move_to([4.6, 1.8, 0])
    scene.play(level.animate(rate_func=linear).set_value(P.end), FadeIn(back), run_time=3.6)
    both = result_label("chemistry ⇄ electricity", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.0, 0])
    scene.play(FadeIn(both, shift=DOWN * 0.1), run_time=0.7)
    illus = note("illustrative charge levels").move_to([4.6, -2.6, 0])
    scene.play(FadeIn(illus), run_time=0.4)
    finish(scene, t, fill=lambda left: [Indicate(both, color=cfg.GOLD, scale_factor=1.04)])
