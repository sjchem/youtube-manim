"""Scene 14 — How fast does iron disappear?

A 1 cm² iron tile in 3D turns slowly; "how fast does the metal disappear?";
note "part four's counting rule, in reverse".

The givens as chips (illustrative, ``bm.CORROSION``): "i = 1 µA per cm²" and
"t = 1 year".

The chain, one line at a time, with the tile beside it:
"1 year = 31 536 000 s" (``bm.SECONDS_PER_YEAR``) → "Q ≈ 31.5 C per cm²";
"÷ F, ÷ 2 e⁻ per Fe, × 55.845 g/mol" → "≈ 9.13 mg of iron" while a rust-coloured
top layer appears on the tile and lifts off; "÷ 7.87 g/cm³" → boxed "≈ 11.6 µm per year",
a two-line callout above the layer shows the thickness and notes that it is exaggerated.

The confirming line: boxed dh/dt = i M / (z F ρ), with two arrows "plating
(part 4): a coat grows" and "corrosion: metal is lost".

Challenge: "salty coast: 10× the current · how fast now?" with a countdown.
Answer (``bm.COASTAL``): "≈ 116 µm per year" and "≈ 1 mm in under 9 years"
(``years_to_lose(1)``); "if the loss were uniform": a cross-section with an even
thinning line beside a deep narrow pit, "real pits dig far deeper".
"""

from manim_scenes.lesson_flow import *


