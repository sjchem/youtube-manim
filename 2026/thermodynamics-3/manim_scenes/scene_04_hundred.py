"""Scene 04 — A hundred molecules. One numerical experiment, one case at a
time, on one axis: "share of molecules on the left" from 0 % to 100 %, gold
bars scaled to the tallest (``share_bars``). Four molecules: five wide bars;
the lopsided ends glow ("all left: 1 in 16"). Twenty: the bars crowd toward
50 %. A hundred: a narrow spike; "2¹⁰⁰ ≈ 1.27 × 10³⁰ arrangements". The
all-left end is invisible: "1 in 10³⁰" (the model's 7.9 × 10⁻³¹), then "one
look a second since the Big Bang ≈ 4 × 10¹⁷ looks" → "still almost certainly
never". Last, a mole: "≈ 6 × 10²³ molecules", and the spike collapses into a
narrow band at 50 %: "close to an even split · practically certain".
"""

from manim_scenes.lesson_flow import *

AT = [0.0, -2.35, 0]
W, H = 10.4, 3.6


class Scene04Hundred(Scene):
    def construct(self) -> None:
        play_scene(self)


def caption_for(n: int) -> VGroup:
    return VGroup(txt(f"{n}", cfg.FONT["title"], cfg.COUNT), txt("molecules", cfg.FONT["body"], cfg.WHITE)) \
        .arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to([-4.6, 2.75, 0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04")

    # --- 0. four molecules: wide bars -------------------------------------------------------------------------------------
    axis_name = txt("share of molecules on the left", cfg.FONT["small"], cfg.MUTED).move_to([0, -3.35, 0])
    bars4 = share_bars(pm.FOUR, at=AT, width=W, height=H)
    label = caption_for(pm.FOUR.n)
    scene.play(FadeIn(bars4.base), FadeIn(bars4.ticks), FadeIn(axis_name), FadeIn(label), run_time=0.8)
    scene.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars4.bars], lag_ratio=0.15), run_time=1.6)
    ends = VGroup(bars4.bars[0], bars4.bars[-1])
    one_in = txt(f"all left: 1 in {pm.FOUR.total}", cfg.FONT["body"], cfg.WHITE).move_to([3.6, 2.75, 0])
    scene.play(*[b.animate.set_fill(cfg.RED) for b in ends], FadeIn(one_in), run_time=0.8)
    play_in(scene, t, 1, Wait(), run_time=0.2)

    # --- 1. twenty: the bars crowd the middle ------------------------------------------------------------------------------
    beat(scene, t, 1)
    bars20 = share_bars(pm.TWENTY, at=AT, width=W, height=H)
    new = caption_for(pm.TWENTY.n)
    scene.play(FadeOut(bars4.bars), FadeOut(one_in), fade_through(label, new), run_time=0.7)
    label = new
    scene.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars20.bars], lag_ratio=0.04), run_time=1.6)
    crowd = txt("crowding toward 50 %", cfg.FONT["body"], cfg.GOLD).move_to([3.6, 2.75, 0])
    play_in(scene, t, 2, FadeIn(crowd, shift=DOWN * 0.1), run_time=0.6)

    # --- 2. a hundred: a narrow spike ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    bars100 = share_bars(pm.HUNDRED, at=AT, width=W, height=H)
    scene.play(FadeOut(bars20.bars), FadeOut(crowd), FadeOut(label), run_time=0.6)
    label = caption_for(pm.HUNDRED.n)
    scene.play(FadeIn(label), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars100.bars], lag_ratio=0.01), run_time=1.8)
    m, e = rd.mantissa(pm.HUNDRED.total)
    many = eq([r"2^{100}", r"\approx", rd.power_tex(m, e)], cfg.FONT["section"], cfg.WHITE).move_to([3.4, 2.75, 0])
    paint(many, {2: cfg.COUNT})
    scene.play(FadeIn(many, shift=DOWN * 0.1), run_time=0.8)
    zeros = txt("arrangements: a 1 and thirty zeros", cfg.FONT["small"], cfg.MUTED).next_to(many, DOWN, buff=0.3)
    play_in(scene, t, 3, FadeIn(zeros), run_time=0.6)

    # --- 3. all on the left: one chance in 10^30 ------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(many), FadeOut(zeros), run_time=0.4)
    pointer = flow_arrow([-5.2, 0.2, 0], [-5.2, -2.0, 0], cfg.RED)
    tiny = txt("all left: invisible", cfg.FONT["body"], cfg.RED).move_to([-4.6, 1.0, 0])
    scene.add(pointer)
    scene.play(pointer.arrow.grow_in(), FadeIn(tiny), FadeOut(label), run_time=0.8)
    p_m, p_e = rd.mantissa(pm.HUNDRED.p_all_left)
    chance = eq([r"P=\frac{1}{2^{100}}", r"\approx", rd.power_tex(p_m, p_e, 1)], cfg.FONT["section"], cfg.WHITE)
    chance.move_to([3.4, 2.4, 0])
    scene.play(FadeIn(chance, shift=DOWN * 0.1), run_time=0.8)
    scene.wait(2.4)
    looks_m, looks_e = rd.mantissa(pm.UNIVERSE_AGE_S)
    looks = VGroup(txt("one look a second", cfg.FONT["body"], cfg.WHITE),
                   txt("since the Big Bang", cfg.FONT["body"], cfg.WHITE),
                   eq(rf"\approx {rd.power_tex(round(looks_m), looks_e, 0)}\ \text{{looks}}", cfg.FONT["body"], cfg.COUNT))
    looks.arrange(DOWN, buff=0.2).move_to([4.3, 1.9, 0])
    scene.play(FadeOut(chance), run_time=0.35)
    scene.play(FadeIn(looks, shift=DOWN * 0.1), run_time=0.8)
    scene.wait(1.6)
    never = lines("still almost", "certainly never", color=cfg.GOLD, size=cfg.FONT["body"], buff=0.14)
    never.next_to(looks, DOWN, buff=0.42)
    play_in(scene, t, 4, FadeIn(never, shift=UP * 0.1), run_time=0.7)

    # --- 4. a mole: a single line ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(looks), FadeOut(never), FadeOut(pointer), FadeOut(tiny), run_time=0.5)
    na_m, na_e = rd.mantissa(pm.N_A)
    mole = VGroup(txt("one mole", cfg.FONT["body"], cfg.WHITE),
                  eq(rf"\approx {rd.power_tex(na_m, na_e, 3)}", cfg.FONT["section"], cfg.COUNT),
                  txt("molecules", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([-4.3, 1.7, 0])
    scene.play(FadeIn(mole, shift=DOWN * 0.1), run_time=0.8)
    centre_x, base_y = bars100.base.get_center()[0], bars100.base.get_center()[1]
    needle = Line([centre_x, base_y, 0], [centre_x, base_y + H, 0], stroke_color=cfg.COUNT, stroke_width=6)
    glow = needle.copy().set_stroke(cfg.COUNT, width=22, opacity=0.2)
    scene.play(bars100.bars.animate.stretch(0.02, 0, about_point=[centre_x, base_y, 0]), run_time=2.2)
    scene.play(FadeIn(glow), FadeIn(needle), FadeOut(bars100.bars), run_time=0.6)
    certain = lines("close to an even split", "practically certain", size=cfg.FONT["body"]).move_to([4.1, 1.65, 0])
    certain[1].set_color(cfg.GOLD)
    fit_width(certain, 5.2)
    scene.play(FadeIn(certain, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [Indicate(needle, color=cfg.WHITE, scale_factor=1.0)])
