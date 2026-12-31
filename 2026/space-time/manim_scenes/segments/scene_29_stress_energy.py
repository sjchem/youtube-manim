"""Sequence 29 — the stress-energy tensor. A coral m is struck out: mass alone
can't describe energy, momentum, pressure and stress, whose four chips slide
into one place. T_μν appears above a 4×4 grid of cells, rows and columns
labelled t, x, y, z. The corner T₀₀ glows coral: energy density. The rest of
the top row and first column turn cyan: energy flow and momentum density.
The other diagonal cells turn amber (pressure in each direction) and the
off-diagonal ones teal (shear stress), each named in a legend on the right.
Finally the grid becomes a perfect fluid at rest: ρc² in the corner, p three
times down the diagonal, zeros everywhere else.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene29StressEnergy(Scene):
    def construct(self) -> None:
        play_scene(self)


def tint(cell: VGroup, colour: str, opacity: float = 0.2) -> Animation:
    return AnimationGroup(cell.back.animate.set_stroke(colour).set_fill(colour, opacity),
                          cell.label.animate.set_color(mu.mix(colour, cfg.WHITE, 0.35)))


def play_scene(scene: Scene) -> None:
    t = start(scene, "29")

    # --- 0. Mass alone isn't enough -------------------------------------------------------------------------
    m = eq("m", cfg.FONT["hero"], cfg.MATTER).move_to(UP * 1.4)
    scene.play(FadeIn(m, scale=1.2), run_time=0.8)
    scene.play(Create(strike(m)), run_time=0.6)
    names = [("energy", cfg.ENERGY), ("momentum", cfg.FAR_CLOCK), ("pressure", cfg.FORCE), ("stress", cfg.MEASURE)]
    chips = VGroup(*[chip(n, c, cfg.FONT["label"]) for n, c in names]).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.0)
    fit_width(chips, 13.0)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.2), run_time=1.4)
    one = txt("one object", cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 2.8)
    play_in(scene, t, 1, FadeIn(one), chips.animate.arrange(RIGHT, buff=0.15).scale(0.9).move_to(DOWN * 1.0),
            run_time=1.2)

    # --- 1. T_μν: a four-by-four grid -------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.6)
    entries = [[f"T_{{{i}{j}}}" for j in range(4)] for i in range(4)]
    grey = [[cfg.GRID] * 4 for _ in range(4)]
    grid = matrix_cells(entries, grey, cell=1.3, at=LEFT * 2.8 + DOWN * 0.8)
    title = eq(r"T_{\mu\nu}", cfg.FONT["hero"], cfg.MATTER).move_to(LEFT * 2.8 + UP * 3.15)
    axes = "txyz"
    heads = VGroup(*[eq(a, cfg.FONT["small"], cfg.MUTED).next_to(grid.cells[0][j], UP, buff=0.15) for j, a in enumerate(axes)],
                   *[eq(a, cfg.FONT["small"], cfg.MUTED).next_to(grid.cells[i][0], LEFT, buff=0.2) for i, a in enumerate(axes)])
    scene.play(Write(title), run_time=1.0)
    scene.play(LaggedStart(*[FadeIn(c, scale=0.9) for c in grid], lag_ratio=0.04), FadeIn(heads), run_time=1.8)
    play_in(scene, t, 2, Indicate(grid, color=cfg.WHITE, scale_factor=1.02), run_time=1.0)

    # --- 2. The corner: energy density ------------------------------------------------------------------------
    beat(scene, t, 2)
    legend = VGroup()

    def name(text: str, colour: str) -> VGroup:
        row = VGroup(Square(0.34, stroke_color=colour, stroke_width=2.5, fill_color=colour, fill_opacity=0.35),
                     txt(text, cfg.FONT["small"], colour)).arrange(RIGHT, buff=0.25)
        if len(legend):
            row.next_to(legend, DOWN, buff=0.4, aligned_edge=LEFT)
        else:
            row.move_to(RIGHT * 1.0 + UP * 1.4, aligned_edge=LEFT)
        legend.add(row)
        return row

    scene.play(tint(grid.cells[0][0], cfg.ENERGY, 0.35), FadeIn(name("energy density", cfg.ENERGY)), run_time=1.0)
    play_in(scene, t, 3, Indicate(grid.cells[0][0], color=cfg.WHITE, scale_factor=1.1), run_time=1.2)

    # --- 3. Top row and first column: energy flow, momentum density -----------------------------------------------
    beat(scene, t, 3)
    flow = [grid.cells[0][j] for j in range(1, 4)] + [grid.cells[i][0] for i in range(1, 4)]
    scene.play(*[tint(c, cfg.FAR_CLOCK) for c in flow], FadeIn(name("energy flow,", cfg.FAR_CLOCK)), run_time=1.2)
    scene.play(FadeIn(name("momentum density", cfg.FAR_CLOCK)), run_time=0.8)
    legend[-1][0].set_opacity(0)
    play_in(scene, t, 4, Indicate(VGroup(*flow), color=cfg.WHITE, scale_factor=1.04), run_time=1.2)

    # --- 4. Diagonal: pressure; off-diagonal: shear ----------------------------------------------------------------
    beat(scene, t, 4)
    diag = [grid.cells[i][i] for i in range(1, 4)]
    shear = [grid.cells[i][j] for i in range(1, 4) for j in range(1, 4) if i != j]
    scene.play(*[tint(c, cfg.FORCE) for c in diag], FadeIn(name("pressure", cfg.FORCE)), run_time=1.0)
    scene.wait(1.6)
    scene.play(*[tint(c, cfg.MEASURE) for c in shear], FadeIn(name("shear stress", cfg.MEASURE)), run_time=1.0)
    play_in(scene, t, 5, Indicate(VGroup(*shear), color=cfg.WHITE, scale_factor=1.04), run_time=1.2)

    # --- 5. A perfect fluid at rest ------------------------------------------------------------------------------
    beat(scene, t, 5)
    fluid_entries = [[r"\rho c^2", "0", "0", "0"], ["0", "p", "0", "0"], ["0", "0", "p", "0"], ["0", "0", "0", "p"]]
    Z = cfg.GRID
    fluid_colours = [[cfg.ENERGY, Z, Z, Z], [Z, cfg.FORCE, Z, Z], [Z, Z, cfg.FORCE, Z], [Z, Z, Z, cfg.FORCE]]
    fluid = matrix_cells(fluid_entries, fluid_colours, cell=1.3, at=grid.get_center())
    for i in range(4):
        fluid.cells[i][i].back.set_fill(opacity=0.35)
    perfect = chip("a perfect fluid at rest", cfg.WHITE, cfg.FONT["body"]).move_to(RIGHT * 3.6 + DOWN * 2.6)
    fit_width(perfect, 6.4)
    scene.play(FadeOut(grid), run_time=0.6)
    scene.play(FadeIn(fluid), run_time=0.8)
    scene.play(FadeIn(perfect, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(VGroup(*[fluid.cells[i][i] for i in range(4)]), color=cfg.WHITE,
                                              scale_factor=1.04, run_time=s)])
