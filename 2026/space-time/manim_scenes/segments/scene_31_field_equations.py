"""Sequence 31 — Einstein's field equations. G_μν + Λg_μν = (8πG/c⁴) T_μν
writes itself part by part: geometry in cyan, Λ in violet, the coupling in
gold, T_μν in coral. A cyan brace under the left side, "geometry: the shape
of space and time"; a coral brace under the right, "energy, momentum,
pressure, stress". The equals sign glows gold: bound together. Each index
runs over t, x, y, z: a 4×4 grid of index pairs whose upper triangle lights
up (the table is symmetric), counted live to 10 separate equations. Then
John Wheeler's sentence on a quote card.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene31FieldEquations(Scene):
    def construct(self) -> None:
        play_scene(self)


EFE = [r"G_{\mu\nu}", "+", r"\Lambda", r"g_{\mu\nu}", "=", r"{8\pi G", r"\over", r"c^4}", r"T_{\mu\nu}"]


def field_equation(size: int | None = None) -> MathTex:
    law = eq(EFE, size or cfg.FONT["hero"])
    return paint(law, {0: cfg.GEOMETRY, 2: cfg.PURPLE, 3: cfg.GEOMETRY, 5: cfg.GOLD, 6: cfg.GOLD, 7: cfg.GOLD,
                       8: cfg.MATTER})


def play_scene(scene: Scene) -> None:
    t = start(scene, "31")

    # --- 0. The field equations ------------------------------------------------------------------------------
    law = field_equation().move_to(UP * 0.4)
    fit_width(law, 12.6)
    scene.play(Write(law[0]), run_time=1.0)
    scene.play(Write(law[1:4]), run_time=1.4)
    scene.play(Write(law[4]), run_time=0.6)
    scene.play(Write(law[5:8]), run_time=1.2)
    scene.play(Write(law[8]), run_time=0.8)
    play_in(scene, t, 1, Indicate(law, color=cfg.WHITE, scale_factor=1.02), run_time=1.6)

    # --- 1. Left: geometry --------------------------------------------------------------------------------
    beat(scene, t, 1)
    left_brace = Brace(law[0:4], DOWN, buff=0.25, color=cfg.GEOMETRY)
    geometry = VGroup(txt("geometry", cfg.FONT["body"], cfg.GEOMETRY),
                      txt("the shape of space and time", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.15)
    geometry.next_to(left_brace, DOWN, buff=0.2)
    scene.play(GrowFromCenter(left_brace), FadeIn(geometry, shift=UP * 0.1), run_time=1.0)
    play_in(scene, t, 2, Indicate(law[0:4], color=cfg.WHITE, scale_factor=1.03), run_time=1.2)

    # --- 2. Right: the contents --------------------------------------------------------------------------
    beat(scene, t, 2)
    right_brace = Brace(law[5:9], DOWN, buff=0.25, color=cfg.MATTER)
    contents = VGroup(txt("the contents", cfg.FONT["body"], cfg.MATTER),
                      txt("energy, momentum, pressure, stress", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.15)
    contents.next_to(right_brace, DOWN, buff=0.2)
    if contents.get_right()[0] > 6.4:
        contents.shift(LEFT * (contents.get_right()[0] - 6.4))
    if contents.get_left()[0] < geometry.get_right()[0] + 0.3:
        geometry.shift(LEFT * (geometry.get_right()[0] + 0.3 - contents.get_left()[0]))
    scene.play(GrowFromCenter(right_brace), FadeIn(contents, shift=UP * 0.1), run_time=1.0)
    play_in(scene, t, 3, Indicate(law[8], color=cfg.WHITE, scale_factor=1.1), run_time=1.2)

    # --- 3. Bound together ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(law[4].animate.set_color(cfg.GOLD).scale(1.3), run_time=0.8)
    bound = chip("bound together", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 2.9)
    scene.play(FadeIn(bound, shift=DOWN * 0.15), run_time=0.8)
    play_in(scene, t, 4, Indicate(law[4], color=cfg.WHITE, scale_factor=1.2), run_time=1.4)

    # --- 4. Ten equations -----------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(left_brace, right_brace, geometry, contents, bound)), run_time=0.5)
    scene.play(law[4].animate.scale(1 / 1.3), run_time=0.3)
    scene.play(law.animate.scale(0.7).move_to(UP * 3.1), run_time=0.7)
    axes = "txyz"
    entries = [[rf"{axes[i]}{axes[j]}" for j in range(4)] for i in range(4)]
    grid = matrix_cells(entries, [[cfg.GRID] * 4 for _ in range(4)], cell=1.1, at=LEFT * 2.8 + DOWN * 1.0)
    mu_tag = eq(r"\mu", cfg.FONT["section"], cfg.MUTED).next_to(grid, LEFT, buff=0.35)
    nu_tag = eq(r"\nu", cfg.FONT["section"], cfg.MUTED).next_to(grid, UP, buff=0.2)
    scene.play(FadeIn(grid), FadeIn(mu_tag), FadeIn(nu_tag), run_time=0.9)
    count = Knob(0)
    total = 4 * 5 // 2
    number = always_redraw(lambda: txt(f"{int(round(count.value))}", cfg.FONT["hero"], cfg.GOLD).move_to(RIGHT * 3.4 + DOWN * 0.3))
    label = txt("separate equations", cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * 3.4 + DOWN * 1.6)
    scene.add(number)
    upper = [grid.cells[i][j] for i in range(4) for j in range(i, 4)]
    lower = [grid.cells[i][j] for i in range(4) for j in range(i)]
    anims = [cell.back.animate.set_stroke(cfg.GOLD).set_fill(cfg.GOLD, 0.25) for cell in upper]
    scene.play(LaggedStart(*anims, lag_ratio=0.25), count.to(number, total, rate_func=linear), run_time=3.0)
    number.clear_updaters()
    symmetric = txt("the table is symmetric", cfg.FONT["small"], cfg.MUTED).move_to(RIGHT * 3.4 + DOWN * 2.5)
    scene.play(FadeIn(label), FadeIn(symmetric), *[c.animate.set_opacity(0.35) for c in lower], run_time=0.9)
    play_in(scene, t, 5, Indicate(number, color=cfg.WHITE, scale_factor=1.1), run_time=1.2)

    # --- 5. Wheeler -----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(grid, mu_tag, nu_tag, number, label, symmetric)), run_time=0.7)
    quote = quote_card(["Spacetime tells matter how to move;", "matter tells spacetime how to curve."], "John Wheeler",
                       width=10.0).move_to(DOWN * 0.4)
    scene.play(FadeIn(quote, shift=UP * 0.15), run_time=1.2)
    finish(scene, t, fill=lambda s: [Indicate(quote.body, color=cfg.GOLD, scale_factor=1.02, run_time=s)])
