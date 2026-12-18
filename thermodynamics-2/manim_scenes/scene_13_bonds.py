"""Scene 13 — Breaking bonds costs energy. The phrase "fuels store energy in
their bonds" appears with a gold "trap?" tag. The hydrogen bond's energy
valley (``MorsePlot``, ``MORSE``: depth 436 kJ/mol at r_e = 0.741 Å; drawn
schematically): two H atoms ride above the curve, a gold dot sits at the
bottom. Predict: pull them apart — release or cost? A 3-2-1 ring. The atoms
are pulled apart: the dot climbs out of the valley to zero, a purple brace
marks +436 kJ/mol, "breaking a bond always costs energy". Then they fall
back: orange arrows fan out, "forming a bond releases energy". Next,
H₂ + Cl₂ → 2HCl with bead molecules (H white, Cl green): the pairs break
(purple, cost 679 kJ) and new H–Cl pairs form (orange, release 864 kJ); two
bars to scale. On its own screen: ΔH ≈ 679 − 864 = −185 kJ boxed, with
"bonds broken − bonds formed". Last: "average bond enthalpies → an
estimate" (measured −184.6 kJ) and "the energy comes out when the new
bonds form".
"""

from manim_scenes.lesson_flow import *

M = pm.MORSE
X = pm.HCL


class Scene13Bonds(Scene):
    def construct(self) -> None:
        play_scene(self)


def pair(a: str, b: str, at, gap: float = 1.0) -> VGroup:
    """A two-bead molecule with a bond line."""
    ra, ca = pm_radius(a)
    rb, cb = pm_radius(b)
    left = bead([at[0] - gap / 2, at[1], 0], ca, ra)
    right = bead([at[0] + gap / 2, at[1], 0], cb, rb)
    bond = Line(left.get_center(), right.get_center(), stroke_color=cfg.WHITE, stroke_width=7)
    return VGroup(bond, left, right)


