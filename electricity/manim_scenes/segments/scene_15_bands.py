"""Scene 15 — from two atoms to a band. Left: atoms with their orbitals;
right: an energy axis. Two atoms far apart share one level. As they close in
(a live separation knob), the level splits into a bonding orbital (same-sign
lobes, lower) and an antibonding orbital (opposite signs with a node,
higher), both computed by ``dimer_levels``. Then columns of computed
tight-binding levels for N = 1, 2, 3, 10 and 60 atoms (``chain_levels``)
fill the same fixed range; at the far right a solid band stands for ~10^23
atoms, with a brace for its width, 4|β|, set by neighbour coupling.
"""

from manim_scenes.common import *

E_SCALE = 1.15          # screen units per |beta|
E_Y = -0.2              # screen y of the atomic level alpha
COLS = [(1, -5.6), (2, -3.6), (3, -1.6), (10, 0.6), (60, 2.9)]
COL_W = 1.3


class Scene15Bands(Scene):
    def construct(self) -> None:
        play_scene(self)


def levels_column(N: int, x: float, color: str = cfg.STATE) -> VGroup:
    group = VGroup()
    for e in pm.chain_levels(N):
        group.add(level(E_Y + e * E_SCALE, x - COL_W / 2, x + COL_W / 2, color, 4 if N < 20 else 2))
    return group


