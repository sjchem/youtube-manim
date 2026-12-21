"""Scene 16 — A battery in one line.

The 3D Daniell cell (``cell_stage``) sits in the upper half. Under it the cell
notation builds piece by piece, each piece lighting the part it names: Zn(s)
(the zinc plate), a single bar (the metal | solution boundary), Zn²⁺(aq) (the
left solution), the double bar ‖ (the salt bridge), Cu²⁺(aq) (the right
solution), a bar, Cu(s) (the copper plate). Labels "anode · left" and
"cathode · right", and a gold arrow under the line: "read left → right:
follow the electrons". Challenge screen: Mg(s) | Mg²⁺(aq) ‖ Ag⁺(aq) | Ag(s),
"Which metal is the anode? Which way do electrons flow?" with "pause and try"
and a five-second countdown. Answer: Mg tagged "anode: oxidized", a gold
arrow Mg → Ag; a potential ladder (``PotentialLadder``) with Ag⁺|Ag at
+0.80 V and Mg²⁺|Mg at −2.37 V (``pm.E_STD``), the gap 3.17 V
(``pm.CHALLENGE``), and E°cell = 0.80 − (−2.37) = 3.17 V, boxed.
"""

from manim_scenes.lesson_flow import *


class Scene16Notation(Scene):
    def construct(self) -> None:
        play_scene(self)


