"""Scene 33 — taming infinity. An electron line wrapped in a photon loop:
the field's correction to the electron's own mass and charge. The loop
integral writes itself, and a live bar of the correction climbs without
limit as the momentum cutoff Λ rises, until a red ∞ caps it. Beside it, the
measured electron mass is a calm finite green chip. Four scientists line
up: Feynman, Schwinger, Tomonaga, Dyson. Then m₀ = m_R + δm as bars: a red
divergent counterterm δm is absorbed into the bare mass, leaving the finite
measured mass. "Fix a few quantities by experiment → everything else is a
finite prediction", and the 1965 Nobel chip. Finally Wilson's water: smooth
blue streamlines in a pipe; a lens zooms in to seeded jostling molecules;
"effective field theory" names the idea of describing each scale without
every short-distance detail.
"""

from manim_scenes.common import *


class Scene33Renormalization(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "33", "Taming infinity")
    c = UP * 0.4
    loop = VGroup(fermion_line(c + LEFT * 4.0, c + LEFT * 1.6, width=7), fermion_line(c + LEFT * 1.6, c + RIGHT * 1.6, width=7),
                  fermion_line(c + RIGHT * 1.6, c + RIGHT * 4.0, width=7),
                  VMobject(stroke_color=cfg.PHOTON, stroke_width=6).set_points_smoothly(
                      [c + np.array([1.6 * np.cos(a), 1.6 * np.sin(a) * 0.9 + 0.13 * np.sin(18 * a), 0]) for a in np.linspace(np.pi, 0, 120)]),
                  vertex(c + LEFT * 1.6), vertex(c + RIGHT * 1.6))
    scene.play(Create(loop), run_time=1.8)
    corr = VGroup(chip("its own mass", cfg.ELECTRON, cfg.FONT["body"]), chip("its own charge", cfg.ELECTRON, cfg.FONT["body"]))
    corr.arrange(RIGHT, buff=0.6).move_to(DOWN * 2.4)
    play_in(scene, t, 1, FadeIn(corr, shift=UP * 0.15), run_time=0.8)

    # --- 1. The integral diverges --------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(loop.animate.scale(0.6).move_to(LEFT * 4.2 + UP * 1.6), FadeOut(corr), run_time=0.6)
    integral = eq(r"\delta m \sim \int^{\Lambda} d^4k\,(\dots)", cfg.FONT["section"], cfg.WHITE).move_to(LEFT * 3.8 + DOWN * 0.8)
    scene.play(Write(integral), run_time=1.0)
    cut = Knob(0.05)
    bar = always_redraw(lambda: Rectangle(width=1.2, height=0.05 + 6.6 * (1 - np.exp(-3 * cut.value)) + 0.6 * cut.value,
                                          stroke_width=0, fill_color=interpolate_color(ManimColor(cfg.FIELD), ManimColor(cfg.RED), cut.value),
                                          fill_opacity=0.9).move_to([1.6, -3.3, 0], aligned_edge=DOWN))
    cut_tag = eq(r"\Lambda \to \infty", cfg.FONT["body"], cfg.MUTED).next_to([1.6, -3.3, 0], RIGHT, buff=1.0)
    scene.add(bar)
    scene.play(FadeIn(cut_tag), cut.to(bar, 1.0, rate_func=rate_functions.ease_in_quad), run_time=2.6)
    inf = eq(r"\infty", 110, cfg.RED).move_to([1.6, 3.6, 0])
    play_in(scene, t, 2, FadeIn(inf, scale=1.5), run_time=0.6)

    # --- 2. But experiments are finite ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    finite = VGroup(txt("measured:", cfg.FONT["body"], cfg.VALID),
                    eq(rf"m_e = {qd.sci_tex(pm.M_E, 3)}\ \mathrm{{kg}}", cfg.FONT["body"], cfg.VALID)).arrange(DOWN, buff=0.25)
    fit_width(finite, 4.6)
    finite.move_to(RIGHT * 4.9 + DOWN * 0.6)
    q = txt("?", 100, cfg.FIELD).move_to(RIGHT * 4.9 + UP * 1.6)
    play_in(scene, t, 3, FadeIn(finite), FadeIn(q), run_time=0.9)

    # --- 3. The architects ------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    bar.clear_updaters()
    scene.play(FadeOut(VGroup(loop, integral, bar, inf, finite, q, cut_tag)), run_time=0.5)
    four = Group(portrait("feynman", "Feynman", "1940s", height=2.5), portrait("schwinger", "Schwinger", "1940s", height=2.5),
                 portrait("tomonaga", "Tomonaga", "1940s", height=2.5), portrait("dyson", "Dyson", "1949", height=2.5))
    four.arrange(RIGHT, buff=0.55).move_to(UP * 0.3)
    fit_width(four, 13.8)
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in four[:3]], lag_ratio=0.35), run_time=2.0)
    scene.wait(1.0)
    scene.play(FadeIn(four[3], shift=UP * 0.2), run_time=0.8)
    agree = chip("Dyson: the approaches agree", cfg.VALID, cfg.FONT["body"]).move_to(DOWN * 3.2)
    play_in(scene, t, 4, FadeIn(agree), run_time=0.7)

    # --- 4. Renormalization: absorb the infinity ------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(Group(four, agree)), run_time=0.5)
    law = eq([r"m_0", r"=", r"m_R", r"+", r"\delta m"], 96, cfg.WHITE).move_to(UP * 2.6)
    paint(law, {0: cfg.FIELD, 2: cfg.VALID, 4: cfg.RED})
    scene.play(Write(law), run_time=1.4)
    names = VGroup(txt("bare", cfg.FONT["body"], cfg.FIELD), txt("measured", cfg.FONT["body"], cfg.VALID),
                   txt("counterterm", cfg.FONT["body"], cfg.RED))
    for name, x in zip(names, (-4.4, 0.0, 4.4)):
        name.move_to([x, 1.4, 0])
    scene.play(FadeIn(names), run_time=0.8)
    base = -2.5
    measured = Rectangle(width=1.4, height=1.05, stroke_width=0, fill_color=cfg.VALID, fill_opacity=0.9).move_to([0.0, base, 0], aligned_edge=DOWN)
    counter = Rectangle(width=1.4, height=2.35, stroke_width=0, fill_color=cfg.RED, fill_opacity=0.85).move_to([4.4, base, 0], aligned_edge=DOWN)
    bare = Rectangle(width=1.4, height=0.01, stroke_width=3, stroke_color=cfg.FIELD, fill_color=cfg.FIELD, fill_opacity=0.25)
    bare.move_to([-4.4, base, 0], aligned_edge=DOWN)
    scene.play(GrowFromEdge(measured, DOWN), GrowFromEdge(counter, DOWN), run_time=1.2)
    stacked_bare = VGroup(measured.copy(), counter.copy())
    stacked_bare[0].move_to([-4.4, base, 0], aligned_edge=DOWN)
    stacked_bare[1].move_to([-4.4, base + 1.05, 0], aligned_edge=DOWN)
    scene.play(TransformFromCopy(measured, stacked_bare[0]), TransformFromCopy(counter, stacked_bare[1]), run_time=1.4)
    absorbed = chip('renormalized parameters', cfg.FIELD, cfg.FONT["body"]).move_to(DOWN * 3.1)
    fit_width(absorbed, 9.0)
    play_in(scene, t, 5, FadeIn(absorbed), Indicate(measured, color=cfg.WHITE), run_time=1.0)

    # --- 5. Predictions and the Nobel ----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(law, names, measured, counter, stacked_bare, absorbed)), run_time=0.5)
    flow = VGroup(chip('measured inputs', cfg.GOLD, cfg.FONT["body"]), Arrow(UP, DOWN, color=cfg.MUTED),
                  chip('finite predictions', cfg.VALID, cfg.FONT["body"])).arrange(DOWN, buff=0.3).move_to(UP * 0.6)
    scene.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.15) for f in flow], lag_ratio=0.5), run_time=1.8)
    nobel = chip('1965 · Nobel Prize', cfg.GOLD, cfg.FONT["small"]).move_to(DOWN * 2.6)
    play_in(scene, t, 6, FadeIn(nobel), run_time=0.7)

    # --- 6. Wilson: physics depends on scale ---------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(flow, nobel)), run_time=0.5)
    wilson = portrait("wilson", "Kenneth Wilson", "1970s", height=2.4).move_to(LEFT * 5.6 + UP * 1.6)
    pipe = VGroup(Line(LEFT * 3.6 + UP * 1.0, RIGHT * 6.4 + UP * 1.0, stroke_color=cfg.METAL, stroke_width=6),
                  Line(LEFT * 3.6 + DOWN * 1.0, RIGHT * 6.4 + DOWN * 1.0, stroke_color=cfg.METAL, stroke_width=6))
    clock = Knob(0.0)
    streams = always_redraw(lambda: VGroup(*[wave_curve(lambda x, y=y: 0.06 * np.sin(1.2 * x - 2 * clock.value + 3 * y), -3.5, 6.3,
                                                        cfg.BLUE, y0=y, width=3, glow=False) for y in np.linspace(-0.7, 0.7, 6)]))
    fluid = txt('large scales: fluid', cfg.FONT["body"], cfg.BLUE).move_to(RIGHT * 1.4 + UP * 2.0)
    scene.play(FadeIn(wilson), Create(pipe), FadeIn(streams), FadeIn(fluid), clock.to(streams, 2.0, rate_func=linear), run_time=2.4)
    lens = zoom_ring(RIGHT * 1.4 + DOWN * 0.0, 0.5)
    scene.play(FadeIn(lens), clock.to(streams, 3.0, rate_func=linear), run_time=1.0)
    rng = np.random.default_rng(cfg.SEED + 33)
    molecules = VGroup()
    for x, y in rng.uniform([-3.0, -2.6], [5.6, 0.4], (46, 2)):
        o = bead([x, y - 0.6, 0], cfg.RED, 0.2)
        h1 = bead([x - 0.22, y - 0.42, 0], cfg.WHITE, 0.11)
        h2 = bead([x + 0.22, y - 0.42, 0], cfg.WHITE, 0.11)
        molecules.add(VGroup(h1, h2, o).rotate(rng.uniform(0, 2 * np.pi)))
    streams.clear_updaters()
    scene.play(FadeOut(VGroup(pipe, streams, fluid)), lens.animate.scale(14).set_opacity(0), FadeIn(molecules, lag_ratio=0.02),
               run_time=1.6)
    micro = txt("short distances: molecules", cfg.FONT["body"], cfg.RED).move_to(RIGHT * 1.4 + UP * 2.2)
    scene.play(FadeIn(micro), molecules.animate.shift(RIGHT * 0.15), run_time=1.0)
    eft = boxed(txt("effective field theory", cfg.FONT["section"], cfg.GOLD)).move_to(DOWN * 3.4)
    scene.play(FadeIn(eft, scale=1.05), run_time=0.8)
    finish(scene, t, fill=lambda s: [molecules.animate.shift(LEFT * 0.3).set_rate_func(there_and_back)])
