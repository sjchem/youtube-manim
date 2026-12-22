"""Scene 04 — The electrical double layer.

A schematic cross-section (``DoubleLayerView``, 2 screen units per nanometre,
"schematic"): zinc metal on the left, solution on the right, a "1 nm" scale bar.
Five − marks light along the metal surface ("extra electrons"); the waters
nearest the surface turn their hydrogens toward it; five cations slide in to
form the compact layer (gold band, "compact layer · a molecule or two thick");
seven more cations drift in and thin out with distance (``model.excess``, an
exponential), shaded as the diffuse layer. The two bands are named together,
"electrical double layer" (boxed). Under it the ``PotentialProfile`` draws φ(x)
from the model: flat in the metal, a steep straight fall across the compact
layer, an exponential tail to "bulk = 0"; chips "≈ 0.1 V over 0.3 nm" and
"≈ 3 × 10⁸ V/m" (``pm.DOUBLE_LAYER.field``). Copper's profile
(``pm.DOUBLE_LAYER_CU``, a smaller step) is drawn beside zinc's: "a different
metal, a different step". Last: two chips — "how strongly atoms prefer being
ions" and "the charge separation it creates" — and a supercapacitor sketch
(two carbon plates, each lined with its own double layer): "stores energy in
the double layer · charges in seconds".
"""

from manim_scenes.lesson_flow import *


