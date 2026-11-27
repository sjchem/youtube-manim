"""Scene 25 — what resistance really is. V = IR and R = ρL/A. A 3D copper
wire stretches and thickens while a live R bar answers (R ∝ L/r²). These
laws describe, they don't explain: two questions. Drude's σ = ne²τ/m and the
chain "more scattering → shorter τ → lower σ → higher ρ". From copper's
measured resistivity τ comes out at 2.5×10^-14 s, and the mean free path
ℓ = v_F τ ≈ 40 nm: an electron glides past more than a hundred lattice
spacings along a long row of ions. A ball that crashes into every atom is
crossed out: what lets them slip through?
"""

from manim_scenes.common import *

D = pm.DRUDE


class Scene25Resistance(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "25", "What resistance really is")
    ohm = eq(r"V = I\,R", cfg.FONT["hero"], cfg.WHITE).move_to(LEFT * 3.4 + UP * 0.6)
    geo = eq([r"R", "=", r"\rho", r"\frac{L}{A}"], cfg.FONT["hero"], cfg.WHITE).move_to(RIGHT * 3.4 + UP * 0.6)
    paint(geo, {2: cfg.COPPER})
    scene.play(Write(ohm), run_time=1.2)
    scene.play(Write(geo), run_time=1.4)

    # --- 2. Longer resists more; thicker resists less ---------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ohm), geo.animate.scale(0.6).move_to(UP * 3.0 + RIGHT * 4.6), run_time=0.6)
    length, radius = Knob(2.0), Knob(0.45)
    stage = Stage((-1.2, -0.2, 0.0), zoom=1.15, yaw=-0.5, pitch=0.3, sway=0.02)
    wire = Drum(ORIGIN, lambda: radius.value, 1.0, cfg.COPPER, axis=(1, 0, 0), sectors=6,
                stripe=mu.mix(cfg.COPPER, cfg.WHITE, 0.3), rim=cfg.GOLD)
    wire.h = 2.0
    stage.add_body(wire)
    stage.add_updater(lambda m, dt: setattr(wire, "h", length.value))
    show(scene, stage, 0.6)
    r_bar = bar_meter(lambda: (length.value / 2.0) / (radius.value / 0.45) ** 2, 4.0, at=RIGHT * 5.4 + DOWN * 0.6, height=3.6,
                      width=0.6, color=cfg.RED, label="R")
    scene.play(FadeIn(r_bar), run_time=0.4)
    scene.play(length.to(stage, 4.0, rate_func=smooth), run_time=1.6)
    scene.play(radius.to(stage, 0.8, rate_func=smooth), run_time=1.6)
    mat = chip("ρ: a property of the material", cfg.COPPER).move_to(DOWN * 3.2 + LEFT * 1.2)
    scene.play(FadeIn(mat), run_time=0.5)

    # --- 3. Describes, doesn't explain --------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.5, FadeOut(r_bar), FadeOut(mat), FadeOut(geo))
    whys = VGroup(txt("Why does copper resist at all?", cfg.FONT["section"], cfg.WHITE),
                  txt("Why more when it's hot?", cfg.FONT["section"], cfg.HEAT)).arrange(DOWN, buff=0.6)
    scene.play(LaggedStart(*[FadeIn(w, shift=UP * 0.15) for w in whys], lag_ratio=0.5), run_time=1.6)

    # --- 4. Drude's answer ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    sigma = eq([r"\sigma", "=", r"\frac{n\,e^2\,\tau}{m_e}"], cfg.FONT["hero"], cfg.WHITE).move_to(UP * 1.4)
    tau = txt("τ: momentum-relaxation time", cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 0.8)
    fit_width(tau, 13.4)
    scene.play(FadeOut(whys), run_time=0.35)
    scene.play(Write(sigma), run_time=1.1)
    scene.play(FadeIn(tau), run_time=0.8)

    # --- 5. More scattering -> higher resistivity ---------------------------------------------------------------------
    beat(scene, t, 4)
    chain = VGroup(chip("more scattering", cfg.RED), eq(r"\to", cfg.FONT["body"], cfg.MUTED), chip("shorter τ", cfg.GOLD),
                   eq(r"\to", cfg.FONT["body"], cfg.MUTED), chip("lower σ", cfg.STATE), eq(r"\to", cfg.FONT["body"], cfg.MUTED),
                   chip("higher ρ", cfg.RED)).arrange(RIGHT, buff=0.25)
    fit_width(chain, 14.6)
    chain.move_to(DOWN * 2.6)
    scene.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.1) for c in chain], lag_ratio=0.15), run_time=1.6)

    # --- 6. tau for copper ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    solve = eq(r"\tau = \frac{m_e}{n\,e^2\,\rho}", cfg.FONT["section"], cfg.WHITE).move_to(UP * 1.8 + LEFT * 3.2)
    rho = eq(rf"\rho_{{\text{{Cu}}}} = {fx(pm.CU.resistivity * 1e8, 2)}\times10^{{-8}}\ \Omega\,\text{{m}}", cfg.FONT["body"],
             cfg.COPPER).move_to(UP * 1.8 + RIGHT * 3.4)
    scene.play(Write(solve), FadeIn(rho), run_time=1.4)
    value = eq(rf"\tau \approx {sci(D.tau, 1)}\ \text{{s}}", cfg.FONT["title"], cfg.GOLD)
    value_box = boxed(value).move_to(DOWN * 0.6)
    scene.play(Write(value), run_time=1.0)
    scene.play(Create(value_box.frame), run_time=0.5)

    # --- 7. A mean free path of more than 100 spacings -------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    mfp = eq(rf"\ell = v_F\,\tau \approx {fx(round(D.mean_free_path_nm, -1))}\ \text{{nm}}", cfg.FONT["section"], cfg.WHITE)
    mfp.move_to(UP * 2.9)
    count = int(round(D.lattice_spacings))
    spacing = 13.0 / count
    row = VGroup(*[Dot([-6.5 + k * spacing, -0.2, 0], radius=0.045, color=cfg.ION) for k in range(count + 1)])
    glide = Knob(0.0)
    e = electron_dot(LEFT * 6.5 + DOWN * 0.2 + UP * 0.25, 0.12)
    trail = live(VGroup(), lambda: Line(LEFT * 6.5 + UP * 0.05, LEFT * 6.5 + UP * 0.05 + RIGHT * 13.0 * glide.value,
                                        stroke_color=cfg.ELECTRON, stroke_width=4, stroke_opacity=0.7))
    e.add_updater(lambda m: m.move_to(LEFT * 6.5 + UP * 0.05 + RIGHT * 13.0 * glide.value))
    scene.play(Write(mfp), FadeIn(row, lag_ratio=0.01), run_time=1.2)
    scene.add(trail)
    scene.play(FadeIn(e), run_time=0.3)
    scene.play(glide.to(e, 1.0, rate_func=linear), run_time=3.0)
    spans = txt(f"more than a hundred lattice spacings ({count} a)", cfg.FONT["body"], cfg.ELECTRON).move_to(DOWN * 1.6)
    scene.play(FadeIn(spans), run_time=0.7)

    # --- 8. Not balls crashing into atoms -----------------------------------------------------------------------------------
    beat(scene, t, 7)
    e.clear_updaters()
    trail.clear_updaters()
    clear(scene, run_time=0.5)
    dense = lattice_2d(8, 4, 0.8, at=LEFT * 3.6 + DOWN * 0.2, radius=0.2)
    zig = VMobject(stroke_color=cfg.RED, stroke_width=4).set_points_as_corners(
        [LEFT * 6.6 + UP * 0.25, LEFT * 5.9 + DOWN * 0.55, LEFT * 5.2 + UP * 0.6, LEFT * 4.6 + DOWN * 0.6, LEFT * 3.8 + UP * 0.3,
         LEFT * 3.2 + DOWN * 0.7])
    scene.play(FadeIn(dense), Create(zig), run_time=1.2)
    scene.play(Create(cross_mark(0.5).move_to(LEFT * 3.4 + DOWN * 0.2)), run_time=0.5)
    slip = VGroup(txt("So what lets", cfg.FONT["title"], cfg.WHITE), txt("them slip through?", cfg.FONT["title"], cfg.QUANTUM))
    slip.arrange(DOWN, buff=0.2).move_to(RIGHT * 3.9)
    scene.play(FadeIn(slip, shift=LEFT * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [slip.animate.scale(1.05), dense.animate.set_opacity(0.6)])
