"""Scene 03 — A rule picks the points. One bright point with its address (3, 2)
becomes a whole page of quiet points. The rule card says x = 3; a countdown
gives time to predict. Then every point three steps across lights up blue, the
gaps fill with more and more points, and a vertical line stands there. The card
changes to y = 2 and a horizontal line lights up in green. "Nobody drew a line"
is spelled out by the points themselves: the line dissolves back into its
points and returns. The word locus arrives as the name for all the points that
obey a rule, and the takeaway is boxed: an equation is a rule, its shape is
every point that obeys it.
"""

from manim_scenes.lesson_flow import *

R = pm.RULES
P = Plane([-1.9, -0.6, 0], 1.08, (-5, 5), (-3, 3))
CARD_AT = np.array([6.0, 1.9, 0])


def lattice() -> np.ndarray:
    xs, ys = np.meshgrid(np.arange(-5, 5.01, 0.5), np.arange(-3, 3.01, 0.5))
    return np.column_stack([xs.ravel(), ys.ravel()])


def on_rule(axis: str, value: float, step: float) -> np.ndarray:
    """Points that obey x = value (axis 'x') or y = value, spaced by ``step``."""
    lo, hi = P.y_range if axis == "x" else P.x_range
    s = np.arange(lo, hi + 1e-9, step)
    fixed_ = np.full(len(s), value)
    return np.column_stack([fixed_, s] if axis == "x" else [s, fixed_])


class Scene03RulePicks(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "A rule picks the points")

    # --- 0. one point, then every point --------------------------------------------------------------------------------
    one = P.dot((R.across, R.up), cfg.WHITE, 0.12)
    one_tag = P.tag((R.across, R.up), side=UR, size=cfg.FONT["body"])
    scene.play(FadeIn(P.group), FadeIn(one, scale=1.6), FadeIn(one_tag), run_time=1.0)
    page = lattice()
    page = page[np.argsort(np.hypot(page[:, 0] - R.across, page[:, 1] - R.up))]
    shown, dim = Knob(0.0), Knob(1.0)
    crowd = LiveDraw(lambda: dots(P.many(page[: int(shown() * len(page))]), cfg.WHITE, 0.05, 0.12 + 0.63 * dim()))
    scene.add(crowd)
    play_in(scene, t, 1, shown.to(crowd, 1.0), FadeOut(one_tag), FadeOut(one), run_time=1.8)

    # --- 1. x = 3: predict ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    rule = paint(eq(["x", "=", rd.number_tex(R.across)], cfg.FONT["hero"], cfg.WHITE), {0: cfg.XC})
    card = on_panel(rule, cfg.XC, 0.4, 0.95).move_to(CARD_AT)
    scene.play(FadeIn(card, shift=LEFT * 0.2), run_time=0.8)
    free = txt("y: anything", cfg.FONT["small"], cfg.YC).next_to(card, DOWN, buff=0.3)
    scene.wait(2.0)
    scene.play(FadeIn(free), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) - 3.4)
    countdown(scene, [6.0, -1.7, 0], 3)

    # --- 2. a vertical line ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    step = Knob(0.5)
    lit = ghost(scene, lambda: glowing_dots(P.many(on_rule("x", R.across, 0.5 / 2 ** round(step()))), cfg.XC, 0.075))
    step.value = 0
    scene.play(dim.to(crowd, 0.0), lit.fade_to(1.0), run_time=0.9)
    scene.play(step.to(crowd, 3), run_time=1.2, rate_func=linear)
    vertical = P.line(pm.Line(1, 0, -R.across), cfg.XC, 6)
    scene.play(Create(vertical), run_time=0.8)
    across = VGroup(Arrow(P.p(0, -1.5), P.p(R.across, -1.5), buff=0.05, stroke_color=cfg.XC, stroke_width=6, tip_length=0.22),
                    txt("always 3 across", cfg.FONT["tiny"], cfg.XC))
    across[1].next_to(across[0], DOWN, buff=0.14)
    play_in(scene, t, 3, FadeIn(across), run_time=0.6)

    # --- 3. y = 2: a horizontal line -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(card), FadeOut(free), FadeOut(across), lit.fade_to(0.25),
               vertical.animate.set_stroke(opacity=0.12), run_time=0.5)
    rule2 = paint(eq(["y", "=", rd.number_tex(R.up)], cfg.FONT["hero"], cfg.WHITE), {0: cfg.YC})
    card2 = on_panel(rule2, cfg.YC, 0.4, 0.95).move_to(CARD_AT)
    free2 = txt("x: anything", cfg.FONT["small"], cfg.XC).next_to(card2, DOWN, buff=0.3)
    scene.play(FadeIn(card2, shift=LEFT * 0.2), FadeIn(free2), run_time=0.7)
    step2 = Knob(0.0)
    lit2 = ghost(scene, lambda: glowing_dots(P.many(on_rule("y", R.up, 0.5 / 2 ** round(step2()))), cfg.YC, 0.075))
    scene.play(lit2.fade_to(1.0), run_time=0.7)
    scene.play(step2.to(crowd, 3), run_time=1.0, rate_func=linear)
    horizontal = P.line(pm.Line(0, 1, -R.up), cfg.YC, 6)
    scene.play(Create(horizontal), run_time=0.7)
    up = VGroup(Arrow(P.p(-3, 0), P.p(-3, R.up), buff=0.05, stroke_color=cfg.YC, stroke_width=6, tip_length=0.22),
                txt("always 2 up", cfg.FONT["tiny"], cfg.YC))
    up[1].next_to(up[0], RIGHT, buff=0.18)
    play_in(scene, t, 4, FadeIn(up), run_time=0.5)

    # --- 4. nobody drew a line --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(horizontal), FadeOut(vertical), FadeOut(up), lit.fade_to(1.0), run_time=0.7)
    scene.play(step.to(crowd, 0), step2.to(crowd, 0), run_time=1.6)
    play_in(scene, t, 5, step.to(crowd, 3), step2.to(crowd, 3), run_time=2.2)

    # --- 5. locus, equation ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(card2), FadeOut(free2), run_time=0.4)
    word = result_label("locus", cfg.GOLD, cfg.FONT["title"]).move_to([5.95, 1.9, 0])
    mean = VGroup(txt("all the points", cfg.FONT["tiny"], cfg.WHITE), txt("that obey a rule", cfg.FONT["tiny"], cfg.WHITE)).arrange(DOWN, buff=0.12)
    mean.next_to(word, DOWN, buff=0.3)
    scene.play(FadeIn(word, scale=1.1), FadeIn(mean), run_time=0.8)
    cue(scene, t, beat_time(scene, 5) + 4.6)
    scene.play(dim.to(crowd, 0.3), lit.fade_to(0.35), lit2.fade_to(0.35), FadeOut(word), FadeOut(mean), FadeOut(P.group), run_time=0.6)
    key = VGroup(txt("An equation is a rule.", cfg.FONT["title"], cfg.WHITE),
                 txt("Its shape is every point that obeys it.", cfg.FONT["section"], cfg.GOLD)).arrange(DOWN, buff=0.3)
    final = on_panel(key, cfg.GOLD, 0.45, 0.96).move_to([0, 0, 0])
    scene.play(FadeIn(final, shift=UP * 0.15), run_time=0.9)
    finish(scene, t, fill=lambda left: [step.to(crowd, 0, rate_func=there_and_back), step2.to(crowd, 0, rate_func=there_and_back)])
