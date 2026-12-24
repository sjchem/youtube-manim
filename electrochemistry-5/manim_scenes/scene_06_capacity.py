"""Scene 06 — How much charge per gram?

The question, "how much charge can each gram store?", beside a graphite flake
on a scale reading "1 g" and an empty gold "charge" bar.

The counting unit: a graphite honeycomb; green lithium settles over one ring in
three (the √3 × √3 LiC₆ pattern, so each lithium owns six carbons); one ring is
circled in gold with its electron; "6 C · 1 Li⁺ · 1 e⁻" (``bm.CARBON_PER_LI``)
and the name LiC₆.

The chain, one line at a time (a Part 4-style counting chain, no formula
first): a gold bar "1 mol e⁻ = 96 485 C" (``bm.FARADAY``); six carbon tiles "6
mol C = 6 × 12.01 g = 72.06 g" (``bm.GRAPHITE.molar_mass``). Then, on a fresh
screen: "96 485 C ÷ 72.06 g ≈ 1339 C per g", "÷ 3.6 C per mAh"
(``bm.COULOMBS_PER_MAH``), boxed "≈ 372 mAh per g" (``bm.GRAPHITE``); note "the
host alone, not the whole battery".

Challenge card: "LiFePO₄ · M = 157.76 g/mol · one Li" with "higher or lower
than graphite?" and a countdown. Answer: two horizontal gold bars ∝ mAh/g,
graphite 372 and LiFePO₄ 170 (``bm.LFP``); chip "heavier host → less per
gram".

Capacity isn't everything: the bars rescale so a lithium-metal bar (``bm.LI_METAL``,
≈ 3860, "≈ 10× graphite") fits; a red dendrite grows from a lithium surface,
"dendrites: short circuits"; then the checklist ``bm.CRITERIA`` as chips.
"""

from manim_scenes.lesson_flow import *


class Scene06Capacity(Scene):
    def construct(self) -> None:
        play_scene(self)


def honeycomb(at, a: float = 0.52, cols: int = 6, rows: int = 5):
    """A graphite sheet (bond length ``a``) and the LiC₆ sites: lithium over one ring in
    three (the √3 × √3 pattern), so each lithium owns six carbons (each C is shared by
    three rings: 2 C per ring × 3 rings)."""
    at = np.asarray(at, dtype=float)
    a1, a2 = np.array([math.sqrt(3) * a, 0, 0]), np.array([math.sqrt(3) * a / 2, 1.5 * a, 0])
    centres, sites = [], []
    for j in range(rows):
        for i in range(cols):
            ii = i - j // 2
            c = ii * a1 + j * a2
            centres.append(c)
            if (ii - j) % 3 == 0:
                sites.append(c)
    centres = np.array(centres)
    shift = at - (centres.min(axis=0) + centres.max(axis=0)) / 2
    atoms = {}
    for c in centres:
        for k in range(6):
            ang = PI / 6 + k * TAU / 6
            p = c + a * np.array([math.cos(ang), math.sin(ang), 0])
            atoms[(round(p[0], 3), round(p[1], 3))] = p
    pts = list(atoms.values())
    bonds = VGroup()
    for m, p in enumerate(pts):
        for q in pts[m + 1:]:
            if abs(np.linalg.norm(p - q) - a) < 1e-3:
                bonds.add(Line(p + shift, q + shift, stroke_color=cfg.GRAPHITE, stroke_width=4))
    carbons = VGroup(*[bead(p + shift, "#A9B3C0", 0.1) for p in pts])
    return bonds, carbons, [np.array(c) + shift for c in sites], a


