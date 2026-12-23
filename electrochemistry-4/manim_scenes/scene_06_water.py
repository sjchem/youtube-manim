"""Scene 06 — Splitting water.

An energy slope (``GibbsSlope`` with ΔG = −474 kJ, ``em.WATER``): "2H₂ + O₂" on
the high shelf, "2H₂O" below. A gold ball rolls down with an orange flash,
"energy out" (hydrogen burning); then a gold arrow shoves it back up: "to
split water, pay it back".

Atoms are only rearranged: two water molecules (red O, white H beads) slide
apart into two H₂ and one O₂ — the same six beads move. Tallies under each side
read "4 H · 2 O" (from ``em.WATER.atoms_balance``); the equation
2H₂O → 2H₂ + O₂ appears below.

A Hofmann-style voltameter (``Voltameter``): two inverted tubes over platinum
plates, + on the left (anode), − on the right (cathode). "pure water: barely
conducts" — then a few pink H⁺ ions appear: "a little acid supplies the ions".

The half-reactions, one per electrode, on the right: cathode
4H⁺ + 4e⁻ → 2H₂; anode 2H₂O → O₂ + 4H⁺ + 4e⁻. Four gold electrons in a row
become two H₂ and one O₂ glyphs.

Predict: "which tube fills faster?" with a countdown. The current runs: the
hydrogen column (right) climbs twice as fast as oxygen; "2 : 1" by volume.
Last, each gas column fills with evenly spaced molecule dots — the same
spacing in both, so twice the height holds twice the molecules: "equal
volumes, equal numbers of molecules (same T and p)".
"""

from manim_scenes.lesson_flow import *


class Scene06Water(Scene):
    def construct(self) -> None:
        play_scene(self)


O_R, H_R = 0.27, 0.17


def water_atoms(at) -> VGroup:
    """Bent water: O, then H left, H right."""
    o = bead(at, cfg.OXYGEN, O_R)
    h1 = bead(np.asarray(at) + np.array([-0.34, -0.27, 0]), cfg.HYDROGEN, H_R)
    h2 = bead(np.asarray(at) + np.array([0.34, -0.27, 0]), cfg.HYDROGEN, H_R)
    return VGroup(o, h1, h2)


