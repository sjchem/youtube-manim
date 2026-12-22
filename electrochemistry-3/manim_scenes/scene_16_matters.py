"""Scene 16 — Why conductivity matters.

"Conductivity reaches far beyond the textbook." Two matching batteries power
glass lamps. The lamp on the low-resistance cell glows more brightly than the
lamp on the high-resistance cell. Arrows compare the illustrative currents.

Three cards, one at a time, each live: a water plant (a conductivity probe and
a κ meter), a fuel cell (protons crossing a membrane in a cutaway stack) and a
nerve (green ions streaming through a channel).

The three factors as chips — how many carriers (c), how much charge (|z|), how
easily it moves (u) — then their name: κ = F Σ |zᵢ| uᵢ cᵢ. The check on
0.010 M KCl (``cm.MIGRATION``): two blue bars, "from mobilities: 1.50 mS/cm"
against "measured: 1.408 mS/cm", "+6 %: the ion atmosphere explains the rest".

Recap and tease: "Part 2: where voltage comes from", "Part 3: how charge
moves"; a 3D glass plating bath with copper building up on the cathode as a current
clock runs: "current × time → how much metal?" Then the next-episode line and
the subscribe card.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.opening_devices import device_plate


class Scene16Matters(Scene):
    def construct(self) -> None:
        play_scene(self)


def battery_test(at, current_width: float):
    """Matching lamp loads on two cells with different internal resistance."""
    x, y, _ = at
    cell = cell_can([x - 1.52, y, 0], height=2.15, width=.66, wrap="#467C74")
    socket = RoundedRectangle(width=.73, height=.42, corner_radius=.075,
                              stroke_color="#60707C", stroke_width=2.3,
                              fill_color="#283643", fill_opacity=1).move_to([x + 1.54, y - .37, 0])
    lamp_bottom = socket.get_top()
    lamp_height = 2.45
    centre = lamp_bottom + UP * (.402 * lamp_height)
    off = device_plate("bulb", centre, lamp_height)
    lit = device_plate("bulb", centre, lamp_height, powered=True)
    lo = socket.get_left() + DOWN * .10
    hi = socket.get_left() + UP * .10
    top = cell.get_top()
    bottom = cell.get_bottom()
    wires = VGroup(
        polyline([top, top + UP * .2, [hi[0] - .36, top[1] + .2, 0],
                  hi + LEFT * .36, hi], cfg.WIRE, 4),
        polyline([bottom, bottom + DOWN * .22, [lo[0] - .36, bottom[1] - .22, 0],
                  lo + LEFT * .36, lo], cfg.WIRE, 4),
    )
    out = Arrow([x - .76, y + .33, 0], [x + .63, y + .33, 0], buff=0,
                color=cfg.CURRENT, stroke_width=current_width, max_tip_length_to_length_ratio=.22)
    return Group(wires, cell, socket, off), lit, out


def plating_bath(at, clock, started):
    """Glass bath, copper source and a cathode with a thickening submerged coat."""
    tray = Stage(at=at, yaw=.24, pitch=.24, distance=20, zoom=.99)
    glass = Beaker(tray, [0, -1.30, 0], radius=1.97, height=2.50, level=1.88,
                   liquid_color=cfg.COPPER_ION)
    core_x = -.64
    cathode = Drum([core_x, .05, 0], .17, 1.18, "#798D9E", axis=(0, 1, 0), stripe="#B8C6D0")
    anode = Block([.71, .05, 0], (.19, 2.36, .64), cfg.COPPER, edge="#D5A288")
    top_y = glass.surface_y() - .07
    bottom_y = -.96
    def radius():
        age = np.clip(clock() - started(), 0, 9)
        return .171 + .16 * age / 9
    coat = Drum([core_x, (top_y + bottom_y)/2, 0], radius, (top_y - bottom_y)/2,
                "#CC7946", axis=(0, 1, 0), stripe="#E3A67B")
    coat.bias = .07
    leads = [Segment([x, 1.22, 0], [x, 1.70, 0], color, width=5, opacity=.9)
             for x, color in ((core_x, "#64899E"), (.71, "#AD6448"))]
    tray.add_body(*leads, cathode, anode, coat)
    return tray


def card(title: str, color: str, at) -> VGroup:
    frame = RoundedRectangle(width=4.2, height=3.6, corner_radius=0.25, stroke_color=color, stroke_width=3,
                             fill_color=cfg.PANEL, fill_opacity=0.85)
    head = txt(title, cfg.FONT["body"], color).next_to(frame.get_top(), DOWN, buff=0.25)
    return VGroup(frame, head).move_to(at)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "Why conductivity matters")
    M = cm.MIGRATION

    # --- 0. beyond the textbook -----------------------------------------------------------------------------------------------
    clock = ValueTracker(0.0)
    clock.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(clock)
    beyond = txt("beyond the textbook", cfg.FONT["section"], cfg.GOLD).move_to([0, 0.4, 0])
    play_in(scene, t, 1, FadeIn(beyond, shift=UP * 0.1), run_time=0.8)

    # --- 1. batteries: the electrolyte sets the internal resistance ---------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(beyond), run_time=0.4)
    good, good_light, good_current = battery_test([-3.55, .28, 0], 12)
    poor, poor_light, poor_current = battery_test([3.55, .28, 0], 4)
    same = txt("same starting voltage", cfg.FONT["body"], cfg.WHITE).move_to([0, 3.26, 0])
    scene.play(FadeIn(good), FadeIn(poor), FadeIn(same), run_time=0.9)
    tags = VGroup(lines("low-resistance", "electrolyte", color=cfg.RESIST, size=cfg.FONT["small"])
                  .move_to([-3.55, -1.99, 0]),
                  lines("high-resistance", "electrolyte", color=cfg.RESIST, size=cfg.FONT["small"])
                  .move_to([3.55, -1.99, 0]))
    scene.play(FadeIn(tags), run_time=0.6)
    poor_light.set_opacity(.15)
    scene.play(GrowArrow(good_current), GrowArrow(poor_current),
               FadeIn(good_light), FadeIn(poor_light), run_time=1.0)
    cur = VGroup(txt("more current", cfg.FONT["small"], cfg.CURRENT).move_to([-3.62, 2.40, 0]),
                 txt("less current", cfg.FONT["small"], cfg.CURRENT).move_to([3.48, 2.40, 0]))
    illus = note("illustrative", cfg.MUTED, cfg.FONT["small"]).move_to([0, -3.1, 0])
    play_in(scene, t, 2, FadeIn(cur), FadeIn(illus), run_time=0.7)

    # --- 2. three places conductivity matters -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock, run_time=0.5)
    cards = VGroup(card("water plants", cfg.WATER_O, [-4.6, 0.3, 0]), card("fuel cells", cfg.PROTON, [0, 0.3, 0]),
                   card("nerves", cfg.CATION, [4.6, 0.3, 0]))
    c0 = cards[0][0].get_center() + DOWN * .3
    plant_probe, _ = probe_stage(at=c0 + LEFT * .79, zoom=.52, liquid=cfg.GLASS, ions=6)
    meter = bar_meter(lambda: .25 + .7 * (.5 - .5 * math.cos(.9 * clock.get_value())), 1.0,
                      at=c0 + RIGHT * .93, height=1.62, width=.48, color=cfg.CONDUCT)
    k_tag = eq(r"\kappa", cfg.FONT["body"], cfg.CONDUCT).next_to(meter, DOWN, buff=.12)
    c1 = cards[1][0].get_center() + DOWN * .36
    stack = Stage(at=c1, yaw=.28, pitch=.24, zoom=.72)
    backs = [Block([x, 0, 0], (.55, 1.95, 1.28), "#536978", edge="#93A7AC") for x in (-1.43, 1.43)]
    gaskets = [Block([x, 0, 0], (.12, 1.88, 1.19), "#A4B5B8", edge="#BACCCE") for x in (-1.1, 1.1)]
    membrane = Block([0, 0, -.18], (.23, 1.85, 1.03), "#83958F", opacity=.75, edge="#A1B9A7")
    stack.add_body(*backs, *gaskets, membrane)
    protons = VGroup(*[bead(ORIGIN, cfg.PROTON, 0.11) for _ in range(6)])
    protons.add_updater(lambda m: [p.move_to(c1 + np.array([-.78 + (.48 * clock.get_value() + k / 6 * 1.56) % 1.56,
                                                               -.48 + .19 * k, 0])) for k, p in enumerate(m)])
    # nerve: ions through a channel
    c2 = cards[2][0].get_center() + DOWN * 0.3
    wall = VGroup(Rectangle(width=1.1, height=0.3, stroke_width=0, fill_color=cfg.NEUTRAL, fill_opacity=0.6)
                  .move_to(c2 + LEFT * 0.95),
                  Rectangle(width=1.1, height=0.3, stroke_width=0, fill_color=cfg.NEUTRAL, fill_opacity=0.6)
                  .move_to(c2 + RIGHT * 0.95))
    flow = VGroup(*[ion_badge(1, 0.12) for _ in range(5)])
    flow.add_updater(lambda m: [b.move_to(c2 + np.array([0.08 * math.sin(3 * clock.get_value() + k),
                                                         1.1 - (0.7 * clock.get_value() + k * 0.45) % 2.25, 0]))
                                for k, b in enumerate(m)])
    plant_probe.set_z_index(1)
    stack.set_z_index(1)
    protons.set_z_index(2)
    show(scene, plant_probe, .7, FadeIn(cards[0]), FadeIn(meter), FadeIn(k_tag))
    scene.wait(2.6)
    show(scene, stack, .7, FadeIn(cards[1]), FadeIn(protons))
    scene.wait(2.6)
    scene.play(FadeIn(cards[2]), FadeIn(wall), FadeIn(flow), run_time=.7)
    scene.wait(2.6)
    play_in(scene, t, 3, Wait(.8), run_time=.8)

    # --- 3. three factors: κ = F Σ |z| u c ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for m in (protons, flow, meter):
        for part in m.get_family():
            part.clear_updaters()
    clear(scene, clock, run_time=0.5)
    factors = VGroup(VGroup(txt("how many carriers", cfg.FONT["body"], cfg.WHITE), eq("c", cfg.FONT["section"], cfg.WHITE)),
                     VGroup(txt("how much charge each", cfg.FONT["body"], cfg.WHITE), eq("|z|", cfg.FONT["section"], cfg.GOLD)),
                     VGroup(txt("how easily it moves", cfg.FONT["body"], cfg.WHITE), eq("u", cfg.FONT["section"], cfg.MOBILITY)))
    for f in factors:
        f.arrange(RIGHT, buff=0.4)
    factors.arrange(DOWN, buff=0.45, aligned_edge=RIGHT).move_to([0, 1.3, 0])
    for f in factors:
        scene.play(FadeIn(f, shift=UP * 0.1), run_time=0.6)
        scene.wait(1.6)
    law = eq_chip(r"\kappa = F \sum_i |z_i|\,u_i\,c_i", cfg.CONDUCT, cfg.FONT["title"]).move_to([0, -1.9, 0])
    scene.play(FadeIn(law, scale=1.05), run_time=0.9)
    play_in(scene, t, 4, Indicate(law, color=cfg.GOLD, scale_factor=1.04), run_time=0.9)

    # --- 4. check on 0.010 M KCl: 1.50 vs 1.408 ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(factors), run_time=0.4)
    scene.play(law.animate.scale(0.75).move_to([0, 2.9, 0]), run_time=0.5)
    measured = cm.KCL_WEAK.kappa_ms
    top = M.kappa_ms_cm
    base_y = -1.8
    bars = VGroup(*[Rectangle(width=1.3, height=2.8 * v / top, stroke_width=0, fill_color=cfg.CONDUCT,
                              fill_opacity=o).move_to([x, base_y, 0], aligned_edge=DOWN)
                    for v, x, o in ((M.kappa_ms_cm, -2.0, 0.55), (measured, 2.0, 0.95))])
    heads = VGroup(txt("from the mobilities", cfg.FONT["small"], cfg.WHITE).next_to(bars[0], DOWN, buff=0.25),
                   txt("measured", cfg.FONT["small"], cfg.WHITE).next_to(bars[1], DOWN, buff=0.25))
    vals = VGroup(eq(rf"{M.kappa_ms_cm:.2f}\ \mathrm{{mS/cm}}", cfg.FONT["body"], cfg.CONDUCT).next_to(bars[0], UP, buff=0.15),
                  eq(rf"{measured:.3f}\ \mathrm{{mS/cm}}", cfg.FONT["body"], cfg.CONDUCT).next_to(bars[1], UP, buff=0.15))
    kcl = chem(f"{cm.KCL_WEAK.c:.3f}\\ M\\ KCl", cfg.FONT["body"], cfg.WHITE).move_to([-5.4, 1.2, 0])
    scene.play(FadeIn(kcl), run_time=0.5)
    scene.play(GrowFromEdge(bars[0], DOWN), FadeIn(heads[0]), FadeIn(vals[0]), run_time=1.0)
    scene.wait(2.2)
    scene.play(GrowFromEdge(bars[1], DOWN), FadeIn(heads[1]), FadeIn(vals[1]), run_time=1.0)
    scene.wait(1.5)
    diff = chip(f"+{M.excess * 100:.0f} %: the ion atmosphere explains the rest", cfg.MOLAR, cfg.FONT["small"])
    diff.move_to([0, -3.15, 0])
    play_in(scene, t, 5, FadeIn(diff, shift=UP * 0.1), run_time=0.7)

    # --- 5. recap, and Part 4: plating ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, clock, run_time=0.5)
    recap = VGroup(txt("Part 2: where voltage comes from", cfg.FONT["body"], cfg.MUTED),
                   txt("Part 3: how charge moves", cfg.FONT["body"], cfg.CONDUCT)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    recap.move_to([-3.4, 2.5, 0])
    scene.play(FadeIn(recap[0]), run_time=0.5)
    scene.play(FadeIn(recap[1]), run_time=0.5)
    current_started = ValueTracker(float(clock.get_value()) + .7)
    bath = plating_bath([-3.74, -.92, 0], clock.get_value, current_started.get_value)
    show(scene, bath, .7)
    t0 = current_started.get_value()
    timer = always_redraw(lambda: VGroup(txt("current on", cfg.FONT["small"], cfg.GOLD),
                                         eq(rf"t = {max(0.0, clock.get_value() - t0):.0f}\ \mathrm{{s}}", cfg.FONT["body"],
                                            cfg.GOLD)).arrange(DOWN, buff=0.15).move_to([0.5, 0.7, 0]))
    scene.play(FadeIn(timer), run_time=0.5)
    scene.wait(1.5)
    ask = lines("current × time", "→ how much metal?", color=cfg.WHITE, size=cfg.FONT["body"]).move_to([4.5, -1.0, 0])
    scene.play(FadeIn(ask, shift=LEFT * 0.1), run_time=0.8)
    illus2 = note("illustrative", cfg.MUTED, cfg.FONT["small"]).move_to([-3.74, -2.96, 0])
    scene.play(FadeIn(illus2), run_time=0.4)
    play_in(scene, t, 6, Indicate(ask, color=cfg.GOLD, scale_factor=1.04), run_time=0.9)

    # --- 6. next episode; subscribe --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    timer.clear_updaters()
    clock.clear_updaters()
    clear(scene, run_time=0.5)
    nxt = VGroup(txt("Next", cfg.FONT["small"], cfg.MUTED), txt(cfg.NEXT_EPISODE, cfg.FONT["body"], cfg.CYAN))
    nxt.arrange(DOWN, buff=0.2)
    fit_width(nxt[1], 13.4)
    nxt.move_to([0, 2.5, 0])
    scene.play(FadeIn(nxt, shift=UP * 0.1), run_time=0.7)
    end = subscribe_card().scale(0.8).move_to([0, -0.7, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -3.3, 0])
    scene.play(FadeIn(end, scale=1.04), FadeIn(brand), run_time=1.0)
    finish(scene, t, fill=lambda left: [end.subscribe.animate(rate_func=there_and_back).scale(1.05)])
