"""Scene 30 — fields. The 3D circuit from the opening returns, switch
closed, bulb lit. Circuit theory names a potential difference and a current
but not where the energy goes (a question mark hangs in the space around the
wires). Maxwell's two stars: a charge with radial gold E arrows and a wire
seen end-on with teal B loops; a jiggled charge sends out expanding ripples
at a finite speed. c = 1/√(μ0ε0) is computed from the two constants and
lands on the speed of light. Radio, light and circuit signals share one
strip of waves.
"""

from manim_scenes.common import *


class Scene30Fields(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "30", "Fields")
    stage = Stage((0.0, -0.4, 0.0), zoom=1.22, yaw=-0.2, pitch=0.55, sway=0.03)
    circuit = Circuit3D(stage)
    circuit.closed.value = 1.0
    circuit.glow_ball.presence = 1.0
    circuit.halo.presence = 1.0
    show(scene, stage, 1.0)
    scene.play(*stage.turn(yaw=0.0), run_time=1.6)

    # --- 2. Circuit theory leaves a gap --------------------------------------------------------------------------------
    beat(scene, t, 1)
    theory = VGroup(chip("potential difference", cfg.VOLTAGE), eq(r"\to", cfg.FONT["body"], cfg.MUTED), chip("current", cfg.CURRENT))
    theory.arrange(RIGHT, buff=0.3).move_to(UP * 3.0)
    scene.play(FadeIn(theory), run_time=0.8)
    where = result_label("but where does the energy travel?", cfg.ENERGY, cfg.FONT["section"]).move_to(DOWN * 3.3)
    marks = VGroup(*[txt("?", cfg.FONT["title"], cfg.ENERGY).move_to(p) for p in (LEFT * 2.4 + UP * 0.9, RIGHT * 1.6 + UP * 1.3,
                                                                                 DOWN * 0.6)])
    scene.play(FadeIn(where), LaggedStart(*[FadeIn(m, scale=1.4) for m in marks], lag_ratio=0.3), run_time=1.4)

    # --- 3. Maxwell: E and B ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.5, FadeOut(theory), FadeOut(where), FadeOut(marks))
    maxwell = portrait("maxwell", "James Clerk Maxwell", "1860s", height=2.8).move_to(LEFT * 5.4 + UP * 1.0)
    charge = VGroup(halo(0.7, cfg.POSITIVE, 5, 0.25), Circle(radius=0.3, stroke_width=0, fill_color=cfg.POSITIVE, fill_opacity=1),
                    charge_sign("+", size=0.15, color=cfg.BG)).move_to(LEFT * 0.8 + UP * 0.6)
    rays = VGroup(*[field_arrow(charge.get_center() + 0.5 * np.array([np.cos(a), np.sin(a), 0]),
                                charge.get_center() + 1.7 * np.array([np.cos(a), np.sin(a), 0]), cfg.E_FIELD, width=0.06,
                                tip_len=0.22) for a in np.linspace(0, 2 * PI, 12, endpoint=False)])
    wire_c = RIGHT * 4.0 + UP * 0.6
    wire = VGroup(Circle(radius=0.28, stroke_color=cfg.COPPER, stroke_width=4, fill_color=cfg.COPPER, fill_opacity=0.9),
                  Dot(radius=0.07, color=cfg.CURRENT)).move_to(wire_c)
    loops = VGroup(*[b_loop(wire_c, r, cfg.B_FIELD) for r in (0.75, 1.25, 1.75)])
    labels = VGroup(eq(r"\vec E", cfg.FONT["title"], cfg.E_FIELD).next_to(charge, UP, buff=1.25),
                    eq(r"\vec B", cfg.FONT["title"], cfg.B_FIELD).next_to(wire, UP, buff=1.6))
    scene.play(FadeIn(maxwell, shift=RIGHT * 0.2), FadeIn(charge), run_time=0.7)
    scene.play(LaggedStart(*[a.grow_in() for a in rays], lag_ratio=0.05), FadeIn(labels[0]), run_time=1.0)
    scene.play(FadeIn(wire), LaggedStart(*[Create(l) for l in loops], lag_ratio=0.3), FadeIn(labels[1]), run_time=1.2)

    # --- 4. Changes spread at a finite speed ------------------------------------------------------------------------------
    beat(scene, t, 3)
    tags = VGroup(txt("charges → E", cfg.FONT["small"], cfg.E_FIELD), txt("moving charges → B", cfg.FONT["small"], cfg.B_FIELD),
                  txt("changes spread at a finite speed", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.18)
    tags.move_to(DOWN * 3.3)
    scene.play(FadeIn(tags[:2]), run_time=0.7)
    scene.play(charge.animate.shift(UP * 0.4), rate_func=there_and_back, run_time=0.6)
    ripples = VGroup(*[Circle(radius=0.4, stroke_color=cfg.E_FIELD, stroke_width=4).move_to(charge) for _ in range(3)])
    scene.play(LaggedStart(*[r.animate.scale(9).set_stroke(opacity=0) for r in ripples], lag_ratio=0.3), FadeIn(tags[2]),
               run_time=2.4)
    scene.remove(ripples)

    # --- 5. c from two constants ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    law = eq(r"c = \frac{1}{\sqrt{\mu_0\,\varepsilon_0}}", cfg.FONT["hero"], cfg.WHITE).move_to(UP * 1.4)
    consts = VGroup(eq(r"\mu_0 = 1.2566\times10^{-6}\ \text{N/A}^2", cfg.FONT["body"], cfg.B_FIELD),
                    eq(r"\varepsilon_0 = 8.8542\times10^{-12}\ \text{F/m}", cfg.FONT["body"], cfg.E_FIELD)).arrange(RIGHT, buff=0.8)
    fit_width(consts, 13.6)
    consts.move_to(DOWN * 1.0)
    scene.play(Write(law), run_time=1.4)
    scene.play(FadeIn(consts, shift=UP * 0.1), run_time=0.9)

    # --- 6. ~3 x 10^8 m/s: the speed of light ---------------------------------------------------------------------------------
    beat(scene, t, 5)
    value = eq(rf"c \approx {fx(pm.c_from_maxwell() / 1e8, 3)}\times10^{{8}}\ \text{{m/s}}", cfg.FONT["title"], cfg.GOLD)
    value_box = boxed(value).move_to(DOWN * 2.2)
    scene.play(Write(value), run_time=1.0)
    light = VGroup(check_mark(0.3), txt("the speed of light", cfg.FONT["body"], cfg.VALID)).arrange(RIGHT, buff=0.3)
    light.next_to(value_box, DOWN, buff=0.3)
    scene.play(Create(value_box.frame), FadeIn(light), run_time=0.8)

    # --- 7. One family ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    phase = Knob(0.0)
    family = [("radio waves", 0.6, cfg.STATE, 1.6), ("light", 6.0, cfg.GOLD, 0.0), ("electrical signals", 1.4, cfg.ENERGY, -1.6)]
    rows = VGroup()
    for name, k, color, y in family:
        wave = live(VGroup(), lambda k=k, color=color, y=y: wave_curve(lambda x: 0.45 * np.sin(k * x - 3 * phase.value), -2.4, 6.4,
                                                                         color, y0=y, width=5))
        rows.add(VGroup(txt(name, cfg.FONT["body"], color).move_to([-4.8, y, 0]), wave))
    drive(rows, phase, 1.0)
    scene.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.25), run_time=1.2)
    em = caption("one electromagnetic family", cfg.WHITE)
    scene.play(FadeIn(em), run_time=0.6)
    finish(scene, t)
