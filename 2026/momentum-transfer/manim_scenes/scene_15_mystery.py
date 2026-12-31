"""Scene 15 — The mystery solved. Tracers flow through the opening pipes.
A cross-section shrinks to half its diameter while a speed arrow grows
fourfold. Animated velocity profiles and braces show the thinner layer,
then the wall-stress result appears below the pipe. Two 3D pipe sections
turn as the lower one shrinks, showing a quarter of the end area and half
the wall area. Each factor enters the tally before multiplying to 16.
The Hagen–Poiseuille equation follows. A countdown leads into the Reynolds
number check: the marker slides from 500 to 1000 inside the laminar band,
then the two pressure bars rise to 16 and 256 kPa.
"""

from manim_scenes.lesson_flow import *

P, S, M = pm.PIPE, pm.SMALL, pm.MYSTERY
BIG = PipeView([-2.3, 1.45, 0], 8.6, 0.95)
LIT = PipeView([-2.3, -1.45, 0], 8.6, 0.95 * S.diameter / P.diameter)
TALLY_X = 4.7
ROWS_Y = (1.7, 0.65, -0.4)
REACH = 0.85                 # big pipe's peak arrow; the small one is MYSTERY.speed_factor longer
DIAMETER_RATIO = S.diameter / P.diameter


class Scene15Mystery(Scene):
    def construct(self) -> None:
        play_scene(self)


def tally_row(factor: float, words: str, color: str) -> VGroup:
    row = VGroup(eq(rf"\times {fx(factor)}", cfg.FONT["section"], color), txt(words, cfg.FONT["body"], color))
    row.arrange(RIGHT, buff=0.3)
    return row


def flow_tracers(clock: Knob) -> VGroup:
    """Keep the original flow and its fourfold speed-up visible in the two pipes."""
    color = mu.mix(cfg.LIQUID_FILL, cfg.WHITE, 0.45)
    return VGroup(*[view.tracers(clock, parabola, 2.0 * pipe.u_max, rows=4, per_row=5, radius=0.041,
                                color=color, seed=seed)
                    for view, pipe, seed in ((BIG, P, 21), (LIT, S, 22))])


