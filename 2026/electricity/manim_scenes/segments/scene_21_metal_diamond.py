"""Scene 21 — metal, diamond, graphite. Three chips (copper, silicon,
diamond): all made of electron-rich atoms. A metal's band column: the Fermi
level inside an allowed band, empty states just above; a field nudges the top
electrons up into them (green). A 3D diamond cell turns on its stage: every
carbon bonded to four neighbours in tetrahedra (computed diamond-cubic
geometry). Its band column: a full valence band, an empty conduction band
5.5 eV higher, and a thermal kick of 0.026 eV drawn to the same scale (a
sliver). Then 3D graphite: flat honeycomb sheets stacked in layers, with
electrons gliding along the sheets. Same element, different structure.
"""

from manim_scenes.common import *

GAP_SCALE = 0.62     # screen units per eV in the band columns


class Scene21MetalDiamond(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "21", "Metal, diamond, graphite")
    mats = VGroup(chip("copper", cfg.COPPER, cfg.FONT["section"]), chip("silicon", cfg.SILICON, cfg.FONT["section"]),
                  chip("diamond", cfg.GLASS, cfg.FONT["section"])).arrange(RIGHT, buff=0.9).move_to(UP * 0.8)
    scene.play(LaggedStart(*[FadeIn(m, shift=UP * 0.15) for m in mats], lag_ratio=0.3), run_time=1.4)
    same = txt("all full of electrons", cfg.FONT["body"], cfg.ELECTRON).move_to(DOWN * 0.8)
    differ = txt("very different behavior", cfg.FONT["body"], cfg.RED).move_to(DOWN * 1.8)
    scene.play(FadeIn(same), run_time=0.6)
    scene.play(FadeIn(differ), run_time=0.6)
    hidden_in = caption("the answer is hidden in their bands", cfg.STATE)
    scene.play(FadeIn(hidden_in), run_time=0.6)

    # --- 2. Metal: Fermi level inside a band -------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    metal = band_column("metal", at=LEFT * 3.2 + DOWN * 0.1, width=3.0, height=5.0, name="copper, silver, aluminum")
    ef_lab = eq("E_F", cfg.FONT["section"], cfg.GOLD).next_to(metal.ef, RIGHT, buff=0.2)
    scene.play(FadeIn(metal), FadeIn(ef_lab), run_time=1.0)
    inside = VGroup(txt("Fermi level inside", cfg.FONT["body"], cfg.GOLD),
                    txt("an allowed band", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.4 + UP * 1.4)
    empty_above = txt("empty states right above", cfg.FONT["body"], cfg.STATE).move_to(RIGHT * 3.4 + DOWN * 0.2)
    scene.play(FadeIn(inside), run_time=0.7)
    scene.play(FadeIn(empty_above), run_time=0.7)

    # --- 3. A field: they respond ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    band = metal.bands[0]
    top_y = band.occupied.get_top()[1]
    nudged = VGroup(*[electron_dot([x, top_y - 0.12, 0], 0.09) for x in np.linspace(-4.3, -2.1, 6)])
    scene.play(FadeIn(nudged), run_time=0.5)
    scene.play(nudged.animate.shift(UP * 0.42), run_time=1.0)
    conducts = VGroup(check_mark(0.3), txt("metals conduct", cfg.FONT["section"], cfg.VALID)).arrange(RIGHT, buff=0.3)
    conducts.move_to(RIGHT * 3.4 + DOWN * 1.8)
    scene.play(FadeIn(conducts), run_time=0.7)

    # --- 4. Diamond in 3D ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    S = 3.6
    atoms, bonds = pm.diamond_points()
    bonded = sorted({i for b in bonds for i in b})
    index = {old: new for new, old in enumerate(bonded)}
    atoms, bonds = atoms[bonded], [(index[i], index[j]) for i, j in bonds]
    stage = Stage((0.0, -0.1, 0.0), zoom=1.25, yaw=0.5, pitch=0.4, sway=0.02, spin=0.22)
    balls = [Ball((p - 0.5) * S, 0.28, cfg.CARBON, layers=18) for p in atoms]
    rods = [Rod(balls[i], balls[j], width=12, dark="#1F2A33", light="#B8C4CC") for i, j in bonds]
    stage.add_body(*balls, *rods)
    show(scene, stage, 0.9)
    tetra = txt("each carbon: four strong bonds", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.35)
    name = result_label("diamond", cfg.GLASS, cfg.FONT["section"]).move_to(UP * 3.0 + LEFT * 4.6)
    scene.play(FadeIn(tetra), FadeIn(name), run_time=0.8)

    # --- 5. Diamond's bands: a 5.5 eV gap -----------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(stage.glide(LEFT * 3.6 + DOWN * 0.1), stage.zoom_to(0.72), FadeOut(tetra), run_time=0.8)
    gap = pm.BAND_GAPS["Diamond"] * GAP_SCALE
    ins = band_column("insulator", at=RIGHT * 3.0 + DOWN * 0.2, width=2.8, height=5.0, gap=gap)
    brace = Brace(VGroup(Line(ins.vb.get_top(), ins.cb.get_bottom())), RIGHT, color=cfg.RED)
    brace.next_to(ins, RIGHT, buff=0.15)
    brace.stretch_to_fit_height(gap).move_to([brace.get_center()[0], (ins.vb.get_top()[1] + ins.cb.get_bottom()[1]) / 2, 0])
    gap_lab = eq(rf"{fx(pm.BAND_GAPS['Diamond'], 1)}\ \text{{eV}}", cfg.FONT["section"], cfg.RED).next_to(brace, RIGHT, buff=0.1)
    scene.play(FadeIn(ins), run_time=0.8)
    scene.play(GrowFromCenter(brace), FadeIn(gap_lab), run_time=0.8)

    # --- 6. Thermal energy can't bridge it ------------------------------------------------------------------------------------
    beat(scene, t, 5)
    kick = Rectangle(width=0.35, height=max(pm.kT_eV() * GAP_SCALE, 0.02), stroke_width=0, fill_color=cfg.HEAT, fill_opacity=1)
    kick.move_to([ins.get_left()[0] - 0.5, ins.vb.get_top()[1] + kick.height / 2, 0])
    kick_lab = eq(rf"k_BT \approx {fx(pm.kT_eV(), 3)}\ \text{{eV}}", cfg.FONT["small"], cfg.HEAT).next_to(kick, LEFT, buff=0.25)
    scene.play(FadeIn(kick), FadeIn(kick_lab), run_time=0.8)
    insulator = result_label("an excellent insulator", cfg.RED, cfg.FONT["body"]).move_to(DOWN * 3.4 + RIGHT * 2.4)
    scene.play(FadeIn(insulator), run_time=0.7)

    # --- 7. Graphite: sheets that conduct --------------------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, stage, 0.4)
    clear(scene, run_time=0.4)
    gstage = Stage((0.0, -0.3, 0.0), zoom=1.05, yaw=0.3, pitch=0.5, sway=0.02, spin=0.1)
    pts2, bonds2 = pm.graphite_layer(rings=2, bond=0.72)
    flow = Knob(0.0)
    layer_balls = []
    for k, height in enumerate((-1.4, 0.0, 1.4)):
        offset = np.array([0.72 * (k % 2), 0.0])
        balls_k = [Ball(np.array([x + offset[0], height, y]), 0.15, cfg.CARBON, layers=10) for x, y in pts2]
        rods_k = [Rod(balls_k[i], balls_k[j], width=8, dark="#1F2A33", light="#B8C4CC") for i, j in bonds2]
        gstage.add_body(*balls_k, *rods_k)
        layer_balls.append(balls_k)
    rng = np.random.default_rng(cfg.SEED + 21)
    base = rng.uniform(-2.6, 2.6, (36, 2))
    lanes = rng.integers(0, 3, 36)
    heights = np.array([-1.4, 0.0, 1.4])

    def gliders():
        xs = (base[:, 0] + flow.value + 2.6) % 5.2 - 2.6
        return np.column_stack([xs, heights[lanes] + 0.12, base[:, 1]])

    sheet_e = GlowDots(gliders, cfg.ELECTRON, radius=0.06)
    sheet_e.bias = 20
    gstage.add_body(sheet_e)
    drive(gstage, flow, 0.9)
    show(scene, gstage, 0.9)
    gname = result_label("graphite", cfg.CARBON, cfg.FONT["section"]).move_to(UP * 3.0 + LEFT * 4.6)
    along = txt("conducts, especially along its layers", cfg.FONT["body"], cfg.ELECTRON).move_to(DOWN * 3.35)
    scene.play(FadeIn(gname), FadeIn(along), run_time=0.8)

    # --- 8. Same element, different structure ------------------------------------------------------------------------------------
    beat(scene, t, 7)
    summary = VGroup(chip("same element", cfg.WHITE), chip("different arrangement", cfg.GOLD),
                     chip("different conductivity", cfg.VALID)).arrange(RIGHT, buff=0.4).move_to(UP * 3.0)
    fit_width(summary, 14.0)
    scene.play(FadeOut(gname), run_time=0.35)
    scene.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in summary], lag_ratio=0.3), run_time=1.0)
    emerges = caption("structure and bonding determine response", cfg.WHITE)
    scene.play(fade_through(along, emerges), run_time=0.8)
    finish(scene, t, gstage)
