"""Scene 11 — what the collapse leaves behind. A glowing axis of leftover
core mass (in Suns) runs across the frame. Above the light end, a white dwarf
sits beside the Earth at the same size (electron pressure). Past the 1.4 mark,
a tiny blue-white neutron star sits on a 25 km scale bar — city-sized —
(neutron pressure and nuclear forces). An orange translucent band from 2 to 3
Suns marks the uncertain Tolman–Oppenheimer–Volkoff limit. Beyond it, a star
collapses and a small lensed black hole forms; a second star simply fades
into it with no explosion. Then the Earth and a person appear with their
computed Schwarzschild radii: about 9 mm and about 10⁻²⁵ m.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene11Remnants(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "11")
    y_axis = -1.9
    x_of = lambda m: -6.6 + 2.95 * m  # noqa: E731   (core mass in Suns -> screen x)

    # --- 0. The leftover core decides ---------------------------------------------------------------------------
    axis = Arrow([-6.6, y_axis, 0], [6.9, y_axis, 0], buff=0, stroke_width=5, color=cfg.MUTED, tip_length=0.25)
    ticks = VGroup()
    for m in (1, 2, 3, 4):
        mark = Line([x_of(m), y_axis - 0.1, 0], [x_of(m), y_axis + 0.1, 0], stroke_color=cfg.MUTED, stroke_width=3)
        ticks.add(mark, txt(str(m), cfg.FONT["tiny"], cfg.MUTED).next_to(mark, DOWN, buff=0.12))
    decorative(ticks)
    unit = txt("core mass (Suns)", cfg.FONT["small"], cfg.MUTED).move_to([-4.6, y_axis - 0.85, 0])
    scene.play(GrowArrow(axis), FadeIn(ticks), FadeIn(unit), run_time=1.2)
    play_in(scene, t, 1, Wait(0.1), run_time=0.1)

    # --- 1. A white dwarf, the size of the Earth ---------------------------------------------------------------
    beat(scene, t, 1)
    chandra = DashedLine([x_of(pm.CHANDRASEKHAR_MSUN), y_axis, 0], [x_of(pm.CHANDRASEKHAR_MSUN), 2.8, 0], color=cfg.MUTED,
                         dash_length=0.15, stroke_width=3)
    chandra_tag = txt(f"{fx(pm.CHANDRASEKHAR_MSUN, 1)}", cfg.FONT["small"], cfg.WHITE).next_to(chandra, UP, buff=0.1)
    dwarf = bead([x_of(0.7) - 0.5, 0.4, 0], cfg.WHITE, 0.42, glow=1.0)
    earth = bead([x_of(0.7) + 0.55, 0.4, 0], cfg.EARTH_BLUE, 0.42, glow=0.4)
    dwarf_tag = txt("white dwarf", cfg.FONT["small"], cfg.WHITE).move_to([x_of(0.7), 1.5, 0])
    same_size = txt("≈ Earth-sized", cfg.FONT["tiny"], cfg.EARTH_BLUE).move_to([x_of(0.7), -0.55, 0])
    scene.play(FadeIn(dwarf, scale=0.6), FadeIn(dwarf_tag), run_time=0.9)
    scene.play(FadeIn(earth, scale=0.6), FadeIn(same_size), run_time=0.8)
    play_in(scene, t, 2, Create(chandra), FadeIn(chandra_tag), run_time=0.8)

    # --- 2. A neutron star, the size of a city -----------------------------------------------------------------
    beat(scene, t, 2)
    ns_x = x_of(1.8)
    neutron = bead([ns_x, 0.4, 0], cfg.NEUTRON, 0.16, glow=1.6)
    beams = VGroup(Line([ns_x, 0.4, 0], [ns_x - 0.5, 1.3, 0], stroke_color=cfg.CYAN, stroke_width=3, stroke_opacity=0.6),
                   Line([ns_x, 0.4, 0], [ns_x + 0.5, -0.5, 0], stroke_color=cfg.CYAN, stroke_width=3, stroke_opacity=0.6))
    ns_tag = txt("neutron star", cfg.FONT["small"], cfg.NEUTRON).move_to([ns_x, 1.5, 0])
    city = scale_bar(1.0, f"≈ {fx(2 * pm.NEUTRON_STAR_KM, 0)} km", at=[ns_x, -0.4, 0], color=cfg.MUTED,
                     label_size=cfg.FONT["tiny"])
    scene.play(FadeIn(neutron, scale=0.4), FadeIn(beams), FadeIn(ns_tag), run_time=1.0)
    scene.play(beams.animate.rotate(PI, about_point=[ns_x, 0.4, 0]), run_time=2.0, rate_func=linear)
    scene.play(FadeIn(city), beams.animate.rotate(PI, about_point=[ns_x, 0.4, 0]), run_time=2.0, rate_func=linear)
    play_in(scene, t, 3, beams.animate.rotate(PI, about_point=[ns_x, 0.4, 0]), run_time=2.0, rate_func=linear)

    # --- 3. The TOV limit: around two to three Suns, uncertain ------------------------------------------------------
    beat(scene, t, 3)
    lo, hi = pm.TOV_RANGE_MSUN
    band = Rectangle(width=x_of(hi) - x_of(lo), height=4.4, stroke_width=0, fill_color=cfg.ORANGE,
                     fill_opacity=0.18).move_to([(x_of(lo) + x_of(hi)) / 2, y_axis + 2.2, 0])
    edges = VGroup(*[DashedLine([x_of(m), y_axis, 0], [x_of(m), y_axis + 4.4, 0], color=cfg.ORANGE, dash_length=0.15,
                                stroke_width=3) for m in (lo, hi)])
    tov = txt("TOV limit", cfg.FONT["small"], cfg.ORANGE).move_to([(x_of(lo) + x_of(hi)) / 2, 2.85, 0])
    unsure = txt("uncertain", cfg.FONT["tiny"], cfg.ORANGE).next_to(tov, DOWN, buff=0.24)
    scene.play(FadeIn(band), Create(edges), FadeIn(tov), run_time=1.2)
    scene.wait(2.6)
    play_in(scene, t, 4, FadeIn(unsure), Indicate(band, color=cfg.ORANGE, scale_factor=1.02), run_time=1.2)

    # --- 4. Beyond it: a black hole is born --------------------------------------------------------------------
    beat(scene, t, 4)
    bh_x = x_of(3.9)
    falling = bead([bh_x, 0.4, 0], cfg.STAR_SURFACE, 0.8, glow=1.2)
    scene.play(FadeIn(falling, scale=0.8), run_time=0.7)
    hole, _ = hero(scene, [bh_x, 0.4, 0], zoom=0.16, inclination=1.32, stars=False)
    bh_tag = txt("black hole", cfg.FONT["small"], cfg.HORIZON).move_to([bh_x, 1.5, 0])
    scene.play(falling.animate(rate_func=rush_into).scale(0.05).set_opacity(0), hole.tween("presence", 1.0),
               FadeIn(bh_tag), run_time=2.2)
    play_in(scene, t, 5, hole.tween("zoom", 0.19), run_time=1.6)

    # --- 5. Some collapse without an explosion -----------------------------------------------------------------
    beat(scene, t, 5)
    quiet = bead([bh_x - 1.5, 2.3, 0], cfg.STAR_SURFACE, 0.45, glow=0.8)
    silent = txt("no explosion", cfg.FONT["tiny"], cfg.MUTED).move_to([bh_x, -0.7, 0])
    scene.play(FadeIn(quiet), run_time=0.5)
    play_in(scene, t, 6, quiet.animate.move_to([bh_x, 0.4, 0]).scale(0.05).set_opacity(0), FadeIn(silent), run_time=2.4)

    # --- 6. Even the Earth. Even you. -------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(axis, ticks, unit, chandra, chandra_tag, dwarf, earth, dwarf_tag, same_size, neutron, beams,
                              ns_tag, city, band, edges, tov, unsure, bh_tag, silent)), hole.tween("presence", 0.0),
               run_time=0.8)
    retire(scene, hole)
    rs = pm.rs_table()
    planet = bead(LEFT * 3.6 + UP * 0.3, cfg.EARTH_BLUE, 1.5, glow=0.6)
    planet_tag = eq(rf"r_s \approx {fx(round(rs['earth'] * 1e3))}\ \mathrm{{mm}}", cfg.FONT["section"], cfg.HORIZON)
    planet_tag.move_to(planet.get_center() + DOWN * 2.3)
    speck = glow_dot(planet.get_center(), cfg.HORIZON, 0.06)
    person = astronaut(2.6).move_to(RIGHT * 3.6 + UP * 0.3)
    person_tag = eq(rf"r_s \approx {sci(rs['human'], 0)}\ \mathrm{{m}}", cfg.FONT["section"], cfg.HORIZON)
    person_tag.move_to(person.get_center() + DOWN * 2.3)
    scene.play(FadeIn(planet, scale=0.8), run_time=0.8)
    scene.play(FadeIn(speck, scale=3), FadeIn(planet_tag), run_time=1.0)
    scene.wait(1.4)
    scene.play(FadeIn(person, shift=UP * 0.2), run_time=0.8)
    play_in(scene, t, 7, FadeIn(person_tag), run_time=0.8)

    # --- 7. A completely different challenge ------------------------------------------------------------------
    beat(scene, t, 7)
    finish(scene, t, fill=lambda s: [Indicate(speck, color=cfg.WHITE, scale_factor=2.0, run_time=s)])
