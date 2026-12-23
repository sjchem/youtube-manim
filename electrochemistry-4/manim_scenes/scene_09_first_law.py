"""Scene 09 — Faraday's first law.

"1833 · Michael Faraday" and a digital balance whose pan holds a copper
cathode: as a clock runs, the reading climbs (``em.PLATING.mass_at``; note
"illustrative run"). "he weighed what electricity left behind".

Back to copper (``DepositView``, z = 2): the chip Cu²⁺ + 2e⁻ → Cu, then
events: two gold electrons rise into a blue ion and it becomes a copper atom.
Live tallies "e⁻ sent" and "atoms" read 2 → 1, then 4 → 2 (``em.FIRST``);
"double the charge, double the copper".

The first law as a picture: axes "charge Q" (electrons sent) against "mass m"
(atoms made) with the four points (2, 1), (4, 2), (6, 3), (8, 4) dropping in
and a straight line through the origin: "m ∝ Q" boxed.

Charge into grams in three moves, a chain of four boxes: "charge Q" →(÷ F)→
"mol e⁻" →(÷ z)→ "mol Cu" →(× M)→ "grams". Then m = M I t / (z F) boxed, and
the assumption chip "every electron makes copper (100 % efficiency)".
"""

from manim_scenes.lesson_flow import *


