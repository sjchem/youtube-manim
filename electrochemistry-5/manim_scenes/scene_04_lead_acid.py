"""Scene 04 — Running chemistry backwards.

A car (the opening plate) with two chips: "primary: one way" (struck) and
"secondary: runs both ways", with a two-headed arrow "discharge ⇄ charge".

A lead–acid case in 3D (``car_battery``, ``bm.LEAD.cells`` = 6): the lid
lifts and the six compartments pull apart; tag "6 compartments"; note "lead
and lead dioxide plates in sulfuric acid".

One compartment (``LeadCell``): grey lead plates (−), brown lead dioxide plates
(+), purple acid tokens, a hydrometer bar "acid left". Predict: "discharging:
what do the two plates become?" with a countdown.

Discharge: "headlights" on the wire; gold electrons run − → + over the top
while ``done`` climbs to ``bm.LEAD.events``: both kinds of plate turn
off-white, two acid tokens go and two water tokens appear per event, and the
hydrometer bar falls. Chips "both → lead sulfate", "acid used, water made". The
overall reaction from ``bm.LEAD`` underneath.

Charging: "charger" replaces the load, the electrons run back, the plates and
the acid are rebuilt ("discharge: galvanic", "charge: electrolysis · part 4").

Six cells in series as a staircase of 2 V steps, labelled 2 … 12 V
(``bm.LEAD.cell_volts``, ``battery_volts``); boxed "12 V".

The trap: a 2 × 2 table, columns "discharge" and "charge", rows "− plate" and
"+ plate"; the names come from ``em.POLARITY`` (anode ↔ cathode swap) while
the signs stay; chip "+ and − never change".
"""

from manim_scenes.lesson_flow import *


