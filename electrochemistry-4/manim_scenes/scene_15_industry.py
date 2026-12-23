"""Scene 15 — Electrolysis builds the world.

Four chips arrive in a row — "plating", "refining", "aluminium", "hydrogen" —
and each one is visited in turn.

Plating: a chrome tap catches a light sweep ("looks + protection"); beside it a
green circuit board whose copper tracks draw themselves ("conduction").

Refining (``ElectroCell``): an impure copper anode thins (``erode``), pure
copper grows on the steel cathode, and brown anode slime settles under the
anode. Labels "impure copper", "pure copper", "anode slime".

Aluminium: a Hall–Héroult cutaway (``SmelterCell``): alumina dissolved in
molten cryolite (orange), liquid aluminium pooled below, two carbon anodes
from above that shorten as they burn, with CO₂ bubbles. Labels.

The can: a 15 g drink can (typical, ``em.CAN``) → "≈ 160 000 C" → "at
300 000 A" → a stopwatch hand flicks round to "≈ 0.5 s".

Hydrogen: a projected electrolyser with a hydrogen tank; feeding it, a solar panel
"clean power → clean hydrogen" and a smoke-stack icon "fossil power → not so
clean".

Close: the four chips return over the boxed rule m = M I t / (z F) and the
line "charge moves · electrons transfer · stoichiometry sets the amount".
"""

from manim_scenes.lesson_flow import *


class Scene15Industry(Scene):
    def construct(self) -> None:
        play_scene(self)


def chrome_tap(at) -> Stage:
    scene = Stage(at=at, zoom=1.05, yaw=.30, pitch=.21, distance=18)
    chrome, rim = "#A2B0B9", "#D7E4EA"
    axis = (0, 1, 0)
    base = Drum([-.55, -1.02, 0], .52, .11, chrome, axis=axis, stripe=rim)
    stem = Drum([-.55, -.34, 0], .27, .61, chrome, axis=axis, stripe=rim)
    valve = Drum([-.55, .28, 0], .31, .12, chrome, axis=axis, stripe=rim)
    handle = Block([-.12, .40, 0], (1.19, .10, .23), chrome, edge=rim)
    points = [[-.55, .10, 0], [-.57, .61, 0], [-.42, .94, 0], [-.06, 1.10, 0],
              [.37, 1.09, 0], [.65, .95, 0], [.77, .70, 0]]
    spout = Curve(points, "#526574", width=27, glow=False, bias=.16)
    bright = Curve(np.asarray(points) + [0, .027, .048], "#BFCCD4", width=13, glow=False, bias=.19)
    lip = Drum([.77, .57, 0], .16, .14, chrome, axis=axis, stripe="#D3E1E9")
    outlet = Drum([.77, .43, 0], .126, .023, "#293A47", axis=axis, stripe="#607281")
    scene.add_body(base, stem, valve, handle, spout, bright, lip, outlet)
    return scene


def copper_board(at) -> tuple[VGroup, VGroup]:
    scene = Stage(at=at, yaw=-.37, pitch=.27, distance=18)
    board = Block(ORIGIN, (3.85, 2.45, .16), "#286B49", edge="#70A983")
    chip_body = Block([.39, .03, .15], (.80, .74, .15), "#293137", edge="#53636A")
    caps = [Block([x, y, .125], (.31, .17, .08), "#B7AE8E", edge="#CEC6AB")
            for x, y in ((-1.11, -.65), (1.29, .72), (-.81, .78))]
    pins = [Block([.39 + dx, y, .11], (.085, .26, .045), "#BAC5CA", edge="#D5DFE3")
            for y in (-.41, .47) for dx in (-.29, -.10, .10, .29)]
    rails = [
        [(-1.57, .79), (-.83, .79), (-.34, .44), (.1, .44)],
        [(-1.57, .03), (-.68, .03), (-.08, -.40), (.29, -.40)],
        [(-1.57, -.78), (.56, -.78), (1.02, -.38), (1.55, -.38)],
        [(.67, .46), (1.05, .73), (1.55, .73)],
    ]
    pads = [Drum([x, y, .113], .095, .023, "#C77E48", stripe="#F2B679", sectors=2)
            for path in rails for x, y in (path[0], path[-1])]
    scene.add_body(board, chip_body, *caps, *pins, *pads)
    tracks = VGroup(*[
        VMobject(stroke_color="#D58C53", stroke_width=5).set_points_as_corners(
            scene.project([[x, y, .104] for x, y in path])[0])
        for path in rails
    ])
    return scene.world, tracks


