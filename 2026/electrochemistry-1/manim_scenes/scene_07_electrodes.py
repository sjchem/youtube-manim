"""Scene 07 — Where atoms become electricity.

Zoom into the zinc electrode (``interface_stage`` "anode", schematic): a zinc
surface atom shrinks and leaves into the solution as Zn²⁺ while six waters
gather round it; its two gold electrons slip back into the metal and a gold
arrow carries them off "to the wire". Name: "anode — where oxidation happens"
(coral), "zinc is the anode". The copper electrode ("cathode" mode): gold
electrons arrive "from the wire", a hydrated Cu²⁺ drifts in, sheds its water,
takes the two electrons and grows into a copper atom on the crystal. Name:
"cathode — where reduction happens" (cyan), "copper is the cathode". The 3D
cell runs (``cell_stage``, ``pm.RUN``): the zinc plate thins, the copper plate
thickens, and three live counters climb together — electrons through the wire,
zinc atoms gone, copper atoms landed (always 2 : 1 : 1). Two digital scales
(``Scale``) hold the plates: "A tenth of a mole of zinc leaves. Same mass on
copper?" with a countdown; then the displays run to −6.5 g and +6.4 g
(``pm.SCALES``), with "same number of atoms" and the molar masses 65.4 and
63.5 g/mol. Last: the cell again — the current knob up ("faster reaction →
bigger current") and then down to dark ("reactants used up → battery flat",
illustrative).
"""

from manim_scenes.lesson_flow import *


class Scene07Electrodes(Scene):
    def construct(self) -> None:
        play_scene(self)


