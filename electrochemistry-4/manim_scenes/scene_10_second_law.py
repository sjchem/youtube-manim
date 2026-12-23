"""Scene 10 — Faraday's second law.

Three small cells wired in series from one DC supply: silver (grey Ag⁺ ions),
copper (blue Cu²⁺) and aluminium (pale Al³⁺). One electron path threads all
three: gold electrons run from the supply's − terminal into the right-hand
cathode, out of each anode into the next cell's cathode, and back to +. Chip
"same charge through each"; note "aluminium: idealised — in water, hydrogen
would win".

Predict: "which gains the most mass?" and a countdown.

Six electrons: a gold "6 e⁻" over each cell, then the atoms made pile up under
each cathode — 6 silver, 3 copper, 2 aluminium (``em.SECOND.atoms``), each
labelled.

Per mole of electrons: three bars with heights ∝ grams — 107.9 g silver,
31.8 g copper, 9.0 g aluminium (``em.SECOND.shown``) — and under each the
fraction M / z (107.87 / 1, 63.55 / 2, 26.98 / 3). The second law boxed:
"same Q: m ∝ M / z", named "equivalent mass".

1908: a silver cathode thickens while a stopwatch runs and a readout counts
milligrams at 1.118 mg per second (``em.SILVER_AMPERE``) — "the ampere,
defined by silver".
"""

from manim_scenes.lesson_flow import *


class Scene10SecondLaw(Scene):
    def construct(self) -> None:
        play_scene(self)


ION_COLOR = {"Ag": cfg.SILVER, "Cu": cfg.COPPER_ION, "Al": cfg.ALUMINIUM}
NAME = {"Ag": "silver", "Cu": "copper", "Al": "aluminium"}
XS = (-4.9, 0.0, 4.9)


