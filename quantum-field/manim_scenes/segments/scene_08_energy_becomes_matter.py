"""Scene 08 — energy becomes matter. E² = p²c² + m²c⁴ is drawn as a live
right triangle: a gold momentum leg pc, an apricot rest-energy leg mc², a
white hypotenuse E. The momentum leg shrinks to nothing and the triangle
collapses onto E = mc², boxed. An arrow turns it around: energy into rest
mass, with a green "conservation laws respected". On a 3D stage two gold
photon wave trains race in from opposite sides, meet in a flash, and an
electron (blue) and a positron (rose) fly apart: γ + γ → e⁻ + e⁺. Then the
reverse: the pair meets and two photons leave back to back. Finally a
"particles: N = 2" counter flickers 2 → 0 → 2 while a fixed-N wavefunction
ψ(x₁, x₂) is struck red, and a purple chip asks for a framework in which
the number of particles can change.
"""

from manim_scenes.common import *


class Scene08EnergyBecomesMatter(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "08", "Energy becomes matter")
    law = eq([r"E^2", r"=", r"p^2c^2", r"+", r"m^2c^4"], cfg.FONT["title"], cfg.WHITE).move_to(UP * 2.3)
    paint(law, {2: cfg.PHOTON, 4: cfg.QUARK})
    scene.play(Write(law), run_time=1.6)
    p = Knob(1.0)
    origin = LEFT * 2.6 + DOWN * 2.9
    unit = 3.6

    def tri():
        a = origin
        b = origin + RIGHT * unit * 1.5 * p.value
        c = origin + RIGHT * unit * 1.5 * p.value + UP * unit * 0.95
        legs = VGroup(Line(a, b, stroke_color=cfg.PHOTON, stroke_width=9), Line(b, c, stroke_color=cfg.QUARK, stroke_width=9),
                      Line(a, c, stroke_color=cfg.WHITE, stroke_width=9))
        tags = VGroup(eq("pc", cfg.FONT["body"], cfg.PHOTON).next_to(Line(a, b), DOWN, buff=0.2),
                      eq("mc^2", cfg.FONT["body"], cfg.QUARK).next_to(Line(b, c), RIGHT, buff=0.25),
                      eq("E", cfg.FONT["section"], cfg.WHITE).move_to((a + c) / 2 + mu.unit(np.array([-(c - a)[1], (c - a)[0], 0])) * 0.45))
        if p.value < 0.15:
            tags[0].set_opacity(0)
        return VGroup(legs, tags)

    shape = always_redraw(tri)
    scene.play(FadeIn(shape), run_time=1.0)
    play_in(scene, t, 1, Indicate(law[2], color=cfg.PHOTON), run_time=1.0)

    # --- 1. At rest ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(p.to(shape, 0.0), run_time=2.0)
    rest = boxed(eq(r"E = mc^2", 96, cfg.WHITE)).move_to(RIGHT * 3.6 + DOWN * 0.6)
    rest_tag = txt("a particle at rest", cfg.FONT["small"], cfg.MUTED).next_to(rest, DOWN, buff=0.3)
    play_in(scene, t, 2, FadeIn(rest, scale=1.08), FadeIn(rest_tag), run_time=1.0)

    # --- 2. Read it backwards ----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.remove(shape)
    scene.play(FadeOut(law), FadeOut(rest_tag), run_time=0.4)
    scene.play(rest.animate.move_to(UP * 1.6), run_time=0.5)
    flow = VGroup(chip("energy", cfg.ENERGY, cfg.FONT["section"]), Arrow(LEFT, RIGHT, color=cfg.WHITE, stroke_width=8),
                  chip('new particles', cfg.QUARK, cfg.FONT["body"])).arrange(RIGHT, buff=0.35).move_to(DOWN * 0.6)
    scene.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in flow], lag_ratio=0.4), run_time=1.6)
    rules = chip("conservation laws respected", cfg.VALID, cfg.FONT["body"]).move_to(DOWN * 2.4)
    play_in(scene, t, 3, FadeIn(rules), run_time=0.7)

    # --- 3. Pair production in 3D --------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(rest, flow, rules)), run_time=0.5)
    clock, s1, s2 = Knob(0.0), Knob(0.0), Knob(0.0)
    stage = Stage((0.0, -0.5, 0.0), zoom=1.2, yaw=-0.35, pitch=0.28, sway=0.03)
    floor(stage, y=-1.8, reach=6.5, opacity=0.25)

    def incoming(sign: float):
        def pts():
            head_x = sign * (6.0 - 6.0 * s1.value)
            return wiggle_points((head_x + sign * 2.2, 0, 0), (head_x, 0, 0), amp=0.4, waves=4,
                                 phase=10 * clock.value, normal=(0, 1, 0))
        return pts

    photons_in = [Curve(incoming(-1.0), cfg.PHOTON, width=7), Curve(incoming(1.0), cfg.PHOTON, width=7)]
    e_minus = Ball(lambda: np.array([-1, 0.5, 0.6]) * 3.2 * s2.value, 0.55, cfg.ELECTRON, "e⁻")
    e_plus = Ball(lambda: np.array([1, 0.2, -0.6]) * 3.2 * s2.value, 0.55, cfg.POSITRON, "e⁺")
    flash = Ball((0, 0, 0), 0.5, cfg.WHITE)
    flash_halo = Halo(flash, cfg.GOLD, reach=3.0, peak=0.4)
    stage.add_body(*photons_in, e_minus, e_plus, flash_halo, flash)
    hidden(e_minus, e_plus, flash, flash_halo)
    drive(stage, clock, 1.0)
    show(scene, stage, 0.6)
    react = eq(r"\gamma + \gamma \to e^- + e^+", cfg.FONT["title"], cfg.WHITE).move_to(UP * 2.9)
    scene.play(s1.to(stage, 1.0, rate_func=rate_functions.ease_in_quad), FadeIn(react), run_time=1.8)
    scene.play(*stage_fade(stage, photons_in, 0.0), stage.fade(flash, 1.0), stage.fade(flash_halo, 1.0), run_time=0.3)
    scene.play(stage.fade(flash, 0.0), stage.fade(flash_halo, 0.0), stage.fade(e_minus, 1.0), stage.fade(e_plus, 1.0),
               s2.to(stage, 1.0), run_time=1.6)

    # --- 4. Annihilation -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    out = [Curve(lambda sign=sign: wiggle_points(np.array([sign, 0.2, -0.3]) * (0.2 + 5.0 * s1.value),
                                                 np.array([sign, 0.2, -0.3]) * (2.4 + 5.0 * s1.value), amp=0.4, waves=4,
                                                 phase=10 * clock.value), cfg.PHOTON, width=7) for sign in (1.0, -1.0)]
    stage.add_body(*out)
    hidden(*out)
    s1.value = 0.0
    react2 = eq(r"e^- + e^+ \to \gamma + \gamma", cfg.FONT["title"], cfg.WHITE).move_to(UP * 2.9)
    scene.play(s2.to(stage, 0.0, rate_func=rate_functions.ease_in_quad), fade_through(react, react2), run_time=1.4)
    scene.play(stage.fade(e_minus, 0.0), stage.fade(e_plus, 0.0), stage.fade(flash, 1.0), stage.fade(flash_halo, 1.0),
               run_time=0.3)
    play_in(scene, t, 5, stage.fade(flash, 0.0), stage.fade(flash_halo, 0.0), *stage_fade(stage, out, 1.0),
            s1.to(stage, 0.8), run_time=1.6)

    # --- 5. A fixed number of particles breaks -----------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.6, FadeOut(react2))
    wf = eq(r"\psi(x_1, x_2)", 90, cfg.FIELD).move_to(LEFT * 3.4 + UP * 1.2)
    fixed = chip('fixed particle number', cfg.MUTED, cfg.FONT["small"]).next_to(wf, DOWN, buff=0.4)
    scene.play(Write(wf), FadeIn(fixed), run_time=1.2)
    count = Integer(2, font_size=140, color=cfg.WHITE).move_to(RIGHT * 3.6 + UP * 1.0)
    n_tag = eq("N =", 80, cfg.MUTED).next_to(count, LEFT, buff=0.3)
    scene.play(FadeIn(count), FadeIn(n_tag), run_time=0.6)
    for value in (0, 2, 0, 2, 0, 2):
        scene.wait(0.8)
        count.set_value(value)
        count.set_color(cfg.RED if value == 0 else cfg.WHITE)
        scene.play(Indicate(count, color=cfg.RED if value == 0 else cfg.WHITE, scale_factor=1.15), run_time=0.5)
    scene.play(Create(strike(wf)), run_time=0.6)
    need = boxed(txt('variable particle number', cfg.FONT["body"], cfg.FIELD), cfg.FIELD)
    fit_width(need, 13.6)
    need.move_to(DOWN * 2.6)
    scene.play(FadeIn(need, scale=1.05), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(need, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
