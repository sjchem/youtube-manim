"""Scene 15 — How chemistry protects metals.

The question: "can electrochemistry stop it?".

Paint: a steel bar under a green paint layer; a water drop lands and sits on
the paint; chip "barrier: no electrolyte, no cell".

Galvanizing: a steel bar with a grey zinc coat under a water film; a scratch
opens in the coat so steel shows through. Predict: "scratched: which metal
corrodes?" with a countdown.

The potential ladder (``bm.E_STD``): Zn at −0.76 V sits below Fe at −0.44 V; chip
"zinc gives up electrons first" (``bm.PROTECT.sacrificed``). Back at the
scratch: the zinc edges dissolve (Zn²⁺ beads leave into the water), gold
electrons run through the metal into the exposed steel, "steel: the protected
cathode".

Sacrificial anodes: a ship hull in sea water (``HullView``) with three zinc
blocks that shrink as Zn²⁺ drifts away; electrons flow into the hull; boxed "1 A
for a year ≈ 10.7 kg of zinc" (``bm.PROTECT.zinc_kg``); "blocks are replaced".

Impressed current: a DC supply wired between an inert anode and the hull
pushes electrons into the steel; chip "impressed-current cathodic protection".

Passivation: stainless steel "≥ 10.5 % chromium" (``bm.CHROMIUM_MIN_PERCENT``):
a thin, even, teal oxide film seals the surface (labelled "compact film · a few
nm, drawn thicker") beside loose red-brown rust "porous rust"; purple Cl⁻ nicks
the film at one spot: "salt can break it locally".

Close: the five strategies (``bm.STRATEGIES``) as chips; "we redirect electron
transfer, so the metal we care about survives".
"""

from manim_scenes.lesson_flow import *


# The galvanized coat: zinc's colour, lightened so it reads against the steel.
COAT = mu.mix(cfg.ZINC, cfg.WHITE, 0.5)
COAT_EDGE = mu.shade(cfg.ZINC, 0.6)


