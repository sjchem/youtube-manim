"""Scene 16 — why band gaps appear. A row of ion cores with the periodic
potential V(x) dipping at each one; V(r + R) = V(r) with R drawn as one
lattice step. A purple travelling wave slides across the lattice. When its
wavelength fits (λ = 2a) it becomes two standing waves, drawn as |ψ|²: one
piles charge on the ions (blue, lower energy), the other between them (gold,
higher energy). The computed nearly-free-electron E(k) curve: the free
parabola (dashed) splits at k = ±π/a and a red gap opens; E_g = E_C − E_V
marked on it. Then a Bloch-like state spreads over a dozen atoms (a hopping
ball is crossed out), and a half-filled band asks which states are full.
"""

from manim_scenes.common import *

A = 1.3        # screen units per lattice spacing
ROW_Y = -2.0
V1 = 2.0       # potential strength for the E(k) figure (schematic: a strong lattice makes the gap visible)


class Scene16Gaps(Scene):
    def construct(self) -> None:
        play_scene(self)


def potential(x: float) -> float:
    """Screen y of V(x): dips at every ion (x = k A)."""
    return 0.3 - 1.1 * np.cos(np.pi * x / A) ** 8


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "16", "Why band gaps appear")
    row = lattice_2d(11, 1, A, at=[0, ROW_Y, 0], radius=0.22)
    pot = wave_curve(potential, -6.6, 6.6, cfg.MUTED, y0=0.0, width=4, glow=False)
    v_lab = eq("V(x)", cfg.FONT["section"], cfg.MUTED).move_to([-5.6, 1.1, 0])
    scene.play(FadeIn(row), Create(pot), FadeIn(v_lab), run_time=1.4)
    law = eq(r"V(\mathbf r + \mathbf R) = V(\mathbf r)", cfg.FONT["section"], cfg.WHITE).move_to(UP * 2.6)
    step = VGroup(Arrow([0, ROW_Y - 0.55, 0], [A, ROW_Y - 0.55, 0], buff=0, color=cfg.GOLD, stroke_width=5),
                  eq(r"\mathbf R", cfg.FONT["body"], cfg.GOLD).move_to([A / 2, ROW_Y - 1.05, 0]))
    scene.play(Write(law), run_time=1.4)
    scene.play(FadeIn(step), run_time=0.7)

    # --- 2. A travelling wave scatters off every row ------------------------------------------------------------------
    beat(scene, t, 1)
    phase = Knob(0.0)
    travel = live(VGroup(), lambda: wave_curve(lambda x: np.cos(1.7 * x - phase.value), -6.6, 6.6, cfg.QUANTUM, y0=-0.6,
                                               scale_y=0.7, width=5))
    drive(travel, phase, 3.0)
    scene.play(FadeOut(step), FadeIn(travel), run_time=0.8)
    reflect = caption("each row of atoms reflects a little", cfg.QUANTUM)
    scene.play(FadeIn(reflect), run_time=0.6)

    # --- 3. Two standing waves ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    travel.clear_updaters()
    on_ions = wave_curve(lambda x: pm.standing_waves(x / A)[0], -6.6, 6.6, cfg.ELECTRON, y0=-1.4, scale_y=0.8, width=5)
    between = wave_curve(lambda x: pm.standing_waves(x / A)[1], -6.6, 6.6, cfg.GOLD, y0=-1.4, scale_y=0.8, width=5)
    fit = eq(r"\lambda = 2a", cfg.FONT["section"], cfg.QUANTUM).move_to(RIGHT * 4.6 + UP * 2.6)
    scene.play(FadeOut(travel), FadeOut(reflect), FadeOut(pot), FadeOut(v_lab), law.animate.move_to(LEFT * 3.0 + UP * 2.6),
               FadeIn(fit), run_time=0.8)
    scene.play(Create(on_ions), Create(between), run_time=1.6)
    psi2 = eq(r"|\psi|^2", cfg.FONT["section"], cfg.WHITE).move_to([-5.9, 1.0, 0])
    scene.play(FadeIn(psi2), run_time=0.5)

    # --- 4. On the ions: lower. Between: higher. ---------------------------------------------------------------------------
    beat(scene, t, 3)
    lower = txt("on the ions: energy drops", cfg.FONT["body"], cfg.ELECTRON).move_to(DOWN * 3.3 + LEFT * 3.4)
    higher = txt("between: energy rises", cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 3.3 + RIGHT * 3.4)
    scene.play(FadeIn(lower), Indicate(on_ions, color=cfg.WHITE, scale_factor=1.02), run_time=1.0)
    scene.play(FadeIn(higher), Indicate(between, color=cfg.WHITE, scale_factor=1.02), run_time=1.0)

    # --- 5. E(k): the gap opens ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    axes = plot_axes((-2 * PI, 2 * PI), (0, 42), x_length=10.5, y_length=5.6, at=DOWN * 0.3, x_label="k", y_label="E")
    free = curve_on(axes, lambda k: k ** 2, -2 * PI, 2 * PI, cfg.MUTED, width=3, glow=False)
    free_d = DashedVMobject(free.core, num_dashes=60)
    ks = np.linspace(-PI, PI, 241)
    bands = pm.nearly_free_bands(ks, V1=V1)
    low_pts = [axes.c2p(k, e) for k, e in zip(ks, bands[:, 0])]
    up_right = [axes.c2p(k + 2 * PI, e) for k, e in zip(ks[ks <= 0], bands[ks <= 0, 1])]
    up_left = [axes.c2p(k - 2 * PI, e) for k, e in zip(ks[ks >= 0], bands[ks >= 0, 1])]
    curves = VGroup(*[VMobject(stroke_color=cfg.STATE, stroke_width=6).set_points_smoothly(p) for p in (low_pts, up_right, up_left)])
    edges = VGroup(*[DashedLine(axes.c2p(s * PI, 0), axes.c2p(s * PI, 40), dash_length=0.12, stroke_color=cfg.MUTED,
                                stroke_width=2) for s in (-1, 1)])
    edge_labels = VGroup(eq(r"-\tfrac{\pi}{a}", cfg.FONT["small"], cfg.MUTED).next_to(axes.c2p(-PI, 0), DOWN, buff=0.15),
                         eq(r"\tfrac{\pi}{a}", cfg.FONT["small"], cfg.MUTED).next_to(axes.c2p(PI, 0), DOWN, buff=0.15))
    scene.play(FadeIn(axes), Create(free_d), FadeIn(edges), FadeIn(edge_labels), run_time=1.0)
    scene.play(Create(curves), FadeOut(free_d), run_time=1.6)
    e_v = float(pm.nearly_free_bands(np.array([PI]), V1=V1)[0, 0])
    e_c = float(pm.nearly_free_bands(np.array([PI]), V1=V1)[0, 1])
    gap = Rectangle(width=axes.c2p(2 * PI, 0)[0] - axes.c2p(-2 * PI, 0)[0], height=axes.c2p(0, e_c)[1] - axes.c2p(0, e_v)[1],
                    stroke_width=0, fill_color=cfg.RED, fill_opacity=0.22)
    gap.move_to([axes.c2p(0, 0)[0], (axes.c2p(0, e_c)[1] + axes.c2p(0, e_v)[1]) / 2, 0])
    gap_lab = txt("band gap", cfg.FONT["body"], cfg.RED).move_to([axes.c2p(-1.45 * PI, 0)[0], gap.get_center()[1], 0])
    scene.play(FadeIn(gap), FadeIn(gap_lab), run_time=0.8)

    # --- 6. E_g = E_C - E_V ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    eg = eq(r"E_g = E_C - E_V", cfg.FONT["section"], cfg.WHITE).move_to(UP * 3.15 + LEFT * 3.8)
    marks = VGroup(glow_dot(axes.c2p(PI, e_c), cfg.STATE, 0.11), glow_dot(axes.c2p(PI, e_v), cfg.ELECTRON, 0.11),
                   eq("E_C", cfg.FONT["small"], cfg.STATE).next_to(axes.c2p(PI, e_c), RIGHT, buff=0.3).shift(UP * 0.2),
                   eq("E_V", cfg.FONT["small"], cfg.ELECTRON).next_to(axes.c2p(PI, e_v), RIGHT, buff=0.3).shift(DOWN * 0.2))
    scene.play(Write(eg), FadeIn(marks), run_time=1.4)
    schematic = chip("schematic: strong lattice", cfg.MUTED, cfg.FONT["tiny"]).move_to(DOWN * 3.7 + RIGHT * 5.4)
    scene.play(FadeIn(schematic), run_time=0.5)

    # --- 7. Gaps shape a solid's properties ----------------------------------------------------------------------------------
    beat(scene, t, 6)
    shape = chip("electrical and optical properties", cfg.GOLD, cfg.FONT["small"]).move_to(UP * 3.15 + RIGHT * 4.3)
    scene.play(FadeIn(shape, shift=DOWN * 0.1), run_time=0.7)

    # --- 8. A state shared by many atoms -------------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    row2 = lattice_2d(12, 1, 1.05, at=DOWN * 0.8, radius=0.22)
    ph = Knob(0.0)
    bloch = live(VGroup(), lambda: wave_curve(lambda x: np.cos(2.0 * x - ph.value) * (0.65 + 0.35 * np.cos(2 * PI * x / 1.05 + PI))
                                              * np.exp(-(x / 5.0) ** 4), -6.4, 6.4, cfg.QUANTUM, y0=-0.8, scale_y=1.4, width=6))
    drive(bloch, ph, 1.6)
    scene.play(FadeIn(row2), FadeIn(bloch), run_time=1.0)
    shared = caption("one state, spread over many atoms", cfg.QUANTUM)
    scene.play(FadeIn(shared), run_time=0.7)
    hop = VGroup(bead(UP * 2.6 + LEFT * 1.6, cfg.ELECTRON, 0.2),
                 ArcBetweenPoints(UP * 2.6 + LEFT * 1.6, UP * 2.6 + RIGHT * 0.2, angle=-PI / 2, stroke_color=cfg.MUTED,
                                  stroke_width=4),
                 bead(UP * 2.6 + RIGHT * 0.2, cfg.ELECTRON, 0.2).set_opacity(0.4))
    hop_label = txt("a ball hopping?", cfg.FONT["body"], cfg.RED).next_to(hop, RIGHT, buff=0.5)
    scene.play(FadeIn(hop), FadeIn(hop_label), run_time=0.8)
    scene.play(Create(strike(VGroup(hop, hop_label))), run_time=0.6)
    scene.wait(1.2)
    assign = txt("its state can't be assigned to one atom", cfg.FONT["body"], cfg.WHITE).move_to(UP * 1.4)
    scene.play(FadeIn(assign), run_time=0.7)

    # --- 9. Which states are filled? -------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    bloch.clear_updaters()
    clear(scene, run_time=0.5)
    box = band_box(-2.2, 1.6, -2.0, 2.0, fill=0.5)
    filled = txt("filled?", cfg.FONT["section"], cfg.ELECTRON).next_to(box.occupied, LEFT, buff=0.5)
    empty = txt("empty?", cfg.FONT["section"], cfg.STATE).next_to(box.outline, RIGHT, buff=0.5).shift(UP * 0.9)
    scene.play(FadeIn(box), run_time=0.7)
    scene.play(FadeIn(filled), FadeIn(empty), run_time=0.7)
    finish(scene, t, fill=lambda s: [box.occupied.animate.set_fill(opacity=0.9)])
