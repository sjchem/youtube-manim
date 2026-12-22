"""Scene 06 — Ranking chemical tendencies.

A horizontal volt scale (``SeriesScale``, E° from ``pm.E_STD``): the five couples
arrive left to right — Mg²⁺/Mg −2.37, Zn²⁺/Zn −0.76, H⁺/H₂ 0.00, Cu²⁺/Cu +0.34,
Ag⁺/Ag +0.80 — under the name "the electrochemical series". Every entry is a
reduction: Zn²⁺ + 2e⁻ → Zn, E° = −0.76 V, written beneath. A cyan arrow along
the top: "higher: ions grab electrons more strongly" → "strong oxidizing agents"
at the silver end; a coral arrow at the left: "atoms give electrons away easily"
→ "strong reducing agents". Zinc and copper ringed: copper (higher) cyan,
"cathode · reduced"; zinc coral, "anode · oxidized"; the rule "higher one =
cathode". Prediction: copper with silver — countdown. Silver is ringed cyan
(cathode) and copper turns coral (anode): "roles are relative". Last: a 3D steel
hull cutaway with seawater outside and zinc anodes fixed beneath the keel. A
two-rung ladder shows Fe −0.44 above Zn −0.76. The anodes shrink as the caption
reads "zinc is lower → zinc corrodes, the steel is spared". The final warning
reads "the scale shows direction, not speed".
"""

from manim_scenes.lesson_flow import *


