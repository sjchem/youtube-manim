"""Scene 02 — Why salt changes everything.

A copper wire (a band of slate atoms) with gold electrons gliding along it:
"in a metal: electrons". Then "in water: ?" A big water molecule with δ− on
its oxygen and δ+ on its hydrogens. Two waters side by side: one hydrogen
hops from the left molecule to the right one — the left becomes OH⁻ (purple
glow), the right H₃O⁺ (green glow); the equation 2H₂O ⇌ H₃O⁺ + OH⁻ is the
name. A field of 72 faint water molecules with one highlighted pair:
[H₃O⁺] = [OH⁻] ≈ 10⁻⁷ mol/L at 25 °C, "≈ 1 per 5.6 × 10⁸ water molecules"
(``cm.WATER``), "very low conductivity, not zero". A 3D rock-salt crystal
(``salt_stage``: green Na⁺, purple Cl⁻); water molecules gather around four
surface ions — oxygen toward Na⁺, a hydrogen toward Cl⁻ — and pull them off
one by one (schematic, labelled); NaCl(s) → Na⁺(aq) + Cl⁻(aq). Sugar: a
block of slate sugar molecules drifts apart into whole molecules, "no
charge". Closing chips: salt = electrolyte, sugar = non-electrolyte;
"dissolving ≠ making charge carriers".
"""

from manim_scenes.lesson_flow import *