def dendrite(base, height: float = 1.6, seed: int = 3) -> VGroup:
    rng = np.random.default_rng(cfg.SEED + seed)
    base = np.asarray(base, dtype=float)
    stems = VGroup()

    def grow(p, ang, length, depth):
        q = p + length * np.array([math.cos(ang), math.sin(ang), 0])
        stems.add(Line(p, q, stroke_color=cfg.RED, stroke_width=max(6 - 1.5 * depth, 2)))
        if depth < 3:
            for turn in (-0.55, 0.5):
                grow(q, ang + turn + rng.uniform(-0.15, 0.15), length * 0.62, depth + 1)

    grow(base, PI / 2, height * 0.45, 0)
    return stems


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "06", "How much charge per gram?")
    G, LFP, LI = bm.GRAPHITE, bm.LFP, bm.LI_METAL

    # --- 0. the question: charge per gram ------------------------------------------------------------------------------
    pan = VGroup(Line([-5.0, -1.2, 0], [-2.0, -1.2, 0], stroke_color=cfg.MUTED, stroke_width=6),
                 Rectangle(width=2.2, height=0.7, stroke_color=cfg.MUTED, stroke_width=3, fill_color=cfg.PANEL,
                           fill_opacity=1).move_to([-3.5, -1.65, 0]))
    flake = VGroup(*[Line([-4.2, -1.05 + 0.13 * k, 0], [-2.8, -1.05 + 0.13 * k, 0], stroke_color=cfg.GRAPHITE,
                          stroke_width=7) for k in range(6)])
    gram = txt("1 g", cfg.FONT["small"], cfg.WHITE).move_to(pan[1])
    charge = bar_meter(lambda: 0.0, 1.0, at=[3.2, -0.4, 0], height=3.6, width=0.9, color=cfg.CAPACITY)
    q = txt("charge?", cfg.FONT["small"], cfg.CAPACITY).next_to(charge, DOWN, buff=0.18)
    ask = txt("how much charge can each gram store?", cfg.FONT["body"], cfg.GOLD).move_to([0, 2.6, 0])
    scene.play(FadeOut(head), FadeIn(pan), FadeIn(flake), FadeIn(gram), run_time=0.7)
    scene.play(FadeIn(charge), FadeIn(q), run_time=0.5)
    play_in(scene, t, 1, FadeIn(ask, shift=DOWN * 0.1), run_time=0.6)

    # --- 1. the counting unit: LiC₆ ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    bonds, carbons, sites, a = honeycomb([-2.4, -0.35, 0])
    scene.play(Create(bonds), FadeIn(carbons), run_time=1.2)
    lis = VGroup(*[bead(c, cfg.LITHIUM_ION, 0.2, glow=1.2) for c in sites])
    scene.play(LaggedStart(*[FadeIn(li, scale=0.5) for li in lis], lag_ratio=0.08), run_time=1.2)
    pick = min(sites, key=lambda c: np.linalg.norm(c - np.array([-2.4, -0.35, 0])))
    ring = RegularPolygon(6, radius=a * 1.06, start_angle=PI / 6, stroke_color=cfg.GOLD, stroke_width=5).move_to(pick)
    e = bead(pick + np.array([a * 0.5, a * 0.42, 0]), cfg.ELECTRON, 0.1, glow=1.2)
    scene.play(Create(ring), FadeIn(e, scale=0.5), run_time=0.6)
    unit = VGroup(txt(f"{bm.CARBON_PER_LI} C", cfg.FONT["section"], "#C3CBD5"),
                  txt("1 Li⁺", cfg.FONT["section"], cfg.LITHIUM_ION),
                  txt("1 e⁻", cfg.FONT["section"], cfg.ELECTRON)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    unit.move_to([4.2, -0.3, 0])
    scene.play(LaggedStart(*[FadeIn(u, shift=LEFT * 0.15) for u in unit], lag_ratio=0.35), run_time=1.4)
    name = chem("LiC_6", cfg.FONT["section"], cfg.WHITE).move_to([0, 2.7, 0])
    play_in(scene, t, 2, FadeIn(name, shift=DOWN * 0.1), run_time=0.6)

    # --- 2. the chain: charge of a mole of electrons; mass of six moles of carbon ----------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    gold = Rectangle(width=4.4, height=0.75, stroke_width=0, fill_color=cfg.CAPACITY, fill_opacity=0.9)
    gold.move_to([-3.2, 1.5, 0])
    row1 = VGroup(txt("1 mol e⁻", cfg.FONT["body"], cfg.BG).move_to(gold),
                  eq(rf"= {rd.thousands(bm.FARADAY, tex=True)}\ \mathrm{{C}}", 70, cfg.CAPACITY)
                  .next_to(gold, RIGHT, buff=0.4))
    scene.play(GrowFromEdge(gold, LEFT), run_time=0.7)
    scene.play(FadeIn(row1), run_time=0.6)
    scene.wait(3.0)
    tiles = VGroup(*[RoundedRectangle(width=0.62, height=0.62, corner_radius=0.08, stroke_color="#C3CBD5",
                                      stroke_width=2, fill_color=cfg.GRAPHITE, fill_opacity=0.9)
                     for _ in range(bm.CARBON_PER_LI)]).arrange(RIGHT, buff=0.12).move_to([-3.2, -0.6, 0])
    tile_t = VGroup(*[txt("C", cfg.FONT["tiny"], cfg.WHITE).move_to(tl) for tl in tiles])
    scene.play(LaggedStart(*[FadeIn(VGroup(a, b), scale=0.7) for a, b in zip(tiles, tile_t)], lag_ratio=0.12),
               run_time=1.2)
    mass = eq(rf"{bm.CARBON_PER_LI} \times {rd.fixed(bm.MOLAR_MASS['C'], 2)}\ \mathrm{{g}} = "
              rf"{rd.fixed(G.molar_mass, 2)}\ \mathrm{{g}}", 64, cfg.WHITE).next_to(tiles, RIGHT, buff=0.45)
    six = txt(f"{bm.CARBON_PER_LI} mol C", cfg.FONT["small"], cfg.GRAPHITE).next_to(tiles, DOWN, buff=0.2)
    scene.play(FadeIn(six), run_time=0.4)
    play_in(scene, t, 3, Write(mass), run_time=1.2)

    # --- 3. divide and convert: 372 mAh per gram ----------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    per_g = G.coulombs_per_gram
    l1 = eq(rf"{rd.thousands(bm.FARADAY, tex=True)}\ \mathrm{{C}} \div {rd.fixed(G.molar_mass, 2)}\ \mathrm{{g}}"
            rf" \approx {rd.thousands(per_g, tex=True)}\ \mathrm{{C/g}}", 64, cfg.WHITE).move_to([0, 1.9, 0])
    l2 = eq(rf"\div\ {rd.fixed(bm.COULOMBS_PER_MAH, 1)}\ \mathrm{{C\ per\ mAh}}", 64, cfg.MUTED).move_to([0, 0.55, 0])
    l3 = boxed(eq(rf"\approx {round(G.mah_per_gram)}\ \mathrm{{mAh/g}}", 90, cfg.RESULT)).move_to([0, -1.1, 0])
    scene.play(Write(l1), run_time=1.2)
    scene.wait(1.6)
    scene.play(FadeIn(l2, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.8)
    scene.play(FadeIn(l3, scale=1.1), run_time=0.8)
    host = note("the host alone, not the whole battery").move_to([0, -2.85, 0])
    play_in(scene, t, 4, FadeIn(host), run_time=0.5)

    # --- 4. challenge: LiFePO₄ -----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    card = VGroup(txt("your turn", cfg.FONT["small"], cfg.GOLD), chem("LiFePO_4", cfg.FONT["title"], cfg.HOST),
                  eq(rf"M = {rd.fixed(bm.MOLAR_MASS['LiFePO4'], 2)}\ \mathrm{{g/mol}}", 60, cfg.WHITE),
                  txt(f"{rd.integer_words(LFP.z)} Li per formula", cfg.FONT["small"], cfg.LITHIUM_ION))
    card.arrange(DOWN, buff=0.3).move_to([-2.6, 0.3, 0])
    frame = SurroundingRectangle(card, buff=0.4, corner_radius=0.2, stroke_color=cfg.GOLD, stroke_width=3)
    scene.play(FadeIn(frame), FadeIn(card), run_time=0.8)
    hl = lines("higher or lower", "than graphite?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([3.8, 1.0, 0])
    scene.play(FadeIn(hl, shift=LEFT * 0.1), run_time=0.5)
    left = time_left(scene, t, 5)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [3.8, -1.2, 0], 3)

    # --- 5. lower: a heavier host stores less per gram ---------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.4)
    scale = ValueTracker(8.0 / G.mah_per_gram)
    entries = [(G, "graphite", cfg.CAPACITY), (LFP, "LiFePO₄", cfg.HOST), (LI, "lithium metal", cfg.LITHIUM_ION)]

    def bar_for(k: int) -> VGroup:
        cap, name, col = entries[k]
        y = 1.3 - 1.45 * k
        bar = always_redraw(lambda: Rectangle(width=max(cap.mah_per_gram * scale.get_value(), 0.05), height=0.7,
                                              stroke_width=0, fill_color=col, fill_opacity=0.9)
                            .move_to([-4.2, y, 0], aligned_edge=LEFT))
        label = txt(name, cfg.FONT["small"], col).move_to([-4.2, y + 0.62, 0], aligned_edge=LEFT)
        value = txt(f"{round(cap.mah_per_gram, -1 if cap is LI else 0):.0f} mAh/g", cfg.FONT["small"], cfg.WHITE)
        value.add_updater(lambda m: m.next_to(bar, RIGHT, buff=0.2))
        return VGroup(label, bar, value)

    bars = [bar_for(0), bar_for(1)]
    scene.play(FadeIn(bars[0]), run_time=0.5)
    scene.play(FadeIn(bars[1]), run_time=0.6)
    heavy = chip("heavier host → less per gram", cfg.HOST, cfg.FONT["small"]).move_to([0, 3.2, 0])
    play_in(scene, t, 6, FadeIn(heavy, shift=DOWN * 0.1), run_time=0.6)

    # --- 6. capacity isn't everything ----------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(heavy), scale.animate.set_value(7.4 / LI.mah_per_gram), run_time=1.4)
    bars.append(bar_for(2))
    scene.play(FadeIn(bars[2][0]), FadeIn(bars[2][2]), GrowFromEdge(bars[2][1], LEFT), run_time=1.0)
    ten = txt(f"≈ {round(LI.mah_per_gram / G.mah_per_gram)}× graphite", cfg.FONT["small"], cfg.LITHIUM_ION)
    ten.move_to([2.6, -2.55, 0])
    scene.play(FadeIn(ten), run_time=0.5)
    scene.wait(1.0)
    for b in bars:
        b[1].clear_updaters()
        b[2].clear_updaters()
    scene.play(*[FadeOut(b) for b in bars], FadeOut(ten), run_time=0.5)
    surface = Rectangle(width=4.0, height=0.45, stroke_width=0, fill_color=cfg.LITHIUM_ION, fill_opacity=0.8)
    surface.move_to([-3.4, -2.3, 0])
    sep = Line([-5.6, 0.9, 0], [-1.2, 0.9, 0], stroke_color=cfg.SEPARATOR, stroke_width=5)
    tree = dendrite([-3.4, -2.08, 0], 3.6)
    scene.play(FadeIn(surface), FadeIn(sep), run_time=0.4)
    scene.play(Create(tree), run_time=2.0)
    warn = lines("dendrites:", "short circuits", color=cfg.RED, size=cfg.FONT["small"]).move_to([-3.4, 2.0, 0])
    scene.play(FadeIn(warn), Flash([-3.4, 0.9, 0], color=cfg.RED), run_time=0.6)
    checks = VGroup(*[chip(c, cfg.GREEN, cfg.FONT["small"]) for c in bm.CRITERIA]).arrange(DOWN, buff=0.22)
    checks.move_to([3.4, 0.0, 0])
    scene.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.15) for c in checks], lag_ratio=0.35), run_time=2.4)
    finish(scene, t, fill=lambda s: [Indicate(c, color=cfg.GREEN, scale_factor=1.04) for c in checks])
