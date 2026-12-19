"""Scene 09 — Why heat flows from hot to cold. The 3D coffee mug again, heat
arrows leaving it: "heat q moving at temperature T", then its name,
ΔS = q / T (q orange, T white, ΔS purple), boxed, with "T in kelvin". Then
two dots, "start" and "end", joined by a jagged orange real path ("real:
fast, messy") and a smooth dashed purple gentle path ("imagined: gentle,
reversible"): "only the ends matter → state function". The hero: two
projected 3D reservoirs (``reservoir_stage``) — hot 400 K, cold 300 K — with
orange heat packets sliding along a steel bar, "600 J" (``pm.RESERVOIRS``).
Signed bars rise under each block: hot −600/400 = −1.5 (down), cold
+600/300 = +2.0 (up). "Predict the total" with a countdown; the green total
grows to +0.5. Then the packets reverse, every bar flips, and the total
turns red at −0.5: "forbidden". Last, a fridge in three arrows (heat pulled
from inside, work in, more heat to the kitchen) and the closing line
"energy: how much moves · entropy: which way".
"""

from manim_scenes.lesson_flow import *

R = pm.RESERVOIRS


class Scene09HotCold(Scene):
    def construct(self) -> None:
        play_scene(self)


def frac_label(sign: str, top: float, bottom: float) -> MathTex:
    return eq(rf"{sign}\frac{{{fx(top)}}}{{{fx(bottom)}}}", cfg.FONT["section"], cfg.WHITE)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "Why heat flows hot to cold")

    # --- 0. the coffee: heat moving at a temperature ------------------------------------------------------------------------
    cup, coffee = coffee_stage(at=[-3.4, -0.5, 0], zoom=1.05, yaw=0.25, pitch=0.3)
    coffee.clock.value = 0.4
    spin = drive(cup, coffee.clock, 0.12)
    show(scene, cup, 0.9)
    pic = lines("heat q leaves", "at temperature T", size=cfg.FONT["body"]).move_to([3.0, 2.45, 0])
    pic[0].set_color(cfg.HEAT)
    scene.play(FadeIn(pic, shift=DOWN * 0.1), *cup.turn(yaw=0.45), run_time=0.9)
    scene.wait(2.4)
    law = eq([r"\Delta S", "=", r"\frac{q}{T}"], cfg.FONT["hero"], cfg.WHITE)
    paint(law, {0: cfg.ENTROPY})
    law[2][0].set_color(cfg.HEAT)
    law_box = boxed(law, cfg.ENTROPY).move_to([3.0, -0.45, 0])
    scene.play(FadeIn(law, scale=1.05), Create(law_box.frame), run_time=1.0)
    kelvin = txt("T in kelvin", cfg.FONT["body"], cfg.MUTED).next_to(law_box, DOWN, buff=0.4)
    play_in(scene, t, 1, FadeIn(kelvin, shift=UP * 0.1), *cup.turn(yaw=0.6), run_time=0.7)

    # --- 1. gently = reversibly; a state function -----------------------------------------------------------------------------
    beat(scene, t, 1)
    cup.remove_updater(spin)
    hide(scene, cup, 0.5, FadeOut(pic), FadeOut(kelvin))
    scene.play(law_box.animate.scale(0.62).move_to([4.9, 2.6, 0]), run_time=0.5)
    a, b = np.array([-4.6, -1.6, 0]), np.array([2.2, -1.0, 0])
    ends = VGroup(bead(a, cfg.WHITE, 0.16, glow=0.3), bead(b, cfg.WHITE, 0.16, glow=0.3))
    end_names = VGroup(txt("start", cfg.FONT["small"], cfg.WHITE).next_to(a, DOWN, buff=0.3),
                       txt("end", cfg.FONT["small"], cfg.WHITE).next_to(b, DOWN, buff=0.3))
    s = np.linspace(0, 1, 90)
    jag = [a + (b - a) * u + np.array([0, 2.0 * np.sin(np.pi * u) + 0.35 * np.sin(23 * u) * np.sin(np.pi * u), 0]) for u in s]
    real = VMobject(stroke_color=cfg.HEAT, stroke_width=6).set_points_smoothly(jag)
    gentle = DashedVMobject(VMobject(stroke_color=cfg.ENTROPY, stroke_width=6).set_points_smoothly(
        [a + (b - a) * u + np.array([0, -1.0 * np.sin(np.pi * u), 0]) for u in s]), num_dashes=34)
    real_t = txt("real: fast, messy", cfg.FONT["body"], cfg.HEAT).move_to([-1.2, 1.55, 0])
    gentle_t = txt("imagined: gentle, reversible", cfg.FONT["body"], cfg.ENTROPY).move_to([-1.2, -3.2, 0])
    scene.play(FadeIn(ends), FadeIn(end_names), run_time=0.6)
    scene.play(Create(real), FadeIn(real_t), run_time=1.6)
    scene.wait(1.4)
    scene.play(Create(gentle), FadeIn(gentle_t), run_time=1.6)
    scene.wait(1.6)
    same = VGroup(txt("only the ends matter", cfg.FONT["body"], cfg.WHITE),
                  txt("S is a state function", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.22).move_to([5.0, 0.7, 0])
    play_in(scene, t, 2, FadeIn(same, shift=UP * 0.1), Indicate(ends, color=cfg.GOLD, scale_factor=1.2), run_time=0.8)

    # --- 2. the hero: two reservoirs -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    res, rv = reservoir_stage(at=[-1.1, 1.65, 0], zoom=0.85, yaw=0.18, pitch=0.28)
    hot_t = Tag(txt(f"{fx(R.t_hot)} K", cfg.FONT["body"], cfg.WHITE), [-2.6, 0.0, 1.0])
    cold_t = Tag(txt(f"{fx(R.t_cold)} K", cfg.FONT["body"], cfg.BG), [2.6, 0.0, 1.0])
    q_t = Tag(txt(f"{fx(R.q)} J", cfg.FONT["section"], cfg.HEAT), [0.0, 0.25, 0], offset=UP * 1.0)
    res.add_overlay(hot_t, cold_t, q_t)
    hidden(q_t)
    flow = drive(res, rv.flow, 0.35)
    show(scene, res, 0.9)
    scene.play(rv.packets_on.to(res, 1.0), *stage_fade(res, [q_t], 1.0), *res.turn(yaw=0.3), run_time=1.0)
    play_in(scene, t, 3, *res.turn(yaw=0.36), run_time=1.0)

    # --- 3. hot loses q/T_hot, cold gains q/T_cold -----------------------------------------------------------------------------
    beat(scene, t, 3)
    base, scale = -1.55, 0.5
    hv, cv = Knob(0.0), Knob(0.0)
    xs = (res.screen_point([-2.6, 0, 0])[0], res.screen_point([2.6, 0, 0])[0], 6.1)
    bars = [SignedBar(hv, scale, x=xs[0], base=base, width=1.0, color=cfg.ENTROPY),
            SignedBar(cv, scale, x=xs[1], base=base, width=1.0, color=cfg.ENTROPY),
            SignedBar(lambda: hv() + cv(), scale, x=xs[2], base=base, width=1.0, color=verdict_color)]
    axis = Line([-6.6, base, 0], [6.8, base, 0], stroke_color=cfg.MUTED, stroke_width=3)
    scene.add(*bars[:2])
    scene.play(FadeIn(axis), run_time=0.4)
    scene.play(hv.to(bars[0], R.ds_hot, rate_func=smooth), run_time=1.6)
    hot_l = VGroup(frac_label("-", R.q, R.t_hot).next_to([xs[0] + 0.5, base - 0.55, 0], RIGHT, buff=0.3),
                   txt(rd.signed(R.ds_hot, 1), cfg.FONT["section"], cfg.ENTROPY).next_to(bars[0].top(), DOWN, buff=0.15))
    scene.play(FadeIn(hot_l), run_time=0.6)
    scene.wait(1.6)
    scene.play(cv.to(bars[1], R.ds_cold, rate_func=smooth), run_time=1.6)
    cold_l = VGroup(frac_label("+", R.q, R.t_cold).next_to([xs[1] + 0.5, base + 0.55, 0], RIGHT, buff=0.3),
                    txt(rd.signed(R.ds_cold, 1), cfg.FONT["section"], cfg.ENTROPY).next_to(bars[1].top(), UP, buff=0.15))
    unit = note("ΔS in J K⁻¹").move_to([5.7, 3.3, 0])
    play_in(scene, t, 4, FadeIn(cold_l), FadeIn(unit), run_time=0.6)

    # --- 4. predict the total --------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    total_name = eq(r"\Delta S_{\text{total}}", cfg.FONT["body"], cfg.RESULT).move_to([xs[2], base - 0.55, 0])
    ask = txt("?", 80, cfg.GOLD).move_to([xs[2], base + 1.0, 0])
    scene.play(FadeIn(total_name), FadeIn(ask, scale=1.2), run_time=0.5)
    countdown(scene, [xs[2], 0.95, 0], 3)
    scene.wait(max(0.0, time_left(scene, t, 5) - 0.05))

    # --- 5. +0.5 … and the forbidden reverse ------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.add(bars[2])
    scene.play(FadeOut(ask), run_time=0.3)
    total_v = txt(rd.signed(R.total, 1), cfg.FONT["section"], cfg.RESULT).next_to([xs[2], base + R.total * scale, 0], UP, buff=0.2)
    scene.play(Flash(bars[2].top(), color=cfg.RESULT), FadeIn(total_v, shift=UP * 0.1), run_time=0.7)
    colder = txt("same heat: more entropy where it's colder", cfg.FONT["small"], cfg.WHITE).move_to([2.5, -3.4, 0])
    scene.play(FadeIn(colder, shift=UP * 0.1), run_time=0.6)
    scene.wait(2.2)
    back = txt("run it backwards", cfg.FONT["body"], cfg.GOLD).move_to([4.9, 1.6, 0])
    scene.play(FadeOut(colder), FadeOut(hot_l), FadeOut(cold_l), FadeOut(total_v), FadeIn(back), run_time=0.6)
    scene.play(rv.direction.to(res, -1.0, rate_func=lambda u: 1.0 if u > 0.5 else 0.0),
               hv.to(bars[0], -R.ds_hot, rate_func=smooth), cv.to(bars[1], -R.ds_cold, rate_func=smooth),
               *res.turn(yaw=0.28), run_time=2.2)
    bad_v = txt(rd.signed(R.reversed_total, 1), cfg.FONT["section"], cfg.WARNING).next_to(
        [xs[2], base + R.reversed_total * scale, 0], DOWN, buff=0.2)
    total_name.generate_target().next_to(axis, UP, buff=0.2).set_x(xs[2])
    scene.play(FadeIn(bad_v, shift=DOWN * 0.1), MoveToTarget(total_name), run_time=0.6)
    forbid = VGroup(cross_mark(0.3), txt("forbidden", cfg.FONT["section"], cfg.WARNING)).arrange(RIGHT, buff=0.25)
    forbid.move_to([0.3, -3.1, 0])
    play_in(scene, t, 6, FadeIn(forbid, scale=1.05), run_time=0.7)

    # --- 6. a fridge pays with work; the moral -------------------------------------------------------------------------------
    beat(scene, t, 6)
    for bar in bars:
        bar.clear_updaters()
    res.remove_updater(flow)
    hide(scene, res, 0.5, *[FadeOut(m) for m in (axis, *bars, bad_v, total_name, back, forbid, unit)])
    inside = RoundedRectangle(width=2.8, height=2.6, corner_radius=0.2, stroke_color=cfg.ICE, stroke_width=4,
                              fill_color=cfg.ICE, fill_opacity=0.14).move_to([-4.6, 0.9, 0])
    kitchen = RoundedRectangle(width=2.8, height=2.6, corner_radius=0.2, stroke_color=cfg.HOT, stroke_width=4,
                               fill_color=cfg.HOT, fill_opacity=0.12).move_to([4.6, 0.9, 0])
    in_t = lines("cold", "inside", color=cfg.ICE, size=cfg.FONT["body"]).move_to(inside)
    kit_t = lines("warm", "kitchen", color=cfg.HOT, size=cfg.FONT["body"]).move_to(kitchen)
    pump = Circle(radius=0.62, stroke_color=cfg.WHITE, stroke_width=4, fill_color=cfg.PANEL, fill_opacity=1).move_to([0, 0.9, 0])
    pulled = flow_arrow([-3.1, 0.9, 0], [-0.75, 0.9, 0], cfg.HEAT)
    work = flow_arrow([0, -1.3, 0], [0, 0.18, 0], cfg.WORK)
    dumped = flow_arrow([0.75, 0.9, 0], [3.1, 0.9, 0], cfg.HEAT)
    dumped.arrow.thickness, dumped.arrow.tip_len = 0.26, 0.55
    pulled_t = txt("heat", cfg.FONT["small"], cfg.HEAT).next_to(pulled, UP, buff=0.25)
    work_t = txt("work in", cfg.FONT["small"], cfg.WORK).next_to(work, RIGHT, buff=0.25)
    dumped_t = txt("more heat", cfg.FONT["small"], cfg.HEAT).next_to(dumped, UP, buff=0.3)
    title = txt("a fridge", cfg.FONT["section"], cfg.ICE).move_to([0, 3.0, 0])
    scene.play(FadeIn(inside), FadeIn(in_t), FadeIn(kitchen), FadeIn(kit_t), FadeIn(title), FadeIn(pump), run_time=0.6)
    scene.add(pulled)
    scene.play(pulled.arrow.grow_in(), FadeIn(pulled_t), run_time=0.7)
    scene.add(work)
    scene.play(work.arrow.grow_in(), FadeIn(work_t), run_time=0.7)
    scene.add(dumped)
    scene.play(dumped.arrow.grow_in(), FadeIn(dumped_t), run_time=0.8)
    scene.wait(2.6)
    moral = VGroup(VGroup(txt("energy:", cfg.FONT["section"], cfg.GOLD), txt("how much moves", cfg.FONT["section"], cfg.WHITE)).arrange(RIGHT, buff=0.3),
                   VGroup(txt("entropy:", cfg.FONT["section"], cfg.ENTROPY), txt("which way", cfg.FONT["section"], cfg.WHITE)).arrange(RIGHT, buff=0.3))
    moral.arrange(DOWN, buff=0.3).move_to([0, -2.75, 0])
    scene.play(FadeIn(moral[0], shift=UP * 0.1), run_time=0.7)
    scene.wait(1.2)
    scene.play(FadeIn(moral[1], shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [Indicate(moral[1], color=cfg.ENTROPY, scale_factor=1.05)])
