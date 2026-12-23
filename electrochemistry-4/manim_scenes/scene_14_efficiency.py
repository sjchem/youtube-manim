"""Scene 14 — When reality isn't ideal.

A copper sulfate cutaway (``ElectroCell``): copper grows on the cathode; chip
"so far: every electron makes copper". Then tiny white hydrogen bubbles start
at the same cathode — "a side reaction steals some charge".

One hundred gold squares of charge (a 10 × 10 grid, ``em.EFFICIENCY.units``)
change colour in order: 90 turn copper, 10 turn white — tallies "90 → copper",
"10 → hydrogen". Beside it a second grid for hard chrome: only about a fifth
turn chromium-grey, the rest white (``em.EFFICIENCY.chrome``; note "typical
10–25 %").

The name, boxed: η_F = (charge into product) / (charge passed) — "here: 90 %".

The mass: a balance first shows the ideal 0.790 g as a faint ghost, then
settles at 0.90 × 0.790 ≈ 0.711 g (``em.EFFICIENCY.actual``).

Not energy efficiency: two chips, "Faradaic: where did the electrons go?" and
"energy: how hard did we push them?". A volt bar from scene 07: teal 1.23 V
"into chemistry" and grey 0.60 V "lost as heat" (``em.WATER``); the ratio
1.23 / 1.83 ≈ 67 %, "even with every electron used".
"""

from manim_scenes.lesson_flow import *


class Scene14Efficiency(Scene):
    def construct(self) -> None:
        play_scene(self)


CHROME = "#C8D3DD"


