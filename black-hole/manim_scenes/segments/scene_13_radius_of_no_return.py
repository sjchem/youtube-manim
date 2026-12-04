"""Scene 13 — the radius of no return. v_e = √(2GM/R) returns, and a gold
"v_e = c?" asks the question. The derivation steps down line by line —
c = √(2GM/R), c² = 2GM/R, R = 2GM/c² — and the result is boxed as r_s.
An orange chip calls the Newtonian route a lucky coincidence; a purple chip
says the real horizon needs general relativity. A glowing Sun shrinks to a
pinpoint inside a purple ring labelled ≈ 3 km; the Earth shrinks to a glass
marble labelled ≈ 9 mm (both computed). Then scale: the Sun sits among the
planets' orbits out to Neptune, and M87*'s horizon (≈ 19 billion km, purple)
swallows the whole system; Sagittarius A* (≈ 12 million km) is a dot inside
Mercury's orbit. Finally a straight line r_s ∝ M: doubling the mass doubles
the radius.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene13RadiusOfNoReturn(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "13")
    rs = pm.rs_table()

    # --- 0–1. Escape speed equal to light speed? ------------------------------------------------------------
    law = eq([r"v_e", r"= \sqrt{\frac{2GM}{R}}"], cfg.FONT["title"]).move_to(UP * 2.6)
    law[0].set_color(cfg.GREEN)
    scene.play(Write(law), run_time=1.4)
    play_in(scene, t, 1, Wait(0.1), run_time=0.1)
    beat(scene, t, 1)
    ask = eq(r"v_e = c\ ?", cfg.FONT["title"], cfg.GOLD).move_to(UP * 0.6)
    play_in(scene, t, 2, FadeIn(ask, scale=1.1), run_time=0.9)

    # --- 2. The algebra ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    steps = VGroup(eq(r"c = \sqrt{\frac{2GM}{R}}", cfg.FONT["section"]),
                   eq(r"c^2 = \frac{2GM}{R}", cfg.FONT["section"]),
                   eq(r"R = \frac{2GM}{c^2}", cfg.FONT["section"])).arrange(DOWN, buff=0.45).move_to(DOWN * 0.3)
    scene.play(FadeOut(ask), law.animate.scale(0.7).to_corner(UL, buff=0.6), run_time=0.6)
    for k, step in enumerate(steps):
        scene.play(Write(step), run_time=1.3)
        scene.wait(1.2)
    result = boxed(eq(r"r_s = \frac{2GM}{c^2}", cfg.FONT["section"], cfg.WHITE), buff=0.16).move_to(steps[2])
    play_in(scene, t, 3, ReplacementTransform(steps[2], result.body), FadeIn(result.frame), run_time=1.0)

    # --- 3. A lucky coincidence; the real horizon needs GR -------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(steps[0], steps[1], law)), run_time=0.4)
    scene.play(result.animate.scale(1.25).move_to(UP * 1.6), run_time=0.5)
    luck = chip("Newtonian estimate", cfg.ORANGE, cfg.FONT["body"]).move_to(DOWN * 0.6)
    real = chip("general relativity", cfg.HORIZON, cfg.FONT["body"]).move_to(DOWN * 1.9)
    scene.wait(2.0)
    scene.play(FadeIn(luck, shift=UP * 0.15), run_time=0.8)
    scene.wait(2.0)
    play_in(scene, t, 4, FadeIn(real, shift=UP * 0.15), run_time=0.8)

    # --- 4. Squeeze the Sun to 3 km, the Earth to 9 mm -----------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(luck, real)), result.animate.scale(0.6).to_corner(UR, buff=0.5), run_time=0.7)
    sun = star_disc(LEFT * 3.6 + UP * 0.2, 2.0)
    earth = bead(RIGHT * 3.6 + UP * 0.2, cfg.EARTH_BLUE, 1.2, glow=0.5)
    scene.play(FadeIn(sun, scale=0.9), FadeIn(earth, scale=0.9), run_time=1.0)
    sun_ring = Circle(radius=0.32, stroke_color=cfg.HORIZON, stroke_width=5).move_to(sun.get_center())
    sun_tag = txt(f"≈ {fx(round(rs['sun'] / 1e3))} km", cfg.FONT["section"], cfg.HORIZON).move_to(LEFT * 3.6 + DOWN * 2.3)
    scene.play(sun.animate.scale(0.06), run_time=2.2, rate_func=rush_into)
    scene.play(Create(sun_ring), FadeIn(sun_tag), run_time=0.8)
    marble = VGroup(Circle(radius=0.3, stroke_color=cfg.CYAN, stroke_width=3, fill_color=cfg.BLUE, fill_opacity=0.35),
                    Circle(radius=0.08, stroke_width=0, fill_color=cfg.WHITE, fill_opacity=0.8).shift(UL * 0.12))
    marble.move_to(earth.get_center())
    earth_tag = txt(f"≈ {fx(round(rs['earth'] * 1e3))} mm", cfg.FONT["section"], cfg.HORIZON).move_to(RIGHT * 3.6 + DOWN * 2.3)
    scene.play(earth.animate.scale(0.25), run_time=2.0, rate_func=rush_into)
    scene.play(FadeTransform(earth, marble), FadeIn(earth_tag), run_time=0.8)
    play_in(scene, t, 5, Indicate(marble, color=cfg.WHITE, scale_factor=1.15), run_time=1.0)

    # --- 5. Sagittarius A* and M87* ------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(sun, sun_ring, sun_tag, marble, earth_tag)), run_time=0.6)
    centre = LEFT * 2.6 + DOWN * 0.1
    per_au = 3.2 / (rs["m87"] / pm.AU)
    orbits = VGroup(*[Circle(radius=a * per_au, stroke_color=cfg.GRID, stroke_width=2.5).move_to(centre)
                      for a in (5.2, 9.6, 19.2, pm.NEPTUNE_ORBIT_AU)])
    sun_dot = glow_dot(centre, cfg.GOLD, 0.06)
    neptune = txt("Neptune", cfg.FONT["tiny"], cfg.BLUE).next_to(orbits[-1], DOWN, buff=0.08)
    m87 = Circle(radius=3.2, stroke_color=cfg.HORIZON, stroke_width=6, fill_color=cfg.HORIZON, fill_opacity=0.08).move_to(centre)
    sgr = chip(f"Sgr A*: ≈ {fx(round(rs['sgr_a'] / 1e9))} million km", cfg.GOLD, cfg.FONT["body"])
    m87_tag = chip(f"M87*: ≈ {fx(int(rs['m87'] / 1e12))} billion km", cfg.HORIZON, cfg.FONT["body"])
    VGroup(sgr, m87_tag).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 4.0 + UP * 0.6)
    scene.play(FadeIn(sun_dot), LaggedStart(*[Create(o) for o in orbits], lag_ratio=0.2), FadeIn(neptune), run_time=1.4)
    scene.play(FadeIn(sgr, shift=LEFT * 0.2), run_time=0.7)
    scene.wait(1.8)
    scene.play(GrowFromCenter(m87), FadeIn(m87_tag, shift=LEFT * 0.2), run_time=1.6)
    play_in(scene, t, 6, Indicate(m87, color=cfg.WHITE, scale_factor=1.02), run_time=1.0)

    # --- 6. Directly proportional to mass ------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(orbits, sun_dot, neptune, m87, sgr, m87_tag)), run_time=0.6)
    axes = plot_axes((0, 2.4, 1), (0, 7.5, 3), x_length=6.4, y_length=4.2, at=DOWN * 0.3,
                     x_label=r"M\,/\,M_\odot", y_label=r"r_s\ (\mathrm{km})", x_color=cfg.STAR_SURFACE, y_color=cfg.HORIZON,
                     x_ticks=(1, 2), y_ticks=(3, 6))
    per = rs["sun"] / 1e3
    line = curve_on(axes, lambda m: per * m, 0, 2.3, cfg.HORIZON, samples=4)
    one = glow_dot(axes.c2p(1, per), cfg.WHITE, 0.09)
    two = glow_dot(axes.c2p(2, 2 * per), cfg.WHITE, 0.09)
    guides = VGroup(DashedLine(axes.c2p(1, 0), axes.c2p(1, per), color=cfg.MUTED),
                    DashedLine(axes.c2p(2, 0), axes.c2p(2, 2 * per), color=cfg.MUTED))
    scene.play(Create(axes), run_time=0.8)
    scene.play(Create(line), FadeIn(one), Create(guides[0]), run_time=1.2)
    double = chip("2M → 2rₛ", cfg.GREEN, cfg.FONT["body"]).move_to(UP * 2.9)
    scene.play(FadeIn(two), Create(guides[1]), FadeIn(double), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(two, color=cfg.GREEN, scale_factor=1.6, run_time=s)])
