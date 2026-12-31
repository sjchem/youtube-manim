"""Scene 16 — The mystery solved. The clean wall from scene 15 (schematic
widths) gains an amber deposit layer on its hot side, "1 mm deposit". On the
right: k_deposit = 0.2 against k_steel = 15, "75× lower", then
R_deposit = 5 m²·K/kW. Prediction: the clean resistance bar (2.07) is shown
with "Where does the total land?" and a countdown. Reveal, on a clean screen:
the clean bar and the fouled bar one above the other at the same scale (2.07 →
7.07, the amber deposit segment dwarfing the rest), then U bars: 484 → 142
W/(m²·K) and a boxed "−71 %". Next the fouled wall again with the model's
temperature staircase from 80 °C to 20 °C: a cliff of 42 K inside the
deposit, "71 % of the whole drop", and "1 mm outweighs the metal + both films".
Last, the lesson in two lines: "Heat transfer is not limited by the thickest
layer. It is controlled by the greatest thermal resistance."
"""

from manim_scenes.lesson_flow import *

M = hm.MYSTERY
C, F = hm.CLEAN, hm.FOULED
UNIT_TXT = r"\mathrm{m^2\,K/kW}"


class Scene16Mystery(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "The mystery solved")
    clean = WallStack(C, left=-6.6, bottom=-2.4, height=3.8)
    fouled = WallStack(F, left=-6.6, bottom=-2.4, height=3.8)
    c_bands, c_names = clean.bands(), layer_names(clean)
    scene.play(FadeIn(c_bands), FadeIn(c_names), run_time=0.8)
    f_bands, f_names = fouled.bands(), layer_names(fouled)
    deposit_band = f_bands[1]
    rest = VGroup(*[b for k, b in enumerate(f_bands) if k != 1])
    scene.play(ReplacementTransform(c_bands, rest), ReplacementTransform(c_names, VGroup(*[n for k, n in enumerate(f_names) if k != 1])),
               run_time=1.0)
    scene.play(GrowFromEdge(deposit_band, LEFT), FadeIn(f_names[1]), run_time=0.9)
    one_mm = txt("1 mm deposit", cfg.FONT["body"], cfg.FOUL).move_to([3.6, 2.4, 0])
    play_in(scene, t, 1, FadeIn(one_mm), Indicate(deposit_band, color=cfg.FOUL, scale_factor=1.04), run_time=0.9)

    # --- 1. k = 0.2: seventy-five times lower than steel → five units -----------------------------------------------------
    beat(scene, t, 1)
    ks = VGroup(eq(rf"k_{{\text{{deposit}}}} = {fx(hm.DEPOSIT.k, 1)}", cfg.FONT["label"], cfg.FOUL),
                eq(rf"k_{{\text{{steel}}}} = {fx(hm.STEEL.k)}", cfg.FONT["label"], cfg.STEEL)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    ks.move_to([3.0, 1.0, 0])
    scene.play(FadeIn(ks[0]), run_time=0.6)
    scene.play(FadeIn(ks[1]), run_time=0.6)
    lower = txt(f"{fx(M.deposit_vs_steel)}× lower", cfg.FONT["body"], cfg.RESULT).next_to(ks, RIGHT, buff=0.5)
    scene.play(FadeIn(lower, scale=1.1), run_time=0.6)
    scene.wait(1.6)
    r_dep = boxed(eq(rf"R_{{\text{{deposit}}}} = {fx(F.r('deposit') * 1000)}\ " + UNIT_TXT, cfg.FONT["label"], cfg.FOUL))
    r_dep.move_to([3.9, -1.0, 0])
    scene.play(FadeIn(r_dep, scale=1.05), run_time=0.7)
    same = txt(f"same thickness, {fx(M.deposit_vs_steel)}× the resistance", cfg.FONT["small"], cfg.MUTED).next_to(r_dep, DOWN, buff=0.3)
    play_in(scene, t, 2, FadeIn(same), run_time=0.6)

    # --- 2. predict the total -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(ks, lower, r_dep, same, one_mm)), run_time=0.5)
    unit = 0.82
    clean_bar = ResistanceBar([0.6, 1.2, 0], unit=unit, height=0.6).segments(C)
    clean_lab = eq(rf"{fx(C.total * 1000, 2)}", cfg.FONT["label"], cfg.RES).next_to(clean_bar, RIGHT, buff=0.3)
    ask = txt("Where does the total land?", cfg.FONT["body"], cfg.GOLD).move_to([3.7, 2.4, 0])
    scene.play(FadeIn(clean_bar), FadeIn(clean_lab), FadeIn(ask), run_time=0.7)
    countdown(scene, [3.7, -0.5, 0], 3)
    cue(scene, t, beat_time(scene, 3) - 0.01)

    # --- 3. 2 → 7; U 484 → 142; 71 % gone -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(rest, deposit_band, f_names, ask)), run_time=0.5)
    start_x = -5.6
    rows = VGroup()
    for k, (wall, name) in enumerate(((C, "clean"), (F, "fouled"))):
        y = 2.3 - 1.25 * k
        segs = ResistanceBar([start_x, y, 0], unit=1.45, height=0.62).segments(wall)
        label = txt(name, cfg.FONT["small"], cfg.WHITE if k == 0 else cfg.FOUL).next_to(segs, LEFT, buff=0.3)
        total = eq(rf"{fx(wall.total * 1000, 2)}", cfg.FONT["label"], cfg.RES).next_to(segs, RIGHT, buff=0.3)
        rows.add(VGroup(label, segs, total))
    head = eq(r"R_{\text{total}}\ \ (" + UNIT_TXT + ")", cfg.FONT["small"], cfg.RES).move_to([3.4, 3.15, 0])
    scene.play(ReplacementTransform(VGroup(clean_bar, clean_lab), VGroup(rows[0][1], rows[0][2])), FadeIn(rows[0][0]),
               FadeIn(head), run_time=0.9)
    scene.play(FadeIn(rows[1][0]), LaggedStart(*[GrowFromEdge(s, LEFT) for s in rows[1][1]], lag_ratio=0.4), run_time=1.8)
    scene.play(FadeIn(rows[1][2], scale=1.1), run_time=0.6)
    scene.wait(1.0)
    u_unit = 5.4 / M.u_clean
    u_rows = VGroup()
    for k, (value, name, color) in enumerate(((C.u, "U clean", cfg.RESULT), (F.u, "U fouled", cfg.FOUL))):
        y = -0.95 - 1.05 * k
        bar = hbar(u_unit * value, color, 0.55).move_to([start_x, y, 0], aligned_edge=LEFT)
        label = txt(name, cfg.FONT["small"], color).next_to(bar, LEFT, buff=0.3)
        label.align_to(rows[0][0], RIGHT)
        number = eq(rf"{fx(value)}", cfg.FONT["label"], color).next_to(bar, RIGHT, buff=0.3)
        u_rows.add(VGroup(label, bar, number))
    u_unit_lab = eq(r"\mathrm{W/(m^2\,K)}", cfg.FONT["small"], cfg.MUTED).move_to([4.6, -0.95, 0])
    scene.play(FadeIn(u_rows[0][0]), GrowFromEdge(u_rows[0][1], LEFT), FadeIn(u_rows[0][2]), FadeIn(u_unit_lab), run_time=0.9)
    scene.play(FadeIn(u_rows[1][0]), GrowFromEdge(u_rows[1][1], LEFT), FadeIn(u_rows[1][2]), run_time=0.9)
    loss = boxed(eq(rf"-{fx(M.loss_percent)}\,\%", cfg.FONT["section"], cfg.RED), cfg.RED).move_to([4.6, -2.3, 0])
    play_in(scene, t, 4, FadeIn(loss, scale=1.1), run_time=0.8)

    # --- 4. the deposit takes 71 % of the temperature drop -----------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    stack = WallStack(F, left=-6.2, bottom=-2.6, height=4.8, bulk=1.2)
    bands, names = stack.bands(), layer_names(stack)
    hot_t = eq(rf"{fx(F.hot)}^{{\circ}}\mathrm{{C}}", cfg.FONT["label"], cfg.HOT).next_to(stack.p(0, F.hot), LEFT, buff=0.1)
    cold_t = eq(rf"{fx(F.cold)}^{{\circ}}\mathrm{{C}}", cfg.FONT["label"], cfg.COLD).next_to(stack.p(stack.width, F.cold), RIGHT, buff=0.12)
    scene.play(FadeIn(bands), FadeIn(names), FadeIn(hot_t), run_time=0.8)
    stairs = stack.staircase()
    scene.play(Create(stairs), run_time=2.2)
    scene.play(FadeIn(cold_t), run_time=0.4)
    top, bottom = stack.drop_span("deposit")
    x_left = stack.left + stack.edges()[2] - 0.3          # just left of the deposit, inside the hot-film band
    cliff = DoubleArrow([x_left, top[1], 0], [x_left, bottom[1], 0], buff=0, color=cfg.FOUL, stroke_width=5, tip_length=0.2)
    drop = dict(F.drops())["deposit"]
    cliff_lab = eq(rf"{fx(drop)}\ \mathrm{{K}}", cfg.FONT["label"], cfg.FOUL).next_to(cliff, LEFT, buff=0.12).shift(DOWN * 0.6)
    scene.play(GrowFromCenter(cliff), FadeIn(cliff_lab), run_time=0.7)
    share = boxed(eq(rf"{fx(100 * F.share('deposit'))}\,\%\ \text{{of the drop}}", cfg.FONT["label"], cfg.FOUL), cfg.FOUL)
    share.move_to([4.3, 1.5, 0])
    scene.play(FadeIn(share, scale=1.05), run_time=0.7)
    outweighs = VGroup(txt("1 mm outweighs", cfg.FONT["body"], cfg.WHITE),
                       txt("the metal + both films", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.15).move_to([4.3, -0.6, 0])
    play_in(scene, t, 5, FadeIn(outweighs), run_time=0.7)

    # --- 5. the lesson -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)
    line1 = txt("Heat transfer is not limited by the thickest layer.", cfg.FONT["section"], cfg.MUTED)
    line2 = txt("It is controlled by the greatest thermal resistance.", cfg.FONT["hero"], cfg.RESULT)
    fit_width(line1, 11.8)
    fit_width(line2, 13.2)
    VGroup(line1, line2).arrange(DOWN, buff=0.6).move_to([0, 0.2, 0])
    scene.play(FadeIn(line1, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.2)
    scene.play(FadeIn(line2, shift=UP * 0.1), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(line2, color=cfg.RESULT, scale_factor=1.02)])