def charge_grid(units: int, at, side: float = 0.3, gap: float = 0.06) -> VGroup:
    n = int(round(math.sqrt(units)))
    grid = VGroup(*[Square(side_length=side, stroke_width=0, fill_color=cfg.CHARGE, fill_opacity=0.9)
                    for _ in range(units)]).arrange_in_grid(n, n, buff=gap)
    return grid.move_to(at)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "When reality isn't ideal")
    X, P, W = em.EFFICIENCY, em.PLATING, em.WATER

    # --- 0. the ideal so far ----------------------------------------------------------------------------------------------------
    cell = ElectroCell(at=[0, -0.55, 0], w=8.6, h=3.4, liquid=cfg.COPPER_ION, liquid_opacity=0.22, anode=cfg.COPPER,
                       cathode=cfg.STEEL, ions=((cfg.COPPER_ION, 1, 9), (cfg.SULFATE, -1, 9)), seed=14)
    cell.presence.set_value(0.0)
    scene.add(cell)
    scene.play(cell.present(1.0), run_time=0.7)
    scene.play(cell.flow.animate.set_value(1.0), cell.drift.animate.set_value(1.0),
               cell.coat.animate.set_value(0.12), run_time=1.6)
    ideal = chip("so far: every electron makes copper", cfg.COPPER, cfg.FONT["small"]).move_to([0, -3.3, 0])
    play_in(scene, t, 1, FadeIn(ideal, shift=UP * 0.1), cell.coat.animate.set_value(0.18), run_time=1.6)

    # --- 1. a side reaction: hydrogen ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(cell.bubbles_c.animate.set_value(0.8), run_time=1.2)
    h2 = lines("hydrogen", "bubbles", color=cfg.HYDROGEN, size=cfg.FONT["small"]).move_to([5.75, -1.0, 0])
    side = chip("a side reaction steals some charge", cfg.HYDROGEN, cfg.FONT["small"]).move_to([0, -3.3, 0])
    scene.play(FadeIn(h2), FadeOut(ideal), run_time=0.5)
    scene.wait(0.6)
    play_in(scene, t, 2, FadeIn(side, shift=UP * 0.1), run_time=0.6)

    # --- 2. 100 units: 90 copper, 10 hydrogen -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    cu_grid = charge_grid(X.units, [-3.6, 0.1, 0])
    head_cu = txt(f"{X.units} units of charge", cfg.FONT["body"], cfg.CHARGE).next_to(cu_grid, UP, buff=0.35)
    scene.play(FadeIn(cu_grid, lag_ratio=0.005), FadeIn(head_cu), run_time=1.0)
    scene.play(LaggedStart(*[sq.animate.set_fill(cfg.COPPER) for sq in cu_grid[:X.to_copper]], lag_ratio=0.02),
               run_time=2.0)
    scene.play(LaggedStart(*[sq.animate.set_fill(cfg.HYDROGEN) for sq in cu_grid[X.to_copper:]], lag_ratio=0.08),
               run_time=0.9)
    tally = VGroup(txt(f"{X.to_copper} → copper", cfg.FONT["small"], cfg.COPPER),
                   txt(f"{X.to_hydrogen} → hydrogen", cfg.FONT["small"], cfg.HYDROGEN)).arrange(RIGHT, buff=0.5)
    tally.next_to(cu_grid, DOWN, buff=0.35)
    play_in(scene, t, 3, FadeIn(tally), run_time=0.5)

    # --- 3. hard chrome: about a fifth -------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    cr_grid = charge_grid(X.units, [3.6, 0.1, 0])
    head_cr = txt("hard chrome bath", cfg.FONT["body"], CHROME).next_to(cr_grid, UP, buff=0.35)
    n_cr = round(X.chrome * X.units)
    scene.play(FadeIn(cr_grid, lag_ratio=0.005), FadeIn(head_cr), run_time=0.8)
    scene.play(LaggedStart(*[sq.animate.set_fill(CHROME) for sq in cr_grid[:n_cr]], lag_ratio=0.04), run_time=1.2)
    scene.play(LaggedStart(*[sq.animate.set_fill(cfg.HYDROGEN).set_opacity(0.55) for sq in cr_grid[n_cr:]],
                           lag_ratio=0.01), run_time=1.6)
    fifth = txt("≈ a fifth → chromium", cfg.FONT["small"], CHROME).next_to(cr_grid, DOWN, buff=0.35)
    typ = note(f"typical {rd.fixed(100 * X.chrome_range[0])}–{rd.fixed(100 * X.chrome_range[1])} %", cfg.MUTED, cfg.FONT["tiny"]).next_to(
        fifth, DOWN, buff=0.25)
    play_in(scene, t, 4, FadeIn(fifth), FadeIn(typ), run_time=0.6)

    # --- 4. the name: Faradaic efficiency ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(cr_grid, head_cr, fifth, typ)), run_time=0.4)
    eta = eq([r"\eta_F", "=", r"\frac{\text{charge into product}}{\text{charge passed}}"], cfg.FONT["section"],
             cfg.WHITE)
    eta[0].set_color(cfg.GREEN)
    eta_box = boxed(eta, cfg.GREEN).move_to([3.3, 0.9, 0])
    fit_width(eta_box, 7.2)
    scene.play(FadeIn(eta_box, scale=1.04), run_time=0.8)
    here = txt(f"here: {rd.percent(X.eta)}", cfg.FONT["section"], cfg.GREEN).move_to([3.3, -1.0, 0])
    scene.wait(1.6)
    play_in(scene, t, 5, FadeIn(here, shift=UP * 0.1), run_time=0.6)

    # --- 5. 0.90 × 0.790 ≈ 0.711 g ---------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    grams = ValueTracker(round(X.ideal, 3))
    scale = balance(grams.get_value, at=[-3.4, -0.6, 0], decimals=3).scale(1.3)
    ghost = txt(f"ideal: {rd.fixed(X.ideal, 3)} g", cfg.FONT["small"], cfg.MUTED).next_to(scale, UP, buff=0.5)
    scene.play(FadeIn(scale), FadeIn(ghost), run_time=0.6)
    calc = eq([r"m", r"\approx", rf"{rd.fixed(X.eta, 2)} \times {rd.fixed(X.ideal, 3)}"], cfg.FONT["title"], cfg.WHITE)
    calc[0].set_color(cfg.COPPER)
    calc.move_to([3.2, 0.8, 0])
    scene.play(FadeIn(calc, shift=UP * 0.1), run_time=0.7)
    scene.play(grams.animate.set_value(round(X.actual, 3)), run_time=1.6, rate_func=smooth)
    res = eq(rf"\approx {rd.fixed(X.actual, 3)}\ \mathrm{{g}}", cfg.FONT["title"], cfg.WHITE)
    res_box = boxed(res, cfg.RESULT).move_to([3.2, -0.9, 0])
    play_in(scene, t, 6, FadeIn(res_box, scale=1.04), run_time=0.8)

    # --- 6. not energy efficiency ----------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    q1 = chip("Faradaic: where did the electrons go?", cfg.GREEN, cfg.FONT["small"]).move_to([0, 2.9, 0])
    q2 = chip("energy: how hard did we push them?", cfg.VOLTAGE, cfg.FONT["small"]).move_to([0, 2.0, 0])
    scene.play(FadeIn(q1, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.6)
    scene.play(FadeIn(q2, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.4)
    E_rev = round(W.e_rev, 2)
    stack = VoltageStack(at=[0, -2.3, 0], unit=5.6, hi=2.0, bar_h=0.8)
    useful = stack.segment(0, E_rev, cfg.GIBBS, f"{rd.fixed(E_rev, 2)} V: into chemistry")
    waste = stack.segment(E_rev, W.operating - E_rev, cfg.GRAY, None)
    waste_t = VGroup(txt(f"{rd.fixed(W.operating - E_rev, 2)} V:", cfg.FONT["small"], cfg.MUTED),
                     txt("lost as heat", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.06)
    waste_t.next_to(waste.rect, UP, buff=0.2)
    scene.play(FadeIn(stack.axis), GrowFromEdge(useful.rect, LEFT), FadeIn(useful[1:]), run_time=0.9)
    scene.play(GrowFromEdge(waste.rect, LEFT), FadeIn(waste_t), run_time=0.8)
    ratio = eq([rf"\frac{{{rd.fixed(E_rev, 2)}}}{{{rd.fixed(W.operating, 2)}}}", r"\approx",
                rf"{rd.fixed(100 * W.voltage_efficiency)}\,\%"], cfg.FONT["section"], cfg.WHITE).move_to([-3.4, 0.55, 0])
    ratio[2].set_color(cfg.GIBBS)
    scene.wait(1.4)
    scene.play(FadeIn(ratio, shift=UP * 0.1), run_time=0.7)
    even = note("even with every electron used", cfg.MUTED, cfg.FONT["tiny"]).next_to(ratio, DOWN, buff=0.3)
    scene.play(FadeIn(even), run_time=0.5)
    finish(scene, t, fill=lambda s: [Indicate(ratio[2], color=cfg.GOLD, scale_factor=1.08)])
