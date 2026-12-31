"""Scene 23 — doping. A flat silicon lattice: every atom bonded to four
neighbours by electron pairs (blue dots on the bonds). One atom becomes
phosphorus: four bonds plus a fifth electron that loosens and drifts off into
the crystal — n-type. Another becomes boron: one bond is an electron short,
a rose hole that a neighbouring electron hops into, so the hole moves — p-type.
σ = e(nμn + pμp) with its terms coloured; a doping dial swings conductivity
across orders of magnitude; a gold field arrow hints at control.
"""

from manim_scenes.common import *

COLS, ROWS = 7, 4
GAP = 1.55
ORIGIN_SI = np.array([-(COLS - 1) / 2 * GAP, -(ROWS - 1) / 2 * GAP + 0.05, 0.0])


class Scene23Doping(Scene):
    def construct(self) -> None:
        play_scene(self)


def site(i: int, j: int) -> np.ndarray:
    return ORIGIN_SI + np.array([i * GAP, j * GAP, 0.0])


def atom(point, symbol: str, color: str) -> VGroup:
    body = bead(point, color, 0.36)
    return VGroup(body, txt(symbol, cfg.FONT["small"], cfg.BG).move_to(point))


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "23", "Doping")
    bonds, pairs = VGroup(), VGroup()
    bond_pts = {}
    for i in range(COLS):
        for j in range(ROWS):
            for di, dj in ((1, 0), (0, 1)):
                if i + di < COLS and j + dj < ROWS:
                    a, b = site(i, j), site(i + di, j + dj)
                    bonds.add(Line(a, b, stroke_color=cfg.MUTED, stroke_width=3, stroke_opacity=0.6))
                    mid = (a + b) / 2
                    side = np.array([-(b - a)[1], (b - a)[0], 0.0]) / GAP * 0.13
                    pair = VGroup(electron_dot(mid + side, 0.07), electron_dot(mid - side, 0.07))
                    pairs.add(pair)
                    bond_pts[(i, j, i + di, j + dj)] = pair
    atoms = VGroup(*[atom(site(i, j), "Si", cfg.SILICON) for i in range(COLS) for j in range(ROWS)])
    scene.play(FadeIn(bonds), FadeIn(atoms), run_time=0.8)
    scene.play(FadeIn(pairs, lag_ratio=0.01), run_time=0.8)
    eng = caption("we can engineer it", cfg.GOLD)
    scene.play(FadeIn(eng), run_time=0.6)

    # --- 2. Phosphorus: one extra electron, n-type ---------------------------------------------------------------------
    beat(scene, t, 1)
    pi, pj = 1, 1
    p_atom = atom(site(pi, pj), "P", cfg.GOLD)
    old_p = atoms[pi * ROWS + pj]
    scene.play(FadeOut(eng), FadeOut(old_p), run_time=0.35)
    scene.play(FadeIn(p_atom, scale=1.3), run_time=0.5)
    extra = electron_dot(site(pi, pj) + np.array([0.55, 0.45, 0]), 0.12)
    orbit = Circle(radius=0.75, stroke_color=cfg.ELECTRON, stroke_width=2, stroke_opacity=0.5).move_to(site(pi, pj))
    five = txt("5 valence electrons: one spare", cfg.FONT["body"], cfg.GOLD).move_to(UP * 3.25)
    scene.play(FadeIn(extra, scale=1.5), Create(orbit), FadeIn(five), run_time=0.9)
    scene.play(MoveAlongPath(extra, orbit), run_time=1.6)
    free_path = VMobject().set_points_smoothly([extra.get_center(), site(2, 2) + np.array([0.9, 0.9, 0]),
                                                site(4, 2) + np.array([0.9, -0.9, 0]), site(6, 3) + np.array([0.5, 0.6, 0])])
    scene.play(MoveAlongPath(extra, free_path), FadeOut(orbit), run_time=2.0)
    ntype = result_label("n-type", cfg.ELECTRON, cfg.FONT["title"]).move_to(DOWN * 3.6)
    scene.play(FadeIn(ntype, scale=1.1), run_time=0.7)

    # --- 3. Boron: one short, a hole, p-type -----------------------------------------------------------------------------
    beat(scene, t, 2)
    bi, bj = 5, 1
    b_atom = atom(site(bi, bj), "B", cfg.HOLE)
    old_b = atoms[bi * ROWS + bj]
    missing = bond_pts[(bi, bj, bi + 1, bj)][0]
    gap_hole = hole(missing.get_center(), 0.14)
    three = txt("3 valence electrons: one short", cfg.FONT["body"], cfg.HOLE).move_to(UP * 3.25)
    # Show a separate p-type sample, rather than implying compensated doping.
    scene.play(FadeOut(old_b), FadeOut(five), FadeOut(p_atom), FadeOut(extra),
               FadeOut(ntype), run_time=0.35)
    scene.play(FadeIn(old_p), FadeIn(b_atom, scale=1.3), FadeIn(three), run_time=0.5)
    scene.play(FadeOut(missing), FadeIn(gap_hole, scale=1.5), run_time=0.7)
    donor = bond_pts[(bi, bj, bi, bj + 1)][0]
    hop = donor.get_center().copy()
    scene.play(donor.animate.move_to(gap_hole.get_center()), gap_hole.animate.move_to(hop), run_time=1.2)
    donor2 = bond_pts[(bi, bj + 1, bi, bj + 2)][1]
    hop2 = donor2.get_center().copy()
    scene.play(donor2.animate.move_to(gap_hole.get_center()), gap_hole.animate.move_to(hop2), run_time=1.2)
    ptype = result_label("p-type", cfg.HOLE, cfg.FONT["title"]).move_to(DOWN * 3.6)
    scene.play(FadeIn(ptype, scale=1.1), run_time=0.7)

    # --- 4. sigma = e (n mu_n + p mu_p) ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    sigma = eq([r"\sigma", "=", r"e\,(", r"n\,\mu_n", "+", r"p\,\mu_p", ")"], cfg.FONT["hero"], cfg.WHITE)
    paint(sigma, {3: cfg.ELECTRON, 5: cfg.HOLE})
    sigma.move_to(UP * 0.8)
    scene.play(Write(sigma), run_time=1.6)
    keys = VGroup(txt("electrons: density × mobility", cfg.FONT["small"], cfg.ELECTRON),
                  txt("holes: density × mobility", cfg.FONT["small"], cfg.HOLE)).arrange(RIGHT, buff=1.0).move_to(DOWN * 1.0)
    scene.play(FadeIn(keys), run_time=0.7)

    # --- 5. Many orders of magnitude --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    dial = Knob(0.1)
    scale = Rectangle(width=7.0, height=0.5, stroke_color=cfg.MUTED, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.8)
    scale.move_to(DOWN * 2.8)
    fill = live(VGroup(), lambda: Rectangle(width=max(7.0 * dial.value, 0.02), height=0.4, stroke_width=0, fill_color=cfg.VALID,
                                            fill_opacity=0.9).move_to(scale.get_left() + RIGHT * 3.5 * dial.value))
    ends = VGroup(txt("pure", cfg.FONT["small"], cfg.MUTED).next_to(scale, LEFT, buff=0.25),
                  txt("heavily doped", cfg.FONT["small"], cfg.VALID).next_to(scale, RIGHT, buff=0.25))
    fit_width(ends, 15.0)
    scene.play(FadeOut(keys), FadeIn(scale), FadeIn(fill), FadeIn(ends), run_time=0.7)
    scene.play(dial.to(fill, 0.95, rate_func=smooth), run_time=1.8)
    orders = txt("carrier density controls conductivity", cfg.FONT["small"], cfg.WHITE).next_to(scale, UP, buff=0.3)
    scene.play(FadeIn(orders), run_time=0.6)

    # --- 6. Control with fields --------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    fill.clear_updaters()
    field = field_arrow(UP * 3.2 + LEFT * 1.5, UP * 3.2 + RIGHT * 1.5, cfg.E_FIELD, width=0.1, tip_len=0.35)
    control = txt("control the carriers with a field", cfg.FONT["body"], cfg.E_FIELD).next_to(field, DOWN, buff=0.25)
    scene.play(sigma.animate.scale(0.75).shift(DOWN * 0.3), field.grow_in(), FadeIn(control), run_time=1.0)
    finish(scene, t, fill=lambda s: [Indicate(control, color=cfg.WHITE, scale_factor=1.04)])
