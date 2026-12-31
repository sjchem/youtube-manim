"""Scene 13 — How a metal surface grows.

A grey metal surface seen at a tilt in projected 3D (``nucleation_stage``,
``em.NUCLEATION``): "not one perfect sheet". Copper atoms fall onto it; a few
isolated clusters appear — "nucleus" — then islands spread and merge into one
continuous film while a live counter reads the number of separate islands
(computed from the model each frame). The camera turns slowly.

Two side views, the same 300 atoms each (``em.GROWTH``): left "gentle, steady"
— a flat, dense film (surface diffusion); right "pushed hard" — rough,
branching crystals (diffusion-limited growth). Both labelled "schematic".
Chips: "Faraday: how much" and "materials science: what it becomes".

A lithium cell in cutaway: lithium metal on the left, a dashed separator, the
other electrode on the right; "charged too fast" — a branching dendrite (the
same model, turned sideways) grows across the gap, touches the far electrode,
and a red flash reads "short circuit". Note "schematic".

Thickness: a copper slab on steel with braces "area A" and "thickness d";
m = ρ A d, then d = m / (ρ A). Numbers: d = 0.790 g ÷ (8.96 g/cm³ × 50 cm²)
≈ 17.6 µm boxed (``em.FILM``). A hair's cross-section (70 µm, illustrative)
beside a bar 17.6/70 of its width: "≈ a quarter of a hair".
"""

from manim_scenes.lesson_flow import *