def notation(anode: str, anode_ion: str, cathode_ion: str, cathode: str, size: int = 64) -> MathTex:
    """Anode | anode ion ‖ cathode ion | cathode, as seven MathTex parts."""
    return eq([rf"\mathrm{{{anode}}}(s)", r"\,|\,", rf"\mathrm{{{anode_ion}}}(aq)", r"\,\|\,",
               rf"\mathrm{{{cathode_ion}}}(aq)", r"\,|\,", rf"\mathrm{{{cathode}}}(s)"], size, cfg.WHITE)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "A battery in one line")
    C = pm.CHALLENGE

    # --- 0. the whole cell ... in one line ------------------------------------------------------------------------------------
    cell, ns = cell_stage(at=[0.0, 0.57, 0], zoom=0.82, yaw=0.14, pitch=0.24, bulb_height=1.24)
    ns.current.value = 1.0
    show(scene, cell, 0.8)
    line = notation("Zn", "Zn^{2+}", "Cu^{2+}", "Cu")
    fit_width(line, 11.0)
    line.move_to([0, -2.45, 0])
    colors = [cfg.ZINC, cfg.WHITE, cfg.ZINC_ION, cfg.BRIDGE, cfg.COPPER_ION, cfg.WHITE, cfg.COPPER]
    for part, c in zip(line, colors):
        part.set_color(c)
    slow = note("two beakers, a wire, a bridge … every time?", cfg.MUTED).move_to([0, -2.62, 0])
    scene.play(FadeIn(slow), run_time=0.6)
    play_in(scene, t, 1, FadeOut(slow), run_time=0.5)

    # --- 1. Zn(s) | Zn²⁺(aq): the anode, on the left ----------------------------------------------------------------------------
    beat(scene, t, 1)
    targets = {0: [ns.zn_x, CELL.e_bottom + 0.4, CELL.e_z], 2: [CELL.xl + 0.55, CELL.base + 0.6, 0.6],
               3: [0.0, CELL.b_top, CELL.b_z], 4: [CELL.xr - 0.55, CELL.base + 0.6, 0.6],
               6: [ns.cu_x, CELL.e_bottom + 0.4, CELL.e_z]}

    def link(i: int, color: str) -> Line:
        return DashedLine(line[i].get_top() + UP * 0.08, cell.screen_point(np.array(targets[i])), color=color,
                          stroke_width=3, dash_length=0.1)

    scene.play(Write(line[0]), run_time=0.6)
    l0 = link(0, cfg.ZINC)
    scene.play(Create(l0), run_time=0.5)
    scene.play(Write(line[1]), run_time=0.4)
    bound = note("| = boundary between phases", cfg.WHITE).move_to([4.2, -3.15, 0])
    scene.play(FadeIn(bound), run_time=0.4)
    scene.play(Write(line[2]), run_time=0.6)
    l2 = link(2, cfg.ZINC_ION)
    anode_t = txt("anode · left", cfg.FONT["small"], cfg.OXIDATION).next_to(line, DOWN, buff=0.35).align_to(line, LEFT)
    scene.play(Create(l2), run_time=0.5)
    play_in(scene, t, 2, FadeIn(anode_t), FadeOut(bound), run_time=0.5)

    # --- 2. ‖ = the salt bridge -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(Write(line[3]), run_time=0.5)
    l3 = link(3, cfg.BRIDGE)
    bridge_t = txt("‖ = salt bridge", cfg.FONT["small"], cfg.BRIDGE).next_to(line[3], DOWN, buff=0.35)
    scene.play(Create(l3), FadeIn(bridge_t), run_time=0.6)
    play_in(scene, t, 3, Indicate(line[3], color=cfg.BRIDGE, scale_factor=1.3), run_time=0.8)

    # --- 3. Cu²⁺(aq) | Cu(s): the cathode, on the right ----------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(Write(line[4]), run_time=0.6)
    l4 = link(4, cfg.COPPER_ION)
    scene.play(Create(l4), Write(line[5]), run_time=0.6)
    scene.play(Write(line[6]), run_time=0.5)
    l6 = link(6, cfg.COPPER)
    cathode_t = txt("cathode · right", cfg.FONT["small"], cfg.REDUCTION).next_to(line, DOWN, buff=0.35).align_to(line, RIGHT)
    scene.play(Create(l6), FadeIn(cathode_t), run_time=0.6)
    follow = Arrow(line.get_left() + UP * 0.75 + RIGHT * 0.2, line.get_right() + UP * 0.75 + LEFT * 0.2, buff=0,
                   color=cfg.ELECTRON, stroke_width=6, max_tip_length_to_length_ratio=0.04)
    play_in(scene, t, 4, FadeOut(VGroup(l0, l2, l3, l4, l6)), GrowArrow(follow), run_time=0.8)

    # --- 4. your turn: Mg | Mg²⁺ ‖ Ag⁺ | Ag -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, cell, 0.6, FadeOut(VGroup(line, anode_t, bridge_t, cathode_t, follow)))
    challenge = notation("Mg", "Mg^{2+}", "Ag^{+}", "Ag")
    fit_width(challenge, 11.5)
    challenge.move_to([0, 1.75, 0])
    challenge[0].set_color(cfg.SILVER)
    challenge[6].set_color(cfg.SILVER)
    challenge[3].set_color(cfg.BRIDGE)
    turn = result_label("your turn", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.35, 0])
    scene.play(FadeIn(turn), run_time=0.4)
    scene.play(Write(challenge), run_time=1.0)
    qs = VGroup(txt("Which metal is the anode?", cfg.FONT["body"], cfg.WHITE),
                txt("Which way do electrons flow?", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.3).move_to([0, 0.2, 0])
    scene.play(FadeIn(qs, shift=UP * 0.1), run_time=0.7)
    pause = note("pause and try", cfg.GOLD).move_to([0, -1.05, 0])
    scene.play(FadeIn(pause), run_time=0.4)
    countdown(scene, [0.0, -2.0, 0], 5)
    beat(scene, t, 5)

    # --- 5. Mg is the anode; Mg → Ag; 3.17 V ------------------------------------------------------------------------------------
    scene.play(FadeOut(qs), FadeOut(pause), FadeOut(turn), run_time=0.3)
    scene.play(challenge.animate.scale(0.78).move_to([0, 2.85, 0]), run_time=0.5)
    flow = Arrow([-4.2, 2.05, 0], [4.2, 2.05, 0], buff=0, color=cfg.ELECTRON, stroke_width=6,
                 max_tip_length_to_length_ratio=0.05)
    mg_t = txt("Mg: anode, oxidized", cfg.FONT["small"], cfg.OXIDATION).move_to([-3.4, 1.5, 0])
    flow_t = txt("e⁻: magnesium → silver", cfg.FONT["small"], cfg.ELECTRON).move_to([3.4, 1.55, 0])
    scene.play(FadeIn(mg_t), run_time=0.5)
    scene.play(GrowArrow(flow), FadeIn(flow_t), run_time=0.7)
    ladder = PotentialLadder([("Ag", r"\mathrm{Ag^{+}|Ag}", C.e_cathode, cfg.SILVER),
                              ("Mg", r"\mathrm{Mg^{2+}|Mg}", C.e_anode, cfg.SILVER)],
                             lo=-2.6, hi=1.0, height=3.0, at=[2.9, -1.6, 0], bar=1.4)
    gap = ladder.gap("Ag", "Mg", x=0.9)
    scene.play(FadeIn(ladder), *[FadeIn(r) for r in ladder.bars.values()], run_time=0.8)
    scene.play(GrowFromCenter(gap.arrow), FadeIn(gap.label), run_time=0.7)
    calc = eq(rf"E^\circ_\mathrm{{cell}} = {rd.fixed(C.e_cathode, 2)} - ({rd.signed_tex(C.e_anode, 2)}) = "
              rf"{rd.fixed(C.e_cell, 2)}\ \mathrm{{V}}", cfg.FONT["body"], cfg.WHITE).move_to([-3.2, -1.5, 0])
    scene.play(Write(calc), run_time=1.0)
    scene.play(Create(boxed(calc, cfg.VOLTAGE)), run_time=0.5)
    finish(scene, t, fill=lambda left: [Indicate(gap.label, color=cfg.VOLTAGE, scale_factor=1.08)])
