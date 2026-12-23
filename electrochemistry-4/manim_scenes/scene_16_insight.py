"""Scene 16 — The final insight.

The two opening questions as chips — "can electricity transform matter?" and
"can we predict how much?" — each gets a green tick.

The synthesis cell (``ElectroCell``): the supply pushes electrons, ions drift,
gold flashes at both electrode faces — "matter changes form". Three chips
build beside it, one at a time: "electrons in the wires · ions in the liquid",
"oxidation at the anode, reduction at the cathode", "water joins the
competition" (bubbles start at the cathode).

The answer, again: the projected 3D plating bath with the copper-coated key on
the left; on the right the chain "÷ F → ÷ z → × M", m = M I t / (z F) boxed,
and "2.00 A × 20 min → 0.790 g of copper" (``em.PLATING``).

Scale: one gold electron on the left, the coated key in the middle, a smelter
on the right, joined by one arrow labelled "the same counting rule".

Next: "Part 5 · Batteries, Fuel Cells and Corrosion" with a dry cell, a phone
and a 3D girder with spreading rust. Then the closing card (thanks, subscribe, "Keep
following the charge") and the channel name.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.opening_devices import device_plate


class Scene16Insight(Scene):
    def construct(self) -> None:
        play_scene(self)


def rusting_girder(at) -> tuple[Stage, tuple[Face, ...]]:
    stage = Stage(at=at, yaw=.32, pitch=.21, zoom=1.0, distance=20)
    steel = [Block([0, y, 0], (2.20, .17, .99), "#73818A", edge="#AFBFC6")
             for y in (-.58, .58)]
    web = Block(ORIGIN, (.17, 1.01, .99), "#6B7F8C", edge="#A1B3BF")
    stains = []
    rng = np.random.default_rng(cfg.SEED + 82)
    for x, y, r, color in ((-.62, .59, .09, "#AA5636"), (.41, -.58, .07, "#C57446"),
                           (.72, .57, .07, "#9A4A30"), (-.006, -.23, .068, "#BA643E")):
        angles = np.linspace(0, TAU, 9, endpoint=False)
        radii = r * rng.uniform(.72, 1.08, len(angles))
        face = Face([(x + radius * math.cos(angle), y + radius * .62 * math.sin(angle), .50)
                     for radius, angle in zip(radii, angles)], color, opacity=.9, edge_opacity=0)
        face.presence = .55
        stains.append(face)
    stage.add_body(*steel, web, *stains)
    return stage, tuple(stains)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16", "The final insight")
    P = em.PLATING

    # --- 0. the two questions, answered ----------------------------------------------------------------------------------------
    qs = VGroup(chip("can electricity transform matter?", cfg.CYAN, cfg.FONT["body"]),
                chip("can we predict exactly how much?", cfg.GOLD, cfg.FONT["body"])).arrange(DOWN, buff=0.6)
    qs.move_to([-0.4, 0.2, 0])
    scene.play(FadeIn(qs[0], shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(qs[1], shift=UP * 0.1), run_time=0.6)
    ticks = VGroup(*[check_mark(0.4).next_to(q, RIGHT, buff=0.4) for q in qs])
    scene.wait(1.6)
    scene.play(Create(ticks[0]), run_time=0.5)
    play_in(scene, t, 1, Create(ticks[1]), run_time=0.5)

    # --- 1. the cell: electrons pushed, ions drift, matter changes form ---------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    cell = ElectroCell(at=[-2.4, -0.1, 0], w=7.6, h=3.3, ions=((cfg.CATION, 1, 8), (cfg.ANION, -1, 8)), seed=16)
    cell.presence.set_value(0.0)
    scene.add(cell)
    scene.play(cell.present(1.0), cell.flow.animate.set_value(1.0), run_time=0.8)
    scene.play(cell.drift.animate.set_value(1.0), run_time=0.8)
    for p in (cell.cathode_face(0.2), cell.anode_face(0.2)):
        scene.play(Flash(p, color=cfg.ELECTRON, line_length=0.35, num_lines=10, flash_radius=0.35), run_time=0.7)
    form = txt("matter changes form", cfg.FONT["body"], cfg.GOLD).next_to(cell.static[0], DOWN, buff=0.3)
    play_in(scene, t, 2, FadeIn(form, shift=UP * 0.1), run_time=0.6)

    # --- 2. the three rules ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    rules = VGroup(lines("electrons: wires", "ions: liquid", color=cfg.ELECTRON, size=cfg.FONT["small"]),
                   lines("oxidation: anode", "reduction: cathode", color=cfg.GREEN, size=cfg.FONT["small"]),
                   lines("water joins", "the competition", color=cfg.WATER_O, size=cfg.FONT["small"]))
    rules.arrange(DOWN, buff=0.55).move_to([4.9, -0.3, 0])
    scene.play(FadeIn(rules[0], shift=LEFT * 0.1), run_time=0.6)
    scene.wait(2.6)
    scene.play(FadeIn(rules[1], shift=LEFT * 0.1), run_time=0.6)
    scene.wait(3.0)
    play_in(scene, t, 3, FadeIn(rules[2], shift=LEFT * 0.1), cell.bubbles_c.animate.set_value(1.0),
            cell.bubbles_a.animate.set_value(1.0), run_time=0.8)

    # --- 3. the answer: m = M I t / (z F) → 0.790 g ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    cell.clear_updaters()
    clear(scene, run_time=0.5)
    coat = Knob(1.0)
    bath, ns = plating_bath([-3.7, -0.5, 0], coat=coat, zoom=1.15, yaw=0.3, pitch=0.22)
    show(scene, bath, 0.8)
    chain = eq([r"Q", r"\xrightarrow{\ \div F\ }", r"n(e^-)", r"\xrightarrow{\ \div z\ }", r"n", r"\xrightarrow{\ \times M\ }",
                r"m"], cfg.FONT["section"], cfg.WHITE).move_to([3.0, 2.2, 0])
    chain[0].set_color(cfg.CHARGE)
    chain[2].set_color(cfg.ELECTRON)
    chain[4].set_color(cfg.MOLES)
    chain[6].set_color(cfg.COPPER)
    fit_width(chain, 7.4)
    scene.play(FadeIn(chain, lag_ratio=0.1), run_time=1.4)
    formula = eq([r"m", "=", r"\frac{M\, I\, t}{z\, F}"], cfg.FONT["title"], cfg.WHITE)
    formula[0].set_color(cfg.COPPER)
    f_box = boxed(formula, cfg.RESULT).move_to([3.0, 0.2, 0])
    scene.wait(1.6)
    scene.play(FadeIn(f_box, scale=1.04), run_time=0.8)
    scene.wait(1.6)
    answer = VGroup(txt(f"{rd.fixed(P.current, 2)} A × {rd.fixed(P.minutes)} min", cfg.FONT["body"], cfg.WHITE),
                    txt(f"→ {rd.fixed(P.mass, 3)} g of copper", cfg.FONT["section"], cfg.COPPER)).arrange(DOWN, buff=0.25)
    answer.move_to([3.0, -2.2, 0])
    play_in(scene, t, 4, FadeIn(answer, shift=UP * 0.1), *bath.turn(yaw=0.5), run_time=1.6)

    # --- 4. one electron to a smelter ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, bath, 0.5, FadeOut(VGroup(chain, f_box, answer)))
    e = bead([-5.2, -0.2, 0], cfg.ELECTRON, 0.3, glow=1.0)
    e_t = txt("one electron", cfg.FONT["small"], cfg.ELECTRON).next_to(e, DOWN, buff=0.5)
    key = Stage(at=[-.8, .25, 0], zoom=1.21, yaw=.31, pitch=.18)
    key.add_body(*metal_key_parts(0, "#AD6433", "#E3A67B"))
    key_t = txt("a plated key", cfg.FONT["small"], cfg.COPPER).next_to(key.world, DOWN, buff=.35)
    pot = SmelterCell(at=[4.4, -0.2, 0], w=4.0, h=2.2)
    pot_t = txt("a smelter", cfg.FONT["small"], cfg.ALUMINIUM).next_to(pot, DOWN, buff=0.35)
    scene.play(FadeIn(e), FadeIn(e_t), run_time=0.5)
    show(scene, key, .5, FadeIn(key_t))
    scene.play(FadeIn(pot), FadeIn(pot_t), run_time=0.5)
    span = Arrow([-5.6, 2.1, 0], [6.2, 2.1, 0], buff=0, color=cfg.GOLD, stroke_width=7,
                 max_tip_length_to_length_ratio=0.03)
    same = txt("the same counting rule", cfg.FONT["body"], cfg.GOLD).next_to(span, UP, buff=0.2)
    play_in(scene, t, 5, GrowArrow(span), FadeIn(same), run_time=1.0)

    # --- 5. next: part 5 ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    pot.clear_updaters()
    clear(scene, run_time=0.5)
    nxt = VGroup(txt("Next", cfg.FONT["small"], cfg.MUTED), txt(cfg.NEXT_EPISODE, cfg.FONT["section"], cfg.CYAN))
    nxt.arrange(DOWN, buff=0.25).move_to([0, 2.2, 0])
    fit_width(nxt, 13.6)
    battery = cell_can([-4.0, -1.0, 0], height=2.0, width=0.6)
    phone = device_plate("phone", [0, -.75, 0], 2.45, powered=True)
    girder, stains = rusting_girder([4.0, -.65, 0])
    scene.play(FadeIn(nxt, shift=UP * 0.1), run_time=0.7)
    show(scene, girder, 1.2, LaggedStart(FadeIn(battery), FadeIn(phone), lag_ratio=.3))
    scene.play(*girder.turn(yaw=.45), run_time=1.0)
    play_in(scene, t, 6, *[girder.fade(stain, 1.0) for stain in stains], run_time=1.5)

    # --- 6. thanks ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    end = subscribe_card().scale(0.85).move_to([0, 0.2, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -3.2, 0])
    scene.play(FadeIn(end, scale=1.03), FadeIn(brand), run_time=1.0)
    finish(scene, t, fill=lambda s: [end.subscribe.animate(rate_func=there_and_back).scale(1.04)])