class Scene06Series(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06", "Ranking chemical tendencies")
    E = pm.E_STD

    # --- 0. the electrochemical series ----------------------------------------------------------------------------------
    scale = SeriesScale(pm.SERIES, at=[0, 0.3, 0], width=12.6)
    scene.play(Create(scale.axis), FadeIn(scale.name), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(scale.marks[k], shift=UP * 0.1) for k in pm.SERIES], lag_ratio=0.35), run_time=2.4)
    name = txt("the electrochemical series", cfg.FONT["section"], cfg.VOLTAGE).move_to([0, 3.2, 0])
    play_in(scene, t, 1, FadeIn(name, shift=DOWN * 0.1), run_time=0.8)

    # --- 1. every entry is a reduction --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    reds = txt("every entry: a reduction", cfg.FONT["body"], cfg.REDUCTION).move_to([0, -2.4, 0])
    scene.play(FadeIn(reds), run_time=0.7)
    zn_eq = chem(r"Zn^{2+} + 2e^- -> Zn", cfg.FONT["body"], cfg.WHITE)
    zn_eq[0][4:7].set_color(cfg.ELECTRON)
    zn_val = txt(f"E° = {rd.signed(E['Zn'], 2)} V", cfg.FONT["body"], cfg.VOLTAGE)
    zn_row = VGroup(zn_eq, zn_val).arrange(RIGHT, buff=0.6).move_to([0, -3.3, 0])
    scene.play(Write(zn_eq), Indicate(scale.marks["Zn"], color=cfg.ZINC), run_time=1.4)
    play_in(scene, t, 2, FadeIn(zn_val, shift=LEFT * 0.1), run_time=0.7)

    # --- 2. higher: ions grab electrons more strongly -----------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(reds), FadeOut(zn_row), run_time=0.4)
    scene.play(Indicate(scale.marks["Cu"], color=cfg.COPPER), run_time=0.8)
    scene.play(Indicate(scale.marks["Ag"], color=cfg.SILVER), run_time=0.8)
    grab = Arrow([1.0, -2.45, 0], [6.6, -2.45, 0], buff=0, color=cfg.REDUCTION, stroke_width=7,
                 max_tip_length_to_length_ratio=0.06)
    grab_t = txt("ions grab electrons more strongly", cfg.FONT["small"], cfg.REDUCTION).next_to(grab, UP, buff=0.15)
    scene.play(GrowArrow(grab), FadeIn(grab_t), run_time=1.0)
    oxid = txt("strong oxidizing agents", cfg.FONT["body"], cfg.REDUCTION).move_to([3.8, -3.3, 0])
    play_in(scene, t, 3, FadeIn(oxid, shift=UP * 0.1), run_time=0.7)

    # --- 3. low end: atoms give electrons away easily -------------------------------------------------------------------------
    beat(scene, t, 3)
    give = Arrow([-1.0, -2.45, 0], [-6.6, -2.45, 0], buff=0, color=cfg.OXIDATION, stroke_width=7,
                 max_tip_length_to_length_ratio=0.06)
    give_t = txt("atoms give electrons away easily", cfg.FONT["small"], cfg.OXIDATION).next_to(give, UP, buff=0.15)
    scene.play(GrowArrow(give), FadeIn(give_t), Indicate(scale.marks["Mg"], color=cfg.MAGNESIUM), run_time=1.2)
    redu = txt("strong reducing agents", cfg.FONT["body"], cfg.OXIDATION).move_to([-3.8, -3.3, 0])
    play_in(scene, t, 4, FadeIn(redu, shift=UP * 0.1), run_time=0.7)

    # --- 4. pair zinc with copper: the higher one is the cathode ---------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(grab, grab_t, oxid, give, give_t, redu)), run_time=0.5)
    cu_ring, zn_ring = scale.ring("Cu", cfg.REDUCTION), scale.ring("Zn", cfg.OXIDATION)
    assert pm.cathode_of("Zn", "Cu") == "Cu"
    scene.play(Create(cu_ring), Create(zn_ring), run_time=0.8)
    cu_role = lines("cathode", "reduced", color=cfg.REDUCTION, size=cfg.FONT["small"]).move_to([scale.x_of(E["Cu"]), -2.75, 0])
    zn_role = lines("anode", "oxidized", color=cfg.OXIDATION, size=cfg.FONT["small"]).move_to([scale.x_of(E["Zn"]), -2.75, 0])
    scene.play(FadeIn(cu_role, shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(zn_role, shift=UP * 0.1), run_time=0.6)
    rule = chip("the higher one is the cathode", cfg.GOLD, cfg.FONT["body"]).move_to([0, 3.2, 0])
    play_in(scene, t, 5, fade_through(name, rule), run_time=0.8)

    # --- 5. predict: copper with silver ----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(cu_ring, zn_ring, cu_role, zn_role)), run_time=0.4)
    ask = lines("copper with silver:", "is copper still the cathode?", color=cfg.GOLD, size=cfg.FONT["body"])
    ask.move_to([-2.0, -2.85, 0])
    scene.play(FadeIn(ask), run_time=0.6)
    countdown(scene, [3.6, -2.85, 0], 3)

    # --- 6. no: now copper is the lower one, the anode -------------------------------------------------------------------------
    beat(scene, t, 6)
    assert pm.anode_of("Cu", "Ag") == "Cu"
    ag_ring, cu_ring2 = scale.ring("Ag", cfg.REDUCTION), scale.ring("Cu", cfg.OXIDATION)
    scene.play(FadeOut(ask), Create(ag_ring), Create(cu_ring2), run_time=0.8)
    ag_role = lines("cathode", "reduced", color=cfg.REDUCTION, size=cfg.FONT["small"]).move_to([scale.x_of(E["Ag"]), -2.75, 0])
    cu_role2 = lines("anode", "oxidized", color=cfg.OXIDATION, size=cfg.FONT["small"]).move_to([scale.x_of(E["Cu"]) - 0.6, -2.75, 0])
    scene.play(FadeIn(ag_role), FadeIn(cu_role2), run_time=0.6)
    relative = result_label("roles are relative", cfg.GOLD, cfg.FONT["section"]).move_to([-3.4, -2.9, 0])
    play_in(scene, t, 7, FadeIn(relative, shift=UP * 0.1), run_time=0.7)

    # --- 7. zinc blocks on a steel hull --------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(FadeOut(VGroup(scale, *scale.marks.values(), ag_ring, cu_ring2, ag_role, cu_role2, relative, rule)),
               run_time=0.6)
    dock = Stage(at=[-2.65, -0.63, 0], yaw=.23, pitch=.31, distance=20)
    # The front plane exposes the steel shell. Seawater fills the space
    # outside the immersed hull profile up to the waterline.
    front, back = 1.20, -1.42
    outer = [(-3.48, 1.30), (-3.10, 0), (-2.62, -.81), (-1.68, -1.34),
             (-1.22, -1.46), (1.22, -1.46), (1.68, -1.34), (2.62, -.81),
             (3.10, 0), (3.48, 1.30)]
    inner = [(x * .915, y if y == 1.30 else y + .22) for x, y in outer]
    cut_edge = Face([(*point, front) for point in outer + inner[::-1]],
                    "#A9BBC7", opacity=1, edge_opacity=.68)
    cut_edge.bias = .28
    backing = Face([(*point, back) for point in outer], "#233747", opacity=1, edge_opacity=.32)
    shell = []
    for profile, colors in (
        (outer, ("#3B4D5C", "#546976", "#435966")),
        (inner, ("#697D89", "#39515F", "#2B4353")),
    ):
        for (x0, y0), (x1, y1) in zip(profile, profile[1:]):
            color = colors[0] if x1 <= 0 else colors[1] if x0 >= 0 else colors[2]
            shell.append(Face([(x0, y0, back), (x1, y1, back),
                               (x1, y1, front), (x0, y0, front)],
                              color, opacity=1, edge_opacity=.28))
    water_width = 4.12
    wet_profile = [(-water_width, 0), *outer[1:-1], (water_width, 0),
                   (water_width, -1.97), (-water_width, -1.97)]
    water_section = Face([(*point, front) for point in wet_profile], "#226C9D",
                         opacity=.37, edge_opacity=0)
    water_surface = [
        Face([(sign * 3.10, 0, front), (sign * water_width, 0, front),
              (sign * water_width, 0, back), (sign * 3.10, 0, back)],
             "#5CAFD0", opacity=.28, edge_opacity=.58)
        for sign in (-1, 1)
    ]
    blocks = []
    keel_height = outer[4][1]
    for x in (-.77, .77):
        block = Block([x, keel_height - .17, 1.08], (.72, .34, .54), "#A4B7C7", edge="#D5E6EF")
        block.centre = lambda x=x, block=block: [x, keel_height - block.half[1], 1.08]
        block.bias = .74
        block.presence = 0.0
        blocks.append(block)
    dock.add_body(backing, *shell, *water_surface, water_section, cut_edge, *blocks)
    hull_t = txt("steel hull cross section", cfg.FONT["small"], cfg.WHITE).move_to([-2.65, 1.51, 0])
    blocks_t = txt("sacrificial zinc", cfg.FONT["small"], cfg.ZINC).move_to([-2.6, -3.46, 0])
    show(scene, dock, 1.0, FadeIn(hull_t))
    scene.play(*part_fade(dock, blocks, 1.0), FadeIn(blocks_t), run_time=0.6)
    ladder = PotentialLadder([("Fe", r"\mathrm{Fe^{2+}/Fe}", E["Fe"], cfg.IRON), ("Zn", r"\mathrm{Zn^{2+}/Zn}", E["Zn"], cfg.ZINC)],
                             lo=-0.95, hi=-0.25, height=3.4, at=[3.9, 0.2, 0], bar=1.3)
    for row in ladder.bars.values():
        row.label.set_color(cfg.WHITE).scale(0.85).next_to(row.line, RIGHT, buff=0.2)
    scene.play(FadeIn(ladder.axis), FadeIn(ladder.name), *[FadeIn(r) for r in ladder.bars.values()], run_time=0.9)
    assert E["Zn"] < E["Fe"]
    lower = lines("zinc is lower:", "zinc corrodes,", "the steel is spared", color=cfg.OXIDATION, size=cfg.FONT["small"])
    lower.move_to([4.4, -2.55, 0])
    scene.play(FadeIn(lower), run_time=0.7)
    scene.play(*[dock.tween(lambda b=b: b.half, lambda v, b=b: setattr(b, "half", v),
                            b.half * np.array([.55, .82, 1.0]), mode="vector") for b in blocks],
               *dock.turn(yaw=.32), run_time=2.6)
    warn = chip("the scale shows direction, not speed", cfg.RED, cfg.FONT["body"]).move_to([-2.4, 2.5, 0])
    scene.play(FadeIn(warn, shift=DOWN * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(warn.label, color=cfg.WHITE, scale_factor=1.03, rate_func=there_and_back)])
