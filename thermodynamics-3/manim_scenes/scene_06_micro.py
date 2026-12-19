"""Scene 06 — Macrostates and microstates. "entropy = disorder?": a tidy grid
of dots shuffles into a mess, a question mark, then "two precise words".
Macrostate: chips for what we measure in bulk (p, V, T), then the box with
four grey, unnamed molecules, three left and one right: "macrostate 3 | 1".
Microstates: four small boxes fan out of it, each with the coloured named
molecules and a different one alone on the right — "microstates: Ω = 4"
(``pm.FOUR.ways(3)``). Boltzmann's equation arrives as their name, boxed:
S = k_B ln Ω (S purple, Ω gold), with a note: carved on his grave in Vienna.
The three symbols are named one at a time: entropy; the Boltzmann constant
1.38 × 10⁻²³ J K⁻¹ (``pm.K_B``); the number of microstates. Last, three
purple bars S/k_B = ln Ω for 4|0, 3|1 and 2|2 (ln 1 = 0, ln 4, ln 6): the
tallest is the macrostate we almost always find.
"""

from manim_scenes.lesson_flow import *

F4 = pm.FOUR


class Scene06Micro(Scene):
    def construct(self) -> None:
        play_scene(self)


def grey_box(left: int, at, width: float = 4.2, height: float = 2.2) -> SplitBox:
    arrangement = tuple(1 if i < left else 0 for i in range(F4.n))
    box = SplitBox(arrangement, width=width, height=height, radius=0.24, labels=False, at=at)
    for ball in box.balls:
        ball.set_color(cfg.GRAY)
    return box


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "Macrostates and microstates")

    # --- 0. disorder? ----------------------------------------------------------------------------------------------------
    rng = np.random.default_rng(cfg.SEED + 6)
    tidy = VGroup(*[bead([x, y, 0], cfg.GAS, 0.14) for y in np.linspace(-0.9, 0.9, 4) for x in np.linspace(-1.2, 1.2, 5)])
    tidy.move_to([-3.2, -0.3, 0])
    scene.play(FadeIn(tidy, lag_ratio=0.03), run_time=0.8)
    mess = [d.get_center() + [rng.uniform(-1.4, 1.4), rng.uniform(-1.0, 1.0), 0] for d in tidy]
    scene.play(*[d.animate.move_to(p) for d, p in zip(tidy, mess)], run_time=1.4)
    disorder = txt("entropy = disorder?", cfg.FONT["section"], cfg.WHITE).move_to([3.4, 0.6, 0])
    scene.play(FadeIn(disorder, shift=DOWN * 0.1), run_time=0.6)
    precise = txt("two precise words", cfg.FONT["body"], cfg.GOLD).move_to([3.4, -0.6, 0])
    play_in(scene, t, 1, FadeIn(precise, shift=UP * 0.1), run_time=0.6)

    # --- 1. macrostate ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    macro_word = result_label("macrostate", cfg.WHITE, cfg.FONT["section"]).move_to([-3.6, 2.6, 0])
    bulk = VGroup(*[eq_chip(s, cfg.WHITE, cfg.FONT["body"]) for s in ("p", "V", "T")]).arrange(RIGHT, buff=0.35)
    bulk.next_to(macro_word, DOWN, buff=0.4)
    scene.play(FadeIn(macro_word), LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in bulk], lag_ratio=0.3), run_time=1.2)
    scene.wait(2.0)
    macro = grey_box(3, [-3.6, -1.0, 0])
    split = txt("3 | 1", cfg.FONT["section"], cfg.WHITE).next_to(macro, DOWN, buff=0.3)
    play_in(scene, t, 2, FadeOut(bulk), FadeIn(macro), FadeIn(split), run_time=0.9)

    # --- 2. microstates: four ways ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    micro_word = result_label("microstates", cfg.COUNT, cfg.FONT["section"]).move_to([3.6, 2.6, 0])
    ways = [a for a in F4.arrangements if sum(a) == pm.MACRO_LEFT]
    smalls = VGroup(*[SplitBox(a, width=2.6, height=1.15, radius=0.15, labels=False) for a in ways])
    smalls.arrange_in_grid(2, 2, buff=(0.35, 0.35)).move_to([3.6, -0.3, 0])
    scene.play(FadeIn(micro_word), run_time=0.5)
    scene.play(LaggedStart(*[TransformFromCopy(macro, b) for b in smalls], lag_ratio=0.35), run_time=2.8)
    omega = eq([r"\Omega", "=", str(len(ways))], cfg.FONT["section"], cfg.COUNT).next_to(smalls, DOWN, buff=0.35)
    play_in(scene, t, 3, FadeIn(omega, shift=UP * 0.1), run_time=0.7)

    # --- 3. Boltzmann's equation ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    law = eq(["S", "=", r"k_B", r"\ln", r"\Omega"], cfg.FONT["hero"], cfg.WHITE)
    paint(law, {0: cfg.ENTROPY, 4: cfg.COUNT})
    law_box = boxed(law, cfg.ENTROPY).move_to([0, 0.9, 0])
    who = txt("Ludwig Boltzmann, 1877", cfg.FONT["body"], cfg.GOLD).move_to([0, 2.95, 0])
    scene.play(FadeIn(who, shift=DOWN * 0.1), run_time=0.6)
    scene.play(Write(law), Create(law_box.frame), run_time=1.6)
    grave = note("carved on his grave in Vienna", cfg.MUTED, cfg.FONT["small"]).move_to([0, -0.7, 0])
    play_in(scene, t, 4, FadeIn(grave), run_time=0.6)

    # --- 4. name the symbols one at a time ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(grave), FadeOut(who), run_time=0.4)
    names = [
        (0, txt("entropy", cfg.FONT["body"], cfg.ENTROPY)),
        (2, VGroup(txt("Boltzmann constant", cfg.FONT["body"], cfg.WHITE),
                   eq(rf"{rd.power_tex(*rd.mantissa(pm.K_B), 2)}\ \mathrm{{J\,K^{{-1}}}}".replace(r"1.38\times", r"1.38\times"),
                      cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2)),
        (4, txt("number of microstates", cfg.FONT["body"], cfg.COUNT)),
    ]
    shown = None
    for index, label in names:
        part = law[index]
        label.next_to(law_box, DOWN, buff=0.7).set_x(float(np.clip(part.get_center()[0], -4.2, 4.2)))
        pointer = Arrow(label.get_top() + UP * 0.05, part.get_bottom() + DOWN * 0.3, buff=0.05, color=cfg.MUTED,
                        stroke_width=4, max_tip_length_to_length_ratio=0.25)
        new = VGroup(pointer, label)
        if shown is not None:
            scene.play(FadeOut(shown), run_time=0.3)
        scene.play(FadeIn(new, shift=UP * 0.1), Indicate(part, color=cfg.GOLD, scale_factor=1.12), run_time=0.9)
        scene.wait(2.4 if index != 2 else 4.4)
        shown = new
    play_in(scene, t, 5, FadeOut(shown), run_time=0.4)

    # --- 5. bigger Ω, bigger entropy ----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(VGroup(law, law_box.frame).animate.scale(0.6).move_to([-4.3, 2.3, 0]), run_time=0.8)
    base_y, unit = -2.3, 1.75
    bars, tags = VGroup(), VGroup()
    for x, left in zip((-0.6, 2.2, 5.0), (4, 3, 2)):
        w = F4.ways(left)
        h = max(np.log(w) * unit, 0.04)
        bar = Rectangle(width=1.4, height=h, stroke_width=2, stroke_color=mu.shade(cfg.ENTROPY, 0.6),
                        fill_color=cfg.ENTROPY, fill_opacity=0.9).move_to([x, base_y + h / 2, 0])
        bars.add(bar)
        tags.add(VGroup(txt(f"{left} | {F4.n - left}", cfg.FONT["small"], cfg.WHITE),
                        eq(rf"\Omega={w}", cfg.FONT["body"], cfg.COUNT)).arrange(DOWN, buff=0.12)
                 .next_to([x, base_y, 0], DOWN, buff=0.15))
    axis = Line([-1.6, base_y, 0], [6.0, base_y, 0], stroke_color=cfg.MUTED, stroke_width=3)
    s_name = eq(r"S/k_B=\ln\Omega", cfg.FONT["body"], cfg.ENTROPY).move_to([-4.3, -0.4, 0])
    scene.play(Create(axis), FadeIn(tags), FadeIn(s_name), run_time=0.6)
    scene.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.3), run_time=1.6)
    found = result_label("almost always found", cfg.GOLD, cfg.FONT["body"]).next_to(bars[2], UP, buff=0.3)
    found.set_x(4.4)
    scene.play(FadeIn(found, shift=DOWN * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(bars[2], color=cfg.LILAC, scale_factor=1.0)])
