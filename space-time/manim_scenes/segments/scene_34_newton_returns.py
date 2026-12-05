"""Sequence 34 — Newton returns. A chip: a new theory must explain why the
old one worked. Three conditions tick green (weak gravity, slow motion,
pressure ≪ ρc²) and the field equations shrink, with an arrow, to Poisson's
equation ∇²Φ = 4πGρ. Outside a sphere, Φ = −GM/r, drawn as a computed well
beside it. Then a = −∇Φ = −(GM/r²)r̂: amber arrows around a mass whose lengths
follow the computed 1/r², and a green check: Newton's inverse-square law,
recovered. Two small panels for the tiny extra corrections: an orbit whose
axis turns (exaggerated) and a ray of starlight bent at full strength. Last,
a large cyan region "general relativity" holding a smaller amber one,
"Newton": an excellent approximation inside the deeper theory.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *
from manim_scenes.segments.scene_31_field_equations import field_equation


class Scene34NewtonReturns(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "34")

    # --- 0. Explain the old theory's success ---------------------------------------------------------------
    must = chip("a new theory must explain the old one's success", cfg.WHITE, cfg.FONT["body"]).move_to(UP * 0.2)
    fit_width(must, 12.6)
    play_in(scene, t, 1, FadeIn(must, scale=1.04), run_time=1.0)

    # --- 1. Weak, slow, no pressure: Poisson's equation ------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(must), run_time=0.5)
    conditions = VGroup(*[VGroup(check_mark(0.34), txt(s, cfg.FONT["small"], cfg.WHITE)).arrange(RIGHT, buff=0.2)
                          for s in ("weak gravity", "slow motion", "pressure ≪ ρc²")]).arrange(RIGHT, buff=0.8)
    conditions.move_to(UP * 2.9)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in conditions], lag_ratio=0.4), run_time=2.0)
    law = field_equation(cfg.FONT["title"]).move_to(UP * 1.1)
    fit_width(law, 10.0)
    scene.play(FadeIn(law), run_time=0.8)
    shrink = Arrow(UP * 0.0, DOWN * 0.9, buff=0, stroke_color=cfg.MUTED, stroke_width=5)
    poisson = eq([r"\nabla^2", r"\Phi", "=", r"4\pi G", r"\rho"], cfg.FONT["hero"])
    paint(poisson, {1: cfg.FORCE, 4: cfg.MATTER}).move_to(DOWN * 1.9)
    scene.play(GrowArrow(shrink), run_time=0.6)
    scene.play(Write(poisson), run_time=1.6)
    name = txt("Poisson's equation", cfg.FONT["small"], cfg.MUTED).next_to(poisson, DOWN, buff=0.3)
    play_in(scene, t, 2, FadeIn(name), run_time=0.8)

    # --- 2. Outside a sphere: Φ = −GM/r ---------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(conditions, law, shrink, name)), run_time=0.4)
    scene.play(poisson.animate.scale(0.7).move_to(LEFT * 3.6 + UP * 2.6), run_time=0.6)
    phi = eq([r"\Phi", "=", r"-{G M", r"\over", "r}"], cfg.FONT["title"])
    paint(phi, {0: cfg.FORCE}).move_to(LEFT * 3.6 + UP * 0.4)
    axes = plot_axes((0, 5.0, 1), (-1.4, 0.2, 0.5), x_length=5.6, y_length=4.2, at=RIGHT * 3.2 + DOWN * 0.5,
                     x_label="r", y_label=r"\Phi", x_color=cfg.MEASURE, y_color=cfg.FORCE)
    well = curve_on(axes, lambda r: float(pm.newton_potential(r, 0.5)), 0.37, 4.9, cfg.FORCE)
    scene.play(Write(phi), FadeIn(axes), run_time=1.0)
    play_in(scene, t, 3, Create(well), run_time=1.8)

    # --- 3. a = −∇Φ = −(GM/r²)r̂: Newton recovered ------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(axes, well)), run_time=0.6)
    accel = eq([r"\mathbf a", "=", r"-\nabla\Phi", "=", r"-{G M", r"\over", r"r^2}\,\hat{\mathbf r}"], cfg.FONT["title"])
    paint(accel, {2: cfg.FORCE}).move_to(LEFT * 3.4 + DOWN * 1.5)
    fit_width(accel, 6.4)
    mass_at = RIGHT * 3.4 + DOWN * 0.3
    mass = Circle(radius=0.45, stroke_width=0, fill_color=cfg.MATTER, fill_opacity=1).move_to(mass_at)
    arrows = VGroup()
    for r in (1.2, 1.9, 2.8):
        length = 0.9 * pm.gradient_acceleration(r, 1.0) / pm.gradient_acceleration(1.2, 1.0)
        for k in range(8):
            a = 2 * PI * k / 8 + 0.2 * r
            d = np.array([np.cos(a), np.sin(a), 0])
            arrows.add(Arrow(mass_at + d * r, mass_at + d * (r - max(length, 0.12)), buff=0, stroke_color=cfg.FORCE,
                             stroke_width=4, tip_length=0.14, max_tip_length_to_length_ratio=0.5))
    scene.play(phi.animate.move_to(LEFT * 3.6 + UP * 1.0), run_time=0.4)
    scene.play(Write(accel), FadeIn(mass), run_time=1.0)
    scene.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.03), run_time=1.6)
    recovered = VGroup(check_mark(0.4), txt("Newton's law, recovered", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.25)
    recovered.move_to(LEFT * 3.4 + DOWN * 3.0)
    scene.play(FadeIn(recovered, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 4, Indicate(accel[4:], color=cfg.WHITE), run_time=1.2)

    # --- 4. The rest: tiny corrections ---------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(poisson, phi, accel, mass, arrows, recovered)), run_time=0.7)
    orbit_c, ray_c = LEFT * 3.4 + DOWN * 0.2, RIGHT * 3.4 + DOWN * 0.2
    pts = pm.precessing_orbit(3.0, e=0.5, shift_per_orbit=0.45, samples=900)
    orbit = VMobject(stroke_color=cfg.SPACETIME, stroke_width=3).set_points_smoothly(
        [orbit_c + 1.3 * np.array([x, y, 0]) + LEFT * 0.6 for x, y in pts])
    sun = star_disc(orbit_c + LEFT * 0.6, 0.18, glow=0.5)
    ray_pts = pm.null_geodesic(4.0, x_start=-26.0)
    unit = 0.22
    ray = VMobject(stroke_color=cfg.LIGHT, stroke_width=5).set_points_smoothly(
        [ray_c + unit * np.array([x, y, 0]) for x, y in ray_pts if abs(unit * x) < 2.8 and abs(unit * y) < 2.4])
    sun2 = star_disc(ray_c, 0.35, glow=0.5)
    tags = VGroup(txt("an extra turn of the orbit", cfg.FONT["small"], cfg.SPACETIME).move_to(orbit_c + DOWN * 2.8),
                  txt("full bending of starlight", cfg.FONT["small"], cfg.LIGHT).move_to(ray_c + DOWN * 2.8))
    note = txt("exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(UP * 3.2 + RIGHT * 5.4)
    scene.play(FadeIn(sun), Create(orbit, rate_func=linear), FadeIn(tags[0]), FadeIn(note), run_time=2.4)
    scene.play(FadeIn(sun2), Create(ray, rate_func=linear), FadeIn(tags[1]), run_time=1.8)
    play_in(scene, t, 5, Indicate(VGroup(orbit, ray), color=cfg.WHITE, scale_factor=1.0), run_time=1.2)

    # --- 5. Newton inside Einstein ----------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(orbit, sun, ray, sun2, tags, note)), run_time=0.6)
    outer = Ellipse(width=10.0, height=5.6, stroke_color=cfg.GEOMETRY, stroke_width=4, fill_color=cfg.GEOMETRY,
                    fill_opacity=0.08).move_to(DOWN * 0.4)
    inner = Ellipse(width=4.2, height=2.4, stroke_color=cfg.FORCE, stroke_width=4, fill_color=cfg.FORCE,
                    fill_opacity=0.12).move_to(DOWN * 1.0 + RIGHT * 1.6)
    gr = txt("general relativity", cfg.FONT["body"], cfg.GEOMETRY).move_to(UP * 1.4 + LEFT * 1.4)
    nt = txt("Newton", cfg.FONT["body"], cfg.FORCE).move_to(inner)
    approx = txt("an excellent approximation", cfg.FONT["small"], cfg.FORCE).next_to(inner, DOWN, buff=0.2)
    scene.play(DrawBorderThenFill(outer), FadeIn(gr), run_time=1.2)
    scene.play(DrawBorderThenFill(inner), FadeIn(nt), run_time=1.0)
    scene.play(FadeIn(approx), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(nt, color=cfg.WHITE, scale_factor=1.06, run_time=s)])