class SeriesCells(VGroup):
    """Three tanks in series: anode left, cathode right in each; electrons run − → right cathode,
    each anode → the next cathode to its left, the left anode → +."""

    def __init__(self, metals=("Ag", "Cu", "Al"), *, y: float = -0.45, top: float = 2.55) -> None:
        super().__init__()
        self.flow = ValueTracker(0.0)
        self.phase, self.clock = 0.0, 0.0
        e_top, link = y + 1.35, y + 1.9
        self.tanks = VGroup()
        self.ions = VGroup()
        self.specs = []
        rng = np.random.default_rng(cfg.SEED + 100)
        for xc, metal in zip(XS, metals):
            tank = RoundedRectangle(width=3.6, height=2.1, corner_radius=0.15, stroke_color=cfg.GLASS, stroke_width=4,
                                    fill_color=cfg.WATER_O, fill_opacity=0.12).move_to([xc, y, 0])
            an = Rectangle(width=0.24, height=2.05, stroke_width=0, fill_color=cfg.PLATINUM if metal != "Ag" else cfg.SILVER,
                           fill_opacity=1).move_to([xc - 1.1, y + 0.32, 0])
            ca = Rectangle(width=0.24, height=2.05, stroke_width=0, fill_color=cfg.STEEL, fill_opacity=1).move_to(
                [xc + 1.1, y + 0.32, 0])
            self.tanks.add(VGroup(tank, an, ca))
            for _ in range(6):
                home = np.array([xc + rng.uniform(-0.7, 0.7), y + rng.uniform(-0.75, 0.55), 0])
                self.ions.add(bead(home, ION_COLOR[metal], 0.1))
                self.specs.append((home, rng.uniform(0, TAU)))
        x_a = [x - 1.1 for x in XS]
        x_c = [x + 1.1 for x in XS]
        paths = [
            [[0.9, top, 0], [x_c[2], top, 0], [x_c[2], e_top, 0]],
            [[x_a[2], e_top, 0], [x_a[2], link, 0], [x_c[1], link, 0], [x_c[1], e_top, 0]],
            [[x_a[1], e_top, 0], [x_a[1], link, 0], [x_c[0], link, 0], [x_c[0], e_top, 0]],
            [[x_a[0], e_top, 0], [x_a[0], top, 0], [-0.9, top, 0]],
        ]
        self.paths = [PolyPath(p) for p in paths]
        self.wires = VGroup(*[VMobject(stroke_color=cfg.WIRE, stroke_width=6).set_points_as_corners(p) for p in paths])
        box = RoundedRectangle(width=1.9, height=0.78, corner_radius=0.12, stroke_color=cfg.GOLD, stroke_width=3,
                               fill_color=cfg.SUPPLY, fill_opacity=1).move_to([0, top, 0])
        self.supply = VGroup(box, charge_mark("+", 32).move_to([-0.6, top, 0]), charge_mark("-", 32).move_to([0.6, top, 0]),
                             txt("DC", cfg.FONT["tiny"], cfg.WHITE).move_to([0, top, 0]))
        self.per = 5
        self.electrons = VGroup(*[bead(ORIGIN, cfg.ELECTRON, 0.075, glow=0.8) for _ in range(4 * self.per)])
        self.add(self.wires, self.tanks, self.ions, self.supply, self.electrons)
        self.cathodes = [np.array([x, y - 1.35, 0]) for x in x_c]
        self.refresh(0.0)
        self.add_updater(lambda m, dt: m.refresh(dt))

    def refresh(self, dt: float) -> None:
        self.clock += dt
        self.phase += 0.3 * self.flow.get_value() * dt
        a = min(1.0, 3 * self.flow.get_value())
        s = np.mod(np.arange(self.per) / self.per + self.phase, 1.0)
        k = 0
        for path in self.paths:
            for q in path.at(s):
                self.electrons[k].move_to(q)
                set_alpha(self.electrons[k], a)
                k += 1
        for ion, (home, ph) in zip(self.ions, self.specs):
            ion.move_to(home + 0.06 * np.array([np.sin(1.6 * self.clock + ph), np.cos(1.2 * self.clock + 2 * ph), 0]))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "Faraday's second law")
    S, SA = em.SECOND, em.SILVER_AMPERE

    # --- 0. three cells in series -----------------------------------------------------------------------------------------------
    cells = SeriesCells(S.metals)
    names = VGroup(*[txt(NAME[m], cfg.FONT["body"], ION_COLOR[m]).move_to([x, -2.0, 0]) for x, m in zip(XS, S.metals)])
    scene.play(FadeIn(cells), run_time=1.0)
    scene.play(FadeIn(names), cells.flow.animate.set_value(1.0), run_time=1.0)
    same = chip("same charge through each", cfg.ELECTRON, cfg.FONT["small"]).move_to([0, -2.75, 0])
    scene.play(FadeIn(same, shift=UP * 0.1), run_time=0.6)
    ideal = note("aluminium: idealised (in water, hydrogen would win)", cfg.MUTED, cfg.FONT["tiny"]).move_to([0, -3.4, 0])
    play_in(scene, t, 1, FadeIn(ideal), run_time=0.6)

    # --- 1. predict ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ask = chip("which gains the most mass?", cfg.GOLD, cfg.FONT["body"]).move_to([0, 3.45, 0])
    scene.play(FadeOut(same), FadeOut(ideal), FadeIn(ask, shift=DOWN * 0.1), run_time=0.5)
    left = time_left(scene, t, 2)
    if left > 3.1:
        scene.wait(left - 3.05)
    countdown(scene, [0, -2.85, 0], 3)

    # --- 2. six electrons: 6, 3, 2 atoms ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ask), FadeOut(names), run_time=0.4)
    sent = VGroup(*[eq(rf"{S.electrons_sent}\,e^-", cfg.FONT["body"], cfg.ELECTRON).move_to([x, -2.0, 0]) for x in XS])
    scene.play(FadeIn(sent, lag_ratio=0.2), run_time=0.8)
    piles = VGroup()
    counts = VGroup()
    for x, metal in zip(XS, S.metals):
        n = S.atoms(metal)
        pile = atom_pile(metal, n, at=[x, -3.6, 0], r=0.19, per_row=6)
        piles.add(pile)
        counts.add(txt(f"{n} atom{'s' if n != 1 else ''}", cfg.FONT["small"], cfg.WHITE).next_to(pile, RIGHT, buff=0.25))
    for k in range(3):
        scene.play(FadeOut(sent[k]), FadeIn(piles[k], lag_ratio=0.15), run_time=1.0)
        scene.play(FadeIn(counts[k]), run_time=0.4)
        scene.wait(0.9)
    play_in(scene, t, 3, Indicate(counts[0], color=cfg.GOLD), run_time=0.8)

    # --- 3. per mole of electrons: 107.9, 31.8, 9.0 g ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    cells.clear_updaters()
    clear(scene, run_time=0.5)
    head = VGroup(txt("one mole of electrons", cfg.FONT["body"], cfg.ELECTRON),
                  txt("through each", cfg.FONT["body"], cfg.ELECTRON)).arrange(DOWN, buff=0.15).move_to([3.2, 1.9, 0])
    scene.play(FadeIn(head), run_time=0.6)
    unit = 0.032
    base_y = -1.2
    bars = VGroup()
    for x, metal in zip(XS, S.metals):
        g = S.shown(metal)
        rect = Rectangle(width=1.8, height=max(g * unit, 0.02), stroke_width=0, fill_color=ION_COLOR[metal] if metal != "Cu"
                         else cfg.COPPER, fill_opacity=0.95)
        rect.move_to([x, base_y + rect.height / 2, 0])
        val = txt(f"{rd.fixed(g, 1)} g", cfg.FONT["body"], cfg.WHITE).next_to(rect, UP, buff=0.2)
        name = txt(NAME[metal], cfg.FONT["small"], cfg.MUTED).next_to([x, base_y, 0], DOWN, buff=0.25)
        bars.add(VGroup(rect, val, name))
    base = Line([-6.4, base_y, 0], [6.4, base_y, 0], stroke_color=cfg.MUTED, stroke_width=3)
    scene.play(Create(base), *[FadeIn(b[2]) for b in bars], run_time=0.6)
    for b in bars:
        scene.play(GrowFromEdge(b[0], DOWN), run_time=1.1)
        scene.play(FadeIn(b[1]), run_time=0.4)
        scene.wait(1.6)
    play_in(scene, t, 4, Indicate(bars[0][1], color=cfg.GOLD), run_time=0.8)

    # --- 4. the second law: m ∝ M / z -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    fracs = VGroup()
    for x, metal, b in zip(XS, S.metals, bars):
        fr = eq(rf"\frac{{{rd.fixed(em.MOLAR_MASS[metal], 2)}}}{{{em.ELECTRONS[metal]}}}", cfg.FONT["body"], cfg.WHITE)
        fracs.add(fr.next_to(b[2], DOWN, buff=0.2))
    scene.play(FadeIn(fracs, lag_ratio=0.2), run_time=1.0)
    law = eq([r"\text{same } Q:", r"m \propto \frac{M}{z}"], cfg.FONT["section"], cfg.WHITE)
    law_box = boxed(law, cfg.RESULT).move_to([3.2, 1.75, 0])
    eqm = txt("equivalent mass", cfg.FONT["small"], cfg.GREEN).next_to(law_box, DOWN, buff=0.25)
    scene.wait(1.0)
    scene.play(FadeOut(head), run_time=0.35)
    scene.play(FadeIn(law_box, scale=1.04), run_time=0.7)
    scene.wait(0.8)
    play_in(scene, t, 5, FadeIn(eqm), run_time=0.6)

    # --- 5. 1908: the ampere defined by silver --------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    year = chip(f"{SA.year}: the ampere, defined by silver", cfg.GOLD, cfg.FONT["body"]).move_to([0, 3.0, 0])
    scene.play(FadeIn(year, shift=DOWN * 0.1), run_time=0.6)
    secs = ValueTracker(0.0)
    plate = Rectangle(width=0.5, height=3.0, stroke_width=0, fill_color=cfg.STEEL, fill_opacity=1).move_to([-4.6, -0.3, 0])
    coat = always_redraw(lambda: Rectangle(width=0.02 + 0.06 * secs.get_value(), height=3.0, stroke_width=0,
                                           fill_color=cfg.SILVER, fill_opacity=1).next_to(plate, RIGHT, buff=0))
    one_a = txt("1 A", cfg.FONT["section"], cfg.CHARGE).next_to(plate, UP, buff=0.3)
    watch = VGroup(txt("time", cfg.FONT["small"], cfg.MUTED), DecimalNumber(0, num_decimal_places=1,
                   font_size=cfg.FONT["title"] * MATH_SCALE, color=cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([-0.6, 0.2, 0])
    s_unit = txt("s", cfg.FONT["body"], cfg.WHITE)
    mass = VGroup(txt("silver", cfg.FONT["small"], cfg.MUTED), DecimalNumber(0, num_decimal_places=3,
                  font_size=cfg.FONT["title"] * MATH_SCALE, color=cfg.SILVER)).arrange(DOWN, buff=0.2).move_to([3.6, 0.2, 0])
    mg = txt("mg", cfg.FONT["body"], cfg.SILVER)
    watch[1].add_updater(lambda m: m.set_value(secs.get_value()))
    mass[1].add_updater(lambda m: m.set_value(SA.mg_per_coulomb * secs.get_value()))
    s_unit.add_updater(lambda m: m.next_to(watch[1], RIGHT, buff=0.3, aligned_edge=DOWN))
    mg.add_updater(lambda m: m.next_to(mass[1], RIGHT, buff=0.3, aligned_edge=DOWN))
    scene.play(FadeIn(plate), FadeIn(coat), FadeIn(one_a), FadeIn(watch), FadeIn(s_unit), FadeIn(mass), FadeIn(mg),
               run_time=0.7)
    scene.play(secs.animate.set_value(1.0), run_time=2.2, rate_func=linear)
    rate = eq(rf"{rd.fixed(SA.mg_per_coulomb, 3)}\ \mathrm{{mg\ of\ silver\ each\ second}}", cfg.FONT["body"], cfg.SILVER)
    rate.move_to([1.6, -2.4, 0])
    scene.play(FadeIn(rate, shift=UP * 0.1), run_time=0.7)
    scene.play(secs.animate.set_value(5.0), run_time=4.0, rate_func=linear)
    finish(scene, t, fill=lambda s: [secs.animate.set_value(5.0 + s)])