class Scene04LeadAcid(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "04", "Running chemistry backwards")
    L = bm.LEAD

    # --- 0. a rechargeable (secondary) battery ------------------------------------------------------------------------
    car = device_plate("car", [-3.6, -0.3, 0], 4.2, powered=True)
    scene.play(FadeIn(car, shift=UP * 0.15), run_time=0.8)
    scene.play(FadeOut(head), run_time=0.4)
    one = chip("primary: one way", cfg.MUTED, cfg.FONT["small"]).move_to([3.4, 1.6, 0])
    scene.play(FadeIn(one), run_time=0.5)
    cut = strike(one, cfg.RED)
    scene.play(Create(cut), run_time=0.4)
    two = chip("secondary: runs both ways", cfg.GREEN, cfg.FONT["small"]).move_to([3.4, 0.3, 0])
    scene.play(FadeIn(two, shift=DOWN * 0.1), run_time=0.6)
    arrows = VGroup(Arrow(LEFT * 1.6, RIGHT * 1.6, buff=0, color=cfg.ELECTRON, stroke_width=6).shift(UP * 0.2),
                    Arrow(RIGHT * 1.6, LEFT * 1.6, buff=0, color=cfg.GOLD, stroke_width=6).shift(DOWN * 0.2))
    arrows.move_to([3.4, -1.15, 0])
    words = VGroup(txt("discharge", cfg.FONT["tiny"], cfg.ELECTRON).next_to(arrows, UP, buff=0.14),
                   txt("charge", cfg.FONT["tiny"], cfg.GOLD).next_to(arrows, DOWN, buff=0.14))
    play_in(scene, t, 1, GrowArrow(arrows[0]), GrowArrow(arrows[1]), FadeIn(words), run_time=0.9)

    # --- 1. the car battery: six compartments ------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(*[FadeOut(m) for m in (car, one, cut, two, arrows, words)], run_time=0.5)
    explode = Knob(0.0)
    box, bn = car_battery([0, -0.2, 0], explode=explode, zoom=1.35, yaw=0.5, pitch=0.32)
    show(scene, box, 0.8)
    scene.play(explode.to(box, 1.0), box.turn(yaw=0.32), run_time=2.6, rate_func=smooth)
    six = chip(f"{rd.integer_words(L.cells)} compartments", cfg.GOLD, cfg.FONT["small"]).move_to([0, 2.95, 0])
    scene.play(FadeIn(six, shift=DOWN * 0.1), run_time=0.5)
    plates = note("lead and lead dioxide plates in sulfuric acid").move_to([0, -3.3, 0])
    play_in(scene, t, 2, FadeIn(plates), box.turn(yaw=0.62), run_time=3.0, rate_func=smooth)

    # --- 2. one compartment; predict --------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, box, 0.5, FadeOut(six), FadeOut(plates))
    done = ValueTracker(0.0)
    cell = LeadCell(done, at=[-2.5, -0.45, 0], w=6.2, h=3.6)
    pb = txt("lead (−)", cfg.FONT["small"], cfg.LEAD_METAL).move_to([cell.o()[0] + cell.neg_x, -2.65, 0])
    pbo2 = txt("lead dioxide (+)", cfg.FONT["small"], "#D08B6E").move_to([cell.o()[0] + cell.pos_x, -2.65, 0])
    acid_t = lines("acid", "left", color=cfg.ANION, size=cfg.FONT["tiny"], buff=0.1).next_to(cell.meter, RIGHT, buff=0.15)
    scene.play(FadeIn(cell), FadeIn(pb), FadeIn(pbo2), FadeIn(acid_t), run_time=0.8)
    ask = lines("discharging:", "the plates become?", color=cfg.GOLD, size=cfg.FONT["small"]).move_to([4.75, 0.9, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.5)
    left = time_left(scene, t, 3)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [4.75, -0.9, 0], 3)

    # --- 3. discharge: both plates → lead sulfate; acid used, water made -------------------------------------------
    beat(scene, t, 3)
    load = chip_of("headlights", cfg.GOLD).move_to(cell.load_point() + UP * 0.42)
    scene.play(FadeOut(ask), FadeIn(load), cell.flow_alpha.animate.set_value(1.0), run_time=0.6)
    scene.play(done.animate.set_value(L.events), run_time=6.0, rate_func=linear)
    both = chip("both → lead sulfate", cfg.LEAD_SULFATE, cfg.FONT["small"]).move_to([4.85, 1.2, 0])
    scene.play(FadeIn(both, shift=LEFT * 0.1), run_time=0.5)
    scene.wait(1.4)
    used = lines("acid used,", "water made", color=cfg.WATER_O, size=cfg.FONT["small"]).move_to([4.85, -0.2, 0])
    scene.play(FadeIn(used, shift=LEFT * 0.1), Indicate(cell.meter.fill, color=cfg.ANION, scale_factor=1.06),
               run_time=0.8)
    scene.wait(1.0)
    scene.play(FadeOut(pb), FadeOut(pbo2), run_time=0.4)
    whole = reaction(L.overall_l, L.overall_r, cfg.FONT["body"], cfg.WHITE).move_to([0, -3.1, 0])
    fit_width(whole, 13.2)
    play_in(scene, t, 4, FadeIn(whole, shift=UP * 0.1), run_time=0.7)

    # --- 4. charging: the charger drives electrons back ------------------------------------------------------------
    beat(scene, t, 4)
    charger = chip_of("charger", cfg.GOLD).move_to(load)
    scene.play(FadeOut(load), FadeOut(both), FadeOut(used), FadeOut(whole), run_time=0.4)
    scene.play(FadeIn(charger), run_time=0.4)
    scene.play(done.animate.set_value(0.0), run_time=5.5, rate_func=linear)
    kinds = VGroup(txt("discharge: galvanic", cfg.FONT["small"], cfg.ELECTRON),
                   txt("charge: electrolysis", cfg.FONT["small"], cfg.GOLD),
                   note("as in part four")).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([4.85, 0.3, 0])
    scene.play(FadeIn(kinds[0]), run_time=0.5)
    scene.play(FadeIn(kinds[1]), FadeIn(kinds[2]), run_time=0.5)
    play_in(scene, t, 5, cell.flow_alpha.animate.set_value(0.0), run_time=0.8)

    # --- 5. six cells in series: a staircase of 2 V steps ----------------------------------------------------------
    beat(scene, t, 5)
    cell.clear_updaters()
    clear(scene, run_time=0.5)
    step_h, step_w = 0.5, 1.3
    x0, y0 = -4.6, -2.6
    steps = VGroup()
    for k in range(L.cells):
        block = Rectangle(width=step_w - 0.08, height=step_h * (k + 1), stroke_color=mu.mix(cfg.VOLTAGE, cfg.WHITE, 0.3),
                          stroke_width=2, fill_color=cfg.VOLTAGE, fill_opacity=0.25 + 0.1 * k)
        block.move_to([x0 + k * step_w, y0 + step_h * (k + 1) / 2, 0])
        tag = txt(f"{(k + 1) * L.cell_volts:g} V", cfg.FONT["tiny"], cfg.VOLTAGE).next_to(block, UP, buff=0.12)
        steps.add(VGroup(block, tag))
    per = txt(f"{L.cell_volts:g} V per cell", cfg.FONT["small"], cfg.WHITE).move_to([-3.2, 2.6, 0])
    scene.play(FadeIn(per), run_time=0.4)
    scene.play(LaggedStart(*[FadeIn(s, shift=UP * 0.15) for s in steps], lag_ratio=0.3), run_time=2.6)
    total = boxed(txt(f"{L.battery_volts:g} V", cfg.FONT["title"], cfg.RESULT)).move_to([4.6, 0.6, 0])
    play_in(scene, t, 6, FadeIn(total, scale=1.15), run_time=0.6)

    # --- 6. the trap: anode/cathode swap, + and − stay ----------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    P = em.POLARITY
    cols = (("discharge", "galvanic", cfg.ELECTRON, 0.4), ("charge", "electrolytic", cfg.GOLD, 4.3))
    neg, pos = P["galvanic"]["anode"], P["galvanic"]["cathode"]     # the plates' fixed signs
    rows = ((f"{neg} plate", neg, 0.55), (f"{pos} plate", pos, -1.45))
    grid = VGroup(Line([-5.8, 1.55, 0], [6.2, 1.55, 0]), Line([-5.8, -0.45, 0], [6.2, -0.45, 0]),
                  Line([-1.6, 2.6, 0], [-1.6, -2.5, 0]), Line([2.35, 2.6, 0], [2.35, -2.5, 0]))
    grid.set_stroke(cfg.MUTED, width=2.5, opacity=0.6)
    heads = VGroup(*[txt(name, cfg.FONT["body"], col).move_to([x, 2.1, 0]) for name, _, col, x in cols])
    sides = VGroup(*[txt(name, cfg.FONT["section"], cfg.WHITE).move_to([-3.7, y, 0]) for name, _, y in rows])
    scene.play(FadeIn(grid), FadeIn(heads), FadeIn(sides), run_time=0.7)
    cells = []
    for name, kind, col, x in cols:
        for _, sign, y in rows:
            role = next(r for r, s in P[kind].items() if s == sign)
            colour = cfg.ANODIC if role == "anode" else cfg.CATHODIC
            cells.append(txt(role, cfg.FONT["body"], colour).move_to([x, y, 0]))
    scene.play(FadeIn(cells[0]), FadeIn(cells[1]), run_time=0.6)
    scene.wait(1.4)
    scene.play(FadeIn(cells[2], shift=LEFT * 0.2), FadeIn(cells[3], shift=LEFT * 0.2), run_time=0.7)
    swap = note("anode = oxidation, so the names swap").move_to([2.35, -3.0, 0])
    scene.play(FadeIn(swap), run_time=0.5)
    scene.wait(1.6)
    keep = chip("+ and − never change", cfg.GREEN, cfg.FONT["small"]).move_to([0, 3.25, 0])
    scene.play(FadeIn(keep, shift=DOWN * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(sides[0], color=cfg.GREEN, scale_factor=1.08),
                                     Indicate(sides[1], color=cfg.GREEN, scale_factor=1.08)])
