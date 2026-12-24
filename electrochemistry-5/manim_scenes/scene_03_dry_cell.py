"""Scene 03 — Inside an ordinary battery.

A 3D AA cell turns slowly beside a drawn TV remote; note "cut open on screen
only".

The zinc–carbon (Leclanché) cell in radial cross-section (``RadialCell``, the
model's radii ``bm.ZINC_CARBON``): leader-line labels "zinc can (−)", "moist
paste", "MnO₂ + carbon", "graphite rod (+)"; chip "'dry' cell, but moist".

The remote is wired in: gold electrons leave the zinc can, run round the
remote and come back to the graphite rod. "Zn → Zn²⁺ + 2e⁻" (from
``bm.ZN_OXIDATION``) in coral as "oxidation"; cyan arrows from the rod out into
the MnO₂ with "MnO₂ is reduced"; grey chip "rod: only collects".

Predict: "alkaline: same Zn and MnO₂ · what changed?" with a countdown. The
section morphs into the alkaline layout (``bm.ALKALINE``): the zinc ring
shrinks into the core and the MnO₂ moves out to a ring. Labels "zinc powder
core (−)", "MnO₂ ring (+)", "KOH: alkaline electrolyte", "steel can"; chip
"turned inside out".

The halves from ``bm.ALK``: negative (coral) and positive (cyan) stacked; the
2e⁻ and 2OH⁻ on both sides are struck out; "one H₂O cancels too"; the overall
reaction boxed. Note "simplified".

AA beside D in 3D (to scale): "1.5 V" under both; gold capacity bars 2.5 A h
and 15 A h (``bm.SIZES``, illustrative), "×6"; chip "same chemistry, more
material"; then "primary cell: not meant to be recharged".
"""

from manim_scenes.lesson_flow import *


class Scene03DryCell(Scene):
    def construct(self) -> None:
        play_scene(self)


