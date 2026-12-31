"""Scene 11 — One heavy load, or grains of sand? The question first: same gas,
same final volume — different work? Then the hero cylinder on its glowing
reservoir plate (constant temperature, 300 K), starting at 3 bar in 1 L
(``ISOTHERMAL``), with a p–V graph beside it: the start dot and a faint
isotherm. Two load blocks (schematic: blocks stand for the extra outside
pressure, the atmosphere gives 1 bar) sweep away together: the piston
leaps to 3 L and the external-pressure staircase drops to 1 bar in one step;
its blue area is 200 J — "sudden: irreversible". Again, with a heap of sand:
grains visibly sweep away in sixteen small batches, the piston climbs in sixteen small
steps and the staircase hugs the isotherm. "More work, or less?" — a
countdown. Then the numerical experiment on a larger graph, one case at a
time with its area and a tally: 1 step 200 J, 2 steps 250 J, 4 steps 285 J,
16 steps 317 J, and the reversible limit (the area under the isotherm)
≈ 330 J. "Reversible": p_ext a hair below p_gas, a tiny change sends it back
(⇄). The trap: slow is not enough — friction wastes energy (red). The result:
the reversible path gives the maximum work out, the most negative w
(w ≈ −330 J).
"""

from manim_scenes.lesson_flow import *

ISO = pm.ISOTHERMAL
N_SAND = 16
GRAINS = 128