class Scene02Carriers(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "02", "Why salt changes everything")
    W = cm.WATER

    # --- 0. a metal's carriers are electrons; water's? -----------------------------------------------------------------
    clock = ValueTracker(0.0)
    clock.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(clock)
    wire = RoundedRectangle(width=9.2, height=1.9, corner_radius=0.8, stroke_color=cfg.COPPER, stroke_width=5,
                            fill_color=cfg.COPPER, fill_opacity=0.25).move_to([-2.0, 0.8, 0])
    cores = VGroup(*[Dot([x, y, 0], radius=0.2, color=cfg.COPPER).set_opacity(0.55)
                     for x in np.linspace(-6.0, 2.0, 13) for y in (0.35, 0.8, 1.25)])
    decorative(cores)
    rng = np.random.default_rng(cfg.SEED + 2)
    e0 = rng.uniform(0, 8.6, 18)
    ey = rng.uniform(0.2, 1.4, 18)
    electrons = VGroup(*[electron_badge(0.12) for _ in e0])

    def glide(m):
        x = (e0 + 1.1 * clock.get_value()) % 8.6
        for e, xx, yy in zip(m, x, ey):
            e.move_to([-6.3 + xx, yy, 0])

    electrons.add_updater(glide)
    glide(electrons)
    metal = txt("copper wire: electrons move", cfg.FONT["body"], cfg.ELECTRON).next_to(wire, DOWN, buff=0.35)
    scene.play(FadeIn(wire), FadeIn(cores), FadeIn(electrons), run_time=0.9)
    scene.play(FadeIn(metal), run_time=0.6)
    water_q = lines("in water:", "what moves?", color=cfg.WATER_O, size=cfg.FONT["section"]).move_to([5.0, 0.8, 0])
    play_in(scene, t, 1, FadeIn(water_q, shift=LEFT * 0.15), run_time=0.8)

    # --- 1. a neutral but lopsided molecule ---------------------------------------------------------------------------
    beat(scene, t, 1)
    electrons.clear_updaters()
    scene.play(FadeOut(VGroup(wire, cores, electrons, metal, water_q)), run_time=0.6)
    centre = np.array([0, .48, 0])
    h_points = [centre + rotate_vector(DOWN, side * math.radians(52.25)) * 1.12 for side in (-1, 1)]
    bonds = VGroup(*[Line(centre, point, stroke_color="#83A6B7", stroke_width=14) for point in h_points])
    oxygen = bead(centre, cfg.WATER_O, .63)
    hydrogens = VGroup(*[bead(point, cfg.WATER_H, .34) for point in h_points])
    big = VGroup(bonds, oxygen, hydrogens)
    big.oxygen, big.hydrogens = oxygen, hydrogens
    dm = eq(r"\delta^-", cfg.FONT["section"], cfg.MINUS).next_to(big.oxygen, UP, buff=0.3)
    dps = VGroup(*[eq(r"\delta^+", cfg.FONT["section"], cfg.PLUS).next_to(h, DOWN + (LEFT if h.get_x() < 0 else RIGHT) * 0.6,
                                                                       buff=0.12) for h in big.hydrogens])
    neutral = txt("neutral overall, charge uneven", cfg.FONT["body"], cfg.WHITE).move_to([0, -2.9, 0])
    scene.play(FadeIn(big, scale=0.9), run_time=0.9)
    scene.play(FadeIn(dm), FadeIn(dps), run_time=0.8)
    play_in(scene, t, 2, FadeIn(neutral), run_time=0.6)

    # --- 2. a proton hand-off: H₃O⁺ + OH⁻ -----------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(big, dm, dps, neutral)), run_time=0.5)
    o1, o2 = np.array([-2.2, 0.7, 0]), np.array([2.2, 0.7, 0])
    s = 3.6
    O1 = bead(o1, cfg.WATER_O, 0.15 * s)
    O2 = bead(o2, cfg.WATER_O, 0.15 * s)
    h_back1 = bead(o1 + rotate_vector(LEFT, 0.9) * 0.2 * s * 2.2, cfg.WATER_H, 0.085 * s)
    h_move = bead(o1 + RIGHT * 0.2 * s * 2.2, cfg.WATER_H, 0.085 * s)
    h2a = bead(o2 + rotate_vector(RIGHT, 0.9) * 0.2 * s * 2.2, cfg.WATER_H, 0.085 * s)
    h2b = bead(o2 + rotate_vector(RIGHT, -0.9) * 0.2 * s * 2.2, cfg.WATER_H, 0.085 * s)
    pair = VGroup(O1, O2, h_back1, h_move, h2a, h2b)
    scene.play(FadeIn(pair), run_time=0.7)
    scene.wait(0.6)
    target = o2 + LEFT * 0.2 * s * 2.2
    scene.play(h_move.animate.move_to(target), run_time=1.6, rate_func=smooth)
    glow_l = halo(1.3, cfg.HYDROXIDE, layers=5, peak_opacity=0.3).move_to(o1)
    glow_r = halo(1.45, cfg.HYDRONIUM, layers=5, peak_opacity=0.3).move_to(o2)
    oh = chem("OH^-", cfg.FONT["section"], cfg.HYDROXIDE).move_to(o1 + DOWN * 1.9)
    h3o = chem("H_3O^+", cfg.FONT["section"], cfg.HYDRONIUM).move_to(o2 + DOWN * 1.9)
    scene.play(FadeIn(glow_l), FadeIn(glow_r), FadeIn(oh), FadeIn(h3o), run_time=0.8)
    scene.bring_to_front(pair)
    self_ion = chem("2H_2O <=> H_3O^+ + OH^-", cfg.FONT["section"]).move_to([0, -2.6, 0])
    play_in(scene, t, 3, Write(self_ion), run_time=1.2)

    # --- 3. but rare: 10⁻⁷ mol/L, one in half a billion ----------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(pair, glow_l, glow_r, oh, h3o)), run_time=.34)
    scene.play(self_ion.animate.scale(.75).move_to([3.6, 3.0, 0]), run_time=.36)
    grid = VGroup(*[water_glyph([x, y, 0], rng.uniform(0, TAU), 1.0, alpha=0.4)
                    for x in np.linspace(-6.6, -0.8, 11) for y in np.linspace(-2.9, 2.1, 7)])
    scene.play(FadeIn(grid, lag_ratio=0.01), run_time=1.0)
    hot = VGroup(halo(0.55, cfg.HYDRONIUM, layers=4, peak_opacity=0.4).move_to(grid[27]),
                 halo(0.55, cfg.HYDROXIDE, layers=4, peak_opacity=0.4).move_to(grid[44]))
    scene.play(FadeIn(hot), run_time=0.6)
    conc = eq(r"[\mathrm{H_3O^+}] = [\mathrm{OH^-}] \approx 10^{-7}\ \mathrm{mol/L}", cfg.FONT["body"], cfg.WHITE)
    fit_width(conc, 6.6)
    conc.move_to([3.6, 1.3, 0])
    at25 = note(f"at {cm.CELSIUS} °C", cfg.MUTED, cfg.FONT["small"]).next_to(conc, DOWN, buff=0.2)
    one = VGroup(txt("≈ 1 ion pair per", cfg.FONT["body"], cfg.GOLD),
                 eq(rf"{rd.fixed(W.molecules_per_ion / 1e8, 1)}\times 10^{{8}}\ \text{{waters}}", cfg.FONT["body"],
                    cfg.GOLD)).arrange(DOWN, buff=0.2).move_to([3.6, -0.6, 0])
    poor = chip("very low conductivity · not zero", cfg.CONDUCT).move_to([3.6, -2.5, 0])
    scene.play(Write(conc), FadeIn(at25), run_time=1.1)
    scene.play(FadeIn(one), run_time=0.7)
    play_in(scene, t, 4, FadeIn(poor), run_time=0.6)

    # --- 4. a salt crystal: already ions ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(grid, hot, conc, at25, one, poor, self_ion)), run_time=0.6)
    crystal, ns = salt_stage(at=[-3.4, -0.7, 0], zoom=1.9)
    show(scene, crystal, 1.0)
    front_na = int(np.argmax([p[2] - p[1] - 4 * p[0] if s > 0 else -99 for p, s in zip(SALT.sites, SALT.signs)]))
    front_cl = int(np.argmax([p[2] - p[1] + 0.3 * p[0] if s < 0 else -99 for p, s in zip(SALT.sites, SALT.signs)]))
    na = ns.label(chem("Na^+", cfg.FONT["body"], cfg.SODIUM), SALT.sites[front_na], LEFT * 1.3 + DOWN * 0.5)
    cl = ns.label(chem("Cl^-", cfg.FONT["body"], cfg.CHLORIDE), SALT.sites[front_cl], RIGHT * 1.0 + DOWN * 1.1)
    scene.play(crystal.fade(na, 1.0), crystal.fade(cl, 1.0), *crystal.turn(yaw=0.8), run_time=1.2)
    already = lines("already made", "of ions", color=cfg.WHITE, size=cfg.FONT["body"]).move_to([4.4, 1.6, 0])
    play_in(scene, t, 5, FadeIn(already), run_time=0.6)

    # --- 5. water pulls the ions out, one by one ---------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(already), crystal.fade(na, 0.0), crystal.fade(cl, 0.0), *shell_fade(crystal, ns, 1.0),
               run_time=0.9)
    rule = VGroup(VGroup(txt("oxygen end →", cfg.FONT["body"], cfg.WATER_O), chem("Na^+", cfg.FONT["body"], cfg.SODIUM))
                  .arrange(RIGHT, buff=0.2),
                  VGroup(txt("hydrogen end →", cfg.FONT["body"], cfg.WATER_H), chem("Cl^-", cfg.FONT["body"], cfg.CHLORIDE))
                  .arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    rule.move_to([4.3, 2.4, 0])
    schem = note("schematic · not to scale").move_to([-3.3, -3.55, 0])
    scene.play(FadeIn(rule), FadeIn(schem), run_time=0.6)
    scene.play(ns.u.to(crystal, 2.0), *crystal.turn(yaw=1.0), run_time=time_left(scene, t, 6) - 0.2, rate_func=linear)

    # --- 6. each ion leaves wrapped in water -------------------------------------------------------------------------------
    beat(scene, t, 6)
    dissolve = chem("NaCl(s) -> Na^+(aq) + Cl^-(aq)", cfg.FONT["body"]).move_to([3.4, 0.2, 0])
    fit_width(dissolve, 7.4)
    scene.play(Write(dissolve), run_time=1.2)
    mobile = chip("mobile charges", cfg.CATION, cfg.FONT["body"]).move_to([4.0, -1.5, 0])
    scene.play(ns.u.to(crystal, 4.0), FadeIn(mobile, rate_func=lambda a: smooth(max(0.0, a * 3 - 2))),
               run_time=time_left(scene, t, 7) - 0.2, rate_func=linear)

    # --- 7. sugar: whole and neutral ----------------------------------------------------------------------------------------
    beat(scene, t, 7)
    hide(scene, crystal, 0.6, FadeOut(VGroup(rule, schem, dissolve, mobile)))
    homes = [np.array([x, y, 0]) for x in np.linspace(-1.1, 1.1, 3) for y in np.linspace(-0.55, 0.55, 3)]
    sugars = VGroup(*[sugar_glyph(np.array([-3.4, 0.2, 0]) + h * 1.25, 2.0) for h in homes])
    scene.play(FadeIn(sugars), run_time=0.6)
    spread = [np.array([-3.6, 0.2, 0]) + h * 2.6 * np.array([1.0, 2.2, 0]) + np.array([rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3), 0])
              for h in homes]
    scene.play(*[m.animate.move_to(p) for m, p in zip(sugars, spread)], run_time=2.0)
    no_q = lines("whole molecules", "no charge", color=cfg.NEUTRAL, size=cfg.FONT["section"]).move_to([3.9, 0.2, 0])
    play_in(scene, t, 8, FadeIn(no_q), run_time=0.6)

    # --- 8. electrolyte vs non-electrolyte -----------------------------------------------------------------------------------
    beat(scene, t, 8)
    scene.play(FadeOut(VGroup(sugars, no_q)), run_time=0.5)
    left = VGroup(VGroup(ion_badge(1, 0.42), ion_badge(-1, 0.5)).arrange(RIGHT, buff=0.3),
                  txt("salt", cfg.FONT["body"], cfg.WHITE),
                  chip("electrolyte", cfg.CATION, cfg.FONT["body"])).arrange(DOWN, buff=0.35).move_to([-3.4, 0.6, 0])
    right = VGroup(sugar_glyph(ORIGIN, 2.6), txt("sugar", cfg.FONT["body"], cfg.WHITE),
                   chip("non-electrolyte", cfg.NEUTRAL, cfg.FONT["body"])).arrange(DOWN, buff=0.35).move_to([3.4, 0.6, 0])
    scene.play(FadeIn(left, shift=UP * 0.1), FadeIn(right, shift=UP * 0.1), run_time=0.9)
    moral = txt("dissolving ≠ making charge carriers", cfg.FONT["body"], cfg.GOLD).move_to([0, -2.6, 0])
    scene.play(FadeIn(moral, shift=UP * 0.1), run_time=0.8)
    clock.clear_updaters()
    finish(scene, t, fill=lambda left_s: [Indicate(moral, color=cfg.GOLD, scale_factor=1.04)])
