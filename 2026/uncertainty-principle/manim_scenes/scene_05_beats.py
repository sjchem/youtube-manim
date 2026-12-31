"""Scene 05 — Two waves make beats. Two waves in their own lanes, indigo
(k0 − Δk/2) and amber (k0 + Δk/2) (``BEATS``: k0 = 6, Δk = 1, scaled units).
They slide down onto one lane and add: the white sum appears below. Green
glows mark spots where peak meets peak (constructive) and dim rings where peak
meets trough (destructive), each named as it is marked. A teal dashed
envelope wraps the sum; one lump is bracketed (2π/Δk). The guitar: two
strings, a speaker, the 6-per-second beat sound, then "tuned closer" and the
2-per-second beat. The prediction: "closer wavelengths: longer or shorter
lumps?" with a 3-2-1 countdown, then the gap knob slides from Δk = 1 to ½ —
the live sum and envelope stretch and the lump bracket doubles ("× 2"). The
close: two waves only make a row of lumps, repeating forever (the envelope
lumps marked 1, 2, 3 …), but we want one.
"""

from manim_scenes.lesson_flow import *

B = pm.BEATS
HALF = 7.0
TOP = [Graph([0, y, 0], x_unit=1.0, y_unit=0.45, x_range=(-HALF, HALF), y_range=(-1.1, 1.1), x_label="", y_axis=False,
             arrows=False) for y in (2.65, 1.6)]
SUM = Graph([0, -1.55, 0], x_unit=1.0, y_unit=0.7, x_range=(-HALF, HALF), y_range=(-2.2, 2.2), x_label="", y_axis=False,
            arrows=False)


class Scene05Beats(Scene):
    def construct(self) -> None:
        play_scene(self)


