"""Sequence 17 — the metric. The flat interval returns in white, then the
general form ds² = g_μν dx^μ dx^ν with g_μν in cyan, and the flat metric as a
4×4 grid of cells (diag(−1, 1, 1, 1), the time cell cyan, the space cells
teal). The clock lattice: one node is singled out and a small clock and a
teal ruler appear at it, "a ruler and a clock at every event". Three chips:
distances, time along a worldline, and which directions light can go (a gold
light cone). A mass is switched on: the clocks nearest it slow and turn
purple, and two clock faces, near (purple) and far (cyan), tick at the
lattice's computed rates. Caution: a flat plane drawn with polar
coordinates, ds² = dr² + r² dθ²; its metric changes with r, yet the plane is
flat ("changing numbers ≠ curvature"). A closing chain: matter and energy →
geometry → paths.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene17Metric(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "17")

    # --- 0. The flat interval ------------------------------------------------------------------------------
    flat = eq(["ds^2", "=", "-c^2 dt^2", "+", "dx^2", "+", "dy^2", "+", "dz^2"], cfg.FONT["section"]).move_to(UP * 0.4)
    paint(flat, {2: cfg.SPACETIME, 4: cfg.MEASURE, 6: cfg.MEASURE, 8: cfg.MEASURE})
    scene.play(Write(flat), run_time=2.2)
    play_in(scene, t, 1, Indicate(flat[2], color=cfg.GOLD), run_time=1.2)

    # --- 1. In general: the metric tensor ----------------------------------------------------------------------
    beat(scene, t, 1)
    general = eq(["ds^2", "=", r"g_{\mu\nu}", r"\,dx^\mu dx^\nu"], cfg.FONT["title"]).move_to(UP * 2.3)
    paint(general, {2: cfg.GEOMETRY})
    scene.play(FadeOut(flat, shift=UP * 0.2), FadeIn(general, shift=UP * 0.2), run_time=1.2)
    T, S, O = cfg.SPACETIME, cfg.MEASURE, cfg.GRID
    cells = matrix_cells([["-1", "0", "0", "0"], ["0", "1", "0", "0"], ["0", "0", "1", "0"], ["0", "0", "0", "1"]],
                         [[T, O, O, O], [O, S, O, O], [O, O, S, O], [O, O, O, S]], cell=1.0, at=DOWN * 1.0)
    name = txt("metric tensor", cfg.FONT["body"], cfg.GEOMETRY).next_to(cells, RIGHT, buff=0.6)
    scene.play(LaggedStart(*[FadeIn(c, scale=0.9) for c in cells], lag_ratio=0.05), run_time=1.8)
    play_in(scene, t, 2, FadeIn(name, shift=LEFT * 0.2), run_time=0.8)

    # --- 2. A ruler and a clock at every event ----------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(general, cells, name)), run_time=0.7)
    stage = Stage(UP * 0.5 + LEFT * 2.8, zoom=0.88, yaw=0.5, pitch=0.42, sway=0.03)
    lattice = ClockLattice(mass=0.0)
    stage.add_body(lattice)
    node = np.array([2.0, 1.0, 1.0])
    marker = Ball(node, 0.12, cfg.GOLD)
    marker.bias = 30.0
    stage.add_body(marker)
    show(scene, stage, 1.0)
    kit_clock = Knob(0.0)
    drive(stage, kit_clock, 1.0)
    face = clock_face(RIGHT * 4.8 + UP * 1.4, 0.75, cfg.SPACETIME, lambda: 1.4 * kit_clock.value)
    rule = VGroup(Line(LEFT * 1.0, RIGHT * 1.0, stroke_color=cfg.MEASURE, stroke_width=7),
                  *[Line([x, -0.12, 0], [x, 0.12, 0], stroke_color=cfg.MEASURE, stroke_width=4)
                    for x in np.linspace(-1.0, 1.0, 5)]).move_to(RIGHT * 4.8 + DOWN * 0.3)
    link = always_redraw(lambda: dashed_path(stage.screen_point(node) + RIGHT * 0.15, face.get_left() + LEFT * 0.1,
                                             cfg.GOLD))
    kit = txt("at every event", cfg.FONT["small"], cfg.WHITE).move_to(RIGHT * 4.8 + DOWN * 1.2)
    scene.add(link)
    scene.play(FadeIn(face), FadeIn(rule), FadeIn(kit), run_time=1.0)
    play_in(scene, t, 3, *stage.turn(yaw=0.7), run_time=4.0)

    # --- 3. Distances, durations, light directions -----------------------------------------------------------
    beat(scene, t, 3)
    link.clear_updaters()
    face.hand.clear_updaters()
    scene.play(FadeOut(VGroup(face, rule, kit, link)), stage.fade(marker, 0.0), run_time=0.6)
    what = VGroup(chip("distances", cfg.MEASURE, cfg.FONT["body"]), chip("time along a worldline", cfg.SPACETIME,
                                                                       cfg.FONT["body"]),
                  chip("where light can go", cfg.LIGHT, cfg.FONT["body"])).arrange(DOWN, buff=0.5)
    what.move_to(RIGHT * 4.6 + UP * 0.6)
    fit_width(what, 6.0)
    for w in what:
        scene.play(FadeIn(w, shift=LEFT * 0.2), run_time=0.7)
        scene.wait(1.6)
    play_in(scene, t, 4, *stage.turn(yaw=0.9), run_time=1.6)

    # --- 4. Near a mass the metric varies ------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(what), run_time=0.5)
    mass = lattice_mass(stage, (0.0, 0.0, 0.0), 0.01, cfg.STAR_SURFACE, glow=0.7)
    scene.play(set_attr(stage, mass.ball, "radius", 0.42), set_attr(stage, lattice, "mass", 1.0, rate_func=smooth),
               run_time=2.4)
    near_rate = float(lattice.rates(np.array([[0.75, 0.0, 0.0]]))[0])
    far_rate = float(lattice.rates(np.array([[3.0, 2.0, 3.0]]))[0])
    tick = Knob(0.0)
    drive(stage, tick, 1.0)
    near = clock_face(RIGHT * 3.6 + UP * 0.8, 0.8, cfg.NEAR_CLOCK, lambda: 2.0 * near_rate * tick.value, label="near")
    far = clock_face(RIGHT * 5.8 + UP * 0.8, 0.8, cfg.FAR_CLOCK, lambda: 2.0 * far_rate * tick.value, label="far")
    scene.play(FadeIn(near), FadeIn(far), run_time=0.8)
    play_in(scene, t, 5, *stage.turn(yaw=1.1), run_time=3.0)

    # --- 5. Caution: polar coordinates on a flat plane --------------------------------------------------------
    beat(scene, t, 5)
    for f in (near, far):
        f.hand.clear_updaters()
    hide(scene, stage, 0.7, FadeOut(near), FadeOut(far))
    rings = VGroup(*[Circle(radius=r, stroke_color=cfg.SPACETIME, stroke_width=3, stroke_opacity=0.7)
                     for r in np.arange(0.5, 3.01, 0.5)])
    spokes = VGroup(*[Line(ORIGIN, 3.0 * np.array([np.cos(a), np.sin(a), 0]), stroke_color=cfg.SPACETIME,
                           stroke_width=3, stroke_opacity=0.7) for a in np.linspace(0, 2 * np.pi, 16, endpoint=False)])
    polar = VGroup(rings, spokes).move_to(LEFT * 3.6 + UP * 0.2)
    polar_eq = eq(["ds^2", "=", "dr^2", "+", "r^2", r"\,d\theta^2"], cfg.FONT["section"]).move_to(RIGHT * 3.4 + UP * 1.4)
    paint(polar_eq, {4: cfg.GOLD})
    still_flat = chip("still a flat plane", cfg.WHITE, cfg.FONT["body"]).move_to(RIGHT * 3.4 + DOWN * 0.3)
    scene.play(Create(rings), Create(spokes), run_time=1.6)
    scene.play(Write(polar_eq), run_time=1.4)
    scene.play(Indicate(polar_eq[4], color=cfg.GOLD), run_time=1.0)
    scene.play(FadeIn(still_flat, shift=UP * 0.15), run_time=0.8)
    caution = boxed(txt("changing numbers ≠ curvature", cfg.FONT["body"], cfg.GOLD)).move_to(RIGHT * 3.4 + DOWN * 2.0)
    fit_width(caution, 7.4)
    play_in(scene, t, 6, FadeIn(caution, scale=1.04), run_time=0.8)

    # --- 6. The challenge: matter and energy decide the geometry --------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(polar, polar_eq, still_flat, caution)), run_time=0.7)
    chain = VGroup(chip("matter & energy", cfg.MATTER, cfg.FONT["body"]), eq(r"\rightarrow", cfg.FONT["body"], cfg.MUTED),
                   chip("geometry", cfg.GEOMETRY, cfg.FONT["body"]), eq(r"\rightarrow", cfg.FONT["body"], cfg.MUTED),
                   chip("paths", cfg.WHITE, cfg.FONT["body"])).arrange(RIGHT, buff=0.35).move_to(UP * 0.4)
    fit_width(chain, 13.8)
    scene.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in chain], lag_ratio=0.3), run_time=2.4)
    rule_q = txt("what is the rule?", cfg.FONT["section"], cfg.GOLD).move_to(DOWN * 1.6)
    scene.play(FadeIn(rule_q, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(chain[2], color=cfg.WHITE, scale_factor=1.05, run_time=s)])
