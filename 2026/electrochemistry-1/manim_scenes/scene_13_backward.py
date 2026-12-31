"""Scene 13 — Run it backward.

The 3D Daniell cell runs forward, bulb lit (``cell_stage``), with the chip
"chemistry → electricity" and the question "electricity → chemistry?". The
bulb gives way to a power-supply box wired to push against the cell;
prediction: "Smallest voltage that wins?" with a countdown. Reveal: "more than
1.10 V" (``pm.SUPPLY.minimum``); the supply display reads 1.50 V
(``pm.SUPPLY.volts``, illustrative) and the gold electrons reverse — copper →
zinc round the wire (``direction = −1``). The reaction runs backward
(``pm.RUN`` extent falling): the zinc plate thickens as Zn²⁺ ions plate out and
the copper plate thins as Cu²⁺ ions leave it; half equations Zn²⁺ + 2e⁻ → Zn
and Cu → Cu²⁺ + 2e⁻ tag each electrode. The teal Gibbs slope returns with a
ball shoved uphill by a gold arrow "electrical push" ("ΔG > 0 for this
direction"); name "electrolytic cell". Last, two columns: galvanic —
"chemical → electrical", "spontaneous"; electrolytic — "electrical →
chemical", "driven". Note: "real solutions: other reactions can compete".
"""

from manim_scenes.lesson_flow import *