def remote_icon(at, height: float = 3.0) -> VGroup:
    w = height * 0.34
    body = RoundedRectangle(width=w, height=height, corner_radius=w * 0.28, stroke_color="#56677A", stroke_width=3,
                            fill_color="#1B2533", fill_opacity=1.0)
    power = Circle(radius=w * 0.11, stroke_width=0, fill_color=cfg.RED, fill_opacity=0.9).move_to(
        body.get_top() + DOWN * height * 0.12)
    pad = Circle(radius=w * 0.27, stroke_color="#7D8CA0", stroke_width=3, fill_opacity=0).move_to(
        body.get_top() + DOWN * height * 0.33)
    keys = VGroup(*[RoundedRectangle(width=w * 0.2, height=w * 0.13, corner_radius=0.03, stroke_width=0,
                                     fill_color="#4A5A6E", fill_opacity=1.0) for _ in range(9)])
    keys.arrange_in_grid(3, 3, buff=w * 0.1).move_to(body.get_center() + DOWN * height * 0.18)
    return VGroup(body, power, pad, keys).move_to(at)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "03", "Inside an ordinary battery")
    S = bm.SIZES

    # --- 0. an AA cell from a TV remote -----------------------------------------------------------------------------------
    drums, dn = cell_drums([-1.6, -0.3, 0], zoom=1.35, yaw=0.3, pitch=0.22, d_cell=False)
    show(scene, drums, 0.8)
    remote = remote_icon([3.4, -0.3, 0], 4.4)
    scene.play(FadeIn(remote, shift=LEFT * 0.2), FadeOut(head), run_time=0.7)
    only = note("cut open on screen only").move_to([0, -3.35, 0])
    play_in(scene, t, 1, FadeIn(only), drums.turn(yaw=0.3 + TAU / 3), run_time=4.6, rate_func=smooth)

    # --- 1. the zinc–carbon (Leclanché) cell in cross-section ------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, drums, 0.6, FadeOut(remote), FadeOut(only))
    c = np.array([-3.2, -0.45, 0])
    sec = RadialCell(at=c, R=2.3)
    scene.play(FadeIn(sec, scale=0.85), run_time=0.9)
    names = [("zinc", "zinc can (−)", cfg.ANODIC, 0.62), ("separator", "moist paste", cfg.PASTE, 0.22),
             ("MnO₂", "MnO₂ + carbon", cfg.WHITE, -0.22), ("rod", "graphite rod (+)", cfg.CATHODIC, -0.62)]
    tags = VGroup()
    for k, (layer, words, col, ang) in enumerate(names):
        label = txt(words, cfg.FONT["small"], col).move_to([2.4, 1.6 - 1.05 * k, 0], aligned_edge=LEFT)
        label.align_to(np.array([0.4, 0, 0]), LEFT)
        tip = sec.at_radius(layer, ang) if layer != "rod" else c + np.array([0.1, -0.05, 0])
        lead = Line(label.get_left() + LEFT * 0.12, tip, stroke_color=col, stroke_width=3, stroke_opacity=0.8)
        dot = Dot(tip, radius=0.05, color=col)
        tags.add(VGroup(label, lead, dot))
    for tag in tags:
        scene.play(FadeIn(tag[0], shift=LEFT * 0.1), Create(tag[1]), FadeIn(tag[2]), run_time=0.7)
        scene.wait(1.2)
    moist = chip("'dry' cell, but moist", cfg.PASTE, cfg.FONT["small"]).move_to([0, 3.3, 0])
    play_in(scene, t, 2, FadeIn(moist, shift=DOWN * 0.1), run_time=0.6)

    # --- 2. zinc gives up electrons; they run round the remote back to the rod ---------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(tags), FadeOut(moist), run_time=0.5)
    R = sec.R
    a = c + 0.94 * R * np.array([math.cos(2.1), math.sin(2.1), 0])
    top_y = c[1] + R + 0.75
    rem = remote_icon([3.9, 0.95, 0], 2.8)
    out_path = PolyPath([a, [a[0], top_y, 0], [3.9, top_y, 0], [3.9, rem.get_top()[1], 0]])
    back_path = PolyPath([[3.9, rem.get_bottom()[1], 0], [3.9, c[1], 0], c])
    wires = VGroup(*[Line(p, q, stroke_color="#9FB3C2", stroke_width=5)
                     for path in (out_path, back_path) for p, q in zip(path.pts, path.pts[1:])])
    scene.play(FadeIn(rem), Create(wires), run_time=1.0)
    phase = ValueTracker(0.0)
    e_out, e_back = bead_train(out_path, phase, 6), bead_train(back_path, phase, 4)
    scene.add(e_out, e_back)
    zn_up, zn_down = bm.ZN_OXIDATION
    ox = reaction(zn_up, zn_down, cfg.FONT["body"], cfg.ANODIC).move_to([-3.2, -3.35, 0])
    ox_t = txt("oxidation", cfg.FONT["small"], cfg.ANODIC).next_to(ox, RIGHT, buff=0.35)
    scene.play(phase.animate.set_value(0.6), FadeIn(ox), FadeIn(ox_t), run_time=3.0, rate_func=linear)
    rays = VGroup(*[Arrow(c + 0.2 * R * np.array([math.cos(q), math.sin(q), 0]),
                          c + 0.62 * R * np.array([math.cos(q), math.sin(q), 0]), buff=0, color=cfg.CATHODIC,
                          stroke_width=5, max_tip_length_to_length_ratio=0.3) for q in np.linspace(0, TAU, 7)[:-1] + 0.3])
    red = txt("MnO₂ is reduced", cfg.FONT["small"], cfg.CATHODIC).move_to([3.0, -1.85, 0])
    scene.play(phase.animate.set_value(1.4), LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.1),
               FadeIn(red), run_time=3.2, rate_func=linear)
    rod = chip("rod: only collects", cfg.GRAPHITE, cfg.FONT["small"]).move_to([3.0, -2.75, 0])
    scene.play(phase.animate.set_value(2.0), FadeIn(rod), run_time=2.2, rate_func=linear)
    play_in(scene, t, 3, phase.animate.set_value(2.8), run_time=3.6, rate_func=linear)

    # --- 3. predict: same chemicals, what changed? ---------------------------------------------------------------------
    beat(scene, t, 3)
    e_out.clear_updaters()
    e_back.clear_updaters()
    scene.play(*[FadeOut(m) for m in (rem, wires, e_out, e_back, ox, ox_t, rays, red, rod)], run_time=0.6)
    ask = lines("alkaline: same Zn and MnO₂", "what changed?", color=cfg.GOLD, size=cfg.FONT["body"])
    ask.move_to([3.3, 0.4, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.6)
    left = time_left(scene, t, 4)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [3.3, -1.9, 0], 3)

    # --- 4. turned inside out ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ask), run_time=0.4)
    scene.play(sec.u.animate.set_value(1.0), run_time=3.2, rate_func=linear)
    inside = chip("turned inside out", cfg.GOLD, cfg.FONT["small"]).move_to([0, 3.3, 0])
    scene.play(FadeIn(inside, shift=DOWN * 0.1), run_time=0.5)
    names = [("zinc", "zinc powder core (−)", cfg.ANODIC, 0.9), ("MnO₂", "MnO₂ ring (+)", cfg.CATHODIC, 0.4),
             ("separator", "KOH: alkaline electrolyte", cfg.ELECTROLYTE, -0.2), ("can", "steel can", cfg.STEEL, -0.75)]
    tags = VGroup()
    for k, (layer, words, col, ang) in enumerate(names):
        label = txt(words, cfg.FONT["small"], col)
        label.move_to([0.4, 1.6 - 1.05 * k, 0], aligned_edge=LEFT)
        tip = sec.at_radius(layer, ang)
        lead = Line(label.get_left() + LEFT * 0.12, tip, stroke_color=col, stroke_width=3, stroke_opacity=0.8)
        tags.add(VGroup(label, lead, Dot(tip, radius=0.05, color=col)))
    for tag in tags:
        scene.play(FadeIn(tag[0], shift=LEFT * 0.1), Create(tag[1]), FadeIn(tag[2]), run_time=0.6)
        scene.wait(0.4)
    play_in(scene, t, 5, Indicate(tags[0][0], color=cfg.ANODIC, scale_factor=1.06), run_time=0.8)

    # --- 5. the simplified halves add to one overall reaction ---------------------------------------------------------
    beat(scene, t, 5)
    sec.clear_updaters()
    clear(scene, run_time=0.6)
    A = bm.ALK
    neg = reaction(A.negative_l, A.negative_r, cfg.FONT["section"], cfg.ANODIC).move_to([0, 1.65, 0])
    pos = reaction(A.positive_l, A.positive_r, cfg.FONT["section"], cfg.CATHODIC).move_to([0, -0.35, 0])
    for row in (neg, pos):
        fit_width(row, 13.4)
    n_t = txt("negative", cfg.FONT["tiny"], cfg.ANODIC).next_to(neg, UP, buff=0.32).align_to(neg, LEFT)
    p_t = txt("positive", cfg.FONT["tiny"], cfg.CATHODIC).next_to(pos, UP, buff=0.32).align_to(pos, LEFT)
    simp = note("simplified").move_to([0, 3.3, 0])
    scene.play(FadeIn(neg), FadeIn(n_t), FadeIn(simp), run_time=0.8)
    scene.wait(1.2)
    scene.play(FadeIn(pos), FadeIn(p_t), run_time=0.8)
    scene.wait(1.4)
    cuts = VGroup(strike(neg.right[2]), strike(pos.left[2]))
    scene.play(Create(cuts), run_time=0.7)
    cuts2 = VGroup(strike(neg.left[1]), strike(pos.right[1]))
    scene.play(Create(cuts2), run_time=0.7)
    water = note("one H₂O cancels too").move_to([0, -1.35, 0])
    scene.play(FadeIn(water), run_time=0.5)
    whole = boxed(reaction(A.overall_l, A.overall_r, cfg.FONT["section"], cfg.RESULT)).move_to([0, -2.75, 0])
    fit_width(whole, 13.0)
    play_in(scene, t, 6, FadeIn(whole, shift=UP * 0.15), run_time=0.8)

    # --- 6. AA vs D: same volts, more charge; primary cells -----------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.6)
    drums, dn = cell_drums([-2.4, -0.15, 0], zoom=1.0, yaw=0.3, pitch=0.2, d_cell=True)
    show(scene, drums, 0.8)
    aa_t = dn.label(txt("AA", cfg.FONT["body"], cfg.WHITE), dn.aa_top, UP * 0.45)
    d_t = dn.label(txt("D", cfg.FONT["body"], cfg.WHITE), dn.d_top, UP * 0.45)
    scene.play(drums.fade(aa_t, 1.0), drums.fade(d_t, 1.0), run_time=0.5)
    v = f"{rd.fixed(S.nominal, 1)} V"
    vs = VGroup(txt(v, cfg.FONT["body"], cfg.VOLTAGE), txt(v, cfg.FONT["body"], cfg.VOLTAGE))
    vs[0].move_to([-4.0, -3.2, 0])
    vs[1].move_to([-0.8, -3.2, 0])
    scene.play(FadeIn(vs), run_time=0.6)
    scene.wait(1.4)
    bars = VGroup(bar_meter(lambda: S.aa_ah, S.d_ah, at=[3.3, -0.2, 0], height=4.4, width=0.8, color=cfg.CAPACITY),
                  bar_meter(lambda: S.d_ah, S.d_ah, at=[5.4, -0.2, 0], height=4.4, width=0.8, color=cfg.CAPACITY))
    caps = VGroup(txt(f"{rd.fixed(S.aa_ah, 1)} A h", cfg.FONT["small"], cfg.CAPACITY).next_to(bars[0], DOWN, buff=0.15),
                  txt(f"{rd.fixed(S.d_ah, 0)} A h", cfg.FONT["small"], cfg.CAPACITY).next_to(bars[1], DOWN, buff=0.15))
    scene.play(FadeIn(bars[0]), FadeIn(caps[0]), run_time=0.6)
    scene.play(FadeIn(bars[1]), FadeIn(caps[1]), run_time=0.6)
    ratio = txt(f"×{round(S.ratio)}", cfg.FONT["section"], cfg.CAPACITY).next_to(bars[1], UP, buff=0.2)
    illus = note("illustrative capacities").move_to([4.35, -3.45, 0])
    scene.play(FadeIn(ratio, scale=1.2), FadeIn(illus), run_time=0.6)
    scene.wait(1.2)
    same = chip("same chemistry, more material", cfg.GOLD, cfg.FONT["small"]).move_to([0, 3.3, 0])
    scene.play(FadeIn(same, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(3.0)
    prim = chip("primary cell: not meant to be recharged", cfg.RED, cfg.FONT["small"]).move_to([0, 3.3, 0])
    scene.play(FadeOut(same), run_time=0.35)
    scene.play(FadeIn(prim, shift=DOWN * 0.1), run_time=0.6)
    finish(scene, t, stage=drums)
