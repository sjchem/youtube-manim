"""Scene 10 — How a gas pushes the world. The hero cylinder with one load
block: warm arrows under the piston (molecules striking it: the gas
pressure), periwinkle arrows above it (the atmosphere and the weight: the
external pressure p_ext). The rule appears beside it, painted by quantity:
w = −p_ext ΔV. The piston rises (expansion: ΔV > 0, w < 0, energy leaves)
and falls (compression: ΔV < 0, w > 0). "Which pressure?" — p_ext glows and a
"p_gas" chip is struck out. Worked example (``STEADY``): the piston rises
from 1 L to 3 L against a steady 1 bar with a live V readout; ΔV = 2 L. On
its own screen: 1 bar·L = 100 J, then w = −(1 bar)(2 L) = −200 J, boxed.
Last, a p–V graph: the external pressure line at 1 bar and the blue
rectangle under it from 1 L to 3 L — the work is an area, 200 J.
"""

from manim_scenes.lesson_flow import *

S = pm.STEADY
RULE = ["w", "=", "-", r"p_{\mathrm{ext}}", r"\Delta V"]
RULE_COLORS = {0: cfg.WORK, 3: cfg.PEXT, 4: cfg.VOLUME}


class Scene10PVWork(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "How a gas pushes the world")

    # --- 0. molecules strike the piston: gas pressure ------------------------------------------------------------
    stage, cyl = cylinder_stage(at=[-3.8, -1.1, 0], zoom=1.15, yaw=0.35, pitch=0.28, litres=1.8, loads=1,
                                glass_top=height_of(3.2) + PISTON_T)
    ups = [Vector(lambda x=x: np.array([x, cyl.h() - 0.95, 0.4]), lambda x=x: np.array([x, cyl.h() - 0.12, 0.4]),
                  cfg.WARM_GAS, width=0.08, tip=0.22) for x in (-0.7, 0.0, 0.7)]
    downs = [Vector(lambda x=x: cyl.piston_top() + np.array([x, 1.55, 0.4]),
                    lambda x=x: cyl.piston_top() + np.array([x, 0.62, 0.4]), cfg.PEXT, width=0.08, tip=0.22)
             for x in (-0.95, 0.95)]
    hidden(*ups, *downs)
    stage.add_overlay(*ups, *downs)
    show(scene, stage, 0.8)
    scene.play(*[stage.fade(v, 1.0) for v in ups], run_time=0.8)
    gas_p = chip("gas pressure", cfg.WARM_GAS, cfg.FONT["body"]).move_to([3.6, -1.4, 0])
    play_in(scene, t, 1, FadeIn(gas_p, shift=LEFT * 0.1), run_time=0.6)

    # --- 1. the atmosphere and the weight push back: external pressure ---------------------------------------------
    beat(scene, t, 1)
    scene.play(*[stage.fade(v, 1.0) for v in downs], run_time=0.8)
    ext = VGroup(txt("external pressure", cfg.FONT["body"], cfg.PEXT), eq(r"p_{\mathrm{ext}}", cfg.FONT["title"], cfg.PEXT))
    ext.arrange(RIGHT, buff=0.3).move_to([3.6, 2.4, 0])
    fit_width(ext, 6.8)
    play_in(scene, t, 2, FadeIn(ext, shift=DOWN * 0.1), run_time=0.7)

    # --- 2. the rule -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(gas_p), FadeOut(ext), run_time=0.4)
    rule = paint(eq(RULE, cfg.FONT["hero"]), RULE_COLORS).move_to([3.6, 1.0, 0])
    scene.play(Write(rule), run_time=1.6)
    play_in(scene, t, 3, Indicate(rule, color=cfg.WHITE, scale_factor=1.04), run_time=1.0)

    # --- 3. expansion: w < 0; compression: w > 0 ---------------------------------------------------------------------
    beat(scene, t, 3)
    expand = VGroup(txt("expand", cfg.FONT["body"], cfg.WHITE), eq(r"\Delta V>0\ \Rightarrow\ w<0", cfg.FONT["body"],
                                                                     cfg.WORK)).arrange(RIGHT, buff=0.3)
    compress = VGroup(txt("compress", cfg.FONT["body"], cfg.WHITE), eq(r"\Delta V<0\ \Rightarrow\ w>0", cfg.FONT["body"],
                                                                         cfg.WORK)).arrange(RIGHT, buff=0.3)
    cases = VGroup(expand, compress).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([3.6, -1.3, 0])
    fit_width(cases, 7.2)
    scene.play(FadeIn(expand, shift=LEFT * 0.1), cyl.to_litres(2.6), run_time=1.8)
    scene.wait(1.6)
    play_in(scene, t, 4, FadeIn(compress, shift=LEFT * 0.1), cyl.to_litres(1.6), run_time=1.8)

    # --- 4. which pressure? the external one -------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(cases), run_time=0.4)
    look = glow_frame(rule[3], cfg.PEXT, buff=0.12)
    scene.play(Create(look), *[stage.fade(v, 0.25) for v in ups], run_time=0.8)
    not_gas = eq_chip(r"p_{\mathrm{gas}}", cfg.WARM_GAS, cfg.FONT["body"]).move_to([3.6, -1.2, 0])
    scene.play(FadeIn(not_gas), run_time=0.5)
    play_in(scene, t, 5, Create(strike(not_gas)), run_time=0.5)

    # --- 5. example: 1 L → 3 L against a steady 1 bar ----------------------------------------------------------------
    beat(scene, t, 5)
    gone = [m for m in scene.mobjects if m is not stage and not getattr(m, "_is_project_background", False)]
    hide(scene, stage, 0.6, *[FadeOut(m) for m in gone])
    stage2, ex = cylinder_stage(at=[-3.8, -1.3, 0], zoom=1.05, yaw=0.35, pitch=0.28, litres=S.v1, loads=1,
                                glass_top=height_of(S.v2) + PISTON_T + 0.1)
    show(scene, stage2, 0.6)
    bar = eq(rf"p_{{\mathrm{{ext}}}}={fx(S.p_ext_bar)}\,\mathrm{{bar}}", cfg.FONT["section"], cfg.PEXT).move_to([3.6, 2.4, 0])
    vol = readout("V", lambda: ex.litres, 1, "L", cfg.VOLUME, size=52).move_to([3.4, 1.0, 0])
    scene.play(FadeIn(bar), FadeIn(vol), run_time=0.7)
    scene.play(ex.to_litres(S.v2), run_time=3.2)
    dv = eq(rf"\Delta V={fx(S.dv)}\,\mathrm{{L}}", cfg.FONT["title"], cfg.VOLUME).move_to([3.6, -0.6, 0])
    play_in(scene, t, 6, FadeIn(dv, shift=UP * 0.1), run_time=0.7)

    # --- 6. the arithmetic, on its own screen -----------------------------------------------------------------------
    beat(scene, t, 6)
    vol.clear_updaters()
    hide(scene, stage2, 0.5, FadeOut(bar), FadeOut(vol), FadeOut(dv))
    conv = eq(rf"1\,\mathrm{{bar\,L}}={fx(pm.BAR_LITRE_J)}\,\mathrm{{J}}", cfg.FONT["title"], cfg.WHITE).move_to([0, 1.6, 0])
    calc = eq([r"w", "=", rf"-({fx(S.p_ext_bar)}\,\mathrm{{bar}})", rf"({fx(S.dv)}\,\mathrm{{L}})",
               rf"={rd.joules_tex(S.w)}"], cfg.FONT["title"]).move_to([0, -0.2, 0])
    paint(calc, {0: cfg.WORK, 2: cfg.PEXT, 3: cfg.VOLUME, 4: cfg.WORK})
    scene.play(FadeIn(conv, shift=DOWN * 0.1), run_time=0.7)
    scene.wait(1.8)
    scene.play(Write(calc), run_time=1.6)
    box = glow_frame(calc, cfg.RESULT, buff=0.2)
    play_in(scene, t, 7, Create(box), run_time=0.6)

    # --- 7. the work is an area on a p–V graph -----------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    g = PVGraph(at=[-1.6, -0.3, 0], x_length=7.0, y_length=5.2, p_max=2.0, p_ticks=(1,))
    line = DashedLine(g.c2p(0.3, S.p_ext_bar), g.c2p(3.4, S.p_ext_bar), color=cfg.PEXT, stroke_width=4)
    area = g.rect_area(S.p_ext_bar, S.v1, S.v2)
    scene.play(Create(g.axes), run_time=0.8)
    scene.play(Create(line), run_time=0.6)
    scene.play(FadeIn(area), run_time=0.8)
    lab = eq(rf"\text{{area}}={fx(S.work_out)}\,\mathrm{{J}}", cfg.FONT["section"], cfg.WORK).move_to([4.6, 1.2, 0])
    meaning = VGroup(txt("pressure", cfg.FONT["body"], cfg.PEXT), txt("× how far V changes", cfg.FONT["body"], cfg.VOLUME))
    meaning.arrange(DOWN, buff=0.2).move_to([4.6, -0.6, 0])
    scene.play(FadeIn(lab, shift=LEFT * 0.1), run_time=0.6)
    scene.play(FadeIn(meaning, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(area, color=cfg.WORK, scale_factor=1.0)])
