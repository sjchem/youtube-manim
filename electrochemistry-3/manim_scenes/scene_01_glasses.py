"""Scene 01 — Three glasses of water (the hook).

Three projected 3D glasses with metallic electrode terminals (``glass_stage``) side by side: ultrapure water,
water + table salt, water + sugar, each with the same pair of steel electrodes; a chip "same plates · same small, safe voltage". Under each an
analogue ``LogDial`` labelled "current" (its needle sits on a log scale from
``cm.HOOK``: qualitative, no numbers until scene 09). "Which will conduct?" —
a 3-2-1 countdown. The needles swing: pure water barely moves ("tiny"), salt
leaps ("high"), sugar barely moves ("tiny"). The contents appear inside each
glass: one H₃O⁺/OH⁻ pair in the water, ten Na⁺ (green) + ten Cl⁻ (purple) in
the salt water, ten whole slate sugar molecules; chips "ions" and "whole
molecules". The water and sugar glasses leave; the salt glass is diluted (its
level rises as water pours in) while two bars beside it move in opposite directions: κ (blue,
"conductivity") falls from 12.85 to 1.408 of its scale and Λm (amber, "molar
conductivity") rises from 128.5 to 140.8 (``cm.PARADOX``, unlabelled). The
question "Weaker and stronger at the same time?" Then the plan and the title
card "How Does Electricity Move Through Water?", "Visual Chemistry ·
Electrochemistry · Part 3", Data Alchemist.
"""

from manim_scenes.lesson_flow import *


