"""Scene 18 — Inside a heat exchanger. The projected 3D shell-and-tube
exchanger returns, clean, turning slowly: blue cold-water tracers run through
the tubes, coral hot-oil tracers zig-zag around the baffles in the shell; chips
"tubes: cold water" and "shell: hot oil". The exchanger glides left and the
design equation arrives painted and boxed: Q̇ = U A F ΔT_lm, with "U: we built
it", "A: hundreds of tubes". On a clean screen, the temperatures along the
exchanger (computed counterflow profiles): the hot line falls from 100 °C to
45 °C left to right, the cold line rises from 20 °C to 40 °C right to left,
tracer dots running each way; the gap between them is shaded, 60 K at one end
and 25 K at the other. A moving marker shows how the gap narrows between
the ends, then ΔT_lm ≈ 40 K arrives boxed, "the logarithmic mean of the gap". Then the
duty: F = 1 (pure counterflow); Q̇ = 484 × 50 × 40 ≈ 967 kW, "nearly a
megawatt". Fouled: two squares of area drawn to scale, 50 m² and 171 m²
("≈ 3.4×"), with "fouling allowance" and "regular cleaning". Last, the
equation again with four lever chips: more area (A),
more mixing for a higher h (U), less fouling (U), a larger temperature
difference (ΔT_lm), each flashing its term.
"""

from manim_scenes.lesson_flow import *

E = hm.EXCHANGER
M = hm.MYSTERY
C = hm.CLEAN


class Scene18Exchanger(Scene):
    def construct(self) -> None:
        play_scene(self)


