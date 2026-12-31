"""Scene 10 — a mass on a spring. On a 3D stage a polished mass swings on a
live coil spring from a wall, over a ruled floor. Its energy equation
appears with two live bars trading kinetic and potential energy. Then the
picture flattens into the potential: a parabola, with a classical energy
line gliding smoothly up and down ("any energy"). Quantum mechanics replaces
the line by a ladder of evenly spaced rungs, E_n = ħω(n + ½), rung by rung;
a brace measures one step, ħω = hf. The lowest rung lifts off the floor by
half a step — zero-point energy — and the oscillator eigenfunctions ψ0, ψ1,
ψ2 (computed) sit on their rungs, ψ0 spreading: never perfectly sharp. A
big purple ½ closes the scene.
"""

from manim_scenes.common import *


class Scene10AMassOnASpring(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "10", "A mass on a spring")
    clock, amp = Knob(0.0), Knob(1.6)
    omega = 2.2
    x_of = lambda: amp.value * np.cos(omega * clock.value)  # noqa: E731
    stage = Stage((0.0, -0.5, 0.0), zoom=1.05, yaw=-0.35, pitch=0.32, sway=0.03)
    floor(stage, y=-0.75, reach=6.0, opacity=0.28)
    wall = Block((-5.2, 0.4, 0.0), (0.4, 2.4, 2.2), cfg.METAL)
    mass = Ball(lambda: np.array([1.2 + x_of(), 0.0, 0.0]), 0.7, cfg.CYAN, "m")
    spring = Tube(lambda: helix((-5.0, 0, 0), (0.5 + x_of(), 0, 0), radius=0.28, turns=11), cfg.METAL, width=6)
    shadow = Disc(lambda: np.array([1.2 + x_of(), -0.74, 0.0]), 0.6, cfg.BG, opacity=0.5, soft=True)
    stage.add_body(wall, spring, shadow, mass)
    drive(stage, clock, 1.0)
    show(scene, stage, 1.0)
    scene.play(*stage.turn(yaw=-0.2), run_time=3.5)

    # --- 1. Energy -------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    energy = eq([r"E", r"=", r"\frac{p^2}{2m}", r"+", r"\tfrac{1}{2}m\omega^2x^2"], cfg.FONT["title"], cfg.WHITE)
    paint(energy, {2: cfg.CYAN, 4: cfg.ENERGY})
    energy.move_to(UP * 2.6 + LEFT * 1.6)
    ke = bar_meter(lambda: 1 - (x_of() / amp.value) ** 2, 1.0, at=RIGHT * 5.0 + UP * 0.4, height=2.6, color=cfg.CYAN,
                   label=r"K")
    pe = bar_meter(lambda: (x_of() / amp.value) ** 2, 1.0, at=RIGHT * 6.2 + UP * 0.4, height=2.6, color=cfg.ENERGY,
                   label=r"U")
    scene.play(Write(energy), FadeIn(ke), FadeIn(pe), run_time=1.8)
    play_in(scene, t, 2, stage.zoom_to(0.95), run_time=4.0)

    # --- 2. Classical: any energy --------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    for m in (ke, pe):
        for member in m.get_family():
            member.clear_updaters()
    hide(scene, stage, 0.6, FadeOut(ke), FadeOut(pe), FadeOut(energy))
    axes = plot_axes((-3, 3), (0, 5), x_length=7.4, y_length=6.0, at=LEFT * 2.6 + DOWN * 0.45, x_label="x", y_label="E")
    well = curve_on(axes, lambda x: 0.5 * x * x, -3.0, 3.0, cfg.MUTED, width=5)
    scene.play(Create(axes), Create(well), run_time=1.0)
    level_e = Knob(1.2)
    line = always_redraw(lambda: Line(axes.c2p(-np.sqrt(2 * level_e.value), level_e.value),
                                      axes.c2p(np.sqrt(2 * level_e.value), level_e.value),
                                      stroke_color=cfg.CYAN, stroke_width=7))
    anyE = txt("classical: any energy", cfg.FONT["body"], cfg.CYAN).move_to(RIGHT * 4.6 + UP * 1.6)
    scene.add(line)
    scene.play(FadeIn(anyE), level_e.to(line, 3.6), run_time=1.6)
    play_in(scene, t, 3, level_e.to(line, 0.4), run_time=2.0)

    # --- 3. Quantum: a ladder ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.remove(line)
    law = eq([r"E_n", r"=", r"\hbar\omega", r"\left(n + \tfrac{1}{2}\right)"], cfg.FONT["title"], cfg.WHITE)
    paint(law, {2: cfg.FIELD})
    law.move_to(RIGHT * 4.6 + UP * 2.4)
    scene.play(FadeOut(anyE), run_time=0.3)
    scene.play(Write(law), run_time=1.2)
    rungs = VGroup()
    for n in range(4):
        E = pm.oscillator_level(n)
        x = np.sqrt(2 * E)
        rungs.add(Line(axes.c2p(-x, E), axes.c2p(x, E), stroke_color=cfg.FIELD, stroke_width=7))
    tags = VGroup(*[eq(f"n={n}", cfg.FONT["small"], cfg.MUTED).next_to(r, LEFT, buff=0.25) for n, r in enumerate(rungs)])
    for rung, tag in zip(rungs, tags):
        scene.play(Create(rung), FadeIn(tag), run_time=0.6)
        scene.wait(0.5)
    ns = eq(r"n = 0, 1, 2, 3, \dots", cfg.FONT["body"], cfg.MUTED).next_to(law, DOWN, buff=0.35)
    play_in(scene, t, 4, FadeIn(ns), run_time=0.6)

    # --- 4. Equal steps -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    step = BraceBetweenPoints(axes.c2p(2.4, pm.oscillator_level(1)), axes.c2p(2.4, pm.oscillator_level(2)), RIGHT,
                              color=cfg.GOLD)
    step_tag = eq(r"\Delta E = \hbar\omega = hf", cfg.FONT["section"], cfg.GOLD).move_to(RIGHT * 4.6 + DOWN * 0.2)
    play_in(scene, t, 5, GrowFromCenter(step), FadeIn(step_tag), run_time=1.0)

    # --- 5. Zero-point energy -----------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    lift = BraceBetweenPoints(axes.c2p(1.6, 0), axes.c2p(1.6, pm.oscillator_level(0)), RIGHT, color=cfg.FIELD)
    zp = eq(r"E_0 = \tfrac{1}{2}\hbar\omega", cfg.FONT["section"], cfg.FIELD).move_to(RIGHT * 4.6 + DOWN * 1.6)
    zp_tag = txt("zero-point energy", cfg.FONT["body"], cfg.FIELD).next_to(zp, DOWN, buff=0.25)
    scene.play(GrowFromCenter(lift), FadeIn(zp), FadeIn(zp_tag), run_time=1.0)
    waves = VGroup()
    for n in range(3):
        E = pm.oscillator_level(n)
        waves.add(curve_on(axes, lambda x, n=n, E=E: E + 0.42 * pm.hermite_function(n, x) / 0.75, -2.9, 2.9,
                           cfg.ELECTRON if n else cfg.FIELD, width=4))
    scene.play(LaggedStart(*[Create(w) for w in waves], lag_ratio=0.3), run_time=2.0)
    # The wavefunction itself shows the spread; narration explains it.
    scene.play(Indicate(waves[0], color=cfg.WHITE, scale_factor=1.03), run_time=1.2)

    # --- 6. Hold on to the half ------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    half = eq(r"\tfrac{1}{2}", 200, cfg.FIELD).move_to(RIGHT * 4.6 + DOWN * 0.6)
    glow = half.copy().set_stroke(cfg.FIELD, width=18, opacity=0.2).set_fill(opacity=0)
    decorative(glow)
    scene.play(FadeOut(VGroup(law, ns, step_tag, zp, zp_tag, step)), run_time=0.4)
    scene.play(FadeIn(glow), FadeIn(half, scale=1.3), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(half, color=cfg.WHITE, scale_factor=1.06, run_time=s)])