def counters(entries, at) -> VGroup:
    """Names in a left-aligned column, live counts in a second column."""
    names = VGroup(*[txt(label, cfg.FONT["small"], color) for label, color, _ in entries])
    names.arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to(at)
    x = names.get_right()[0] + 0.7
    numbers = VGroup(*[always_redraw(lambda n=n, c=color, v=value: txt(str(v()), cfg.FONT["section"], c)
                                     .move_to([x, n.get_y(), 0], aligned_edge=LEFT))
                       for n, (_, color, value) in zip(names, entries)])
    group = VGroup(names, numbers)
    group.numbers = numbers
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "Where atoms become electricity")
    S, R = pm.SCALES, pm.RUN

    # --- 0. the zinc electrode: an atom leaves, its electrons stay ---------------------------------------------------------------
    astage, an = interface_stage("Zn", "anode", at=[-2.55, 0.05, 0], zoom=1.6, yaw=0.45, pitch=0.2)
    metal_t = an.label(txt("zinc electrode", cfg.FONT["small"], cfg.ZINC), [-0.9, 1.55, 0], UP * 0.86)
    sol_t = an.label(txt("solution", cfg.FONT["small"], cfg.LIQUID_ZN), ORIGIN, RIGHT * 6.85 + UP * 1.70)
    sch = note("schematic · atoms not to scale").move_to([4.55, -3.40, 0])
    show(scene, astage, 0.8, FadeIn(sch))
    ion_t = an.label(ion_tex("Zn", "2+", cfg.ZINC_ION, cfg.FONT["body"]), ORIGIN, RIGHT * 6.85 + UP * 0.81)
    scene.play(an.u.to(astage, 0.45, rate_func=linear), run_time=2.6)          # the heading retires meanwhile
    scene.play(an.u.to(astage, 1.0, rate_func=linear), astage.fade(ion_t, 1.0), astage.fade(metal_t, 1.0),
               astage.fade(sol_t, 1.0), *astage.turn(yaw=0.6), run_time=3.0)
    sink = astage.screen_point(an.electron(0))
    out = Arrow(sink + LEFT * 0.2, sink + LEFT * 2.4, buff=0, color=cfg.ELECTRON, stroke_width=7,
                max_tip_length_to_length_ratio=0.18)
    out_t = txt("2 e⁻ to the wire", cfg.FONT["small"], cfg.ELECTRON).move_to([-3.8, -3.40, 0])
    scene.play(GrowArrow(out), FadeIn(out_t), run_time=0.9)
    play_in(scene, t, 1, Indicate(out, color=cfg.ELECTRON), run_time=0.8)

    # --- 1. anode: where oxidation happens -----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    anode = VGroup(result_label("anode", cfg.OXIDATION, cfg.FONT["section"]),
                   txt("where oxidation happens", cfg.FONT["small"], cfg.OXIDATION)).arrange(DOWN, buff=0.2)
    anode.move_to([4.3, -0.9, 0])
    scene.play(astage.fade(sol_t, 0.0), FadeIn(anode, shift=DOWN * 0.1), run_time=0.8)
    play_in(scene, t, 2, Indicate(anode[0], color=cfg.OXIDATION, scale_factor=1.04), run_time=0.6)

    # --- 2. the copper electrode: Cu²⁺ takes two electrons -----------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, astage, 0.6, FadeOut(VGroup(out, out_t, anode)))
    cstage, ca = interface_stage("Cu", "cathode", at=[-2.55, 0.05, 0], zoom=1.6, yaw=0.45, pitch=0.2)
    cmetal_t = ca.label(txt("copper electrode", cfg.FONT["small"], cfg.COPPER), [-0.9, 1.55, 0], UP * 0.86)
    show(scene, cstage, 0.7)
    scene.play(cstage.fade(cmetal_t, 1.0), run_time=0.4)
    src = cstage.screen_point(ca.electron(0))
    into = Arrow(src + LEFT * 2.4, src + LEFT * 0.2, buff=0, color=cfg.ELECTRON, stroke_width=7,
                 max_tip_length_to_length_ratio=0.18)
    into_t = txt("2 e⁻ from the wire", cfg.FONT["small"], cfg.ELECTRON).move_to([-3.8, -3.40, 0])
    scene.play(GrowArrow(into), FadeIn(into_t), run_time=0.8)
    cu_t = ca.label(ion_tex("Cu", "2+", cfg.COPPER_ION, cfg.FONT["body"]), ORIGIN, RIGHT * 6.85 + UP * 0.81)
    scene.play(cstage.fade(cu_t, 1.0), ca.u.to(cstage, 0.6, rate_func=linear), run_time=2.8)
    cu_atom_t = ca.label(ion_tex("Cu", "", cfg.COPPER, cfg.FONT["body"]), ORIGIN, RIGHT * 6.85 + UP * 0.81)
    scene.play(ca.u.to(cstage, 1.0, rate_func=linear), *stage_swap(cstage, cu_t, cu_atom_t), run_time=2.4)
    neutral = note("copper joins the crystal", cfg.COPPER).move_to([4.34, -1.5, 0])
    play_in(scene, t, 3, FadeIn(neutral), run_time=0.6)

    # --- 3. cathode: where reduction happens ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    cathode = VGroup(result_label("cathode", cfg.REDUCTION, cfg.FONT["section"]),
                     txt("where reduction happens", cfg.FONT["small"], cfg.REDUCTION)).arrange(DOWN, buff=0.2)
    cathode.move_to([4.3, 2.6, 0])
    scene.play(FadeIn(cathode, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 4, Indicate(cathode[0], color=cfg.REDUCTION, scale_factor=1.04), run_time=0.6)

    # --- 4. count as the cell runs: 2 electrons per atom ---------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, cstage, 0.6, FadeOut(VGroup(into, into_t, neutral, cathode, sch)))
    cell, ns = cell_stage(at=[-2.6, -0.35, 0], zoom=0.95, yaw=0.14, pitch=0.24, bulb_height=1.36)
    ns.current.value = 1.0
    a_tag = ns.label(txt("anode", cfg.FONT["small"], cfg.OXIDATION), [CELL.xl, CELL.base, CELL.radius], DOWN * 0.45)
    c_tag = ns.label(txt("cathode", cfg.FONT["small"], cfg.REDUCTION), [CELL.xr, CELL.base, CELL.radius], DOWN * 0.45)
    show(scene, cell, 0.7)
    scene.play(cell.fade(a_tag, 1.0), cell.fade(c_tag, 1.0), run_time=0.5)
    rows = counters([("e⁻ through the wire", cfg.ELECTRON, lambda: R.electrons_moved(ns.progress())),
                     ("zinc atoms gone", cfg.ZINC, lambda: R.finished(ns.progress())),
                     ("copper atoms landed", cfg.COPPER, lambda: R.finished(ns.progress()))], [3.9, 0.8, 0])
    scene.play(FadeIn(rows), run_time=0.6)
    scene.play(ns.progress.to(cell, 1.0, rate_func=linear), run_time=6.5)
    ratio = chip("2 : 1 : 1, every time", cfg.GOLD, cfg.FONT["body"]).next_to(rows, DOWN, buff=0.5)
    play_in(scene, t, 5, FadeIn(ratio, shift=UP * 0.1), run_time=0.6)

    # --- 5. two scales: predict the masses ----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    for number in rows.numbers:
        number.clear_updaters()
    hide(scene, cell, 0.6, FadeOut(rows), FadeOut(ratio))
    k = ValueTracker(0.0)
    zn_scale = Scale(lambda: -S.zn_lost * k.get_value(), cfg.ZINC, "zinc anode", at=[-3.4, -1.6, 0])
    cu_scale = Scale(lambda: S.cu_gained * k.get_value(), cfg.COPPER, "copper cathode", at=[3.4, -1.6, 0])
    scene.play(FadeIn(zn_scale, shift=UP * 0.15), FadeIn(cu_scale, shift=UP * 0.15), run_time=0.8)
    ask = lines(f"{rd.fixed(S.moles, 1)} mol of zinc atoms leaves.", "Same mass on the copper?",
                color=cfg.GOLD, size=cfg.FONT["body"]).move_to([0, 2.65, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.7)
    countdown(scene, [0.0, 0.6, 0], 3)
    beat(scene, t, 6)

    # --- 6. −6.5 g and +6.4 g: same atoms, lighter copper --------------------------------------------------------------------------
    scene.play(FadeOut(ask), k.animate.set_value(1.0), run_time=2.2)
    same = txt("same number of atoms", cfg.FONT["body"], cfg.WHITE).move_to([0, 2.65, 0])
    masses = VGroup(eq(rf"\mathrm{{Zn}}:\ {rd.fixed(pm.MOLAR_MASS['Zn'], 1)}\ \mathrm{{g/mol}}", cfg.FONT["body"],
                       cfg.ZINC),
                    eq(rf"\mathrm{{Cu}}:\ {rd.fixed(pm.MOLAR_MASS['Cu'], 1)}\ \mathrm{{g/mol}}", cfg.FONT["body"],
                       cfg.COPPER)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 1.2, 0])
    scene.play(FadeIn(same, shift=DOWN * 0.1), run_time=0.6)
    scene.play(FadeIn(masses), run_time=0.7)
    lighter = note("a copper atom is slightly lighter", cfg.COPPER).next_to(masses, DOWN, buff=0.35)
    play_in(scene, t, 7, FadeIn(lighter), run_time=0.6)

    # --- 7. the current IS the reaction --------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    for s in (zn_scale, cu_scale):
        s.bar.clear_updaters()
    scene.play(FadeOut(VGroup(zn_scale, cu_scale, same, masses, lighter)), run_time=0.5)
    cell, ns = cell_stage(at=[0.0, -0.45, 0], zoom=0.95, yaw=0.14, pitch=0.24, bulb_height=1.36)
    ns.progress.value = 0.4
    ns.current.value = 0.35
    show(scene, cell, 0.6)
    is_it = result_label("the current is the reaction", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.0, 0])
    scene.play(FadeIn(is_it, shift=DOWN * 0.1), run_time=0.6)
    fast = chip("faster reaction → bigger current", cfg.ELECTRON, cfg.FONT["small"]).scale(0.92).move_to([-4.15, 2.1, 0])
    scene.play(FadeIn(fast), ns.current.to(cell, 1.0), ns.progress.to(cell, 0.85), run_time=1.6)
    flat = chip("reactants used up → battery flat", cfg.MUTED, cfg.FONT["small"]).scale(0.92).move_to([4.15, 2.1, 0])
    scene.play(FadeIn(flat), ns.current.to(cell, 0.0), ns.progress.to(cell, 1.0), run_time=1.8)
    finish(scene, t, cell, drift=0.15)
