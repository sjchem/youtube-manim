"""Scene 03 — Inside the boundary.

A zinc strip stands in a glass beaker of zinc-ion solution (3D, faint ions drifting):
"nothing seems to happen". A magnifier circles its surface and the picture
becomes the 3D interface (``interface_stage`` mode "exchange", schematic): the
zinc crystal ("zinc metal", "a sea of mobile electrons") meets water ("Zn²⁺ in
water"). Clock ``u``: a surface atom shrinks to Zn²⁺, six waters gather round it
(oxygen inward), its two gold electrons slip back into the metal — chip
"oxidation: Zn → Zn²⁺ + 2e⁻" (coral). Clock ``v``: a hydrated Zn²⁺ drifts in,
sheds its water, takes two electrons and joins the crystal — "reduction:
Zn²⁺ + 2e⁻ → Zn" (cyan). Prediction "dissolve forever?" with a countdown. The
``ExchangePlot`` traces the model (``pm.EXCHANGE``): atoms leaving (coral) start
fast and slow down while ions returning (cyan) speed up, beside a row of − marks
building on the metal; the curves meet. Last: "net current → 0", the equation
Zn ⇌ Zn²⁺ + 2e⁻ with two opposite arrows that keep pulsing, the charge split
"metal −  ·  solution +", and the boxed name "dynamic equilibrium".
"""

from manim_scenes.lesson_flow import *