class Scene04DoubleLayer(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "The electrical double layer")
    M = pm.DOUBLE_LAYER

    # --- 0. the last billionth of a metre --------------------------------------------------------------------------------
    view = DoubleLayerView([0, 1.6, 0], model=M, width=12.4, height=3.0, per_nm=2.0)
    metal_t = txt("zinc metal", cfg.FONT["small"], cfg.ZINC).move_to([view.left + 1.1, 3.4, 0])
    sol_t = txt("solution", cfg.FONT["small"], cfg.WATER_O).move_to([2.2, 3.4, 0])
    one_nm = view.x_of(1.0) - view.x_of(0.0)              # the drawing's own scale: 1 nm
    rule = Line([view.right - 0.4 - one_nm, -0.15, 0], [view.right - 0.4, -0.15, 0], stroke_color=cfg.WHITE,
                stroke_width=5)
    bar = VGroup(rule, txt("1 nm", cfg.FONT["tiny"], cfg.WHITE).next_to(rule, LEFT, buff=0.25))
    sch = note("schematic").move_to([view.left + 1.1, -0.2, 0])
    scene.play(FadeIn(view), FadeIn(sch), run_time=1.2)
    scene.wait(1.6)
    scene.play(FadeIn(metal_t), FadeIn(sol_t), FadeIn(bar), run_time=0.7)
    play_in(scene, t, 1, Indicate(bar[0], color=cfg.WHITE), run_time=0.8)

    # --- 1. surface electrons, waters turn, the compact layer forms --------------------------------------------------------
    beat(scene, t, 1)
    extra = txt("extra electrons", cfg.FONT["small"], cfg.MINUS).move_to([view.left + 1.1, 3.4, 0])
    scene.play(view.charge.to(view, 1.0), FadeOut(metal_t), run_time=1.0)
    scene.play(FadeIn(extra), run_time=0.5)
    turn = txt("waters turn to face it", cfg.FONT["small"], cfg.WATER_O).move_to([2.2, 3.4, 0])
    scene.play(FadeOut(sol_t), run_time=0.3)
    scene.play(view.orient.to(view, 1.0), FadeIn(turn), run_time=2.4)
    scene.wait(0.8)
    scene.play(FadeOut(turn), FadeOut(extra), view.gather.to(view, 1.0), run_time=2.6)
    cx = view.x_of(M.compact / 2)
    compact_t = txt("compact layer", cfg.FONT["small"], cfg.GOLD).move_to([cx - 0.75, 3.4, 0])
    thick = note("a molecule or two thick", cfg.GOLD, cfg.FONT["tiny"]).move_to([cx + 0.8, -0.2, 0])
    thick.align_to([cx - 0.3, 0, 0], LEFT)
    scene.play(FadeIn(compact_t), FadeIn(thick), view.bands.to(view, 0.55), run_time=0.8)
    play_in(scene, t, 2, Indicate(compact_t, color=cfg.GOLD), run_time=0.7)

    # --- 2. the diffuse layer thins into the bulk ------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(view.diffuse.to(view, 1.0), view.bands.to(view, 1.0), run_time=3.0)
    diffuse_t = txt("diffuse layer", cfg.FONT["small"], cfg.CATION).move_to([view.x_of(M.compact + 1.9 * M.debye), 3.4, 0])
    ordinary = note("ordinary solution", cfg.MUTED, cfg.FONT["tiny"]).move_to([view.x_of(4.2), 3.4, 0])
    scene.play(FadeIn(diffuse_t), FadeIn(ordinary), run_time=0.7)
    play_in(scene, t, 3, Indicate(diffuse_t, color=cfg.CATION), run_time=0.7)

    # --- 3. two layers of opposite charge: the electrical double layer ---------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(thick), FadeOut(ordinary), FadeOut(sch), FadeOut(bar), run_time=0.4)
    name = result_label("electrical double layer", cfg.GOLD, cfg.FONT["section"]).move_to([0, -1.2, 0])
    box = glow_frame(name, cfg.GOLD, buff=0.25)
    scene.play(FadeIn(name, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 4, Create(box), run_time=0.7)

    # --- 4. the potential falls steeply across it ------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(name), FadeOut(box), run_time=0.4)
    prof = PotentialProfile(view, y_length=2.3, at_y=-3.05, models=((M, cfg.ZINC),))
    prof.dist_label.next_to(prof.axes.x_axis.get_end(), DOWN, buff=0.15).align_to(prof.axes.x_axis.get_end(), RIGHT)
    scene.play(FadeIn(prof), run_time=0.7)
    scene.play(Create(prof.curves[0]), run_time=2.2)
    scene.play(FadeIn(prof.zero_label), run_time=0.4)
    mantissa, power = rd.sci(M.field)
    step = VGroup(eq(rf"\approx {rd.fixed(M.step_volts, 1)}\ \mathrm{{V}}\ \text{{over}}\ {rd.fixed(M.compact, 1)}\ \mathrm{{nm}}",
                     cfg.FONT["body"], cfg.VOLTAGE),
                  eq(rf"\approx {rd.fixed(mantissa)} \times 10^{{{power}}}\ \mathrm{{V/m}}", cfg.FONT["body"], cfg.WHITE))
    step.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.1, -1.35, 0])
    scene.play(FadeIn(step[0], shift=LEFT * 0.1), run_time=0.7)
    scene.wait(1.2)
    play_in(scene, t, 5, FadeIn(step[1], shift=LEFT * 0.1), run_time=0.7)

    # --- 5. copper settles at a different step ------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(step), run_time=0.4)
    cu = prof.curve(pm.DOUBLE_LAYER_CU, cfg.COPPER)
    zn_k = txt("zinc", cfg.FONT["small"], cfg.ZINC)
    cu_k = txt("copper", cfg.FONT["small"], cfg.COPPER)
    keys = VGroup(zn_k, cu_k).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([2.0, -1.3, 0])
    scene.play(Create(cu), FadeIn(keys), run_time=1.8)
    diff = lines("different metal,", "different step", color=cfg.WHITE, size=cfg.FONT["small"]).move_to([5.2, -1.3, 0])
    play_in(scene, t, 6, FadeIn(diff), run_time=0.7)

    # --- 6. two parts, and a supercapacitor ----------------------------------------------------------------------------------
    beat(scene, t, 6)
    view.clear_updaters()
    scene.play(FadeOut(VGroup(view, prof, prof.curves, prof.zero_label, cu, keys, diff, compact_t, diffuse_t)), run_time=0.6)
    parts = VGroup(chip("how strongly atoms prefer being ions", cfg.ZINC, cfg.FONT["small"]),
                   chip("the charge separation that creates", cfg.GOLD, cfg.FONT["small"]))
    parts.arrange(DOWN, buff=0.3).move_to([0, 1.9, 0])
    head = txt("electrode potential =", cfg.FONT["body"], cfg.VOLTAGE).next_to(parts, UP, buff=0.3)
    scene.play(FadeIn(head), LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in parts], lag_ratio=0.4), run_time=1.4)
    scene.wait(1.8)
    # A supercapacitor: two porous carbon plates, each lined by a double layer.
    plates = VGroup(*[Rectangle(width=0.6, height=2.6, stroke_width=0, fill_color="#3A4250", fill_opacity=1)
                      .move_to([x, -1.4, 0]) for x in (-2.6, 2.6)])
    gel = Rectangle(width=4.6, height=2.6, stroke_width=0, fill_color=cfg.LIQUID_ZN, fill_opacity=0.18).move_to([0, -1.4, 0])
    ys = np.linspace(-2.45, -0.35, 5)
    left_minus = VGroup(*[charge_mark("-", 30).move_to([-2.2, y, 0]) for y in ys])
    left_cat = VGroup(*[DoubleLayerView._ion("+").move_to([-1.75, y, 0]) for y in ys])
    right_plus = VGroup(*[charge_mark("+", 30).move_to([2.2, y, 0]) for y in ys])
    right_an = VGroup(*[DoubleLayerView._ion("-").move_to([1.75, y, 0]) for y in ys])
    cap = VGroup(gel, plates, left_minus, left_cat, right_plus, right_an)
    cap_t = txt("supercapacitor", cfg.FONT["body"], cfg.CYAN).move_to([0, 0.35, 0])
    scene.play(FadeOut(head), FadeIn(cap), FadeIn(cap_t), run_time=1.0)
    why = VGroup(txt("energy stored", cfg.FONT["small"], cfg.WHITE), txt("in the double layer", cfg.FONT["small"], cfg.GOLD),
                 txt("charges in seconds", cfg.FONT["small"], cfg.ELECTRON)).arrange(DOWN, buff=0.2)
    why.move_to([5.2, -1.4, 0])
    scene.play(FadeIn(why, shift=LEFT * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(VGroup(left_cat, right_an), color=cfg.GOLD, scale_factor=1.06,
                                                 rate_func=there_and_back)])
