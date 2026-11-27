"""Scene 28 — resistance vanishes. Heike Kamerlingh Onnes (1911) and liquid
helium. Mercury's resistance is traced as the temperature falls: a gentle
slope, then a cliff to zero near 4.2 K (schematic curve, the drop at the
measured T_c). "Superconductivity." Walther Meissner (1933, with Robert
Ochsenfeld): field lines from ``meissner_line`` pass straight through a
sample in the normal state and bend round it once it is cooled — the field
is expelled. Then a 3D stage: a frosted superconducting disc with a magnet
hovering and bobbing above it.
"""

from manim_scenes.common import *


class Scene28Superconductivity(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "28", "Resistance vanishes")
    onnes = portrait("onnes", "Heike Kamerlingh Onnes", pm.HISTORY["onnes"], height=3.8).move_to(LEFT * 4.2 + UP * 0.1)
    scene.play(FadeIn(onnes, shift=RIGHT * 0.2), run_time=0.9)
    notes = VGroup(chip("mercury", cfg.STEEL, cfg.FONT["body"]), chip("cooled with liquid helium", cfg.STATE, cfg.FONT["body"]))
    notes.arrange(DOWN, buff=0.5).move_to(RIGHT * 2.6 + UP * 0.4)
    scene.play(LaggedStart(*[FadeIn(n, shift=LEFT * 0.15) for n in notes], lag_ratio=0.4), run_time=1.2)

    # --- 2. The resistance drops to zero ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    axes = plot_axes((3.9, 4.5), (0, 1.15), x_length=9.4, y_length=4.6, at=DOWN * 0.3, x_label=r"T\ (\text{K})", y_label="R",
                     x_ticks=[4.0, 4.2, 4.4])
    temp = Knob(4.5)

    def traced():
        xs = np.linspace(temp.value, 4.5, 200)
        pts = [axes.c2p(x, float(pm.mercury_resistance(x))) for x in xs]
        core = VMobject(stroke_color=cfg.STATE, stroke_width=6).set_points_as_corners(pts)
        dot = glow_dot(axes.c2p(temp.value, float(pm.mercury_resistance(temp.value))), cfg.STATE, 0.12)
        return VGroup(core, dot)

    curve = live(VGroup(), traced)
    scene.play(FadeIn(axes), FadeIn(curve), run_time=0.7)
    scene.play(temp.to(curve, 3.92, rate_func=linear), run_time=3.6)
    curve.clear_updaters()
    zero = txt("R = 0 (within measurement)", cfg.FONT["body"], cfg.VALID).move_to(axes.c2p(4.33, 0.3))
    tc = eq(rf"T_c \approx {fx(pm.MERCURY_TC, 1)}\ \text{{K}}", cfg.FONT["section"], cfg.GOLD).move_to(UP * 3.35 + RIGHT * 4.8)
    scene.play(FadeIn(zero), FadeIn(tc), run_time=0.8)

    # --- 3. Superconductivity -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    word = result_label("superconductivity", cfg.QUANTUM, cfg.FONT["title"]).move_to(UP * 3.35 + LEFT * 1.0)
    scene.play(FadeIn(word, scale=1.1), run_time=0.8)

    # --- 4. Meissner and Ochsenfeld -------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    meissner = portrait("meissner", "Walther Meissner", pm.HISTORY["meissner"], height=3.0).move_to(LEFT * 4.8 + UP * 0.6)
    scene.play(FadeIn(meissner, shift=RIGHT * 0.2), run_time=0.8)
    expel = txt("+ Robert Ochsenfeld", cfg.FONT["small"], cfg.MUTED).next_to(meissner, DOWN, buff=0.25).shift(DOWN * 0.5)
    scene.play(FadeIn(expel), run_time=0.5)
    m = Knob(0.0)
    centre = RIGHT * 2.2 + DOWN * 0.2
    radius = 1.2
    sample = Circle(radius=radius, stroke_color=cfg.STEEL, stroke_width=4, fill_color=cfg.STEEL, fill_opacity=0.25).move_to(centre)
    offsets = np.linspace(-2.2, 2.2, 9)

    def lines():
        group = VGroup()
        xs = np.linspace(-4.2, 4.2, 70)
        for c in offsets:
            pts = pm.meissner_line(c if abs(c) > 1e-6 else 1e-6, m.value, radius, xs)
            group.add(VMobject(stroke_color=cfg.B_FIELD, stroke_width=3.5).set_points_smoothly(
                [centre + [x, y, 0] for x, y in pts]))
        return group

    field = live(VGroup(), lines)
    normal = txt("normal state: field passes through", cfg.FONT["small"], cfg.B_FIELD).move_to(centre + DOWN * 3.45)
    scene.play(FadeIn(sample), FadeIn(field), FadeIn(normal), run_time=0.9)

    # --- 5. Field expelled: a new state ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    cold = txt("cooled below T_c: field expelled", cfg.FONT["small"], cfg.QUANTUM).move_to(centre + DOWN * 3.45)
    scene.play(m.to(field, 1.0, rate_func=smooth), fade_through(normal, cold), sample.animate.set_fill(cfg.QUANTUM, 0.35),
               run_time=2.4)
    field.clear_updaters()
    new_state = chip("a distinct state of matter", cfg.QUANTUM, cfg.FONT["body"]).move_to(UP * 3.0 + RIGHT * 2.2)
    scene.play(FadeIn(new_state), run_time=0.7)

    # --- 6. A floating magnet --------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    bob = Knob(0.0)
    stage = Stage((0.0, -0.6, 0.0), zoom=1.3, yaw=-0.4, pitch=0.4, sway=0.03)
    disc = Drum(np.array([0.0, -0.3, 0.0]), 2.2, 0.3, "#3B4F6B", axis=(0, 1, 0), sectors=8, stripe="#5B7393", rim=cfg.GLASS)
    mist = Disc(np.array([0.0, 0.05, 0.0]), 2.4, cfg.GLASS, soft=True, opacity=0.25)
    magnet = Block(lambda: np.array([0.0, 1.35 + 0.12 * np.sin(2.2 * bob.value), 0.0]), (1.3, 0.55, 1.3), cfg.MAGNET_N,
                   heading=lambda: 0.4 * bob.value)
    stage.add_body(disc, mist, magnet)
    drive(stage, bob, 1.0)
    show(scene, stage, 0.8)
    float_cap = caption("magnetic levitation", cfg.QUANTUM)
    scene.play(FadeIn(float_cap), run_time=0.6)
    finish(scene, t, stage)
