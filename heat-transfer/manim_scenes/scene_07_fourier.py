"""Scene 07 — Fourier's law. A slab seen edge-on, coloured hot (left face) to
cold (right face), with a teal "1 mm" brace and a white, navy-outlined temperature line
falling by "2 °C" across it. Coral heat-flux arrows run through the slab. A
knob doubles the drop: the temperature line steepens and the arrows double in
length ("flux ∝ gradient"). Then the law, large and painted by quantity:
q''_y = −k dT/dy, with "k: thermal conductivity" and the minus sign circled red
over a y-axis that points toward the cold side ("T falls along y, so heat flows
along +y"). On a clean screen: the steel substitution 15 × 2 / 0.001 = 30 000
W/m² (boxed), then wood 0.15 → 300 W/m², with two bars showing "×100 less".
Finally a log-scale ladder of conductivities, one material at a time (copper,
aluminium, steel, glass, water, deposit, wood, still air), ending on still air
glowing: "an excellent insulator".
"""

from manim_scenes.lesson_flow import *

SL = hm.SLAB
SLAB_C = np.array([-3.2, 0.1, 0])
SLAB_W, SLAB_H = 2.6, 4.0


class Scene07Fourier(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "Fourier's law")
    drop = Knob(1.0)          # multiples of the 2 K drop
    slab = Strip(SLAB_C + LEFT * SLAB_W / 2, SLAB_W, SLAB_H, lambda s: 0.85 - 0.6 * drop() * np.asarray(s) / 2,
                 cells=40)
    top_y = SLAB_C[1] + SLAB_H / 2
    brace = BraceBetweenPoints(SLAB_C + LEFT * SLAB_W / 2 + DOWN * SLAB_H / 2,
                               SLAB_C + RIGHT * SLAB_W / 2 + DOWN * SLAB_H / 2, DOWN, color=cfg.GEOM)
    thick = txt(f"{fx(SL.thickness * 1000)} mm", cfg.FONT["label"], cfg.GEOM).next_to(brace, DOWN, buff=0.12)
    scene.play(FadeIn(slab), run_time=0.8)
    scene.play(GrowFromCenter(brace), FadeIn(thick), run_time=0.8)

    def t_line():
        a = SLAB_C + LEFT * SLAB_W / 2 + UP * 1.2
        b = SLAB_C + RIGHT * SLAB_W / 2 + UP * (1.2 - 0.9 * drop())
        outline = Line(a, b, stroke_color=cfg.BG, stroke_width=11)
        trace = Line(a, b, stroke_color=cfg.WHITE, stroke_width=5)
        endpoints = [Dot(point, color=cfg.WHITE).set_stroke(cfg.BG, width=3) for point in (a, b)]
        return VGroup(outline, trace, *endpoints)

    line = live(VGroup(), t_line)
    hot_lab = txt("hotter", cfg.FONT["small"], cfg.HOT).next_to(slab, LEFT, buff=0.25)
    cold_lab = txt("colder", cfg.FONT["small"], cfg.COLD).next_to(slab, RIGHT, buff=0.25)
    dt_lab = eq(rf"\Delta T = {fx(SL.delta_t)}\ \mathrm{{K}}", cfg.FONT["label"], cfg.TEMP).move_to([SLAB_C[0], top_y + 0.45, 0])
    scene.add(line)
    play_in(scene, t, 1, FadeIn(line), FadeIn(hot_lab), FadeIn(cold_lab), FadeIn(dt_lab), run_time=0.9)

    # --- 1. flux ∝ gradient; the constant is k ---------------------------------------------------------------------
    beat(scene, t, 1)
    ys = (-1.2, -0.4, 0.4)

    def flux_arrows():
        group = VGroup()
        for y in ys:
            a = SLAB_C + LEFT * 1.0 + UP * y
            group.add(VecArrow(a, a + RIGHT * 1.0 * drop(), cfg.HEAT, width=0.1, tip_len=0.28, live=False))
        return group

    arrows = live(VGroup(), flux_arrows)
    flux_name = VGroup(txt("heat flux", cfg.FONT["body"], cfg.HEAT), eq(r"q''", cfg.FONT["section"], cfg.HEAT))
    flux_name.arrange(RIGHT, buff=0.3).move_to([3.6, 2.0, 0])
    per = txt("heat per square metre, per second", cfg.FONT["small"], cfg.WHITE).next_to(flux_name, DOWN, buff=0.25)
    unit = eq(r"\mathrm{W/m^2}", cfg.FONT["label"], cfg.MUTED).next_to(per, DOWN, buff=0.2)
    scene.add(arrows)
    scene.play(FadeIn(arrows), FadeIn(flux_name), run_time=0.9)
    scene.play(FadeIn(per), FadeIn(unit), run_time=0.7)
    scene.wait(1.0)
    double = txt("double the drop", cfg.FONT["small"], cfg.TEMP).move_to([3.6, -0.9, 0])
    scene.play(FadeIn(double), run_time=0.5)
    scene.play(drop.to(slab, 2.0), run_time=2.0)
    prop = eq(r"q'' \propto \frac{dT}{dy}", cfg.FONT["section"], cfg.WHITE).move_to([3.6, -2.2, 0])
    paint(prop, {})
    scene.play(FadeIn(prop, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.0)
    play_in(scene, t, 2, drop.to(slab, 1.0), run_time=1.2)

    # --- 2. Fourier's law and its minus sign --------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(flux_name, per, unit, double, prop)), run_time=0.5)
    law = eq([r"q''_y", r"=", r"-", r"k", r"\frac{dT}{dy}"], cfg.FONT["hero"], cfg.WHITE)
    paint(law, {0: cfg.HEAT, 3: cfg.PROP, 4: cfg.TEMP})
    law_box = boxed(law).move_to([3.5, 1.4, 0])
    scene.play(FadeIn(law_box, scale=1.05), run_time=0.9)
    k_name = txt("k: thermal conductivity", cfg.FONT["small"], cfg.PROP).next_to(law_box, DOWN, buff=0.35)
    scene.play(FadeIn(k_name), run_time=0.6)
    scene.wait(2.0)
    ring = Circle(radius=0.38, stroke_color=cfg.RED, stroke_width=5).move_to(law[2])
    axis = Arrow(SLAB_C + LEFT * 1.1 + DOWN * 2.6, SLAB_C + RIGHT * 1.5 + DOWN * 2.6, buff=0, color=cfg.MUTED,
                 stroke_width=4)
    y_lab = eq("y", cfg.FONT["label"], cfg.MUTED).next_to(axis, RIGHT, buff=0.12)
    sign = txt("T falls along y → heat flows along +y", cfg.FONT["small"], cfg.WHITE).move_to([3.5, -1.75, 0])
    fit_width(sign, 7.0)
    scene.play(FadeOut(brace), FadeOut(thick), run_time=0.4)
    scene.play(Create(ring), GrowArrow(axis), FadeIn(y_lab), run_time=0.8)
    play_in(scene, t, 3, FadeIn(sign, shift=UP * 0.1), run_time=0.7)

    # --- 3. steel: thirty kilowatts per square metre --------------------------------------------------------------------------
    beat(scene, t, 3)
    line.clear_updaters()
    arrows.clear_updaters()
    clear(scene, run_time=0.6)
    head = txt("steel wall", cfg.FONT["section"], cfg.STEEL).move_to([0, 2.6, 0])
    sub = eq([r"q''", r"=", rf"{fx(hm.STEEL.k)}", r"\times", rf"\frac{{{fx(SL.delta_t)}}}{{{fx(SL.thickness, 3)}}}"],
             cfg.FONT["hero"], cfg.WHITE).move_to([0, 0.9, 0])
    paint(sub, {0: cfg.HEAT, 2: cfg.PROP, 4: cfg.TEMP})
    units = txt("k in W/(m·K) · ΔT in K · thickness in m", cfg.FONT["tiny"], cfg.MUTED).next_to(sub, DOWN, buff=0.35)
    scene.play(FadeIn(head), FadeIn(sub), run_time=0.9)
    scene.play(FadeIn(units), run_time=0.5)
    scene.wait(1.2)
    answer = boxed(eq(rf"q'' = {rd.grouped(SL.flux(hm.STEEL))}\ \mathrm{{W/m^2}}", cfg.FONT["section"], cfg.RESULT))
    answer.move_to([0, -1.6, 0])
    scene.play(FadeIn(answer, scale=1.08), run_time=0.8)
    kw = txt(f"= {fx(SL.steel_kw)} kW through every square metre", cfg.FONT["small"], cfg.WHITE).next_to(answer, DOWN, buff=0.3)
    play_in(scene, t, 4, FadeIn(kw), run_time=0.7)

    # --- 4. wood: three hundred watts, a hundred times less --------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    rows = VGroup()
    for k, (mat, color, value, label) in enumerate(((hm.STEEL, cfg.STEEL, SL.flux(hm.STEEL), rf"{rd.grouped(SL.flux(hm.STEEL))}"),
                                                    (hm.WOOD, mu.mix(cfg.WOOD, cfg.WHITE, 0.35), SL.flux(hm.WOOD),
                                                     rf"{fx(SL.flux(hm.WOOD))}"))):
        y = 1.2 - 1.9 * k
        name = txt(mat.name, cfg.FONT["label"], color).move_to([-5.2, y, 0])
        kval = eq(rf"k = {fx(mat.k, 0 if mat.k >= 1 else 2)}", cfg.FONT["label"], cfg.PROP).move_to([-2.6, y, 0])
        bar = hbar(max(6.0 * value / SL.flux(hm.STEEL), 0.06), cfg.HEAT, 0.55).move_to([-0.9, y, 0], aligned_edge=LEFT)
        val = eq(rf"{label}\ \mathrm{{W/m^2}}", cfg.FONT["label"], cfg.WHITE).next_to(bar, DOWN, buff=0.18).align_to(bar, LEFT)
        rows.add(VGroup(name, kval, bar, val))
    for row in rows:
        scene.play(FadeIn(row[0]), FadeIn(row[1]), run_time=0.5)
        scene.play(GrowFromEdge(row[2], LEFT), FadeIn(row[3]), run_time=0.9)
        scene.wait(0.8)
    less = boxed(eq(rf"\times\,{fx(SL.flux(hm.STEEL) / SL.flux(hm.WOOD))}\ \text{{less}}", cfg.FONT["section"], cfg.RESULT))
    less.move_to([3.6, -2.6, 0])
    play_in(scene, t, 5, FadeIn(less, scale=1.08), run_time=0.8)

    # --- 5. the conductivity ladder (log scale) ------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    lo, hi = -2, 3          # log10 range of k
    x0, x1 = -5.6, 5.4

    def x_of(k):
        return x0 + (x1 - x0) * (math.log10(k) - lo) / (hi - lo)

    axis = Arrow([x0 - 0.2, -2.4, 0], [x1 + 0.4, -2.4, 0], buff=0, color=cfg.MUTED, stroke_width=4)
    ticks = VGroup()
    for p in range(lo, hi + 1):
        mark = Line([x_of(10 ** p), -2.5, 0], [x_of(10 ** p), -2.3, 0], color=cfg.MUTED, stroke_width=3)
        lab = eq(rf"10^{{{p}}}", 30 / MATH_SCALE, cfg.MUTED).next_to(mark, DOWN, buff=0.12)
        ticks.add(mark, lab)
    k_lab = eq(r"k\ \ \mathrm{W/(m\,K)}", cfg.FONT["small"], cfg.PROP).move_to([0, -3.35, 0])
    scene.play(GrowArrow(axis), FadeIn(ticks), FadeIn(k_lab), run_time=0.8)
    stems = VGroup()
    for k, mat in enumerate(hm.LADDER):
        x = x_of(mat.k)
        height = {"copper": 2.5, "aluminium": 1.3, "stainless steel": 1.9, "glass": 2.7, "water": 1.75,
                  "deposit": 1.0, "wood": 2.45, "air": 1.6}[mat.name]
        color = cfg.FOUL if mat is hm.DEPOSIT else (cfg.COLD if mat in (hm.WATER, hm.AIR) else cfg.PROP)
        stem = Line([x, -2.4, 0], [x, -2.4 + height, 0], color=color, stroke_width=3)
        dot = Dot([x, -2.4 + height, 0], color=color, radius=0.08)
        name = txt("still air" if mat is hm.AIR else mat.name, cfg.FONT["tiny"], color).next_to(dot, UP, buff=0.1)
        stems.add(VGroup(stem, dot, name))
    for stem in stems:
        scene.play(Create(stem[0]), FadeIn(stem[1]), FadeIn(stem[2], shift=UP * 0.05), run_time=0.45)
    air = stems[-1]
    insulator = txt("still air: an excellent insulator", cfg.FONT["body"], cfg.COLD).move_to([0, 2.55, 0])
    ring = glow_frame(air[2], cfg.COLD, buff=0.12)
    scene.wait(0.8)
    scene.play(Create(ring), FadeIn(insulator, shift=UP * 0.1), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(insulator, color=cfg.COLD, scale_factor=1.04)])
