"""Scene 23 — fluctuations, carefully. ΔxΔp ≥ ħ/2 is shown live: a cyan
position distribution squeezes while the gold momentum distribution
widens, their product pinned at the bound. "φ and its conjugate momentum
π" carry the same rule. Then the vacuum's numbers: a histogram of 4000
seeded samples of the field at one site of the lattice model builds bar by
bar around zero, its mean line sits at ⟨φ⟩ = 0 while its width is the
computed variance G(0) > 0. Next, sample vacuum configurations of the
whole lattice field appear one after another on a 3D stage, each a
different possible shape, labelled snapshots of possibilities, not a movie.
Finally two chips: a stationary vacuum is not literally shaking; the
fluctuations live in statistics and correlations — and a purple question.
"""

from manim_scenes.common import *


class Scene23FluctuationsCarefully(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "23", "Fluctuations, carefully")
    law = eq(r"\Delta x\,\Delta p \ \ge\ \frac{\hbar}{2}", cfg.FONT["title"], cfg.WHITE).move_to(UP * 1.9)
    scene.play(Write(law), run_time=1.2)
    sx = Knob(1.0)
    left_axes = Axes(x_range=[-4, 4], y_range=[0, 1.2], x_length=5.4, y_length=2.6,
                     axis_config={"stroke_color": cfg.MUTED, "include_ticks": False}).move_to(LEFT * 3.6 + DOWN * 0.8)
    right_axes = left_axes.copy().move_to(RIGHT * 3.6 + DOWN * 0.8)
    px = always_redraw(lambda: curve_on(left_axes, lambda x: np.exp(-x * x / (2 * sx.value ** 2)), -3.9, 3.9, cfg.CYAN))
    pp = always_redraw(lambda: curve_on(right_axes, lambda p: np.exp(-p * p * sx.value ** 2 / 2), -3.9, 3.9, cfg.GOLD))
    tags = VGroup(eq("x", cfg.FONT["section"], cfg.CYAN).next_to(left_axes, DOWN, buff=0.2),
                  eq("p", cfg.FONT["section"], cfg.GOLD).next_to(right_axes, DOWN, buff=0.2))
    scene.play(Create(left_axes), Create(right_axes), FadeIn(px), FadeIn(pp), FadeIn(tags), run_time=1.2)
    scene.play(sx.to(px, 0.45), run_time=2.4)
    play_in(scene, t, 1, sx.to(px, 1.4), run_time=2.4)

    # --- 1. The same for a field ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    pair = VGroup(eq(r"\hat{\phi}", cfg.FONT["title"], cfg.FIELD), eq(r"\leftrightarrow", cfg.FONT["title"], cfg.MUTED),
                  eq(r"\hat{\pi}", cfg.FONT["title"], cfg.FIELD)).arrange(RIGHT, buff=0.4).move_to(DOWN * 2.9)
    play_in(scene, t, 2, FadeIn(pair, shift=UP * 0.15), run_time=0.8)

    # --- 2. Zero average, nonzero spread (computed) ---------------------------------------------------------------------------------
    beat(scene, t, 2)
    px.clear_updaters()
    pp.clear_updaters()
    scene.play(FadeOut(VGroup(law, left_axes, right_axes, px, pp, tags, pair)), run_time=0.5)
    field = pm.VACUUM_FIELD
    samples = field.samples(4000, cfg.SEED + 23)[:, field.n // 2]
    g0 = float(field.correlation(0)[0])
    edges = np.linspace(-3.2, 3.2, 33) * np.sqrt(g0)
    hist, _ = np.histogram(samples, edges)
    axes = plot_axes((-3.2 * np.sqrt(g0), 3.2 * np.sqrt(g0)), (0, hist.max() * 1.15), x_length=10.0, y_length=4.4,
                     at=DOWN * 0.6, x_label=r"\phi", y_label="")
    bars = VGroup()
    for k, count in enumerate(hist):
        a, b = axes.c2p(edges[k], 0), axes.c2p(edges[k + 1], count)
        bars.add(Rectangle(width=abs(b[0] - a[0]) * 0.92, height=max(b[1] - a[1], 0.01), stroke_width=0, fill_color=cfg.FIELD,
                           fill_opacity=0.8).move_to((a + b) / 2))
    scene.play(Create(axes), run_time=0.6)
    scene.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.03), run_time=2.0)
    mean_line = DashedLine(axes.c2p(0, 0), axes.c2p(0, hist.max() * 1.1), color=cfg.WHITE)
    avg = eq(r"\langle 0|\hat{\phi}|0\rangle = 0", cfg.FONT["section"], cfg.WHITE).move_to(UP * 2.9 + LEFT * 3.4)
    scene.play(Create(mean_line), Write(avg), run_time=1.2)
    spread = DoubleArrow(axes.c2p(-np.sqrt(g0), hist.max() * 0.6), axes.c2p(np.sqrt(g0), hist.max() * 0.6), buff=0,
                         color=cfg.GOLD, stroke_width=5)
    var = eq(r"\langle 0|\hat{\phi}^2|0\rangle - \langle 0|\hat{\phi}|0\rangle^2 > 0", cfg.FONT["body"], cfg.GOLD)
    var.move_to(UP * 2.9 + RIGHT * 3.1)
    fit_width(var, 7.0)
    play_in(scene, t, 3, GrowFromCenter(spread), Write(var), run_time=1.4)

    # --- 3. The slogan ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    slogan = VGroup(chip("zero average", cfg.WHITE, cfg.FONT["body"]), chip("nonzero uncertainty", cfg.GOLD, cfg.FONT["body"]))
    slogan.arrange(RIGHT, buff=0.6).move_to(DOWN * 3.1)
    play_in(scene, t, 4, FadeIn(slogan, shift=UP * 0.15), run_time=0.7)

    # --- 4. Snapshots of possibilities -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(axes, bars, mean_line, avg, spread, var, slogan)), run_time=0.5)
    configs = field.samples(6, cfg.SEED + 230)
    # Smear each sample over a few sites: the well-defined, smeared field of scene 13.
    kernel = np.exp(-0.5 * (np.arange(-8, 9) / 2.5) ** 2)
    kernel /= np.sqrt((kernel ** 2).sum())
    smeared = np.array([np.convolve(np.concatenate([c[-8:], c, c[:8]]), kernel, mode="valid") for c in configs])
    stage = Stage((0.0, -0.2, 0.0), zoom=1.05, yaw=-0.35, pitch=0.35, sway=0.03)
    xs = np.linspace(-6.0, 6.0, field.n)
    scale_y = 1.3 / smeared.std()
    ghosts = []
    for k, c in enumerate(smeared):
        z = -2.0 + 0.8 * k
        stage.add_body(Segment((-6.2, 0, z), (6.2, 0, z), cfg.MUTED, width=1.5, opacity=0.35))
        ghost = Curve(np.column_stack([xs, c * scale_y * 0.6, np.full_like(xs, z)]), cfg.FIELD, width=4, glow=True)
        hidden(ghost)
        ghosts.append(ghost)
    stage.add_body(*ghosts)
    show(scene, stage, 0.6)
    snap = txt('possible configurations', cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.4)
    fit_width(snap, 13.4)
    for k, ghost in enumerate(ghosts):
        dim = [stage.fade(ghosts[k - 1], 0.35)] if k else []
        scene.play(stage.fade(ghost, 1.0), *dim, run_time=0.5)
        if k == 1:
            scene.play(FadeIn(snap), run_time=0.5)
    play_in(scene, t, 5, *stage.turn(yaw=-0.1, pitch=0.5), run_time=2.0)

    # --- 5. Not literally shaking ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.6, FadeOut(snap))
    notes = VGroup(VGroup(cross_mark(0.22), txt('literal shaking', cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3),
                   VGroup(check_mark(0.26), txt('measurement correlations', cfg.FONT["body"], cfg.WHITE))
                   .arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(UP * 0.8)
    fit_width(notes, 13.4)
    scene.play(FadeIn(notes[0], shift=RIGHT * 0.2), run_time=0.8)
    scene.wait(1.6)
    scene.play(FadeIn(notes[1], shift=RIGHT * 0.2), run_time=0.8)
    scene.wait(1.6)
    ask = chip("measurable consequences?", cfg.FIELD, cfg.FONT["section"]).move_to(DOWN * 2.2)
    scene.play(FadeIn(ask, scale=1.05), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(ask, color=cfg.WHITE, scale_factor=1.04, run_time=s)])
