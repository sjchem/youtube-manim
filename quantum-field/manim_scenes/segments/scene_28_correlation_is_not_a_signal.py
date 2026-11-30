"""Scene 28 — correlation is not a signal. A chip: nothing travels faster
than light. On a 3D spacetime stage (time vertical) two events glow, each
wrapped in its light cone; the cones do not reach one another. The
condition |Δr| > c|Δt| is boxed: spacelike. Chips separate correlation
from causation. The commutator [φ̂(x), φ̂(y)] = 0 (microcausality) sits
beside a nonzero G(x, y). The 2022 experiment as a spacetime sketch: two
gold sampling pulses (195 fs each) side by side, their 45° light lines
falling short of each other across a 470 fs light-travel separation
(numbers from the brief, stored in the model). Three verdict chips: no
message faster than light; not by itself a Bell test; correlations
detected. Finally Reeh–Schlieder (1961): a small region on a field sheet,
operators A(O) acting on |0⟩, and a dense spray of dots filling a large
circle labelled ℋ — with "no faster-than-light signalling" in green.
"""

from manim_scenes.common import *


class Scene28CorrelationIsNotASignal(Scene):
    def construct(self) -> None:
        play_scene(self)


def cone(stage: Stage, apex, height: float, color: str) -> list:
    apex = np.asarray(apex, dtype=float)
    bodies = []
    for sign in (1, -1):
        ring = np.array([apex + np.array([height * np.cos(a), sign * height, height * np.sin(a)]) for a in np.linspace(0, 2 * np.pi, 60)])
        bodies.append(Curve(ring, color, width=3, glow=False, opacity=0.8))
        for a in np.linspace(0, 2 * np.pi, 8, endpoint=False):
            bodies.append(Segment(apex, apex + np.array([height * np.cos(a), sign * height, height * np.sin(a)]), color, width=2, opacity=0.45))
    stage.add_body(*bodies)
    return bodies


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "28", "Correlation is not a signal")
    rule = chip('relativistic causality', cfg.GOLD, cfg.FONT["section"]).move_to(UP * 0.2)
    fit_width(rule, 13.4)
    play_in(scene, t, 1, FadeIn(rule, scale=1.04), run_time=0.9)

    # --- 1. Light cones and spacelike events -------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(rule), run_time=0.4)
    stage = Stage((0.0, 0.5, 0.0), zoom=0.92, yaw=-0.35, pitch=0.22, sway=0.04)
    stage.add_body(Grid((0, -2.4, 0), (1, 0, 0), (0, 0, 1), (-6, 6), (-3, 3), step=1.0, major=0, color=cfg.GRID, opacity=0.35))
    ex, ey = np.array([-3.0, 0.0, 0.0]), np.array([3.0, 0.4, 0.0])
    cone(stage, ex, 2.0, cfg.PHOTON)
    cone(stage, ey, 2.0, cfg.PHOTON)
    events = [Ball(ex, 0.22, cfg.WHITE, "x", label_scale=0.7), Ball(ey, 0.22, cfg.WHITE, "y", label_scale=0.7)]
    stage.add_body(*[Halo(e, cfg.GOLD, reach=3.0) for e in events], *events)
    show(scene, stage, 1.0)
    t_axis = Tag(eq("t", cfg.FONT["section"], cfg.MUTED), (-6.0, 2.4, -3.0))
    stage.add_overlay(t_axis)
    scene.play(*stage.turn(yaw=-0.15), run_time=2.4)
    cond = boxed(eq(r"|\Delta r| > c\,|\Delta t|", cfg.FONT["title"], cfg.WHITE)).move_to(DOWN * 3.2 + LEFT * 2.0)
    space = chip("spacelike", cfg.PHOTON, cfg.FONT["section"]).next_to(cond, RIGHT, buff=0.5)
    scene.play(FadeIn(cond), run_time=0.8)
    play_in(scene, t, 2, FadeIn(space), run_time=0.6)

    # --- 2. Correlation ≠ causation ----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6, FadeOut(cond), FadeOut(space))
    pair = VGroup(chip("correlation", cfg.GOLD, cfg.FONT["section"]), eq(r"\neq", cfg.FONT["title"], cfg.RED),
                  chip("causation", cfg.ENERGY, cfg.FONT["section"])).arrange(RIGHT, buff=0.5).move_to(UP * 0.2)
    play_in(scene, t, 3, LaggedStart(*[FadeIn(p, scale=1.05) for p in pair], lag_ratio=0.4), run_time=1.4)

    # --- 3. Microcausality ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(pair.animate.scale(0.75).move_to(UP * 2.9), run_time=0.6)
    comm = eq(r"[\hat{\phi}(x), \hat{\phi}(y)] = 0", cfg.FONT["title"], cfg.WHITE).move_to(LEFT * 3.4 + UP * 0.6)
    comm_tag = txt("microcausality", cfg.FONT["body"], cfg.VALID).next_to(comm, DOWN, buff=0.35)
    no_dist = txt("no controllable faster-than-light signal", cfg.FONT["small"], cfg.MUTED).next_to(comm_tag, DOWN, buff=0.25)
    corr = eq(r"\langle 0|\hat{\phi}(x)\hat{\phi}(y)|0\rangle \neq 0", cfg.FONT["section"], cfg.GOLD).move_to(RIGHT * 3.6 + UP * 0.6)
    corr_tag = txt("can still be nonzero", cfg.FONT["body"], cfg.GOLD).next_to(corr, DOWN, buff=0.35)
    scene.play(Write(comm), run_time=1.4)
    scene.play(FadeIn(comm_tag), FadeIn(no_dist), run_time=0.8)
    scene.wait(3.0)
    scene.play(Write(corr), run_time=1.4)
    play_in(scene, t, 4, FadeIn(corr_tag), run_time=0.6)

    # --- 4. The 2022 experiment ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(pair, comm, comm_tag, no_dist, corr, corr_tag)), run_time=0.5)
    exp = pm.VACUUM_EXPERIMENT_2022
    unit = 1.0 / 80.0            # screen units per femtosecond (time and light-travel distance share a scale)
    sep = exp["light_time_fs"] * unit
    dur = exp["pulse_fs"] * unit
    origin = DOWN * 0.4
    axes = VGroup(Arrow(origin + LEFT * 5.6, origin + RIGHT * 5.6, buff=0, color=cfg.MUTED, stroke_width=4),
                  Arrow(origin + DOWN * 2.6, origin + UP * 2.8, buff=0, color=cfg.MUTED, stroke_width=4))
    labels = VGroup(txt("space", cfg.FONT["small"], cfg.MUTED).next_to(axes[0], DOWN, buff=0.1).shift(RIGHT * 4.6),
                    txt("time", cfg.FONT["small"], cfg.MUTED).next_to(axes[1], LEFT, buff=0.15).shift(UP * 1.2))
    a_x, b_x = -sep / 2, sep / 2
    pulses = VGroup(*[RoundedRectangle(width=0.5, height=dur, corner_radius=0.15, stroke_color=cfg.GOLD, stroke_width=3,
                                       fill_color=cfg.GOLD, fill_opacity=0.45).move_to(origin + RIGHT * x) for x in (a_x, b_x)])
    # Light leaving the start of one sampling window reaches the other only after that window has closed.
    a_start, b_start = origin + RIGHT * a_x + DOWN * dur / 2, origin + RIGHT * b_x + DOWN * dur / 2
    lines = VGroup(DashedLine(a_start, a_start + np.array([sep, sep, 0]), color=cfg.PHOTON),
                   DashedLine(b_start, b_start + np.array([-sep, sep, 0]), color=cfg.PHOTON))
    scene.play(Create(axes), FadeIn(labels), run_time=0.6)
    scene.play(FadeIn(pulses, scale=0.8), run_time=0.8)
    p_tag = txt(f"{exp['pulse_fs']} fs pulses", cfg.FONT["body"], cfg.GOLD).move_to(UP * 2.6 + LEFT * 3.6)
    sep_arrow = DoubleArrow(origin + RIGHT * a_x + DOWN * 1.6, origin + RIGHT * b_x + DOWN * 1.6, buff=0, color=cfg.WHITE, stroke_width=4)
    sep_tag = txt(f"{exp['light_time_fs']} fs of light-travel time", cfg.FONT["body"], cfg.WHITE).next_to(sep_arrow, DOWN, buff=0.2)
    scene.play(FadeIn(p_tag), GrowFromCenter(sep_arrow), FadeIn(sep_tag), run_time=1.0)
    scene.play(Create(lines), run_time=1.0)
    short = txt("light arrives too late", cfg.FONT["small"], cfg.PHOTON).move_to(UP * 3.0 + RIGHT * 5.0)
    play_in(scene, t, 5, FadeIn(short), run_time=0.6)

    # --- 5. Verdicts ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(axes, labels, pulses, lines, p_tag, sep_arrow, sep_tag, short)), run_time=0.5)
    verdicts = VGroup(VGroup(cross_mark(0.2), txt('no faster-than-light signal', cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3),
                      VGroup(cross_mark(0.2), txt('not a Bell test', cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3),
                      VGroup(check_mark(0.24), txt("vacuum correlations detected", cfg.FONT["body"], cfg.VALID)).arrange(RIGHT, buff=0.3))
    verdicts.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(UP * 0.2)
    play_in(scene, t, 6, LaggedStart(*[FadeIn(v, shift=RIGHT * 0.2) for v in verdicts], lag_ratio=0.6), run_time=2.6)

    # --- 6. Reeh–Schlieder ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(verdicts), run_time=0.5)
    rs = chip("1961 · Reeh & Schlieder", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.0)
    region = Square(1.1, stroke_color=cfg.GOLD, stroke_width=5, fill_color=cfg.GOLD, fill_opacity=0.2).move_to(LEFT * 4.6 + DOWN * 0.2)
    region_tag = eq(r"\mathcal{O}", cfg.FONT["section"], cfg.GOLD).next_to(region, DOWN, buff=0.25)
    hilbert = Circle(radius=2.4, stroke_color=cfg.FIELD, stroke_width=4, fill_color=cfg.FIELD, fill_opacity=0.08).move_to(RIGHT * 3.4 + DOWN * 0.2)
    h_tag = eq(r"\mathcal{H}", cfg.FONT["section"], cfg.FIELD).next_to(hilbert, UP, buff=0.15).shift(RIGHT * 1.6)
    scene.play(FadeIn(rs), FadeIn(region), FadeIn(region_tag), Create(hilbert), FadeIn(h_tag), run_time=1.2)
    rng = np.random.default_rng(cfg.SEED + 28)
    spray = VGroup()
    for _ in range(240):
        r, a = 2.3 * np.sqrt(rng.uniform()), rng.uniform(0, 2 * np.pi)
        spray.add(Dot(hilbert.get_center() + r * np.array([np.cos(a), np.sin(a), 0]), radius=0.035, color=cfg.FIELD))
    act = Arrow(region.get_right(), hilbert.get_left(), buff=0.2, color=cfg.GOLD, stroke_width=6)
    act_tag = eq(r"\mathcal{A}(\mathcal{O})\,|0\rangle", cfg.FONT["body"], cfg.GOLD).next_to(act, UP, buff=0.2)
    scene.play(GrowArrow(act), FadeIn(act_tag), run_time=0.9)
    scene.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in spray], lag_ratio=0.01), run_time=2.4)
    dense = eq(r"\overline{\mathcal{A}(\mathcal{O})|0\rangle} = \mathcal{H}", cfg.FONT["section"], cfg.WHITE).move_to(DOWN * 3.3 + LEFT * 2.6)
    scene.play(Write(dense), run_time=1.4)
    safe = chip("no faster-than-light signals", cfg.VALID, cfg.FONT["small"]).move_to(DOWN * 3.3 + RIGHT * 4.0)
    scene.play(FadeIn(safe), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(region, color=cfg.WHITE, scale_factor=1.1, run_time=s)])