class Scene11Sand(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "One heavy load, or grains of sand?")

    # --- 0. the question ---------------------------------------------------------------------------------------------
    q1 = result_label("same gas, same final volume", cfg.WHITE, cfg.FONT["section"]).move_to([0, 0.9, 0])
    q2 = result_label("different work?", cfg.GOLD, cfg.FONT["title"]).move_to([0, -0.4, 0])
    scene.play(FadeIn(q1, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 1, FadeIn(q2, shift=UP * 0.1), run_time=0.8)

    # --- 1. constant temperature, 3 bar in 1 L --------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(q1), FadeOut(q2), run_time=0.4)
    stage, cyl = cylinder_stage(at=[-4.2, -1.3, 0], zoom=0.95, yaw=0.35, pitch=0.28, litres=ISO.start.v, loads=2,
                                plate=True, glass_top=height_of(ISO.v2) + PISTON_T + 0.1)
    g = PVGraph(at=[3.3, -0.1, 0], x_length=6.2, y_length=5.0)
    iso_curve = g.isotherm(ISO, cfg.WHITE, width=3)
    iso_curve.set_stroke(opacity=0.35)
    start_dot = g.dot(ISO.start.v, ISO.start.p, cfg.GOLD)
    show(scene, stage, 0.7)
    tag = chip(f"constant T · {fx(ISO.start.t)} K", cfg.HOT, cfg.FONT["small"]).move_to([-4.2, 3.0, 0])
    scene.play(FadeIn(tag), Create(g.axes), run_time=0.9)
    scene.play(FadeIn(iso_curve), FadeIn(start_dot), run_time=0.8)
    start_lab = eq(rf"{fx(ISO.start.p)}\,\mathrm{{bar}},\ {fx(ISO.start.v)}\,\mathrm{{L}}", cfg.FONT["body"], cfg.GOLD)
    start_lab.next_to(start_dot, RIGHT, buff=0.25)
    play_in(scene, t, 2, FadeIn(start_lab), run_time=0.6)

    # --- 2. remove the load at once: one leap -----------------------------------------------------------------------------
    beat(scene, t, 2)
    schem = note("schematic: blocks = extra outside pressure", cfg.MUTED, cfg.FONT["tiny"]).move_to([-4.2, 2.35, 0])
    fit_width(schem, 6.6)
    scene.play(FadeIn(schem), run_time=0.5)
    scene.wait(2.6)
    removal = Knob(0.0)
    for load in cyl.loads:
        seated = load.centre
        load.centre = lambda seated=seated: np.asarray(seated()) + np.array([-1.85, 0.95, -0.7]) * removal()
    scene.play(removal.to(stage, 1.0), *cyl.fade(cyl.loads, 0.0, rate_func=rush_into), run_time=0.9)
    stage.drop(*cyl.loads)
    stair1 = g.stair_line(ISO, 1)
    scene.play(cyl.to_litres(ISO.v2, rate_func=rush_from), Create(stair1), run_time=1.6)
    end_dot = g.dot(ISO.v2, ISO.p2, cfg.GOLD)
    play_in(scene, t, 3, FadeIn(end_dot), run_time=0.5)

    # --- 3. its work: the area under one bar ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    area1 = g.stair_area(ISO, 1)
    scene.play(FadeIn(area1), FadeOut(start_lab), run_time=0.7)
    w1 = eq(rf"{fx(ISO.work_out(1))}\,\mathrm{{J}}", cfg.FONT["section"], cfg.WORK).move_to(g.c2p(2.0, 0.5))
    scene.play(FadeIn(w1), run_time=0.5)
    irrev = chip("sudden: irreversible", cfg.WHITE, cfg.FONT["small"]).move_to(g.c2p(2.6, 2.9))
    play_in(scene, t, 4, FadeIn(irrev, shift=DOWN * 0.1), run_time=0.6)

    # --- 4. again, with sand: one grain at a time ------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.5, FadeOut(schem), FadeOut(irrev), FadeOut(tag), area1.animate.set_fill(opacity=0.12), FadeOut(w1),
         stair1.animate.set_stroke(opacity=0.25), FadeOut(end_dot))
    stage2, sand = cylinder_stage(at=[-4.2, -1.3, 0], zoom=0.95, yaw=0.35, pitch=0.28, litres=ISO.start.v, sand=GRAINS,
                                  plate=True, glass_top=height_of(ISO.v2) + PISTON_T + 0.1)
    show(scene, stage2, 0.5)
    grain = chip("one grain at a time", cfg.SAND, cfg.FONT["small"]).move_to([-4.2, 3.0, 0])
    scene.play(FadeIn(grain), run_time=0.4)
    pts = g.staircase(ISO, N_SAND)
    traced = VGroup()
    per = GRAINS // N_SAND
    for k, (p, v) in enumerate(ISO.steps(N_SAND)):
        seg = polyline(pts[2 * k:2 * k + 3], cfg.PEXT, 5)
        traced.add(seg)
        # Follow the same grains that vanish from the pile as they sweep aside.
        removed = sand.sand.points()[-per:].copy()
        flight = Knob(0.0)

        def swept_positions():
            f = flight()
            offset = np.array([-1.8 * f, 0.55 * np.sin(PI * f) - 0.5 * f**2, 0.10 * f])
            return removed + offset

        dust = Dots(swept_positions, cfg.SAND, radius=0.053)
        stage2.add_body(dust)
        scene.play(
            flight.to(stage2, 1.0, rate_func=linear),
            stage2.fade(dust, 0.0, rate_func=lambda a: smooth(max(0.0, (a - 0.45) / 0.55))),
            sand.grains.to(stage2, GRAINS - per * (k + 1), rate_func=lambda a: smooth(min(a / 0.16, 1))),
            sand.to_litres(v, rate_func=lambda a: smootherstep(max(0.0, (a - 0.20) / 0.80))),
            Create(seg), run_time=0.56,
        )
        stage2.drop(dust)
    play_in(scene, t, 5, Wait(), run_time=0.1)

    # --- 5. predict: more work, or less? -------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    ask = result_label("more work, or less?", cfg.GOLD, cfg.FONT["section"]).move_to([-4.2, 3.0, 0])
    scene.play(FadeOut(grain), run_time=0.25)
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.5)
    countdown(scene, [-1.3, 1.0, 0], 3)

    # --- 6. the numerical experiment, one case at a time ---------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, stage2, 0.5, FadeOut(ask), FadeOut(traced), FadeOut(stair1), FadeOut(area1),
         FadeOut(start_dot), FadeOut(iso_curve), FadeOut(g.axes))
    big = PVGraph(at=[-2.7, -0.3, 0], x_length=7.4, y_length=5.6)
    curve = big.isotherm(ISO, cfg.WHITE, width=3)
    curve.set_stroke(opacity=0.5)
    scene.play(FadeIn(big.axes), FadeIn(curve), run_time=0.6)
    tally = VGroup()
    shown = None
    for n in pm.STEP_COUNTS:
        word = "step" if n == 1 else "steps"
        row = VGroup(txt(f"{n} {word}", cfg.FONT["body"], cfg.WHITE),
                     txt(f"{fx(ISO.work_out(n))} J", cfg.FONT["body"], cfg.WORK)).arrange(RIGHT, buff=0.5)
        tally.add(row)
    tally.arrange(DOWN, buff=0.32, aligned_edge=RIGHT).move_to([4.9, 0.7, 0])
    for n, row in zip(pm.STEP_COUNTS, tally):
        area = big.stair_area(ISO, n)
        line = big.stair_line(ISO, n, width=4)
        anims = [FadeIn(area), Create(line), FadeIn(row, shift=LEFT * 0.1)]
        if shown is not None:
            anims += [FadeOut(shown[0]), FadeOut(shown[1])]
            tally_prev = tally[list(pm.STEP_COUNTS).index(n) - 1]
            anims.append(tally_prev.animate.set_opacity(0.45))
        scene.play(*anims, run_time=0.7)
        scene.wait(1.75 if n != 1 else 1.0)
        shown = (area, line)
    limit = big.curve_area(ISO, cfg.WORK, 0.5)
    rev_row = VGroup(txt("limit", cfg.FONT["body"], cfg.GOLD),
                     txt(rd.joules(ISO.reversible_work_out, False, 10), cfg.FONT["body"], cfg.GOLD)).arrange(RIGHT, buff=0.5)
    rev_row.next_to(tally, DOWN, buff=0.42, aligned_edge=RIGHT)
    scene.play(FadeOut(shown[0]), FadeOut(shown[1]), FadeIn(limit), curve.animate.set_stroke(opacity=1.0),
               tally[-1].animate.set_opacity(0.45), FadeIn(rev_row, shift=LEFT * 0.1), run_time=0.9)
    play_in(scene, t, 7, Indicate(rev_row, color=cfg.WHITE, scale_factor=1.05), run_time=1.0)

    # --- 7. reversible: always a hair below the gas pressure -------------------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(FadeOut(tally), FadeOut(rev_row), run_time=0.4)
    rev = result_label("reversible", cfg.GOLD, cfg.FONT["title"]).move_to([4.6, 2.2, 0])
    hair = eq(r"p_{\mathrm{ext}}\approx p_{\mathrm{gas}}", cfg.FONT["section"], cfg.PEXT).move_to([4.6, 0.9, 0])
    back = VGroup(txt("tiny change", cfg.FONT["body"], cfg.WHITE), txt("⇄", cfg.FONT["title"], cfg.GOLD))
    back.arrange(RIGHT, buff=0.3).move_to([4.6, -0.4, 0])
    scene.play(FadeIn(rev, shift=DOWN * 0.1), run_time=0.6)
    scene.play(FadeIn(hair), run_time=0.6)
    scene.wait(2.6)
    play_in(scene, t, 8, FadeIn(back, shift=UP * 0.1), run_time=0.7)

    # --- 8. the trap: slow is not enough -------------------------------------------------------------------------------------------------
    beat(scene, t, 8)
    trap = chip("slow + friction", cfg.RED, cfg.FONT["body"]).move_to([4.6, -1.8, 0])
    scene.play(FadeIn(trap, shift=UP * 0.1), run_time=0.5)
    waste = VGroup(txt("wastes energy:", cfg.FONT["small"], cfg.RED),
                   txt("not reversible", cfg.FONT["small"], cfg.RED)).arrange(DOWN, buff=0.12).move_to([4.6, -2.85, 0])
    play_in(scene, t, 9, FadeIn(waste), run_time=0.5)

    # --- 9. maximum work out = most negative w -------------------------------------------------------------------------------------------
    beat(scene, t, 9)
    scene.play(FadeOut(rev), FadeOut(hair), FadeOut(back), FadeOut(trap), FadeOut(waste), run_time=0.4)
    most = result_label("maximum work out", cfg.RESULT, cfg.FONT["section"]).move_to([4.6, 1.6, 0])
    wrev = boxed(eq(rf"w_{{\mathrm{{rev}}}}{rd.joules_tex(ISO.w_rev, True, 10)}", cfg.FONT["title"], cfg.WORK))
    wrev.move_to([4.6, 0.0, 0])
    small = txt("the most negative w", cfg.FONT["body"], cfg.WHITE).move_to([4.6, -1.6, 0])
    scene.play(FadeIn(most, shift=DOWN * 0.1), run_time=0.6)
    scene.play(FadeIn(wrev, scale=1.05), run_time=0.7)
    scene.play(FadeIn(small), run_time=0.5)
    finish(scene, t, fill=lambda left: [Indicate(limit, color=cfg.WORK, scale_factor=1.0)])
