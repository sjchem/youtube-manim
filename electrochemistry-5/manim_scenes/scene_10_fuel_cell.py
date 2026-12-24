"""Scene 10 — A battery that eats fuel.

A PEM fuel-cell stack in 3D (``fuel_stack``) turning slowly, white hydrogen
and salmon air streaming along its manifolds; chip "a fuel cell: keep feeding
it".

Two chips, "battery: reactants inside" and "fuel cell: fed from outside". The
cutaway (``FuelCellView``): hydrogen channel, anode catalyst, green membrane,
cathode catalyst, air channel; labels "hydrogen", "membrane", "air".

The anode: hydrogen pairs arrive and split at the dark platinum layer; tag
"platinum catalyst"; the half-reaction per molecule from ``bm.FUEL.anode``
scaled by ½: H₂ → 2H⁺ + 2e⁻.

Predict (motion paused): "the membrane lets H⁺ through · the electrons?" with a
"?" on the membrane and a countdown. Answer: a red cross on the membrane for
e⁻; the cell runs; "motor" on the wire; gold electrons go up and round the
wire, green protons cross the membrane; chips "e⁻: outside, through the motor"
and "H⁺: through the membrane".

The cathode: salmon O₂ meets the arriving H⁺ and e⁻; water molecules form and
drain away; tag "water".

The three equations from ``bm.FUEL`` (4 e⁻ each side), then the overall
2H₂ + O₂ → 2H₂O boxed.

"Part four's electrolysis, in reverse": the overall reaction with a reversed
arrow beneath, labelled "electrolysis (part 4)". The 3D stack returns with
more plates; chips "a few hundred cells → a bus" and "exhaust: heat + water".
"""

from manim_scenes.lesson_flow import *


