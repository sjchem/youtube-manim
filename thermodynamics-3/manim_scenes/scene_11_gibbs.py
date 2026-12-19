"""Scene 11 — Gibbs energy: two tendencies in one number. Two arrows on a
rope: "release heat → surroundings gain entropy" (blue) and "system's own
entropy rises" (purple), both pulling one way ("they agree"); then one swings
round ("sometimes they fight"). The real case: a projected 3D ice cube in a
room at +10 °C (``ice_stage``, ``pm.GIBBS_BARS``). Bars rise from a
baseline: ΔS_sys +22.0 (purple, up), then ΔS_surr = −ΔH/T, −21.2 (blue,
down), then the total +0.8 (green, tiny). "× (−T)": the green total flips
and stretches into a teal ΔG bar, −220 J mol⁻¹ (down), as the entropy bars
retire and the units switch to energy. The name arrives:
ΔG = ΔH − TΔS = −TΔS_total. Then the criteria, one row at a time: ΔG < 0
favourable (green), ΔG > 0 reverse favoured (red), ΔG = 0 equilibrium
(gold). Last: ΔH and ΔS are underlined "system only", and a name card for
Josiah Willard Gibbs.
"""

from manim_scenes.lesson_flow import *

G, F = pm.GIBBS_BARS, pm.FUSION


class Scene11Gibbs(Scene):
    def construct(self) -> None:
        play_scene(self)


