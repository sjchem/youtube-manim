"""Sequence 27 — test the background explanation. A normal curve illustrates the five-sigma one-sided tail at a specified mass, about one in 3.5 million under the background model. Narration distinguishes this from the probability a discovery is false and mentions the correction for searching multiple masses. Three sparse checks replace the coin analogy: background modelling, detector checks and an independent experiment. ATLAS and CMS meters reach about five sigma independently. Further measurements establish Higgs-like properties.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene27FiveSigma(Scene):
    def construct(self) -> None:
        play_scene(self)


def coin(heads: bool = True) -> VGroup:
    disc = Circle(radius=0.26, stroke_color=mu.shade(cfg.GOLD, 0.6), stroke_width=3, fill_color=cfg.GOLD, fill_opacity=1)
    face = txt("H" if heads else "T", 26, cfg.BG)
    for m in face.get_family():
        m._is_decorative = True
    return VGroup(disc, face)


def play_scene(scene: Scene) -> None:
    t = start(scene, "27")

    # --- 0. Five sigma: a strict rule ------------------------------------------------------------------------------------------------
    axes = plot_axes((-1.5, 6.0, 1), (0, 0.45, 0.1), x_length=11.5, y_length=4.0, at=DOWN * 0.6, x_label=r"\sigma",
                     y_label=r"\text{chance}", x_ticks=(1, 2, 3, 4, 5), label_size=cfg.FONT["small"])
    bell = curve_on(axes, lambda x: float(pm.normal_pdf(x)), -1.45, 5.95, cfg.MEASURE, width=5)
    rule = result_label("five sigma", cfg.GOLD, cfg.FONT["hero"]).move_to(UP * 2.8)
    scene.play(FadeIn(axes), Create(bell), run_time=1.4)
    play_in(scene, t, 1, FadeIn(rule, scale=1.06), run_time=0.8)

    # --- 1. One in three and a half million ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    five = DashedLine(axes.c2p(5, 0), axes.c2p(5, 0.3), stroke_color=cfg.GOLD, stroke_width=4)
    tail = axes.get_area(axes.plot(lambda x: float(pm.normal_pdf(x)), x_range=[5, 5.95]), x_range=[5, 5.95], color=cfg.GOLD,
                         opacity=0.9)
    lens = Circle(radius=0.45, stroke_color=cfg.WHITE, stroke_width=3).move_to(axes.c2p(5.3, 0))
    odds = round(pm.one_in(5) / 1e5) / 10
    call = chip(f"≈ 1 in {fx(odds, 1)} million · background only", cfg.GOLD, cfg.FONT["small"]).move_to(RIGHT * 2.6 + UP * 1.2)
    link = Line(lens.get_top(), call.get_bottom(), stroke_color=cfg.WHITE, stroke_width=2)
    scene.play(rule.animate.scale(0.6).move_to(UP * 3.2 + LEFT * 4.4), Create(five), FadeIn(tail), run_time=0.9)
    scene.play(Create(lens), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 4.4)
    play_in(scene, t, 2, Create(link), FadeIn(call, shift=UP * 0.1), run_time=0.9)

    # --- 2. Test the background explanation and cross-check the experiment ---------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(axes, bell, five, tail, lens, link, call)), run_time=0.6)
    checks = VGroup(*[chip(label, color, cfg.FONT["label"]) for label, color in (
        ("background model", cfg.MUTED), ("detector checks", cfg.MEASURE), ("independent experiment", cfg.GOLD))])
    checks.arrange(DOWN, buff=0.5).move_to(DOWN * 0.25)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in checks], lag_ratio=0.5), run_time=2.4)
    meaning = txt("How surprising are the data?", cfg.FONT["section"], cfg.WHITE).move_to(DOWN * 2.8)
    play_in(scene, t, 3, FadeIn(meaning, shift=UP * 0.1), run_time=0.8)

    # --- 3. 4 July 2012: both experiments reached five sigma ----------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(checks, meaning)), run_time=0.6)
    month, day, year = pm.HISTORY["announcement"]
    date = chip(f"{day} {month} {year}", cfg.GOLD, cfg.FONT["label"]).move_to(UP * 3.2 + RIGHT * 3.6)
    levels = (Knob(0.0), Knob(0.0))
    meters = VGroup(*[bar_meter(lambda k=k: levels[k].value, 6.0, at=[x, 0.1, 0], height=4.0, width=0.8, color=cfg.MEASURE)
                      for k, x in enumerate((-2.0, 2.0))])
    names = VGroup(*[txt(n_, cfg.FONT["label"], cfg.MEASURE).next_to(m.frame, DOWN, buff=0.25) for n_, m in zip(("ATLAS", "CMS"), meters)])
    y5 = meters[0].frame.get_bottom()[1] + 0.08 + 4.0 * 5 / 6
    line5 = DashedLine([-3.4, y5, 0], [3.4, y5, 0], stroke_color=cfg.GOLD, stroke_width=3)
    tag5 = txt("5 σ", cfg.FONT["label"], cfg.GOLD).next_to(line5, RIGHT, buff=0.25)
    scene.play(FadeIn(date), FadeIn(meters), FadeIn(names), Create(line5), FadeIn(tag5), run_time=0.9)
    scene.play(levels[0].to(meters[0], 5.0, rate_func=smooth), levels[1].to(meters[1], 5.0, rate_func=smooth), run_time=2.8)
    both = chip("independently: two detectors, two teams", cfg.MEASURE, cfg.FONT["label"]).move_to(DOWN * 3.3)
    fit_width(both, 13.6)
    play_in(scene, t, 4, FadeIn(both, shift=UP * 0.1), run_time=0.8)

    # --- 4. Found. But a surprise ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in meters:
        m.fill.clear_updaters()
    scene.play(FadeOut(VGroup(meters, names, line5, tag5, both, date, rule)), run_time=0.6)
    higgs = token("H", 0.8).move_to(LEFT * 1.0 + UP * 0.5)
    found = VGroup(txt("new particle", cfg.FONT["section"], cfg.GREEN), check_mark(0.4)).arrange(RIGHT, buff=0.3).next_to(higgs, RIGHT, buff=0.6)
    scene.play(FadeIn(higgs, scale=1.2), FadeIn(found, shift=LEFT * 0.1), run_time=0.9)
    cue(scene, t, beat_time(scene, 4) + 5.0)
    surprise = result_label("but the mass of everything holds a surprise", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 2.0)
    fit_width(surprise, 13.4)
    scene.play(FadeIn(surprise, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(higgs, color=cfg.WHITE, scale_factor=1.08, run_time=s)])
