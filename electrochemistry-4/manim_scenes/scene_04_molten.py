"""Scene 04 — Splitting table salt.

A projected 3D rock-salt block (``melt_stage``): small green Na⁺ and large
purple Cl⁻ in a 4 × 3 × 3 lattice, turning slowly; tags "Na⁺", "Cl⁻".
"solid: ions locked in place". A hot chip "above 801 °C" (``em.MOLTEN``) and
the lattice melts: it swells, the sites scatter and every ion wanders —
"molten: ions free to move".

A molten-salt cutaway (``ElectroCell``, orange glow, graphite anode, steel
cathode): the supply switches on, electrons flow, Na⁺ drift right and Cl⁻
left. At the cathode a silver layer of liquid sodium builds; chip
"Na⁺ + e⁻ → Na". At the anode pale green-gold chlorine bubbles rise; chip
"2Cl⁻ → Cl₂ + 2e⁻".

Balancing, one block at a time: the two half-equations stacked; the sodium
line doubles (×2) to 2Na⁺ + 2e⁻ → 2Na; the two 2e⁻ are struck out; the
overall 2NaCl(l) → 2Na(l) + Cl₂(g) arrives boxed. Last: "Downs cell: how
sodium metal is made" and the note "industrial process: sodium and chlorine
are hazardous".
"""

from manim_scenes.lesson_flow import *