def aluminium_can(at) -> VGroup:
    scene = Stage(at=at, yaw=.20, pitch=.24, distance=18)
    axis = (0, 1, 0)
    wall = Drum(ORIGIN, .62, 1.02, "#9DACB7", axis=axis, stripe="#E0E7EB", rim="#D1DEE4")
    band = Drum([0, -.10, 0], .627, .50, "#9C453B", axis=axis, stripe="#C77465", rim="#A95043")
    band.bias = .18
    seam = Drum([0, -1.02, 0], .59, .055, "#81939F", axis=axis, stripe="#BBC8D0")
    top = Drum([0, 1.04, 0], .61, .069, "#BCCAD2", axis=axis, stripe="#D2E0E6")
    tab = Block([-.06, 1.13, .06], (.28, .054, .15), "#7D909F", edge="#D5E4E9")
    scene.add_body(wall, seam, band, top, tab)
    return scene.world


def solar_panel(at) -> VGroup:
    scene = Stage(at=at, yaw=-.34, pitch=.28)
    panel = Block(ORIGIN, (1.34, .80, .13), "#344B60", edge="#6EABC8")
    cells = [Block([x, y, .075], (.27, .19, .025), "#285B8D", edge="#4585AF")
             for x in (-.45, -.15, .15, .45) for y in (-.22, 0, .22)]
    scene.add_body(panel, *cells)
    return scene.world


def power_plant(at) -> VGroup:
    scene = Stage(at=at, yaw=.30, pitch=.18, zoom=.78)
    base = Block([0, -.26, 0], (1.44, .54, .80), "#58646C", edge="#7B8C96")
    stack = Drum([-.36, .35, 0], .19, .64, "#747980",
                 axis=(0, 1, 0), stripe="#ACADA9", rim="#9DA6AD")
    smoke = []
    for i in range(3):
        plume = Ball([.02 + i * .29, 1.05 + i * .14, 0], .15 + i * .022, "#7E8792", layers=16)
        plume.presence = .58 - i * .09
        smoke.append(plume)
    scene.add_body(base, stack, *smoke)
    return scene.world


