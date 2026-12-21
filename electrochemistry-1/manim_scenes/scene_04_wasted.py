"""Scene 04 — Where does the energy go?

A lit 3D cell sits beside a teal energy bar that rises to ``|ΔG°| = 212 kJ``
per mole of reaction (``pm.DANIELL.dg``), the maximum useful work under
standard conditions. The atom-scale surface returns (``interface_stage``
"direct", schematic) and replays: the two gold electrons hop from the leaving
zinc to the landing copper ion; a gold brace marks the hop.
An unconnected glass bulb beside it stays dark: "no path through anything useful". The
beaker returns (``reaction_beaker_stage``) running its time-lapse while a
thermometer climbs 25 → 41 °C (``pm.BEAKER``, illustrative) with heat arrows around it and no external electrical work. Three rows: "which way it runs ✓", "how fast
✗", "useful work ✗". Then the big idea: the overall equation splits, the
oxidation half sliding left and the reduction half right, over two 3D beakers
(``cell_stage``) — zinc in its own solution, copper in its own. A wire bridges
the tops and gold electrons run through it, zinc → copper; a faint ghost of
the salt bridge hangs between the beakers.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.opening_devices import device_plate


class Scene04Wasted(Scene):
    def construct(self) -> None:
        play_scene(self)


def verdict(text: str, ok: bool, color: str) -> VGroup:
    mark = txt("✓" if ok else "✗", cfg.FONT["section"], cfg.CATION if ok else cfg.VOLTAGE)
    words = txt(text, cfg.FONT["body"], color)
    return VGroup(words, mark).arrange(RIGHT, buff=0.45)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "Where does the energy go?")
    D = pm.DANIELL
    unit = 0.011                                                  # screen units per kJ

    # --- 0. 212 kJ per mole, free for useful work --------------------------------------------------------------------------------
    example, circuit = cell_stage(at=[-3.85, -0.25, 0], zoom=0.80, yaw=0.14, pitch=0.24, bulb_height=1.54)
    circuit.current.value = 1.0
    show(scene, example, 0.8)
    bar = energy_bar(D.dg, unit, cfg.GIBBS, width=1.1).move_to([3.6, -2.4, 0], aligned_edge=DOWN)
    grow = ValueTracker(0.02)
    live = always_redraw(lambda: energy_bar(D.dg * grow.get_value(), unit, cfg.GIBBS, width=1.1)
                         .move_to([3.6, -2.4, 0], aligned_edge=DOWN))
    scene.add(live)
    scene.play(grow.animate.set_value(1.0), run_time=1.8, rate_func=smooth)
    scene.remove(live)
    scene.add(bar)
    amount = txt(f"≈ {rd.fixed(abs(D.dg))} kJ", cfg.FONT["section"], cfg.GIBBS).next_to(bar, LEFT, buff=0.45)
    amount.align_to(bar, UP)
    per = lines("per mole", "of reaction", color=cfg.MUTED, size=cfg.FONT["small"]).next_to(amount, DOWN, buff=0.3)
    use = lines("maximum useful work", "standard conditions", color=cfg.GIBBS, size=cfg.FONT["small"])
    use.move_to([3.35, 1.45, 0])
    scene.play(FadeIn(amount), FadeIn(per), run_time=0.7)
    play_in(scene, t, 1, FadeIn(use, shift=UP * 0.1), run_time=0.7)

    # --- 1. in the beaker the electrons hop an atom or two -----------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, example, 0.7, FadeOut(amount), FadeOut(per), FadeOut(use), FadeOut(bar))
    istage, it = interface_stage("Zn", "direct", at=[-1.4, 0.35, 0], zoom=1.7, yaw=0.45, pitch=0.2)
    it.u.value = 0.05
    sch = note("schematic · atoms not to scale").move_to([-1.4, -3.36, 0])
    show(scene, istage, 0.7, FadeIn(sch))
    scene.play(it.u.to(istage, 0.75, rate_func=linear), run_time=3.6)
    D_, A_ = pm.Departure(), pm.Arrival()
    a = istage.screen_point(np.asarray(D_.site) + np.array([0.12, 0.0, 0.12]))
    b = istage.screen_point(np.asarray(A_.site) + np.array([-0.05, 0.0, 0.12]))
    span = BraceBetweenPoints(a + RIGHT * 0.45, b + RIGHT * 0.45, direction=RIGHT, color=cfg.ELECTRON)
    scene.play(GrowFromCenter(span), it.u.to(istage, 1.0, rate_func=linear), run_time=1.4)
    dark = device_plate("bulb", [4.5, 1.5, 0], 2.0)
    dark_t = lines("no path through", "anything useful", color=cfg.MUTED, size=cfg.FONT["small"])
    dark_t.next_to(dark, DOWN, buff=0.45)
    scene.play(FadeIn(dark, scale=0.9), run_time=0.6)
    play_in(scene, t, 2, FadeIn(dark_t, shift=UP * 0.1), run_time=0.6)

    # --- 2. so it all ends up as heat --------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, istage, 0.5, FadeOut(Group(span, dark, dark_t, sch)))
    stage, bk = reaction_beaker_stage(at=[-2.2, -0.2, 0], zoom=1.35, yaw=0.35, pitch=0.26)
    therm = Thermometer(bk.temp, at=[1.2, 0.2, 0], height=3.4, low=15, high=50)
    lapse = note("time-lapse · illustrative").move_to([-2.2, -3.38, 0])
    show(scene, stage, 0.6, FadeIn(therm), FadeIn(lapse))
    heat_t = lines("solution warms", "no electrical work", color=cfg.HEAT, size=cfg.FONT["body"]).move_to([4.75, -0.05, 0])
    scene.play(bk.clock.to(stage, 1.0, rate_func=linear), *stage.turn(yaw=0.6), run_time=3.6)
    play_in(scene, t, 3, FadeIn(heat_t, shift=UP * 0.1), run_time=0.6)

    # --- 3. spontaneous: which way, not how fast, not work ----------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.5, FadeOut(therm), FadeOut(lapse), FadeOut(heat_t))
    spont = chip("spontaneous tells us…", cfg.GIBBS, cfg.FONT["body"]).move_to([0, 2.3, 0])
    rows = VGroup(verdict("which way it runs", True, cfg.WHITE),
                  verdict("how fast it runs", False, cfg.WHITE),
                  verdict("whether we capture work", False, cfg.WHITE)).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
    rows.move_to([0, -0.3, 0])
    scene.play(FadeIn(spont, shift=DOWN * 0.1), run_time=0.6)
    for row in rows:
        scene.play(FadeIn(row[0], shift=RIGHT * 0.1), run_time=0.5)
        scene.play(FadeIn(row[1], scale=1.4), run_time=0.4)
        scene.wait(0.5)
    play_in(scene, t, 4, Indicate(rows[2], color=cfg.GOLD, scale_factor=1.06), run_time=0.8)

    # --- 4. the big idea: pull the two halves apart ------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(spont), FadeOut(rows), run_time=0.4)
    whole = half_equation([r"\mathrm{Zn}", "+", r"\mathrm{Cu^{2+}}"], [r"\mathrm{Zn^{2+}}", "+", r"\mathrm{Cu}"], None)
    whole.move_to([0, 2.6, 0])
    scene.play(FadeIn(whole, shift=DOWN * 0.1), run_time=0.6)
    ox = half_equation([r"\mathrm{Zn}"], [r"\mathrm{Zn^{2+}}", "+", r"2e^-"], 4).scale(0.82).move_to([-3.4, 2.75, 0])
    red = half_equation([r"\mathrm{Cu^{2+}}", "+", r"2e^-"], [r"\mathrm{Cu}"], 2).scale(0.82).move_to([3.4, 2.75, 0])
    ox_w = txt("oxidation here", cfg.FONT["small"], cfg.OXIDATION).next_to(ox, DOWN, buff=0.32)
    red_w = txt("reduction here", cfg.FONT["small"], cfg.REDUCTION).next_to(red, DOWN, buff=0.32)
    cstage, ns = cell_stage(at=[0.0, -1.0, 0], zoom=1.22, yaw=0.12, pitch=0.24)
    for body in (*ns.wire, ns.lever, *ns.contacts):
        body.presence = 0.0
    ns.bulb_show.value = 0.0
    ns.bridge_show.value = 0.0
    ns.current.value = 0.0
    show(scene, cstage, 0.8)
    scene.play(ReplacementTransform(VGroup(whole[0], whole[3], whole[4]).copy(), ox),
               ReplacementTransform(VGroup(whole[2], whole[5], whole[6]).copy(), red),
               FadeOut(whole), run_time=1.3)
    scene.play(FadeIn(ox_w), FadeIn(red_w), run_time=0.6)
    play_in(scene, t, 5, Indicate(ox[4], color=cfg.ELECTRON), Indicate(red[2], color=cfg.ELECTRON), run_time=0.9)

    # --- 5. the electrons must travel through a wire -----------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(*stage_fade(cstage, [*ns.wire, ns.lever, *ns.contacts], 1.0), run_time=0.8)
    ns.rate, ns.running = 0.0, False
    scene.play(ns.current.to(cstage, 1.0), run_time=0.8)
    ns.bridge_ions.value = 0.0
    scene.play(ns.bridge_show.to(cstage, 0.3), run_time=0.8)
    harvest = chip("same reaction · a new way to harvest it", cfg.GOLD, cfg.FONT["body"]).move_to([0, 3.25, 0])
    scene.wait(0.6)
    scene.play(FadeOut(ox), FadeOut(red), FadeOut(ox_w), FadeOut(red_w), run_time=0.5)
    scene.play(FadeIn(harvest, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, cstage, drift=0.15)
