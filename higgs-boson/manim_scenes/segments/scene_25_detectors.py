"""Sequence 25 — catching the debris. A detector seen down the beam pipe is
built layer by layer like an onion (proportions after CMS): tracker,
calorimeters, magnet, muon chambers, each named as it appears. Three charged
tracks of different momentum curl in the 3.8 T field (computed helices): the
slow one curls tightly, the fast one runs almost straight. Two photons: dashed
gold lines from the centre that end in bright towers in the calorimeter, "H → γγ".
A block of 1 000 dots with the computed two of them lit: "≈ 2 in 1 000 decays".
Four leptons: two muons cross every layer out to the muon chambers and two
electrons stop in the calorimeter, "H → ZZ → 4 leptons: ≈ 1 in 8 000, but clean".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene25Detectors(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "25")
    at = LEFT * 2.6 + DOWN * 0.2
    view = detector_view(at, scale=0.43)
    parts = view.parts

    # --- 0. Built like an onion --------------------------------------------------------------------------------------------------------
    layers = [(parts.tracker, "tracker", cfg.MEASURE), (VGroup(parts.ecal, parts.hcal), "calorimeters", cfg.TEAL),
              (parts.magnet, "magnet", cfg.STEEL), (parts.muon, "muon chambers", cfg.VIOLET)]
    names = VGroup()
    for k, (mob, name, color) in enumerate(layers):
        names.add(txt(name, cfg.FONT["label"], color).move_to(RIGHT * 4.6 + UP * (1.6 - 0.9 * k)))
    scene.play(FadeIn(parts.pipe), run_time=0.4)
    for mob, name in zip([l[0] for l in layers], names):
        scene.play(FadeIn(mob, scale=0.95), FadeIn(name, shift=LEFT * 0.1), run_time=0.75)
    onion = chip("layers, like an onion", cfg.WHITE, cfg.FONT["label"]).move_to(RIGHT * 4.6 + UP * 2.8)
    play_in(scene, t, 1, FadeIn(onion, shift=DOWN * 0.1), run_time=0.7)

    # --- 1. The magnet bends charged tracks -----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(names, onion)), run_time=0.5)
    tracks = VGroup(track_line(view, 0.9, 0.6, +1, 1.1, cfg.CORAL), track_line(view, 3.0, 2.3, -1, 1.15, cfg.GOLD),
                    track_line(view, 40.0, 4.3, +1, 1.15, cfg.LEPTON))
    labels = VGroup(txt("slow: tight curl", cfg.FONT["label"], cfg.CORAL), txt("faster", cfg.FONT["label"], cfg.GOLD),
                    txt("fast: almost straight", cfg.FONT["label"], cfg.LEPTON)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    labels.move_to(RIGHT * 4.4 + UP * 0.6)
    bend = VGroup(txt("a magnet bends", cfg.FONT["label"], cfg.WHITE), txt("charged paths", cfg.FONT["label"], cfg.WHITE))
    bend.arrange(DOWN, buff=0.12).move_to(RIGHT * 4.4 + UP * 2.5)
    scene.play(FadeIn(bend, shift=DOWN * 0.1), run_time=0.6)
    for tr, lab in zip(tracks, labels):
        scene.play(Create(tr), FadeIn(lab, shift=LEFT * 0.1), run_time=1.0)
    play_in(scene, t, 2, Indicate(tracks[0], color=cfg.WHITE), run_time=1.0)

    # --- 2. Two photons -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(tracks, labels, bend)), run_time=0.5)
    rays = VGroup(photon_ray(view, 0.5), photon_ray(view, 0.5 + PI - 0.25, energy=0.85))
    gg = eq(r"H \to \gamma\gamma", cfg.FONT["section"], cfg.LIGHT).move_to(RIGHT * 4.4 + UP * 1.6)
    scene.play(LaggedStart(*[Create(r.line) for r in rays], lag_ratio=0.2), FadeIn(VGroup(*[r[0] for r in rays])), run_time=0.9)
    scene.play(*[GrowFromCenter(r.tower) for r in rays], FadeIn(gg, shift=LEFT * 0.1), run_time=0.8)
    dump = txt("energy dumped in the calorimeter", cfg.FONT["small"], cfg.LIGHT).move_to(RIGHT * 4.4 + UP * 0.6)
    fit_width(dump, 5.6)
    play_in(scene, t, 3, FadeIn(dump), run_time=0.7)

    # --- 3. About two in every thousand decays --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    grid = VGroup(*[Dot(radius=0.045, color=cfg.MUTED, fill_opacity=0.55) for _ in range(1000)]).arrange_in_grid(
        rows=25, cols=40, buff=0.075).move_to(RIGHT * 4.3 + DOWN * 0.9)
    decorative(grid)
    lit = int(round(1000 * pm.BR_GAMMA_GAMMA))
    for k in (217, 642)[:lit]:
        grid[k].set_color(cfg.LIGHT).set_opacity(1).scale(2.2)
    few = txt(f"≈ {lit} in 1 000 decays", cfg.FONT["label"], cfg.LIGHT).next_to(grid, UP, buff=0.3)
    scene.play(FadeOut(dump), FadeOut(gg), FadeIn(grid, lag_ratio=0.001), run_time=1.0)
    play_in(scene, t, 4, FadeIn(few, shift=DOWN * 0.1), run_time=0.7)

    # --- 4. Four leptons: rare but clean ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(rays, grid, few)), run_time=0.6)
    muons = VGroup(track_line(view, 45.0, 1.1, +1, 7.0, cfg.LEPTON, width=3.5), track_line(view, 38.0, 3.9, -1, 7.0, cfg.LEPTON,
                                                                                            width=3.5))
    electrons = VGroup(track_line(view, 30.0, 2.4, -1, 1.5, cfg.WHITE, width=3.5), track_line(view, 25.0, 5.4, +1, 1.5,
                                                                                               cfg.WHITE, width=3.5))
    zz = eq(r"H \to ZZ \to 4\ \ell", cfg.FONT["section"], cfg.LEPTON).move_to(RIGHT * 4.4 + UP * 1.6)
    scene.play(LaggedStart(*[Create(m) for m in muons], *[Create(e) for e in electrons], lag_ratio=0.2), FadeIn(zz), run_time=1.6)
    rare = txt(f"≈ 1 in {fx(1000 * round(1 / pm.four_lepton_fraction() / 1000), 0)}", cfg.FONT["label"], cfg.LEPTON)
    clean = chip("rare, but beautifully clean", cfg.LEPTON, cfg.FONT["label"])
    VGroup(rare, clean).arrange(DOWN, buff=0.35).move_to(RIGHT * 4.4 + DOWN * 0.2)
    cue(scene, t, beat_time(scene, 4) + 7.0)
    scene.play(FadeIn(rare, shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(clean, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(muons, color=cfg.WHITE, scale_factor=1.0, run_time=s)])
