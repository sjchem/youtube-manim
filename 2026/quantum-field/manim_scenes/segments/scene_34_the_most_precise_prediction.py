"""Scene 34 — the most precise prediction. "Interaction strength depends on
the energy scale." α = e²/4πε₀ħc is computed to 1/137.036 at low energy;
a bare charge sits inside a cloud of oriented virtual pairs that screen it,
and a live 1/α readout falls from 137 to the quoted ≈ 128 near the Z mass
as a probe pushes inside the cloud — electromagnetism strengthens at short
distance. Then the strong coupling α_s(Q), computed at one loop with five
flavours (α_s(M_Z) ≈ 0.118), falls along a log energy axis: asymptotic
freedom (1973, Gross, Wilczek, Politzer), with "nearly free up close" and
"confined in protons" chips. A 3D spinning electron with its magnetic
moment arrow; Dirac's g = 2. Schwinger's α/2π computed ≈ 0.00116. The 2023
value of g/2 types itself digit by digit, and "0.13 parts per trillion"
and "≈ 1 part in a trillion" close the scene, with the caveat that α must
be measured independently.
"""

from manim_scenes.common import *


class Scene34TheMostPrecisePrediction(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "34", "The most precise prediction")
    lead = txt('scale-dependent coupling', cfg.FONT["section"], cfg.WHITE).move_to(UP * 0.2)
    fit_width(lead, 13.4)
    play_in(scene, t, 1, FadeIn(lead, shift=UP * 0.15), run_time=0.9)

    # --- 1. α runs: screening -----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(lead), run_time=0.4)
    alpha = eq(rf"\alpha = \frac{{e^2}}{{4\pi\varepsilon_0\hbar c}} \approx \frac{{1}}{{{qd.fixed(1 / pm.fine_structure(), 3)}}}",
               cfg.FONT["section"], cfg.WHITE).move_to(UP * 2.7 + LEFT * 2.4)
    scene.play(Write(alpha), run_time=1.8)
    centre = LEFT * 3.4 + DOWN * 1.0
    core = VGroup(bead(centre, cfg.ELECTRON, 0.3, glow=1.0), charge_sign("-", centre, 0.14, cfg.BG))
    rng = np.random.default_rng(cfg.SEED + 34)
    cloud = VGroup()
    for _ in range(26):
        r, a = rng.uniform(0.8, 2.3), rng.uniform(0, 2 * np.pi)
        d = np.array([np.cos(a), np.sin(a), 0])
        p = centre + r * d
        cloud.add(VGroup(bead(p - d * 0.12, cfg.POSITRON, 0.08), bead(p + d * 0.12, cfg.ELECTRON, 0.08)))
    probe = Knob(3.2)
    marker = always_redraw(lambda: VGroup(DashedVMobject(Circle(radius=probe.value, stroke_color=cfg.GOLD, stroke_width=3).move_to(centre),
                                                          num_dashes=40)))
    inv = always_redraw(lambda: eq(rf"1/\alpha \approx {int(round(np.interp(probe.value, [0.5, 3.2], [pm.ALPHA_MZ_INVERSE, 1 / pm.fine_structure()])))}",
                                   cfg.FONT["section"], cfg.GOLD).move_to(RIGHT * 3.6 + UP * 0.2))
    scene.play(FadeIn(core), LaggedStart(*[FadeIn(c, scale=0.5) for c in cloud], lag_ratio=0.03), run_time=1.6)
    pairs_tag = txt('charge screening', cfg.FONT["small"], cfg.MUTED).move_to(LEFT * 3.4 + DOWN * 3.1)
    scene.add(marker, inv)
    scene.play(FadeIn(pairs_tag), run_time=0.6)
    scene.play(probe.to(marker, 0.5), run_time=3.0)
    zmass = txt('near Z mass · measured', cfg.FONT["small"], cfg.MUTED).next_to(inv, DOWN, buff=0.3)
    stronger = chip("stronger at short distances", cfg.VALID, cfg.FONT["body"]).move_to(RIGHT * 3.6 + DOWN * 1.8)
    play_in(scene, t, 2, FadeIn(zmass), FadeIn(stronger), run_time=0.8)

    # --- 2. Asymptotic freedom -----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    for m in (marker, inv):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(alpha, core, cloud, marker, inv, pairs_tag, zmass, stronger)), run_time=0.5)
    lo, hi = 0.0, 3.0      # log10 of Q in GeV
    axes = plot_axes((lo, hi), (0, 0.32), x_length=8.4, y_length=4.4, at=LEFT * 1.6 + DOWN * 0.5, x_label=r"\log_{10} Q\,(\mathrm{GeV})",
                     y_label=r"\alpha_s", y_color=cfg.GLUON, x_ticks=(0, 1, 2, 3))
    curve = curve_on(axes, lambda lq: float(pm.alpha_s_one_loop(10 ** max(lq, 0.3))), 0.3, 3.0, cfg.GLUON)
    scene.play(Create(axes), run_time=0.8)
    scene.play(Create(curve), run_time=2.0)
    zpoint = glow_dot(axes.c2p(np.log10(pm.M_Z_GEV), float(pm.alpha_s_one_loop(pm.M_Z_GEV))), cfg.WHITE, 0.1)
    ztag = eq(rf"\alpha_s(M_Z) \approx {qd.fixed(float(pm.alpha_s_one_loop(pm.M_Z_GEV)), 3)}", cfg.FONT["body"], cfg.WHITE)
    ztag.next_to(zpoint, DOWN, buff=0.35).shift(LEFT * 0.6)
    scene.play(FadeIn(zpoint), FadeIn(ztag), run_time=0.7)
    af = VGroup(result_label("asymptotic freedom", cfg.GLUON, cfg.FONT["body"]),
                txt('1973 · asymptotic freedom', cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.3)
    af.move_to(RIGHT * 4.6 + UP * 2.8)
    fit_width(af, 5.6)
    af.move_to(RIGHT * 4.4 + UP * 2.8)
    scene.play(FadeIn(af), run_time=0.8)
    chips = VGroup(chip("nearly free up close", cfg.GLUON, cfg.FONT["small"]), chip("confined in protons", cfg.QUARK, cfg.FONT["small"]))
    chips.arrange(DOWN, buff=0.3).move_to(RIGHT * 5.4 + UP * 0.7)
    model = txt("one-loop model", cfg.FONT["tiny"], cfg.MUTED).next_to(axes, DOWN, buff=0.1).shift(RIGHT * 3.0)
    play_in(scene, t, 3, LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in chips], lag_ratio=0.5), FadeIn(model), run_time=1.6)

    # --- 3. The electron's magnetism: g = 2 ----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(axes, curve, zpoint, ztag, af, chips, model)), run_time=0.5)
    clock = Knob(0.0)
    stage = Stage((-3.6, -0.3, 0.0), zoom=1.0, yaw=0.0, pitch=0.35, sway=0.03)
    ball = Ball((0, 0, 0), 1.0, cfg.ELECTRON, "e⁻")
    band = Curve(lambda: np.array([[1.05 * np.cos(a + 2 * clock.value), 0.0, 1.05 * np.sin(a + 2 * clock.value)]
                                   for a in np.linspace(0, 1.6 * np.pi, 40)]), cfg.WHITE, width=4)
    moment = Vector(lambda: (0.0, 1.1, 0.0), lambda: (0.25 * np.cos(0.8 * clock.value), 3.0, 0.25 * np.sin(0.8 * clock.value)), cfg.GOLD,
                    width=0.12, tip=0.36)
    stage.add_body(Halo(ball, cfg.ELECTRON, reach=2.0), ball, band)
    stage.add_overlay(moment)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.8)
    dirac_g = VGroup(txt("Dirac:", cfg.FONT["body"], cfg.MUTED), eq(r"g = 2", cfg.FONT["title"], cfg.WHITE)).arrange(RIGHT, buff=0.4)
    dirac_g.move_to(RIGHT * 3.2 + UP * 1.8)
    play_in(scene, t, 4, FadeIn(dirac_g), run_time=0.8)

    # --- 4. Schwinger's correction ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    anomaly = eq(r"a_e = \frac{g - 2}{2}", cfg.FONT["section"], cfg.WHITE).move_to(RIGHT * 3.2 + UP * 0.4)
    schw = eq(rf"a_e^{{(1)}} = \frac{{\alpha}}{{2\pi}} \approx {qd.fixed(pm.schwinger_term(), 5)}", cfg.FONT["section"], cfg.GOLD)
    schw.move_to(RIGHT * 3.2 + DOWN * 1.35)
    year = chip("1948 · Schwinger", cfg.GOLD, cfg.FONT["small"]).move_to(RIGHT * 3.2 + DOWN * 2.8)
    scene.play(Write(anomaly), run_time=1.2)
    scene.play(Write(schw), FadeIn(year), run_time=1.6)

    # --- 5. The 2023 measurement ---------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.6, FadeOut(VGroup(dirac_g, anomaly, schw, year)))
    digits = pm.G_HALF_2023
    head_eq = eq(r"\frac{g}{2} =", cfg.FONT["title"], cfg.WHITE)
    chars = VGroup(*[Text(ch, font="DejaVu Sans Mono", font_size=64, color=cfg.GOLD, weight=BOLD) for ch in digits])
    chars.arrange(RIGHT, buff=0.06)
    for member in chars.get_family():
        member._tile_label = True   # one number typed digit by digit: tight spacing is intended
    unc = Text("(13)", font="DejaVu Sans Mono", font_size=48, color=cfg.MUTED)
    line = VGroup(head_eq, chars, unc).arrange(RIGHT, buff=0.3)
    fit_width(line, 14.0)
    line.move_to(UP * 0.6)
    unc.align_to(chars, DOWN)
    measured = chip("2023 measurement", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 2.7)
    scene.play(FadeIn(measured), FadeIn(head_eq), run_time=0.6)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in chars], lag_ratio=0.12), run_time=3.2)
    scene.play(FadeIn(unc), run_time=0.4)
    ppt = result_label(f"{qd.fixed(pm.g_half_relative_ppt(), 2)} parts per trillion", cfg.GOLD, cfg.FONT["section"]).move_to(DOWN * 1.4)
    play_in(scene, t, 6, FadeIn(ppt, scale=1.05), run_time=0.8)

    # --- 6. Theory meets experiment ---------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    caveat = txt('independent α input', cfg.FONT["small"], cfg.MUTED).move_to(DOWN * 2.25)
    fit_width(caveat, 13.0)
    scene.play(FadeIn(caveat), run_time=0.7)
    scene.wait(1.8)
    trillion = boxed(txt("agreement ≈ 1 in 10¹²", cfg.FONT["body"], cfg.VALID), cfg.VALID).move_to(DOWN * 3.1)
    fit_width(trillion, 13.8)
    scene.play(FadeIn(trillion, scale=1.04), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(chars, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