class Scene10FuelCell(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "10", "A battery that eats fuel")
    F = bm.FUEL

    # --- 0. a fuel-cell stack ---------------------------------------------------------------------------------------
    flow = Knob(0.0)
    stack, sn = fuel_stack([0, -0.3, 0], plates=11, zoom=1.35, yaw=0.55, pitch=0.3, flow=flow)
    show(scene, stack, 0.8)
    scene.play(FadeOut(head), flow.to(stack, 1.2), stack.turn(yaw=0.7), run_time=2.2, rate_func=linear)
    feed = chip("a fuel cell: keep feeding it", cfg.GREEN, cfg.FONT["small"]).move_to([0, 3.2, 0])
    play_in(scene, t, 1, FadeIn(feed, shift=DOWN * 0.1), flow.to(stack, 3.4), stack.turn(yaw=0.85), run_time=4.2,
            rate_func=linear)

    # --- 1. reactants inside vs fed from outside; the cutaway ---------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stack, 0.5, FadeOut(feed))
    inside = chip("battery: reactants inside", cfg.MUTED, cfg.FONT["small"]).move_to([-3.6, 3.25, 0])
    outside = chip("fuel cell: fed from outside", cfg.GREEN, cfg.FONT["small"]).move_to([3.4, 3.25, 0])
    scene.play(FadeIn(inside), run_time=0.4)
    scene.play(FadeIn(outside), run_time=0.4)
    tau = ValueTracker(0.0)
    cell = FuelCellView(tau, at=[0, -0.6, 0], pairs=26, spacing=0.5)
    scene.play(FadeIn(cell), run_time=0.8)
    labels = VGroup(txt("hydrogen", cfg.FONT["small"], cfg.HYDROGEN).move_to(cell.point(-2.65, -FC.top - 0.4)),
                    txt("membrane", cfg.FONT["small"], cfg.PROTON_ION).move_to(cell.point(0, -FC.top - 0.4)),
                    txt("air", cfg.FONT["small"], cfg.OXYGEN).move_to(cell.point(2.65, -FC.top - 0.4)))
    for lab in labels:
        scene.play(FadeIn(lab, shift=UP * 0.1), run_time=0.4)
        scene.wait(0.8)
    play_in(scene, t, 2, tau.animate.set_value(0.3), run_time=1.5, rate_func=linear)

    # --- 2. the anode: platinum splits hydrogen --------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(inside), FadeOut(outside), run_time=0.3)
    pt = lines("platinum", "catalyst", color="#C9D3DC", size=cfg.FONT["small"], buff=0.08)
    pt.move_to(cell.point(-2.0, FC.top + 0.55))
    pt_arrow = Arrow(pt.get_right(), cell.point(-(FC.mem + FC.cat) / 2 - 0.05, FC.top - 0.3), buff=0.1, color="#C9D3DC",
                     stroke_width=4)
    scene.play(FadeIn(pt), GrowArrow(pt_arrow), run_time=0.6)
    scene.play(tau.animate.set_value(1.2), run_time=4.0, rate_func=linear)
    half = reaction(scaled(F.anode_l, 0.5), scaled(F.anode_r, 0.5), cfg.FONT["body"], cfg.ANODIC)
    half.move_to([0, -3.3, 0])
    scene.play(FadeOut(labels), run_time=0.3)
    scene.play(FadeIn(half, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 3, tau.animate.set_value(1.65), run_time=2.6, rate_func=linear)

    # --- 3. predict: the electrons? ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    q = txt("?", cfg.FONT["hero"], cfg.GOLD).move_to(cell.point(0, 0.2))
    ask = lines("the membrane lets H⁺ through", "the electrons?", color=cfg.GOLD, size=cfg.FONT["small"])
    ask.move_to([4.5, 3.05, 0])
    scene.play(FadeOut(pt), FadeOut(pt_arrow), FadeIn(q), FadeIn(ask), run_time=0.5)
    left = time_left(scene, t, 4)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [-4.8, 3.0, 0], 3)

    # --- 4. blocked: electrons take the wire, protons the membrane ------------------------------------------------------
    beat(scene, t, 4)
    cross = cross_mark(0.32).move_to(cell.point(0, 0.2))
    scene.play(FadeOut(q), FadeOut(ask), FadeIn(cross, scale=1.3), run_time=0.5)
    motor = chip_of("motor", cfg.GOLD).move_to(cell.load_point() + UP * 0.42)
    scene.play(FadeIn(motor), FadeOut(cross), tau.animate.set_value(2.1), run_time=1.0, rate_func=linear)
    e_c = chip("e⁻: outside, through the motor", cfg.ELECTRON, cfg.FONT["small"]).move_to([-3.6, -3.3, 0])
    p_c = chip("H⁺: through the membrane", cfg.PROTON_ION, cfg.FONT["small"]).move_to([3.6, -3.3, 0])
    scene.play(FadeOut(half), tau.animate.set_value(2.5), run_time=0.8, rate_func=linear)
    scene.play(FadeIn(e_c), tau.animate.set_value(3.4), run_time=2.2, rate_func=linear)
    scene.play(FadeIn(p_c), tau.animate.set_value(4.2), run_time=2.0, rate_func=linear)
    play_in(scene, t, 5, tau.animate.set_value(5.0), run_time=2.2, rate_func=linear)

    # --- 5. the cathode: oxygen + protons + electrons → water ---------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(e_c), FadeOut(p_c), tau.animate.set_value(5.3), run_time=0.5, rate_func=linear)
    water = txt("water", cfg.FONT["small"], cfg.WATER_O).move_to(cell.point(2.4, -FC.top - 0.4))
    o2 = txt("O₂ + H⁺ + e⁻", cfg.FONT["small"], cfg.OXYGEN).move_to(cell.point(2.0, FC.top + 0.5))
    scene.play(FadeIn(o2), tau.animate.set_value(6.2), run_time=2.2, rate_func=linear)
    scene.play(FadeIn(water), tau.animate.set_value(7.0), run_time=2.0, rate_func=linear)
    play_in(scene, t, 6, tau.animate.set_value(7.8), run_time=2.0, rate_func=linear)

    # --- 6. the equations: 4 e⁻ given, 4 e⁻ taken ----------------------------------------------------------------------
    beat(scene, t, 6)
    cell.clear_updaters()
    clear(scene, run_time=0.5)
    an = reaction(F.anode_l, F.anode_r, cfg.FONT["section"], cfg.ANODIC).move_to([0, 2.0, 0])
    ca = reaction(F.cathode_l, F.cathode_r, cfg.FONT["section"], cfg.CATHODIC).move_to([0, 0.5, 0])
    an_t = txt("anode", cfg.FONT["tiny"], cfg.ANODIC).next_to(an, LEFT, buff=0.4)
    ca_t = txt("cathode", cfg.FONT["tiny"], cfg.CATHODIC).next_to(ca, LEFT, buff=0.4)
    scene.play(FadeIn(an), FadeIn(an_t), run_time=0.6)
    scene.wait(1.2)
    scene.play(FadeIn(ca), FadeIn(ca_t), run_time=0.6)
    rings = VGroup(SurroundingRectangle(an.right[1], color=cfg.ELECTRON, buff=0.08),
                   SurroundingRectangle(ca.left[2], color=cfg.ELECTRON, buff=0.08))
    scene.play(Create(rings), run_time=0.6)
    four = txt(f"{rd.integer_words(bm.electrons(F.anode_r))} e⁻ given, all taken", cfg.FONT["small"], cfg.ELECTRON)
    four.move_to([0, -0.7, 0])
    scene.play(FadeIn(four), run_time=0.5)
    scene.wait(1.2)
    whole = boxed(reaction(F.overall_l, F.overall_r, cfg.FONT["section"], cfg.RESULT)).move_to([0, -2.3, 0])
    play_in(scene, t, 7, FadeIn(whole, shift=UP * 0.1), run_time=0.7)

    # --- 7. electrolysis in reverse; a stack drives a bus -----------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    fwd = reaction(F.overall_l, F.overall_r, cfg.FONT["section"], cfg.GREEN).move_to([0, 2.5, 0])
    back = reaction(F.overall_l, F.overall_r, cfg.FONT["section"], cfg.GOLD, arrow=r"\longleftarrow").move_to([0, 1.3, 0])
    fc_t = txt("fuel cell", cfg.FONT["tiny"], cfg.GREEN).next_to(fwd, RIGHT, buff=0.35)
    el_t = txt("electrolysis (part 4)", cfg.FONT["tiny"], cfg.GOLD).next_to(back, RIGHT, buff=0.35)
    scene.play(FadeIn(fwd), FadeIn(fc_t), run_time=0.5)
    scene.play(FadeIn(back), FadeIn(el_t), run_time=0.5)
    scene.wait(1.0)
    flow2 = Knob(0.0)
    stack2, _ = fuel_stack([-3.0, -1.7, 0], plates=17, zoom=0.75, yaw=0.6, pitch=0.3, flow=flow2)
    show(scene, stack2, 0.6)
    bus = chip("a few hundred cells → a bus", cfg.GREEN, cfg.FONT["small"]).move_to([3.3, -1.2, 0])
    exhaust = chip("exhaust: heat + water", cfg.WATER_O, cfg.FONT["small"]).move_to([3.3, -2.4, 0])
    scene.play(FadeIn(bus, shift=LEFT * 0.1), flow2.to(stack2, 0.8), run_time=1.0, rate_func=linear)
    scene.play(FadeIn(exhaust, shift=LEFT * 0.1), flow2.to(stack2, 1.6), run_time=1.0, rate_func=linear)
    finish(scene, t, stage=stack2)