def design_equation(size: int | None = None) -> MathTex:
    law = eq([r"\dot Q", r"=", r"U", r"A", r"F", r"\Delta T_{\mathrm{lm}}"], size or cfg.FONT["hero"], cfg.WHITE)
    paint(law, {0: cfg.HEAT, 2: cfg.RESULT, 3: cfg.GEOM, 4: cfg.MUTED, 5: cfg.TEMP})
    return law


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "18", "Inside a heat exchanger")
    # Keep the near tube sheet in view so the ends of the bundle read clearly.
    stage = exchanger_stage(at=[0, -0.2, 0], zoom=1.15, yaw=0.67, pitch=0.38)
    show(scene, stage, 1.3)
    tubes = chip("tubes: cold water", cfg.COLD, cfg.FONT["small"]).move_to([4.2, -3.05, 0])
    shell = chip("shell: hot oil", cfg.HOT, cfg.FONT["small"]).move_to([-4.4, 2.9, 0])
    scene.play(*stage.turn(yaw=0.58, pitch=0.42), run_time=2.5)
    scene.play(FadeIn(tubes, shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(shell, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 1, *stage.turn(yaw=0.52), run_time=3.0)

    # --- 1. the design equation -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(tubes), FadeOut(shell), stage.glide([-3.6, 0.6, 0]), stage.zoom_to(0.72), run_time=1.2)
    law = design_equation()
    box = boxed(law).move_to([2.6, -1.9, 0])
    scene.play(FadeIn(box, scale=1.05), run_time=0.9)
    scene.wait(1.4)
    u_note = txt("U: we built it", cfg.FONT["small"], cfg.RESULT).move_to([4.0, 2.3, 0])
    a_note = txt("A: hundreds of tubes", cfg.FONT["small"], cfg.GEOM).move_to([4.0, 1.5, 0])
    scene.play(FadeIn(u_note), Indicate(law[2], color=cfg.RESULT), run_time=0.9)
    scene.wait(1.6)
    scene.play(FadeIn(a_note), Indicate(law[3], color=cfg.GEOM), run_time=0.9)
    play_in(scene, t, 2, *stage.turn(yaw=0.62), run_time=2.0)

    # --- 2. counterflow profiles and the log-mean gap ----------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.7, FadeOut(VGroup(box, u_note, a_note)))
    g = Graph(origin=[-5.0, -2.7, 0], x_unit=8.6, y_unit=0.05, x_range=(0, 1), y_range=(0, 110), x_label="",
              y_label=r"T\ (^{\circ}\mathrm{C})", grid=False)
    ends = VGroup(txt("hot end", cfg.FONT["small"], cfg.MUTED).next_to(g.p(0, 0), DOWN, buff=0.2),
                  txt("cold end", cfg.FONT["small"], cfg.MUTED).next_to(g.p(1, 0), DOWN, buff=0.2))
    hot = g.curve(E.hot, 0, 1, cfg.HOT, 6)
    cold = g.curve(E.cold, 0, 1, cfg.COLD, 6)
    scene.play(FadeIn(g.group), FadeIn(ends), run_time=0.7)
    labels = VGroup(
        eq(rf"{fx(E.hot_in)}^{{\circ}}", cfg.FONT["label"], cfg.HOT).next_to(g.p(0, E.hot_in), LEFT, buff=0.15),
        eq(rf"{fx(E.hot_out)}^{{\circ}}", cfg.FONT["label"], cfg.HOT).next_to(g.p(1, E.hot_out), RIGHT, buff=0.15),
        eq(rf"{fx(E.cold_out)}^{{\circ}}", cfg.FONT["label"], cfg.COLD).next_to(g.p(0, E.cold_out), LEFT, buff=0.15),
        eq(rf"{fx(E.cold_in)}^{{\circ}}", cfg.FONT["label"], cfg.COLD).next_to(g.p(1, E.cold_in), RIGHT, buff=0.15),
    )
    clock = Knob(0.0)

    def tracers():
        group = VGroup()
        for k in range(5):
            x = (k / 5 + 0.08 * clock()) % 1.0
            group.add(Dot(g.p(x, float(E.hot(x))), radius=0.09, color=cfg.HOT))
            xc = 1 - x
            group.add(Dot(g.p(xc, float(E.cold(xc))), radius=0.09, color=cfg.COLD))
        return group

    dots = live(VGroup(), tracers)
    drive(dots, clock, 1.0)
    hot_name = txt("hot oil", cfg.FONT["small"], cfg.HOT).next_to(g.p(0.35, float(E.hot(0.35))), UP, buff=0.25)
    cold_name = txt("cold water", cfg.FONT["small"], cfg.COLD).next_to(g.p(0.6, float(E.cold(0.6))), DOWN, buff=0.3)
    scene.play(Create(hot), FadeIn(labels[0]), FadeIn(hot_name), run_time=1.6)
    scene.play(FadeIn(labels[1]), run_time=0.4)
    scene.play(Create(cold, rate_func=lambda a: a), FadeIn(labels[3]), FadeIn(cold_name), run_time=1.6)
    scene.play(FadeIn(labels[2]), run_time=0.4)
    scene.add(dots)
    scene.play(FadeIn(dots), run_time=0.5)
    xs = np.linspace(0, 1, 60)
    gap_fill = Polygon(*[g.p(x, float(E.hot(x))) for x in xs], *[g.p(x, float(E.cold(x))) for x in xs[::-1]],
                       stroke_width=0, fill_color=cfg.TEMP, fill_opacity=0.22)
    scene.add(gap_fill)
    scene.bring_to_front(hot, cold, dots)
    scene.play(FadeIn(gap_fill), run_time=0.8)
    spans = VGroup()
    for x, value in ((0.0, E.dt_hot_end), (1.0, E.dt_cold_end)):
        shift = RIGHT * 0.35 if x == 0 else LEFT * 0.35
        arrow = DoubleArrow(g.p(x, float(E.hot(x))) + shift, g.p(x, float(E.cold(x))) + shift, buff=0, color=cfg.TEMP,
                            stroke_width=4, tip_length=0.18)
        lab = eq(rf"{fx(value)}\ \mathrm{{K}}", cfg.FONT["label"], cfg.TEMP).next_to(arrow, RIGHT if x == 0 else LEFT, buff=0.12)
        spans.add(VGroup(arrow, lab))
    scene.play(GrowFromCenter(spans[0][0]), FadeIn(spans[0][1]), run_time=0.7)
    scene.wait(0.8)
    scene.play(GrowFromCenter(spans[1][0]), FadeIn(spans[1][1]), run_time=0.7)
    scene.wait(1.0)
    position = Knob(0.13)

    def gap_ends():
        x = position()
        return g.p(x, float(E.cold(x))), g.p(x, float(E.hot(x)))

    low, high = gap_ends()
    ruler = VGroup(Line(low, high, color=cfg.WHITE, stroke_width=4),
                   Dot(low, radius=0.065, color=cfg.WHITE), Dot(high, radius=0.065, color=cfg.WHITE))

    def track_gap(mob):
        low, high = gap_ends()
        mob[0].put_start_and_end_on(low, high)
        mob[1].move_to(low)
        mob[2].move_to(high)

    scene.play(FadeOut(spans), FadeIn(ruler), run_time=0.45)
    ruler.add_updater(track_gap)
    play_in(scene, t, 3, position.to(ruler, 0.87), run_time=3.6)
    ruler.clear_updaters()
    scene.play(FadeOut(ruler), run_time=0.45)
    mean = boxed(eq(rf"\Delta T_{{\mathrm{{lm}}}} \approx {fx(E.lmtd)}\ \mathrm{{K}}", cfg.FONT["section"], cfg.TEMP), cfg.TEMP)
    mean.move_to([2.6, 2.75, 0])
    log_note = txt("the logarithmic mean of the gap", cfg.FONT["small"], cfg.MUTED).next_to(mean, DOWN, buff=0.2)
    play_in(scene, t, 3, FadeIn(mean, scale=1.05), FadeIn(log_note), run_time=0.9)

    # --- 3. F = 1; fifty square metres carry nearly a megawatt ---------------------------------------------------------------
    beat(scene, t, 3)
    dots.clear_updaters()
    clear(scene, run_time=0.6)
    f_line = eq(rf"F = {fx(E.f)}\ \ \text{{(pure counterflow)}}", cfg.FONT["label"], cfg.MUTED).move_to([0, 2.3, 0])
    scene.play(FadeIn(f_line), run_time=0.6)
    calc = eq([r"\dot Q", r"=", rf"{fx(C.u)}", r"\times", rf"{fx(E.area)}", r"\times", rf"{fx(E.lmtd)}"],
              cfg.FONT["hero"], cfg.WHITE).move_to([0, 0.8, 0])
    paint(calc, {0: cfg.HEAT, 2: cfg.RESULT, 4: cfg.GEOM, 6: cfg.TEMP})
    units = VGroup(*[txt(u, cfg.FONT["tiny"], c).next_to(calc[i], DOWN, buff=0.4)
                     for i, u, c in ((2, "W/(m²·K)", cfg.RESULT), (4, "m²", cfg.GEOM), (6, "K", cfg.TEMP))])
    scene.play(FadeIn(calc), FadeIn(units), run_time=0.9)
    scene.wait(1.2)
    duty = boxed(eq(rf"\dot Q \approx {fx(E.duty_clean_kw)}\ \mathrm{{kW}}", cfg.FONT["section"], cfg.RESULT)).move_to([0, -1.4, 0])
    scene.play(FadeIn(duty, scale=1.06), run_time=0.8)
    mw = txt("nearly a megawatt", cfg.FONT["body"], cfg.HEAT).next_to(duty, DOWN, buff=0.35)
    play_in(scene, t, 4, FadeIn(mw), run_time=0.6)

    # --- 4. fouled: 3.4 times the area ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    side = 0.24                                   # screen units per √m²
    big_area = E.area * M.area_factor
    squares = VGroup()
    for k, (area, color, name) in enumerate(((E.area, cfg.STEEL, "clean"), (big_area, cfg.FOUL, "fouled"))):
        s = side * math.sqrt(area)
        sq = Square(side_length=s, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.3)
        sq.move_to([-5.2 + s / 2 + 3.0 * k, -2.6 + s / 2, 0])
        lab = VGroup(txt(name, cfg.FONT["small"], color),
                     eq(rf"{fx(area)}\ \mathrm{{m^2}}", cfg.FONT["label"], cfg.WHITE)).arrange(DOWN, buff=0.12).next_to(sq, UP, buff=0.2)
        squares.add(VGroup(sq, lab))
    same = txt("same duty, same temperatures", cfg.FONT["small"], cfg.MUTED).move_to([3.6, 2.6, 0])
    scene.play(FadeIn(same), GrowFromEdge(squares[0][0], DL), FadeIn(squares[0][1]), run_time=0.9)
    scene.play(GrowFromEdge(squares[1][0], DL), FadeIn(squares[1][1]), run_time=1.4)
    factor = boxed(eq(rf"\approx {fx(M.area_factor, 1)}\times\ \text{{area}}", cfg.FONT["section"], cfg.FOUL), cfg.FOUL)
    factor.move_to([4.0, 1.3, 0])
    scene.play(FadeIn(factor, scale=1.06), run_time=0.7)
    scene.wait(1.6)
    fixes = VGroup(chip("fouling allowance", cfg.GEOM, cfg.FONT["small"]), chip("regular cleaning", cfg.GREEN, cfg.FONT["small"]))
    fixes.arrange(DOWN, buff=0.3).move_to([4.0, -1.0, 0])
    scene.play(FadeIn(fixes[0], shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 5, FadeIn(fixes[1], shift=UP * 0.1), run_time=0.6)

    # --- 5. four levers ------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    law2 = design_equation().move_to([0, 1.7, 0])
    scene.play(FadeIn(law2), run_time=0.7)
    levers = (("more area", 3, cfg.GEOM), ("more mixing: higher h", 2, cfg.RESULT), ("less fouling", 2, cfg.FOUL),
              ("larger temperature difference", 5, cfg.TEMP))
    chips = VGroup(*[chip(words, color, cfg.FONT["small"]) for words, _, color in levers])
    chips.arrange_in_grid(rows=2, cols=2, buff=(0.7, 0.55)).move_to([0, -1.2, 0])
    for chip_mob, (_, part, color) in zip(chips, levers):
        scene.play(FadeIn(chip_mob, shift=UP * 0.1), Indicate(law2[part], color=color, scale_factor=1.25), run_time=0.9)
        scene.wait(0.8)
    finish(scene, t, fill=lambda s: [Indicate(law2, color=cfg.HEAT, scale_factor=1.03)])
