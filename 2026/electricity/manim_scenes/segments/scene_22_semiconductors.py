"""Scene 22 — semiconductors. Silicon's bands at absolute zero: a full
valence band, an empty conduction band, beside a faint copy of diamond's much
wider gap. Silicon's 1.12 eV gap is braced. Thermal kicks lift a few electrons
across (glowing arcs); each leaves a rose hole. A neighbour slides into the
hole, then another, so the hole marches the other way like a positive
carrier. Under a field, electrons drift one way in the conduction band and
holes the other way in the valence band. A bar chart of computed gaps
(Cu 0, Ge 0.66, Si 1.12, GaAs 1.42, diamond 5.5 eV) with brackets: metal,
semiconductor, insulator.
"""

from manim_scenes.common import *

SCALE = 0.62     # screen units per eV (same as Scene 21)
VB_TOP = -0.9


class Scene22Semiconductors(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "22", "Semiconductors")
    gap = pm.BAND_GAPS["Silicon"] * SCALE
    x0, x1 = -4.2, 1.8
    vb = band_box(VB_TOP - 2.0, VB_TOP, x0, x1, fill=1.0)
    cb = band_box(VB_TOP + gap, VB_TOP + gap + 2.0, x0, x1, fill=0.0)
    names = VGroup(txt("valence band: full", cfg.FONT["small"], cfg.WHITE).move_to([(x0 + x1) / 2, VB_TOP - 1.0, 0]),
                   txt("conduction band: empty", cfg.FONT["small"], cfg.STATE).move_to([(x0 + x1) / 2, VB_TOP + gap + 1.0, 0]))
    scene.play(FadeIn(vb), FadeIn(cb), FadeIn(names), run_time=1.0)
    si = result_label("silicon", cfg.SILICON, cfg.FONT["section"]).move_to(UP * 3.0 + LEFT * 1.2)
    zero = eq("T = 0", cfg.FONT["body"], cfg.STATE).move_to(UP * 3.0 + RIGHT * 2.6)
    scene.play(FadeIn(si), FadeIn(zero), run_time=0.7)

    # --- 2. A much smaller gap ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    brace = BraceBetweenPoints([x1 + 0.2, VB_TOP + gap, 0], [x1 + 0.2, VB_TOP, 0], RIGHT, color=cfg.GOLD)
    lab = eq(rf"{fx(pm.BAND_GAPS['Silicon'], 2)}\ \text{{eV}}", cfg.FONT["section"], cfg.GOLD).next_to(brace, RIGHT, buff=0.1)
    d_gap = pm.BAND_GAPS["Diamond"] * SCALE
    ghost = VGroup(band_box(VB_TOP - 2.0, VB_TOP, 4.6, 6.4, fill=1.0), band_box(VB_TOP + d_gap, VB_TOP + d_gap + 0.6, 4.6, 6.4))
    ghost.set_opacity(0.35)
    ghost_lab = txt("diamond", cfg.FONT["small"], cfg.MUTED).next_to(ghost, DOWN, buff=0.2)
    scene.play(GrowFromCenter(brace), FadeIn(lab), FadeOut(zero), run_time=0.8)
    scene.play(FadeIn(ghost), FadeIn(ghost_lab), run_time=0.8)

    # --- 3. Thermal jumps -------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    jumpers = [-3.4, -1.4, 0.8]
    sources = [np.array([x, VB_TOP - 0.15, 0]) for x in jumpers]
    targets = [np.array([x + 0.3, VB_TOP + gap + 0.25, 0]) for x in jumpers]
    moving = VGroup(*[electron_dot(p, 0.11) for p in sources])
    arcs = VGroup(*[ArcBetweenPoints(a, b, angle=-PI / 3, stroke_color=cfg.HEAT, stroke_width=4) for a, b in zip(sources, targets)])
    warm_names = VGroup(
        txt("valence band", cfg.FONT["small"], cfg.WHITE).move_to(names[0]),
        txt("conduction band", cfg.FONT["small"], cfg.STATE).move_to(names[1]),
    )
    scene.play(FadeIn(moving), fade_through(names, warm_names), run_time=0.3)
    scene.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.3),
               LaggedStart(*[m.animate.move_to(p) for m, p in zip(moving, targets)], lag_ratio=0.3), run_time=1.6)
    thermal = caption("thermal energy lifts a few across", cfg.HEAT)
    scene.play(FadeIn(thermal), run_time=0.6)

    # --- 4. Holes ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    holes = VGroup(*[hole(p, 0.15) for p in sources])
    scene.play(FadeOut(arcs), FadeIn(holes, scale=1.4), run_time=0.7)
    h_lab = txt("holes", cfg.FONT["section"], cfg.HOLE).move_to([x0 - 1.4, VB_TOP - 0.3, 0])
    scene.play(FadeIn(h_lab), run_time=0.5)
    neighbours = VGroup(*[electron_dot([sources[1][0] + 0.55 * k, VB_TOP - 0.15, 0], 0.09) for k in (1, 2, 3)])
    scene.play(FadeIn(neighbours), run_time=0.4)
    for k in range(3):
        scene.play(neighbours[k].animate.shift(LEFT * 0.55), holes[1].animate.shift(RIGHT * 0.55), run_time=0.7)
    plus = VGroup(charge_sign("+", size=0.16)).next_to(holes[1], UP, buff=0.15)
    acts = caption("a hole acts like a positive carrier", cfg.HOLE)
    scene.play(FadeIn(plus), fade_through(thermal, acts), run_time=0.8)

    # --- 5. Both carry current --------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    field = field_arrow(RIGHT * 1.2 + UP * 3.0, LEFT * 2.2 + UP * 3.0, cfg.E_FIELD, width=0.09, tip_len=0.3)
    scene.play(FadeOut(si), field.grow_in(), moving.animate.shift(RIGHT * 0.7), holes.animate.shift(LEFT * 0.7), FadeOut(plus),
               run_time=1.2)
    both = caption("electrons and holes both carry current", cfg.WHITE)
    scene.play(fade_through(acts, both), run_time=0.7)

    # --- 6. The gap ladder ------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    order = ["Copper", "Germanium", "Silicon", "Gallium arsenide", "Diamond"]
    values = [pm.BAND_GAPS[m] for m in order]
    colors = [cfg.COPPER, cfg.STATE, cfg.SILICON, cfg.QUANTUM, cfg.GLASS]
    labels = ["0", fx(values[1], 2), fx(values[2], 2), fx(values[3], 2), fx(values[4], 1)]
    chart = bar_chart(values, ["Cu", "Ge", "Si", "GaAs", "C (diamond)"], colors, at=UP * 0.2, width=12.0, height=4.0,
                      value_labels=["no gap"] + [f"{v} eV" for v in labels[1:]], bar_width=1.4, name_size=34)
    unit = txt("band gap", cfg.FONT["body"], cfg.MUTED).move_to(UP * 3.0 + LEFT * 4.6)
    scene.play(Create(chart.base), FadeIn(chart.names), FadeIn(unit), run_time=0.7)
    for bar, top in zip(chart.bars, chart.tops):
        scene.play(GrowFromEdge(bar, DOWN), FadeIn(top), run_time=0.7)

    # --- 7. Metal, semiconductor, insulator ----------------------------------------------------------------------------------------
    beat(scene, t, 6)
    xs = [b.get_center()[0] for b in chart.bars]
    y = chart.names.get_bottom()[1] - 0.25
    kinds = VGroup()
    for (a, b), word, color in (((0, 0), "metal", cfg.COPPER), ((1, 3), "semiconductors", cfg.STATE),
                                ((4, 4), "insulator", cfg.GLASS)):
        brace = BraceBetweenPoints([xs[a] - 0.8, y, 0], [xs[b] + 0.8, y, 0], DOWN, color=color)
        kinds.add(VGroup(brace, txt(word, cfg.FONT["small"], color).next_to(brace, DOWN, buff=0.08)))
    scene.play(LaggedStart(*[FadeIn(k, shift=UP * 0.1) for k in kinds], lag_ratio=0.3), run_time=1.2)
    finish(scene, t, fill=lambda s: [Indicate(chart.bars[2], color=cfg.WHITE, scale_factor=1.03)])