def molecule_glyph(kind: str, at, scale: float = 1.0) -> VGroup:
    c, r = (cfg.HYDROGEN, H_R) if kind == "H2" else (cfg.OXYGEN, O_R)
    d = r * 0.85
    g = VGroup(bead(LEFT * d, c, r), bead(RIGHT * d, c, r)).scale(scale)
    return g.move_to(at)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "Splitting water")
    W = em.WATER

    # --- 0. downhill and back up --------------------------------------------------------------------------------------------------
    slope = GibbsSlope(-W.dg, at=[0.0, -0.4, 0], width=9.0, unit=0.0058)
    top = chem(r"2H_2 + O_2", cfg.FONT["body"], cfg.WHITE).next_to(slope.point(0.06), UP, buff=0.6)
    bottom = chem(r"2H_2O", cfg.FONT["body"], cfg.WATER_O).next_to(slope.point(0.94), DOWN, buff=0.7)
    x = ValueTracker(0.1)
    ball = always_redraw(lambda: bead(slope.ball_at(x.get_value(), 0.26), cfg.GOLD, 0.26, glow=0.6))
    scene.play(FadeIn(slope), FadeIn(top), FadeIn(bottom), FadeIn(ball), run_time=0.8)
    scene.play(x.animate.set_value(0.9), run_time=1.8, rate_func=rush_into)
    out = txt("energy out", cfg.FONT["body"], cfg.HEAT).next_to(slope.point(0.9), UP, buff=1.0)
    scene.play(Flash(slope.ball_at(0.9, 0.26), color=cfg.HEAT, line_length=0.45, flash_radius=0.45, num_lines=14),
               FadeIn(out, shift=UP * 0.1), run_time=0.9)
    scene.wait(1.0)
    shove = Arrow(slope.point(0.95) + RIGHT * 0.2 + UP * 0.3, slope.point(0.62) + UP * 0.9, buff=0,
                  color=cfg.ELECTRON, stroke_width=8, max_tip_length_to_length_ratio=0.15)
    pay = chip("to split water, pay it back", cfg.ELECTRON, cfg.FONT["small"]).move_to([2.6, 2.6, 0])
    scene.play(FadeOut(out), GrowArrow(shove), x.animate.set_value(0.12), run_time=2.0, rate_func=smooth)
    play_in(scene, t, 1, FadeIn(pay, shift=DOWN * 0.1), run_time=0.6)

    # --- 1. atoms are rearranged: 2H₂O → 2H₂ + O₂ ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    ball.clear_updaters()
    clear(scene, run_time=0.5)
    w1, w2 = water_atoms([-4.6, 0.9, 0]), water_atoms([-2.6, 0.9, 0])
    scene.play(FadeIn(w1, scale=0.8), FadeIn(w2, scale=0.8), run_time=0.7)
    arrow = Arrow([-1.2, 0.8, 0], [0.6, 0.8, 0], buff=0, color=cfg.WHITE, stroke_width=6)
    scene.play(GrowArrow(arrow), run_time=0.5)
    d_h, d_o = H_R * 0.85, O_R * 0.85
    targets = {  # the same beads, regrouped
        w1[1]: [2.0 - d_h, 1.5, 0], w1[2]: [2.0 + d_h, 1.5, 0],
        w2[1]: [3.8 - d_h, 1.5, 0], w2[2]: [3.8 + d_h, 1.5, 0],
        w1[0]: [2.9 - d_o, 0.15, 0], w2[0]: [2.9 + d_o, 0.15, 0],
    }
    scene.play(*[m.animate.move_to(p) for m, p in targets.items()], run_time=2.4, rate_func=smooth)
    left_atoms = {"H": 2 * W.waters, "O": W.waters}
    assert W.atoms_balance()
    tallies = VGroup(txt(f"{left_atoms['H']} H · {left_atoms['O']} O", cfg.FONT["body"], cfg.WHITE).move_to([-3.6, -0.6, 0]),
                     txt(f"{2 * W.h2} H · {2 * W.o2} O", cfg.FONT["body"], cfg.WHITE).move_to([2.9, -0.6, 0]))
    ghost = VGroup(water_atoms([-4.6, 0.9, 0]), water_atoms([-2.6, 0.9, 0])).set_opacity(0.3)
    scene.play(FadeIn(ghost), FadeIn(tallies[0]), run_time=0.6)
    scene.wait(0.6)
    scene.play(FadeIn(tallies[1]), run_time=0.6)
    equation = chem(r"2H_2O -> 2H_2 + O_2", cfg.FONT["section"], cfg.WHITE).move_to([0, -2.3, 0])
    same = txt("same atoms, new partners", cfg.FONT["small"], cfg.GOLD).move_to([0, -3.3, 0])
    scene.play(FadeIn(equation, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 2, FadeIn(same), run_time=0.6)

    # --- 2. a voltameter; pure water barely conducts; add acid ----------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    run = ValueTracker(0.0)
    vm = Voltameter(lambda: run.get_value(), at=[-3.2, 0.45, 0], tube_h=3.6)
    scene.play(FadeIn(vm), run_time=0.8)
    pure = VGroup(txt("pure water:", cfg.FONT["body"], cfg.WATER_O),
                  txt("barely conducts", cfg.FONT["body"], cfg.WATER_O)).arrange(DOWN, buff=0.15).move_to([3.6, 1.2, 0])
    scene.play(FadeIn(pure), run_time=0.6)
    scene.wait(1.6)
    rng = np.random.default_rng(cfg.SEED + 66)
    centre = vm.get_center_of_tubes()
    homes = [centre + np.array([x0 + rng.uniform(-0.22, 0.22), rng.uniform(-1.3, 1.0), 0])
             for x0 in vm.xs for _ in range(4)]
    homes += [centre + np.array([rng.uniform(-1.9, 1.9), vm.bottom - 0.25, 0]) for _ in range(3)]
    protons = VGroup(*[ion_badge(1, 0.11, cfg.PROTON).move_to(p) for p in homes])
    phases = rng.uniform(0, TAU, len(homes))
    clock = ValueTracker(0.0)

    def wobble(m, dt):
        clock.increment_value(dt)
        for k, (ion, p) in enumerate(zip(m, homes)):
            ion.move_to(p + 0.05 * np.array([np.sin(1.7 * clock.get_value() + phases[k]),
                                              np.cos(1.3 * clock.get_value() + 2 * phases[k]), 0]))

    protons.add_updater(wobble)
    acid = VGroup(txt("a little acid", cfg.FONT["body"], cfg.PROTON),
                  txt("supplies the ions", cfg.FONT["body"], cfg.PROTON)).arrange(DOWN, buff=0.15).move_to([3.6, -1.2, 0])
    scene.play(FadeIn(protons, lag_ratio=0.1), run_time=1.2)
    play_in(scene, t, 3, FadeIn(acid), run_time=0.6)

    # --- 3. the half-reactions -------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(pure), FadeOut(acid), run_time=0.4)
    tops = VGroup(txt("anode (+)", cfg.FONT["small"], cfg.OXIDATION).move_to(centre + [vm.xs[0], vm.top + 0.4, 0]),
                  txt("cathode (−)", cfg.FONT["small"], cfg.REDUCTION).move_to(centre + [vm.xs[1], vm.top + 0.4, 0]))
    scene.play(FadeIn(tops), run_time=0.5)
    cat_h = txt("cathode", cfg.FONT["small"], cfg.REDUCTION).move_to([3.7, 2.6, 0])
    cat_eq = chem(r"4H^{+} + 4e^{-} -> 2H_2", cfg.FONT["body"], cfg.WHITE).move_to([3.7, 1.85, 0])
    cat_eq[0][4:7].set_color(cfg.ELECTRON)
    an_h = txt("anode", cfg.FONT["small"], cfg.OXIDATION).move_to([3.7, 0.75, 0])
    an_eq = chem(r"2H_2O -> O_2 + 4H^{+} + 4e^{-}", cfg.FONT["body"], cfg.WHITE).move_to([3.7, 0.0, 0])
    an_eq[0][-3:].set_color(cfg.ELECTRON)
    scene.play(FadeIn(cat_h), FadeIn(cat_eq, shift=LEFT * 0.1), run_time=0.8)
    scene.wait(3.0)
    play_in(scene, t, 4, FadeIn(an_h), FadeIn(an_eq, shift=LEFT * 0.1), run_time=0.8)

    # --- 4. follow four electrons --------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    four = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.13, glow=0.9) for _ in range(W.electrons)]).arrange(RIGHT, buff=0.22)
    four.move_to([1.55, -1.7, 0])
    yields = Arrow([2.75, -1.7, 0], [3.65, -1.7, 0], buff=0, color=cfg.WHITE, stroke_width=5)
    hs = VGroup(*[molecule_glyph("H2", ORIGIN) for _ in range(W.h2)]).arrange(RIGHT, buff=0.3)
    os_ = VGroup(*[molecule_glyph("O2", ORIGIN) for _ in range(W.o2)])
    prods = VGroup(hs, os_).arrange(RIGHT, buff=0.45).move_to([5.25, -1.7, 0])
    names = VGroup(chem(rf"{W.h2}\,H_2", cfg.FONT["small"], cfg.HYDROGEN).next_to(hs, DOWN, buff=0.3),
                   chem(rf"{W.o2}\,O_2", cfg.FONT["small"], cfg.OXYGEN).next_to(os_, DOWN, buff=0.3))
    e_name = txt(f"{W.electrons} e⁻", cfg.FONT["small"], cfg.ELECTRON).next_to(four, DOWN, buff=0.3)
    scene.play(FadeIn(four, lag_ratio=0.25), FadeIn(e_name), run_time=1.2)
    scene.play(GrowArrow(yields), run_time=0.5)
    scene.play(FadeIn(hs, scale=0.7), FadeIn(names[0]), run_time=0.7)
    play_in(scene, t, 5, FadeIn(os_, scale=0.7), FadeIn(names[1]), run_time=0.7)

    # --- 5. predict: which tube fills faster? ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(cat_h, cat_eq, an_h, an_eq, four, yields, prods, names, e_name)), run_time=0.4)
    ask = VGroup(txt("which tube", cfg.FONT["section"], cfg.GOLD),
                 txt("fills faster?", cfg.FONT["section"], cfg.GOLD)).arrange(DOWN, buff=0.15).move_to([3.6, 1.4, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    left = time_left(scene, t, 6)
    if left > 3.1:
        scene.wait(left - 3.05)
    countdown(scene, [3.6, -0.9, 0], 3)

    # --- 6. hydrogen twice as fast ---------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    gases = VGroup(txt("oxygen", cfg.FONT["small"], cfg.OXYGEN).move_to(tops[0]),
                   txt("hydrogen", cfg.FONT["small"], cfg.HYDROGEN).move_to(tops[1]))
    protons.clear_updaters()
    scene.play(FadeOut(ask), FadeOut(tops), FadeOut(protons), run_time=0.35)
    scene.play(FadeIn(gases), run_time=0.35)
    full_t = 1.0 / W.gas(1.0)[0]                 # the charge at which the hydrogen tube is full
    scene.play(run.animate.set_value(full_t), run_time=5.5, rate_func=linear)
    ratio = txt(f"{W.h2} : {W.o2}", cfg.FONT["hero"], cfg.GOLD).move_to([3.6, 0.9, 0])
    by_v = txt("by volume", cfg.FONT["body"], cfg.WHITE).next_to(ratio, DOWN, buff=0.3)
    play_in(scene, t, 7, FadeIn(ratio, scale=1.1), FadeIn(by_v), run_time=0.8)

    # --- 7. equal volumes, equal numbers of molecules ------------------------------------------------------------------------------
    beat(scene, t, 7)
    spacing = 0.26
    dots = VGroup()
    for i in (0, 1):
        rows = vm.molecule_rows(i, spacing)
        x0 = centre[0] + vm.xs[i]
        y_top = centre[1] + vm.top - 0.12 - spacing / 2
        for r in range(rows):
            for dx in (-0.2, 0.0, 0.2):
                dots.add(Dot([x0 + dx, y_top - r * spacing, 0], radius=0.06,
                             color=cfg.OXYGEN if i == 0 else cfg.WHITE))
    scene.play(FadeIn(dots, lag_ratio=0.02), run_time=2.0)
    same_tp = note("same temperature and pressure", cfg.MUTED, cfg.FONT["tiny"]).move_to([3.6, 2.6, 0])
    rule = VGroup(txt("equal volumes,", cfg.FONT["body"], cfg.GREEN),
                  txt("equal numbers of molecules", cfg.FONT["body"], cfg.GREEN)).arrange(DOWN, buff=0.15)
    rule.move_to([3.6, -1.6, 0])
    fit_width(rule, 7.0)
    scene.play(FadeIn(same_tp), run_time=0.5)
    scene.wait(1.0)
    scene.play(FadeIn(rule, shift=UP * 0.1), run_time=0.8)
    mol = txt("by molecules too", cfg.FONT["body"], cfg.WHITE).move_to(by_v)
    scene.wait(1.6)
    scene.play(FadeOut(by_v), run_time=0.35)
    scene.play(FadeIn(mol), run_time=0.5)
    finish(scene, t, fill=lambda s: [Indicate(ratio, color=cfg.WHITE, scale_factor=1.06)])