def hydrogen_rig() -> tuple[VGroup, VGroup]:
    machine = Stage(at=[.60, -.33, 0], yaw=.23, pitch=.21)
    case = Block(ORIGIN, (2.37, 1.14, .75), "#42606C", edge="#88A7B3")
    lcd = Block([0, .22, .39], (1.16, .38, .025), "#172F3A", edge="#638C99")
    ports = [Drum([side * 1.23, -.09, 0], .13, .09, "#8CA5B1",
                  axis=(1, 0, 0), stripe="#9EAEB8") for side in (-1, 1)]
    machine.add_body(case, lcd, *ports)
    vessel = Stage(at=[4.65, -.37, 0], yaw=.17, pitch=.21)
    body = Drum(ORIGIN, .54, .77, "#56788B", axis=(0, 1, 0), stripe="#85AAB8")
    ends = [Ball([0, side * .76, 0], .535, "#698C9B", layers=24) for side in (-1, 1)]
    head = Drum([0, 1.31, 0], .12, .14, "#A8BCC3", axis=(0, 1, 0), stripe="#D4DCDD")
    vessel.add_body(*ends, body, head)
    return machine.world, vessel.world


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "Electrolysis builds the world")
    K = em.CAN

    # --- 0. four industries ------------------------------------------------------------------------------------------------------
    names = ("plating", "refining", "aluminium", "hydrogen")
    colors = (CHROME := "#C8D3DD", cfg.COPPER, cfg.ALUMINIUM, cfg.HYDROGEN)
    chips = VGroup(*[chip(n, c, cfg.FONT["body"]) for n, c in zip(names, colors)]).arrange(RIGHT, buff=0.5)
    chips.move_to([0, 0.2, 0])
    scene.wait(0.6)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.25), run_time=1.6)
    play_in(scene, t, 1, chips.animate.scale(0.75).move_to([0, 3.3, 0]), run_time=0.8)

    def focus(k: int):
        return [c.animate.set_opacity(1.0 if i == k else 0.35) for i, c in enumerate(chips)]

    # --- 1. plating: taps and circuit boards ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    tap = chrome_tap([-3.6, -.25, 0])
    board, tracks = copper_board([3.4, -.20, 0])
    for tr in tracks:
        tr.set_stroke(opacity=0)
    show(scene, tap, .7, *focus(0), FadeIn(board))
    scene.play(*tap.turn(yaw=.49, pitch=.26), run_time=1.0)
    looks = txt("chrome: looks + protection", cfg.FONT["small"], CHROME).next_to(tap, DOWN, buff=0.4)
    scene.play(FadeIn(looks), run_time=0.4)
    scene.play(*[tr.animate.set_stroke(opacity=1) for tr in tracks], run_time=1.2)
    cond = txt("copper tracks: conduction", cfg.FONT["small"], cfg.COPPER).next_to(board, DOWN, buff=0.4)
    play_in(scene, t, 2, FadeIn(cond), run_time=0.5)

    # --- 2. electrorefining -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, tap, .5, FadeOut(VGroup(board, tracks, looks, cond)), *focus(1))
    cell = ElectroCell(at=[0, -0.6, 0], w=8.6, h=3.4, liquid=cfg.COPPER_ION, liquid_opacity=0.22, anode="#8A5A3A",
                       cathode=cfg.STEEL, ions=((cfg.COPPER_ION, 1, 9), (cfg.SULFATE, -1, 9)), slime=16, seed=15)
    cell.presence.set_value(0.0)
    scene.add(cell)
    scene.play(cell.present(1.0), cell.flow.animate.set_value(1.0), cell.drift.animate.set_value(1.0), run_time=0.8)
    labs = VGroup(lines("impure", "copper", color="#C08A66", size=cfg.FONT["small"]).move_to([-5.75, -0.6, 0]),
                  lines("pure", "copper", color=cfg.COPPER, size=cfg.FONT["small"]).move_to([5.75, -0.6, 0]))
    scene.play(FadeIn(labs), run_time=0.5)
    scene.play(cell.erode.animate.set_value(0.45), cell.coat.animate.set_value(0.22), cell.slime.animate.set_value(1.0),
               run_time=5.0, rate_func=linear)
    slime_t = txt("anode slime", cfg.FONT["small"], "#B49A80").move_to([-2.2, -3.0, 0])
    play_in(scene, t, 3, FadeIn(slime_t), run_time=0.5)

    # --- 3. aluminium: Hall–Héroult -----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    cell.clear_updaters()
    scene.play(FadeOut(VGroup(cell, labs, slime_t)), *focus(2), run_time=0.5)
    wear = ValueTracker(0.0)
    pot = SmelterCell(at=[-1.4, -0.6, 0], w=6.4, h=3.4, wear=wear.get_value, pool=lambda: 0.4 + 0.6 * wear.get_value())
    scene.play(FadeIn(pot), run_time=0.6)
    pl = VGroup(lines("alumina in", "molten cryolite", color="#F2A35E", size=cfg.FONT["small"]).move_to([4.4, 0.2, 0]),
                lines("liquid", "aluminium", color=cfg.ALUMINIUM, size=cfg.FONT["small"]).move_to([4.4, -1.6, 0]),
                lines("carbon anodes burn:", "CO₂", color=cfg.WHITE, size=cfg.FONT["small"]).move_to([4.4, 1.9, 0]))
    scene.play(FadeIn(pl[0]), FadeIn(pl[1]), run_time=0.5)
    scene.play(wear.animate.set_value(1.0), FadeIn(pl[2]), run_time=5.0, rate_func=linear)
    play_in(scene, t, 4, Indicate(pl[2], color=cfg.GOLD), run_time=0.8)

    # --- 4. one can in half a second ----------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    pot.clear_updaters()
    scene.play(FadeOut(VGroup(pot, pl)), run_time=0.4)
    can = aluminium_can([-5.2, -.30, 0])
    can_t = txt(f"{rd.fixed(K.grams)} g can", cfg.FONT["small"], cfg.ALUMINIUM).next_to(can, DOWN, buff=0.3)
    typ = note("typical", cfg.MUTED, cfg.FONT["tiny"]).next_to(can_t, DOWN, buff=0.25)
    scene.play(FadeIn(can), FadeIn(can_t), FadeIn(typ), run_time=0.6)
    a1 = Arrow([-4.2, -0.3, 0], [-2.9, -0.3, 0], buff=0, color=cfg.MUTED, stroke_width=6)
    q = txt(f"≈ {rd.thousands(K.charge_rounded)} C", cfg.FONT["section"], cfg.CHARGE).next_to(a1, RIGHT, buff=0.3)
    scene.play(GrowArrow(a1), FadeIn(q), run_time=0.8)
    scene.wait(1.2)
    amps = txt(f"at {rd.thousands(K.smelter_amps)} A", cfg.FONT["body"], cfg.WHITE).next_to(q, UP, buff=0.5)
    scene.play(FadeIn(amps), run_time=0.5)
    secs = ValueTracker(0.0)
    watch = ClockFace(lambda: secs.get_value() * 60, at=[4.4, 0.2, 0], radius=1.2)   # one full turn = one second
    a2 = Arrow(q.get_right() + RIGHT * 0.2, watch.get_left() + LEFT * 0.2, buff=0, color=cfg.MUTED, stroke_width=6)
    scene.play(FadeIn(watch), GrowArrow(a2), run_time=0.6)
    scene.play(secs.animate.set_value(K.seconds), run_time=1.0, rate_func=rush_from)
    half = txt(f"≈ {rd.fixed(K.seconds, 1)} s", cfg.FONT["section"], cfg.GOLD).next_to(watch, DOWN, buff=0.35)
    one_min = note("one turn = one second", cfg.MUTED, cfg.FONT["tiny"]).next_to(half, DOWN, buff=0.25)
    play_in(scene, t, 5, FadeIn(half, scale=1.1), FadeIn(one_min), run_time=0.6)

    # --- 5. hydrogen, as clean as its electricity --------------------------------------------------------------------------------------
    beat(scene, t, 5)
    watch.clear_updaters()
    scene.play(FadeOut(VGroup(can, can_t, typ, a1, q, amps, watch, a2, half, one_min)), *focus(3), run_time=0.5)
    box, tank = hydrogen_rig()
    box_t = txt("electrolyser", cfg.FONT["small"], cfg.WHITE).next_to(box, DOWN, buff=.27)
    tank_t = chem(r"H_2", cfg.FONT["body"], cfg.WHITE).move_to([4.65, -.37, 0])
    pipe = Arrow(box.get_right(), tank.get_left(), buff=.1, color=cfg.HYDROGEN, stroke_width=6)
    sun = solar_panel([-4.6, 1.0, 0])
    plant = power_plant([-4.6, -1.7, 0])
    w1 = Arrow(sun.get_right() + RIGHT * 0.1, box.get_left() + UP * 0.4, buff=0.1, color=cfg.GOLD, stroke_width=5)
    w2 = Arrow(plant.get_right() + RIGHT * 0.1, box.get_left() + DOWN * 0.4, buff=0.1, color=cfg.GRAY, stroke_width=5)
    scene.play(FadeIn(box), FadeIn(box_t), FadeIn(tank), FadeIn(tank_t), GrowArrow(pipe), run_time=0.7)
    clean = txt("clean power → clean hydrogen", cfg.FONT["small"], cfg.GREEN).move_to([-1.6, 2.3, 0])
    dirty = txt("fossil power → not so clean", cfg.FONT["small"], cfg.MUTED).move_to([-1.6, -3.0, 0])
    scene.play(FadeIn(sun), GrowArrow(w1), FadeIn(clean), run_time=0.7)
    scene.wait(0.6)
    play_in(scene, t, 6, FadeIn(plant), GrowArrow(w2), FadeIn(dirty), run_time=0.7)

    # --- 6. one rule -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(box, box_t, tank, tank_t, pipe, sun, plant, w1, w2, clean, dirty)), run_time=0.5)
    scene.play(chips.animate.set_opacity(1.0).scale(1 / 0.75).move_to([0, 2.4, 0]), run_time=0.8)
    rule = eq([r"m", "=", r"\frac{M\, I\, t}{z\, F}"], cfg.FONT["hero"], cfg.WHITE)
    rule[0].set_color(cfg.COPPER)
    rule_box = boxed(rule, cfg.RESULT).move_to([0, 0.1, 0])
    scene.play(FadeIn(rule_box, scale=1.04), run_time=0.8)
    same = txt("charge moves · electrons transfer · stoichiometry sets the amount", cfg.FONT["small"], cfg.GOLD)
    fit_width(same, 13.6)
    same.move_to([0, -2.3, 0])
    scene.play(FadeIn(same, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(rule, color=cfg.GREEN, scale_factor=1.03)])
