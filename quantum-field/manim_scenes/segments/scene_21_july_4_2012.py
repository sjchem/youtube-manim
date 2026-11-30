"""Scene 21 — July 4, 2012. A timeline arrow runs from 1964 (prediction) to
2012 (discovery), its length counted out in years. Two chips, ATLAS and
CMS at CERN, and the date. An ILLUSTRATIVE diphoton mass spectrum (labelled
as such: shape only, not data) builds point by point; a small bump rises at
125 GeV and m_H ≈ 125 GeV is boxed. Finally a 3D Higgs sheet floats at a
constant height above a dashed "zero" plane, with no ripples at all: a
nonzero field value with no particles present. "So what does empty mean?"
"""

from manim_scenes.common import *


class Scene21July42012(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "21", "July 4, 2012")
    H = pm.HISTORY
    line = Arrow(LEFT * 5.6, RIGHT * 5.6, buff=0, color=cfg.MUTED, stroke_width=6).move_to(DOWN * 0.2)
    left = VGroup(txt(str(H["higgs"]), cfg.FONT["section"], cfg.HIGGS), txt("prediction", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15)
    right = VGroup(txt(str(H["higgs_discovery"]), cfg.FONT["section"], cfg.GOLD), txt("discovery", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.15)
    left.next_to(line.get_start(), UP, buff=0.4)
    right.next_to(line.get_end(), UP, buff=0.4).shift(LEFT * 0.5)
    span = txt(f"{H['higgs_discovery'] - H['higgs']} years", cfg.FONT["body"], cfg.WHITE).next_to(line, DOWN, buff=0.4)
    scene.play(FadeIn(left), GrowArrow(line), run_time=1.6)
    play_in(scene, t, 1, FadeIn(right), FadeIn(span), run_time=0.8)

    # --- 1. ATLAS and CMS ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(line, left, right, span)), run_time=0.5)
    date = result_label("July 4, 2012", cfg.GOLD, cfg.FONT["title"]).move_to(UP * 1.6)
    labs = VGroup(chip("ATLAS", cfg.CYAN, cfg.FONT["section"]), chip("CMS", cfg.CYAN, cfg.FONT["section"])).arrange(RIGHT, buff=0.8)
    cern = txt("CERN", cfg.FONT["body"], cfg.MUTED).next_to(labs, DOWN, buff=0.4)
    scene.play(FadeIn(date, shift=DOWN * 0.15), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(l, scale=0.9) for l in labs], lag_ratio=0.4), FadeIn(cern), run_time=1.2)
    new = chip('Higgs candidate', cfg.HIGGS, cfg.FONT["body"]).move_to(DOWN * 2.6)
    fit_width(new, 13.4)
    play_in(scene, t, 2, FadeIn(new), run_time=0.8)

    # --- 2. A bump at 125 GeV (illustrative) ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(date, labs, cern, new)), run_time=0.5)
    axes = plot_axes((100, 160), (0, 1.15), x_length=10.0, y_length=4.8, at=DOWN * 0.4 + LEFT * 0.6, x_label=r"m\ (\mathrm{GeV})",
                     y_label="N", x_ticks=(110, 125, 140, 155))
    rng = np.random.default_rng(cfg.SEED + 21)
    masses = np.arange(101, 160, 2.0)
    counts = pm.diphoton_spectrum(masses) * (1 + rng.normal(0, 0.025, masses.size))
    points = VGroup(*[Dot(axes.c2p(m, c), radius=0.07, color=cfg.WHITE) for m, c in zip(masses, counts)])
    fit = curve_on(axes, pm.diphoton_spectrum, 100, 160, cfg.HIGGS, width=4)
    note = txt('schematic · not data', cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 4.4 + UP * 2.8)
    scene.play(Create(axes), FadeIn(note), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(p, scale=0.5) for p in points], lag_ratio=0.05), run_time=2.0)
    scene.play(Create(fit), run_time=1.0)
    mass = boxed(eq(rf"m_H \approx {qd.fixed(round(pm.HIGGS_MASS_GEV), 0)}\ \mathrm{{GeV}}", cfg.FONT["section"], cfg.WHITE))
    mass.move_to(axes.c2p(125, 0.95) + RIGHT * 1.4)
    play_in(scene, t, 3, FadeIn(mass, scale=1.05), Flash(axes.c2p(pm.HIGGS_MASS_GEV, pm.diphoton_spectrum(pm.HIGGS_MASS_GEV)),
                                                           color=cfg.HIGGS), run_time=1.0)

    # --- 3. A field value with no particles ------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(axes, points, fit, note, mass)), run_time=0.5)
    clock = Knob(0.0)
    stage = Stage((0.0, -1.0, 0.0), zoom=1.0, yaw=-0.3, pitch=0.35, sway=0.03)
    zero = Grid((0, -1.2, 0), (1, 0, 0), (0, 0, 1), (-6.0, 6.0), (-2.4, 2.4), step=0.8, major=0, color=cfg.MUTED, opacity=0.3)
    stage.add_body(zero)
    field_sheet(stage, lambda x, z: 1.6 + calm(x, z, clock.value, 0.03), cfg.HIGGS, span_x=6.0, span_z=2.4, heat_scale=20.0)
    lift = Segment((5.6, -1.2, 2.4), (5.6, 0.4, 2.4), cfg.GOLD, width=4, opacity=0.9)
    stage.add_body(lift)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.9)
    tags = VGroup(txt("Higgs field: nonzero everywhere", cfg.FONT["body"], cfg.HIGGS).move_to(UP * 2.4),
                  txt("zero", cfg.FONT["small"], cfg.MUTED).move_to(DOWN * 3.1 + RIGHT * 5.6))
    scene.play(FadeIn(tags), run_time=0.8)
    scene.wait(1.6)
    ask = chip('Empty?', cfg.FIELD, cfg.FONT["section"]).move_to(DOWN * 3.4 + LEFT * 1.0)
    scene.play(FadeIn(ask, scale=1.05), run_time=0.8)
    finish(scene, t, stage)