class Scene15Protect(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "15", "How chemistry protects metals")
    E = bm.E_STD

    # --- 0. the question --------------------------------------------------------------------------------------------
    ask = txt("can electrochemistry stop it?", cfg.FONT["section"], cfg.GOLD).move_to([0, 0.4, 0])
    scene.play(FadeOut(head), FadeIn(ask, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 1, Indicate(ask, color=cfg.GOLD, scale_factor=1.04), run_time=1.0)

    # --- 1. a barrier: paint ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ask), run_time=0.3)
    steel = Rectangle(width=9.0, height=1.2, stroke_width=0, fill_color=cfg.IRON_METAL, fill_opacity=1).move_to([0, -1.2, 0])
    paint = Rectangle(width=9.0, height=0.3, stroke_width=0, fill_color=cfg.PAINT, fill_opacity=1).next_to(steel, UP, buff=0)
    scene.play(FadeIn(steel), FadeIn(paint, shift=DOWN * 0.1), run_time=0.6)
    drop = Circle(radius=0.32, stroke_color="#CDEBFA", stroke_width=3, fill_color=cfg.ELECTROLYTE, fill_opacity=0.5)
    drop.move_to([0, 2.2, 0])
    scene.play(FadeIn(drop), run_time=0.3)
    scene.play(drop.animate.move_to(paint.get_top() + UP * 0.22).stretch(1.6, 0).stretch(0.6, 1), run_time=0.9,
               rate_func=rush_into)
    bar_t = chip("barrier: no electrolyte, no cell", cfg.PAINT, cfg.FONT["small"]).move_to([0, 2.4, 0])
    play_in(scene, t, 2, FadeIn(bar_t, shift=DOWN * 0.1), run_time=0.6)

    # --- 2. galvanizing; predict: scratched -------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(bar_t), FadeOut(drop), FadeOut(paint), run_time=0.4)
    eat = ValueTracker(0.0)
    gap0 = 0.35
    zl = always_redraw(lambda: Rectangle(width=4.5 - gap0 - 0.9 * eat.get_value(), height=0.3, stroke_width=2, stroke_color=COAT_EDGE,
                                         fill_color=COAT, fill_opacity=1)
                       .move_to(steel.get_corner(UL), aligned_edge=DL).set_z_index(1))
    zr = always_redraw(lambda: Rectangle(width=4.5 - gap0 - 0.9 * eat.get_value(), height=0.3, stroke_width=2, stroke_color=COAT_EDGE,
                                         fill_color=COAT, fill_opacity=1)
                       .move_to(steel.get_corner(UR), aligned_edge=DR).set_z_index(1))
    film = Rectangle(width=9.0, height=1.1, stroke_width=0, fill_color=cfg.ELECTROLYTE, fill_opacity=0.3)
    film.next_to(steel, UP, buff=0)
    steel.set_z_index(1)
    zinc_t = txt("zinc coat", cfg.FONT["small"], COAT).next_to(steel.get_corner(UR) + UP * 0.15, RIGHT, buff=0.25)
    water_t = txt("water", cfg.FONT["small"], cfg.WATER_O).next_to(steel.get_corner(UR) + UP * 0.85, RIGHT, buff=0.25)
    steel_t = txt("steel", cfg.FONT["small"], cfg.IRON_METAL).move_to([-3.4, -2.25, 0])
    scene.add(zl, zr)
    scene.play(FadeIn(film), FadeIn(zinc_t), FadeIn(steel_t), FadeIn(water_t), run_time=0.6)
    scratch = txt("scratch", cfg.FONT["small"], cfg.GOLD).move_to([0, 0.95, 0])
    pointer = Arrow(scratch.get_bottom(), steel.get_top() + UP * 0.05, buff=0.08, color=cfg.GOLD, stroke_width=4)
    scene.play(FadeIn(scratch), GrowArrow(pointer), run_time=0.5)
    q = lines("scratched:", "which metal corrodes?", color=cfg.GOLD, size=cfg.FONT["small"]).move_to([3.6, 2.4, 0])
    scene.play(FadeIn(q), run_time=0.4)
    left = time_left(scene, t, 3)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [-3.6, 2.4, 0], 3)

    # --- 3. the zinc: lower on the ladder -----------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(q), FadeOut(scratch), FadeOut(pointer), run_time=0.3)
    zl.clear_updaters()
    zr.clear_updaters()
    scene.play(FadeOut(zinc_t), FadeOut(steel_t), FadeOut(water_t), *[m.animate.shift(DOWN * 6) for m in (steel, zl, zr, film)],
               run_time=0.6)
    lad_x, unit, y0 = -1.6, 6.0, -1.2
    yv = lambda v: y0 + (v - E["Zn"] + 0.12) * unit
    rail = Line([lad_x, yv(E["Zn"] - 0.12), 0], [lad_x, yv(E["Fe"] + 0.12), 0], stroke_color=cfg.MUTED, stroke_width=4)
    rungs = VGroup()
    for sym, col in (("Zn", cfg.ZINC), ("Fe", cfg.IRON_METAL)):
        y = yv(E[sym])
        rungs.add(VGroup(Line([lad_x - 0.4, y, 0], [lad_x + 0.4, y, 0], stroke_color=col, stroke_width=6),
                         txt(f"{sym}  {rd.signed(E[sym], 2)} V", cfg.FONT["body"], col).move_to([lad_x + 2.3, y, 0])))
    head_t = note("reduction potential").next_to(rail, UP, buff=0.2)
    scene.play(Create(rail), FadeIn(head_t), run_time=0.5)
    scene.play(FadeIn(rungs[1]), run_time=0.5)
    scene.play(FadeIn(rungs[0]), run_time=0.5)
    first = chip("zinc gives up electrons first", cfg.ZINC, cfg.FONT["small"]).move_to([lad_x + 2.0, -3.0, 0])
    assert bm.PROTECT.sacrificed == "Zn"
    scene.play(FadeIn(first, shift=UP * 0.1), Indicate(rungs[0][1], color=cfg.ZINC), run_time=0.8)
    scene.wait(2.4)
    scene.play(FadeOut(VGroup(rail, rungs, head_t, first)), run_time=0.4)
    scene.play(*[m.animate.shift(UP * 6) for m in (steel, zl, zr, film)], run_time=0.6)
    scene.play(FadeIn(zinc_t), FadeIn(steel_t), FadeIn(water_t), run_time=0.3)
    zl.add_updater(lambda m: m.become(Rectangle(width=4.5 - gap0 - 0.9 * eat.get_value(), height=0.3, stroke_width=2, stroke_color=COAT_EDGE,
                                                 fill_color=COAT, fill_opacity=1)
                                       .move_to(steel.get_corner(UL), aligned_edge=DL).set_z_index(1)))
    zr.add_updater(lambda m: m.become(Rectangle(width=4.5 - gap0 - 0.9 * eat.get_value(), height=0.3, stroke_width=2, stroke_color=COAT_EDGE,
                                                 fill_color=COAT, fill_opacity=1)
                                       .move_to(steel.get_corner(UR), aligned_edge=DR).set_z_index(1)))
    run = ValueTracker(0.0)

    def e_spot(k: int):
        side = -1 if k % 2 else 1
        s = np.mod(k / 6 + run.get_value(), 1.0)
        x0 = side * (gap0 + 0.9 * eat.get_value() + 0.3)
        return np.array([x0 * (1 - s), steel.get_top()[1] - 0.25, 0])

    els = always_redraw(lambda: VGroup(*[bead(e_spot(k), cfg.ELECTRON, 0.08, glow=1.0) for k in range(6)]))
    ions = always_redraw(lambda: VGroup(*[bead(np.array([(-1 if k % 2 else 1) * (gap0 + 0.9 * eat.get_value() + 0.1),
                                                         steel.get_top()[1] + 0.35 + 0.6 * np.mod(k / 6 + run.get_value(), 1.0),
                                                         0]), cfg.ZINC_ION, 0.09) for k in range(6)]))
    scene.add(els, ions)
    scene.play(eat.animate.set_value(1.0), run.animate.set_value(3.0), run_time=4.0, rate_func=linear)
    cath = chip("steel: the protected cathode", cfg.CATHODIC, cfg.FONT["small"]).move_to([0, 2.4, 0])
    play_in(scene, t, 4, FadeIn(cath, shift=DOWN * 0.1), run.animate.set_value(4.5), run_time=2.0, rate_func=linear)

    # --- 4. sacrificial anodes on a ship -----------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in (zl, zr, els, ions):
        m.clear_updaters()
    clear(scene, run_time=0.5)
    hull = HullView(at=[0, -0.4, 0], w=7.0)
    scene.play(FadeIn(hull), run_time=0.7)
    blocks_t = txt("sacrificial zinc", cfg.FONT["small"], cfg.ZINC).move_to([5.05, -3.32, 0])
    zinc_pointer = Line(blocks_t.get_top() + UP * 0.12, [1.85, -1.94, 0], stroke_color=cfg.ZINC, stroke_width=2.2)
    zinc_tag = VGroup(blocks_t, zinc_pointer)
    scene.play(FadeIn(zinc_tag), hull.flow.animate.set_value(1.0), run_time=0.6)
    scene.play(hull.wear.animate.set_value(0.6), run_time=5.0, rate_func=linear)
    kg = boxed(txt(f"{bm.PROTECT.amps:g} A for a year ≈ {rd.fixed(bm.PROTECT.zinc_kg, 1)} kg of zinc", cfg.FONT["body"], cfg.RESULT))
    kg.move_to([0, 2.75, 0])
    scene.play(FadeIn(kg, shift=DOWN * 0.1), run_time=0.7)
    repl = note("so the blocks are replaced").move_to([-2.2, -3.32, 0])
    play_in(scene, t, 5, FadeIn(repl), hull.wear.animate.set_value(0.85), run_time=3.0, rate_func=linear)

    # --- 5. impressed current ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(kg), FadeOut(repl), FadeOut(zinc_tag), hull.flow.animate.set_value(0.0), run_time=0.4)
    supply = supply_badge(label="DC").move_to([4.6, 2.3, 0])
    anode = Rectangle(width=0.3, height=1.0, stroke_width=0, fill_color="#5B6470", fill_opacity=1).move_to([5.2, -1.4, 0])
    w1 = Line(supply.get_bottom(), anode.get_top(), stroke_color="#9FB3C2", stroke_width=4)
    w2 = VMobject(stroke_color="#9FB3C2", stroke_width=4).set_points_as_corners(
        [supply.get_left(), [1.2, supply.get_left()[1], 0], [1.2, 0.6, 0]])
    an_t = txt("inert anode", cfg.FONT["tiny"], cfg.MUTED).move_to([5.2, -3.18, 0])
    scene.play(FadeIn(supply), FadeIn(anode), Create(w1), Create(w2), FadeIn(an_t), run_time=0.8)
    path = PolyPath([supply.get_left(), [1.2, supply.get_left()[1], 0], [1.2, 0.6, 0]])
    ph = ValueTracker(0.0)
    push = bead_train(path, ph, 5)
    scene.add(push)
    icc = chip("impressed-current cathodic protection", cfg.CYAN, cfg.FONT["small"]).move_to([-2.6, 3.03, 0])
    scene.play(FadeIn(icc, shift=DOWN * 0.1), ph.animate.set_value(1.0), run_time=1.6, rate_func=linear)
    play_in(scene, t, 6, ph.animate.set_value(3.0), run_time=4.0, rate_func=linear)

    # --- 6. passivation: stainless steel --------------------------------------------------------------------------
    beat(scene, t, 6)
    push.clear_updaters()
    hull.clear_updaters()
    clear(scene, run_time=0.5)
    ss = Rectangle(width=5.6, height=1.3, stroke_width=0, fill_color=cfg.CHROMIUM, fill_opacity=1).move_to([-3.4, -1.0, 0])
    passive = Rectangle(width=5.6, height=0.14, stroke_width=0, fill_color=cfg.PASSIVE, fill_opacity=0.95)
    passive.next_to(ss, UP, buff=0)
    fe = Rectangle(width=5.6, height=1.3, stroke_width=0, fill_color=cfg.IRON_METAL, fill_opacity=1).move_to([3.4, -1.0, 0])
    rng = np.random.default_rng(cfg.SEED + 150)
    rust = VGroup(*[Polygon(*[[x + 0.25 * math.cos(a) * rng.uniform(0.6, 1.2), -0.3 + 0.13 * math.sin(a) * rng.uniform(0.6, 1.2)
                               + 0.08 * (k % 2), 0] for a in np.linspace(0, TAU, 7)[:-1]], stroke_width=1,
                            stroke_color=mu.shade(cfg.RUST, 0.7), fill_color=cfg.RUST, fill_opacity=0.95)
                    for k, x in enumerate(np.linspace(1.0, 5.8, 9))])
    cr = txt(f"stainless: ≥ {rd.fixed(bm.CHROMIUM_MIN_PERCENT, 1)} % chromium", cfg.FONT["small"], cfg.CHROMIUM)
    cr.move_to([-3.4, 2.4, 0])
    scene.play(FadeIn(ss), FadeIn(fe), FadeIn(cr), run_time=0.6)
    scene.play(GrowFromEdge(passive, LEFT), run_time=1.0)
    film_t = lines("compact film", "a few nm · drawn thicker", color=cfg.PASSIVE, size=cfg.FONT["tiny"], buff=0.06)
    film_t.move_to([-4.6, 0.7, 0])
    scene.play(FadeIn(film_t), run_time=0.4)
    scene.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.1) for r in rust], lag_ratio=0.12), run_time=1.4)
    rust_t = txt("porous rust", cfg.FONT["small"], cfg.RUST).move_to([3.4, 0.6, 0])
    scene.play(FadeIn(rust_t), run_time=0.4)
    scene.wait(2.4)
    nick = bead(passive.get_top() + RIGHT * 1.7 + UP * 0.25, cfg.ANION, 0.13)
    cl_t = txt("Cl⁻", cfg.FONT["tiny"], cfg.ANION).next_to(nick, UP, buff=0.08)
    scene.play(FadeIn(nick), FadeIn(cl_t), run_time=0.4)
    hole = Rectangle(width=0.18, height=0.3, stroke_width=0, fill_color=mu.shade(cfg.IRON_METAL, 0.5), fill_opacity=1)
    hole.move_to(passive.get_center() + RIGHT * 1.7 + DOWN * 0.06)
    scene.play(nick.animate.move_to(passive.get_center() + RIGHT * 1.7), FadeIn(hole), run_time=0.7)
    local = note("salt can break it locally").move_to([-3.4, -2.25, 0])
    play_in(scene, t, 7, FadeIn(local), run_time=0.5)

    # --- 7. redirect electron transfer -------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    ways = VGroup(*[chip(s, c, cfg.FONT["small"]) for s, c in zip(bm.STRATEGIES, (cfg.PAINT, cfg.ZINC, cfg.ZINC,
                                                                                     cfg.CYAN, cfg.PASSIVE))])
    VGroup(*ways[:3]).arrange(RIGHT, buff=0.35).move_to([0, 1.6, 0])
    VGroup(*ways[3:]).arrange(RIGHT, buff=0.35).move_to([0, 0.6, 0])
    scene.play(LaggedStart(*[FadeIn(w, shift=UP * 0.1) for w in ways], lag_ratio=0.2), run_time=1.4)
    redirect = lines("we redirect electron transfer,", "so the metal we care about survives", color=cfg.GOLD,
                     size=cfg.FONT["body"]).move_to([0, -1.2, 0])
    scene.play(FadeIn(redirect, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(w, scale_factor=1.04) for w in ways])
