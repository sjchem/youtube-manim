"""Sequence 07 — the heavy messengers. Gold "electromagnetism" and amber
"weak" chips slide together and become one "electroweak force" chip. Its four
carriers (γ, W⁺, W⁻, Z) sit on a ring that turns as they mix, while "same
laws ✓" stays put: the symmetry. The symmetry's demand: a "mass 0" tag under
every carrier. Nature's answer is a computed bar chart: photon 0, W ≈ 80.4,
Z ≈ 91.2 GeV, above a dashed line for an iron atom (≈ 52 GeV). Range: on the
left a photon streaks off "across the universe"; on the right a big schematic
proton with a tiny amber weak-force reach ("≈ 1/1000 of a proton"). Masses
typed in by hand: "m_W = 80.4" is written in red, the symmetry ring cracks, and a
probability meter overflows its 100 % line ("impossible"). The question
closes over the returning violet field sheet: "what if mass comes from something
that fills the universe?"
"""

from manim_scenes.common import *
from manim_scenes.higgs import *
from utils.higgs_data import iron_atom_gev


class Scene07HeavyMessengers(Scene):
    def construct(self) -> None:
        play_scene(self)


def gev(kind: str) -> float:
    return pm.MASS_MEV[kind] / 1000


def play_scene(scene: Scene) -> None:
    t = start(scene, "07")

    # --- 0. Two faces of one force -------------------------------------------------------------------------------------
    em = chip("electromagnetism", cfg.LIGHT, cfg.FONT["body"]).move_to(LEFT * 3.6 + UP * 0.6)
    weak = chip("weak force", cfg.WEAK, cfg.FONT["body"]).move_to(RIGHT * 3.6 + UP * 0.6)
    scene.play(FadeIn(em, shift=RIGHT * 0.2), FadeIn(weak, shift=LEFT * 0.2), run_time=1.0)
    cue(scene, t, 4.6)
    merged = chip("electroweak force", cfg.GOLD, cfg.FONT["section"]).move_to(UP * 0.6)
    pair = VGroup(em, weak)
    scene.play(em.animate.next_to(UP * 0.6, LEFT, buff=0.12), weak.animate.next_to(UP * 0.6, RIGHT, buff=0.12), run_time=1.0)
    play_in(scene, t, 1, fade_through(pair, merged), run_time=1.0)
    scene.remove(pair)

    # --- 1. A symmetry: mix the carriers, the laws stay the same -------------------------------------------------------
    beat(scene, t, 1)
    scene.play(merged.animate.scale(0.8).move_to(UP * 3.4), run_time=0.7)
    spin = Knob(0.0)
    kinds = ("gamma", "Wp", "Wm", "Z")
    centre = LEFT * 1.6 + UP * 0.1
    ring = Circle(radius=1.75, stroke_color=cfg.GOLD, stroke_width=3, stroke_opacity=0.55).move_to(centre)
    carriers = VGroup(*[token(k, 0.5) for k in kinds])

    def seat(i: int) -> Callable:
        return lambda m: m.move_to(centre + 1.75 * np.array([np.cos(spin.value + PI / 2 + i * PI / 2),
                                                               np.sin(spin.value + PI / 2 + i * PI / 2), 0]))

    for i, c in enumerate(carriers):
        c.add_updater(seat(i))
    holder = VGroup()
    scene.add(holder)
    scene.play(Create(ring), FadeIn(carriers), run_time=1.0)
    same = VGroup(txt("same laws", cfg.FONT["body"], cfg.WHITE), check_mark(0.3)).arrange(RIGHT, buff=0.3)
    same.move_to(RIGHT * 4.0 + DOWN * 0.3)
    scene.play(spin.to(holder, PI / 2, rate_func=smooth), FadeIn(same), run_time=2.2)
    play_in(scene, t, 2, spin.to(holder, PI, rate_func=smooth), run_time=2.4)

    # --- 2. ...which demands massless carriers -------------------------------------------------------------------------
    beat(scene, t, 2)
    for c in carriers:
        c.clear_updaters()
    zeros = VGroup(*[txt("mass 0", cfg.FONT["tiny"], cfg.LEPTON).move_to(c.get_center() + DOWN * (c.bead_radius + 0.32))
                     for c in carriers])
    demand = txt("all massless?", cfg.FONT["section"], cfg.LEPTON).move_to(RIGHT * 4.0 + DOWN * 0.3)
    scene.play(fade_through(same, demand), LaggedStart(*[FadeIn(z, shift=UP * 0.1) for z in zeros], lag_ratio=0.2),
               run_time=1.4)
    scene.remove(same)
    play_in(scene, t, 3, Indicate(carriers[0], color=cfg.WHITE, scale_factor=1.15), run_time=1.0)

    # --- 3. Nature disagreed --------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(ring, carriers, zeros, demand, merged)), run_time=0.7)
    top = gev("Z") * 1.08
    chart = bar_chart([0.0, gev("W"), gev("Z")], ["photon", "W", "Z"], [cfg.LIGHT, cfg.WEAK, cfg.WEAK],
                      at=DOWN * 0.4 + LEFT * 0.8, width=7.6, height=4.2, top=top, bar_width=1.3,
                      value_labels=["0", f"{fx(gev('W'), 1)} GeV", f"{fx(gev('Z'), 1)} GeV"], name_size=cfg.FONT["label"])
    base_y = chart.base.get_y()
    iron_y = base_y + 4.2 * iron_atom_gev() / top
    iron = DashedLine([chart.base.get_left()[0], iron_y, 0], [chart.base.get_right()[0], iron_y, 0], stroke_color=cfg.STEEL,
                      stroke_width=3, dash_length=0.15)
    iron_tag = VGroup(txt("an iron atom", cfg.FONT["small"], cfg.STEEL),
                      txt(f"≈ {fx(iron_atom_gev(), 0)} GeV", cfg.FONT["small"], cfg.STEEL)).arrange(DOWN, buff=0.12)
    iron_tag.next_to(iron, RIGHT, buff=0.3)
    scene.play(Create(chart.base), FadeIn(chart.names), run_time=0.7)
    scene.play(*[GrowFromEdge(b, DOWN) for b in chart.bars], run_time=1.6)
    scene.play(FadeIn(chart.tops), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 9.0)
    play_in(scene, t, 4, Create(iron), FadeIn(iron_tag, shift=LEFT * 0.15), run_time=1.0)

    # --- 4. Heavy messengers cannot travel far -------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(chart, iron, iron_tag)), run_time=0.6)
    fly = Knob(0.0)
    ray = always_redraw(lambda: photon_wave([-6.8 + 6.5 * fly.value - 1.2, 1.6, 0], [-6.8 + 6.5 * fly.value, 1.6, 0],
                                            cfg.LIGHT, cycles=4, amp=0.16, width=5))
    holder2 = VGroup()
    scene.add(holder2, ray)
    far = txt("light: across the universe", cfg.FONT["label"], cfg.LIGHT).move_to(LEFT * 3.4 + UP * 2.6)
    scene.play(fly.to(holder2, 1.2, rate_func=linear), FadeIn(far), run_time=2.0)
    proton = proton_view(RIGHT * 3.0 + DOWN * 1.0, 1.9)
    reach = pm.weak_range_in_protons()
    dot = Dot(proton.get_center() + LEFT * 1.0 + DOWN * 0.6, radius=0.045, color=cfg.WEAK)
    pointer = Arrow(LEFT * 2.2 + DOWN * 2.0, dot.get_center() + LEFT * 0.06 + DOWN * 0.04, buff=0.02, color=cfg.WEAK,
                    stroke_width=4, max_tip_length_to_length_ratio=0.12)
    near = txt(f"weak force: ≈ 1/{fx(10 ** round(-np.log10(reach)), 0)} of a proton", cfg.FONT["label"], cfg.WEAK)
    near.move_to(LEFT * 3.0 + DOWN * 2.6)
    scene.play(FadeIn(proton, scale=0.9), run_time=1.0)
    play_in(scene, t, 5, FadeIn(dot, scale=3), GrowArrow(pointer), FadeIn(near), fly.to(holder2, 2.4, rate_func=linear),
            run_time=1.6)

    # --- 5. Masses by hand break the theory ---------------------------------------------------------------------------
    beat(scene, t, 5)
    ray.clear_updaters()
    scene.play(FadeOut(VGroup(ray, far, proton, dot, pointer, near)), run_time=0.6)
    hand = eq(rf"m_W = {fx(gev('W'), 1)}", cfg.FONT["section"], cfg.RED)
    hand.move_to(LEFT * 3.4 + UP * 1.6)
    ring2 = Circle(radius=1.3, stroke_color=cfg.GOLD, stroke_width=4).move_to(LEFT * 3.4 + DOWN * 1.2)
    sym_tag = txt("symmetry", cfg.FONT["small"], cfg.GOLD).move_to(ring2)
    scene.play(Create(ring2), FadeIn(sym_tag), run_time=0.7)
    scene.play(Write(hand), run_time=1.2)
    crack = VMobject(stroke_color=cfg.RED, stroke_width=6).set_points_as_corners(
        [ring2.get_top() + UP * 0.2, ring2.get_center() + LEFT * 0.25 + UP * 0.5, ring2.get_center() + RIGHT * 0.2,
         ring2.get_center() + LEFT * 0.15 + DOWN * 0.6, ring2.get_bottom() + DOWN * 0.2])
    scene.play(Create(crack), ring2.animate.set_stroke(opacity=0.35), run_time=0.8)
    chance = Knob(0.0)
    meter = bar_meter(lambda: chance.value, 1.6, at=RIGHT * 3.0 + DOWN * 0.2, height=4.4, width=1.0, color=cfg.RED)
    hundred_y = meter.frame.get_bottom()[1] + 0.08 + 4.4 / 1.6
    full = DashedLine([1.9, hundred_y, 0], [4.1, hundred_y, 0], stroke_color=cfg.WHITE, stroke_width=3)
    full_tag = txt("100 %", cfg.FONT["small"], cfg.WHITE).next_to(full, RIGHT, buff=0.2)
    chance_tag = txt("chance", cfg.FONT["small"], cfg.MUTED).next_to(meter.frame, DOWN, buff=0.2)
    cue(scene, t, beat_time(scene, 5) + 6.0)
    scene.play(FadeIn(meter), Create(full), FadeIn(full_tag), FadeIn(chance_tag), run_time=0.7)
    scene.play(chance.to(meter, 1.55, rate_func=rush_into), run_time=2.0)
    bad = chip("impossible", cfg.RED, cfg.FONT["label"]).move_to(RIGHT * 3.0 + UP * 3.1)
    play_in(scene, t, 6, FadeIn(bad, scale=1.2), run_time=0.8)

    # --- 6. What if mass comes from something everywhere? -------------------------------------------------------------
    beat(scene, t, 6)
    meter.fill.clear_updaters()
    scene.play(FadeOut(VGroup(hand, ring2, sym_tag, crack, meter, full, full_tag, chance_tag, bad)), run_time=0.7)
    stage, sea = sea_stage(DOWN * 1.5, zoom=1.05, yaw=-0.3, pitch=0.36)
    question = result_label("What if mass comes from", cfg.WHITE, cfg.FONT["section"])
    question2 = result_label("something that fills the universe?", cfg.HIGGS, cfg.FONT["section"])
    words = VGroup(question, question2).arrange(DOWN, buff=0.3).move_to(UP * 2.6)
    fit_width(words, 13.2)
    cue(scene, t, beat_time(scene, 6) + 5.2)
    show(scene, stage, 1.6, FadeIn(question, shift=UP * 0.15))
    scene.play(FadeIn(question2, shift=UP * 0.15), run_time=0.9)
    sea.launch(-7.5, speed=2.4, amp=0.35)
    finish(scene, t, stage, drift=0.3)