class Scene03Boundary(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Inside the boundary")
    X = pm.EXCHANGE

    # --- 0. a zinc strip in zinc-ion solution: nothing seems to happen ---------------------------------------------------
    sample, vessel, top = electrode_vessel([-1.5, -0.85, 0], radius=1.75, height=2.8)
    rng = np.random.default_rng(cfg.SEED + 3)
    homes = vessel.inside(disc_samples(16, rng))
    homes = homes[np.abs(homes[:, 0]) > 0.47]
    sample.add_body(Dots(lambda: jiggle(homes, sample.clock, 0.05, 2), cfg.ZINC_ION, radius=.073))
    zn_t = txt("zinc", cfg.FONT["small"], cfg.ZINC).next_to(sample.screen_point(top), UP, buff=0.3)
    sol_t = ion_tex("Zn", "2+", cfg.ZINC_ION, cfg.FONT["small"]).move_to([1.45, -1.2, 0])
    show(scene, sample, 1.0)
    scene.play(FadeIn(zn_t), FadeIn(sol_t), run_time=0.8)
    calm = note("from outside: nothing happens", cfg.MUTED, cfg.FONT["small"]).move_to([4.4, 1.4, 0])
    scene.play(FadeIn(calm), run_time=2.0)
    lens = VGroup(Circle(radius=0.7, stroke_color=cfg.GOLD, stroke_width=6),
                  Circle(radius=0.7, stroke_color=cfg.GOLD, stroke_width=18, stroke_opacity=0.18))
    lens.move_to([-1.5, -1.28, 0])
    play_in(scene, t, 1, Create(lens), run_time=1.2)

    # --- 1. zoom in: crystal and electron sea | hydrated ions -------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, sample, 0.8, FadeOut(VGroup(zn_t, sol_t, calm)), lens.animate.scale(6).set_opacity(0))
    stage, ns = interface_stage("Zn", "exchange", at=[-3.3, 0.1, 0], zoom=1.6, yaw=0.45, pitch=0.2)
    metal_t = ns.label(txt("zinc metal", cfg.FONT["small"], cfg.ZINC), [-0.9, 1.55, 0], UP * 0.6)
    water_t = ns.label(txt("water", cfg.FONT["small"], cfg.WATER_O), [1.7, 1.55, 0], UP * 0.6)
    sch = note("schematic · atoms not to scale").move_to([4.65, -3.4, 0])
    show(scene, stage, 0.9, FadeIn(sch))
    scene.remove(lens)
    scene.play(stage.fade(metal_t, 1.0), stage.fade(water_t, 1.0), run_time=0.5)
    sea = VGroup(txt("atoms in a crystal,", cfg.FONT["small"], cfg.ZINC),
                 txt("a sea of mobile electrons", cfg.FONT["small"], cfg.ELECTRON)).arrange(DOWN, buff=0.15)
    sea.move_to([4.65, 2.2, 0])
    scene.play(FadeIn(sea, shift=LEFT * 0.1), *stage.turn(yaw=0.6), run_time=1.6)
    scene.wait(2.2)
    wrapped = VGroup(ion_tex("Zn", "2+", cfg.ZINC_ION, cfg.FONT["body"]),
                     txt("each wrapped in water", cfg.FONT["small"], cfg.WATER_O)).arrange(DOWN, buff=0.15)
    wrapped.move_to([4.65, 0.5, 0])
    play_in(scene, t, 2, FadeIn(wrapped, shift=LEFT * 0.1), run_time=0.7)

    # --- 2. an atom leaves: oxidation ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(sea), FadeOut(wrapped), run_time=0.4)
    ox = VGroup(txt("oxidation", cfg.FONT["body"], cfg.OXIDATION),
                chem(r"Zn -> Zn^{2+} + 2e^-", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.25)
    ox[1][0][-3:].set_color(cfg.ELECTRON)
    ox.move_to([4.65, 1.8, 0])
    ion_t = ns.label(ion_tex("Zn", "2+", cfg.ZINC_ION, cfg.FONT["small"]), ns.ion.where, UP * 0.7 + RIGHT * 0.4)
    scene.play(ns.u.to(stage, 0.5, rate_func=linear), run_time=2.6)
    scene.play(ns.u.to(stage, 1.0, rate_func=linear), stage.fade(ion_t, 1.0), run_time=2.6)
    stay = note("its 2 e⁻ stay in the metal", cfg.ELECTRON, cfg.FONT["small"]).move_to([-3.65, -3.46, 0])
    scene.play(FadeIn(stay), run_time=0.5)
    play_in(scene, t, 3, FadeIn(ox, shift=DOWN * 0.1), run_time=0.7)

    # --- 3. an ion returns: reduction --------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(stage.fade(ion_t, 0.0), FadeOut(stay), run_time=0.4)
    back_t = ns.label(ion_tex("Zn", "2+", cfg.ZINC_ION, cfg.FONT["small"]), ns.cu_ion.where, DOWN * 0.7 + RIGHT * 0.5)
    scene.play(stage.fade(back_t, 1.0), run_time=0.4)
    scene.play(ns.v.to(stage, 0.55, rate_func=linear), run_time=2.8)
    scene.play(ns.v.to(stage, 1.0, rate_func=linear), stage.fade(back_t, 0.0), run_time=2.4)
    red = VGroup(txt("reduction", cfg.FONT["body"], cfg.REDUCTION),
                 chem(r"Zn^{2+} + 2e^- -> Zn", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.25)
    red.move_to([4.65, -0.6, 0])
    play_in(scene, t, 4, FadeIn(red, shift=DOWN * 0.1), run_time=0.7)

    # --- 4. predict: dissolve forever? ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.6, FadeOut(VGroup(ox, red, sch)))
    ask = lines("Will the zinc keep", "dissolving forever?", color=cfg.GOLD, size=cfg.FONT["section"]).move_to([-1.6, 0.6, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.6)
    countdown(scene, [4.4, 0.6, 0], 3)

    # --- 5. the metal charges up: leaving slows, returning speeds up -------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(ask), run_time=0.4)
    clock2 = ValueTracker(0.0)
    plot = ExchangePlot(clock2.get_value, at=[-1.9, -0.4, 0], x_length=6.8, y_length=4.0)
    out_k = txt("atoms leave", cfg.FONT["small"], cfg.OXIDATION)
    in_k = txt("ions return", cfg.FONT["small"], cfg.REDUCTION)
    keys = VGroup(out_k, in_k).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.6, 2.0, 0])
    metal = RoundedRectangle(width=3.0, height=0.8, corner_radius=0.12, stroke_color=cfg.ZINC, stroke_width=3,
                             fill_color=cfg.PANEL_2, fill_opacity=0.9).move_to([4.6, -0.6, 0])
    metal_name = txt("the metal", cfg.FONT["small"], cfg.ZINC).next_to(metal, UP, buff=0.2)
    marks = VGroup(*[charge_mark("-", 34).move_to(metal.get_left() + RIGHT * (0.45 + 0.52 * i)) for i in range(5)])

    def charge(m):
        f = 1 - math.exp(-clock2.get_value() / X.tau)
        for i, mark in enumerate(m):
            mark.set_opacity(float(np.clip(f * 5 - i, 0, 1)))

    marks.add_updater(charge)
    charge(marks)
    scene.play(FadeIn(plot), FadeIn(keys), FadeIn(metal), FadeIn(metal_name), FadeIn(marks), run_time=0.8)
    scene.play(clock2.animate.set_value(X.duration), run_time=6.5, rate_func=linear)
    meet = note("same rate", cfg.WHITE, cfg.FONT["small"]).next_to(plot.axes.c2p(X.duration * 0.82, X.equilibrium), UP,
                                                                    buff=0.3)
    play_in(scene, t, 6, FadeIn(meet), run_time=0.6)

    # --- 6. net current zero, exchange never stops: dynamic equilibrium -----------------------------------------------------------
    beat(scene, t, 6)
    plot.out.clear_updaters()
    marks.clear_updaters()
    net = eq(r"\text{net current} \to 0", cfg.FONT["body"], cfg.WHITE).move_to([4.9, -1.9, 0])
    scene.play(FadeIn(net), run_time=0.6)
    scene.wait(1.6)
    scene.play(FadeOut(VGroup(plot, keys, metal, metal_name, marks, meet, net)), run_time=0.6)
    eqn = chem(r"Zn <=> Zn^{2+} + 2e^-", cfg.FONT["section"], cfg.WHITE).move_to([0, 1.6, 0])
    fwd = Arrow([-2.2, 0.4, 0], [2.2, 0.4, 0], buff=0, color=cfg.OXIDATION, stroke_width=8,
                max_tip_length_to_length_ratio=0.08)
    bwd = Arrow([2.2, -0.15, 0], [-2.2, -0.15, 0], buff=0, color=cfg.REDUCTION, stroke_width=8,
                max_tip_length_to_length_ratio=0.08)
    scene.play(Write(eqn), GrowArrow(fwd), GrowArrow(bwd), run_time=1.2)
    split = VGroup(txt("metal −", cfg.FONT["body"], cfg.MINUS), txt("solution +", cfg.FONT["body"], cfg.PLUS))
    split.arrange(RIGHT, buff=1.6).move_to([0, -1.2, 0])
    scene.play(FadeIn(split), run_time=0.6)
    name = result_label("dynamic equilibrium", cfg.RESULT, cfg.FONT["section"]).move_to([0, -2.7, 0])
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(fwd, color=cfg.OXIDATION, scale_factor=1.05, rate_func=there_and_back),
                                        Indicate(bwd, color=cfg.REDUCTION, scale_factor=1.05, rate_func=there_and_back)])
