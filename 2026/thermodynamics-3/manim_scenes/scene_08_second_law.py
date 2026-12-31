"""Scene 08 — The second law. An isolated box (a thick double wall: "no heat,
no matter in or out") where a gas expands while a purple S meter rises:
"spontaneous: S never falls". Then the system (a small teal-outlined box)
inside its surroundings (a wide blue room): ΔS_total = ΔS_sys + ΔS_surr
(purple + blue), and the law boxed, ΔS_total ≥ 0, with "> 0 real,
spontaneous" and "= 0 ideal, reversible". The prediction: a projected 3D
box of water in a freezer at −10 °C (``FreezeBox``) — "its entropy falls:
does that break the law?" and a countdown. The water locks into a lattice
while orange heat arrows leave into the freezer, and three bars rise from a
baseline (``pm.FUSION`` at −10 °C, approximate: uses the 0 °C values):
ΔS_sys −22.0 (purple, down), ΔS_surr +22.8 (blue, up), ΔS_total +0.8 (green,
up): "still rises". Last: a fridge and a living cell, one line each — "order
here, paid for by more entropy out there".
"""

from manim_scenes.lesson_flow import *

F = pm.FUSION


class Scene08SecondLaw(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "The second law")

    # --- 0. an isolated system: S never falls -------------------------------------------------------------------------
    box = MiniBox("expand", at=[-3.2, -0.2, 0], size=3.6, n=28, seed=4)
    outer = RoundedRectangle(width=4.3, height=4.3, corner_radius=0.3, stroke_color=cfg.MUTED, stroke_width=10,
                             fill_opacity=0).move_to(box.frame)
    iso = lines("isolated", "no heat, no matter in or out", size=cfg.FONT["small"], color=cfg.MUTED)
    iso[0].set_color(cfg.WHITE)
    iso.next_to(outer, DOWN, buff=0.25)
    s_now = Knob(0.6)
    meter = bar_meter(s_now, 3.0, at=[1.0, -0.2, 0], height=3.4, color=cfg.ENTROPY, label="S")
    scene.add(box)
    scene.play(FadeIn(box.frame), Create(outer), FadeIn(iso), FadeIn(meter), run_time=0.8)
    scene.play(box.knob.to(box, 1.0, rate_func=smooth), s_now.to(meter, 2.6, rate_func=smooth), run_time=3.6)
    never = lines("spontaneous change:", "S never falls", size=cfg.FONT["body"]).move_to([4.8, 0.4, 0])
    never[1].set_color(cfg.ENTROPY)
    play_in(scene, t, 1, FadeIn(never, shift=UP * 0.1), run_time=0.7)

    # --- 1. system and surroundings ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    meter[2].clear_updaters()
    box.clear_updaters()
    clear(scene, run_time=0.5)
    room = RoundedRectangle(width=9.0, height=4.4, corner_radius=0.35, stroke_color=cfg.SURR, stroke_width=3,
                            fill_color=cfg.SURR, fill_opacity=0.08).move_to([0, 0.7, 0])
    system = RoundedRectangle(width=2.6, height=1.8, corner_radius=0.2, stroke_color=cfg.BOUNDARY, stroke_width=4,
                              fill_color=cfg.PANEL, fill_opacity=0.9).move_to([0, 0.5, 0])
    sys_name = txt("system", cfg.FONT["body"], cfg.ENTROPY).move_to(system)
    room_name = txt("surroundings", cfg.FONT["body"], cfg.SURR).move_to([0, 2.35, 0])
    trade = VGroup(flow_arrow([1.4, 0.5, 0], [3.0, 0.5, 0], cfg.HEAT), flow_arrow([-1.4, 0.5, 0], [-3.0, 0.5, 0], cfg.HEAT))
    scene.play(FadeIn(room), FadeIn(room_name), run_time=0.6)
    scene.play(FadeIn(system), FadeIn(sys_name), run_time=0.6)
    scene.add(trade)
    scene.play(*[a.arrow.grow_in() for a in trade], run_time=0.7)
    scene.wait(2.2)
    total = eq([r"\Delta S_{\text{total}}", "=", r"\Delta S_{\text{sys}}", "+", r"\Delta S_{\text{surr}}"],
               cfg.FONT["section"], cfg.WHITE)
    paint(total, {2: cfg.ENTROPY, 4: cfg.SURR}).move_to([0, -2.5, 0])
    play_in(scene, t, 2, FadeIn(total, shift=UP * 0.1), run_time=0.8)

    # --- 2. the second law -------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, total, run_time=0.5)
    scene.play(total.animate.move_to([0, 2.4, 0]), run_time=0.7)
    law = eq(r"\Delta S_{\text{total}}\geq 0", cfg.FONT["hero"], cfg.WHITE)
    law_box = boxed(law, cfg.RESULT).move_to([0, 0.5, 0])
    name = txt("the second law", cfg.FONT["body"], cfg.GOLD).next_to(law_box, DOWN, buff=0.35)
    scene.play(FadeIn(law, scale=1.05), Create(law_box.frame), FadeIn(name), run_time=1.0)
    scene.wait(1.6)
    cases = VGroup(VGroup(eq(">0", cfg.FONT["section"], cfg.RESULT), txt("real, spontaneous", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.4),
                   VGroup(eq("=0", cfg.FONT["section"], cfg.WHITE), txt("ideal, reversible", cfg.FONT["body"], cfg.MUTED)).arrange(RIGHT, buff=0.4))
    cases.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, -2.4, 0])
    scene.play(FadeIn(cases[0], shift=UP * 0.1), run_time=0.6)
    scene.wait(1.6)
    play_in(scene, t, 3, FadeIn(cases[1], shift=UP * 0.1), run_time=0.6)

    # --- 3. predict: water freezing in a freezer ------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    freezer = FreezeBox(at=[-3.7, -0.1, 0], size=3.1, zoom=1.15)
    fz_t = txt(f"freezer {fx(pm.celsius(F.freezer))} °C", cfg.FONT["small"], cfg.ICE).move_to([-3.7, -2.75, 0])
    show(scene, freezer, 0.8, FadeIn(fz_t))
    ask = lines("water → ice:", "its entropy falls", "does that break the law?", size=cfg.FONT["body"]).move_to([3.4, 1.4, 0])
    ask[2].set_color(cfg.GOLD)
    scene.play(FadeIn(ask, shift=DOWN * 0.1), *freezer.turn(yaw=-0.2), run_time=0.8)
    countdown(scene, [3.4, -1.2, 0], 3)
    play_in(scene, t, 4, *freezer.turn(yaw=-0.1), run_time=0.4)

    # --- 4. it freezes; heat warms the freezer ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    heat = [Vector(np.array([np.cos(a), 0.0, np.sin(a)]) * 1.9, np.array([np.cos(a), 0.0, np.sin(a)]) * 2.9,
                   cfg.HEAT, width=0.09, tip=0.26) for a in np.linspace(0, TAU, 6, endpoint=False)]
    hidden(*heat)
    freezer.add_overlay(*heat)
    scene.play(FadeOut(ask), *stage_fade(freezer, heat, 1.0), run_time=0.5)
    base, scale = 0.1, 0.085
    bars = [SignedBar(lambda: 0.0, scale, x=x, base=base, width=1.05, color=c) for x, c in
            ((0.6, cfg.ENTROPY), (2.75, cfg.SURR), (4.9, verdict_color))]
    sys_v, surr_v = Knob(0.0), Knob(0.0)
    bars[0].value, bars[1].value = sys_v, surr_v
    bars[2].value = lambda: sys_v() + surr_v()
    axis = Line([-0.3, base, 0], [5.8, base, 0], stroke_color=cfg.MUTED, stroke_width=3)
    names = VGroup(*[eq(s, cfg.FONT["body"], c).move_to([x, -2.95, 0]) for s, c, x in
                     ((r"\Delta S_{\text{sys}}", cfg.ENTROPY, 0.6), (r"\Delta S_{\text{surr}}", cfg.SURR, 2.75),
                      (r"\Delta S_{\text{total}}", cfg.RESULT, 4.9))])
    scene.add(*bars)
    scene.play(FadeIn(axis), FadeIn(names), run_time=0.5)
    scene.play(freezer.frozen.to(freezer, 1.0, rate_func=smooth), sys_v.to(bars[0], F.freeze_system),
               surr_v.to(bars[1], F.freeze_surroundings), *freezer.turn(yaw=0.25), run_time=5.0)
    vals = VGroup(txt(rd.signed(F.freeze_system, 1), cfg.FONT["small"], cfg.ENTROPY).next_to(bars[0].rect, DOWN, buff=0.12),
                  txt(rd.signed(F.freeze_surroundings, 1), cfg.FONT["small"], cfg.SURR).next_to(bars[1].rect, UP, buff=0.12),
                  txt(rd.signed(F.freeze_total, 1), cfg.FONT["body"], cfg.RESULT).next_to(bars[2].rect, UP, buff=0.15))
    unit = note("J K⁻¹ mol⁻¹ · approximate: 0 °C values").move_to([2.75, 3.05, 0])
    scene.play(FadeIn(vals), FadeIn(unit), run_time=0.6)
    rises = VGroup(result_label("total", cfg.RESULT, cfg.FONT["body"]),
                   result_label("still rises", cfg.RESULT, cfg.FONT["body"])).arrange(DOWN, buff=0.32).move_to([4.9, 1.75, 0])
    play_in(scene, t, 5, FadeIn(rises, shift=DOWN * 0.1), *stage_fade(freezer, heat, 0.0), run_time=0.7)

    # --- 5. fridges and living things ----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    for b in bars:
        b.clear_updaters()
    hide(scene, freezer, 0.5, *[FadeOut(m) for m in (axis, names, vals, unit, rises, *bars, fz_t)])
    examples = VGroup(
        VGroup(txt("a fridge", cfg.FONT["section"], cfg.ICE), txt("cold inside, warmer kitchen", cfg.FONT["body"], cfg.WHITE)),
        VGroup(txt("a living cell", cfg.FONT["section"], cfg.GREEN), txt("builds order, gives off heat", cfg.FONT["body"], cfg.WHITE)),
    )
    for ex in examples:
        ex.arrange(DOWN, buff=0.2)
    examples.arrange(RIGHT, buff=1.4).move_to([0, 1.1, 0])
    scene.play(FadeIn(examples[0], shift=UP * 0.1), run_time=0.7)
    scene.wait(2.8)
    scene.play(FadeIn(examples[1], shift=UP * 0.1), run_time=0.7)
    scene.wait(2.8)
    paid = VGroup(txt("order here,", cfg.FONT["section"], cfg.ENTROPY),
                  txt("paid for by more entropy out there", cfg.FONT["section"], cfg.SURR)).arrange(DOWN, buff=0.25)
    paid.move_to([0, -1.9, 0])
    fit_width(paid, 13.0)
    scene.play(FadeIn(paid, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(paid[1], color=cfg.SURR, scale_factor=1.04)])