class Scene09FirstLaw(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "Faraday's first law")
    P, F1 = em.PLATING, em.FIRST

    # --- 0. 1833: Faraday weighs what electricity leaves behind -----------------------------------------------------------------
    minutes = ValueTracker(0.0)
    who = chip(f"{em.FARADAY_LAWS_YEAR} · Michael Faraday", cfg.GOLD, cfg.FONT["body"]).move_to([0, 2.6, 0])
    scale = balance(lambda: P.mass_at(minutes.get_value()), at=[-2.4, -1.0, 0], decimals=3, title="balance")
    bar = Rectangle(width=1.6, height=0.32, stroke_color="#D5A288", stroke_width=2, fill_color=cfg.COPPER,
                    fill_opacity=1).next_to(scale.pan, UP, buff=0.02)
    clock = ClockFace(lambda: minutes.get_value(), at=[2.8, -0.7, 0], radius=1.3)
    scene.play(FadeIn(who, shift=DOWN * 0.1), run_time=0.7)
    scene.play(FadeIn(scale), FadeIn(bar), FadeIn(clock), run_time=0.8)
    scene.play(minutes.animate.set_value(6.0), bar.animate.stretch_to_fit_height(0.4, about_edge=DOWN), run_time=4.0,
               rate_func=linear)
    weighed = txt("he weighed what electricity left behind", cfg.FONT["small"], cfg.WHITE).move_to([0, -3.3, 0])
    illus = note("illustrative run", cfg.MUTED, cfg.FONT["tiny"]).next_to(clock, DOWN, buff=0.3)
    play_in(scene, t, 1, FadeIn(weighed), FadeIn(illus), run_time=0.7)

    # --- 1. copper: two electrons per ion -----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    u = ValueTracker(0.0)
    view = DepositView(u.get_value, at=[-3.0, -1.2, 0], cols=9, rows=3, r=0.27, events=4, z=F1.z)
    half = chem(r"Cu^{2+} + 2e^{-} -> Cu", cfg.FONT["section"], cfg.WHITE).move_to([0, 2.7, 0])
    half[0][5:8].set_color(cfg.ELECTRON)
    scene.play(FadeIn(view), run_time=0.7)
    scene.play(FadeIn(half, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 2, Indicate(half[0][5:8], color=cfg.GOLD), run_time=1.0)

    # --- 2. 2 e⁻ → 1 atom; 4 e⁻ → 2 atoms ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    sent_l = txt("e⁻ sent", cfg.FONT["body"], cfg.ELECTRON)
    atoms_l = txt("atoms", cfg.FONT["body"], cfg.COPPER)
    sent_n = Integer(0, font_size=cfg.FONT["title"] * MATH_SCALE, color=cfg.ELECTRON)
    atoms_n = Integer(0, font_size=cfg.FONT["title"] * MATH_SCALE, color=cfg.COPPER)
    table = VGroup(VGroup(sent_l, sent_n).arrange(DOWN, buff=0.25),
                   VGroup(atoms_l, atoms_n).arrange(DOWN, buff=0.25)).arrange(RIGHT, buff=1.2).move_to([3.9, 0.3, 0])
    sent_n.add_updater(lambda m: m.set_value(view.electrons_used()))
    atoms_n.add_updater(lambda m: m.set_value(view.atoms_done()))
    scene.play(FadeIn(table), run_time=0.6)
    scene.play(u.animate.set_value(1.0), run_time=2.6, rate_func=linear)
    scene.wait(0.6)
    scene.play(u.animate.set_value(2.0), run_time=2.6, rate_func=linear)
    double = txt("double the charge, double the copper", cfg.FONT["small"], cfg.GOLD).move_to([3.4, -1.6, 0])
    fit_width(double, 7.0)
    play_in(scene, t, 3, FadeIn(double, shift=UP * 0.1), run_time=0.6)

    # --- 3. the first law: m ∝ Q -------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    sent_n.clear_updaters()
    atoms_n.clear_updaters()
    clear(scene, run_time=0.5)
    axes = plot_axes((0, 9, 1), (0, 4.6, 1), x_length=7.2, y_length=4.4, at=[-1.6, -0.2, 0],
                     x_label=r"\text{charge } Q", y_label=r"\text{mass } m", x_color=cfg.CHARGE, y_color=cfg.COPPER)
    scene.play(Create(axes), run_time=0.8)
    pts = [axes.c2p(e, F1.atoms(e)) for e in F1.steps]
    dots = VGroup(*[Dot(p, radius=0.12, color=cfg.COPPER) for p in pts])
    for d in dots:
        scene.play(FadeIn(d, scale=1.6), run_time=0.45)
    line = Line(axes.c2p(0, 0), axes.c2p(9, 9 / F1.z), stroke_color=cfg.COPPER, stroke_width=5)
    scene.play(Create(line), run_time=0.9)
    law = eq(r"m \propto Q", cfg.FONT["title"], cfg.WHITE)
    law_box = boxed(law, cfg.RESULT).move_to([4.9, 1.6, 0])
    name = VGroup(txt("Faraday's", cfg.FONT["small"], cfg.GREEN), txt("first law", cfg.FONT["small"], cfg.GREEN))
    name.arrange(DOWN, buff=0.1).next_to(law_box, DOWN, buff=0.3)
    play_in(scene, t, 4, FadeIn(law_box, scale=1.04), FadeIn(name), run_time=0.8)

    # --- 4–5. charge → grams in three moves -----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    names = [("charge Q", cfg.CHARGE), ("mol e⁻", cfg.ELECTRON), ("mol Cu", cfg.MOLES), ("grams", cfg.COPPER)]
    boxes = VGroup()
    for label, color in names:
        tx = txt(label, cfg.FONT["body"], color)
        frame = RoundedRectangle(width=max(tx.width + 0.6, 2.0), height=1.15, corner_radius=0.16, stroke_color=color,
                                 stroke_width=4,
                                 fill_color=cfg.PANEL, fill_opacity=0.9)
        boxes.add(VGroup(frame, tx.move_to(frame)))
    boxes.arrange(RIGHT, buff=1.3).move_to([0, 1.0, 0])
    fit_width(boxes, 13.8)
    ops = [r"\div F", r"\div z", r"\times M"]
    links = VGroup()
    for k, op in enumerate(ops):
        a = Arrow(boxes[k].get_right(), boxes[k + 1].get_left(), buff=0.1, color=cfg.WHITE, stroke_width=5,
                  max_tip_length_to_length_ratio=0.25)
        lab = eq(op, cfg.FONT["body"], cfg.GOLD).next_to(a, UP, buff=0.18)
        links.add(VGroup(a, lab))
    scene.play(FadeIn(boxes[0]), run_time=0.6)
    scene.play(GrowArrow(links[0][0]), FadeIn(links[0][1]), run_time=0.7)
    play_in(scene, t, 5, FadeIn(boxes[1], shift=RIGHT * 0.1), run_time=0.6)

    beat(scene, t, 5)
    scene.play(GrowArrow(links[1][0]), FadeIn(links[1][1]), run_time=0.6)
    scene.play(FadeIn(boxes[2], shift=RIGHT * 0.1), run_time=0.6)
    scene.wait(2.0)
    scene.play(GrowArrow(links[2][0]), FadeIn(links[2][1]), run_time=0.6)
    play_in(scene, t, 6, FadeIn(boxes[3], shift=RIGHT * 0.1), run_time=0.6)

    # --- 6. m = M I t / (z F); the assumption ------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    formula = eq([r"m", "=", r"\frac{M\, I\, t}{z\, F}"], cfg.FONT["hero"], cfg.WHITE)
    formula[0].set_color(cfg.COPPER)
    f_box = boxed(formula, cfg.RESULT).move_to([0, -1.25, 0])
    scene.play(FadeIn(f_box, scale=1.04), run_time=0.9)
    scene.wait(1.6)
    assume = chip("assumes every electron makes copper (100 % efficiency)", cfg.MUTED, cfg.FONT["small"])
    fit_width(assume, 13.0)
    assume.move_to([0, -3.3, 0])
    scene.play(FadeIn(assume, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(formula, color=cfg.GREEN, scale_factor=1.03)])
