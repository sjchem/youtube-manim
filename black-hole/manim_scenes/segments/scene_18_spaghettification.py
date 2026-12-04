"""Scene 18 — spaghettification. An astronaut falls feet-first toward a lensed
black hole. Blue arrows of pull at the feet are longer than at the head; a
coral double arrow shows the stretch. A ring of free-falling dust deforms
under the tidal pattern — pushed apart along the radial direction, squeezed
together sideways (quadrupole arrows) — beside Δa ≈ 2GML/r³. The astronaut
stretches into a noodle: "spaghettification". Substituting r = r_s gives
Δa ≈ c⁶L/(4G²M²) ∝ 1/M²: ten times the mass, a hundred times gentler. Two
holes compare their horizons: a small ten-solar-mass hole beside a red,
stretched astronaut (≈ 20 million g, computed) and a huge Sagittarius A*
beside an intact one (≈ 10⁻⁴ g, computed).
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene18Spaghettification(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "18")

    # --- 0. Falling toward a black hole -------------------------------------------------------------------
    hole, stars = hero(scene, LEFT * 5.4 + UP * 0.3, zoom=0.3, inclination=1.42)
    person = astronaut(2.0).rotate(-PI / 2).move_to(RIGHT * 0.6 + UP * 0.3)
    scene.play(hole.tween("presence", 1.0), stars.tween("presence", 0.5), FadeIn(person, shift=LEFT * 0.3), run_time=1.2)
    play_in(scene, t, 1, person.animate.shift(LEFT * 0.3), run_time=2.0)

    # --- 1. The difference across your body -------------------------------------------------------------
    beat(scene, t, 1)
    feet = person.get_left()
    head = person.get_right()
    pull_feet = VecArrow(feet + DOWN * 0.9, feet + DOWN * 0.9 + LEFT * 2.0, cfg.BLUE, width=0.1)
    pull_head = VecArrow(head + DOWN * 0.9, head + DOWN * 0.9 + LEFT * 1.1, cfg.BLUE, width=0.1)
    tag_f = txt("stronger at the feet", cfg.FONT["small"], cfg.BLUE).move_to(feet + DOWN * 1.6 + LEFT * 0.6)
    scene.play(pull_feet.grow_in(), pull_head.grow_in(), run_time=1.2)
    scene.play(FadeIn(tag_f), run_time=0.6)
    stretch = DoubleArrow(feet + UP * 1.0, head + UP * 1.0, buff=0, color=cfg.CORAL, stroke_width=6, tip_length=0.25)
    scene.wait(2.0)
    play_in(scene, t, 2, GrowFromCenter(stretch), run_time=1.0)

    # --- 2. A tidal effect: stretched radially, squeezed sideways -------------------------------------------
    beat(scene, t, 2)
    for arrow in (pull_feet, pull_head):
        arrow.clear_updaters()
    scene.play(FadeOut(VGroup(person, pull_feet, pull_head, tag_f, stretch)), run_time=0.6)
    strain = Knob(0.0)
    centre = RIGHT * 0.9 + DOWN * 0.4
    angles = np.linspace(0, 2 * np.pi, 28, endpoint=False)
    unit = np.column_stack([np.cos(angles), np.sin(angles), np.zeros_like(angles)])
    ring = VGroup(*[glow_dot(centre + 1.2 * u, cfg.CYAN, 0.07) for u in unit])
    ring.add_updater(lambda m: [d.move_to(centre + p) for d, p in zip(m, pm.tidal_shape(1.2 * unit, strain.value))])
    quad = VGroup(*[Arrow(centre + d * a0, centre + d * a1, buff=0, stroke_width=6, color=color)
                    for d, a0, a1, color in ((RIGHT, 2.1, 3.0, cfg.CORAL), (LEFT, 2.1, 3.0, cfg.CORAL),
                                             (UP, 2.0, 1.15, cfg.BLUE), (DOWN, 2.0, 1.15, cfg.BLUE))])
    law = eq(r"\Delta a \approx \frac{2GML}{r^3}", cfg.FONT["title"]).move_to(RIGHT * 5.0 + UP * 2.6)
    scene.play(FadeIn(ring), run_time=0.6)
    scene.play(Write(law), run_time=1.4)
    scene.play(strain.to(ring, 0.6, rate_func=smooth), LaggedStart(*[GrowArrow(a) for a in quad], lag_ratio=0.2),
               run_time=3.0)
    play_in(scene, t, 3, Indicate(law, color=cfg.WHITE, scale_factor=1.04), run_time=1.0)

    # --- 3. Spaghettification ------------------------------------------------------------------------------
    beat(scene, t, 3)
    ring.clear_updaters()
    scene.play(FadeOut(VGroup(ring, quad)), law.animate.scale(0.7).to_corner(UR, buff=0.6), run_time=0.6)
    noodle = astronaut(2.0).rotate(-PI / 2).move_to(RIGHT * 0.6 + UP * 0.3)
    scene.play(FadeIn(noodle), run_time=0.4)
    scene.play(noodle.animate.stretch(2.6, 0).stretch(0.45, 1).shift(LEFT * 1.2), run_time=2.4, rate_func=rush_into)
    name = result_label("spaghettification", cfg.CORAL, cfg.FONT["title"]).move_to(DOWN * 2.6 + RIGHT * 0.4)
    play_in(scene, t, 4, FadeIn(name, scale=1.08), run_time=0.9)

    # --- 4. At the horizon: ∝ 1/M² --------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(noodle, name)), hole.tween("presence", 0.0), stars.tween("presence", 0.2), run_time=0.7)
    retire(scene, hole)
    step1 = eq(r"r = r_s = \frac{2GM}{c^2}", cfg.FONT["section"], cfg.HORIZON)
    step2 = eq(r"\Delta a_{\text{horizon}} \approx \frac{c^6 L}{4G^2M^2}", cfg.FONT["title"])
    step3 = boxed(eq(r"\propto \frac{1}{M^2}", cfg.FONT["title"], cfg.GOLD))
    VGroup(step1, step2, step3).arrange(DOWN, buff=0.45).move_to(DOWN * 0.1)
    step3.shift(LEFT * 3.0)
    scene.play(FadeOut(law), Write(step1), run_time=1.2)
    scene.play(Write(step2), run_time=1.6)
    scene.wait(2.0)
    play_in(scene, t, 5, FadeIn(step3, scale=1.08), run_time=1.0)

    # --- 5. Ten times the mass, a hundred times gentler ------------------------------------------------------
    beat(scene, t, 5)
    gentler = chip("10M → tides/100", cfg.GREEN, cfg.FONT["body"]).next_to(step3, RIGHT, buff=0.6)
    play_in(scene, t, 6, FadeIn(gentler, shift=DOWN * 0.15), run_time=0.8)

    # --- 6. Ten Suns versus Sagittarius A* --------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(step1, step2, step3, gentler)), run_time=0.6)
    small, _ = hero(scene, LEFT * 5.4 + UP * 1.0, zoom=0.13, inclination=1.4, stars=False)
    big, _ = hero(scene, RIGHT * 3.8 + UP * 1.2, zoom=0.34, inclination=1.4, stars=False)
    torn = astronaut(1.3).rotate(-PI / 2).stretch(2.2, 0).stretch(0.5, 1).set_color(cfg.CORAL).move_to(LEFT * 2.6 + UP * 1.0)
    fine = astronaut(1.3).rotate(-PI / 2).move_to(RIGHT * 1.6 + DOWN * 0.9)
    sgr = pm.SGR_A_MSUN * pm.M_SUN
    harsh = pm.horizon_tidal(10 * pm.M_SUN) / pm.G_EARTH
    soft = pm.horizon_tidal(sgr) / pm.G_EARTH
    tag_small = VGroup(txt("10 Suns", cfg.FONT["body"], cfg.WHITE),
                       txt(f"≈ {fx(round(harsh / 1e6, -1))} million g", cfg.FONT["body"], cfg.WARNING)).arrange(DOWN, buff=0.2)
    tag_big = VGroup(txt("Sagittarius A*", cfg.FONT["body"], cfg.WHITE),
                     eq(rf"\approx {qd.power_tex(soft)}\ g", cfg.FONT["body"], cfg.GREEN)).arrange(DOWN, buff=0.2)
    tag_small.move_to(LEFT * 4.2 + DOWN * 2.3)
    tag_big.move_to(RIGHT * 4.4 + DOWN * 2.3)
    scene.play(small.tween("presence", 1.0), big.tween("presence", 1.0), run_time=1.0)
    scene.play(FadeIn(torn), FadeIn(tag_small), run_time=1.0)
    scene.wait(3.0)
    scene.play(FadeIn(fine), FadeIn(tag_big), run_time=1.0)
    finish(scene, t, fill=lambda s: [fine.animate(run_time=s).shift(RIGHT * 0.6).rotate(0.15)])
