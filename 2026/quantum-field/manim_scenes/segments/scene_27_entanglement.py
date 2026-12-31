"""Scene 27 — entanglement. Two panels, A and B, each with a spin of
undecided direction (a slowly turning grey arrow). The singlet state writes
itself, and a red ≠ shows it is not a product of separate states. Seeded
measurement rounds (from the model) fill a tally: A comes out up or down at
random, B always the opposite. Then a 3D vacuum field sheet with two
glowing patches, x and y; a dashed arc links them as G(x, y) = ⟨0|φ̂(x)φ̂(y)|0⟩
writes itself. The correlation function computed for the lattice field is
plotted against distance — high nearby, fading smoothly, never cut off —
with a chip: ⟨φ⟩ = 0 but ⟨φφ⟩ ≠ 0. The scene closes on "the vacuum's
structure reaches across space".
"""

from manim_scenes.common import *


class Scene27Entanglement(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "27", "Entanglement")
    clock = Knob(0.0)
    holder = VGroup()
    scene.add(holder)
    drive(holder, clock, 1.0)
    boxes = VGroup()
    for name, x in (("A", -3.6), ("B", 3.6)):
        box = panel(3.4, 3.4, cfg.MUTED).move_to([x, -0.2, 0])
        label = txt(name, cfg.FONT["section"], cfg.WHITE).next_to(box, UP, buff=0.2)
        boxes.add(VGroup(box, label))
    spins = VGroup(*[always_redraw(lambda x=x, s=s: Arrow([x, -0.2, 0] - 0.9 * np.array([np.sin(s * clock.value), np.cos(s * clock.value), 0]),
                                                          [x, -0.2, 0] + 0.9 * np.array([np.sin(s * clock.value), np.cos(s * clock.value), 0]),
                                                          buff=0, color=cfg.MUTED, stroke_width=8))
                     for x, s in ((-3.6, 0.9), (3.6, -0.7))])
    scene.play(FadeIn(boxes), FadeIn(spins), run_time=1.0)
    alone = txt('independent states', cfg.FONT["body"], cfg.MUTED).move_to(DOWN * 3.2)
    play_in(scene, t, 1, FadeIn(alone), run_time=0.7)

    # --- 1. The singlet ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    singlet = eq(r"|\Psi\rangle = \frac{1}{\sqrt{2}}\Big(|{\uparrow}_A{\downarrow}_B\rangle - |{\downarrow}_A{\uparrow}_B\rangle\Big)",
                 cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 2.8)
    scene.play(FadeOut(alone), run_time=0.3)
    scene.play(Write(singlet), run_time=1.5)
    scene.wait(1.0)
    product = eq(r"\neq\ |\psi_A\rangle \otimes |\psi_B\rangle", cfg.FONT["section"], cfg.RED).move_to(UP * 2.9)
    play_in(scene, t, 2, FadeIn(product, shift=DOWN * 0.15), run_time=0.8)

    # --- 2. Always opposite ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    for s in spins:
        s.clear_updaters()
    scene.play(FadeOut(VGroup(spins, product, singlet)), run_time=0.5)
    outcomes = pm.singlet_outcomes(6, cfg.SEED + 27)
    rows = VGroup()
    for k, (a, b) in enumerate(outcomes):
        dx = -1.3 + 0.52 * k
        row = VGroup(eq(r"\uparrow" if a > 0 else r"\downarrow", cfg.FONT["body"], cfg.ELECTRON).move_to([-3.6 + dx, -0.2, 0]),
                     eq(r"\uparrow" if b > 0 else r"\downarrow", cfg.FONT["body"], cfg.POSITRON).move_to([3.6 + dx, -0.2, 0]))
        rows.add(row)
    for row in rows:
        scene.play(FadeIn(row, shift=DOWN * 0.15), run_time=0.45)
        scene.wait(0.35)
    opposite = chip('same axis: opposite', cfg.VALID, cfg.FONT["body"]).move_to(DOWN * 3.2)
    fit_width(opposite, 13.4)
    play_in(scene, t, 3, FadeIn(opposite), run_time=0.7)

    # --- 3. Fields can be entangled across space -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(boxes, rows, opposite)), run_time=0.5)
    clock2 = Knob(0.0)
    stage = Stage((0.0, -0.6, 0.0), zoom=1.0, yaw=-0.3, pitch=0.45, sway=0.03)
    field_sheet(stage, lambda x, z: calm(x, z, clock2.value, 0.1), cfg.FIELD, span_z=2.4)
    px, py = (-2.6, 0.05, 0.4), (2.6, 0.05, -0.2)
    patches = [Disc(p, 0.8, cfg.GOLD, opacity=0.35, soft=True) for p in (px, py)]
    stage.add_body(*patches)
    drive(stage, clock2, 1.0)
    show(scene, stage, 0.8)
    region = txt('vacuum entanglement', cfg.FONT["body"], cfg.WHITE).move_to(UP * 3.0)
    play_in(scene, t, 4, FadeIn(region), run_time=0.8)

    # --- 4. The correlation function --------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    tags = [Tag(eq("x", cfg.FONT["section"], cfg.GOLD), (px[0], 1.0, px[2])), Tag(eq("y", cfg.FONT["section"], cfg.GOLD), (py[0], 1.0, py[2]))]
    arc = Curve(np.array([[px[0] + (py[0] - px[0]) * s, 0.2 + 1.6 * np.sin(np.pi * s), px[2] + (py[2] - px[2]) * s] for s in np.linspace(0, 1, 50)]),
                cfg.GOLD, width=3, dashed=True)
    hidden(*tags, arc)
    stage.add_overlay(*tags)
    stage.add_body(arc)
    scene.play(*stage_fade(stage, tags, 1.0), stage.fade(arc, 1.0), FadeOut(region), run_time=1.0)
    g_eq = eq(r"G(x,y) = \langle 0|\hat{\phi}(x)\,\hat{\phi}(y)|0\rangle", cfg.FONT["section"], cfg.WHITE).move_to(DOWN * 3.3)
    play_in(scene, t, 5, Write(g_eq), run_time=1.6)

    # --- 5. Computed: it fades with distance, not abruptly ---------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.5)
    scene.play(g_eq.animate.move_to(UP * 2.9), run_time=0.4)
    r = np.arange(0, 31)
    g = pm.VACUUM_FIELD.correlation(r)
    gn = g / g[0]
    axes = plot_axes((0, 31), (0, 1.1), x_length=9.0, y_length=4.2, at=DOWN * 0.7 + LEFT * 1.4, x_label=r"|x-y|", y_label="G")
    dots = VGroup(*[Dot(axes.c2p(ri, gi), radius=0.07, color=cfg.GOLD) for ri, gi in zip(r, gn)])
    line = curve_on(axes, lambda x: float(np.interp(x, r, gn)), 0, 30, cfg.GOLD, width=4)
    scene.play(Create(axes), run_time=0.6)
    scene.play(LaggedStart(*[FadeIn(d, scale=0.4) for d in dots], lag_ratio=0.05), Create(line), run_time=2.4)
    note = VGroup(eq(r"\langle\hat{\phi}\rangle = 0", cfg.FONT["body"], cfg.WHITE),
                  eq(r"\langle\hat{\phi}\hat{\phi}\rangle \neq 0", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.3)
    note.move_to(RIGHT * 5.0 + UP * 0.4)
    model = txt('free-field chain · model', cfg.FONT["tiny"], cfg.MUTED).next_to(note, DOWN, buff=0.5)
    scene.play(FadeIn(note), FadeIn(model), run_time=0.8)
    play_in(scene, t, 6, Indicate(line, color=cfg.WHITE, scale_factor=1.0), run_time=1.6)

    # --- 6. Not independent regions -----------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    reach = boxed(txt('spatial correlations', cfg.FONT["body"], cfg.WHITE), cfg.GOLD).move_to(UP * 2.9)
    fit_width(reach, 13.6)
    scene.play(FadeOut(g_eq), run_time=0.3)
    scene.play(FadeIn(reach, scale=1.04), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(line, color=cfg.WHITE, scale_factor=1.0, run_time=s)])
