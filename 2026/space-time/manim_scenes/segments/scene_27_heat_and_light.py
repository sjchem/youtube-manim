"""Sequence 27 — heat and light have weight. Two identical sealed boxes of
gas: cold particles (cyan, slow) and hot ones (coral, fast), each flying and
bouncing off the walls. The hot box gains +ΔE in coral and ΔM = ΔE/c²
appears. A million joules in (1,000,000 J) and the computed mass gain,
ΔM ≈ 1.1 × 10⁻¹¹ kg, with a green check: heat gravitates. A gold photon
wave crosses the screen: m₀ = 0, yet E = hf and momentum p = E/c. Then a
mirrored box full of bouncing light on a beam balance against the same box
empty: the light-filled side tips down (tilt exaggerated, labelled). Chip:
light helps create curvature.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene27HeatAndLight(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "27")

    # --- 0. Two identical boxes, one cold, one hot ---------------------------------------------------------------
    cold = gas_box(LEFT * 3.4 + UP * 0.2, 4.4, 3.2, 26, 0.7, cfg.CYAN, seed=4)
    hot = gas_box(RIGHT * 3.4 + UP * 0.2, 4.4, 3.2, 26, 0.7, cfg.CORAL, seed=4)
    tags = VGroup(txt("cold", cfg.FONT["body"], cfg.CYAN).next_to(cold, UP, buff=0.3),
                  txt("hot", cfg.FONT["body"], cfg.CORAL).next_to(hot, UP, buff=0.3))
    scene.play(FadeIn(cold), FadeIn(hot), FadeIn(tags), run_time=1.0)
    play_in(scene, t, 1, set_attr(hot, hot, "speed", 2.6), run_time=2.0)

    # --- 1. More thermal energy, more mass ------------------------------------------------------------------
    beat(scene, t, 1)
    plus = eq(r"+\Delta E", cfg.FONT["section"], cfg.ENERGY).next_to(hot, DOWN, buff=0.35)
    scene.play(FadeIn(plus, shift=UP * 0.15), run_time=0.8)
    scene.wait(1.6)
    law = eq([r"\Delta M", "=", r"{\Delta E", r"\over", r"c^2}"], cfg.FONT["title"])
    paint(law, {0: cfg.MATTER, 2: cfg.ENERGY})
    law.move_to(UP * 3.0)
    scene.play(FadeOut(tags), Write(law), run_time=1.6)
    play_in(scene, t, 2, Indicate(law[0], color=cfg.WHITE), run_time=1.2)

    # --- 2. A million joules: 1.1 × 10⁻¹¹ kg ----------------------------------------------------------------
    beat(scene, t, 2)
    joules = eq(rf"\Delta E = {pm.HEAT_ENERGY:,.0f}\ \text{{J}}".replace(",", "{,}"), cfg.FONT["section"], cfg.ENERGY)
    joules.next_to(hot, DOWN, buff=0.35)
    scene.play(FadeOut(plus), run_time=0.4)
    scene.play(FadeIn(joules), run_time=0.6)
    gain = eq(rf"\Delta M \approx {sci(pm.mass_from_energy(pm.HEAT_ENERGY), 1)}\ \text{{kg}}", cfg.FONT["section"],
              cfg.MATTER).next_to(cold, DOWN, buff=0.35)
    fit_width(gain, 6.4)
    scene.play(FadeIn(gain, shift=UP * 0.15), run_time=0.9)
    scene.wait(3.0)
    heat = VGroup(check_mark(0.4), txt("heat gravitates", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.25)
    heat.move_to(DOWN * 3.0)
    play_in(scene, t, 3, FadeIn(heat, shift=UP * 0.15), run_time=0.9)

    # --- 3. Light: no rest mass, but energy and momentum -----------------------------------------------------------
    beat(scene, t, 3)
    for box in (cold, hot):
        box.dots.clear_updaters()
    scene.play(FadeOut(VGroup(cold, hot, law, joules, gain, heat)), run_time=0.7)
    x = Knob(-8.0)
    wave = always_redraw(lambda: VMobject(stroke_color=cfg.LIGHT, stroke_width=6).set_points_smoothly(
        [np.array([u, 0.9 + 0.8 * np.exp(-((u - x.value) / 1.4) ** 2) * np.sin(5 * (u - x.value)), 0])
         for u in np.linspace(x.value - 3.2, x.value + 3.2, 160)]))
    scene.add(wave)
    rest = eq_chip(r"m_0 = 0", cfg.LIGHT, cfg.FONT["body"]).move_to(LEFT * 4.2 + DOWN * 1.6)
    energy = eq_chip(r"E = h f", cfg.ENERGY, cfg.FONT["body"]).move_to(DOWN * 1.6)
    momentum = eq_chip(r"p = E / c", cfg.FAR_CLOCK, cfg.FONT["body"]).move_to(RIGHT * 4.2 + DOWN * 1.6)
    scene.play(x.to(wave, 0.0, rate_func=linear), FadeIn(rest), run_time=2.4)
    scene.play(x.to(wave, 3.0, rate_func=linear), FadeIn(energy), run_time=1.6)
    play_in(scene, t, 4, x.to(wave, 10.0, rate_func=linear), FadeIn(momentum), run_time=3.0)

    # --- 4. A mirrored box of light weighs more ---------------------------------------------------------------
    beat(scene, t, 4)
    wave.clear_updaters()
    scene.remove(wave)
    scene.play(FadeOut(VGroup(rest, energy, momentum)), run_time=0.6)
    tilt = Knob(0.0)
    balance = beam_balance(tilt, at=UP * 1.3, span=6.0)
    full = gas_box(ORIGIN, 1.9, 1.3, 14, 3.0, cfg.LIGHT, seed=9, radius=0.05, wall=cfg.WHITE, wall_width=6)
    empty = gas_box(ORIGIN, 1.9, 1.3, 0, 0.0, cfg.LIGHT, wall=cfg.WHITE, wall_width=6)
    for mob, side in ((full, -1), (empty, 1)):
        mob.add_updater(lambda m, s=side: m.move_to(balance.pan_point(s) + UP * 0.62))
    tags = VGroup(txt("light inside", cfg.FONT["small"], cfg.LIGHT).move_to(LEFT * 3.0 + DOWN * 2.4),
                  txt("empty", cfg.FONT["small"], cfg.WHITE).move_to(RIGHT * 3.0 + DOWN * 2.4))
    mirrors = txt("mirrored walls", cfg.FONT["tiny"], cfg.MUTED).move_to(DOWN * 3.2)
    scene.play(FadeIn(balance), FadeIn(full), FadeIn(empty), FadeIn(tags), FadeIn(mirrors), run_time=1.0)
    scene.play(tilt.to(balance.beam, -0.12, rate_func=smooth), run_time=1.8)
    note = txt("tilt exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 5.4 + UP * 3.2)
    scene.play(FadeIn(note), run_time=0.6)
    scene.wait(1.6)
    helps = chip("light helps create curvature", cfg.LIGHT, cfg.FONT["body"]).move_to(UP * 3.1 + LEFT * 2.2)
    scene.play(FadeIn(helps, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(helps, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
