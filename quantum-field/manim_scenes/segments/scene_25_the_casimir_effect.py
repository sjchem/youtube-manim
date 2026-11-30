"""Scene 25 — the Casimir effect. Casimir (1948). Two uncharged metal plates
face each other on a 3D stage, a gap a apart. Between them only a few gold
standing waves fit (n = 1, 2, 3, whole half-wavelengths); outside, a dense
crowd of modes of every wavelength. Inward arrows press on the plates and
the pressure law is boxed: F/A = −π²ħc/240a⁴, attractive. A 2D plot of
|F/A| ∝ 1/a⁴ marks a gap and half that gap; the second point stands
sixteen times higher (ratio computed by the model). Lamoreaux (1997):
a gold sphere above a plate. Finally a struck-out cartoon of particles
popping in the gap, and the boxed conclusion: the quantum electromagnetic
field plus boundaries gives real mechanical forces.
"""

from manim_scenes.common import *


class Scene25TheCasimirEffect(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "25", "The Casimir effect")
    casimir = portrait("casimir", "Hendrik Casimir", "1948", height=3.2).move_to(LEFT * 3.8)
    pred = chip('Casimir force', cfg.FIELD, cfg.FONT["section"]).move_to(RIGHT * 3.0)
    scene.play(FadeIn(casimir, shift=RIGHT * 0.2), FadeIn(pred), run_time=1.0)

    # --- 1. Two plates ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(Group(casimir, pred)), run_time=0.5)
    clock, gap = Knob(0.0), Knob(1.3)
    stage = Stage((0.0, -0.3, 0.0), zoom=1.3, yaw=-0.55, pitch=0.25, sway=0.03)
    left = Block(lambda: np.array([-gap.value - 0.08, 0, 0]), (0.16, 3.2, 3.2), cfg.METAL)
    right = Block(lambda: np.array([gap.value + 0.08, 0, 0]), (0.16, 3.2, 3.2), cfg.METAL)
    stage.add_body(left, right)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.9)
    a_tag = Tag(eq("a", cfg.FONT["section"], cfg.WHITE), lambda: (0.0, 2.1, 0.0))
    stage.add_overlay(a_tag)
    play_in(scene, t, 2, *stage.turn(yaw=-0.3), run_time=2.0)

    # --- 2. Few modes inside, all modes outside --------------------------------------------------------------------------------------
    beat(scene, t, 2)
    xs_in = np.linspace(-1.0, 1.0, 80)
    inner = []
    for n, z in zip((1, 2, 3), (-0.9, 0.0, 0.9)):
        inner.append(Curve(lambda n=n, z=z: np.column_stack([xs_in * gap.value,
                                                            0.7 * np.sin(n * np.pi * (xs_in + 1) / 2) * np.cos(2 * n * clock.value),
                                                            np.full_like(xs_in, z)]), cfg.PHOTON, width=4))
    rng = np.random.default_rng(cfg.SEED + 25)
    outer = []
    for side in (-1, 1):
        for k in range(9):
            lam = rng.uniform(0.25, 1.6)
            z = rng.uniform(-1.4, 1.4)
            y0 = rng.uniform(-1.2, 1.2)
            xs = np.linspace(0.0, 3.4, 80)
            outer.append(Curve(lambda side=side, lam=lam, z=z, y0=y0, xs=xs: np.column_stack([
                side * (gap.value + 0.25 + xs), y0 + 0.22 * np.sin(2 * np.pi * xs / lam - 3 * clock.value),
                np.full_like(xs, z)]), cfg.PHOTON, width=2.5, glow=False, opacity=0.55))
    hidden(*inner, *outer)
    stage.add_body(*inner, *outer)
    scene.play(*stage_fade(stage, outer, 1.0), run_time=1.2)
    every = txt("outside modes", cfg.FONT["body"], cfg.PHOTON).move_to(UP * 3.0 + LEFT * 3.6)
    few = txt("plate-selected modes", cfg.FONT["body"], cfg.WHITE).move_to(UP * 3.0 + RIGHT * 3.3)
    scene.play(FadeIn(every), run_time=0.6)
    play_in(scene, t, 3, *stage_fade(stage, inner, 1.0), FadeIn(few), run_time=1.2)

    # --- 3. The pressure law -------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    pushes = [Vector(lambda s=s, y=y: (s * (gap.value + 2.4), y, 1.6), lambda s=s, y=y: (s * (gap.value + 0.35), y, 1.6), cfg.ENERGY,
                     width=0.1, tip=0.3) for s in (-1, 1) for y in (-0.8, 0.8)]
    hidden(*pushes)
    stage.add_overlay(*pushes)
    scene.play(FadeOut(every), FadeOut(few), *stage_fade(stage, pushes, 1.0), stage.glide((0.0, 0.5, 0.0)), stage.zoom_to(1.0),
               run_time=1.0)
    law = eq([r"\frac{F}{A}", r"=", r"-\frac{\pi^2 \hbar c}{240\, a^4}"], cfg.FONT["section"], cfg.WHITE)
    framed = boxed(law).move_to(DOWN * 2.7)
    scene.play(Write(law), FadeIn(framed.frame), run_time=1.8)
    scene.play(gap.to(stage, 1.0), run_time=2.0)
    attract = chip('attraction', cfg.ENERGY, cfg.FONT["body"]).move_to(UP * 3.2)
    scene.play(stage.fade(a_tag, 0.0), run_time=0.3)
    play_in(scene, t, 4, FadeIn(attract), run_time=0.6)

    # --- 4. Halve the gap: ×16 --------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.5, FadeOut(attract))
    scene.play(framed.animate.scale(0.7).move_to(LEFT * 4.6 + UP * 2.6), run_time=0.4)
    axes = plot_axes((0.0, 2.2), (0, 18), x_length=7.0, y_length=4.6, at=RIGHT * 2.2 + DOWN * 0.7, x_label="a",
                     y_label=r"|F/A|")
    curve = curve_on(axes, lambda a: 1.0 / a ** 4, 0.49, 2.1, cfg.ENERGY)
    ratio = pm.casimir_ratio_halving()
    scene.play(Create(axes), Create(curve), run_time=1.0)
    first = glow_dot(axes.c2p(1.0, 1.0), cfg.WHITE, 0.1)
    second = glow_dot(axes.c2p(0.5, ratio), cfg.GOLD, 0.13)
    marks = VGroup(eq("a", cfg.FONT["body"], cfg.WHITE).next_to(axes.c2p(1.0, 0), DOWN, buff=0.15),
                   eq(r"\tfrac{a}{2}", cfg.FONT["body"], cfg.GOLD).next_to(axes.c2p(0.5, 0), DOWN, buff=0.15))
    scene.play(FadeIn(first), FadeIn(marks[0]), run_time=0.5)
    times = eq(rf"\times {qd.fixed(ratio, 0)}", 90, cfg.GOLD).move_to(LEFT * 3.4 + DOWN * 1.0)
    halve = txt("halve the gap", cfg.FONT["body"], cfg.WHITE).next_to(times, UP, buff=0.3)
    play_in(scene, t, 5, FadeIn(second, scale=2), FadeIn(marks[1]), FadeIn(halve), FadeIn(times, scale=1.3), run_time=1.0)

    # --- 5. Lamoreaux 1997 ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(axes, curve, first, second, marks, times, halve, framed)), run_time=0.5)
    lam = portrait("lamoreaux", "Steven Lamoreaux", "1997", height=2.8).move_to(LEFT * 4.2 + UP * 0.2)
    plate = Rectangle(width=4.0, height=0.3, stroke_width=0, fill_color=cfg.METAL, fill_opacity=0.9).move_to(RIGHT * 3.0 + DOWN * 1.2)
    sphere = bead(RIGHT * 3.0 + UP * 0.5, cfg.GOLD, 1.2)
    meas = chip('sphere–plate measurement', cfg.VALID, cfg.FONT["body"]).move_to(DOWN * 3.2)
    fit_width(meas, 13.0)
    scene.play(FadeIn(lam), FadeIn(plate), FadeIn(sphere), run_time=0.9)
    play_in(scene, t, 6, FadeIn(meas), run_time=0.7)

    # --- 6. Not popping particles -----------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(Group(lam, plate, sphere, meas)), run_time=0.5)
    pops = VGroup(*[VGroup(glow_dot([x, y, 0], cfg.ELECTRON, 0.08), glow_dot([x + 0.3, y, 0], cfg.POSITRON, 0.08))
                    for x, y in rng.uniform([-3.0, 0.6], [2.6, 2.6], (8, 2))])
    cartoon = txt('popping particles', cfg.FONT["body"], cfg.MUTED).move_to(UP * 0.2)
    scene.play(LaggedStart(*[FadeIn(p, scale=0.3) for p in pops], lag_ratio=0.15), FadeIn(cartoon), run_time=1.2)
    scene.play(Create(strike(cartoon)), pops.animate.set_opacity(0.15), run_time=0.7)
    real = boxed(VGroup(txt('field + boundaries', cfg.FONT["body"], cfg.PHOTON),
                        txt("= real mechanical forces", cfg.FONT["body"], cfg.VALID)).arrange(DOWN, buff=0.2), cfg.VALID)
    real.move_to(DOWN * 2.2)
    scene.play(FadeIn(real, scale=1.05), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(real, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