def lobe(centre, sign: int, radius: float = 0.7) -> VGroup:
    color = cfg.QUANTUM if sign > 0 else cfg.GOLD
    return VGroup(halo(radius, color, 5, 0.26), Circle(radius=radius * 0.7, stroke_color=color, stroke_width=3,
                                                       fill_opacity=0)).move_to(centre)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "15", "From two atoms to a band")
    sep = Knob(5.0)
    left_c = LEFT * 3.6 + DOWN * 0.2
    axis = Arrow(RIGHT * 1.6 + DOWN * 3.2, RIGHT * 1.6 + UP * 2.4, buff=0, color=cfg.MUTED, stroke_width=4)
    e_lab = eq("E", cfg.FONT["section"], cfg.MUTED).next_to(axis, UP, buff=0.1).shift(LEFT * 0.4)

    def atoms():
        d = sep.value / 2
        return VGroup(lobe(left_c + LEFT * d * 0.6, 1), lobe(left_c + RIGHT * d * 0.6, 1),
                      ion(left_c + LEFT * d * 0.6, 0.2), ion(left_c + RIGHT * d * 0.6, 0.2))

    def dimer():
        lo, hi = pm.dimer_levels(sep.value)
        x0, x1 = 2.5, 4.5
        lines = VGroup(level(E_Y + lo * E_SCALE, x0, x1, cfg.QUANTUM, 6), level(E_Y + hi * E_SCALE, x0, x1, cfg.GOLD, 6))
        return lines

    pair = live(VGroup(), atoms)
    split = live(VGroup(), dimer)
    alpha = DashedLine([1.9, E_Y, 0], [5.0, E_Y, 0], dash_length=0.12, stroke_color=cfg.MUTED, stroke_width=2)
    scene.play(FadeIn(pair), Create(axis), FadeIn(e_lab), FadeIn(split), Create(alpha), run_time=1.0)
    far = caption("far apart: the same energy", cfg.STATE)
    scene.play(FadeIn(far), run_time=0.6)

    # --- 2. Closer: bonding and antibonding ---------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(sep.to(pair, 1.6, rate_func=smooth), FadeOut(far), run_time=2.4)
    pair.clear_updaters()
    split.clear_updaters()
    lo, hi = pm.dimer_levels(1.6)
    bond_l = txt("bonding", cfg.FONT["small"], cfg.QUANTUM).next_to(split[0], RIGHT, buff=0.2)
    anti_l = txt("antibonding", cfg.FONT["small"], cfg.GOLD).next_to(split[1], RIGHT, buff=0.2)
    fit_width(anti_l, 1.9)
    anti_pic = VGroup(lobe(left_c + LEFT * 0.48 + UP * 1.6, 1, 0.55), lobe(left_c + RIGHT * 0.48 + UP * 1.6, -1, 0.55),
                      DashedLine(left_c + UP * 0.9, left_c + UP * 2.3, dash_length=0.1, stroke_color=cfg.WHITE, stroke_width=2))
    bond_pic = VGroup(lobe(left_c + LEFT * 0.48 + DOWN * 1.6, 1, 0.55), lobe(left_c + RIGHT * 0.48 + DOWN * 1.6, 1, 0.55))
    scene.play(FadeIn(bond_l), FadeIn(anti_l), run_time=0.6)
    scene.play(FadeIn(anti_pic, shift=UP * 0.2), FadeIn(bond_pic, shift=DOWN * 0.2), run_time=1.0)

    # --- 3. Three atoms, ten atoms -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    axis2 = Arrow(LEFT * 6.7 + DOWN * 3.0, LEFT * 6.7 + UP * 2.6, buff=0, color=cfg.MUTED, stroke_width=4)
    e2 = eq("E", cfg.FONT["section"], cfg.MUTED).next_to(axis2, UP, buff=0.05)
    cols = [levels_column(N, x) for N, x in COLS]
    names = VGroup(*[txt(f"N = {N}", cfg.FONT["small"], cfg.WHITE).move_to([x, -3.0, 0]) for N, x in COLS])
    scene.play(Create(axis2), FadeIn(e2), FadeIn(cols[0]), FadeIn(names[0]), FadeIn(cols[1]), FadeIn(names[1]), run_time=0.8)
    scene.play(FadeIn(cols[2], lag_ratio=0.3), FadeIn(names[2]), run_time=0.7)
    scene.play(FadeIn(cols[3], lag_ratio=0.1), FadeIn(names[3]), run_time=0.8)

    # --- 4. N orbitals: N states, one fixed range -------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeIn(cols[4], lag_ratio=0.02), FadeIn(names[4]), run_time=1.2)
    window = DashedLine([-6.4, E_Y + 2 * E_SCALE, 0], [6.6, E_Y + 2 * E_SCALE, 0], dash_length=0.12, stroke_color=cfg.MUTED,
                        stroke_width=2)
    window2 = DashedLine([-6.4, E_Y - 2 * E_SCALE, 0], [6.6, E_Y - 2 * E_SCALE, 0], dash_length=0.12, stroke_color=cfg.MUTED,
                         stroke_width=2)
    scene.play(Create(window), Create(window2), run_time=0.8)
    n_states = eq(r"N \text{ atoms} \ \to\ N \text{ spatial states}", cfg.FONT["section"], cfg.WHITE).move_to(UP * 3.2)
    scene.play(FadeIn(n_states), run_time=0.7)

    # --- 5. A band ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    band = Rectangle(width=COL_W, height=4 * E_SCALE, stroke_color=cfg.STATE, stroke_width=3, fill_color=cfg.STATE,
                     fill_opacity=0.55).move_to([5.3, E_Y, 0])
    band_glow = band.copy().set_fill(opacity=0).set_stroke(cfg.STATE, width=16, opacity=0.15)
    huge = eq(r"N \sim 10^{23}", cfg.FONT["small"], cfg.WHITE).move_to([5.3, -3.0, 0])
    scene.play(FadeIn(band), FadeIn(band_glow), FadeIn(huge), run_time=1.0)
    word = result_label("an energy band", cfg.STATE, cfg.FONT["section"])
    scene.play(fade_through(n_states, word.move_to(UP * 3.2)), run_time=0.9)

    # --- 6. Width set by coupling --------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    brace = Brace(band, RIGHT, color=cfg.GOLD)
    width_lab = eq(r"4|\beta|", cfg.FONT["section"], cfg.GOLD).next_to(brace, RIGHT, buff=0.1)
    scene.play(GrowFromCenter(brace), FadeIn(width_lab), run_time=0.8)
    coupling = txt("width: how strongly neighbors interact", cfg.FONT["body"], cfg.GOLD).move_to(UP * 3.2)
    scene.play(fade_through(word, coupling), run_time=0.8)

    # --- 7. Emergence ------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    emerge = caption("properties emerge from the whole material", cfg.WHITE)
    scene.play(FadeIn(emerge), run_time=0.7)
    finish(scene, t, fill=lambda s: [band_glow.animate.set_stroke(opacity=0.35)])