def geometry_stage(diameter_ratio: Knob) -> Stage:
    """Two equal-length fluid plugs with visible end faces and curved walls."""
    stage = Stage(at=[-2.35, 0.3, 0], zoom=1.02, yaw=0.56, pitch=0.14, distance=35)
    left, right, radius = -2.85, 2.85, 1.0
    axis = (1, 0, 0)
    angles = np.linspace(0, TAU, 17)
    for y, ratio in ((1.25, lambda: 1.0), (-1.20, diameter_ratio)):
        def point(x, angle, y=y, ratio=ratio):
            r = radius * ratio()
            return [x, y + r * np.cos(angle), r * np.sin(angle)]

        r = lambda ratio=ratio: radius * ratio()
        skin = [Face(lambda a=a, b=b, point=point:
                     [point(left, a), point(right, a), point(right, b), point(left, b)],
                     cfg.FLUX, opacity=0.14, edge_opacity=0)
                for a, b in zip(angles[:-1], angles[1:])]
        lines = [Segment(lambda a=a, point=point: point(left, a), lambda a=a, point=point: point(right, a),
                         cfg.FLUX, width=2.7, opacity=0.60) for a in angles[:-1:4]]
        rims = [Hoop([x, y, 0], r, color, axis=axis, width=9, stripes=0)
                for x, color in ((left, cfg.PRESSURE), (right, cfg.FLUX))]
        end = Disc([left - 0.02, y, 0], r, cfg.PRESSURE, normal=axis, opacity=0.55)
        stage.add_body(*skin, *lines, *rims, end)
    return stage


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "The mystery solved")
    clock = Knob(0.0)
    holder = VMobject()
    drive(holder, clock, 1.0)
    scene.add(holder)

    # --- 0. halve D, keep Q -------------------------------------------------------------------------------------------------------------
    pipes = VGroup(BIG.body(), LIT.body())
    scene.play(FadeIn(pipes), run_time=0.8)
    tracers = flow_tracers(clock)
    scene.add(tracers)
    same = txt("same flow rate", cfg.FONT["body"], cfg.VEL).move_to([-2.3, 0.0, 0])
    head = txt("pressure drop", cfg.FONT["body"], cfg.PRESSURE).move_to([TALLY_X, 2.85, 0])
    slots = VGroup(*[txt("× ?", cfg.FONT["section"], cfg.MUTED).move_to([TALLY_X - 1.2, y, 0]) for y in ROWS_Y])
    scene.play(FadeIn(same), run_time=0.5)
    scene.play(FadeIn(head), LaggedStart(*[FadeIn(s_) for s_ in slots], lag_ratio=0.2), run_time=1.0)
    rows = VGroup(tally_row(M.speed_factor, "speed", cfg.VEL), tally_row(M.gradient_factor, "thinner layer", cfg.GEOM),
                  tally_row(M.geometry_factor, "geometry", cfg.PRESSURE))
    for row, y in zip(rows, ROWS_Y):
        row.move_to([TALLY_X - 1.6, y, 0], aligned_edge=LEFT)
    play_in(scene, t, 1, Wait(), run_time=0.5)

    # --- 1. a quarter of the area → four times faster --------------------------------------------------------------------------------
    beat(scene, t, 1)
    freeze(tracers)
    scene.play(FadeOut(VGroup(pipes, tracers, same)), run_time=0.55)
    big_r = 1.5
    big_disc = disc_section([-4.6, 0.7, 0], big_r)
    small_disc = disc_section([-0.6, 0.7, 0], big_r)
    discs = VGroup(big_disc, small_disc)
    scene.play(FadeIn(discs, shift=UP * 0.1), run_time=0.65)
    scene.play(small_disc.animate.scale(DIAMETER_RATIO), run_time=1.25)
    quarter = eq(r"\tfrac{1}{4}\ \text{area}", cfg.FONT["section"], cfg.GEOM).next_to(discs[1], UP, buff=0.4)
    scene.play(FadeIn(quarter, shift=DOWN * 0.1), run_time=0.6)
    v_big = VecArrow([-5.2, -1.65, 0], [-5.2 + 0.6, -1.65, 0], cfg.VEL, width=0.12, tip_len=0.28, live=False)
    speed = Knob(1.0)
    start_speed = np.array([-1.6, -1.65, 0])
    v_small = VecArrow(start_speed, lambda: start_speed + RIGHT * 0.6 * speed(), cfg.VEL, width=0.12, tip_len=0.28)
    faster = txt(f"{fx(M.speed_factor)} × faster", cfg.FONT["body"], cfg.VEL).move_to([-0.3, -2.45, 0])
    scene.play(FadeIn(v_big, shift=RIGHT * 0.2), FadeIn(v_small, shift=RIGHT * 0.2), run_time=0.55)
    scene.play(speed.to(holder, M.speed_factor), run_time=1.25)
    scene.play(FadeIn(faster), run_time=0.5)
    scene.play(FadeOut(slots[0]), run_time=0.3)
    scene.play(FadeIn(rows[0], shift=LEFT * 0.2), run_time=0.6)
    play_in(scene, t, 2, Wait(), run_time=0.5)

    # --- 2. the same drop across half the distance: gradient ×2 again → wall stress ×8 -----------------------------------------------
    beat(scene, t, 2)
    freeze(v_small)
    scene.play(FadeOut(VGroup(discs, quarter, v_big, v_small, faster)), run_time=0.5)
    scene.play(FadeIn(pipes), run_time=0.5)
    tracers = flow_tracers(clock)
    scene.add(tracers)
    xf = 0.12
    profs = VGroup(BIG.profile(parabola, REACH, xf, 9, edge=0.94),
                   LIT.profile(parabola, REACH * M.speed_factor, xf, 7, edge=0.94))
    for profile in profs:
        scene.play(FadeIn(profile[0]), LaggedStart(*[GrowFromPoint(arrow, arrow.tail_src) for arrow in profile.arrows],
                                                   lag_ratio=0.15), run_time=1.1)
        scene.play(Create(profile[2]), run_time=0.6)
    reach = M.speed_factor * REACH
    drop = BraceBetweenPoints(LIT.p(xf, 1) + UP * 0.05, LIT.p(xf, 1) + RIGHT * reach + UP * 0.05, UP, color=cfg.VEL)
    spans = VGroup(*[BraceBetweenPoints(view.p(xf, 1), view.p(xf, 0), LEFT, color=cfg.GEOM).shift(LEFT * 0.25)
                     for view in (BIG, LIT)])
    scene.play(GrowFromCenter(drop), run_time=0.5)
    scene.play(GrowFromCenter(spans[0]), GrowFromCenter(spans[1]), run_time=0.6)
    caption_at = [-2.3, -2.95, 0]
    half = txt("half the distance to the wall", cfg.FONT["small"], cfg.GEOM).move_to(caption_at)
    scene.play(FadeIn(half), run_time=0.4)
    stress = boxed(txt(f"wall stress × {fx(M.stress_factor)}", cfg.FONT["body"], cfg.FLUX), cfg.FLUX)
    stress.move_to(caption_at)
    walls = VGroup(*[Line(LIT.p(0.3, sign), LIT.p(0.93, sign), stroke_color=cfg.FLUX, stroke_width=5)
                     for sign in (-1, 1)])
    scene.play(LaggedStart(*[Create(line) for line in walls], lag_ratio=0.2), run_time=1.15)
    scene.play(fade_through(half, stress), run_time=0.85)
    scene.play(FadeOut(slots[1]), run_time=0.3)
    scene.play(FadeIn(rows[1], shift=LEFT * 0.2), run_time=0.6)
    play_in(scene, t, 3, Wait(), run_time=0.5)

    # --- 3. end face ¼, wall only ½ → twice the pressure per pascal --------------------------------------------------------------------
    beat(scene, t, 3)
    freeze(tracers)
    scene.play(FadeOut(VGroup(pipes, tracers, profs, drop, spans, walls, stress)), run_time=0.5)
    ratio = Knob(1.0)
    stage = geometry_stage(ratio)
    show(scene, stage, 0.65)
    scene.play(ratio.to(stage, DIAMETER_RATIO), *stage.turn(yaw=0.71, pitch=0.23), run_time=2.0)
    labels = VGroup(eq(r"\text{end area}\ \times\tfrac{1}{4}", cfg.FONT["label"], cfg.PRESSURE),
                    eq(r"\text{wall area}\ \times\tfrac{1}{2}", cfg.FONT["label"], cfg.FLUX))
    for label, x in zip(labels, (-4.65, -0.15)):
        fit_width(label, 3.9)
        label.move_to([x, -2.85, 0])
    scene.play(FadeIn(labels[0], shift=UP * 0.1), run_time=0.6)
    scene.play(*stage.turn(yaw=0.41, pitch=0.15), run_time=1.6)
    scene.play(FadeIn(labels[1], shift=UP * 0.1), run_time=0.55)
    scene.play(FadeOut(slots[2]), run_time=0.3)
    scene.play(FadeIn(rows[2], shift=LEFT * 0.2), run_time=0.6)
    play_in(scene, t, 4, *stage.turn(yaw=0.57, pitch=0.22), run_time=4.5)

    # --- 4. 4 × 2 × 2 = 16 = 2⁴: Hagen–Poiseuille -------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.6, FadeOut(labels))
    product = eq([rf"{fx(M.speed_factor)}", r"\times", rf"{fx(M.gradient_factor)}", r"\times", rf"{fx(M.geometry_factor)}",
                  "=", rf"{fx(M.ratio)}", "=", r"2^4"], cfg.FONT["hero"])
    paint(product, {0: cfg.VEL, 2: cfg.GEOM, 4: cfg.PRESSURE, 6: cfg.RESULT, 8: cfg.RESULT})
    product.move_to([-2.2, 1.3, 0])
    for row, factor, color in zip(rows, (product[:1], product[1:3], product[3:5]), (cfg.VEL, cfg.GEOM, cfg.PRESSURE)):
        scene.play(Indicate(row, color=color, scale_factor=1.04), FadeIn(factor, shift=UP * 0.14), run_time=0.7)
    scene.play(FadeIn(product[5:7], shift=LEFT * 0.1), run_time=0.6)
    scene.play(FadeIn(product[7:]), run_time=0.5)
    hp = boxed(eq([r"\Delta P", "=", r"\frac{128\, \mu L Q}{\pi D^4}"], cfg.FONT["hero"]))
    paint(hp.body, {0: cfg.PRESSURE, 2: cfg.WHITE})
    hp.move_to([-2.2, -1.3, 0])
    name = txt("Hagen–Poiseuille", cfg.FONT["body"], cfg.RESULT).next_to(hp, DOWN, buff=0.25)
    scene.wait(1.0)
    scene.play(FadeIn(hp, scale=1.05), FadeIn(name), run_time=0.9)
    play_in(scene, t, 5, Indicate(hp.body[2], color=cfg.GEOM, scale_factor=1.05), run_time=1.0)

    # --- 5. your turn: still laminar? ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    turn = txt("Your turn: is the flow still laminar?", cfg.FONT["section"], cfg.ANCHOR).move_to([0, 2.3, 0])
    fit_width(turn, 12.0)
    givens = VGroup(given(rf"\mathrm{{Re}} = {fx(P.reynolds)}", cfg.RE, cfg.FONT["section"]),
                    given(rf"U \times {fx(M.speed_factor)}", cfg.VEL, cfg.FONT["section"]),
                    given(r"D \times \tfrac{1}{2}", cfg.GEOM, cfg.FONT["section"])).arrange(RIGHT, buff=0.6)
    givens.move_to([0, 0.7, 0])
    form = eq(r"\mathrm{Re} = \frac{U D}{\nu}", cfg.FONT["section"], cfg.RE).move_to([0, -0.9, 0])
    scene.play(FadeIn(turn, shift=DOWN * 0.1), run_time=0.7)
    scene.play(LaggedStart(*[FadeIn(g, shift=UP * 0.1) for g in givens], lag_ratio=0.25), run_time=1.0)
    scene.play(FadeIn(form), run_time=0.5)
    cue(scene, t, beat_time(scene, 6) - 5.08)
    countdown(scene, [0, -2.6, 0], 5)

    # --- 6. Re 500 → 1000: still laminar; 16 → 256 kPa -------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.6)
    lo_line, hi_line, left, right, y = 2.0, 4.0, -6.6, 1.4, 1.2

    def xr(re):
        return left + (np.log10(re) - lo_line) / (hi_line - lo_line) * (right - left)
    band = VGroup(Rectangle(width=xr(pm.LAMINAR_LIMIT) - left, height=0.5, stroke_width=0, fill_color=regime_color(500),
                            fill_opacity=0.6).move_to([(left + xr(pm.LAMINAR_LIMIT)) / 2, y, 0]),
                  Rectangle(width=right - xr(pm.LAMINAR_LIMIT), height=0.5, stroke_width=0, fill_color=cfg.MUTED,
                            fill_opacity=0.35).move_to([(right + xr(pm.LAMINAR_LIMIT)) / 2, y, 0]))
    lam = txt("Laminar", cfg.FONT["tiny"], cfg.WHITE).move_to([left + 0.23, y, 0], aligned_edge=LEFT)
    limit = txt(grouped(pm.LAMINAR_LIMIT).replace(r"\,", ","), cfg.FONT["small"], cfg.WHITE)
    limit.next_to([xr(pm.LAMINAR_LIMIT), y - 0.25, 0], DOWN, buff=0.12)
    scene.play(FadeIn(band), FadeIn(lam), FadeIn(limit), run_time=0.7)
    start_re = np.array([xr(P.reynolds), y, 0])
    end_re = np.array([xr(S.reynolds), y, 0])
    marker = glow_dot(start_re, cfg.WHITE, 0.15, 2.0)
    start_number = txt(fx(P.reynolds), cfg.FONT["body"], cfg.WHITE).move_to(start_re + UP * 0.73)
    end_number = txt(fx(S.reynolds), cfg.FONT["body"], cfg.WHITE).move_to(end_re + UP * 0.73)
    doubles = eq(rf"\times {fx(M.speed_factor)} \times \tfrac{{1}}{{2}} = \times {fx(S.reynolds / P.reynolds)}",
                 cfg.FONT["section"], cfg.RE).move_to([-2.6, 2.95, 0])
    scene.play(FadeIn(doubles), FadeIn(marker), FadeIn(start_number), run_time=0.6)
    scene.play(FadeOut(start_number), run_time=0.35)
    scene.play(marker.animate.move_to(end_re), run_time=1.65)
    scene.play(FadeIn(end_number, shift=UP * 0.10), run_time=0.45)
    ok = VGroup(check_mark(0.4), txt(f"Still laminar · {fx(M.ratio)}× is exact", cfg.FONT["body"], cfg.BAL)).arrange(RIGHT, buff=0.25)
    ok.move_to([-2.6, -1.0, 0])
    scene.play(FadeIn(ok, shift=UP * 0.1), run_time=0.6)
    bar_max = 3.6
    bars = VGroup()
    for k, (pipe, name) in enumerate(((P, "big"), (S, "half-size"))):
        x = 3.6 + 2.2 * k
        bar = vbar(bar_max * pipe.kpa / S.kpa, cfg.PRESSURE, width=1.0).move_to([x, -2.6, 0], aligned_edge=DOWN)
        value = eq(rf"{fx(pipe.kpa)}\ \mathrm{{kPa}}", cfg.FONT["body"], cfg.PRESSURE).next_to(bar, UP, buff=0.15)
        lab = txt(name, cfg.FONT["small"], cfg.MUTED).next_to([x, -2.6, 0], DOWN, buff=0.15)
        bars.add(VGroup(bar, value, lab))
    scene.play(GrowFromEdge(bars[0][0], DOWN), FadeIn(bars[0][1:]), run_time=0.7)
    scene.play(GrowFromEdge(bars[1][0], DOWN), FadeIn(bars[1][1:]), run_time=1.6)
    finish(scene, t, fill=lambda s_: [Indicate(bars[1][1], color=cfg.PRESSURE, scale_factor=1.06)])
