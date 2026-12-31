"""Sequence 26 — reconstruct a parent mass. Two photon directions and energy deposits change between three idealized examples; each reconstructs the Higgs mass. A verbal measurement-and-reconstruction cue replaces the invariant-mass formula. Background events fill a mass axis. Clearly labelled simulated data build a histogram with a small 125 GeV peak, broadened to represent finite resolution. More events clarify the pattern. No toy significance counter is presented as the discovery analysis.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene26TheBump(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "26")
    view = detector_view(LEFT * 3.4 + DOWN * 0.2, scale=0.42)
    mH = pm.MASS_MEV["higgs"] / 1000

    # --- 0. Rebuild the mass from two photons -------------------------------------------------------------------------------------
    events = [(70.0, 2.4, 0.3), (95.0, 1.9, 1.6), (150.0, 1.25, 2.6)]   # (E1 in GeV, opening angle, direction)
    scene.play(FadeIn(view), run_time=0.8)
    rule = VGroup(txt("measure energy + direction", cfg.FONT["label"], cfg.WHITE),
                  txt("reconstruct the parent mass", cfg.FONT["small"], cfg.GOLD)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.5 + UP * 2.3)

    def pair(e1: float, angle: float, phi: float) -> VGroup:
        e2 = pm.partner_energy(e1, angle)
        return VGroup(photon_ray(view, phi, energy=min(e1 / 100, 1)), photon_ray(view, phi + angle, energy=min(e2 / 100, 1)))

    first = pair(*events[0])
    scene.play(LaggedStart(*[Create(r.line) for r in first], lag_ratio=0.2), *[GrowFromCenter(r.tower) for r in first],
               run_time=1.0)
    scene.play(Write(rule), run_time=1.2)
    play_in(scene, t, 1, Indicate(rule, color=cfg.GOLD, scale_factor=1.04), run_time=0.9)

    # --- 1. If they came from a Higgs: always ≈ 125 GeV ------------------------------------------------------------------------------
    beat(scene, t, 1)
    answers = VGroup()
    shown = first
    for k, (e1, angle, phi) in enumerate(events):
        if k > 0:
            nxt = pair(e1, angle, phi)
            scene.play(FadeOut(shown), LaggedStart(*[Create(r.line) for r in nxt], lag_ratio=0.2),
                       *[GrowFromCenter(r.tower) for r in nxt], run_time=0.8)
            shown = nxt
        m = pm.invariant_mass(e1, pm.partner_energy(e1, angle), angle)
        answers.add(txt(f"≈ {fx(m, 0)} GeV", cfg.FONT["body"], cfg.HIGGS).move_to(RIGHT * 3.6 + UP * (1.1 - 0.75 * k)))
        scene.play(FadeIn(answers[-1], shift=LEFT * 0.1), run_time=0.5)
    play_in(scene, t, 2, Indicate(answers, color=cfg.WHITE, scale_factor=1.05), run_time=0.8)

    # --- 2. The background: photon pairs at every mass -----------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(view, shown, rule, answers)), run_time=0.6)
    axis = NumberLine(x_range=[100, 160, 10], length=11.0, color=cfg.MUTED, include_numbers=False).move_to(DOWN * 0.6)
    ticks = VGroup(*[txt(f"{v}", cfg.FONT["tiny"], cfg.MUTED).next_to(axis.n2p(v), DOWN, buff=0.2) for v in (110, 125, 140, 155)])
    unit = txt("GeV", cfg.FONT["tiny"], cfg.MUTED).next_to(axis, RIGHT, buff=0.25)
    rng = np.random.default_rng(cfg.SEED + 26)
    bkg_masses = 100 + rng.exponential(pm.BKG_SLOPE_GEV, 120)
    bkg_masses = bkg_masses[bkg_masses < 160][:70]
    marks = VGroup(*[Line(axis.n2p(m) + UP * 0.05, axis.n2p(m) + UP * 0.45, stroke_color=cfg.MUTED, stroke_width=3,
                          stroke_opacity=0.8) for m in bkg_masses])
    decorative(marks)
    bkg = txt("background: photon pairs at every mass", cfg.FONT["label"], cfg.MUTED).move_to(UP * 1.6)
    fit_width(bkg, 13.4)
    scene.play(Create(axis), FadeIn(ticks), FadeIn(unit), FadeIn(bkg), run_time=0.9)
    play_in(scene, t, 3, LaggedStart(*[FadeIn(m, shift=DOWN * 0.3) for m in marks], lag_ratio=0.03), run_time=2.6)

    # --- 3. Plot every event: a smooth slope and a small bump ------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(axis, ticks, unit, marks, bkg)), run_time=0.6)
    hist = MassHistogram(at=DOWN * 0.3 + LEFT * 0.4, width=10.0, height=4.6, seed=61)
    flag = schematic("simulated data", DOWN * 3.4 + RIGHT * 4.8)
    scene.play(FadeIn(hist), FadeIn(flag), run_time=0.8)
    scene.play(hist.tween("fraction", 0.25, rate_func=smooth), run_time=2.4)
    scene.play(hist.tween("fit_alpha", 1.0), run_time=0.8)
    cue(scene, t, beat_time(scene, 3) + 7.4)
    bump = txt("a bump?", cfg.FONT["label"], cfg.HIGGS).move_to(hist.axes.c2p(mH, 0) + UP * 3.35)
    play_in(scene, t, 4, FadeIn(bump, shift=DOWN * 0.1), run_time=0.7)

    # --- 4. More data: the bump stands out -------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    readout_ = chip("more data, clearer pattern", cfg.GOLD, cfg.FONT["small"]).move_to(RIGHT * 3.7 + UP * 2.7)
    scene.play(FadeIn(readout_), hist.tween("fraction", 1.0, rate_func=smooth), run_time=5.0)
    play_in(scene, t, 5, Indicate(bump, color=cfg.WHITE), run_time=0.8)

    # --- 5. A fluke? ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    readout_.clear_updaters()
    hist.clear_updaters()
    fluke = result_label("a bump could be a fluke: how sure?", cfg.GOLD, cfg.FONT["section"]).move_to(UP * 3.0)
    fit_width(fluke, 13.4)
    scene.play(FadeOut(bump), FadeOut(readout_), run_time=0.5)
    scene.play(FadeIn(fluke, shift=DOWN * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [hist.sig_curve.animate(rate_func=there_and_back).set_stroke(width=9)])