def rope_arrow(at, color: str, angle: float) -> VecArrow:
    """A pulling arrow anchored at ``at`` whose direction is a live angle."""
    return VecArrow(lambda: np.asarray(at, dtype=float),
                    lambda: np.asarray(at, dtype=float) + 2.7 * np.array([np.cos(angle()), np.sin(angle()), 0.0]),
                    color, width=0.16, tip_len=0.42)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "Gibbs energy")

    # --- 0. two tendencies --------------------------------------------------------------------------------------------------
    knot = np.array([0.0, 0.3, 0])
    rope = Line([-5.5, 0.3, 0], [5.5, 0.3, 0], stroke_color=cfg.MUTED, stroke_width=5)
    knot_dot = bead(knot, cfg.WHITE, 0.18, glow=0.4)
    a1, a2 = Knob(0.0), Knob(0.0)
    heat_arrow = rope_arrow(knot + UP * 0.55, cfg.SURR, a1)
    own_arrow = rope_arrow(knot + DOWN * 0.55, cfg.ENTROPY, a2)
    heat_t = lines("releasing heat", "surroundings gain entropy", size=cfg.FONT["body"]).move_to([3.0, 2.3, 0])
    heat_t[0].set_color(cfg.HEAT)
    heat_t[1].set_color(cfg.SURR)
    own_t = txt("the system's own entropy rises", cfg.FONT["body"], cfg.ENTROPY).move_to([3.0, -1.1, 0])
    scene.play(Create(rope), FadeIn(knot_dot), run_time=0.6)
    scene.add(heat_arrow)
    scene.play(heat_arrow.grow_in(), FadeIn(heat_t, shift=LEFT * 0.1), run_time=0.9)
    scene.wait(2.6)
    scene.add(own_arrow)
    scene.play(own_arrow.grow_in(), FadeIn(own_t, shift=LEFT * 0.1), run_time=0.9)
    agree = txt("they agree", cfg.FONT["section"], cfg.RESULT).move_to([-3.4, -2.4, 0])
    play_in(scene, t, 1, FadeIn(agree, shift=UP * 0.1), run_time=0.7)

    # --- 1. sometimes they fight: melting ice in a warm room ------------------------------------------------------------------------
    beat(scene, t, 1)
    fight = txt("sometimes they fight", cfg.FONT["section"], cfg.WARNING).move_to(agree)
    scene.play(a1.to(heat_arrow, np.pi, rate_func=smooth), fade_through(agree, fight), run_time=1.4)
    scene.wait(1.6)
    for arrow in (heat_arrow, own_arrow):
        arrow.clear_updaters()
    clear(scene, run_time=0.5)
    ice, ns = ice_stage(at=[-4.5, 1.35, 0], zoom=1.25)
    ns.melt.value = 0.15
    melting = drive(ice, ns.melt, 0.012)
    room = txt(f"room at +{fx(pm.celsius(G.t))} °C", cfg.FONT["small"], cfg.HOT).move_to([-4.5, 3.2, 0])
    show(scene, ice, 0.7, FadeIn(room))
    base, s_scale, g_scale = 0.3, 0.08, 0.0085
    xs = (0.3, 2.6, 4.9)
    sys_v, surr_v = Knob(0.0), Knob(0.0)
    bars = [SignedBar(sys_v, s_scale, x=xs[0], base=base, width=1.1, color=cfg.ENTROPY),
            SignedBar(surr_v, s_scale, x=xs[1], base=base, width=1.1, color=cfg.SURR)]
    axis = Line([-0.8, base, 0], [6.3, base, 0], stroke_color=cfg.MUTED, stroke_width=3)
    names = VGroup(eq(r"\Delta S_{\text{sys}}", cfg.FONT["body"], cfg.ENTROPY).move_to([xs[0], 3.1, 0]),
                   eq(r"\Delta S_{\text{surr}}", cfg.FONT["body"], cfg.SURR).move_to([xs[1], 3.1, 0]))
    scene.add(*bars)
    scene.play(FadeIn(axis), FadeIn(names[0]), sys_v.to(bars[0], G.ds_sys, rate_func=smooth), run_time=1.4)
    v_sys = txt(rd.signed(G.ds_sys, 1), cfg.FONT["small"], cfg.ENTROPY).next_to(bars[0].top(), UP, buff=0.12)
    scene.play(FadeIn(v_sys), run_time=0.4)
    surr_law = eq([r"\Delta S_{\text{surr}}", "=", r"-\frac{\Delta H}{T}"], cfg.FONT["section"], cfg.WHITE)
    paint(surr_law, {0: cfg.SURR})
    surr_law.move_to([-4.4, -2.3, 0])
    scene.play(FadeIn(surr_law, shift=UP * 0.1), FadeIn(names[1]), surr_v.to(bars[1], G.ds_surr, rate_func=smooth),
               run_time=1.4)
    v_surr = txt(rd.signed(G.ds_surr, 1), cfg.FONT["small"], cfg.SURR).next_to(bars[1].top(), DOWN, buff=0.12)
    unit = note("ΔS in J K⁻¹ mol⁻¹").move_to([2.6, -2.85, 0])
    play_in(scene, t, 2, FadeIn(v_surr), FadeIn(unit), run_time=0.5)

    # --- 2. the total, then multiply by −T ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    total_law = eq([r"\Delta S_{\text{total}}", "=", r"\Delta S_{\text{sys}}", r"-\frac{\Delta H}{T}"], cfg.FONT["body"], cfg.WHITE)
    paint(total_law, {0: cfg.RESULT, 2: cfg.ENTROPY, 3: cfg.SURR}).move_to([-4.1, -2.3, 0])
    scene.play(fade_through(surr_law, total_law), run_time=0.8)
    h = Knob(G.ds_total * s_scale)               # screen height of the right-hand bar
    col = Knob(0.0)                               # 0 = green total, 1 = teal ΔG
    right = SignedBar(h, 1.0, x=xs[2], base=base, width=1.1,
                      color=lambda v: mu.mix(cfg.RESULT, cfg.GIBBS, float(np.clip(col(), 0, 1))))
    total_name = eq(r"\Delta S_{\text{total}}", cfg.FONT["body"], cfg.RESULT).move_to([xs[2], 3.1, 0])
    v_total = txt(rd.signed(G.ds_total, 1), cfg.FONT["small"], cfg.RESULT).next_to(right.top(), UP, buff=0.12)
    scene.add(right)
    scene.play(FadeIn(total_name), FadeIn(v_total), Flash(right.top(), color=cfg.RESULT), run_time=0.8)
    scene.wait(1.4)
    times = eq(r"\times\,(-T)", cfg.FONT["section"], cfg.GIBBS).move_to([xs[2], 1.9, 0])
    play_in(scene, t, 3, FadeIn(times, scale=1.1), run_time=0.7)

    # --- 3. the bar flips and stretches: ΔG ----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    g_name = eq(r"\Delta G", cfg.FONT["section"], cfg.GIBBS).move_to(total_name)
    for bar in bars:
        bar.clear_updaters()
    ice.remove_updater(melting)
    hide(scene, ice, 0.6, *[FadeOut(m) for m in (*bars, names, v_sys, v_surr, unit, room, total_law)])
    energy_axis = Line([3.5, base, 0], [6.25, base, 0], stroke_color=cfg.MUTED, stroke_width=3)
    scene.play(FadeOut(v_total), FadeOut(times), Transform(axis, energy_axis), run_time=0.4)
    scene.play(h.to(right, G.dg * g_scale, rate_func=smooth), col.to(right, 1.0), fade_through(total_name, g_name),
               run_time=2.2)
    v_g = txt(f"{rd.signed(G.dg)} J mol⁻¹", cfg.FONT["small"], cfg.GIBBS).next_to(right.top(), DOWN, buff=0.12)
    scene.play(FadeIn(v_g), run_time=0.4)
    gibbs = eq([r"\Delta G", "=", r"\Delta H", "-", r"T\Delta S"], cfg.FONT["section"], cfg.WHITE)
    paint(gibbs, {0: cfg.GIBBS, 2: cfg.ENTHALPY, 4: cfg.ENTROPY})
    same = eq(["=", r"-T\,\Delta S_{\text{total}}"], cfg.FONT["section"], cfg.WHITE)
    paint(same, {1: cfg.RESULT})
    g_block = VGroup(gibbs, same).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    same.align_to(gibbs[1], LEFT)
    g_box = boxed(g_block, cfg.GIBBS).move_to([-2.6, 0.3, 0])
    fixed = note("at fixed temperature and pressure").next_to(g_box, DOWN, buff=0.4)
    play_in(scene, t, 4, FadeIn(g_block, shift=UP * 0.1), Create(g_box.frame), FadeIn(fixed), run_time=0.9)

    # --- 4. the criteria ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    right.clear_updaters()
    scene.play(*[FadeOut(m) for m in (right, axis, g_name, v_g, fixed)], run_time=0.5)
    scene.play(g_box.animate.move_to([0, 2.3, 0]), run_time=0.6)
    rows = VGroup(
        VGroup(eq(r"\Delta G<0", cfg.FONT["section"], cfg.RESULT), txt("the forward change is favourable", cfg.FONT["body"], cfg.WHITE)),
        VGroup(eq(r"\Delta G>0", cfg.FONT["section"], cfg.WARNING), txt("the reverse is favourable", cfg.FONT["body"], cfg.WHITE)),
        VGroup(eq(r"\Delta G=0", cfg.FONT["section"], cfg.GOLD), txt("equilibrium", cfg.FONT["body"], cfg.WHITE)),
    )
    for row in rows:
        row.arrange(RIGHT, buff=0.5)
    rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, -1.25, 0])
    for row in rows:
        scene.play(FadeIn(row, shift=UP * 0.1), run_time=0.6)
        scene.wait(2.1)
    play_in(scene, t, 5, Indicate(rows[0], color=cfg.RESULT, scale_factor=1.04), run_time=0.8)

    # --- 5. system facts only; Gibbs ----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(rows), g_box.animate.move_to([0, 1.4, 0]), run_time=0.6)
    marks = VGroup(*[Underline(gibbs[i], color=cfg.GOLD, stroke_width=5, buff=0.08) for i in (2, 4)])
    sys_only = txt("facts about the system only", cfg.FONT["body"], cfg.GOLD).next_to(g_box, DOWN, buff=0.45)
    scene.play(Create(marks), FadeIn(sys_only, shift=UP * 0.1), run_time=0.9)
    scene.wait(1.6)
    card = VGroup(txt("Josiah Willard Gibbs", cfg.FONT["section"], cfg.GIBBS),
                  txt("one number for the direction of change", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.25)
    card.move_to([0, -2.4, 0])
    scene.play(FadeIn(card, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(card[0], color=cfg.GIBBS, scale_factor=1.04)])
