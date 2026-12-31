"""Scene 07 — The price of splitting water.

A tall teal energy block "ΔG = 474 kJ" (``em.WATER.dg``, two moles of water)
splits into four equal slices; each slides onto one of four gold electron
tokens: "4 mol e⁻". The confirming line: E = ΔG / (nF) with
474 000 J ÷ (4 × 96 485 C), then the boxed answer ≈ 1.23 V — "reversible
voltage: the floor".

Predict: "will a real electrolyzer run at 1.23 V?" and a countdown.

Answer, two costs, one picture each. An energy profile (``BarrierPlot``):
water low on the left, H₂ + O₂ higher on the right, a hump in between; a gold
ball climbs, stalls below the hump, then gets over with an orange push —
"barrier: overpotential". A coral chip: "the liquid resists: I × R".

The bill (``VoltageStack``, volts axis 0 … 2): teal 1.23 + orange 0.35 + coral
0.25 = 1.83 V (``em.WATER.operating``), marked "≈ 1.83 V", note "losses:
illustrative".

A catalyst: the hump shrinks while both ends stay pinned (two white pins);
"catalyst: lower barrier" points at the orange segment, "better membrane: less
I R" at the coral one; the teal floor gets a gold outline: "the floor never
moves".

Last landmark: a dashed marker at 1.48 V (``em.WATER.e_tn``),
"thermoneutral"; to its left "below: the cell cools", to its right "above:
the cell warms".
"""

from manim_scenes.lesson_flow import *


