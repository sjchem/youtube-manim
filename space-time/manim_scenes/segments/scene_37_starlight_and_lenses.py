"""Sequence 37 — starlight and lenses. A gold ray from a distant star passes
the Sun and bends (computed weak-lens path, exaggerated); a dashed line traces
back to where the star appears to be. α = 4GM/(bc²), with b bracketed in
teal. The computed grazing value: ≈ 1.75″. The 1919 eclipse: the Moon's dark
disc over the Sun with its corona, nearby stars pushed outward from their
true places (exaggerated), and a chip "29 May 1919"; chips "then: rough",
"today: precise" with a check. Gravitational lensing, computed from the
point-lens equation: a source galaxy slides behind a lens and its two
images stretch into arcs and then close into an Einstein ring. Last, a
purple map of dark matter, labelled, and "a giant telescope".
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene37StarlightAndLenses(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "37")

    # --- 0. Light passing the Sun: α = 4GM/(bc²) ---------------------------------------------------------------
    sun_at = LEFT * 1.0 + DOWN * 1.2
    sun = star_disc(sun_at, 0.7, glow=0.8)
    b = 1.2
    alpha = 0.5                                                          # exaggerated
    xs = np.linspace(-6.6, 6.6, 160)
    path = pm.weak_lens_path(b, alpha, xs)
    ray = VMobject(stroke_color=cfg.LIGHT, stroke_width=5).set_points_smoothly([sun_at + np.array([x, y, 0]) for x, y in path])
    # The outgoing direction, traced straight back to where the star appears.
    out_dir = ray.get_end() - ray.point_from_proportion(0.9)
    out_dir /= np.linalg.norm(out_dir)
    back = DashedLine(ray.get_end(), ray.get_end() - out_dir * 14.0, stroke_color=cfg.MUTED, stroke_width=3)
    back.put_start_and_end_on(ray.get_end(), ray.get_end() - out_dir * 13.2)
    seen = Star(n=5, outer_radius=0.18, stroke_width=0, fill_color=cfg.LIGHT, fill_opacity=0.6).move_to(back.get_end())
    true = Star(n=5, outer_radius=0.18, stroke_width=0, fill_color=cfg.LIGHT, fill_opacity=1).move_to(ray.get_start())
    eye = glow_dot(ray.get_end(), cfg.WHITE, 0.1)
    scene.play(FadeIn(sun), FadeIn(true), run_time=0.7)
    scene.play(Create(ray, rate_func=linear), run_time=2.0)
    scene.play(FadeIn(eye), Create(back), FadeIn(seen), run_time=1.2)
    note = txt("bend exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 5.4 + DOWN * 3.3)
    law = eq([r"\alpha", "=", r"{4 G M", r"\over", "b", r"c^2}"], cfg.FONT["title"])
    paint(law, {0: cfg.LIGHT, 4: cfg.MEASURE}).move_to(RIGHT * 3.6 + UP * 2.5)
    bracket = DoubleArrow(sun_at, sun_at + UP * b, buff=0, stroke_color=cfg.MEASURE, stroke_width=3, tip_length=0.14)
    b_tag = eq("b", cfg.FONT["label"], cfg.MEASURE).next_to(bracket, LEFT, buff=0.12)
    scene.play(Write(law), FadeIn(note), run_time=1.4)
    play_in(scene, t, 1, GrowFromCenter(bracket), FadeIn(b_tag), run_time=0.9)

    # --- 1. Grazing the Sun: 1.75 arcseconds -----------------------------------------------------------------
    beat(scene, t, 1)
    value = txt(f"grazing the Sun: ≈ {fx(pm.sun_deflection_arcsec(), 2)}″", cfg.FONT["body"], cfg.LIGHT)
    value.move_to(RIGHT * 3.6 + UP * 1.1)
    fit_width(value, 6.6)
    scene.play(FadeIn(value, shift=UP * 0.15), run_time=0.9)
    play_in(scene, t, 2, Indicate(value, color=cfg.WHITE, scale_factor=1.04), run_time=1.2)

    # --- 2. The eclipse of 1919 -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(sun, ray, back, seen, true, eye, law, bracket, b_tag, value, note)), run_time=0.7)
    centre = LEFT * 2.6 + DOWN * 0.2
    corona = halo(2.0, cfg.STAR_SURFACE, layers=8, peak_opacity=0.25).move_to(centre)
    moon = Circle(radius=0.95, stroke_width=0, fill_color=cfg.VOID, fill_opacity=1).move_to(centre)
    rng = np.random.default_rng(19)
    true_pos = []
    for k in range(6):
        a = 2 * PI * k / 6 + rng.uniform(-0.3, 0.3)
        r = rng.uniform(1.5, 2.6)
        true_pos.append(centre + r * np.array([np.cos(a), np.sin(a), 0]))
    stars = VGroup(*[Dot(p, radius=0.07, color=cfg.WHITE) for p in true_pos])
    shifted = [centre + (p - centre) * (1 + 0.22 / np.linalg.norm(p - centre)) for p in true_pos]   # ∝ 1/b, exaggerated
    arrows = VGroup(*[Arrow(p, q, buff=0, stroke_color=cfg.LIGHT, stroke_width=3, tip_length=0.12,
                            max_tip_length_to_length_ratio=0.6) for p, q in zip(true_pos, shifted)])
    date = pm.ECLIPSE_DATE
    when = chip(f"{date[1]} {date[0]} {date[2]}", cfg.GOLD, cfg.FONT["body"]).move_to(RIGHT * 3.4 + UP * 2.4)
    scene.play(FadeIn(corona), FadeIn(moon), FadeIn(stars), FadeIn(when), run_time=1.2)
    scene.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.1),
               *[s.animate.move_to(q) for s, q in zip(stars, shifted)], run_time=1.6)
    shift_note = txt("shifted outward (exaggerated)", cfg.FONT["small"], cfg.LIGHT).move_to(LEFT * 2.6 + DOWN * 3.2)
    scene.play(FadeIn(shift_note), run_time=0.6)
    scene.wait(3.2)
    rough = chip("1919: rough", cfg.MUTED, cfg.FONT["body"]).move_to(RIGHT * 3.4 + UP * 0.6)
    precise = VGroup(check_mark(0.36), txt("today: precise agreement", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.2)
    precise.move_to(RIGHT * 3.4 + DOWN * 0.6)
    fit_width(precise, 6.4)
    scene.play(FadeIn(rough), run_time=0.6)
    scene.wait(1.0)
    play_in(scene, t, 3, FadeIn(precise, shift=UP * 0.1), run_time=0.8)

    # --- 3. Lensing: arcs and an Einstein ring --------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(corona, moon, stars, arrows, when, shift_note, rough, precise)), run_time=0.7)
    lens_at = DOWN * 0.2
    theta_e = 1.5
    lens = glow_blob(lens_at, 1.0, 0.8, cfg.STAR_SURFACE, peak=0.5)
    offset = Knob(2.6)
    rng = np.random.default_rng(37)
    rr = 0.32 * np.sqrt(rng.uniform(0, 1, 420))                # points filling the source galaxy's disc
    aa = rng.uniform(0, 2 * PI, 420)
    disc = np.column_stack([rr * np.cos(aa), rr * np.sin(aa)])

    def images():
        # Every source point maps to two image points (point-lens equation), so arcs and the ring emerge.
        source = disc + np.array([offset.value, 0.25 * offset.value])
        outer, inner = pm.lens_images(source, theta_e)
        pts = np.vstack([outer, inner])
        return VGroup(*[Dot(lens_at + np.array([x, y, 0]), radius=0.035, color=cfg.CYAN, fill_opacity=0.8)
                        for x, y in pts])

    lensed = always_redraw(images)
    src = always_redraw(lambda: DashedVMobject(Circle(radius=0.32, stroke_color=cfg.MUTED, stroke_width=2).move_to(
        lens_at + np.array([offset.value, 0.25 * offset.value, 0])), num_dashes=16))
    tags = VGroup(txt("lensing galaxy", cfg.FONT["small"], cfg.STAR_SURFACE).move_to(LEFT * 4.6 + UP * 2.6),
                  txt("images of a distant galaxy", cfg.FONT["small"], cfg.CYAN).move_to(LEFT * 4.4 + DOWN * 3.0),
                  txt("true position", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 4.8 + UP * 2.6))
    scene.play(FadeIn(lens), FadeIn(tags[0]), run_time=0.8)
    scene.add(src, lensed)
    scene.play(FadeIn(tags[1]), FadeIn(tags[2]), run_time=0.6)
    scene.play(offset.to(lensed, 0.9, rate_func=smooth), run_time=3.0)
    arcs = chip("stretched arcs", cfg.CYAN, cfg.FONT["small"]).move_to(RIGHT * 4.4 + DOWN * 2.0)
    scene.play(FadeIn(arcs), run_time=0.6)
    scene.play(offset.to(lensed, 0.0, rate_func=smooth), run_time=2.4)
    ring = chip("an Einstein ring", cfg.CYAN, cfg.FONT["small"]).move_to(RIGHT * 4.4 + DOWN * 2.0)
    scene.play(FadeOut(arcs), run_time=0.4)
    play_in(scene, t, 4, FadeIn(ring), run_time=0.5)

    # --- 4. A giant telescope; mapping dark matter ----------------------------------------------------------------
    beat(scene, t, 4)
    lensed.clear_updaters()
    src.clear_updaters()
    telescope = txt("a giant telescope", cfg.FONT["body"], cfg.GOLD).move_to(UP * 3.0)
    scene.play(FadeIn(telescope, shift=DOWN * 0.15), FadeOut(VGroup(tags[1:], ring)), run_time=0.8)
    dark = glow_blob(lens_at + RIGHT * 0.3, 5.2, 3.6, cfg.PURPLE, peak=0.3, angle=0.3)
    dm = txt("dark matter, mapped by lensing", cfg.FONT["small"], cfg.PURPLE).move_to(DOWN * 3.1)
    scene.play(FadeIn(dark), FadeIn(dm), run_time=1.4)
    finish(scene, t, fill=lambda s: [Indicate(telescope, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