class Scene13Backward(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "Run it backward")
    S, D = pm.SUPPLY, pm.DANIELL

    # --- 0. chemistry → electricity; and back? ---------------------------------------------------------------------------------
    cell, ns = cell_stage(at=[-0.2, -0.85, 0], zoom=1.02, yaw=0.14, pitch=0.24, bulb_height=1.48)
    ns.current.value = 1.0
    ns.progress.value = 0.65
    show(scene, cell, 0.8)
    fwd = chip("chemistry → electricity", cfg.ELECTRON, cfg.FONT["body"]).move_to([-4.0, 2.95, 0])
    back = chip("electricity → chemistry?", cfg.GOLD, cfg.FONT["body"]).move_to([4.0, 2.95, 0])
    scene.play(*cell.turn(yaw=0.2), run_time=1.6)                  # the heading retires first
    scene.play(FadeIn(fwd, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 1, FadeIn(back, shift=DOWN * 0.1), run_time=0.6)

    # --- 1. a power supply pushes against the cell: predict -----------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(fwd), FadeOut(back), ns.bulb_show.to(cell, 0.0), ns.current.to(cell, 0.0), run_time=0.8)
    supply_t = ns.label(txt("power supply", cfg.FONT["small"], cfg.WHITE), ns.centre + np.array([0.0, 0.5, 0.0]), UP * 0.4)
    scene.play(cell.fade(ns.supply, 1.0), cell.fade(supply_t, 1.0), run_time=0.8)
    scene.wait(0.5)
    ask = lines("Smallest voltage", "that wins?", color=cfg.GOLD, size=cfg.FONT["section"]).move_to([-4.9, 1.4, 0])
    scene.play(FadeIn(ask, shift=RIGHT * 0.1), run_time=0.6)
    countdown(scene, [4.9, 1.4, 0], 3)
    beat(scene, t, 2)

    # --- 2. more than 1.10 V: the electrons reverse ---------------------------------------------------------------------------
    more = eq(rf"> {rd.fixed(S.minimum, 2)}\ \mathrm{{V}}", cfg.FONT["title"], cfg.VOLTAGE).move_to([-4.9, 1.4, 0])
    scene.play(FadeOut(ask), run_time=0.3)
    scene.play(FadeIn(more, scale=1.1), run_time=0.5)
    display = ns.label(txt(rd.volts(S.volts), cfg.FONT["body"], cfg.VOLTAGE), ns.centre, UP * 0.85)
    illus = note("ideal threshold · real cells need margin").move_to([4.55, 2.3, 0])
    fit_width(illus, 5.2)
    scene.play(cell.fade(supply_t, 0.0, rate_func=squish_rate_func(smooth, 0.0, 0.46)),
               cell.fade(display, 1.0, rate_func=squish_rate_func(smooth, 0.48, 1.0)),
               FadeIn(illus), run_time=0.6)
    ns.direction.value = -1.0
    ns.rate, ns.running = 0.045, True
    scene.play(ns.current.to(cell, 1.0), run_time=1.0)
    rev = Vector([-0.9, 1.55, -0.1], [-2.6, 1.55, -0.1], cfg.ELECTRON, width=0.1, tip=0.34)
    rev.presence = 0.0
    cell.add_overlay(rev)
    rev_t = ns.label(eq(r"e^-", cfg.FONT["body"], cfg.ELECTRON), [-1.75, 1.55, -0.1], DOWN * 0.4)
    play_in(scene, t, 3, cell.fade(rev, 1.0), cell.fade(rev_t, 1.0), run_time=0.7)

    # --- 3. each half reaction runs backward ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    zn_eq = half_equation([r"\mathrm{Zn^{2+}}", "+", r"2e^-"], [r"\mathrm{Zn}"], 2).scale(0.75).move_to([-4.3, 2.95, 0])
    cu_eq = half_equation([r"\mathrm{Cu}"], [r"\mathrm{Cu^{2+}}", "+", r"2e^-"], 4).scale(0.75).move_to([4.3, 2.95, 0])
    plate = note("zinc plates out", cfg.ZINC).next_to(zn_eq, DOWN, buff=0.3)
    dissolve = note("copper dissolves", cfg.COPPER).next_to(cu_eq, DOWN, buff=0.3)
    scene.play(FadeOut(more), FadeOut(illus), run_time=0.4)
    scene.play(FadeIn(zn_eq, shift=DOWN * 0.1), FadeIn(plate), run_time=0.8)
    scene.wait(1.4)
    scene.play(FadeIn(cu_eq, shift=DOWN * 0.1), FadeIn(dissolve), run_time=0.8)
    play_in(scene, t, 4, *cell.turn(yaw=0.22), run_time=2.0)

    # --- 4. uphill: the electrolytic cell ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, cell, 0.6, FadeOut(VGroup(plate, dissolve, zn_eq, cu_eq)))
    slope = GibbsSlope(D.dg, at=[0.6, -0.6, 0], width=7.6, unit=0.0155, steps=1)
    hi = txt("Zn + Cu²⁺", cfg.FONT["small"], cfg.WHITE).next_to(slope.point(0.06), UP, buff=0.5)
    lo = txt("Zn²⁺ + Cu", cfg.FONT["small"], cfg.WHITE).next_to(slope.point(0.9), DOWN, buff=0.6)
    x = ValueTracker(0.95)
    ball = always_redraw(lambda: bead(slope.ball_at(x.get_value(), 0.26), cfg.GOLD, 0.26, glow=0.6))
    shove = always_redraw(lambda: Arrow(slope.ball_at(x.get_value(), 0.26) + RIGHT * 1.6 + UP * 0.25,
                                        slope.ball_at(x.get_value(), 0.26) + RIGHT * 0.35 + UP * 0.05, buff=0,
                                        color=cfg.ELECTRON, stroke_width=8, max_tip_length_to_length_ratio=0.25))
    push_t = txt("electrical push", cfg.FONT["small"], cfg.ELECTRON).move_to([4.6, 1.6, 0])
    scene.play(FadeIn(slope), FadeIn(hi), FadeIn(lo), FadeIn(ball), run_time=0.7)
    scene.play(FadeIn(shove), FadeIn(push_t), run_time=0.5)
    scene.play(x.animate(rate_func=smooth).set_value(0.08), run_time=2.4)
    uphill = eq(r"\Delta G > 0\ \text{(this way)}", cfg.FONT["body"], cfg.GIBBS).move_to([-3.6, -2.7, 0])
    name = result_label("electrolytic cell", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.0, 0])
    scene.play(FadeIn(uphill), run_time=0.5)
    play_in(scene, t, 5, FadeIn(name, shift=DOWN * 0.1), run_time=0.7)

    # --- 5. galvanic vs electrolytic -------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    ball.clear_updaters()
    shove.clear_updaters()
    scene.play(FadeOut(VGroup(slope, hi, lo, ball, shove, push_t, uphill, name)), run_time=0.5)
    left = VGroup(result_label("galvanic", cfg.ELECTRON, cfg.FONT["section"]),
                  txt("chemical → electrical", cfg.FONT["body"], cfg.WHITE),
                  txt("spontaneous: ΔG < 0", cfg.FONT["small"], cfg.GIBBS)).arrange(DOWN, buff=0.4)
    right = VGroup(result_label("electrolytic", cfg.GOLD, cfg.FONT["section"]),
                   txt("electrical → chemical", cfg.FONT["body"], cfg.WHITE),
                   txt("driven: ΔG > 0", cfg.FONT["small"], cfg.GIBBS)).arrange(DOWN, buff=0.4)
    left.move_to([-3.6, 0.6, 0])
    right.move_to([3.6, 0.6, 0])
    divider = Line([0, 2.2, 0], [0, -1.0, 0], stroke_color=cfg.MUTED, stroke_width=3)
    scene.play(FadeIn(left, shift=RIGHT * 0.15), run_time=0.7)
    scene.play(Create(divider), FadeIn(right, shift=LEFT * 0.15), run_time=0.7)
    real = note("real solutions: other reactions can compete").move_to([0, -2.3, 0])
    scene.play(FadeIn(real), run_time=0.5)
    finish(scene, t, fill=lambda left_s: [Indicate(left[0], color=cfg.ELECTRON), Indicate(right[0], color=cfg.GOLD)])
