"""Scene 02 — Running a cell backwards.

The 3D Daniell cell from Part 1 (``cell_stage``) runs forward with its bulb
lit: gold electrons go zinc → copper round the wire; a gold arrow "e⁻" above
the wire. Chip "galvanic: chemical → electrical", note "downhill, on its own".

Predict: "Run it backwards?" with a countdown. The bulb gives way to the power
supply body; its display reads 1.50 V (``em.REVERSE.supply``, illustrative)
beside "> 1.10 V". The electrons reverse (direction −1): the zinc plate
thickens, the copper plate thins; "zinc plates out" / "copper dissolves". Name:
"electrolytic: electrical → chemical".

The teal Gibbs slope: a gold ball rolls downhill ("galvanic"), then a gold
arrow "electrical push" shoves it back uphill ("electrolytic").

The books: ΔG = −nFE large; two columns — forward E = +1.10 V, ΔG = −212 kJ;
backward E = −1.10 V, ΔG = +212 kJ (``em.REVERSE``). Last, two rose bars:
"needed 1.10 V" and "supplied 1.50 V", the gap marked "extra: keeps the
current flowing (illustrative)".
"""

from manim_scenes.lesson_flow import *


class Scene02Backwards(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "Running a cell backwards")
    R = em.REVERSE

    # --- 0. the Daniell cell runs by itself -----------------------------------------------------------------------------------
    cell, ns = cell_stage(at=[-0.2, -0.75, 0], zoom=1.05, yaw=0.14, pitch=0.24, bulb_height=1.48)
    ns.current.value = 1.0
    ns.bulb_show.value = 1.0
    ns.progress.value = 0.45
    ns.rate, ns.running = 0.03, True
    show(scene, cell, 0.8)
    zn_t = ns.label(txt("zinc", cfg.FONT["body"], cfg.ZINC), ns.l_top + np.array([0.0, -1.3, 0.0]), LEFT * 1.95)
    cu_t = ns.label(txt("copper", cfg.FONT["body"], cfg.COPPER), ns.r_top + np.array([0.0, -1.3, 0.0]), RIGHT * 2.1)
    scene.play(cell.fade(zn_t, 1.0), cell.fade(cu_t, 1.0), run_time=0.7)
    fwd = Vector([-2.55, 2.45, -0.1], [-1.15, 2.45, -0.1], cfg.ELECTRON, width=0.1, tip=0.34)
    fwd.presence = 0.0
    cell.add_overlay(fwd)
    e_t = ns.label(eq(r"e^-", cfg.FONT["body"], cfg.ELECTRON), [-1.85, 2.45, -0.1], UP * 0.45)
    scene.wait(1.6)
    scene.play(cell.fade(fwd, 1.0), cell.fade(e_t, 1.0), run_time=0.7)
    play_in(scene, t, 1, *cell.turn(yaw=0.22), run_time=3.0)

    # --- 1. galvanic: downhill -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    gal = chip("galvanic: chemical → electrical", cfg.ELECTRON, cfg.FONT["body"]).move_to([0, 3.25, 0])
    scene.play(FadeIn(gal, shift=DOWN * 0.1), run_time=0.7)
    down = note("downhill, on its own", cfg.GIBBS, cfg.FONT["small"]).move_to([.95, -3.48, 0])
    play_in(scene, t, 2, FadeIn(down), run_time=0.6)

    # --- 2. predict: backwards? --------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(gal), FadeOut(down), cell.fade(fwd, 0.0), cell.fade(e_t, 0.0), run_time=0.5)
    ask = lines("Run it", "backwards?", color=cfg.GOLD, size=cfg.FONT["section"]).move_to([-5.3, 1.9, 0])
    scene.play(FadeIn(ask, shift=RIGHT * 0.1), run_time=0.6)
    left = time_left(scene, t, 3)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [5.3, 1.9, 0], 3)

    # --- 3. a supply above 1.10 V: electrons reverse ---------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), ns.bulb_show.to(cell, 0.0), ns.current.to(cell, 0.0), run_time=0.8)
    supply_t = ns.label(txt("power supply", cfg.FONT["small"], cfg.WHITE), ns.centre, UP * 1.61)
    scene.play(cell.fade(ns.supply, 1.0), cell.fade(supply_t, 1.0), run_time=0.8)
    display = ns.label(txt(rd.volts(R.supply), cfg.FONT["body"], cfg.VOLTAGE), ns.centre, UP * 0.85)
    more = VGroup(eq(rf"> {rd.fixed(R.e_cell, 2)}\ \mathrm{{V}}", cfg.FONT["title"], cfg.VOLTAGE),
                  note("the cell's own voltage", cfg.MUTED, cfg.FONT["small"])).arrange(DOWN, buff=0.2)
    fit_width(more, 4.4)
    more.move_to([5.25, 2.46, 0])
    scene.play(cell.fade(display, 1.0), FadeIn(more), run_time=0.7)
    ns.direction.value = -1.0
    ns.rate, ns.running = 0.05, True
    scene.play(ns.current.to(cell, 1.0), run_time=1.0)
    rev = Vector([-1.15, 2.45, -0.1], [-2.55, 2.45, -0.1], cfg.ELECTRON, width=0.1, tip=0.34)
    rev.presence = 0.0
    cell.add_overlay(rev)
    rev_t = ns.label(eq(r"e^-", cfg.FONT["body"], cfg.ELECTRON), [-1.85, 2.45, -0.1], UP * 0.45)
    scene.wait(1.5)
    play_in(scene, t, 4, cell.fade(rev, 1.0), cell.fade(rev_t, 1.0), run_time=0.7)

    # --- 4. zinc plates out, copper dissolves: electrolytic ------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(more), cell.fade(supply_t, 0.0), run_time=0.3)
    plate = txt("zinc plates out", cfg.FONT["small"], cfg.ZINC).move_to([-5.2, 1.2, 0])
    dissolve = txt("copper dissolves", cfg.FONT["small"], cfg.COPPER).move_to([5.0, 1.2, 0])
    scene.play(FadeIn(plate, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.0)
    scene.play(FadeIn(dissolve, shift=DOWN * 0.1), run_time=0.6)
    ely = chip("electrolytic: electrical → chemical", cfg.GOLD, cfg.FONT["body"]).move_to([0, 3.25, 0])
    scene.play(FadeIn(ely, shift=DOWN * 0.1), run_time=0.7)
    scene.wait(1.6)
    hide(scene, cell, 0.6, FadeOut(VGroup(plate, dissolve, ely)))
    slope = GibbsSlope(pm.DANIELL.dg, at=[0.0, -0.2, 0], width=8.4, unit=0.0145)
    hi = txt("Zn + Cu²⁺", cfg.FONT["small"], cfg.WHITE).next_to(slope.point(0.05), UP, buff=0.55)
    lo = txt("Zn²⁺ + Cu", cfg.FONT["small"], cfg.WHITE).next_to(slope.point(0.92), DOWN, buff=0.65)
    x = ValueTracker(0.06)
    ball = always_redraw(lambda: bead(slope.ball_at(x.get_value(), 0.26), cfg.GOLD, 0.26, glow=0.6))
    scene.play(FadeIn(slope), FadeIn(hi), FadeIn(lo), FadeIn(ball), run_time=0.6)
    scene.play(x.animate(rate_func=rush_into).set_value(0.93), run_time=1.3)
    shove = always_redraw(lambda: Arrow(slope.ball_at(x.get_value(), 0.26) + RIGHT * 1.6 + UP * 0.2,
                                        slope.ball_at(x.get_value(), 0.26) + RIGHT * 0.35, buff=0,
                                        color=cfg.ELECTRON, stroke_width=8, max_tip_length_to_length_ratio=0.25))
    push_t = txt("electrical push", cfg.FONT["small"], cfg.ELECTRON).move_to([4.7, 1.9, 0])
    scene.play(FadeIn(shove), FadeIn(push_t), run_time=0.4)
    play_in(scene, t, 5, x.animate(rate_func=smooth).set_value(0.08), run_time=2.4)

    # --- 5. ΔG = −nFE keeps the books ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    ball.clear_updaters()
    shove.clear_updaters()
    scene.play(FadeOut(VGroup(slope, hi, lo, ball, shove, push_t)), run_time=0.5)
    law = eq(r"\Delta G = -\,n F E", cfg.FONT["hero"], cfg.WHITE).move_to([0, 2.3, 0])
    paint(law, {})
    scene.play(FadeIn(law, shift=DOWN * 0.1), run_time=0.8)

    def column(head: str, color: str, e: float, g: int, at) -> VGroup:
        return VGroup(txt(head, cfg.FONT["body"], color),
                      eq(rf"E = {rd.signed_tex(e, 2)}\ \mathrm{{V}}", cfg.FONT["section"], cfg.VOLTAGE),
                      eq(rf"\Delta G = {rd.signed_tex(g)}\ \mathrm{{kJ}}", cfg.FONT["section"], cfg.GIBBS)
                      ).arrange(DOWN, buff=0.4).move_to(at)

    fcol = column("forward (galvanic)", cfg.ELECTRON, R.e_cell, R.dg_forward, [-3.6, -0.6, 0])
    bcol = column("backward (electrolytic)", cfg.GOLD, R.e_back, R.dg_back, [3.6, -0.6, 0])
    divider = Line([0, 0.9, 0], [0, -2.2, 0], stroke_color=cfg.MUTED, stroke_width=3)
    scene.play(FadeIn(fcol, shift=UP * 0.1), run_time=0.8)
    scene.wait(3.4)
    scene.play(Create(divider), FadeIn(bcol, shift=UP * 0.1), run_time=0.8)
    flip = note("both signs flip", cfg.WHITE, cfg.FONT["small"]).move_to([3.6, -2.95, 0])
    play_in(scene, t, 6, FadeIn(flip), run_time=0.6)

    # --- 6. pay for the uphill trip (and a little extra) ---------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(law, fcol, bcol, divider, flip)), run_time=0.5)
    stack = VoltageStack(at=[0.3, -0.6, 0], unit=4.6, hi=2.0)
    need = stack.segment(0, R.e_cell, cfg.VOLTAGE, f"needed {rd.volts(R.e_cell)}")
    extra = stack.segment(R.e_cell, R.supply - R.e_cell, cfg.OVERPOT, "extra")
    sup = txt(f"supplied: {rd.volts(R.supply)}", cfg.FONT["body"], cfg.WHITE).move_to([0.3, 1.8, 0])
    scene.play(FadeIn(stack), run_time=0.5)
    scene.play(GrowFromEdge(need, LEFT), run_time=0.9)
    scene.play(GrowFromEdge(extra, LEFT), FadeIn(sup), run_time=0.8)
    why = lines("the extra keeps", "the current flowing", color=cfg.OVERPOT, size=cfg.FONT["small"]).move_to([0.3, -2.75, 0])
    illus = note("illustrative supply voltage", cfg.MUTED, cfg.FONT["tiny"]).move_to([0.3, 3.3, 0])
    scene.play(FadeIn(why), FadeIn(illus), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(sup, color=cfg.GOLD, scale_factor=1.05)])
