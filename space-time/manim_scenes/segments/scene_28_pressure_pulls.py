"""Sequence 28 — pressure pulls. A box of gas pushes outward on its walls
(amber arrows): pressure, and a question mark beside "gravity". The source of
gravity for a still fluid, ρc² + 3p, with 3p amber; in everyday matter
3p ≪ ρc². A neutron star (white-blue disc) with gravity's coral arrows
pointing in and pressure's amber arrows pushing out: pressure holds it up.
Then the amber 3p grows in the source and the coral arrows lengthen: the
pressure adds to the pull it is fighting. A plot of the computed centre
value 3p/ρc² for Schwarzschild's uniform-density star against compactness
r_s/R: a marker at the typical neutron star reads ≈ 40%. The marker slides
right, the curve shoots up and diverges at the dashed line r_s/R = 8/9
(Buchdahl): no pressure can hold it up. Four chips close: energy,
radiation, momentum, pressure, all counted.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene28PressurePulls(Scene):
    def construct(self) -> None:
        play_scene(self)


def radial_arrows(centre, r_in: float, r_out: float, color: str, count: int = 8, offset: float = 0.0) -> VGroup:
    centre = np.asarray(centre, dtype=float)
    group = VGroup()
    for k in range(count):
        a = 2 * PI * k / count + offset
        d = np.array([np.cos(a), np.sin(a), 0.0])
        group.add(Arrow(centre + d * r_in, centre + d * r_out, buff=0, stroke_color=color, stroke_width=6,
                        max_tip_length_to_length_ratio=0.35, tip_length=0.22))
    return group


def play_scene(scene: Scene) -> None:
    t = start(scene, "28")

    # --- 0. Pressure as a source? ----------------------------------------------------------------------------
    box = gas_box(LEFT * 3.0 + DOWN * 0.2, 3.8, 3.2, 24, 2.2, cfg.CORAL, seed=6)
    pushes = VGroup(*[Arrow(box.get_center() + d * 1.0, box.get_center() + d * (1.0 + 0.9), buff=0, stroke_color=cfg.FORCE,
                            stroke_width=6, tip_length=0.22) for d in (UP * 1.35, DOWN * 1.35, LEFT * 1.6, RIGHT * 1.6)])
    for a, d in zip(pushes, (UP, DOWN, LEFT, RIGHT)):
        a.put_start_and_end_on(box.get_center() + d * (box.frame.height / 2 if d[1] else box.frame.width / 2) - d * 0.1,
                               box.get_center() + d * ((box.frame.height if d[1] else box.frame.width) / 2 + 0.7))
    tag = txt("pressure", cfg.FONT["body"], cfg.FORCE).next_to(box, DOWN, buff=0.9)
    ask = txt("a source of gravity?", cfg.FONT["body"], cfg.GOLD).move_to(RIGHT * 3.6 + UP * 0.2)
    scene.play(FadeIn(box), run_time=0.8)
    scene.play(LaggedStart(*[GrowArrow(a) for a in pushes], lag_ratio=0.15), FadeIn(tag), run_time=1.2)
    play_in(scene, t, 1, FadeIn(ask, shift=LEFT * 0.2), run_time=0.8)

    # --- 1. Negligible every day; enormous in a neutron star ----------------------------------------------------
    beat(scene, t, 1)
    source = eq([r"\text{source}", "=", r"\rho c^2", "+", "3p"], cfg.FONT["title"])
    paint(source, {2: cfg.MATTER, 4: cfg.FORCE}).move_to(RIGHT * 3.4 + UP * 1.4)
    scene.play(FadeOut(ask), Write(source), run_time=1.4)
    tiny = eq([r"3p", r"\ll", r"\rho c^2"], cfg.FONT["section"])
    paint(tiny, {0: cfg.FORCE, 2: cfg.MATTER}).move_to(RIGHT * 3.4 + DOWN * 0.6)
    everyday = txt("everyday matter", cfg.FONT["small"], cfg.MUTED).next_to(tiny, DOWN, buff=0.3)
    scene.play(FadeIn(tiny), FadeIn(everyday), run_time=0.8)
    scene.wait(2.0)
    box.dots.clear_updaters()
    scene.play(FadeOut(VGroup(box, pushes, tag, tiny, everyday)), source.animate.move_to(UP * 3.0), run_time=0.8)
    star_at = LEFT * 3.4 + DOWN * 0.4
    star = star_disc(star_at, 1.1, core=cfg.WHITE, edge=cfg.CYAN, glow=0.8)
    star_tag = txt("neutron star", cfg.FONT["small"], cfg.CYAN).next_to(star, DOWN, buff=0.9)
    play_in(scene, t, 2, FadeIn(star, scale=0.9), FadeIn(star_tag), run_time=1.2)

    # --- 2. Pressure holds it up, and adds to the pull ------------------------------------------------------------
    beat(scene, t, 2)
    pull = radial_arrows(star_at, 2.6, 1.5, cfg.CORAL, count=8, offset=PI / 8)
    push = radial_arrows(star_at, 0.4, 1.0, cfg.FORCE, count=8)
    legend = VGroup(txt("gravity", cfg.FONT["small"], cfg.CORAL), txt("pressure", cfg.FONT["small"], cfg.FORCE))
    legend.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 3.4 + UP * 1.0)
    scene.play(LaggedStart(*[GrowArrow(a) for a in pull], lag_ratio=0.08), FadeIn(legend[0]), run_time=1.2)
    scene.play(LaggedStart(*[GrowArrow(a) for a in push], lag_ratio=0.08), FadeIn(legend[1]), run_time=1.2)
    holds = txt("holds it up", cfg.FONT["body"], cfg.FORCE).move_to(RIGHT * 3.4 + DOWN * 0.6)
    scene.play(FadeIn(holds, shift=UP * 0.15), run_time=0.8)
    scene.wait(1.4)
    bigger = radial_arrows(star_at, 3.0, 1.5, cfg.CORAL, count=8, offset=PI / 8)
    adds = txt("and adds to the pull", cfg.FONT["body"], cfg.CORAL).move_to(RIGHT * 3.4 + DOWN * 1.6)
    scene.play(Indicate(source[4], color=cfg.WHITE, scale_factor=1.3), Transform(pull, bigger), FadeIn(adds), run_time=1.6)
    play_in(scene, t, 3, Indicate(pull, color=cfg.WHITE, scale_factor=1.02), run_time=1.2)

    # --- 3. A uniform-density model: +40% at the centre --------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(star, star_tag, pull, push, legend, holds, adds, source)), run_time=0.7)
    top = 4.0
    axes = plot_axes((0, 1.0, 0.2), (0, top, 1), x_length=9.0, y_length=5.2, at=DOWN * 0.3, x_label="r_s/R",
                     y_label=r"3p/\rho c^2", x_color=cfg.MEASURE, y_color=cfg.FORCE)
    ks = np.linspace(0.0, pm.BUCHDAHL - 1e-4, 4000)
    k_top = float(ks[3 * pm.uniform_star_pressure(ks) <= top][-1])          # where the curve leaves the plot
    curve = curve_on(axes, lambda k: float(3 * pm.uniform_star_pressure(k)), 0.0, k_top, cfg.FORCE)
    k_ns = pm.neutron_star_compactness()
    where = Knob(k_ns)
    marker = always_redraw(lambda: glow_dot(axes.c2p(where.value, float(3 * pm.uniform_star_pressure(where.value))),
                                            cfg.WHITE, 0.11))
    model = txt("uniform-density model", cfg.FONT["small"], cfg.MUTED).move_to(LEFT * 1.6 + UP * 1.0)
    scene.play(FadeIn(axes), FadeIn(model), run_time=0.8)
    scene.play(Create(curve), run_time=1.6)
    pct = txt(f"≈ +{fx(round(100 * pm.pressure_boost(), -1))}%", cfg.FONT["section"], cfg.FORCE)
    typical = txt("typical neutron star", cfg.FONT["small"], cfg.CYAN)
    typical.next_to(axes.c2p(k_ns, 3 * pm.uniform_star_pressure(k_ns)), UP, buff=0.35)
    pct.next_to(typical, UP, buff=0.3)
    scene.add(marker)
    scene.play(FadeIn(pct, shift=UP * 0.1), FadeIn(typical), run_time=0.9)
    play_in(scene, t, 4, Indicate(pct, color=cfg.WHITE), run_time=1.2)

    # --- 4. Squeeze further: the pressure needed runs away --------------------------------------------------
    beat(scene, t, 4)
    wall = DashedLine(axes.c2p(pm.BUCHDAHL, 0), axes.c2p(pm.BUCHDAHL, top), stroke_color=cfg.RED, stroke_width=4)
    wall_tag = eq(r"r_s/R = 8/9", cfg.FONT["label"], cfg.RED).next_to(wall.get_top(), RIGHT, buff=0.15).shift(DOWN * 0.4)
    scene.play(FadeOut(VGroup(pct, typical)), Create(wall), FadeIn(wall_tag), run_time=0.9)
    scene.play(where.to(marker, k_top, rate_func=rate_functions.ease_in_quad), run_time=3.0)
    runaway = Arrow(axes.c2p(k_top, top - 0.3), axes.c2p(k_top, top) + UP * 0.6, buff=0, stroke_color=cfg.FORCE,
                    stroke_width=6, tip_length=0.22)
    infinity = eq(r"\infty", cfg.FONT["section"], cfg.FORCE).next_to(runaway, LEFT, buff=0.2)
    scene.play(GrowArrow(runaway), FadeIn(infinity), run_time=0.6)
    marker.clear_updaters()
    none = txt("no static star in this model", cfg.FONT["body"], cfg.RED).move_to(LEFT * 1.6 + UP * 1.0)
    scene.play(FadeOut(model), run_time=0.4)
    scene.play(FadeIn(none, shift=UP * 0.15), run_time=0.6)
    play_in(scene, t, 5, Indicate(wall, color=cfg.WHITE), run_time=1.2)

    # --- 5. Einstein counts them all ---------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(axes, curve, marker, wall, wall_tag, none, runaway, infinity)), run_time=0.7)
    names = [("energy", cfg.ENERGY), ("radiation", cfg.LIGHT), ("momentum", cfg.FAR_CLOCK), ("pressure", cfg.FORCE)]
    chips = VGroup(*[chip(n, c, cfg.FONT["body"]) for n, c in names]).arrange(RIGHT, buff=0.4)
    fit_width(chips, 13.4)
    chips.move_to(UP * 0.4)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.25), run_time=1.6)
    counted = txt("all of them gravitate", cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 1.4)
    scene.play(FadeIn(counted, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(chips, color=cfg.WHITE, scale_factor=1.02, run_time=s)])
