"""Scene 05 — light is a wave of fields. Maxwell's portrait; three chips
(electricity, magnetism, light) slide together under one brace. The vacuum
wave equation writes itself in white. Then c = 1/√(μ0ε0): the two measured
constants drop in and the value computed by the model appears, ≈ 3×10⁸ m/s,
boxed in gold and confirmed green as the speed of light. Finally a 3D
electromagnetic wave runs along a turning axis: a gold electric field in
one plane, a teal magnetic field at right angles, both drawn with live
arrows, regenerating each other.
"""

from manim_scenes.common import *


class Scene05LightIsAWaveOfFields(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "05", "Light is a wave of fields")
    maxwell = portrait("maxwell", "James Clerk Maxwell", "1865", height=4.0).move_to(LEFT * 3.6 + DOWN * 0.1)
    scene.play(FadeIn(maxwell, shift=RIGHT * 0.2), run_time=1.0)

    # --- 1. Three into one ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    trio = VGroup(chip("electricity", cfg.E_FIELD, cfg.FONT["body"]), chip("magnetism", cfg.B_FIELD, cfg.FONT["body"]),
                  chip("light", cfg.WHITE, cfg.FONT["body"])).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.4 + UP * 0.3)
    scene.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in trio], lag_ratio=0.35), run_time=1.6)
    brace = Brace(trio, LEFT, color=cfg.GOLD)
    one = txt("one theory", cfg.FONT["body"], cfg.GOLD).next_to(trio, DOWN, buff=0.45)
    play_in(scene, t, 2, FadeIn(brace), FadeIn(one), run_time=0.8)

    # --- 2. The wave equation ----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(Group(maxwell, trio, brace, one)), run_time=0.6)
    wave_eq = eq([r"\nabla^2 \mathbf{E}", r"-", r"\mu_0 \varepsilon_0", r"\frac{\partial^2 \mathbf{E}}{\partial t^2}", r"= 0"],
                 cfg.FONT["title"], cfg.WHITE).move_to(UP * 1.6)
    paint(wave_eq, {2: cfg.GOLD})
    scene.play(Write(wave_eq), run_time=2.0)
    vac = txt('charge-free vacuum', cfg.FONT["small"], cfg.MUTED).next_to(wave_eq, DOWN, buff=0.4)
    play_in(scene, t, 3, FadeIn(vac), run_time=0.6)

    # --- 3. Its speed, computed -------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    speed = eq(r"c = \frac{1}{\sqrt{\mu_0 \varepsilon_0}}", cfg.FONT["title"], cfg.WHITE).move_to(DOWN * 0.9 + LEFT * 3.2)
    scene.play(FadeOut(vac), run_time=0.4)
    scene.play(FadeIn(speed, shift=DOWN * 0.2), Indicate(wave_eq[2], color=cfg.GOLD), run_time=1.0)
    consts = VGroup(eq(rf"\mu_0 = {qd.sci_tex(pm.MU0, 4)}", cfg.FONT["body"], cfg.B_FIELD),
                    eq(rf"\varepsilon_0 = {qd.sci_tex(pm.EPS0, 3)}", cfg.FONT["body"], cfg.E_FIELD)).arrange(DOWN, buff=0.3)
    consts.move_to(RIGHT * 3.6 + DOWN * 0.9)
    scene.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in consts], lag_ratio=0.4), run_time=1.6)
    scene.wait(3.0)
    value = boxed(eq(rf"c \approx {qd.sci_tex(pm.c_from_maxwell(), 0)}\ \mathrm{{m/s}}", cfg.FONT["title"], cfg.WHITE))
    value.move_to(DOWN * 3.0)
    play_in(scene, t, 4, FadeIn(value, scale=1.08), run_time=1.0)

    # --- 4. The speed of light ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    match = chip('speed of light', cfg.VALID, cfg.FONT["body"]).next_to(value, RIGHT, buff=0.4)
    fit_width(VGroup(value, match), 14.4)
    VGroup(value, match).move_to(DOWN * 3.0)
    play_in(scene, t, 5, FadeIn(match, shift=LEFT * 0.2), run_time=0.7)

    # --- 5. A 3D electromagnetic wave --------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(wave_eq, speed, consts, value, match)), run_time=0.6)
    clock = Knob(0.0)
    wave = pm.EMWave()
    stage = Stage((0.0, -0.2, 0.0), zoom=1.15, yaw=-0.55, pitch=0.3, sway=0.03)
    xs = np.linspace(-5.6, 5.6, 160)
    phase = lambda x: wave.k * x - 2.4 * clock.value  # noqa: E731
    stage.add_body(Segment((-6.0, 0, 0), (6.0, 0, 0), cfg.MUTED, width=3, opacity=0.6))
    stage.add_body(Curve(lambda: np.column_stack([xs, wave.amplitude * np.sin(phase(xs)), 0 * xs]), cfg.E_FIELD, width=5))
    stage.add_body(Curve(lambda: np.column_stack([xs, 0 * xs, wave.amplitude * np.sin(phase(xs))]), cfg.B_FIELD, width=5))
    for x in np.linspace(-5.4, 5.4, 20):
        stage.add_body(Segment((x, 0, 0), lambda x=x: (x, wave.amplitude * np.sin(phase(np.array(x))), 0), cfg.E_FIELD,
                               width=2.5, opacity=0.7))
        stage.add_body(Segment((x, 0, 0), lambda x=x: (x, 0, wave.amplitude * np.sin(phase(np.array(x)))), cfg.B_FIELD,
                               width=2.5, opacity=0.7))
    drive(stage, clock, 1.0)
    show(scene, stage, 0.9)
    e_tag = Tag(eq(r"\mathbf{E}", cfg.FONT["section"], cfg.E_FIELD), (-5.6, wave.amplitude + 0.6, 0))
    b_tag = Tag(eq(r"\mathbf{B}", cfg.FONT["section"], cfg.B_FIELD), (-5.6, -0.7, wave.amplitude + 0.4))
    hidden(e_tag, b_tag)
    stage.add_overlay(e_tag, b_tag)
    go = VecArrow(RIGHT * 3.4 + UP * 2.7, RIGHT * 6.2 + UP * 2.7, cfg.WHITE, width=0.09)
    ctag = eq("c", cfg.FONT["section"], cfg.WHITE).next_to(go, LEFT, buff=0.25)
    scene.play(stage.fade(e_tag, 1.0), stage.fade(b_tag, 1.0), go.grow_in(), FadeIn(ctag), *stage.turn(yaw=-0.35),
               run_time=1.6)
    light = caption('electromagnetic wave', cfg.GOLD)
    scene.play(FadeIn(light), run_time=0.8)
    finish(scene, t, stage)
