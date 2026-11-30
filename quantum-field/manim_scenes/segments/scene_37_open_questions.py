"""Scene 37 — is there something beneath quantum fields? Three green
chips (matter, the vacuum, interactions) and a purple "the final theory?".
A schematic tilted double-well potential (from the model) draws itself; a
ball rests in the higher valley — the false vacuum — jiggles, then fades
through the barrier along a dashed tunnelling arrow and reappears in the
lower, true vacuum. Chips: metastable depending on masses and high-energy
physics; lifetime vastly longer than the universe; not a threat. Then the
cosmological constant on a powers-of-ten axis: the observed dark-energy
density (~10⁻⁹ J/m³, green) and a naive Planck-cutoff estimate (red),
computed ≈ 10¹¹⁴, with a brace of "~120 orders of magnitude". Einstein's
field equation over a 3D gravity-well mesh; the Planck length √(ħG/c³)
computed ≈ 1.6×10⁻³⁵ m on a length ladder (1 m, atom, proton, Planck).
The Yang–Mills mass gap: an energy spectrum with a gap above the vacuum and
a Clay Millennium Prize chip. Five research directions orbit a purple "?";
"no established theory of quantum gravity"; "Modern physics doesn't yet know."
"""

from manim_scenes.common import *


class Scene37OpenQuestions(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "37", "Open questions")
    wins = VGroup(chip("matter", cfg.VALID, cfg.FONT["body"]), chip("the vacuum", cfg.VALID, cfg.FONT["body"]),
                  chip("interactions", cfg.VALID, cfg.FONT["body"])).arrange(RIGHT, buff=0.6).move_to(UP * 0.8)
    scene.play(LaggedStart(*[FadeIn(w, shift=UP * 0.15) for w in wins], lag_ratio=0.4), run_time=1.6)
    scene.wait(2.0)
    final = result_label("the final theory?", cfg.FIELD, cfg.FONT["title"]).move_to(DOWN * 1.2)
    play_in(scene, t, 1, FadeIn(final, scale=1.05), run_time=0.9)

    # --- 1. A false vacuum ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(wins), FadeOut(final), run_time=0.5)
    axes = plot_axes((-2.0, 2.0), (-1.0, 2.2), x_length=10.0, y_length=5.4, at=DOWN * 0.5, x_label=r"\phi", y_label="V")
    pot = curve_on(axes, lambda p: float(pm.false_vacuum(p)), -1.62, 1.72, cfg.HIGGS, width=7)
    scene.play(Create(axes), Create(pot), run_time=1.6)
    phis = np.linspace(-2, 2, 4001)
    V = pm.false_vacuum(phis)
    left_min = phis[phis < 0][np.argmin(V[phis < 0])]
    right_min = phis[phis > 0][np.argmin(V[phis > 0])]
    ball = bead(axes.c2p(left_min, float(pm.false_vacuum(left_min))) + UP * 0.28, cfg.WHITE, 0.26, glow=0.8)
    labels = VGroup(txt("false vacuum", cfg.FONT["body"], cfg.ORANGE).next_to(axes.c2p(left_min, float(pm.false_vacuum(left_min))), DOWN, buff=0.75),
                    txt("true vacuum", cfg.FONT["body"], cfg.VALID).next_to(axes.c2p(right_min, float(pm.false_vacuum(right_min))), DOWN, buff=0.75))
    scene.play(FadeIn(ball, scale=0.5), FadeIn(labels[0]), run_time=0.8)
    scene.play(ball.animate.shift(RIGHT * 0.25), rate_func=lambda a: np.sin(4 * np.pi * a) * (1 - a), run_time=2.4)
    tunnel = CurvedArrow(axes.c2p(left_min + 0.2, float(pm.false_vacuum(left_min)) + 0.2), axes.c2p(right_min - 0.2, float(pm.false_vacuum(right_min)) + 0.2),
                         angle=-0.6, color=cfg.FIELD, stroke_width=5)
    tunnel = DashedVMobject(tunnel, num_dashes=24)
    t_tag = txt("quantum tunnelling", cfg.FONT["body"], cfg.FIELD).move_to(UP * 2.9 + RIGHT * 3.2)
    scene.play(Create(tunnel), FadeIn(t_tag), run_time=1.2)
    target = axes.c2p(right_min, float(pm.false_vacuum(right_min))) + UP * 0.28
    arrived = bead(target, cfg.WHITE, 0.26, glow=0.8)
    scene.play(FadeOut(ball), run_time=0.6)
    scene.play(FadeIn(arrived, scale=0.5), FadeIn(labels[1]), run_time=1.2)

    # --- 2. Our vacuum: metastable? -------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(axes, pot, arrived, labels, tunnel, t_tag)), run_time=0.5)
    facts = VGroup(chip('Higgs vacuum: metastable?', cfg.HIGGS, cfg.FONT["body"]),
                   chip('parameter-dependent', cfg.MUTED, cfg.FONT["small"]),
                   chip('lifetime ≫ cosmic age', cfg.CYAN, cfg.FONT["small"]),
                   chip('open question', cfg.VALID, cfg.FONT["body"])).arrange(DOWN, buff=0.4)
    fit_width(facts, 13.4)
    facts.move_to(DOWN * 0.1)
    for f in facts:
        scene.play(FadeIn(f, shift=UP * 0.15), run_time=0.7)
        scene.wait(2.2)

    # --- 3. The cosmological constant -----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(facts), run_time=0.5)
    rho = eq(r"\rho_{\text{vac}} \sim \tfrac{1}{2}\int \frac{d^3k}{(2\pi)^3}\,\hbar\omega_{\mathbf{k}}", cfg.FONT["section"], cfg.WHITE)
    rho.move_to(UP * 2.7)
    scene.play(Write(rho), run_time=1.6)
    axis = log_axis(-12, 120, length=13.0, at=DOWN * 0.6, tick_every=24, label_size=36)
    unit = txt("J/m³", cfg.FONT["small"], cfg.MUTED).next_to(axis, RIGHT, buff=0.15).shift(UP * 0.3)
    unit.move_to([6.7, -1.5, 0])
    scene.play(FadeIn(axis), FadeIn(unit), run_time=0.8)
    obs_x = axis.x_of(pm.DARK_ENERGY_J_M3)
    est_x = axis.x_of(pm.planck_energy_density())
    obs = VGroup(glow_dot([obs_x, axis.y, 0], cfg.VALID, 0.16), txt("observed", cfg.FONT["body"], cfg.VALID).move_to([obs_x + 0.6, axis.y + 1.0, 0]))
    est = VGroup(glow_dot([est_x, axis.y, 0], cfg.RED, 0.16), txt("naive estimate", cfg.FONT["body"], cfg.RED).move_to([est_x - 0.6, axis.y + 1.0, 0]))
    scene.play(FadeIn(obs, scale=0.6), run_time=0.7)
    scene.wait(2.4)
    scene.play(FadeIn(est, scale=0.6), run_time=0.7)
    span = BraceBetweenPoints([obs_x, axis.y - 0.9, 0], [est_x, axis.y - 0.9, 0], DOWN, color=cfg.FIELD)
    orders = txt(f"~{int(round(pm.cosmological_mismatch_orders(), -1))} orders of magnitude", cfg.FONT["section"], cfg.FIELD)
    orders.next_to(span, DOWN, buff=0.2)
    scene.play(GrowFromCenter(span), FadeIn(orders), run_time=1.0)
    caveat = txt('cutoff-dependent estimate', cfg.FONT["small"], cfg.MUTED).move_to(DOWN * 3.45)
    play_in(scene, t, 4, FadeIn(caveat), run_time=0.6)

    # --- 4. Gravity and the Planck length ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    clock = Knob(0.0)
    stage = Stage((3.6, -0.8, 0.0), zoom=0.8, yaw=-0.3, pitch=0.5, sway=0.03)
    field_sheet(stage, lambda x, z: -1.6 / np.sqrt(1 + 0.6 * (x * x + z * z)) + calm(x, z, clock.value, 0.03), cfg.CYAN, span_x=4.0,
                span_z=4.0, nx=30, nz=30, heat_scale=1.6, glow=False)
    mass_ball = Ball((0, -1.1, 0), 0.5, cfg.GOLD)
    stage.add_body(mass_ball)
    drive(stage, clock, 1.0)
    efe = eq(r"G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}", cfg.FONT["section"], cfg.WHITE).move_to(UP * 2.8 + LEFT * 2.6)
    show(scene, stage, 0.8, Write(efe))
    geo = txt('spacetime curvature', cfg.FONT["small"], cfg.CYAN).next_to(efe, DOWN, buff=0.3)
    scene.play(FadeIn(geo), run_time=0.6)
    scene.wait(2.6)
    lp = eq(rf"l_P = \sqrt{{\frac{{\hbar G}}{{c^3}}}} \approx {qd.sci_tex(pm.planck_length(), 1)}\ \mathrm{{m}}", cfg.FONT["section"], cfg.GOLD)
    lp.move_to(LEFT * 3.4)
    fit_width(lp, 7.4)
    scene.play(Write(lp), run_time=1.6)
    ladder_items = VGroup(*[VGroup(eq(rf"10^{{{p}}}\,\mathrm{{m}}", cfg.FONT["small"], color), txt(name, cfg.FONT["small"], color)).arrange(RIGHT, buff=0.25)
                            for p, name, color in ((0, "you", cfg.WHITE), (-10, "atom", cfg.CYAN), (-15, "proton", cfg.QUARK),
                                                   (-35, "Planck length", cfg.GOLD))]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    ladder_items.move_to(LEFT * 3.6 + DOWN * 2.3)
    play_in(scene, t, 5, LaggedStart(*[FadeIn(i, shift=RIGHT * 0.2) for i in ladder_items], lag_ratio=0.3), run_time=1.6)

    # --- 5. Unfinished mathematics -------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.5, FadeOut(VGroup(efe, geo, lp, ladder_items)))
    ym = result_label('Yang–Mills mass gap', cfg.GLUON, cfg.FONT["section"]).move_to(UP * 2.7)
    levels = VGroup(Line(LEFT * 1.6, RIGHT * 1.6, stroke_color=cfg.WHITE, stroke_width=6).move_to(DOWN * 2.2),
                    *[Line(LEFT * 1.6, RIGHT * 1.6, stroke_color=cfg.GLUON, stroke_width=4).move_to(UP * y) for y in (-0.2, 0.3, 0.7, 1.0, 1.2)])
    gap = BraceBetweenPoints([1.9, -2.2, 0], [1.9, -0.2, 0], RIGHT, color=cfg.GOLD)
    gap_tag = eq(r"\Delta > 0", cfg.FONT["section"], cfg.GOLD).next_to(gap, RIGHT, buff=0.2)
    vac_tag = txt("vacuum", cfg.FONT["small"], cfg.MUTED).next_to(levels[0], LEFT, buff=0.3)
    clay = chip('Millennium Prize Problem', cfg.GOLD, cfg.FONT["body"]).move_to(LEFT * 4.2 + DOWN * 0.6)
    fit_width(clay, 6.4)
    scene.play(FadeIn(ym), FadeIn(levels), FadeIn(vac_tag), run_time=1.0)
    scene.play(GrowFromCenter(gap), FadeIn(gap_tag), FadeIn(clay), run_time=1.0)

    # --- 6. What could be deeper ------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(ym, levels, gap, gap_tag, vac_tag, clay)), run_time=0.5)
    centre = DOWN * 0.2
    ask = txt("?", 150, cfg.FIELD).move_to(centre)
    ideas = ["string theory", "loop quantum gravity", "holography", "emergent spacetime", "quantum information"]
    chips = VGroup()
    for k, name in enumerate(ideas):
        a = np.pi / 2 + 2 * np.pi * k / len(ideas)
        c = chip(name, cfg.CYAN, cfg.FONT["small"]).move_to(centre + np.array([5.0 * np.cos(a), 2.6 * np.sin(a), 0]))
        chips.add(c)
    scene.play(FadeIn(ask, scale=1.3), LaggedStart(*[FadeIn(c, scale=0.8) for c in chips], lag_ratio=0.25), run_time=2.4)
    none = txt('quantum gravity: unresolved', cfg.FONT["body"], cfg.MUTED).move_to(DOWN * 3.1)
    scene.play(FadeIn(none), run_time=0.7)
    scene.wait(2.4)
    unknown = boxed(txt('still unknown', cfg.FONT["section"], cfg.FIELD), cfg.FIELD).move_to(centre)
    fit_width(unknown, 7.6)
    unknown.move_to(centre)
    scene.play(FadeOut(ask), chips.animate.set_opacity(0.25), run_time=0.4)
    scene.play(FadeIn(unknown, scale=1.05), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(unknown, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