class Scene01Glasses(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    H, P = cm.HOOK, cm.PARADOX
    xs = (-4.75, 0.0, 4.75)
    caption_y = -1.18
    kinds = ("water", "salt", "sugar")
    names = ("ultrapure water", "+ table salt", "+ sugar")
    colors = (cfg.GLASS, cfg.WHITE, cfg.NEUTRAL)

    # --- 0. three glasses, same plates, same small voltage ---------------------------------------------------------------
    stages, spaces, tags = [], [], []
    for x, kind, name, color in zip(xs, kinds, names, colors):
        st, ns = glass_stage(kind, at=[x, .79, 0], zoom=1.12, seed=3 + len(stages))
        ns.knob.value = 0.0
        tag = ns.label(txt(name, cfg.FONT["small"], color), ns.top, UP * .88)
        stages.append(st)
        spaces.append(ns)
        tags.append(tag)
    for st, ns, tag in zip(stages, spaces, tags):
        show(scene, st, 0.8, st.fade(tag, 1.0))
    same = chip("same plates · same small, safe voltage", cfg.FIELD).move_to([0, 3.62, 0])
    play_in(scene, t, 1, FadeIn(same, shift=DOWN * 0.1), run_time=0.8)

    # --- 1. predict -------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    fracs = [ValueTracker(0.0) for _ in xs]
    dials = [LogDial(f.get_value, at=[x, -2.68, 0], radius=.78) for f, x in zip(fracs, xs)]
    scene.play(*[FadeIn(d) for d in dials], run_time=0.8)
    ask = txt("which will conduct?", cfg.FONT["body"], cfg.GOLD).move_to([-0.6, caption_y, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    countdown(scene, [2.45, caption_y, 0], 3)

    # --- 2. the needles: tiny, high, tiny --------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), run_time=0.3)
    words = ("tiny", "high", "tiny")
    reads = []
    for f, value, dial, w in zip(fracs, (H.water, H.salt, H.sugar), dials, words):
        scene.play(f.animate.set_value(H.dial(value)), run_time=0.9 if w == "tiny" else 1.2,
                   rate_func=rush_from if w == "high" else smooth)
        r = txt(w, cfg.FONT["small"], cfg.CONDUCT if w == "high" else cfg.MUTED).next_to(dial, DOWN, buff=.12)
        scene.play(FadeIn(r), run_time=0.4)
        reads.append(r)
    play_in(scene, t, 3, Indicate(reads[1], color=cfg.CONDUCT), run_time=0.8)

    # --- 3. inside: ions vs whole molecules --------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(*[ns.knob.to(st, 1.0) for st, ns in zip(stages, spaces)], run_time=1.4)
    ions = chip("ions: + and −", cfg.CATION).move_to([0, caption_y, 0])
    whole = chip("whole molecules", cfg.NEUTRAL).move_to([xs[2], caption_y, 0])
    rare = chip("a rare few", cfg.MUTED).move_to([xs[0], caption_y, 0])
    scene.play(LaggedStart(FadeIn(rare), FadeIn(ions), FadeIn(whole), lag_ratio=0.4), run_time=1.4)
    play_in(scene, t, 4, *stages[1].turn(yaw=0.5), run_time=2.0)

    # --- 4. dilute the salt water: κ falls, Λm rises --------------------------------------------------------------------
    beat(scene, t, 4)
    gone = [stages[0], stages[2]]
    scene.play(*[FadeOut(m) for m in (same, rare, ions, whole, *reads, *dials)], run_time=0.5)
    for f in fracs:
        f.clear_updaters()
    for st in gone:
        hide(scene, st, 0.5)
    salt, sns = stages[1], spaces[1]
    scene.play(salt.glide([-4.0, 0.4, 0]), salt.zoom_to(1.9), salt.fade(tags[1], 0.0), *salt.turn(yaw=.32), run_time=1.0)
    level0 = sns.glass.level
    dilute = ValueTracker(0.0)
    kappa = lambda: P.a.kappa + (P.b.kappa - P.a.kappa) * dilute.get_value()          # noqa: E731
    molar = lambda: P.a.molar + (P.b.molar - P.a.molar) * dilute.get_value()          # noqa: E731
    k_bar = level_bar(kappa, P.a.kappa * 1.08, at=[1.0, 0.8, 0], height=3.0, color=cfg.CONDUCT, symbol=r"\kappa")
    m_bar = level_bar(molar, 150.0, at=[5.0, 0.8, 0], height=3.0, color=cfg.MOLAR, symbol=r"\Lambda_m")
    k_name = txt("conductivity", cfg.FONT["small"], cfg.CONDUCT).next_to(k_bar.frame, UP, buff=0.25)
    m_name = txt("molar conductivity", cfg.FONT["small"], cfg.MOLAR).next_to(m_bar.frame, UP, buff=0.25)
    add = txt("+ pure water", cfg.FONT["small"], cfg.GLASS).move_to([-4.52, 3.35, 0])
    scene.play(FadeIn(k_bar), FadeIn(m_bar), FadeIn(k_name), FadeIn(m_name), FadeIn(add), run_time=0.8)
    def water_stream():
        surface = sns.glass.origin + UP * sns.glass.level + OUT * .16
        end = salt.screen_point(surface)
        start = end + RIGHT * 1.35 + UP * 1.48
        shape = CubicBezier(start, start + LEFT * .9, end + UP * .65, end)
        strength = math.sin(PI * dilute.get_value()) ** .6
        outer = shape.copy().set_stroke(cfg.WATER_O, width=12, opacity=.28 * strength)
        inner = shape.set_stroke(cfg.GLASS, width=4, opacity=.85 * strength)
        return VGroup(outer, inner)

    stream = always_redraw(water_stream)
    scene.add(stream)
    scene.play(dilute.animate.set_value(1.0), sns.glass.set_attr("level", min(sns.glass.height - .11, level0 * 1.18)),
               sns.glass.set_attr("liquid_alpha", 0.55), run_time=3.2, rate_func=smooth)
    stream.clear_updaters()
    scene.remove(stream)
    down = eq(r"\downarrow", cfg.FONT["title"], cfg.CONDUCT).next_to(k_bar.frame, RIGHT, buff=0.25)
    up = eq(r"\uparrow", cfg.FONT["title"], cfg.MOLAR).next_to(m_bar.frame, RIGHT, buff=0.25)
    play_in(scene, t, 5, FadeIn(down, shift=DOWN * 0.2), FadeIn(up, shift=UP * 0.2), run_time=0.7)

    # --- 5. the question ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    q = lines("Weaker and stronger", "at the same time?", color=cfg.GOLD, size=cfg.FONT["section"]).move_to([3.0, -2.75, 0])
    scene.play(FadeIn(q, shift=UP * 0.1), run_time=0.9)
    play_in(scene, t, 6, *salt.turn(yaw=0.9), run_time=3.0)

    # --- 6. the plan, then the title --------------------------------------------------------------------------------------
    beat(scene, t, 6)
    k_bar.fill.clear_updaters()
    m_bar.fill.clear_updaters()
    hide(scene, salt, 0.6, FadeOut(VGroup(k_bar, m_bar, k_name, m_name, add, down, up, q)))
    plan = VGroup(chip("what carries the charge", cfg.CATION, cfg.FONT["body"]),
                  chip("how easily it moves", cfg.MOBILITY, cfg.FONT["body"]),
                  chip("what dilution really does", cfg.MOLAR, cfg.FONT["body"])).arrange(DOWN, buff=0.35)
    plan.move_to([0, 0.2, 0])
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in plan], lag_ratio=0.4), run_time=1.6)
    scene.wait(2.2)
    scene.play(FadeOut(plan), run_time=0.5)
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.6, 0])
    fit_width(card, 14.0)
    series = txt(f"{cfg.SERIES_LABEL} · {cfg.PROJECT_PART}", cfg.FONT["body"], cfg.WHITE).move_to([0, -1.5, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -2.35, 0])
    spark = VGroup(*[ion_badge(1 if k % 2 == 0 else -1, 0.11).move_to([x, -0.95, 0])
                     for k, x in enumerate(np.linspace(-3.2, 3.2, 9))])
    scene.play(FadeIn(card, scale=1.04), run_time=1.0)
    scene.play(FadeIn(series, shift=UP * 0.1), FadeIn(brand), LaggedStart(*[FadeIn(s) for s in spark], lag_ratio=0.12),
               run_time=0.9)
    finish(scene, t, fill=lambda left: [card.animate(rate_func=there_and_back).scale(1.02)])
