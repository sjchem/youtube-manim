"""Scene 07 — dark stars. A golden star sheds light in every direction. Over
the curved limb of a planet, three balls are thrown straight up at 0.6, 0.85
and 1.08 times the escape speed (computed trajectories under inverse-square
gravity): the first falls back, the second climbs higher and falls back, the
third never returns. v_e = √(2GM/R) is written large with M and R lit, then
computed escape speeds for the Earth (11 km/s) and the Sun (618 km/s). John
Michell (1783, medallion) imagines a star so compact that v_e > c: Newtonian
light corpuscles rise from its surface and fall back, and the star goes dark.
Laplace (1796). But a nearby ship still catches light that climbed partway
up, so a dark star is not a black hole: a purple chip says a true black hole
needs a new picture of space and time.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene07DarkStars(Scene):
    def construct(self) -> None:
        play_scene(self)


def thrown(x: float, v: float, clock: Knob, surface: float, scale: float, color: str, duration: float = 9.0) -> VGroup:
    """A ball thrown straight up at v (in units of escape speed), following the computed r(t)."""
    path = pm.vertical_throw(v, duration, steps=600)
    ball = glow_dot([x, surface, 0], color, 0.13)

    def place(m):
        r = float(np.interp(clock.value, path[:, 0], path[:, 1]))
        m.move_to([x, surface + 0.13 + (r - 1.0) * scale, 0])
    ball.add_updater(place)
    trail = TracedPath(ball.get_center, stroke_color=color, stroke_width=4, stroke_opacity=0.5)
    return VGroup(trail, ball)


def play_scene(scene: Scene) -> None:
    t = start(scene, "07")

    # --- 0. A star that traps light ----------------------------------------------------------------------------
    star = bead(ORIGIN + UP * 0.2, cfg.STAR_SURFACE, 1.1, glow=1.3)
    rays = VGroup(*[Line(star.get_center() + 1.3 * np.array([np.cos(a), np.sin(a), 0]),
                         star.get_center() + 3.2 * np.array([np.cos(a), np.sin(a), 0]), stroke_color=cfg.GOLD,
                         stroke_width=4, stroke_opacity=0.7) for a in np.linspace(0, 2 * np.pi, 14, endpoint=False)])
    scene.play(FadeIn(star, scale=0.8), run_time=0.8)
    play_in(scene, t, 1, LaggedStart(*[Create(r) for r in rays], lag_ratio=0.05), run_time=1.6)

    # --- 1. Throw it fast enough, and it never comes back -------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(star), FadeOut(rays), run_time=0.5)
    surface = -2.3
    planet = Arc(radius=14.0, start_angle=PI / 2 - 0.62, angle=1.24, arc_center=[0, surface - 14.0, 0],
                 stroke_color=cfg.EARTH_BLUE, stroke_width=8)
    ground = Sector(radius=14.0, start_angle=PI / 2 - 0.62, angle=1.24, arc_center=[0, surface - 14.0, 0],
                    stroke_width=0, fill_color=cfg.EARTH_BLUE, fill_opacity=0.22)
    scene.play(FadeIn(ground), Create(planet), run_time=0.8)
    clocks = [Knob(0.0) for _ in range(3)]
    holder = VGroup()
    scene.add(holder)
    balls = VGroup()
    for clock, x, v, color, label in zip(clocks, (-3.6, 0.0, 3.6), (0.6, 0.85, 1.08), (cfg.CYAN, cfg.CYAN, cfg.GREEN),
                                         ("slow", "faster", "fast enough")):
        limb = surface - 14.0 + np.sqrt(14.0 ** 2 - x * x)      # the planet's curved surface under this ball
        ball = thrown(x, v, clock, limb, 2.0, color)
        tag = txt(label, cfg.FONT["small"], color).move_to([x, limb - 0.5, 0])
        balls.add(ball, tag)
        scene.add(ball)
        scene.play(FadeIn(tag), run_time=0.4)
        drive(holder, clock, 1.6)
        scene.wait(2.4)
    escape_word = chip("escape velocity", cfg.GREEN, cfg.FONT["section"]).move_to(UP * 3.3 + LEFT * 3.6)
    play_in(scene, t, 2, FadeIn(escape_word, shift=DOWN * 0.15), run_time=0.8)

    # --- 2. v_e = sqrt(2GM/R) ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    holder.clear_updaters()
    for part in balls:
        for m in part.get_family():
            m.clear_updaters()
    scene.play(FadeOut(VGroup(planet, ground, balls, escape_word)), run_time=0.6)
    law = eq([r"v_e", r"=", r"\sqrt{\frac{2G", r"M", r"}{", r"R", r"}}"], 80)
    paint(law, {0: cfg.GREEN, 3: cfg.STAR_SURFACE, 5: cfg.CYAN}).move_to(UP * 0.8)
    scene.play(Write(law), run_time=1.6)
    more = VGroup(txt("more mass", cfg.FONT["body"], cfg.STAR_SURFACE), txt("smaller radius", cfg.FONT["body"], cfg.CYAN))
    more.arrange(RIGHT, buff=1.4).move_to(DOWN * 1.4)
    up_arrow = eq(r"\Rightarrow\ v_e\uparrow", cfg.FONT["section"], cfg.GREEN).next_to(more, DOWN, buff=0.35)
    scene.play(Indicate(law[3], color=cfg.WHITE), FadeIn(more[0]), run_time=1.0)
    scene.play(Indicate(law[5], color=cfg.WHITE), FadeIn(more[1]), run_time=1.0)
    play_in(scene, t, 3, FadeIn(up_arrow), run_time=0.8)

    # --- 3. Earth and Sun ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(more, up_arrow)), law.animate.scale(0.62).to_edge(UP, buff=0.7), run_time=0.7)
    earth = bead(LEFT * 3.6 + DOWN * 0.3, cfg.EARTH_BLUE, 0.7, glow=0.8)
    sun = bead(RIGHT * 3.6 + DOWN * 0.3, cfg.STAR_SURFACE, 1.3, glow=1.2)
    v_earth = pm.escape_velocity(pm.M_EARTH, pm.R_EARTH) / 1e3
    v_sun = pm.escape_velocity(pm.M_SUN, pm.R_SUN) / 1e3
    tag_e = txt(f"{fx(round(v_earth))} km/s", cfg.FONT["section"], cfg.WHITE).move_to(earth.get_center() + DOWN * 1.35)
    tag_s = txt(f"{fx(round(v_sun))} km/s", cfg.FONT["section"], cfg.WHITE).move_to(sun.get_center() + DOWN * 1.95)
    scene.play(FadeIn(earth, scale=0.8), FadeIn(tag_e), run_time=0.8)
    play_in(scene, t, 4, FadeIn(sun, scale=0.8), FadeIn(tag_s), run_time=0.8)

    # --- 4. Michell's dark star ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(earth, sun, tag_e, tag_s, law)), run_time=0.6)
    michell = portrait("michell", "John Michell", pm.HISTORY["michell"], height=3.0).move_to(LEFT * 4.8 + UP * 0.3)
    scene.play(FadeIn(michell, shift=RIGHT * 0.2), run_time=1.0)
    dark = bead(RIGHT * 2.0 + DOWN * 0.4, cfg.STAR_SURFACE, 1.0, glow=1.0)
    faster = eq(r"v_e > c", cfg.FONT["title"], cfg.WARNING).next_to(dark, UP, buff=0.9)
    scene.play(FadeIn(dark, scale=0.6), run_time=1.0)
    play_in(scene, t, 5, Write(faster), run_time=1.2)

    # --- 5. Its light falls back: a dark star -------------------------------------------------------------------
    beat(scene, t, 5)
    light_clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    corpuscles = VGroup()
    for k, x in enumerate(np.linspace(-0.7, 0.7, 5)):
        path = pm.vertical_throw(0.75 + 0.03 * k, 8.0, steps=500)
        dot = glow_dot(dark.get_top() + RIGHT * x, cfg.GOLD, 0.07)

        def rise(m, path=path, x=x, k=k):
            r = float(np.interp(light_clock.value - 0.35 * k, path[:, 0], path[:, 1]))
            m.move_to(dark.get_top() + RIGHT * x + UP * (r - 1.0) * 1.7)
        dot.add_updater(rise)
        corpuscles.add(dot)
    scene.add(corpuscles)
    drive(motor, light_clock, 1.4)
    scene.play(FadeOut(faster), run_time=0.4)
    scene.wait(3.4)
    play_in(scene, t, 6, dark.animate.set_color(mu.shade(cfg.STAR_SURFACE, 0.25)), run_time=2.0)

    # --- 6. Laplace, 1796 ----------------------------------------------------------------------------------------
    beat(scene, t, 6)
    laplace = portrait("laplace", "Pierre-Simon Laplace", pm.HISTORY["laplace"], height=3.0).move_to(LEFT * 4.8 + UP * 0.3)
    play_in(scene, t, 7, fade_through(michell, laplace), run_time=1.0)

    # --- 7. Not a true black hole --------------------------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(FadeOut(laplace), run_time=0.6)
    ship = rocket_icon(0.9).rotate(PI / 2).move_to(dark.get_center() + UP * 2.2 + RIGHT * 1.8)
    near_tag = txt("close by: sees it", cfg.FONT["small"], cfg.GREEN).next_to(ship, RIGHT, buff=0.3)
    seen = DashedLine(dark.get_top() + UP * 0.6, ship.get_left(), color=cfg.GOLD, dash_length=0.12, stroke_width=3)
    scene.play(FadeIn(ship), Create(seen), FadeIn(near_tag), run_time=1.2)
    scene.wait(3.0)
    needs = chip("general relativity", cfg.HORIZON, cfg.FONT["body"]).move_to(DOWN * 3.1)
    fit_width(needs, 13.4)
    scene.play(FadeIn(needs, shift=UP * 0.15), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(needs, color=cfg.WHITE, scale_factor=1.02, run_time=s)])
