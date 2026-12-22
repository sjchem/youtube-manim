"""Scene 15 — Counting the invisible.

A ``PopulationGrid`` of 200 acetic-acid molecules, all drawn grey with a big
"?": "how many have split into ions?". Two amber bars: the measured Λm and the
limiting Λm° (every molecule ionised); the short one is a fraction of the long
one. Name: α ≈ Λm / Λm° ("dilute solution").

Worked example (``cm.DISSOC``): 0.0010 M acetic acid, "measured Λm = 49.0
S cm²/mol (illustrative)". α = 49.0 / 390.7 ≈ 0.125 (boxed), "1 molecule in
8"; the grid lights up 25 of its 200 molecules as H₃O⁺ + CH₃COO⁻. Amounts:
three chips — CH₃COOH c(1 − α) = 0.000875 M; H₃O⁺ cα = 0.000125 M;
CH₃COO⁻ cα = 0.000125 M. Then K_a = c α² / (1 − α) ≈ 1.8 × 10⁻⁵ (boxed).
Last: "an electrical reading → molecules counted → an equilibrium constant".
"""

from manim_scenes.lesson_flow import *


class Scene15Alpha(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "Counting the invisible")
    D = cm.DISSOC
    total = cm.POP.total
    n_split = ValueTracker(0.0)

    # --- 0. how much has split? -----------------------------------------------------------------------------------------------
    grid = PopulationGrid(n_split.get_value, at=[-3.65, 0.3, 0], gap=0.3, churn=0.5, seed=8)
    q = txt("?", 150, cfg.GOLD).move_to(grid)
    ask = lines("how many", "have split", "into ions?", color=cfg.GOLD, size=cfg.FONT["section"]).move_to([3.8, 0.3, 0])
    scene.play(FadeIn(grid), run_time=0.8)
    scene.play(FadeIn(q, scale=1.2), FadeIn(ask), run_time=0.8)
    play_in(scene, t, 1, Indicate(q, color=cfg.WHITE), run_time=0.9)

    # --- 1. α ≈ Λm / Λm° ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ask), FadeOut(q), run_time=0.4)
    base_y = -2.1
    top = D.limiting
    bars = VGroup(*[Rectangle(width=1.0, height=2.8 * v / top, stroke_width=0, fill_color=cfg.MOLAR, fill_opacity=0.9)
                    .move_to([x, base_y, 0], aligned_edge=DOWN) for v, x in ((D.molar, 2.4), (D.limiting, 4.6))])
    names = VGroup(eq(r"\Lambda_m", cfg.FONT["body"], cfg.MOLAR).next_to([2.4, base_y, 0], DOWN, buff=0.2),
                   eq(r"\Lambda_m^\circ", cfg.FONT["body"], cfg.MOLAR).next_to([4.6, base_y, 0], DOWN, buff=0.2))
    meaning = VGroup(txt("measured", cfg.FONT["small"], cfg.MUTED).next_to(bars[0], UP, buff=0.15),
                     txt("all ionised", cfg.FONT["small"], cfg.MUTED).next_to(bars[1], UP, buff=0.15))
    scene.play(*[GrowFromEdge(b, DOWN) for b in bars], FadeIn(names), FadeIn(meaning), run_time=1.0)
    scene.wait(1.6)
    rule = eq_chip(r"\alpha \approx \frac{\Lambda_m}{\Lambda_m^\circ}", cfg.ALPHA, cfg.FONT["section"]).move_to([3.5, 2.75, 0])
    play_in(scene, t, 2, FadeIn(rule, shift=UP * 0.1), run_time=0.8)

    # --- 2. 0.0010 M acetic acid measures 49.0 ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(bars, names, meaning, rule)), run_time=0.6)
    given = VGroup(chem(f"{D.c:.4f}\\ M\\ CH_3COOH", cfg.FONT["body"], cfg.WHITE),
                   eq(rf"\Lambda_m = {D.molar:.1f}\ \mathrm{{S\,cm^2\,mol^{{-1}}}}", cfg.FONT["section"], cfg.MOLAR),
                   note("measured (illustrative)", cfg.MUTED, cfg.FONT["small"])).arrange(DOWN, buff=0.35)
    given.move_to([3.6, 1.43, 0])
    scene.play(FadeIn(given[0]), run_time=0.5)
    scene.play(FadeIn(given[1], shift=UP * 0.1), FadeIn(given[2]), run_time=0.8)
    play_in(scene, t, 3, Indicate(given[1], color=cfg.GOLD, scale_factor=1.04), run_time=0.8)

    # --- 3. α = 49.0 / 390.7 ≈ 0.125: one in eight -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    work = eq(rf"\alpha = \frac{{{D.molar:.1f}}}{{{D.limiting:.1f}}}", cfg.FONT["section"], cfg.ALPHA)
    res = boxed(eq(rf"\approx {D.alpha_shown:.3f}", cfg.FONT["title"], cfg.ALPHA))
    VGroup(work, res).arrange(RIGHT, buff=0.50).move_to([3.6, -1.02, 0])
    scene.play(FadeIn(work, shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(res, scale=1.05), run_time=0.8)
    eight = txt(f"1 molecule in {1 / D.alpha_shown:.0f}", cfg.FONT["body"], cfg.ALPHA)
    eight.next_to(grid, DOWN, buff=0.40)
    scene.play(n_split.animate.set_value(D.ionised_of(total)), FadeIn(eight), run_time=1.8)
    count = txt(f"{D.ionised_of(total):.0f} of {total} split", cfg.FONT["small"], cfg.HYDRONIUM)
    count.next_to(eight, DOWN, buff=0.24)
    play_in(scene, t, 4, FadeIn(count), run_time=0.6)

    # --- 4. the amounts: c(1−α), cα, cα ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    grid.clear_updaters()
    clear(scene, run_time=0.5)
    acid, h3o, ac = D.amounts
    cols = VGroup()
    for tex, expr, value, color in ((r"CH_3COOH", r"c(1-\alpha)", acid, cfg.NEUTRAL),
                                    (r"H_3O^{+}", r"c\,\alpha", h3o, cfg.HYDRONIUM),
                                    (r"CH_3COO^{-}", r"c\,\alpha", ac, cfg.ACETATE)):
        cols.add(VGroup(chem(tex, cfg.FONT["body"], color), eq(expr, cfg.FONT["section"], color),
                        eq(rf"{value:.6f}\ \mathrm{{M}}", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.35))
    cols.arrange(RIGHT, buff=1.0).move_to([0, 0.6, 0])
    for col in cols:
        scene.play(FadeIn(col, shift=UP * 0.1), run_time=0.7)
        scene.wait(1.2)
    left = note("left whole", cfg.MUTED, cfg.FONT["small"]).next_to(cols[0], DOWN, buff=0.3)
    ions = note("ionised, one of each", cfg.MUTED, cfg.FONT["small"]).next_to(cols[1:], DOWN, buff=0.3)
    play_in(scene, t, 5, FadeIn(left), FadeIn(ions), run_time=0.6)

    # --- 5. Ka = cα²/(1−α) ≈ 1.8 × 10⁻⁵ ------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(left, ions)), cols.animate.scale(0.85).move_to([0, 2.25, 0]), run_time=0.7)
    ka = eq(r"K_a \approx \frac{c\,\alpha^2}{1-\alpha}", cfg.FONT["title"], cfg.WHITE).move_to([-2.6, -0.4, 0])
    scene.play(FadeIn(ka, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.2)
    nums = eq(rf"= \frac{{{D.c:.4f}\times{D.alpha_shown:.3f}^2}}{{1-{D.alpha_shown:.3f}}}", cfg.FONT["section"],
              cfg.WHITE).next_to(ka, RIGHT, buff=0.3)
    scene.play(FadeIn(nums, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.0)
    answer = boxed(eq(rf"K_a \approx {D.ka_mantissa:.1f}\times 10^{{{D.ka_exponent}}}", cfg.FONT["title"], cfg.GOLD))
    answer.move_to([0, -2.5, 0])
    play_in(scene, t, 6, FadeIn(answer, scale=1.05), run_time=0.9)

    # --- 6. from a reading to a constant --------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    chain = VGroup(chip("an electrical reading", cfg.CONDUCT, cfg.FONT["body"]),
                   chip("molecules counted", cfg.ALPHA, cfg.FONT["body"]),
                   chip("an equilibrium constant", cfg.GOLD, cfg.FONT["body"])).arrange(DOWN, buff=0.75)
    chain.move_to([0, 0.4, 0])
    arrows = VGroup(*[Arrow(chain[k].get_bottom(), chain[k + 1].get_top(), buff=0.1, color=cfg.WHITE, stroke_width=5,
                            max_tip_length_to_length_ratio=0.3) for k in range(2)])
    scene.play(FadeIn(chain[0], shift=UP * 0.1), run_time=0.6)
    scene.play(GrowArrow(arrows[0]), FadeIn(chain[1], shift=UP * 0.1), run_time=0.7)
    scene.play(GrowArrow(arrows[1]), FadeIn(chain[2], shift=UP * 0.1), run_time=0.7)
    unseen = note("without seeing a single molecule", cfg.MUTED, cfg.FONT["body"]).move_to([0, -2.9, 0])
    scene.play(FadeIn(unseen), run_time=0.6)
    finish(scene, t, fill=lambda left_s: [Indicate(chain[2], color=cfg.WHITE, scale_factor=1.04)])
