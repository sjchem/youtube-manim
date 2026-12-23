"""Scene 11 — How much copper? (the worked example)

The projected 3D plating bath from scene 01 (``plating_bath``) with its key,
an ammeter at 2.00 A and a clock that sweeps 20 minutes (``em.PLATING``);
chip "2.00 A for 20 min: how many grams?".

Then one step per screen, and a running trail across the top that keeps
every result: 1200 s → 2400 C → 0.0249 mol e⁻ → 0.0124 mol Cu → 0.790 g.
Each step's line sits large in the centre with its hint beneath:

* t = 20 × 60 = 1200 s — "minutes into seconds";
* Q = I t = 2.00 A × 1200 s = 2400 C — "charge = current × time";
* n(e⁻) = Q / F = 2400 ÷ 96 485 ≈ 0.0249 mol — "÷ F";
* n(Cu) = n(e⁻) / 2 ≈ 0.0124 mol — "÷ z: two electrons per atom";
* m = n × M ≈ 0.0124 × 63.55 ≈ 0.790 g, boxed — note "carry unrounded
  values: 0.012437 × 63.55".

Units check, two lines with struck-out units: C ÷ (C/mol) → mol and
mol × g/mol → g.

Last: the bath again, the key coated, and a digital balance whose reading
climbs to 0.790 g — "predicted without a balance; the balance agrees (ideal
efficiency)".
"""

from manim_scenes.lesson_flow import *