class Scene14Rate(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "14", "How fast does iron disappear?")
    C, K = bm.CORROSION, bm.COASTAL

    # --- 0. the question, a tile of iron --------------------------------------------------------------------------
    lift = Knob(0.0)
    stage = Stage(at=[-3.6, -0.6, 0], zoom=1.25, yaw=0.6, pitch=0.42, distance=20)
    tile = Block([0, 0, 0], (2.4, 0.5, 2.4), cfg.IRON_METAL, edge="#C9D2DA")
    layer = Block(lambda: [0, 0.31 + 0.9 * lift(), 0], (2.4, 0.12, 2.4), cfg.RUST, edge="#D8875C")
    stage.add_body(tile, layer)
    show(scene, stage, 0.8)
    layer.presence = 0.0          # the iron that will leave: shown only when it lifts off
    scene.play(FadeOut(head), run_time=0.3)
    ask = lines("how fast does the", "metal disappear?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([3.4, 0.9, 0])
    rev = note("part four's counting rule, in reverse").move_to([3.4, -0.6, 0])
    scene.play(FadeIn(ask, shift=LEFT * 0.1), stage.turn(yaw=0.8), run_time=1.4)
    play_in(scene, t, 1, FadeIn(rev), stage.turn(yaw=1.0), run_time=2.6, rate_func=smooth)

    # --- 1. the givens -----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ask), FadeOut(rev), run_time=0.4)
    sq = label_tag(stage, txt("1 cm²", cfg.FONT["small"], cfg.WHITE), np.array([0, 0.4, 0]), UP * 0.05)
    scene.play(stage.fade(sq, 1.0), run_time=0.4)
    givens = VGroup(chip(f"i = {C.i_ua:g} µA per cm²", cfg.CYAN, cfg.FONT["small"]),
                    chip(f"t = {C.years:g} year", cfg.GOLD, cfg.FONT["small"]),
                    note("illustrative current")).arrange(DOWN, buff=0.3).move_to([3.4, 0.4, 0])
    scene.play(FadeIn(givens[0], shift=LEFT * 0.1), run_time=0.5)
    scene.play(FadeIn(givens[1], shift=LEFT * 0.1), FadeIn(givens[2]), run_time=0.5)
    play_in(scene, t, 2, stage.turn(yaw=0.7), run_time=3.0, rate_func=smooth)

    # --- 2. seconds in a year → coulombs per cm² ---------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(givens), run_time=0.4)
    l1 = eq(rf"1\ \text{{year}} = {rd.thousands(bm.SECONDS_PER_YEAR, tex=True)}\ \mathrm{{s}}", 56, cfg.GOLD)
    l1.move_to([3.2, 2.2, 0])
    scene.play(Write(l1), run_time=1.0)
    scene.wait(2.0)
    l2 = eq(rf"Q \approx {rd.fixed(C.charge, 1)}\ \mathrm{{C}}\ \text{{per cm}}^2", 60, cfg.CAPACITY).move_to([3.2, 0.9, 0])
    scene.play(FadeIn(l2, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 3, Indicate(l2, color=cfg.CAPACITY, scale_factor=1.05), run_time=0.8)

    # --- 3. ÷ F, ÷ 2, × M → milligrams of iron -------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(l1), run_time=0.35)
    scene.play(l2.animate.move_to([3.2, 2.4, 0]), run_time=0.5)
    l3 = eq(rf"\div F,\ \div 2,\ \times {rd.fixed(bm.MOLAR_MASS['Fe'], 3)}\ \mathrm{{g/mol}}", 52, cfg.MUTED)
    l3.move_to([3.2, 1.2, 0])
    scene.play(FadeIn(l3, shift=DOWN * 0.1), run_time=0.7)
    scene.wait(1.2)
    mg = eq(rf"\approx {rd.fixed(C.mass_mg, 2)}\ \mathrm{{mg\ of\ iron}}", 60, cfg.RUST).move_to([3.2, 0.0, 0])
    scene.play(stage.fade(sq, 0.0), stage.fade(layer, 1.0), run_time=0.5)
    scene.play(FadeIn(mg, shift=DOWN * 0.1), lift.to(stage, 1.0), run_time=1.3, rate_func=smooth)
    play_in(scene, t, 4, stage.turn(yaw=0.9), run_time=3.0, rate_func=smooth)

    # --- 4. ÷ density → micrometres per year ------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(l2), FadeOut(l3), run_time=0.35)
    scene.play(mg.animate.move_to([3.2, 2.4, 0]), run_time=0.5)
    l4 = eq(rf"\div {rd.fixed(bm.DENSITY['Fe'], 2)}\ \mathrm{{g/cm^3}}", 56, cfg.MUTED).move_to([3.2, 1.2, 0])
    scene.play(FadeIn(l4, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.0)
    um = boxed(eq(rf"\approx {rd.fixed(C.um_per_year, 1)}\ \mu\mathrm{{m}}\ \text{{per year}}", 68, cfg.RESULT))
    um.move_to([3.2, -0.3, 0])
    scene.play(FadeIn(um, scale=1.05), run_time=0.7)
    thickness = VGroup(
        txt(f"≈ {rd.fixed(C.um_per_year, 1)} µm", cfg.FONT["body"], "#FFC099"),
        note("shown thicker for clarity"),
    ).arrange(DOWN, buff=0.09).next_to(layer.mob, UP, buff=0.42)
    play_in(scene, t, 5, FadeIn(thickness), run_time=0.6)

    # --- 5. the one confirming line ------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.5, FadeOut(mg), FadeOut(l4), FadeOut(um), FadeOut(thickness))
    law = boxed(eq(r"\frac{dh}{dt} = \frac{i\,M}{z\,F\,\rho}", 96, cfg.WHITE)).move_to([0, 1.1, 0])
    scene.play(FadeIn(law, scale=1.05), run_time=0.8)
    scene.wait(1.6)
    up = VGroup(Arrow(DOWN * 0.6, UP * 0.6, buff=0, color=cfg.COPPER, stroke_width=7),
                txt("plating (part 4): a coat grows", cfg.FONT["small"], cfg.COPPER)).arrange(RIGHT, buff=0.3)
    down = VGroup(Arrow(UP * 0.6, DOWN * 0.6, buff=0, color=cfg.RUST, stroke_width=7),
                  txt("corrosion: metal is lost", cfg.FONT["small"], cfg.RUST)).arrange(RIGHT, buff=0.3)
    VGroup(up, down).arrange(RIGHT, buff=1.0).move_to([0, -1.6, 0])
    scene.play(FadeIn(up, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    play_in(scene, t, 6, FadeIn(down, shift=DOWN * 0.1), run_time=0.6)

    # --- 6. challenge: the coast -------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    card = VGroup(txt("your turn", cfg.FONT["small"], cfg.GOLD),
                  txt(f"salty coast: {round(K.i_ua / C.i_ua)}× the current", cfg.FONT["body"], cfg.WHITE),
                  txt("how fast now?", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.3).move_to([0, 1.0, 0])
    scene.play(FadeIn(card, shift=DOWN * 0.1), run_time=0.7)
    left = time_left(scene, t, 7)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [0, -1.6, 0], 3)

    # --- 7. 116 µm per year; real pits go deeper ---------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(FadeOut(card), run_time=0.4)
    ans = boxed(eq(rf"\approx {round(K.um_per_year)}\ \mu\mathrm{{m}}\ \text{{per year}}", 76, cfg.RESULT))
    ans.move_to([0, 2.5, 0])
    scene.play(FadeIn(ans, scale=1.05), run_time=0.7)
    mm = txt(f"≈ 1 mm of steel in {rd.fixed(K.years_to_lose(1), 1)} years", cfg.FONT["body"], cfg.WHITE).move_to([0, 1.3, 0])
    scene.play(FadeIn(mm), run_time=0.6)
    scene.wait(1.6)
    steel = Rectangle(width=11.0, height=1.4, stroke_width=0, fill_color=cfg.IRON_METAL, fill_opacity=0.95)
    steel.move_to([0, -1.8, 0])
    even = DashedLine([-5.5, -1.38, 0], [-0.4, -1.38, 0], stroke_color=cfg.RUST, stroke_width=4)
    pit = Polygon([1.6, -1.1, 0], [2.0, -1.1, 0], [1.88, -2.3, 0], [1.8, -2.35, 0], [1.72, -2.3, 0], stroke_width=0,
                  fill_color=cfg.BG, fill_opacity=1)
    uni = txt("if the loss were uniform", cfg.FONT["small"], cfg.RUST).move_to([-3.0, -0.45, 0])
    deep = txt("real pits dig far deeper", cfg.FONT["small"], cfg.RED).move_to([3.4, -0.45, 0])
    scene.play(FadeIn(steel), run_time=0.4)
    scene.play(Create(even), FadeIn(uni), run_time=0.8)
    scene.wait(0.8)
    scene.play(FadeIn(pit, shift=DOWN * 0.2), FadeIn(deep), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(deep, color=cfg.RED, scale_factor=1.05)])