class Scene07Voltage(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "The price of splitting water")
    W = em.WATER
    E_rev, E_tn = round(W.e_rev, 2), round(W.e_tn, 2)

    # --- 0. 474 kJ carried by four moles of electrons ---------------------------------------------------------------------------
    block = Rectangle(width=1.5, height=4.4, stroke_width=0, fill_color=cfg.GIBBS, fill_opacity=0.9).move_to([-4.8, -0.4, 0])
    dg_t = VGroup(eq(r"\Delta G", cfg.FONT["section"], cfg.GIBBS),
                  txt(f"{rd.fixed(W.dg, 0)} kJ", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.15)
    dg_t.next_to(block, UP, buff=0.3)
    scene.play(GrowFromEdge(block, DOWN), run_time=1.0)
    scene.play(FadeIn(dg_t), run_time=0.6)
    scene.wait(1.4)
    n = W.electrons
    h = block.height / n
    slices = VGroup(*[Rectangle(width=1.5, height=h * 0.94, stroke_width=0, fill_color=cfg.GIBBS, fill_opacity=0.9)
                      .move_to(block.get_bottom() + UP * (h * (k + 0.5))) for k in range(n)])
    scene.add(slices)
    scene.remove(block)
    tokens = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.32, glow=0.8) for _ in range(n)]).arrange(RIGHT, buff=1.25)
    tokens.move_to([1.9, -1.6, 0])
    scene.play(FadeIn(tokens, lag_ratio=0.2), run_time=1.0)
    targets = [tok.get_center() + UP * 1.15 for tok in tokens]
    scene.play(*[s.animate.stretch_to_fit_width(0.9).stretch_to_fit_height(h * 0.8).move_to(p)
                 for s, p in zip(slices, targets)], run_time=2.0, rate_func=smooth)
    mol_e = txt(f"{n} mol e⁻", cfg.FONT["body"], cfg.ELECTRON).next_to(tokens, DOWN, buff=0.35)
    each = txt("each carries a share", cfg.FONT["small"], cfg.GIBBS).move_to([1.9, 1.3, 0])
    scene.play(FadeIn(mol_e), run_time=0.6)
    play_in(scene, t, 1, FadeIn(each), run_time=0.6)

    # --- 1. E = ΔG / nF ≈ 1.23 V -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    f1 = eq([r"E_{\min}", "=", r"\frac{\Delta G}{n F}"], cfg.FONT["title"], cfg.WHITE).move_to([0, 1.9, 0])
    f1[2].set_color(cfg.GIBBS)
    f2 = eq([r"=", rf"\frac{{{rd.thousands(round(W.dg) * 1000, tex=True)}\ \mathrm{{J}}}}"
                   rf"{{{n} \times {rd.thousands(em.FARADAY, tex=True)}\ \mathrm{{C}}}}"],
            cfg.FONT["section"], cfg.WHITE).move_to([0.6, 0.05, 0])
    res = eq(rf"\approx {rd.fixed(E_rev, 2)}\ \mathrm{{V}}", cfg.FONT["title"], cfg.WHITE)
    box = boxed(res, cfg.RESULT).move_to([0, -1.8, 0])
    scene.play(FadeIn(f1), run_time=0.8)
    scene.wait(0.6)
    scene.play(FadeIn(f2, shift=UP * 0.1), run_time=0.8)
    scene.wait(0.8)
    scene.play(FadeIn(box, scale=1.05), run_time=0.8)
    floor = chip("reversible voltage: the floor", cfg.GIBBS, cfg.FONT["small"]).move_to([0, -3.3, 0])
    play_in(scene, t, 2, FadeIn(floor, shift=UP * 0.1), run_time=0.6)

    # --- 2. predict -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    ask = VGroup(txt("will a real electrolyzer", cfg.FONT["section"], cfg.GOLD),
                 txt(f"run at {rd.volts(E_rev)}?", cfg.FONT["section"], cfg.GOLD)).arrange(DOWN, buff=0.2)
    ask.move_to([0, 1.2, 0])
    scene.play(FadeIn(ask), run_time=0.6)
    left = time_left(scene, t, 3)
    if left > 3.1:
        scene.wait(left - 3.05)
    countdown(scene, [0, -1.3, 0], 3)

    # --- 3. a barrier to climb, a resistance to push through ----------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), run_time=0.4)
    hump = ValueTracker(1.15)
    plot = BarrierPlot(lambda: hump.get_value(), at=[-0.9, 1.15, 0], span=8.6, rise=1.0)
    water = chem(r"2H_2O", cfg.FONT["small"], cfg.WATER_O).next_to(plot.point(0.0), DOWN, buff=0.3)
    gas = chem(r"2H_2 + O_2", cfg.FONT["small"], cfg.WHITE).next_to(plot.point(1.0), DOWN, buff=0.3)
    scene.add(plot)    # the updater lives on the group: it must be in the scene for the hump to move
    scene.play(Create(plot.curve), FadeIn(plot.glow), FadeIn(water), FadeIn(gas), run_time=1.0)
    bx = ValueTracker(0.03)
    ball = always_redraw(lambda: bead(plot.point(bx.get_value()) + UP * 0.24, cfg.GOLD, 0.22, glow=0.6))
    scene.add(ball)
    scene.play(bx.animate.set_value(0.36), run_time=1.4, rate_func=smooth)
    scene.play(bx.animate.set_value(0.28), run_time=0.6, rate_func=there_and_back)
    push = Arrow(plot.point(0.2) + UP * 0.25 + LEFT * 0.6, plot.point(0.33) + UP * 0.35, buff=0, color=cfg.OVERPOT,
                 stroke_width=8, max_tip_length_to_length_ratio=0.3)
    over = VGroup(txt("barrier:", cfg.FONT["small"], cfg.OVERPOT),
                  txt("overpotential", cfg.FONT["small"], cfg.OVERPOT)).arrange(DOWN, buff=0.08)
    over.next_to(plot.point(0.5), UP, buff=0.35)
    scene.play(GrowArrow(push), FadeIn(over), run_time=0.6)
    scene.play(bx.animate.set_value(0.97), FadeOut(push), run_time=2.0, rate_func=smooth)
    ir = chip("the liquid resists: I × R", cfg.OHMIC, cfg.FONT["small"]).move_to([4.6, 3.1, 0])
    play_in(scene, t, 4, FadeIn(ir, shift=DOWN * 0.1), run_time=0.6)

    # --- 4. the bill: 1.23 + 0.35 + 0.25 = 1.83 V ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    stack = VoltageStack(at=[0, -2.55, 0], unit=5.6, hi=2.0, bar_h=0.8)
    scene.play(FadeIn(stack.axis), run_time=0.6)
    segs = [stack.segment(0, E_rev, cfg.GIBBS, rd.fixed(E_rev, 2)),
            stack.segment(E_rev, W.overpotential, cfg.OVERPOT, rd.fixed(W.overpotential, 2)),
            stack.segment(E_rev + W.overpotential, W.ohmic, cfg.OHMIC, rd.fixed(W.ohmic, 2))]
    for s in segs:
        scene.play(GrowFromEdge(s.rect, LEFT), FadeIn(s[1:]), run_time=0.8)
        scene.wait(0.9)
    total = stack.marker(W.operating, f"≈ {rd.volts(W.operating)}", cfg.WHITE, lift=0.55)
    scene.play(Create(total[0]), FadeIn(total[1]), run_time=0.7)
    illus = note("losses: illustrative", cfg.MUTED, cfg.FONT["tiny"]).move_to([4.9, -3.5, 0])
    play_in(scene, t, 5, FadeIn(illus), run_time=0.5)

    # --- 5. catalyst lowers the hump; ends pinned; floor fixed ---------------------------------------------------------------------
    beat(scene, t, 5)
    pins = VGroup(*[Dot(plot.point(x), radius=0.1, color=cfg.WHITE) for x in (0.0, 1.0)])
    scene.play(FadeIn(pins, scale=1.4), FadeOut(over), run_time=0.5)
    scene.add(ball)
    ball.clear_updaters()
    scene.play(FadeOut(ball), run_time=0.3)
    cat = txt("catalyst: lower barrier", cfg.FONT["small"], cfg.OVERPOT).next_to(plot.point(0.5), UP, buff=0.45)
    scene.play(hump.animate.set_value(0.35), FadeIn(cat), run_time=2.0, rate_func=smooth)
    arrow_o = Arrow(cat.get_bottom() + DOWN * 0.1 + RIGHT * 2.2, segs[1].rect.get_top() + UP * 0.05, buff=0.05,
                    color=cfg.OVERPOT, stroke_width=4, max_tip_length_to_length_ratio=0.08)
    scene.play(GrowArrow(arrow_o), run_time=0.5)
    scene.play(FadeOut(ir), run_time=0.3)
    mem = txt("better membrane: less I R", cfg.FONT["small"], cfg.OHMIC).move_to([4.4, 3.1, 0])
    scene.play(FadeIn(mem), run_time=0.5)
    ring = SurroundingRectangle(segs[0].rect, color=cfg.GOLD, buff=0.06, stroke_width=5)
    fixed = txt("the floor never moves", cfg.FONT["small"], cfg.GOLD).next_to(ring, UP, buff=0.2)
    scene.wait(0.8)
    play_in(scene, t, 6, Create(ring), FadeIn(fixed), run_time=0.8)

    # --- 6. the thermoneutral voltage ------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(plot, pins, cat, arrow_o, mem, water, gas, fixed, illus)), run_time=0.5)
    plot.clear_updaters()
    tn = stack.marker(E_tn, f"{rd.volts(E_tn)}: thermoneutral", cfg.HEAT, lift=2.6)
    scene.play(Create(tn[0]), FadeIn(tn[1]), run_time=0.9)
    scene.wait(1.6)
    side_l = VGroup(txt("below:", cfg.FONT["small"], cfg.ICE), txt("the cell cools", cfg.FONT["small"], cfg.ICE))
    side_l.arrange(DOWN, buff=0.1).next_to(tn[0], LEFT, buff=0.8).shift(UP * 0.85)
    side_r = VGroup(txt("above:", cfg.FONT["small"], cfg.HOT), txt("the cell warms", cfg.FONT["small"], cfg.HOT))
    side_r.arrange(DOWN, buff=0.1).next_to(tn[0], RIGHT, buff=0.8).shift(UP * 0.85)
    scene.play(FadeIn(side_l, shift=LEFT * 0.1), run_time=0.6)
    scene.wait(0.6)
    scene.play(FadeIn(side_r, shift=RIGHT * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(tn[1], color=cfg.GOLD, scale_factor=1.05)])