def string_icon(at) -> VGroup:
    peg = VGroup(*[Dot([0, y, 0], radius=0.08, color=cfg.STEEL) for y in (0.2, -0.2)])
    strings = VGroup(*[Line([0, y, 0], [3.2, y, 0], stroke_color=c, stroke_width=4) for y, c in
                       ((0.2, cfg.INDIGO), (-0.2, cfg.AMBER))])
    bridge = Line([3.2, 0.4, 0], [3.2, -0.4, 0], stroke_color=cfg.STEEL, stroke_width=6)
    return VGroup(strings, peg, bridge).move_to(at)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "Two waves make beats")

    # --- 0. two waves, slightly different wavelengths ------------------------------------------------------------------------
    gap = Knob(B.gaps[0])
    w1 = TOP[0].curve(lambda x: B.waves(gap(), x)[0], cfg.INDIGO, 4, samples=700)
    w2 = TOP[1].curve(lambda x: B.waves(gap(), x)[1], cfg.AMBER, 4, samples=700)
    scene.play(Create(w1), run_time=1.2)
    scene.play(Create(w2), run_time=1.2)
    lbl = txt("slightly different wavelengths", cfg.FONT["small"], cfg.MUTED).move_to([0, 0.62, 0])
    play_in(scene, t, 1, FadeIn(lbl), run_time=0.5)

    # --- 1. constructive and destructive -----------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(lbl), run_time=0.3)
    total = SUM.curve(lambda x: B.total(gap(), x), cfg.SUM, 5, samples=900)
    scene.play(TransformFromCopy(VGroup(w1, w2), total), run_time=1.6)
    lump = B.lump(B.gaps[0])
    con = VGroup(*[Circle(radius=0.42, stroke_color=cfg.GREEN, stroke_width=5).move_to(SUM.p(x, 0))
                   for x in (-lump, 0.0, lump)])
    des = VGroup(*[Circle(radius=0.42, stroke_color=cfg.MUTED, stroke_width=4, stroke_opacity=0.8).move_to(SUM.p(x, 0))
                   for x in (-lump / 2, lump / 2)])
    con_name = txt("constructive: peak meets peak", cfg.FONT["small"], cfg.GREEN).move_to([-3.4, -3.3, 0])
    des_name = txt("destructive: peak meets trough", cfg.FONT["small"], cfg.MUTED).move_to([3.5, -3.3, 0])
    scene.play(LaggedStart(*[Create(c) for c in con], lag_ratio=0.2), FadeIn(con_name), run_time=1.1)
    scene.wait(0.9)
    play_in(scene, t, 2, LaggedStart(*[Create(c) for c in des], lag_ratio=0.2), FadeIn(des_name), run_time=1.1)

    # --- 2. the envelope --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(con), FadeOut(des), FadeOut(con_name), FadeOut(des_name), run_time=0.4)

    def envelope() -> VGroup:
        g = gap()
        up = DashedVMobject(SUM.path(lambda x: B.envelope(g, x), samples=500).set_stroke(cfg.X_COLOR, 3.5, 0.95),
                            num_dashes=90)
        down = DashedVMobject(SUM.path(lambda x: -B.envelope(g, x), samples=500).set_stroke(cfg.X_COLOR, 3.5, 0.95),
                              num_dashes=90)
        return VGroup(up, down)

    env = envelope()
    scene.play(Create(env), run_time=1.4)
    env_name = txt("the envelope", cfg.FONT["body"], cfg.X_COLOR).move_to([0, 0.62, 0])
    play_in(scene, t, 3, FadeIn(env_name, shift=DOWN * 0.1), run_time=0.6)

    # --- 3. you can hear it: guitar beats -----------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(env_name), FadeOut(VGroup(w1, w2)), run_time=0.4)
    guitar = string_icon([-3.4, 2.0, 0]).scale(1.35)
    spk = speaker(cfg.WHITE, 0.6).move_to([0.6, 2.0, 0])
    scene.play(FadeIn(guitar), FadeIn(spk), run_time=0.6)
    # The lumps travel past while the beats play (two whole lumps, so the picture realigns).
    slide = ValueTracker(0.0)
    scene.remove(total, env)
    moving_env = LiveDraw(lambda: VGroup(*[DashedVMobject(SUM.path(lambda x, sg=sg: sg * B.envelope(gap(), x - slide.get_value()),
                                                                   samples=500).set_stroke(cfg.X_COLOR, 3.5, 0.95),
                                                          num_dashes=90) for sg in (1, -1)]))
    moving = LiveDraw(lambda: SUM.curve(lambda x: B.total(gap(), x - slide.get_value()), cfg.SUM, 5, samples=900))
    scene.add(moving, moving_env)
    wah = txt("wah · wah · wah", cfg.FONT["body"], cfg.WHITE).move_to([4.3, 2.0, 0])
    play_tone(scene, "beats_wide")
    scene.play(slide.animate(rate_func=linear).set_value(lump), FadeIn(wah, rate_func=early(0.2)), pulse(spk),
               run_time=3.2)
    tuned = txt("tuned closer: slower beats", cfg.FONT["body"], cfg.GREEN).move_to([4.0, 2.0, 0])
    play_tone(scene, "beats_tuned")
    scene.play(FadeOut(wah), slide.animate(rate_func=linear).set_value(lump * 1.12), run_time=0.4)
    scene.play(FadeIn(tuned, rate_func=early(0.2)), pulse(spk), slide.animate(rate_func=linear).set_value(2 * lump),
               run_time=3.0)
    stop(moving, moving_env)
    scene.remove(moving, moving_env)
    total, env = SUM.curve(lambda x: B.total(gap(), x), cfg.SUM, 5, samples=900), envelope()
    scene.add(total, env)
    play_in(scene, t, 4, FadeOut(VGroup(guitar, spk, tuned)), run_time=0.4)

    # --- 4. predict: closer wavelengths → longer or shorter lumps? -----------------------------------------------------------
    beat(scene, t, 4)
    w1 = TOP[0].curve(lambda x: B.waves(gap(), x)[0], cfg.INDIGO, 4, samples=700)
    w2 = TOP[1].curve(lambda x: B.waves(gap(), x)[1], cfg.AMBER, 4, samples=700)
    scene.play(FadeIn(w1), FadeIn(w2), run_time=0.5)
    span = bracket(SUM.p(-lump / 2, 2.3), SUM.p(lump / 2, 2.3), cfg.X_COLOR, label=None)
    scene.play(FadeIn(span), run_time=0.4)
    ask = txt("closer wavelengths: longer or shorter lumps?", cfg.FONT["body"], cfg.WHITE).move_to([0, 0.62, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    countdown(scene, [6.3, -3.2, 0], 3)
    play_in(scene, t, 5, FadeOut(ask), run_time=0.3)

    # --- 5. longer: half the gap, twice the lump ----------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.remove(w1, w2, total, env, span)
    lw1 = LiveDraw(lambda: TOP[0].curve(lambda x: B.waves(gap(), x)[0], cfg.INDIGO, 4, samples=700))
    lw2 = LiveDraw(lambda: TOP[1].curve(lambda x: B.waves(gap(), x)[1], cfg.AMBER, 4, samples=700))
    ltot = LiveDraw(lambda: SUM.curve(lambda x: B.total(gap(), x), cfg.SUM, 5, samples=900))
    lenv = LiveDraw(envelope)
    lspan = LiveDraw(lambda: bracket(SUM.p(-B.lump(gap()) / 2, 2.3), SUM.p(B.lump(gap()) / 2, 2.3), cfg.X_COLOR,
                                     label=None))
    scene.add(lw1, lw2, ltot, lenv, lspan)
    scene.play(gap.to(ltot, B.gaps[1]), run_time=3.0)
    twice = eq(r"\text{lump}\times 2", cfg.FONT["section"], cfg.X_COLOR).move_to([0, 0.62, 0])
    scene.play(FadeIn(twice, scale=1.1), run_time=0.6)
    play_in(scene, t, 6, Indicate(twice, color=cfg.X_COLOR, scale_factor=1.06), run_time=0.8)

    # --- 6. a row of lumps, forever — we want one ----------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(twice), lspan.fade_to(0.0), run_time=0.3)
    scene.play(gap.to(ltot, B.gaps[0]), run_time=1.4)
    stop(lw1, lw2, ltot, lenv, lspan)
    row = txt("a row of lumps, forever", cfg.FONT["body"], cfg.WHITE).move_to([-3.0, 0.62, 0])
    want = txt("we want just one", cfg.FONT["body"], cfg.GOLD).move_to([3.4, 0.62, 0])
    scene.play(FadeIn(row), run_time=0.5)
    scene.play(FadeIn(want), run_time=0.5)
    finish(scene, t, fill=lambda left: [Indicate(want, color=cfg.GOLD, scale_factor=1.0)])