def pm_radius(symbol: str) -> tuple[float, str]:
    r, c = ATOM[symbol]
    return r * 2.4, c


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "Breaking bonds costs energy")

    # --- 0. a phrase with a trap ------------------------------------------------------------------------------------------
    quote = txt("“fuels store energy in their bonds”", cfg.FONT["section"], cfg.WHITE).move_to([0, 0.6, 0])
    fit_width(quote, 12.6)
    trap = chip("a trap?", cfg.GOLD, cfg.FONT["section"]).move_to([0, -1.0, 0])
    scene.play(FadeIn(quote, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.2)
    play_in(scene, t, 1, FadeIn(trap, scale=1.1), run_time=0.6)

    # --- 1. the energy valley; predict ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    plot = MorsePlot(at=[-2.6, -0.9, 0], x_length=7.4, y_length=4.4, atoms_y=2.55)
    schematic = note("H–H energy curve · schematic", cfg.MUTED, cfg.FONT["small"]).move_to([-4.6, 3.4, 0])
    scene.play(FadeIn(plot), FadeIn(schematic), run_time=1.0)
    valley = txt("an energy valley", cfg.FONT["body"], cfg.ENTHALPY).move_to([4.6, 1.8, 0])
    scene.play(FadeIn(valley, shift=UP * 0.1), Indicate(plot.dot, color=cfg.GOLD), run_time=0.8)
    scene.wait(1.6)
    ask = VGroup(txt("pull them apart:", cfg.FONT["body"], cfg.WHITE), txt("release or cost?", cfg.FONT["section"], cfg.GOLD))
    ask.arrange(DOWN, buff=0.25).move_to([4.6, 0.2, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [4.6, -1.5, 0], 3)

    # --- 2. it costs energy ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(valley), FadeOut(ask), run_time=0.35)
    scene.play(plot.r.to(plot, 3.25, rate_func=smooth), run_time=3.0)
    lo, hi = plot.axes.c2p(M.r_e, -M.depth), plot.axes.c2p(M.r_e, 0)
    x_lift = plot.axes.c2p(2.6, 0)[0]
    lift = VecArrow(np.array([x_lift, lo[1], 0]), np.array([x_lift, hi[1], 0]), cfg.UPHILL, width=0.13, tip_len=0.32)
    cost = eq(rf"+{fx(M.depth)}\ \mathrm{{kJ\,mol^{{-1}}}}", cfg.FONT["section"], cfg.UPHILL).move_to([4.6, 0.9, 0])
    fit_width(cost, 5.6)
    scene.play(lift.grow_in(run_time=1.0), FadeIn(cost, shift=UP * 0.1))
    always = chip("breaking a bond always costs energy", cfg.UPHILL, cfg.FONT["body"]).move_to([2.2, -3.4, 0])
    fit_width(always, 9.6)
    scene.play(FadeIn(always, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 3, Wait(), run_time=0.3)

    # --- 3. forming: the atoms fall back in -----------------------------------------------------------------------------
    beat(scene, t, 3)
    lift.clear_updaters()
    scene.play(FadeOut(lift), FadeOut(cost), FadeOut(always), run_time=0.4)
    scene.play(plot.r.to(plot, M.r_e, rate_func=rush_into), run_time=1.6)
    centre = plot.axes.c2p(M.r_e, -M.depth)
    rays = VGroup(*[VecArrow(centre + 0.25 * np.array([np.cos(a), np.sin(a), 0]), centre + 1.2 * np.array([np.cos(a), np.sin(a), 0]),
                             cfg.DOWNHILL, width=0.09, tip_len=0.24) for a in np.linspace(0.3, np.pi - 0.3, 5)])
    out = VGroup(txt("forming a bond", cfg.FONT["section"], cfg.DOWNHILL),
                 txt("releases energy", cfg.FONT["section"], cfg.DOWNHILL)).arrange(DOWN, buff=0.25).move_to([4.6, 0.6, 0])
    scene.play(*[r.grow_in(run_time=0.8) for r in rays], FadeIn(out, shift=UP * 0.1))
    play_in(scene, t, 4, Wait(), run_time=0.3)

    # --- 4. hydrogen + chlorine ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for r in rays:
        r.clear_updaters()
    plot.clear_updaters()
    clear(scene, run_time=0.5)
    why = txt("so why does a fuel release energy?", cfg.FONT["body"], cfg.GOLD).move_to([0, 3.0, 0])
    scene.play(FadeIn(why, shift=DOWN * 0.1), run_time=0.6)
    eqn = chem("H_2 + Cl_2 -> 2HCl", cfg.FONT["title"]).move_to([0, 1.7, 0])
    hh = pair("H", "H", [-4.4, -0.2])
    clcl = pair("Cl", "Cl", [-1.4, -0.2], gap=1.3)
    scene.play(FadeIn(eqn, shift=UP * 0.1), FadeIn(hh), FadeIn(clcl), run_time=1.0)
    play_in(scene, t, 5, Wait(), run_time=0.3)

    # --- 5. break (cost) and form (release), to scale --------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(why), run_time=0.3)
    scene.play(FadeOut(hh[0]), FadeOut(clcl[0]), hh[1].animate.shift(LEFT * 0.5), hh[2].animate.shift(RIGHT * 0.2 + UP * 0.6),
               clcl[1].animate.shift(LEFT * 0.2 + DOWN * 0.6), clcl[2].animate.shift(RIGHT * 0.5), run_time=1.0)
    per = 6.4 / X.release
    cost_bar = Rectangle(width=X.cost * per, height=0.55, stroke_width=0, fill_color=cfg.UPHILL, fill_opacity=0.9)
    cost_bar.move_to([-0.2, -2.0, 0], aligned_edge=LEFT)
    cost_lab = VGroup(txt("break", cfg.FONT["body"], cfg.UPHILL), eq(rf"+{fx(X.cost)}", cfg.FONT["body"], cfg.UPHILL))
    cost_lab.arrange(RIGHT, buff=0.25).next_to(cost_bar, LEFT, buff=0.3)
    scene.play(GrowFromEdge(cost_bar, LEFT), FadeIn(cost_lab), run_time=0.9)
    scene.wait(1.4)
    # the four atoms re-pair as two H–Cl molecules
    h1, h2, c1, c2 = hh[1], hh[2], clcl[1], clcl[2]
    targets = [([1.1, 0.2], [2.25, 0.2]), ([3.9, 0.2], [5.05, 0.2])]
    scene.play(h1.animate.move_to([*targets[0][0], 0]), c1.animate.move_to([*targets[0][1], 0]),
               h2.animate.move_to([*targets[1][0], 0]), c2.animate.move_to([*targets[1][1], 0]), run_time=1.2)
    bonds = VGroup(*[Line([*a, 0], [*b, 0], stroke_color=cfg.WHITE, stroke_width=7) for a, b in targets])
    bonds.set_z_index(-1)
    rel_bar = Rectangle(width=X.release * per, height=0.55, stroke_width=0, fill_color=cfg.DOWNHILL, fill_opacity=0.9)
    rel_bar.move_to([-0.2, -2.9, 0], aligned_edge=LEFT)
    rel_lab = VGroup(txt("form", cfg.FONT["body"], cfg.DOWNHILL), eq(rf"-{fx(X.release)}", cfg.FONT["body"], cfg.DOWNHILL))
    rel_lab.arrange(RIGHT, buff=0.25).next_to(rel_bar, LEFT, buff=0.3)
    scene.play(Create(bonds), GrowFromEdge(rel_bar, LEFT), FadeIn(rel_lab), run_time=1.0)
    play_in(scene, t, 6, Wait(), run_time=0.3)

    # --- 6. ΔH ≈ broken − formed -------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    rule = paint(eq([r"\Delta H", r"\approx", r"\textstyle\sum E_{\text{broken}}", "-", r"\textstyle\sum E_{\text{formed}}"],
                    cfg.FONT["title"]), {0: cfg.ENTHALPY, 2: cfg.UPHILL, 4: cfg.DOWNHILL}).move_to([0, 1.6, 0])
    fit_width(rule, 12.4)
    scene.play(Write(rule), run_time=1.2)
    scene.wait(0.8)
    calc = paint(eq([r"\Delta H", r"\approx", fx(X.cost), "-", fx(X.release), "=", rd.kj_tex(X.dh, 0)], cfg.FONT["hero"]),
                 {2: cfg.UPHILL, 4: cfg.DOWNHILL})
    answer = boxed(calc, cfg.GREEN).move_to([0, -0.6, 0])
    fit_width(answer, 12.4)
    scene.play(FadeIn(answer, scale=1.04), run_time=0.8)
    more = txt("more out than in", cfg.FONT["body"], cfg.GREEN).move_to([0, -2.5, 0])
    play_in(scene, t, 7, FadeIn(more, shift=UP * 0.1), run_time=0.6)

    # --- 7. an estimate; where the energy comes from ------------------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(FadeOut(rule), FadeOut(more), run_time=0.35)
    scene.play(answer.animate.move_to([0, 2.2, 0]), run_time=0.5)
    est = VGroup(txt("average bond enthalpies", cfg.FONT["body"], cfg.WHITE), txt("→ an estimate", cfg.FONT["body"], cfg.GOLD))
    est.arrange(RIGHT, buff=0.3).move_to([0, 0.6, 0])
    meas = VGroup(txt("measured:", cfg.FONT["body"], cfg.MUTED), eq(rd.kj_tex(X.measured), cfg.FONT["section"], cfg.WHITE))
    meas.arrange(RIGHT, buff=0.3).move_to([0, -0.5, 0])
    scene.play(FadeIn(est, shift=UP * 0.1), run_time=0.6)
    scene.wait(0.6)
    scene.play(FadeIn(meas, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.6)
    when = chip("energy comes out when new bonds form", cfg.DOWNHILL, cfg.FONT["section"]).move_to([0, -2.1, 0])
    fit_width(when, 12.4)
    scene.play(FadeIn(when, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(when, color=cfg.WHITE, scale_factor=1.03)])