class Scene13Growth(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13", "How a metal surface grows")
    N, G, FI, P = em.NUCLEATION, em.GROWTH, em.FILM, em.PLATING

    # --- 0. a bare surface --------------------------------------------------------------------------------------------------------
    surf, ns = nucleation_stage(at=[0, -0.6, 0], zoom=1.25, yaw=0.45, pitch=0.62)
    show(scene, surf, 1.0)
    not_sheet = txt("not one perfect sheet", cfg.FONT["body"], cfg.GOLD).move_to([0, 3.1, 0])
    scene.play(*surf.turn(yaw=0.5), run_time=2.4)
    play_in(scene, t, 1, FadeIn(not_sheet, shift=DOWN * 0.1), *surf.turn(yaw=0.55), run_time=2.0)

    # --- 1. nuclei, islands, a film ----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    count = Integer(0, font_size=cfg.FONT["title"] * MATH_SCALE, color=cfg.COPPER)
    count_l = txt("islands", cfg.FONT["body"], cfg.COPPER)
    counter = VGroup(count_l, count).arrange(DOWN, buff=0.2).move_to([5.6, 1.6, 0])
    count.add_updater(lambda m: m.set_value(N.islands(float(ns.cover()))).next_to(count_l, DOWN, buff=0.2))
    scene.play(FadeOut(not_sheet), FadeIn(counter), run_time=0.5)
    scene.play(ns.cover.to(surf, 0.05), *surf.turn(yaw=0.65), run_time=2.4, rate_func=linear)
    nuc = ns.label(txt("nucleus", cfg.FONT["small"], cfg.WHITE), ns.grid[0], UP * 1.0)
    scene.play(surf.fade(nuc, 1.0), run_time=0.5)
    scene.wait(1.0)
    scene.play(surf.fade(nuc, 0.0), ns.cover.to(surf, 0.45), *surf.turn(yaw=0.8), run_time=3.5, rate_func=linear)
    scene.play(ns.cover.to(surf, 1.0), *surf.turn(yaw=0.95), run_time=3.0, rate_func=linear)
    film = txt("one continuous film", cfg.FONT["body"], cfg.COPPER).move_to([0, 3.1, 0])
    play_in(scene, t, 2, FadeIn(film, shift=DOWN * 0.1), run_time=0.6)

    # --- 2. gentle vs pushed hard ------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    count.clear_updaters()
    hide(scene, surf, 0.6, FadeOut(VGroup(film, counter)))
    shown = ValueTracker(0.0)
    base_y = -2.75
    left = GrowthPanel(G.compact, shown.get_value, at=[-3.4, base_y, 0], width=4.4, rows=80)
    right = GrowthPanel(G.branching, shown.get_value, at=[3.4, base_y, 0], width=4.4, rows=80)
    names = VGroup(txt("gentle, steady", cfg.FONT["body"], cfg.GREEN).next_to(left.base, DOWN, buff=0.25),
                   txt("pushed hard", cfg.FONT["body"], cfg.HOT).next_to(right.base, DOWN, buff=0.25))
    scene.play(FadeIn(left), FadeIn(right), FadeIn(names), run_time=0.7)
    scene.play(shown.animate.set_value(1.0), run_time=7.0, rate_func=linear)
    tags = VGroup(txt("smooth, fine-grained", cfg.FONT["small"], cfg.GREEN).next_to(left.base, UP, buff=1.6),
                  txt("rough, branching", cfg.FONT["small"], cfg.HOT).move_to([3.4, 3.35, 0]))
    schem = note("schematic", cfg.MUTED, cfg.FONT["tiny"]).move_to([-3.4, 2.6, 0])
    scene.play(FadeIn(tags), FadeIn(schem), run_time=0.6)
    play_in(scene, t, 3, Indicate(tags[1], color=cfg.HOT), run_time=0.8)

    # --- 3. same mass, different metal ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    same = chip(f"same {G.atoms} atoms each", cfg.WHITE, cfg.FONT["small"]).move_to([-3.4, 0.6, 0])
    scene.play(FadeOut(tags[0]), run_time=0.3)
    scene.play(FadeIn(same), run_time=0.5)
    scene.wait(0.8)
    how = chip("Faraday: how much", cfg.CHARGE, cfg.FONT["small"]).move_to([-3.4, 2.0, 0])
    what = chip("materials science: what it becomes", cfg.GIBBS, cfg.FONT["small"]).move_to([-3.4, 3.1, 0])
    fit_width(what, 6.6)
    scene.play(FadeOut(schem), run_time=0.3)
    scene.play(FadeIn(how, shift=DOWN * 0.1), run_time=0.5)
    scene.wait(0.6)
    play_in(scene, t, 4, FadeIn(what, shift=DOWN * 0.1), run_time=0.5)

    # --- 4. lithium dendrites ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for p in (left, right):
        p.clear_updaters()
    clear(scene, run_time=0.5)
    grow = ValueTracker(0.0)
    dend = GrowthPanel(G.branching, grow.get_value, at=ORIGIN, width=3.4, rows=80, color=cfg.LITHIUM)
    dend.rotate(-PI / 2, about_point=dend.base.get_center())
    dend.shift(np.array([-4.2, -0.4, 0]) - dend.base.get_center())
    dend.base.set_fill(cfg.SILVER)
    reach = max(sq.get_center()[0] for sq in dend.squares) + dend.cell / 2
    li = Rectangle(width=0.5, height=3.8, stroke_width=0, fill_color=cfg.SILVER, fill_opacity=1)
    li.next_to(dend.base, LEFT, buff=0)
    far = Rectangle(width=0.5, height=3.8, stroke_width=0, fill_color=cfg.GIBBS, fill_opacity=0.9)
    far.move_to([reach + 0.25, -0.4, 0])
    sep_x = (dend.base.get_right()[0] + far.get_left()[0]) / 2 + 0.4
    sep = DashedLine([sep_x, 1.6, 0], [sep_x, -2.4, 0], stroke_color=cfg.MUTED, stroke_width=4, dash_length=0.15)
    labs = VGroup(txt("lithium metal", cfg.FONT["small"], cfg.SILVER).next_to(li, DOWN, buff=0.3),
                  txt("separator", cfg.FONT["small"], cfg.MUTED).next_to(sep, UP, buff=0.25),
                  txt("other electrode", cfg.FONT["small"], cfg.GIBBS).next_to(far, DOWN, buff=0.3))
    fast = chip("charged too fast", cfg.HOT, cfg.FONT["small"]).move_to([4.4, 0.6, 0])
    scene.play(FadeIn(li), FadeIn(dend), FadeIn(far), Create(sep), FadeIn(labs), run_time=0.8)
    scene.play(FadeIn(fast, shift=DOWN * 0.1), run_time=0.5)
    scene.play(grow.animate.set_value(1.0), run_time=5.0, rate_func=linear)
    tip = max(dend.squares, key=lambda s: s.get_center()[0]).get_center()
    short = txt("short circuit", cfg.FONT["section"], cfg.RED).move_to([4.4, 2.0, 0])
    scene.play(Flash(tip, color=cfg.RED, line_length=0.5, flash_radius=0.4, num_lines=14), FadeIn(short, scale=1.1),
               run_time=0.8)
    den = txt("dendrites", cfg.FONT["body"], cfg.LITHIUM).move_to([4.4, -0.7, 0])
    schem2 = note("schematic", cfg.MUTED, cfg.FONT["tiny"]).move_to([4.4, -1.4, 0])
    play_in(scene, t, 5, FadeIn(den), FadeIn(schem2), run_time=0.5)

    # --- 5. thickness: m = ρ A d -----------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    dend.clear_updaters()
    clear(scene, run_time=0.5)
    slab = film_section(at=[-3.2, 0.2, 0], width=5.2, film=0.7)
    a_brace = Brace(slab.coat, UP, buff=0.12, color=cfg.WHITE)
    a_lab = eq(r"\text{area } A", cfg.FONT["body"], cfg.WHITE).next_to(a_brace, UP, buff=0.12)
    d_brace = Brace(slab.coat, RIGHT, buff=0.12, color=cfg.DENSITY)
    d_lab = eq(r"\text{thickness } d", cfg.FONT["body"], cfg.DENSITY).next_to(d_brace, RIGHT, buff=0.12)
    scene.play(FadeIn(slab), run_time=0.5)
    scene.play(GrowFromCenter(a_brace), FadeIn(a_lab), GrowFromCenter(d_brace), FadeIn(d_lab), run_time=0.8)
    f1 = eq([r"m", "=", r"\rho", r"A", r"d"], cfg.FONT["title"], cfg.WHITE).move_to([3.4, -1.3, 0])
    f1[0].set_color(cfg.COPPER)
    f1[4].set_color(cfg.DENSITY)
    f2 = eq([r"d", "=", r"\frac{m}{\rho\, A}"], cfg.FONT["title"], cfg.WHITE).move_to([3.4, -1.3, 0])
    f2[0].set_color(cfg.DENSITY)
    scene.play(FadeIn(f1, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.2)
    play_in(scene, t, 6, TransformMatchingTex(f1, f2), run_time=1.0)

    # --- 6. 0.790 g over 50 cm² → 17.6 µm, a quarter of a hair -----------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    num = eq([r"d", "=", rf"\frac{{{rd.fixed(P.mass, 3)}\ \mathrm{{g}}}}{{{rd.fixed(FI.density, 2)}\ \mathrm{{g/cm^3}}"
                         rf" \times {rd.fixed(FI.area)}\ \mathrm{{cm^2}}}}"], cfg.FONT["section"], cfg.WHITE)
    num[0].set_color(cfg.DENSITY)
    num.move_to([0, 2.2, 0])
    res = eq(rf"d \approx {rd.fixed(FI.thickness_um, 1)}\ \mu\mathrm{{m}}", cfg.FONT["title"], cfg.WHITE)
    res_box = boxed(res, cfg.RESULT).move_to([0, 0.55, 0])
    scene.play(FadeIn(num, shift=UP * 0.1), run_time=0.8)
    scene.wait(2.4)
    scene.play(FadeIn(res_box, scale=1.04), run_time=0.8)
    scene.wait(1.6)
    hair_w = 3.0
    hair = Circle(radius=hair_w / 2, stroke_color="#C9A27E", stroke_width=4, fill_color="#5B4636", fill_opacity=0.9)
    hair.move_to([-4.0, -1.9, 0]).stretch(0.5, 1)
    bar = Rectangle(width=hair_w * FI.hair_fraction, height=1.5, stroke_width=0, fill_color=cfg.COPPER, fill_opacity=1)
    bar.move_to([0.0, -1.9, 0])
    hair_t = txt(f"hair ≈ {rd.fixed(FI.hair_um)} µm", cfg.FONT["small"], cfg.MUTED).next_to(hair, DOWN, buff=0.3)
    film_t = txt("our film", cfg.FONT["small"], cfg.COPPER).next_to(bar, DOWN, buff=0.3)
    scene.play(FadeIn(hair), FadeIn(hair_t), run_time=0.6)
    scene.play(GrowFromEdge(bar, LEFT), FadeIn(film_t), run_time=0.7)
    quarter = txt("≈ a quarter of a hair", cfg.FONT["body"], cfg.GOLD).move_to([4.3, -1.9, 0])
    illus = note("hair width illustrative", cfg.MUTED, cfg.FONT["tiny"]).next_to(quarter, DOWN, buff=0.3)
    scene.play(FadeIn(quarter), FadeIn(illus), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(res, color=cfg.GREEN, scale_factor=1.04)])
