"""Scene 36 — computing the proton. Wilson (1974): lattice gauge theory. A
3D cubic lattice turns slowly: apricot quark sites at the nodes, teal gluon
links between them, the links flickering through seeded sampled values.
The lattice is rebuilt with half the spacing, then half again, and a
caption reads a → 0: the continuum limit. A struck chip denies that space
is a grid. Imaginary time t → −iτ, "statistical sampling" and
"supercomputers" chips, then 2008: experimental masses of the nucleon, Λ,
Δ and Ω drawn as bars, each ticked green — computed from quarks and gluons,
consistent with experiment. Innsbruck 2016: four trapped ions in a line,
laser beams on them, ions flipping between blue and rose as
particle–antiparticle pairs appear in the Schwinger model, beside a rising
(schematic) entanglement curve. Closing chips: not our universe's vacuum;
a controllable system mimicking a field theory; quantum computers may help.
"""

from manim_scenes.common import *


class Scene36ComputingTheProton(Scene):
    def construct(self) -> None:
        play_scene(self)


def lattice(stage: Stage, n: int, size: float, clock: Knob, seed: int) -> list:
    """Sites (quark fields) and links (gluon fields) of an n×n×n cubic lattice of half-width ``size``."""
    xs = np.linspace(-size, size, n)
    sites = np.array([[x, y, z] for x in xs for y in xs for z in xs])
    bodies = [Dots(sites, cfg.QUARK, radius=0.11 * 4 / n)]
    rng = np.random.default_rng(seed)
    step = xs[1] - xs[0]
    for axis in range(3):
        d = np.zeros(3)
        d[axis] = step
        starts = sites[sites[:, axis] < size - 1e-9]
        phase = rng.uniform(0, 2 * np.pi, len(starts))
        bright = [s for s, ph in zip(starts, phase) if np.sin(ph) > 0.6]
        stage_lines = [Segment(s, s + d, cfg.GLUON, width=2.4 * 4 / n + 0.6, opacity=0.45) for s in starts]
        bodies += stage_lines
        for s, ph in zip(bright[:12], phase[:12]):
            bodies.append(Segment(s, s + d, cfg.WHITE, width=3.2, opacity=0.0))
    stage.add_body(*bodies)
    flick = [b for b in bodies if isinstance(b, Segment) and b.opacity == 0.0]
    phases = rng.uniform(0, 2 * np.pi, len(flick))

    def flicker(_m, _dt=0.0):
        for b, ph in zip(flick, phases):
            b.opacity = 0.9 * max(0.0, np.sin(3.0 * clock.value + ph)) ** 4

    stage.add_updater(flicker)
    return bodies


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "36", "Computing the proton")
    wilson = portrait("wilson", "Kenneth Wilson", "1974", height=3.2).move_to(LEFT * 3.4)
    lgt = result_label("lattice gauge theory", cfg.GLUON, cfg.FONT["section"]).move_to(RIGHT * 3.0)
    scene.play(FadeIn(wilson, shift=RIGHT * 0.2), run_time=0.8)
    play_in(scene, t, 1, FadeIn(lgt), run_time=0.7)

    # --- 1. Sites and links ----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(Group(wilson, lgt)), run_time=0.5)
    clock = Knob(0.0)
    stage = Stage((-2.8, -0.3, 0.0), zoom=1.0, yaw=-0.5, pitch=0.35, spin=0.12, sway=0.02)
    lattice(stage, 4, 2.2, clock, cfg.SEED + 36)
    drive(stage, clock, 1.0)
    show(scene, stage, 1.0)
    keys = VGroup(VGroup(bead(ORIGIN, cfg.QUARK, 0.16), txt("sites: quark fields", cfg.FONT["body"], cfg.QUARK)).arrange(RIGHT, buff=0.3),
                  VGroup(Line(LEFT * 0.3, RIGHT * 0.3, stroke_color=cfg.GLUON, stroke_width=6),
                         txt("links: gluon fields", cfg.FONT["body"], cfg.GLUON)).arrange(RIGHT, buff=0.3),
                  VGroup(eq("a", cfg.FONT["section"], cfg.WHITE), txt("spacing: a short-distance regulator", cfg.FONT["small"], cfg.WHITE))
                  .arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
    fit_width(keys, 6.4)
    keys.move_to(RIGHT * 4.3 + UP * 0.2)
    for k in keys:
        scene.play(FadeIn(k, shift=LEFT * 0.2), run_time=0.7)
        scene.wait(1.5)

    # --- 2. Finer and finer: the continuum ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.5)
    fine = Stage((-2.8, -0.3, 0.0), zoom=1.0, yaw=-0.5, pitch=0.35, spin=0.12, sway=0.02)
    lattice(fine, 7, 2.2, clock, cfg.SEED + 361)
    drive(fine, clock, 1.0)
    show(scene, fine, 0.6)
    half = eq(r"a \to \tfrac{a}{2}", cfg.FONT["section"], cfg.WHITE).move_to(RIGHT * 4.3 + DOWN * 2.4)
    scene.play(FadeIn(half), run_time=0.6)
    scene.wait(1.6)
    cont = eq(r"a \to 0", cfg.FONT["section"], cfg.GOLD)
    cont_tag = txt("the continuum limit", cfg.FONT["body"], cfg.GOLD)
    goal = VGroup(cont, cont_tag).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.6 + DOWN * 3.4)
    play_in(scene, t, 3, FadeIn(goal), run_time=0.7)

    # --- 3. A tool, not a claim -----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, fine, 0.5, FadeOut(keys), FadeOut(half), FadeOut(goal))
    grid_claim = txt('a literal grid', cfg.FONT["section"], cfg.MUTED).move_to(UP * 0.8)
    tool = chip("a computational tool", cfg.VALID, cfg.FONT["section"]).move_to(DOWN * 1.2)
    scene.play(FadeIn(grid_claim), run_time=0.5)
    play_in(scene, t, 4, Create(strike(grid_claim)), FadeIn(tool), run_time=0.9)

    # --- 4. Sampling, supercomputers, 2008 ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    method = VGroup(eq(r"t \to -i\tau", cfg.FONT["section"], cfg.FIELD), chip("statistical sampling", cfg.CYAN, cfg.FONT["small"]),
                    chip("supercomputers", cfg.CYAN, cfg.FONT["small"])).arrange(RIGHT, buff=0.6).move_to(UP * 2.9)
    scene.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.15) for m in method], lag_ratio=0.4), run_time=1.6)
    scene.wait(2.2)
    names = list(pm.HADRON_MASSES_MEV)
    values = [pm.HADRON_MASSES_MEV[n] for n in names]
    chart = bar_chart(values, names, [cfg.COPPER, cfg.QUARK, cfg.QUARK, cfg.QUARK], at=DOWN * 0.9 + LEFT * 2.0, width=7.0,
                      height=3.6, top=1800, bar_width=1.0, name_size=40,
                      value_labels=[str(v) for v in values])
    mev = txt("MeV", cfg.FONT["small"], cfg.MUTED).next_to(chart.base, LEFT, buff=0.3)
    scene.play(Create(chart.base), FadeIn(chart.names), FadeIn(mev), run_time=0.5)
    scene.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in chart.bars], lag_ratio=0.2), FadeIn(chart.tops), run_time=1.8)
    ticks = VGroup(*[check_mark(0.2, cfg.BG).move_to(bar.get_top() + DOWN * 0.35) for bar in chart.bars])
    verdict = VGroup(chip("2008 · lattice QCD", cfg.GOLD, cfg.FONT["body"]), txt("bars: measured masses", cfg.FONT["small"], cfg.MUTED),
                     txt("from quarks and gluons:", cfg.FONT["small"], cfg.WHITE),
                     txt("consistent with experiment", cfg.FONT["body"], cfg.VALID)).arrange(DOWN, buff=0.3)
    fit_width(verdict, 5.4)
    verdict.move_to(RIGHT * 4.6 + DOWN * 0.6)
    scene.play(LaggedStart(*[Create(k) for k in ticks], lag_ratio=0.2), FadeIn(verdict), run_time=1.6)

    # --- 5. Innsbruck 2016: a tiny quantum simulator -----------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    clock2 = Knob(0.0)
    trap = Stage((-2.6, 0.3, 0.0), zoom=1.0, yaw=-0.35, pitch=0.3, sway=0.03)
    n_ions = pm.TRAPPED_IONS_2016
    xs = np.linspace(-2.4, 2.4, n_ions)
    rails = [Tube(np.array([[-3.6, y, z], [3.6, y, z]]), cfg.METAL, width=6) for y, z in ((-1.0, -1.0), (-1.0, 1.0), (1.0, -1.0), (1.0, 1.0))]
    trap.add_body(*rails)
    ions = []
    for k, x in enumerate(xs):
        blue = Ball((x, 0, 0), 0.38, cfg.ELECTRON)
        rose = Ball((x, 0, 0), 0.38, cfg.POSITRON)
        trap.add_body(Halo(blue, cfg.CYAN, reach=2.0, peak=0.12), blue, rose)
        ions.append((blue, rose, k))
        rose.presence = 0.0
    beams = [Curve(np.array([[x, 3.2, 0.0], [x, 0.4, 0.0]]), cfg.RED, width=3, glow=True, opacity=0.8) for x in xs]
    trap.add_body(*beams)
    drive(trap, clock2, 1.0)
    show(scene, trap, 0.8)
    tags = VGroup(chip("2016 · Innsbruck", cfg.GOLD, cfg.FONT["body"]),
                  txt("a few trapped ions", cfg.FONT["body"], cfg.WHITE),
                  txt("simulate the Schwinger model", cfg.FONT["body"], cfg.FIELD),
                  eq(r"\text{QED in } 1{+}1 \text{ dimensions}", cfg.FONT["body"], cfg.FIELD)).arrange(DOWN, buff=0.3)
    fit_width(tags, 5.8)
    tags.move_to(RIGHT * 4.3 + UP * 1.9)
    scene.play(LaggedStart(*[FadeIn(x, shift=LEFT * 0.2) for x in tags], lag_ratio=0.4), run_time=2.0)
    scene.wait(1.6)
    pairs_tag = txt("particle–antiparticle pairs appear", cfg.FONT["body"], cfg.POSITRON).move_to(DOWN * 3.1 + LEFT * 3.2)
    scene.play(*[trap.fade(rose, 1.0) for blue, rose, k in ions if k in (1, 2)],
               *[trap.fade(blue, 0.0) for blue, rose, k in ions if k in (1, 2)], FadeIn(pairs_tag), run_time=1.2)
    axes = plot_axes((0, 1), (0, 1), x_length=4.2, y_length=2.0, at=RIGHT * 4.1 + DOWN * 2.35, x_label="t", y_label="S")
    ent = curve_on(axes, lambda x: 0.9 * (1 - np.exp(-4 * x)), 0, 1, cfg.GOLD)
    ent_tag = txt("entanglement · schematic", cfg.FONT["tiny"], cfg.GOLD).next_to(axes, UP, buff=0.2)
    scene.play(Create(axes), Create(ent), FadeIn(ent_tag), run_time=1.6)

    # --- 6. What it is and isn't -------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, trap, 0.6, FadeOut(VGroup(tags, pairs_tag, axes, ent, ent_tag)))
    notes = VGroup(VGroup(cross_mark(0.2), txt("not our universe's vacuum", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3),
                   VGroup(check_mark(0.24), txt('field-theory simulator', cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3))
    notes.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(UP * 0.8)
    fit_width(notes, 13.4)
    scene.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.2) for n in notes], lag_ratio=0.6), run_time=1.6)
    future = boxed(txt('quantum simulation', cfg.FONT["body"], cfg.FIELD), cfg.FIELD).move_to(DOWN * 1.8)
    fit_width(future, 13.6)
    scene.play(FadeIn(future, scale=1.04), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(future, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
