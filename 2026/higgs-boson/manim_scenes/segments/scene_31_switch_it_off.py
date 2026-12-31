"""Sequence 31 — a simplified thought experiment. The Higgs background drains to zero while the narration states that other ingredients are held fixed for illustration. Proton and neutron mass remains largely strong-interaction energy. A lighter electron is accompanied by a larger atomic cloud, using Bohr-radius scaling. Removing its usual mass destroys familiar atomic structure in this sketch. W and Z properties and nuclear balance change. A complete alternative universe cannot be predicted by this simple drawing.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene31SwitchItOff(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "31")

    # --- 0. A thought experiment: the field at zero -----------------------------------------------------------------------------
    stage, sea = sea_stage(DOWN * 1.5, zoom=1.1, yaw=-0.35, pitch=0.38)
    marker = level_marker(stage, sea, 3.4, 1.0, label="Higgs field")
    idea = chip("a simplified thought experiment", cfg.GOLD, cfg.FONT["label"]).move_to(UP * 3.1)
    show(scene, stage, 1.2, FadeIn(idea, shift=DOWN * 0.1))
    scene.play(*[stage.fade(m, 1.0) for m in marker.items], run_time=0.8)
    cue(scene, t, 4.4)
    zero = result_label("Higgs field = 0", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 2.1)
    scene.play(sea.level.to(stage, 0.0, rate_func=smooth), FadeIn(zero, shift=DOWN * 0.1), run_time=3.0)
    play_in(scene, t, 1, *stage.turn(yaw=-0.15), run_time=1.6)

    # --- 1. Protons and neutrons stay heavy ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.8, FadeOut(VGroup(idea, zero)))
    pair = VGroup(token("p", 0.7), token("n", 0.7, color=cfg.STEEL)).arrange(RIGHT, buff=1.2).move_to(LEFT * 3.4 + UP * 0.2)
    glow = VGroup(*[halo(1.15, cfg.STRONG, layers=8, peak_opacity=0.18).move_to(m) for m in pair])
    decorative(glow)
    heavy = VGroup(txt("still heavy", cfg.FONT["section"], cfg.MATTER),
                   VGroup(txt("their mass: mostly", cfg.FONT["label"], cfg.STRONG),
                          txt("strong-force energy", cfg.FONT["label"], cfg.STRONG)).arrange(DOWN, buff=0.12))
    heavy.arrange(DOWN, buff=0.35).move_to(RIGHT * 3.4 + UP * 0.2)
    scene.play(FadeIn(glow), LaggedStart(*[FadeIn(m, scale=0.7) for m in pair], lag_ratio=0.3), run_time=1.2)
    scene.play(FadeIn(heavy[0], shift=LEFT * 0.1), run_time=0.7)
    scene.play(FadeIn(heavy[1], shift=LEFT * 0.1), run_time=0.7)
    stays = chip("matter does not vanish", cfg.WHITE, cfg.FONT["label"]).move_to(DOWN * 2.6)
    cue(scene, t, beat_time(scene, 1) + 5.6)
    play_in(scene, t, 2, FadeIn(stays, shift=UP * 0.1), run_time=0.8)

    # --- 2. A lighter electron: a wider atom (a0 ∝ 1/m_e) ------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(pair, glow, heavy, stays)), run_time=0.6)
    me = Knob(1.0)
    r0 = 0.3
    centre = RIGHT * 1.8 + DOWN * 0.1
    holder = VGroup()
    scene.add(holder)

    def atom_now() -> VGroup:
        radius = min(r0 * pm.bohr_radius_scale(max(me.value, 1e-3)), 9.0)
        fade = float(np.clip((0.12 - me.value) / 0.1, 0, 1)) if me.value < 0.12 else 0.0
        a = atom_view(centre, radius, nucleus=0.12)
        if fade > 0:
            for layer in a.cloud:
                layer.set_fill(opacity=layer.get_fill_opacity() * (1 - 0.9 * fade))
        return a

    atom = always_redraw(atom_now)
    track = Line(LEFT * 6.0, LEFT * 3.4, stroke_color=cfg.MUTED, stroke_width=6).move_to(LEFT * 4.7 + DOWN * 2.5)
    knob_dot = always_redraw(lambda: Dot(track.point_from_proportion(float(np.clip(me.value, 0, 1))), radius=0.16,
                                         color=cfg.LEPTON))
    slider_tag = txt("electron mass", cfg.FONT["label"], cfg.LEPTON).next_to(track, DOWN, buff=0.35)
    rule = txt("lighter electron, wider atom", cfg.FONT["small"], cfg.WHITE).move_to(LEFT * 4.0 + UP * 2.2)
    scene.add(atom)
    scene.play(Create(track), FadeIn(slider_tag), run_time=0.7)
    scene.add(knob_dot)
    scene.play(Write(rule), run_time=1.0)
    cue(scene, t, beat_time(scene, 2) + 7.0)
    factor = round(1 / pm.LIGHTER_ELECTRON)
    wider = round(pm.bohr_radius_scale(pm.LIGHTER_ELECTRON))
    lighter = txt(f"{fx(factor, 0)}× lighter", cfg.FONT["label"], cfg.LEPTON).move_to(LEFT * 4.6 + DOWN * 1.5)
    grown = txt(f"{fx(wider, 0)}× wider", cfg.FONT["section"], cfg.WHITE).move_to(LEFT * 4.6 + UP * 0.6)
    scene.play(me.to(holder, pm.LIGHTER_ELECTRON, rate_func=smooth), FadeIn(lighter), run_time=3.0)
    play_in(scene, t, 3, FadeIn(grown, scale=1.1), run_time=0.8)

    # --- 3. A massless electron: no atoms, no chemistry -----------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(lighter, grown, rule)), run_time=0.5)
    zero_e = txt("mass → 0", cfg.FONT["label"], cfg.LEPTON).move_to(LEFT * 4.6 + DOWN * 1.5)
    scene.play(me.to(holder, 0.0, rate_func=rush_into), FadeIn(zero_e), run_time=2.4)
    scene.remove(atom)
    gone = VGroup(*[chip(word, cfg.WHITE, cfg.FONT["label"]) for word in ("atoms", "bonds", "molecules", "chemistry")])
    gone.arrange(DOWN, buff=0.35).move_to(RIGHT * 2.0 + DOWN * 0.1)
    scene.play(LaggedStart(*[FadeIn(g, shift=UP * 0.1) for g in gone], lag_ratio=0.25), run_time=1.4)
    crosses = VGroup(*[strike(g, cfg.RED, 7) for g in gone])
    play_in(scene, t, 4, LaggedStart(*[Create(c) for c in crosses], lag_ratio=0.3), run_time=1.6)

    # --- 4. The weak force transformed; the proton-neutron balance shifts -------------------------------------------------------------
    beat(scene, t, 4)
    knob_dot.clear_updaters()
    scene.play(FadeOut(VGroup(gone, crosses, track, knob_dot, slider_tag, zero_e)), run_time=0.6)
    bosons = VGroup(token("W", 0.75), token("Z", 0.75)).arrange(RIGHT, buff=0.7).move_to(LEFT * 4.2 + UP * 1.6)
    scene.play(LaggedStart(*[FadeIn(b, scale=0.8) for b in bosons], lag_ratio=0.2), run_time=0.8)
    light = txt("far lighter", cfg.FONT["label"], cfg.WEAK).move_to(LEFT * 4.2 + UP * 0.2)
    scene.play(bosons.animate.scale(0.45), FadeIn(light, shift=UP * 0.1), run_time=1.4)
    weak = chip("weak force: transformed", cfg.WEAK, cfg.FONT["label"]).move_to(LEFT * 4.2 + DOWN * 1.5)
    scene.play(FadeIn(weak, shift=UP * 0.1), run_time=0.7)
    tilt = Knob(0.08)
    balance = beam_balance(tilt, at=RIGHT * 2.8 + UP * 1.2, span=4.6)
    p = token("p", 0.42)
    n = token("n", 0.42, color=cfg.STEEL)
    p.add_updater(lambda m: m.move_to(balance.pan_point(-1) + UP * 0.2))
    n.add_updater(lambda m: m.move_to(balance.pan_point(1) + UP * 0.2))
    shifts = txt("the proton–neutron balance shifts", cfg.FONT["label"], cfg.WHITE).move_to(RIGHT * 2.8 + DOWN * 2.2)
    fit_width(shifts, 7.0)
    flag = schematic("schematic", RIGHT * 5.6 + DOWN * 3.2)
    cue(scene, t, beat_time(scene, 4) + 4.4)
    scene.play(FadeIn(balance), FadeIn(flag), run_time=0.7)
    scene.add(p, n)
    scene.play(tilt.to(balance, -0.1, rate_func=smooth), FadeIn(shifts, shift=UP * 0.1), run_time=1.6)
    finish(scene, t, fill=lambda s: [tilt.to(balance, 0.06, rate_func=there_and_back)])
    for m in (p, n, balance.beam, holder):
        m.clear_updaters()