class Scene04Molten(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "Splitting table salt")
    M = em.MOLTEN

    # --- 0. a salt crystal -----------------------------------------------------------------------------------------------------
    salt, ns = melt_stage(at=[0, -0.3, 0], zoom=1.55, yaw=0.62, pitch=0.32)
    show(scene, salt, 1.0)
    na_t = ns.label(chem(r"Na^{+}", cfg.FONT["body"], cfg.CATION), ns.sites[0], LEFT * 1.0 + DOWN * 0.2)
    cl_t = ns.label(chem(r"Cl^{-}", cfg.FONT["body"], cfg.ANION), ns.sites[-1], RIGHT * 1.0 + UP * 0.2)
    scene.play(salt.fade(na_t, 1.0), salt.fade(cl_t, 1.0), run_time=0.7)
    play_in(scene, t, 1, *salt.turn(yaw=0.9), run_time=3.5)

    # --- 1. solid: locked; melt it: free ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    locked = txt("solid: ions locked in place", cfg.FONT["body"], cfg.WHITE).move_to([0, -3.3, 0])
    scene.play(FadeIn(locked), salt.fade(na_t, 0.0), salt.fade(cl_t, 0.0), run_time=0.6)
    scene.wait(2.6)
    hot = chip(f"above {M.melt_c} °C", cfg.HEAT, cfg.FONT["body"]).move_to([0, 3.25, 0])
    scene.play(FadeOut(locked), FadeIn(hot, shift=DOWN * 0.1), run_time=0.6)
    scene.play(ns.melt.to(salt, 1.0), *salt.turn(yaw=1.15), run_time=4.0, rate_func=smooth)
    free = txt("molten: ions free to move", cfg.FONT["body"], cfg.HEAT).move_to([0, -3.3, 0])
    play_in(scene, t, 2, FadeIn(free), run_time=0.6)

    # --- 2. the cathode: Na⁺ + e⁻ → Na ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, salt, 0.6, FadeOut(VGroup(hot, free)))
    cell = ElectroCell(at=[0, -0.75, 0], w=8.6, h=3.5, liquid="#E8742A", liquid_opacity=0.2, anode="#3A3F45",
                       cathode=cfg.STEEL, ions=((cfg.CATION, 1, 9), (cfg.ANION, -1, 9)), gas_a=cfg.CHLORINE,
                       coat_color=cfg.SODIUM_METAL, label_supply="DC")
    cell.presence.set_value(0.0)
    scene.add(cell)
    scene.play(cell.present(1.0), run_time=0.7)
    labels = VGroup(txt("anode (+)", cfg.FONT["small"], cfg.OXIDATION).next_to(cell.anode_top(), LEFT, buff=0.3),
                    txt("cathode (−)", cfg.FONT["small"], cfg.REDUCTION).next_to(cell.cathode_top(), RIGHT, buff=0.3))
    scene.play(FadeIn(labels), cell.flow.animate.set_value(1.0), cell.drift.animate.set_value(1.0), run_time=1.0)
    na_eq = chem(r"Na^{+} + e^{-} -> Na", cfg.FONT["body"], cfg.WHITE).move_to([3.6, 3.25, 0])
    na_eq[0][4:6].set_color(cfg.ELECTRON)
    scene.play(FadeIn(na_eq, shift=DOWN * 0.1), cell.coat.animate.set_value(0.16), run_time=2.0)
    pool = lines("liquid", "sodium", color=cfg.SODIUM_METAL, size=cfg.FONT["small"]).move_to([5.75, -1.2, 0])
    play_in(scene, t, 3, FadeIn(pool), cell.coat.animate.set_value(0.24), run_time=2.0)

    # --- 3. the anode: 2Cl⁻ → Cl₂ + 2e⁻ ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(cell.bubbles_a.animate.set_value(1.0), run_time=1.0)
    cl_eq = chem(r"2Cl^{-} -> Cl_2 + 2e^{-}", cfg.FONT["body"], cfg.WHITE).move_to([-3.6, 3.25, 0])
    cl_eq[0][-3:].set_color(cfg.ELECTRON)
    scene.play(FadeIn(cl_eq, shift=DOWN * 0.1), run_time=0.7)
    gas = lines("chlorine", "gas", color=cfg.CHLORINE, size=cfg.FONT["small"]).move_to([-5.75, -1.2, 0])
    scene.wait(2.0)
    play_in(scene, t, 4, FadeIn(gas), run_time=0.6)

    # --- 4. balance the electrons ------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    na1 = eq([r"\mathrm{Na^+}", "+", r"e^-", r"\longrightarrow", r"\mathrm{Na}"], cfg.FONT["section"], cfg.WHITE)
    na1[2].set_color(cfg.ELECTRON)
    cl1 = eq([r"2\,\mathrm{Cl^-}", r"\longrightarrow", r"\mathrm{Cl_2}", "+", r"2e^-"], cfg.FONT["section"], cfg.WHITE)
    cl1[4].set_color(cfg.ELECTRON)
    na1.move_to([0, 1.6, 0])
    cl1.move_to([0, 0.1, 0])
    scene.play(FadeIn(na1), FadeIn(cl1), run_time=0.8)
    times = txt(f"× {M.factor}", cfg.FONT["section"], cfg.GOLD).next_to(na1, LEFT, buff=0.6)
    scene.play(FadeIn(times, shift=RIGHT * 0.1), run_time=0.5)
    na2 = eq([rf"{M.factor}\,\mathrm{{Na^+}}", "+", rf"{M.factor}e^-", r"\longrightarrow", rf"{M.factor}\,\mathrm{{Na}}"],
             cfg.FONT["section"], cfg.WHITE).move_to(na1)
    na2[2].set_color(cfg.ELECTRON)
    scene.play(TransformMatchingTex(na1, na2), FadeOut(times), run_time=1.0)
    scene.wait(1.0)
    cuts = VGroup(cancel(na2[2]), cancel(cl1[4]))
    same = txt("two given, two taken", cfg.FONT["body"], cfg.ELECTRON).move_to([0, -1.4, 0])
    scene.play(Create(cuts[0]), Create(cuts[1]), FadeIn(same), run_time=0.9)
    play_in(scene, t, 5, Indicate(same, color=cfg.GOLD, scale_factor=1.05), run_time=0.9)

    # --- 5. the overall reaction; the Downs cell ------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(na2, cl1, cuts, same)), run_time=0.5)
    overall = eq(r"2\,\mathrm{NaCl(l)} \longrightarrow 2\,\mathrm{Na(l)} + \mathrm{Cl_2(g)}", cfg.FONT["title"], cfg.WHITE)
    box = boxed(overall, cfg.RESULT).move_to([0, 1.0, 0])
    scene.play(FadeIn(box, scale=1.04), run_time=0.9)
    downs = txt("Downs cell: how sodium metal is made", cfg.FONT["body"], cfg.GOLD).move_to([0, -1.0, 0])
    scene.wait(1.4)
    scene.play(FadeIn(downs, shift=UP * 0.1), run_time=0.7)
    safe = note("industrial process: molten sodium and chlorine are hazardous", cfg.MUTED, cfg.FONT["tiny"])
    safe.move_to([0, -3.35, 0])
    scene.play(FadeIn(safe), run_time=0.5)
    finish(scene, t, fill=lambda s: [Indicate(overall, color=cfg.GREEN, scale_factor=1.03)])