class Scene11Answer(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "How much copper?")
    P = em.PLATING

    # --- 0. the challenge, in the bath ------------------------------------------------------------------------------------------
    coat = Knob(0.0)
    bath, ns = plating_bath([2.4, -0.7, 0], coat=coat, zoom=1.55, yaw=0.2, pitch=0.22)
    show(scene, bath, 0.9)
    mins = ValueTracker(0.0)
    meter = Ammeter(lambda: P.current, at=[-4.6, 1.2, 0], top=5, radius=1.2)
    clock = ClockFace(mins.get_value, at=[-4.6, -1.75, 0], radius=1.15)
    amps_t = txt(f"{rd.fixed(P.current, 2)} A", cfg.FONT["body"], cfg.CHARGE).next_to(meter, RIGHT, buff=0.3)
    mins_t = txt(f"{rd.fixed(P.minutes)} min", cfg.FONT["body"], cfg.GOLD).next_to(clock, RIGHT, buff=0.3)
    scene.play(FadeIn(meter), FadeIn(amps_t), FadeIn(clock), ns.flow.to(bath, 1.0), run_time=0.8)
    play_in(scene, t, 1, mins.animate.set_value(P.minutes), FadeIn(mins_t), coat.to(bath, 0.5), run_time=4.0,
            rate_func=smooth)

    # --- the trail and the step stage ----------------------------------------------------------------------------------------------
    trail_items = [
        (f"{rd.thousands(P.seconds)} s", cfg.GOLD),
        (f"{rd.thousands(P.charge)} C", cfg.CHARGE),
        (f"{rd.fixed(P.mol_e, 4)} mol e⁻", cfg.ELECTRON),
        (f"{rd.fixed(P.mol_metal, 4)} mol Cu", cfg.MOLES),
        (f"{rd.fixed(P.mass, 3)} g", cfg.COPPER),
    ]
    trail = VGroup(*[txt(s, cfg.FONT["small"], c) for s, c in trail_items])
    arrows = VGroup(*[txt("→", cfg.FONT["small"], cfg.MUTED) for _ in range(len(trail) - 1)])
    row = VGroup(*[m for pair in zip(trail, [*arrows, VMobject()]) for m in pair][:-1]).arrange(RIGHT, buff=0.22)
    fit_width(row, 13.6)
    row.move_to([0, 3.0, 0])
    current: list[Mobject] = []

    def step(k: int, line: Mobject, hint: str, hint_color: str = cfg.MUTED, then=None) -> None:
        nonlocal current
        if current:
            scene.play(*[FadeOut(m) for m in current], run_time=0.35)
        line.move_to([0, 0.7, 0])
        h = txt(hint, cfg.FONT["body"], hint_color).move_to([0, -1.0, 0])
        scene.play(FadeIn(line, shift=UP * 0.1), run_time=0.8)
        scene.play(FadeIn(h), run_time=0.4)
        current = [line, h]

    def reveal(k: int, upto: int) -> None:
        anims = [FadeIn(trail[k], shift=DOWN * 0.1)] + ([FadeIn(arrows[k - 1])] if k > 0 else [])
        play_in(scene, t, upto, *anims, run_time=0.6)

    # --- 1. minutes into seconds --------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, bath, 0.6, FadeOut(VGroup(meter, clock, amps_t, mins_t)))
    meter.clear_updaters()
    clock.clear_updaters()
    step(0, eq([r"t", "=", rf"{rd.fixed(P.minutes)} \times {em.SECONDS_PER_MINUTE}", "=",
                rf"{rd.thousands(P.seconds, tex=True)}\ \mathrm{{s}}"], cfg.FONT["title"], cfg.WHITE),
         "minutes into seconds")
    reveal(0, 2)

    # --- 2. Q = I t ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    q = eq([r"Q", "=", rf"{rd.fixed(P.current, 2)}\ \mathrm{{A}} \times {rd.thousands(P.seconds, tex=True)}\ \mathrm{{s}}",
            "=", rf"{rd.thousands(P.charge, tex=True)}\ \mathrm{{C}}"], cfg.FONT["title"], cfg.WHITE)
    q[0].set_color(cfg.CHARGE)
    q[4].set_color(cfg.CHARGE)
    fit_width(q, 13.4)
    step(1, q, "charge = current × time", cfg.CHARGE)
    reveal(1, 3)

    # --- 3. ÷ F ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    ne = eq([r"n(e^-)", "=", rf"\frac{{{rd.thousands(P.charge, tex=True)}}}{{{rd.thousands(em.FARADAY, tex=True)}}}",
             r"\approx", rf"{rd.fixed(P.mol_e, 4)}\ \mathrm{{mol}}"], cfg.FONT["title"], cfg.WHITE)
    ne[0].set_color(cfg.ELECTRON)
    step(2, ne, "÷ F: coulombs into moles of electrons", cfg.ELECTRON)
    reveal(2, 4)

    # --- 4. ÷ z ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    nc = eq([r"n(\mathrm{Cu})", "=", rf"\frac{{{rd.fixed(P.mol_e, 4)}}}{{{P.z}}}", r"\approx",
             rf"{rd.fixed(P.mol_metal, 4)}\ \mathrm{{mol}}"], cfg.FONT["title"], cfg.WHITE)
    nc[0].set_color(cfg.MOLES)
    step(3, nc, "÷ z: two electrons per copper atom", cfg.MOLES)
    reveal(3, 5)

    # --- 5. × M ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    if current:
        scene.play(*[FadeOut(m) for m in current], run_time=0.35)
        current = []
    m_line = eq([r"m", r"\approx", rf"{rd.fixed(P.mol_metal, 4)} \times {rd.fixed(P.molar_mass, 2)}"],
                cfg.FONT["title"], cfg.WHITE).move_to([0, 1.0, 0])
    m_line[0].set_color(cfg.COPPER)
    ans = eq(rf"m \approx {rd.fixed(P.mass, 3)}\ \mathrm{{g}}", cfg.FONT["hero"], cfg.WHITE)
    ans_box = boxed(ans, cfg.RESULT).move_to([0, -0.85, 0])
    scene.play(FadeIn(m_line, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.2)
    scene.play(FadeIn(ans_box, scale=1.05), run_time=0.9)
    carry = note(f"carry unrounded values: {rd.fixed(P.mol_metal, 6)} × {rd.fixed(P.molar_mass, 2)}", cfg.MUTED,
                 cfg.FONT["tiny"]).move_to([0, -2.45, 0])
    scene.play(FadeIn(carry), run_time=0.5)
    reveal(4, 6)

    # --- 6. units check ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(m_line, ans_box, carry)), run_time=0.4)
    u1 = eq([r"\mathrm{C}", r"\div", r"\frac{\mathrm{C}}{\mathrm{mol}}", r"\rightarrow", r"\mathrm{mol}"],
            cfg.FONT["title"], cfg.WHITE).move_to([0, 1.0, 0])
    u2 = eq([r"\mathrm{mol}", r"\times", r"\frac{\mathrm{g}}{\mathrm{mol}}", r"\rightarrow", r"\mathrm{g}"],
            cfg.FONT["title"], cfg.WHITE).move_to([0, -1.0, 0])
    scene.play(FadeIn(u1), run_time=0.7)
    scene.play(Create(cancel(u1[0])), Create(cancel(u1[2][0])), run_time=0.7)
    scene.wait(1.2)
    scene.play(FadeIn(u2), run_time=0.7)
    scene.play(Create(cancel(u2[0])), Create(cancel(u2[2][-3:])), run_time=0.7)
    play_in(scene, t, 7, Indicate(u2[4], color=cfg.COPPER, scale_factor=1.3), run_time=0.8)

    # --- 7. the balance agrees ------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, *row, run_time=0.5)
    coat2 = Knob(1.0)
    bath2, ns2 = plating_bath([3.2, -0.6, 0], coat=coat2, zoom=1.4, yaw=0.34, pitch=0.22)
    show(scene, bath2, 0.7)
    grams = ValueTracker(0.0)
    scale = balance(grams.get_value, at=[-3.6, -0.2, 0], decimals=3).scale(1.35)
    scene.play(FadeIn(scale), run_time=0.5)
    scene.play(grams.animate.set_value(round(P.mass, 3)), run_time=2.0, rate_func=smooth)
    agree = VGroup(txt("predicted without a balance:", cfg.FONT["small"], cfg.WHITE),
                   txt("the balance agrees", cfg.FONT["small"], cfg.GREEN)).arrange(DOWN, buff=0.12)
    agree.next_to(scale, DOWN, buff=0.45)
    ideal = note("(ideal efficiency)", cfg.MUTED, cfg.FONT["tiny"]).next_to(agree, DOWN, buff=0.18)
    scene.play(FadeIn(agree), FadeIn(ideal), run_time=0.6)
    finish(scene, t, stage=bath2, fill=lambda s: [Indicate(trail[-1], color=cfg.GREEN, scale_factor=1.08)])
