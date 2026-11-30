"""Scene 26 — sampling the vacuum. Two earlier probes (hydrogen levels and
Casimir plates) shrink to icons: the vacuum seen through matter. Konstanz,
2015. An electro-optic sampling setup builds: a short gold probe pulse
travels into a shaded 3D crystal with optical guides and a gently changing perspective, the local electric field tilts its
polarization arrow by a hair, and a detector records the tilt. Repeated
shots build a histogram; a second, narrower grey outline shows the spread
expected without the vacuum contribution, so the measured spread is visibly
wider ("vacuum contribution · schematic"; widths are schematic).
Then a popping-pairs picture is framed red as a cartoon, replaced by a
boxed statement: virtual particles are internal pieces of calculations, and
the deeper story is fields, states and correlations.
"""

from manim_scenes.common import *


class Scene26SamplingTheVacuum(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "26", "Sampling the vacuum")
    levels = VGroup(Line(LEFT * 0.8, RIGHT * 0.8, stroke_color=cfg.ELECTRON, stroke_width=6).shift(UP * 0.3),
                    Line(LEFT * 0.8, RIGHT * 0.8, stroke_color=cfg.FIELD, stroke_width=6).shift(DOWN * 0.3))
    plates = VGroup(Rectangle(width=0.18, height=1.6, stroke_width=0, fill_color=cfg.METAL, fill_opacity=0.9).shift(LEFT * 0.4),
                    Rectangle(width=0.18, height=1.6, stroke_width=0, fill_color=cfg.METAL, fill_opacity=0.9).shift(RIGHT * 0.4))
    probes = VGroup(VGroup(levels, txt("Lamb shift", cfg.FONT["small"], cfg.MUTED).shift(DOWN * 1.2)),
                    VGroup(plates, txt("Casimir force", cfg.FONT["small"], cfg.MUTED).shift(DOWN * 1.2))).arrange(RIGHT, buff=2.0)
    via = txt('vacuum effects', cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 2.6)
    scene.play(FadeIn(probes), FadeIn(via), run_time=1.2)

    # --- 1. Konstanz 2015 -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(probes), FadeOut(via), run_time=0.5)
    year = result_label('2015 · Konstanz', cfg.GOLD, cfg.FONT["section"]).move_to(UP * 0.4)
    direct = txt('electro-optic sampling', cfg.FONT["body"], cfg.MUTED).next_to(year, DOWN, buff=0.4)
    play_in(scene, t, 2, FadeIn(year), FadeIn(direct), run_time=0.9)

    # --- 2. Electro-optic sampling ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(year), FadeOut(direct), run_time=0.5)
    # True 3D geometry: softly lit crystal faces and internal optical guides.
    # The small camera sway reveals depth without rotating the apparatus away.
    crystal = Stage((-1.0, 0.6, 0.0), zoom=1.0, yaw=-0.38, pitch=0.18, sway=0.045)
    crystal.add_body(Block((0, 0, 0), (1.65, 2.05, 1.0), cfg.CRYSTAL,
                           opacity=0.27, edge=cfg.CRYSTAL))
    for y in (-0.6, 0.0, 0.6):
        crystal.add_body(Segment((-0.7, y, -0.35), (0.7, y, -0.35),
                                 cfg.CRYSTAL, width=1.4, opacity=0.4))
    c_tag = txt("crystal", cfg.FONT["small"], cfg.CRYSTAL).next_to(crystal, DOWN, buff=0.25)
    detector = VGroup(RoundedRectangle(width=1.2, height=1.2, corner_radius=0.15, stroke_color=cfg.MUTED, stroke_width=3,
                                       fill_color=cfg.PANEL, fill_opacity=1), txt("detector", cfg.FONT["tiny"], cfg.MUTED).shift(DOWN * 0.95))
    detector.move_to(RIGHT * 4.6 + UP * 0.6)
    show(scene, crystal, 0.8, FadeIn(c_tag), FadeIn(detector))
    pos = Knob(0.0)
    pulse = always_redraw(lambda: photon_line(np.array([-6.4 + 10.4 * pos.value, 0.6, 0]), np.array([-5.4 + 10.4 * pos.value, 0.6, 0]),
                                              cfg.PHOTON, waves=4, amp=0.2))
    tilt = Knob(0.0)
    pol = always_redraw(lambda: Arrow(ORIGIN, 0.9 * np.array([np.sin(tilt.value), np.cos(tilt.value), 0]), buff=0, color=cfg.WHITE,
                                      stroke_width=6).shift(RIGHT * 2.4 + UP * 1.9))
    pol_tag = txt("polarization", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 2.4 + UP * 3.2)
    scene.add(pulse)
    scene.play(pos.to(pulse, 0.45, rate_func=linear), run_time=1.2)
    scene.add(pol)
    scene.play(pos.to(pulse, 1.0, rate_func=linear), tilt.to(pol, 0.22), FadeIn(pol_tag), run_time=1.2)
    scene.remove(pulse)
    scene.play(Indicate(detector[0], color=cfg.PHOTON, scale_factor=1.05), run_time=0.4)
    # Repeated shots build a histogram; outlines are schematic widths, wider when the vacuum contributes.
    axes = plot_axes((-3, 3), (0, 1.1), x_length=7.0, y_length=2.4, at=DOWN * 2.3, x_label=r"\text{tilt}", y_label="")
    rng = np.random.default_rng(cfg.SEED + 26)
    shots = rng.normal(0, 1.0, 1400)
    edges = np.linspace(-3, 3, 31)
    hist, _ = np.histogram(shots, edges)
    hist = hist / hist.max()
    bars = VGroup(*[Rectangle(width=axes.x_length / 30 * 0.9, height=max(h * 2.2, 0.01), stroke_width=0, fill_color=cfg.FIELD,
                              fill_opacity=0.8).move_to(axes.c2p((edges[k] + edges[k + 1]) / 2, 0) + UP * h * 1.1)
                    for k, h in enumerate(hist)])
    scene.play(Create(axes), run_time=0.5)
    play_in(scene, t, 3, LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.04), run_time=2.4)

    # --- 3. Extra spread: the vacuum ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    narrow = curve_on(axes, lambda x: np.exp(-x * x / (2 * 0.7 ** 2)), -3, 3, cfg.MUTED, width=4, glow=False)
    wide = curve_on(axes, lambda x: np.exp(-x * x / 2), -3, 3, cfg.FIELD, width=5)
    labels = VGroup(txt("reference", cfg.FONT["tiny"], cfg.MUTED), txt("with vacuum", cfg.FONT["tiny"], cfg.FIELD))
    labels.arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    fit_width(labels, 3.0)
    labels.move_to(RIGHT * 5.6 + DOWN * 1.6)
    scene.play(Create(narrow), Create(wide), FadeIn(labels), run_time=1.4)
    extra = chip("vacuum contribution · schematic", cfg.FIELD, cfg.FONT["body"]).move_to(UP * 3.2 + LEFT * 2.6)
    fit_width(extra, 9.0)
    scene.play(FadeOut(pol_tag), run_time=0.3)
    play_in(scene, t, 4, FadeIn(extra), run_time=0.6)

    # --- 4. The popping-particle cartoon ----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    pol.clear_updaters()
    hide(scene, crystal, 0.6, FadeOut(VGroup(c_tag, detector, pol, axes, bars, narrow, wide, labels, extra)))
    pairs = VGroup(*[VGroup(glow_dot([x, y, 0], cfg.ELECTRON, 0.1), glow_dot([x + 0.35, y + 0.1, 0], cfg.POSITRON, 0.1))
                     for x, y in rng.uniform([-5.5, -2.0], [5.0, 2.4], (16, 2))])
    scene.play(LaggedStart(*[FadeIn(p, scale=0.3) for p in pairs], lag_ratio=0.08), run_time=1.6)
    frame_red = glow_frame(pairs, cfg.RED, buff=0.4)
    cartoon = txt("a cartoon", cfg.FONT["section"], cfg.RED).move_to(DOWN * 3.3)
    play_in(scene, t, 5, FadeIn(frame_red), FadeIn(cartoon), run_time=0.8)

    # --- 5. What virtual particles really are -------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(pairs, frame_red, cartoon)), run_time=0.5)
    c = UP * 1.2
    loop = VGroup(photon_line(c + LEFT * 2.6, c + LEFT * 0.8), Arc(radius=0.8, start_angle=0, angle=PI, arc_center=c,
                                                                  stroke_color=cfg.ELECTRON, stroke_width=6),
                  Arc(radius=0.8, start_angle=PI, angle=PI, arc_center=c, stroke_color=cfg.POSITRON, stroke_width=6),
                  photon_line(c + RIGHT * 0.8, c + RIGHT * 2.6), vertex(c + LEFT * 0.8), vertex(c + RIGHT * 0.8))
    inside = txt('virtual: internal diagram line', cfg.FONT["body"], cfg.WHITE).next_to(loop, DOWN, buff=0.5)
    scene.play(FadeIn(loop), FadeIn(inside), run_time=1.0)
    deeper = VGroup(chip("fields", cfg.FIELD, cfg.FONT["body"]), chip("states", cfg.GOLD, cfg.FONT["body"]),
                    chip("correlations", cfg.CYAN, cfg.FONT["body"])).arrange(RIGHT, buff=0.5).move_to(DOWN * 3.0)
    scene.play(LaggedStart(*[FadeIn(d, shift=UP * 0.15) for d in deeper], lag_ratio=0.4), run_time=1.4)
    finish(scene, t, fill=lambda s: [Indicate(deeper[2], color=cfg.WHITE, scale_factor=1.06, run_time=s)])
