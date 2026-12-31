"""Sequence 33 — why so weak, and Lambda. The coupling κ = 8πG/c⁴ in gold,
then its computed value ≈ 2.1 × 10⁻⁴³ m/J. Two schematic grids: an everyday
lump of energy barely bends its grid; a star (and chips: stars, black holes,
galaxies) bends its grid strongly. A caution: the same κ in other units,
≈ 2.1 × 10⁻⁴⁸ cm/erg (computed), so the number alone isn't the story. Λ in
violet, with a 1917 chip, highlighted in the field equations. A computed
flat-universe scale factor a(t) (matter + Λ) curves first down then up, the
turn marked: slowing, then accelerating; galaxies spread faster and faster.
Chips: dark energy; even empty space has gravitational properties.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *
from manim_scenes.segments.scene_31_field_equations import field_equation


class Scene33WeakAndLambda(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "33")

    # --- 0. The coupling κ -----------------------------------------------------------------------------------
    kappa = eq([r"\kappa", "=", r"{8\pi G", r"\over", r"c^4}"], cfg.FONT["hero"])
    paint(kappa, {0: cfg.GOLD, 2: cfg.GOLD, 3: cfg.GOLD, 4: cfg.GOLD}).move_to(UP * 1.4)
    scene.play(Write(kappa), run_time=1.6)
    scene.wait(3.0)
    value = eq(rf"\approx {sci(pm.kappa(), 1)}\ \text{{m/J}}", cfg.FONT["title"], cfg.WHITE).move_to(DOWN * 0.8)
    scene.play(FadeIn(value, shift=UP * 0.15), run_time=1.0)
    play_in(scene, t, 1, Indicate(value, color=cfg.GOLD, scale_factor=1.04), run_time=1.4)

    # --- 1. Ordinary energy barely curves spacetime -------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(kappa), run_time=0.4)
    scene.play(value.animate.scale(0.75).move_to(UP * 3.0), run_time=0.6)
    left_c, right_c = LEFT * 3.6 + DOWN * 0.4, RIGHT * 3.6 + DOWN * 0.4
    small = warped_grid(lambda: [(left_c, 0.06)], centre=left_c, width=5.0, height=3.8, lines=13, strength=0.9, reach=1.2)
    big = warped_grid(lambda: [(right_c, 1.3)], centre=right_c, width=5.0, height=3.8, lines=13, strength=0.9, reach=1.2)
    small.clear_updaters()
    big.clear_updaters()
    lump = glow_dot(left_c, cfg.MATTER, 0.1)
    star = star_disc(right_c, 0.42, glow=0.6)
    tags = VGroup(txt("everyday energy", cfg.FONT["small"], cfg.MATTER).next_to(small, DOWN, buff=0.2),
                  txt("stars, black holes, galaxies", cfg.FONT["small"], cfg.LIGHT).next_to(big, DOWN, buff=0.2))
    sketch = txt("schematic", cfg.FONT["tiny"], cfg.MUTED).move_to(DOWN * 3.4)
    scene.play(FadeIn(small), FadeIn(lump), FadeIn(tags[0]), run_time=1.0)
    scene.wait(1.6)
    scene.play(FadeIn(big), FadeIn(star), FadeIn(tags[1]), FadeIn(sketch), run_time=1.0)
    play_in(scene, t, 2, Indicate(big, color=cfg.WHITE, scale_factor=1.0), run_time=1.4)

    # --- 2. A caution: the number depends on units ---------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(small, big, lump, star, tags, sketch)), value.animate.scale(1 / 0.75).move_to(UP * 1.4),
               run_time=0.9)
    other = eq(rf"\approx {sci(pm.kappa_cgs(), 1)}\ \text{{cm/erg}}", cfg.FONT["title"], cfg.MUTED).move_to(DOWN * 0.2)
    scene.play(FadeIn(other, shift=UP * 0.15), run_time=0.9)
    same = txt("same coupling, different units", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 1.8)
    scene.play(FadeIn(same), run_time=0.8)
    scene.wait(1.6)
    story = txt("not the full story of gravity's weakness", cfg.FONT["small"], cfg.MUTED).move_to(DOWN * 2.8)
    play_in(scene, t, 3, FadeIn(story), run_time=0.8)

    # --- 3. Λ: Einstein, 1917 --------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(value, other, same, story)), run_time=0.6)
    law = field_equation(cfg.FONT["title"]).move_to(UP * 2.6)
    fit_width(law, 11.0)
    lam = eq(r"\Lambda", cfg.FONT["hero"] * 1.6, cfg.PURPLE).move_to(LEFT * 3.2 + DOWN * 0.6)
    year = chip(str(pm.HISTORY["lambda"]), cfg.GOLD, cfg.FONT["body"]).move_to(RIGHT * 2.0 + DOWN * 0.2)
    models = txt("models of the whole universe", cfg.FONT["small"], cfg.MUTED).next_to(year, DOWN, buff=0.3)
    scene.play(FadeIn(law), run_time=0.8)
    scene.play(Indicate(law[2], color=cfg.WHITE, scale_factor=1.3), FadeIn(lam, scale=0.6), run_time=1.2)
    scene.play(FadeIn(year), FadeIn(models), run_time=0.8)
    play_in(scene, t, 4, Indicate(law[2:4], color=cfg.WHITE, scale_factor=1.15), run_time=1.0)

    # --- 4. The accelerating universe ----------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(lam, year, models)), law.animate.scale(0.75).move_to(UP * 3.15), run_time=0.8)
    axes = plot_axes((0, 1.6, 0.4), (0, 2.6, 1), x_length=6.0, y_length=4.0, at=LEFT * 3.4 + DOWN * 0.4, x_label="t",
                     y_label="a", x_color=cfg.MUTED, y_color=cfg.SPACETIME)
    curve = curve_on(axes, lambda x: float(pm.lcdm_scale_factor(x)), 0.0, 1.55, cfg.SPACETIME)
    turn = pm.lcdm_turnaround()
    mark = glow_dot(axes.c2p(turn, float(pm.lcdm_scale_factor(turn))), cfg.PURPLE, 0.11)
    slowing = txt("slowing", cfg.FONT["small"], cfg.MUTED).next_to(axes.c2p(0.3, 0.45), RIGHT, buff=0.1).shift(DOWN * 0.1)
    speeding = txt("accelerating", cfg.FONT["small"], cfg.PURPLE).next_to(axes.c2p(1.0, 1.7), LEFT, buff=0.2)
    model = txt("matter + Λ, flat universe", cfg.FONT["tiny"], cfg.MUTED).next_to(axes, DOWN, buff=0.1)
    scene.play(FadeIn(axes), FadeIn(model), run_time=0.7)
    scene.play(Create(curve, rate_func=linear), run_time=2.4)
    scene.play(FadeIn(mark, scale=1.5), FadeIn(slowing), FadeIn(speeding), run_time=0.8)
    clock = Knob(0.3)
    rng = np.random.default_rng(21)
    seeds = rng.uniform(-1.0, 1.0, (26, 2))
    box_c = RIGHT * 3.6 + DOWN * 0.6
    galaxies = always_redraw(lambda: VGroup(*[glow_dot(box_c + 1.6 * float(pm.lcdm_scale_factor(clock.value)) * np.array([x, y * 0.85, 0]),
                                                       cfg.LIGHT, 0.06) for x, y in seeds
                                              if abs(1.6 * float(pm.lcdm_scale_factor(clock.value)) * x) < 3.1
                                              and abs(1.6 * float(pm.lcdm_scale_factor(clock.value)) * y * 0.85) < 1.8]))
    scene.add(galaxies)
    scene.play(clock.to(galaxies, 1.5, rate_func=linear), run_time=3.6)
    galaxies.clear_updaters()
    dark = chip("dark energy", cfg.PURPLE, cfg.FONT["body"]).move_to(RIGHT * 3.6 + UP * 1.9)
    scene.play(FadeIn(dark, shift=UP * 0.15), run_time=0.8)
    scene.wait(1.4)
    empty = txt("even empty space can gravitate", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.3)
    fit_width(empty, 12.0)
    scene.play(FadeOut(model), run_time=0.3)
    scene.play(FadeIn(empty, shift=UP * 0.15), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(dark, color=cfg.WHITE, scale_factor=1.04, run_time=s)])
