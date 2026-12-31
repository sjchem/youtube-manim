"""Scene 20 — the Higgs field. A puzzle: a long gold photon line reaches
across the frame while a cyan W line dies out within a short range — "as if
heavy". Three medallions (Brout, Englert, Higgs, 1964) and "and others".
The potential V(H) writes itself, then rises in 3D as a magenta polar mesh
shaped like the punt of a wine bottle, turning slowly. A ball balanced on
the central hump rolls off and settles in the trough; a gold ring marks the
trough with v ≈ 246 GeV (computed from the Fermi constant). The Yukawa
relation m_f = y_f v/√2 is followed by a log-scale bar chart of couplings
computed from measured masses: the top quark near 1, the electron near
3×10⁻⁶. W and Z tiles light up "massive", the photon stays "massless". A
struck-out syrup picture gives way to the boxed statement that the mass
terms in the equations change.
"""

from manim_scenes.common import *


class Scene20TheHiggsField(Scene):
    def construct(self) -> None:
        play_scene(self)


def hat_mesh(stage: Stage, depth: float = 1.4, rmax: float = 1.45, scale: float = 2.6) -> Mesh:
    rs = np.linspace(0.0, rmax, 22)
    th = np.linspace(0, 2 * np.pi, 49)
    R, T = np.meshgrid(rs, th)
    V = pm.mexican_hat(R, 1.0, depth) / depth * 1.3
    grid = np.stack([scale * R * np.cos(T), V, scale * R * np.sin(T)], axis=-1)
    heat = np.clip(1 - np.abs(R - 1.0) / 0.6, 0, 1)
    mesh = Mesh(grid, cfg.HIGGS, heat=heat, hot=cfg.GOLD, width=2.0, opacity=0.75, glow=True)
    stage.add_body(mesh)
    return mesh


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "20", "The Higgs field")
    ph = photon_line(LEFT * 6.2 + UP * 1.0, RIGHT * 6.2 + UP * 1.0, cfg.PHOTON, waves=18)
    xs = np.linspace(-6.2, -1.2, 200)
    w_line = VMobject(stroke_color=cfg.CYAN, stroke_width=5).set_points_smoothly(
        [np.array([x, -1.0 + 0.2 * np.exp(-(x + 6.2) / 1.1) * np.sin(9 * (x + 6.2)), 0]) for x in xs])
    w_fade = VGroup(*[w_line.copy().set_stroke(opacity=1.0)])
    labels = VGroup(txt("photon: massless, long range", cfg.FONT["body"], cfg.PHOTON).move_to(UP * 2.0 + LEFT * 1.4),
                    txt('W, Z: short range', cfg.FONT["body"], cfg.CYAN).move_to(DOWN * 2.0 + LEFT * 1.4))
    scene.play(Create(ph), FadeIn(labels[0]), run_time=1.6)
    scene.play(Create(w_fade), FadeIn(labels[1]), run_time=1.6)
    demand = chip("symmetry demands: massless", cfg.RED, cfg.FONT["body"]).move_to(RIGHT * 3.8 + DOWN * 1.0)
    heavy = chip("as if heavy", cfg.GOLD, cfg.FONT["body"]).move_to(RIGHT * 3.8 + DOWN * 3.0)
    scene.play(FadeIn(demand), run_time=0.7)
    play_in(scene, t, 1, FadeIn(heavy), run_time=0.7)

    # --- 1. 1964 ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(ph, w_fade, labels, demand, heavy)), run_time=0.5)
    trio = Group(portrait("brout", "Robert Brout", "1964", height=2.6), portrait("englert", "François Englert", "1964", height=2.6),
                 portrait("higgs", "Peter Higgs", "1964", height=2.6)).arrange(RIGHT, buff=0.9).move_to(UP * 0.4)
    others = txt("and others", cfg.FONT["body"], cfg.MUTED).move_to(DOWN * 2.4)
    scene.play(LaggedStart(*[FadeIn(card, shift=UP * 0.2) for card in trio], lag_ratio=0.35), run_time=2.0)
    scalar = chip("a new scalar field", cfg.HIGGS, cfg.FONT["body"]).move_to(DOWN * 3.4)
    play_in(scene, t, 2, FadeIn(others), FadeIn(scalar), run_time=0.8)

    # --- 2. The potential: a wine-bottle shape -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(Group(trio, others, scalar)), run_time=0.5)
    pot = eq([r"V(H)", r"=", r"-\mu^2 H^\dagger H", r"+", r"\lambda (H^\dagger H)^2"], cfg.FONT["title"], cfg.WHITE)
    paint(pot, {0: cfg.HIGGS})
    pot.move_to(UP * 3.0)
    scene.play(Write(pot), run_time=1.6)
    roll, angle = Knob(0.0), 0.7
    stage = Stage((0.0, -0.2, 0.0), zoom=1.2, yaw=0.0, pitch=0.42, spin=0.18, sway=0.02)
    hat_mesh(stage)

    def ball_pos() -> np.ndarray:
        r = 0.02 + 0.98 * mu.smoothstep(roll.value)
        h = pm.mexican_hat(np.array(r), 1.0, 1.4) / 1.4 * 1.3
        return np.array([2.6 * r * np.cos(angle), float(h) + 0.32, 2.6 * r * np.sin(angle)])

    ball = Ball(ball_pos, 0.3, cfg.WHITE)
    stage.add_body(Halo(ball, cfg.HIGGS, reach=2.4), ball)
    show(scene, stage, 1.2)
    bottle = txt('potential energy', cfg.FONT["body"], cfg.MUTED).move_to(DOWN * 3.1)
    play_in(scene, t, 3, FadeIn(bottle), run_time=0.8)

    # --- 3. Settling in the trough: v -------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    centre_tag = txt('unstable center', cfg.FONT["body"], cfg.RED).move_to(DOWN * 3.1)
    scene.play(fade_through(bottle, centre_tag), run_time=0.8)
    scene.play(roll.to(stage, 1.0, rate_func=rate_functions.ease_in_out_sine), run_time=3.0)
    ring = Curve(np.array([[2.6 * np.cos(a), float(pm.mexican_hat(np.array(1.0), 1.0, 1.4)) / 1.4 * 1.3 + 0.02, 2.6 * np.sin(a)]
                           for a in np.linspace(0, 2 * np.pi, 80)]), cfg.GOLD, width=6)
    hidden(ring)
    stage.add_body(ring)
    vev = boxed(eq(rf"v \approx {qd.fixed(round(pm.higgs_vev()), 0)}\ \mathrm{{GeV}}", cfg.FONT["title"], cfg.WHITE)).move_to(RIGHT * 4.6 + DOWN * 2.6)
    play_in(scene, t, 4, stage.fade(ring, 1.0), FadeOut(centre_tag), FadeIn(vev), run_time=1.0)

    # --- 4. Yukawa couplings -------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.5, FadeOut(pot))
    scene.play(vev.animate.scale(0.75).move_to(RIGHT * 5.0 + UP * 3.0), run_time=0.4)
    yuk = eq([r"m_f", r"=", r"\frac{y_f\, v}{\sqrt{2}}"], cfg.FONT["title"], cfg.WHITE).move_to(LEFT * 3.0 + UP * 2.9)
    paint(yuk, {0: cfg.QUARK})
    scene.play(Write(yuk), run_time=1.2)
    order = ["electron", "up", "down", "muon", "tau", "bottom", "top"]
    ys = [pm.yukawa(pm.FERMION_MASSES_GEV[n]) for n in order]
    heights = [np.log10(y) + 6.2 for y in ys]
    chart = bar_chart(heights, order, [cfg.ELECTRON, cfg.QUARK, cfg.QUARK, cfg.ELECTRON, cfg.ELECTRON, cfg.QUARK, cfg.QUARK],
                      at=DOWN * 0.9, width=12.0, height=4.0, top=6.4, bar_width=1.0, name_size=30)
    chart.tops = VGroup(*[eq(qd.sci_tex(y, 0) if y < 0.01 else qd.fixed(y, 2), cfg.FONT["tiny"], cfg.WHITE)
                          .next_to(bar, UP, buff=0.12) for y, bar in zip(ys, chart.bars)])
    chart.add(chart.tops)
    axis_tag = txt("coupling y (log scale)", cfg.FONT["small"], cfg.MUTED).move_to(LEFT * 3.0 + UP * 1.6)
    scene.play(Create(chart.base), FadeIn(chart.names), FadeIn(axis_tag), run_time=0.6)
    scene.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in chart.bars], lag_ratio=0.15), run_time=2.4)
    scene.play(FadeIn(chart.tops), run_time=0.6)
    play_in(scene, t, 5, Indicate(chart.bars[-1], color=cfg.GOLD), run_time=1.0)

    # --- 5. W and Z gain mass; the photon does not ------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(chart, axis_tag, yuk, vev)), run_time=0.5)
    bosons = VGroup(tile("W^\\pm", "W", cfg.CYAN), tile("Z^0", "Z", cfg.CYAN), tile(r"\gamma", "photon", cfg.PHOTON)).arrange(RIGHT, buff=0.8)
    bosons.move_to(UP * 0.4)
    tags = VGroup(chip("massive", cfg.GOLD, cfg.FONT["small"]).next_to(bosons[0], DOWN, buff=0.3),
                  chip("massive", cfg.GOLD, cfg.FONT["small"]).next_to(bosons[1], DOWN, buff=0.3),
                  chip("massless", cfg.MUTED, cfg.FONT["small"]).next_to(bosons[2], DOWN, buff=0.3))
    scene.play(LaggedStart(*[FadeIn(b, scale=0.85) for b in bosons], lag_ratio=0.3), run_time=1.2)
    play_in(scene, t, 6, FadeIn(tags), Indicate(VGroup(bosons[0], bosons[1]), color=cfg.GOLD), run_time=1.2)

    # --- 6. Not a syrup -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(bosons, tags)), run_time=0.5)
    syrup = txt('frictional drag', cfg.FONT["body"], cfg.MUTED).move_to(UP * 1.4)
    scene.play(FadeIn(syrup), run_time=0.6)
    scene.play(Create(strike(syrup)), run_time=0.6)
    right = boxed(VGroup(txt("no friction:", cfg.FONT["body"], cfg.WHITE),
                         txt('mass terms', cfg.FONT["body"], cfg.HIGGS)).arrange(DOWN, buff=0.2),
                  cfg.HIGGS).move_to(DOWN * 1.2)
    scene.play(FadeIn(right, scale=1.05), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(right, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
