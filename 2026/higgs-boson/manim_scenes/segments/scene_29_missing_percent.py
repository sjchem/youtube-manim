"""Sequence 29 — the missing ninety-nine percent. A beam balance weighs the
quarks: an up quark at ≈ 2.2 MeV and a down quark at ≈ 4.7 MeV (PDG values from
the model). Two ups and a down add to ≈ 9 MeV. Beside them, the proton's
≈ 938 MeV as a tall coral bar with the quarks' share as a thin violet slice at the
bottom: "≈ 1 %" (computed). A gold "the other 99 %: energy". Then the proton up
close and racing: its quarks jiggle fast on glowing rose gluon lines inside a
pulsing strong-force cloud, "trapped energy → mass (E = mc²)". Last, an honest
flag: "a simplified picture: mass is not neat slices", and the solid conclusion:
"most of a proton's mass: the strong force".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene29MissingPercent(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "29")
    M = pm.MASS_MEV

    # --- 0. Weigh the quarks -----------------------------------------------------------------------------------------------------
    tilt = Knob(0.0)
    balance = beam_balance(tilt, at=UP * 1.2, span=6.0)
    up = token("u", 0.42)
    down = token("d", 0.42)
    up.add_updater(lambda m: m.move_to(balance.pan_point(-1) + UP * 0.2))
    down.add_updater(lambda m: m.move_to(balance.pan_point(1) + UP * 0.2))
    up_tag = txt(f"up ≈ {fx(M['up'], 1)} MeV", cfg.FONT["label"], cfg.QUARK)
    down_tag = txt(f"down ≈ {fx(M['down'], 1)} MeV", cfg.FONT["label"], cfg.QUARK)
    up_tag.add_updater(lambda m: m.next_to(up, DOWN, buff=0.45))
    down_tag.add_updater(lambda m: m.next_to(down, DOWN, buff=0.45))
    scene.play(FadeIn(balance), run_time=0.7)
    scene.add(up, down)
    scene.play(FadeIn(up_tag), run_time=0.5)
    scene.play(FadeIn(down_tag), tilt.to(balance, 0.12 * np.tanh((M["down"] - M["up"]) / M["up"])), run_time=1.0)
    play_in(scene, t, 1, Indicate(down, color=cfg.WHITE), run_time=0.8)

    # --- 1. Add them up: about 9 MeV ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    for m in (up, down, up_tag, down_tag, balance.beam):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(balance, up_tag, down_tag)), run_time=0.6)
    trio = VGroup(token("u", 0.42), token("u", 0.42), token("d", 0.42)).arrange(RIGHT, buff=0.3).move_to(LEFT * 3.0 + UP * 0.8)
    scene.play(ReplacementTransform(VGroup(up, down), trio), run_time=0.9)
    total = txt(f"≈ {fx(round(pm.quark_sum_mev()), 0)} MeV", cfg.FONT["section"], cfg.QUARK).next_to(trio, DOWN, buff=0.5)
    play_in(scene, t, 2, FadeIn(total, shift=UP * 0.1), run_time=0.8)

    # --- 2. The proton weighs 938 MeV: the quarks are about 1 % -----------------------------------------------------------------------
    beat(scene, t, 2)
    base_y, full_h = -3.0, 5.6
    bar = Rectangle(width=1.6, height=full_h, stroke_width=0, fill_color=cfg.MATTER, fill_opacity=0.85)
    bar.move_to([3.4, base_y + full_h / 2, 0])
    slice_h = max(full_h * pm.proton_quark_fraction(), 0.04)
    slice_ = Rectangle(width=1.6, height=slice_h, stroke_width=0, fill_color=cfg.HIGGS, fill_opacity=1)
    slice_.move_to([3.4, base_y + slice_h / 2, 0])
    p_tag = txt(f"proton ≈ {fx(np.floor(M['proton']), 0)} MeV", cfg.FONT["label"], cfg.MATTER).next_to(bar, LEFT, buff=0.4)
    p_tag.align_to(bar, UP)
    pct = txt(f"quarks ≈ {fx(round(100 * pm.proton_quark_fraction()), 0)} %", cfg.FONT["label"], cfg.HIGGS)
    pct.next_to(slice_, LEFT, buff=0.4).shift(UP * 0.2)
    scene.play(GrowFromEdge(bar, DOWN), FadeIn(p_tag), run_time=1.2)
    cue(scene, t, beat_time(scene, 2) + 5.2)
    play_in(scene, t, 3, GrowFromEdge(slice_, DOWN), FadeIn(pct, shift=RIGHT * 0.1), run_time=0.9)

    # --- 3. The other 99 %: energy --------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    other = 100 - round(100 * pm.proton_quark_fraction())
    energy = result_label(f"the other {other} %: energy", cfg.GOLD, cfg.FONT["section"]).move_to(LEFT * 2.8 + DOWN * 2.0)
    fit_width(energy, 7.6)
    play_in(scene, t, 4, bar.animate.set_fill(cfg.GOLD, opacity=0.85), FadeIn(energy, scale=1.06), run_time=1.2)

    # --- 4. Racing quarks, gluon energy: E = mc² -----------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(trio, total, bar, slice_, p_tag, pct, energy)), run_time=0.6)
    clock = Knob(0.0)
    proton = proton_view(LEFT * 2.2 + DOWN * 0.1, 2.6, clock, seed=29)
    holder = VGroup()
    scene.add(holder)
    drive(holder, clock, 4.0)   # quarks race: the clock runs fast
    pulse = always_redraw(lambda: halo(2.7 + 0.12 * np.sin(6 * clock.value), cfg.STRONG, layers=8,
                                       peak_opacity=0.16).move_to(proton.rim.get_center()))
    scene.add(pulse, proton)
    race = txt("quarks race; gluons bind them", cfg.FONT["label"], cfg.STRONG).move_to(RIGHT * 3.6 + UP * 1.8)
    fit_width(race, 6.6)
    scene.play(FadeIn(race, shift=LEFT * 0.1), run_time=0.8)
    cue(scene, t, beat_time(scene, 4) + 6.6)
    emc = eq(["E_0", "=", "m", "c^2"], cfg.FONT["section"])
    paint(emc, {0: cfg.ENERGY, 2: cfg.MATTER})
    emc.move_to(RIGHT * 3.6 + UP * 0.3)
    trapped = txt("trapped energy shows up as mass", cfg.FONT["small"], cfg.GOLD).next_to(emc, DOWN, buff=0.35)
    fit_width(trapped, 6.6)
    scene.play(Write(emc), run_time=1.0)
    play_in(scene, t, 5, FadeIn(trapped, shift=UP * 0.1), run_time=0.7)

    # --- 5. Simplified, but solid ------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    note = chip("a simplified picture: mass is not neat slices", cfg.MUTED, cfg.FONT["small"]).move_to(DOWN * 2.6 + RIGHT * 2.6)
    fit_width(note, 9.4)
    scene.play(FadeIn(note, shift=UP * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 5) + 5.0)
    solid = result_label("most of a proton's mass: the strong force", cfg.STRONG, cfg.FONT["label"]).move_to(UP * 3.1)
    fit_width(solid, 13.4)
    scene.play(FadeIn(solid, shift=DOWN * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(solid, color=cfg.WHITE, scale_factor=1.04, run_time=s)])
    holder.clear_updaters()
