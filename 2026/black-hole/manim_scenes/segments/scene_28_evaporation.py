"""Scene 28 — evaporation. E = mc² sits above the lensed black hole, which
sheds purple quanta and slowly shrinks. A feedback loop of three glowing
nodes — mass ↓, temperature ↑, radiation ↑ — with a bright pulse racing round
it faster and faster. "Negative heat capacity". The evaporation time
t ≈ 5120πG²M³/ħc⁴ ∝ M³, with "×10 mass → ×1000 longer". A logarithmic
time axis in years carries the computed age of the universe (13.8 billion)
far to the left and a Sun-mass black hole's ≈ 10⁶⁷ years far to the right.
Computed curves M(t) = M₀(1 − t)^⅓ and T ∝ 1/M run to the end, where the
black hole shrinks to a point, flashes, and leaves a purple question mark:
quantum gravity. Chips: never detected from a real black hole; and the
question that opens the next chapter — what happens to the information?
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene28Evaporation(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "28")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Radiation carries energy: E = mc² ---------------------------------------------------------------
    hole, stars = hero(scene, DOWN * 0.4, zoom=0.42, inclination=1.36)
    emc2 = eq(r"E = m c^2", cfg.FONT["title"], cfg.WHITE).move_to(UP * 3.0)
    rng = np.random.default_rng(cfg.SEED + 28)
    ang, ph = rng.uniform(0, 2 * np.pi, 24), rng.uniform(0, 1, 24)
    glow = VGroup(*[glow_dot(ORIGIN, cfg.QUANTUM, 0.03, reach=2.6) for _ in ang])

    def drift(group):
        c, r0 = hole.centre(), hole.shadow_radius()
        for d, a, p in zip(group, ang, ph):
            s = (p + 0.15 * clock.value) % 1.0
            d.move_to(c + (r0 * 1.05 + 3.0 * s) * np.array([np.cos(a), np.sin(a), 0]))
            d.set_opacity(0.9 * (1 - s) * hole.presence)
    glow.add_updater(drift)
    scene.play(hole.tween("presence", 1.0), stars.tween("presence", 0.5), Write(emc2), run_time=1.6)
    scene.add(glow)
    play_in(scene, t, 1, hole.tween("zoom", 0.36), run_time=6.0)

    # --- 1. The runaway loop -----------------------------------------------------------------------------------
    beat(scene, t, 1)
    glow.clear_updaters()
    scene.play(FadeOut(glow), FadeOut(emc2), hole.tween("presence", 0.0), stars.tween("presence", 0.2), run_time=0.6)
    retire(scene, hole)
    centre = UP * 0.1
    names = (("mass ↓", cfg.ENERGY), ("temperature ↑", cfg.CORAL), ("radiation ↑", cfg.QUANTUM))
    nodes = VGroup()
    for k, (name, color) in enumerate(names):
        a = PI / 2 + 2 * PI * k / 3
        nodes.add(chip(name, color, cfg.FONT["section"]).move_to(centre + 2.5 * np.array([np.cos(a) * 1.9, np.sin(a), 0])))
    arcs = VGroup(*[CurvedArrow(nodes[k].get_center() + 0.0, nodes[(k + 1) % 3].get_center(), angle=-1.0, color=cfg.MUTED,
                                stroke_width=4) for k in range(3)])
    for arc, k in zip(arcs, range(3)):
        arc.scale(0.5, about_point=(nodes[k].get_center() + nodes[(k + 1) % 3].get_center()) / 2)
    runner_speed = Knob(0.4)
    loop_phase = Knob(0.0)
    drive(motor, loop_phase, runner_speed)
    drive(motor, runner_speed, 0.12)
    runner = glow_dot(ORIGIN, cfg.WHITE, 0.1)
    runner.add_updater(lambda m: m.move_to(centre + 2.5 * np.array([1.9 * np.cos(PI / 2 + loop_phase.value),
                                                                     np.sin(PI / 2 + loop_phase.value), 0]) * 0.55))
    scene.play(LaggedStart(*[FadeIn(n, scale=0.9) for n in nodes], lag_ratio=0.4), run_time=1.6)
    play_in(scene, t, 2, LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.3), FadeIn(runner), run_time=1.6)

    # --- 2. Negative heat capacity --------------------------------------------------------------------------
    beat(scene, t, 2)
    negative = chip("negative heat capacity", cfg.WARNING, cfg.FONT["small"]).move_to(DOWN * 3.1)
    play_in(scene, t, 3, FadeIn(negative, shift=UP * 0.15), run_time=0.8)

    # --- 3. The evaporation time: ∝ M³ ----------------------------------------------------------------------
    beat(scene, t, 3)
    runner.clear_updaters()
    scene.play(FadeOut(VGroup(nodes, arcs, runner, negative)), run_time=0.6)
    law = eq(r"t_{\text{evap}} \approx \frac{5120\,\pi\,G^2 M^3}{\hbar\, c^4}", cfg.FONT["title"]).move_to(UP * 1.4)
    cube = boxed(eq(r"t_{\text{evap}} \propto M^3", cfg.FONT["title"], cfg.GOLD)).move_to(DOWN * 0.8)
    thousand = chip("× 10 mass  →  × 1000 longer", cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 2.9)
    scene.play(Write(law), run_time=2.2)
    scene.wait(3.4)
    scene.play(FadeIn(cube, scale=1.05), run_time=1.0)
    scene.wait(2.4)
    play_in(scene, t, 4, FadeIn(thousand, shift=UP * 0.15), run_time=0.8)

    # --- 4. 10⁶⁷ years against 13.8 billion -------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(law, cube, thousand)), run_time=0.6)
    axis = log_axis(0, 70, 13.0, at=DOWN * 0.3, tick_every=10, label_size=30)
    years = txt("years", cfg.FONT["small"], cfg.MUTED).move_to(RIGHT * 5.8 + DOWN * 1.3)
    scene.play(Create(axis[0]), FadeIn(axis[1]), FadeIn(years), run_time=0.8)
    age_x = axis.x_of(pm.AGE_UNIVERSE_YR)
    sun_x = axis.x_of(pm.evaporation_years(pm.M_SUN))
    age = VGroup(Line([age_x, axis.y, 0], [age_x, axis.y + 1.3, 0], stroke_color=cfg.CYAN, stroke_width=4),
                 txt(f"universe: {fx(pm.AGE_UNIVERSE_YR / 1e9, 1)} billion", cfg.FONT["small"], cfg.CYAN)
                 .move_to([age_x, axis.y + 1.7, 0]))
    sun = VGroup(Line([sun_x, axis.y, 0], [sun_x, axis.y + 1.3, 0], stroke_color=cfg.QUANTUM, stroke_width=4),
                 eq(rf"\text{{1 Sun: }} \sim {qd.power_tex(pm.evaporation_years(pm.M_SUN))}", cfg.FONT["small"], cfg.QUANTUM)
                 .move_to([sun_x - 0.6, axis.y + 1.75, 0]))
    gap = DoubleArrow([age_x + 0.2, axis.y + 0.6, 0], [sun_x - 0.2, axis.y + 0.6, 0], buff=0, color=cfg.MUTED, stroke_width=3,
                      tip_length=0.2)
    scene.play(FadeIn(sun, shift=DOWN * 0.1), run_time=0.8)
    scene.wait(2.6)
    scene.play(FadeIn(age, shift=DOWN * 0.1), GrowFromCenter(gap), run_time=1.0)
    play_in(scene, t, 5, Wait(0.1), run_time=0.1)

    # --- 5. The final moments: unknown ----------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(axis, years, age, sun, gap)), run_time=0.5)
    axes = plot_axes((0, 1, 0.5), (0, 4, 1), x_length=6.0, y_length=3.4, at=LEFT * 2.6 + DOWN * 0.3, x_label="t",
                     y_label="", x_color=cfg.MUTED)
    m_curve = curve_on(axes, lambda x: float(pm.evaporating_mass(np.array([x]))[0]), 0, 0.999, cfg.ENERGY)
    t_curve = curve_on(axes, lambda x: min(0.6 / float(pm.evaporating_mass(np.array([x]))[0]), 4.0), 0, 0.9965, cfg.CORAL)
    m_tag = eq("M", cfg.FONT["section"], cfg.ENERGY).next_to(axes.c2p(0.15, 1.0), UP, buff=0.15)
    t_tag = eq("T", cfg.FONT["section"], cfg.CORAL).next_to(axes.c2p(0.92, 3.4), LEFT, buff=0.3)
    scene.play(Create(axes), Create(m_curve), Create(t_curve), FadeIn(m_tag), FadeIn(t_tag), run_time=1.8)
    tiny, _ = hero(scene, RIGHT * 4.2 + UP * 0.3, zoom=0.22, inclination=1.36, stars=False, speed=1.2)
    scene.play(tiny.tween("presence", 1.0), run_time=0.5)
    scene.play(tiny.tween("zoom", 0.01, rate_func=rush_into), tiny.tween("speed", 6.0), run_time=2.2)
    flash = Circle(radius=0.2, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=1).move_to(RIGHT * 4.2 + UP * 0.3)
    scene.add(flash)
    tiny.presence = 0.0
    mystery = txt("?", 110, cfg.QUANTUM).move_to(RIGHT * 4.2 + UP * 0.3)
    play_in(scene, t, 6, flash.animate.scale(10).set_opacity(0), FadeIn(mystery, scale=0.5), run_time=1.0)

    # --- 6. Never detected — and the information? -----------------------------------------------------------
    beat(scene, t, 6)
    scene.remove(flash)
    retire(scene, tiny)
    gravity = txt("quantum gravity", cfg.FONT["small"], cfg.QUANTUM).next_to(mystery, DOWN, buff=0.3)
    unseen = chip("not detected in space", cfg.ORANGE, cfg.FONT["small"]).move_to(UP * 3.1)
    info = chip("where is the information?", cfg.INFO, cfg.FONT["body"]).move_to(DOWN * 3.1)
    scene.play(FadeIn(gravity), FadeIn(unseen, shift=DOWN * 0.15), run_time=0.8)
    scene.wait(6.0)
    scene.play(FadeIn(info, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(info, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
