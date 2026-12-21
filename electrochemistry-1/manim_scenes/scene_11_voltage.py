"""Scene 11 — Why do electrons move?

The 3D Daniell cell runs, bulb lit (``cell_stage``); the question "Why do
electrons leave the zinc at all?". The bulb fades and a voltmeter box takes
its place; the electrons stop ("almost no current"), yet the display reads
1.10 V (``pm.DANIELL.e_cell``). On the right a potential ladder grows
(``PotentialLadder``, an E° axis in volts): a copper bar high, a zinc bar low
("two levels"); then their standard values +0.34 V and −0.76 V
(``pm.E_STD``, NCERT table) and a rose double arrow between them, 1.10 V. Top
left: E°cell = E°cathode − E°anode = 0.34 − (−0.76) = 1.10 V, boxed. The
ladder gives way to "1 V = 1 J per C" and a rose energy bar "1 C from zinc to
copper → 1.10 J". Last: Volta's pile of zinc and copper discs with brine-soaked
cloth between ("Volta, 1800"), and three Daniell-cell symbols in a row, each
1.10 V, braced together: 3.30 V (``pm.STACK``).
"""

from manim_scenes.lesson_flow import *


class Scene11Voltage(Scene):
    def construct(self) -> None:
        play_scene(self)


def volta_pile(at, layers: int = 5) -> VGroup:
    """Discs of zinc and copper with brine-soaked cloth between, in a stack."""
    group = VGroup()
    y = 0.0
    for i in range(layers):
        for color, h in ((cfg.ZINC, 0.2), (cfg.COPPER, 0.2), ("#D9CBA3", 0.12)):
            disc = Ellipse(width=1.8, height=0.42, stroke_color=mu.shade(color, 0.55), stroke_width=2,
                           fill_color=color, fill_opacity=1)
            side = Rectangle(width=1.8, height=h, stroke_width=0, fill_color=mu.shade(color, 0.75), fill_opacity=1)
            side.move_to([0, y + h / 2, 0])
            disc.move_to([0, y + h, 0])
            group.add(side, disc)
            y += h
    rods = VGroup(*[Line([x, -0.2, 0], [x, y + 0.5, 0], stroke_color=cfg.STEEL, stroke_width=5) for x in (-1.15, 1.15)])
    base = RoundedRectangle(width=2.8, height=0.25, corner_radius=0.06, stroke_width=0, fill_color=cfg.STEEL,
                            fill_opacity=1).move_to([0, -0.25, 0])
    pile = VGroup(base, rods, group).move_to(at)
    return pile


def cell_symbol(color: str = cfg.VOLTAGE) -> VGroup:
    long = Line(UP * 0.45, DOWN * 0.45, stroke_color=cfg.WHITE, stroke_width=6)
    short = Line(UP * 0.25, DOWN * 0.25, stroke_color=cfg.WHITE, stroke_width=10).shift(RIGHT * 0.3)
    leads = VGroup(Line(LEFT * 0.5, ORIGIN, stroke_color=cfg.WIRE, stroke_width=5),
                   Line(RIGHT * 0.3, RIGHT * 0.8, stroke_color=cfg.WIRE, stroke_width=5))
    sym = VGroup(leads, long, short)
    val = txt(rd.volts(pm.DANIELL.e_cell), cfg.FONT["small"], color).next_to(sym, DOWN, buff=0.3)
    return VGroup(sym, val)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11", "Why do electrons move?")
    D, S = pm.DANIELL, pm.STACK

    # --- 0. why do electrons leave the zinc? -------------------------------------------------------------------------------------
    cell, ns = cell_stage(at=[-3.0, -0.75, 0], zoom=0.88, yaw=0.14, pitch=0.24, bulb_height=1.48)
    ns.current.value = 1.0
    show(scene, cell, 0.8)
    why = lines("Why do electrons", "leave the zinc at all?", color=cfg.GOLD, size=cfg.FONT["section"]).move_to([3.6, 0.4, 0])
    scene.play(FadeIn(why, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 1, *cell.turn(yaw=0.2), run_time=1.0)

    # --- 1. swap the bulb for a voltmeter: 1.10 V with no current ----------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(why), ns.bulb_show.to(cell, 0.0), run_time=0.7)
    readout = txt(rd.volts(D.e_cell), cfg.FONT["small"], cfg.VOLTAGE)
    fit_width(readout, 0.96)
    reading = ns.label(readout, ns.centre + np.array([0.0, 0.0, 0.17]))
    meter_t = ns.label(txt("voltmeter", cfg.FONT["small"], cfg.WHITE), ns.centre + np.array([0.0, 0.45, 0.0]), UP * 0.4)
    scene.play(cell.fade(ns.meter, 1.0), cell.fade(meter_t, 1.0), run_time=0.8)
    scene.play(ns.current.to(cell, 0.0), run_time=1.0)
    none = note("almost no current", cfg.MUTED).move_to([-3.0, -3.40, 0])
    scene.play(FadeIn(none), run_time=0.5)
    scene.wait(0.6)
    play_in(scene, t, 2, cell.fade(reading, 1.0), Flash(cell.screen_point(ns.centre), color=cfg.VOLTAGE,
                                                        flash_radius=0.9), run_time=0.9)

    # --- 2. two levels ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    ladder = PotentialLadder([("Cu", r"\mathrm{Cu^{2+}|Cu}", D.e_cathode, cfg.COPPER),
                              ("Zn", r"\mathrm{Zn^{2+}|Zn}", D.e_anode, cfg.ZINC)],
                             lo=-1.0, hi=0.6, height=5.0, at=[3.3, -0.2, 0], bar=2.0)
    cu_row, zn_row = ladder.bars["Cu"], ladder.bars["Zn"]
    scene.play(FadeOut(none), FadeIn(VGroup(*ladder.submobjects)), run_time=0.7)
    scene.play(Create(cu_row.line), FadeIn(cu_row[0]), FadeIn(cu_row.label), run_time=0.7)
    scene.play(Create(zn_row.line), FadeIn(zn_row[0]), FadeIn(zn_row.label), run_time=0.7)
    hi = note("higher", cfg.COPPER).next_to(cu_row.label, DOWN, buff=0.3)
    lo = note("lower", cfg.ZINC).next_to(zn_row.label, UP, buff=0.3)
    play_in(scene, t, 3, FadeIn(hi), FadeIn(lo), run_time=0.6)

    # --- 3. +0.34 and −0.76: the gap is E°cell -----------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(hi), FadeOut(lo), cell.fade(meter_t, 0.0), FadeIn(cu_row.value), run_time=0.6)
    scene.play(FadeIn(zn_row.value), run_time=0.6)
    gap = ladder.gap("Cu", "Zn", x=1.0)
    scene.play(GrowFromCenter(gap.arrow), FadeIn(gap.label), run_time=0.8)
    line1 = eq(r"E^\circ_\mathrm{cell} = E^\circ_\mathrm{cathode} - E^\circ_\mathrm{anode}", cfg.FONT["body"], cfg.WHITE)
    line2 = eq(rf"= {rd.fixed(D.e_cathode, 2)} - ({rd.signed_tex(D.e_anode, 2)}) = {rd.fixed(D.e_cell, 2)}\ \mathrm{{V}}",
               cfg.FONT["body"], cfg.WHITE)
    calc = VGroup(line1, line2).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    fit_width(calc, 5.75)
    calc.move_to([-3.2, 3.1, 0])
    scene.play(Write(line1), run_time=1.0)
    scene.play(Write(line2), run_time=1.0)
    frame = boxed(calc, cfg.VOLTAGE).frame
    play_in(scene, t, 4, Create(frame), run_time=0.6)

    # --- 4. a volt is a joule per coulomb ----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(ladder, cu_row, zn_row, gap)), FadeOut(line1), FadeOut(line2), FadeOut(frame), run_time=0.5)
    volt = eq(r"1\ \mathrm{V} = 1\ \mathrm{J}\ /\ \mathrm{C}", cfg.FONT["section"], cfg.VOLTAGE).move_to([3.6, 1.2, 0])
    scene.play(Write(volt), run_time=0.9)
    bar = energy_bar(D.e_cell, 1.6, cfg.VOLTAGE, width=0.9).move_to([1.2, -2.6, 0], aligned_edge=DOWN)
    joules = lines("1 C from zinc to copper", f"up to {rd.fixed(D.e_cell, 2)} J of work", color=cfg.WHITE, size=cfg.FONT["small"])
    joules.next_to(bar, RIGHT, buff=0.45).align_to(bar, UP)
    joules[1].set_color(cfg.VOLTAGE)
    scene.play(GrowFromEdge(bar, DOWN), FadeIn(joules[0]), run_time=1.0)
    play_in(scene, t, 5, FadeIn(joules[1], shift=UP * 0.1), run_time=0.6)

    # --- 5. stack them: Volta 1800; 3 × 1.10 = 3.30 V ----------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, cell, 0.6, FadeOut(VGroup(volt, bar, joules)))
    pile = volta_pile([-4.2, -0.6, 0])
    pile_t = VGroup(txt("Volta's pile", cfg.FONT["body"], cfg.WHITE),
                    txt(str(pm.VOLTA_YEAR), cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.15).next_to(pile, UP, buff=0.35)
    scene.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.2) for m in pile], lag_ratio=0.3), FadeIn(pile_t), run_time=1.4)
    scene.wait(0.8)
    row = VGroup(*[cell_symbol() for _ in range(S.cells)]).arrange(RIGHT, buff=0.55).scale(1.45).move_to([2.6, 0.9, 0])
    scene.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in row], lag_ratio=0.35), run_time=1.3)
    brace = Brace(row, DOWN, color=cfg.VOLTAGE)
    total = txt(rd.volts(S.voltage), cfg.FONT["title"], cfg.VOLTAGE).next_to(brace, DOWN, buff=0.3)
    scene.play(GrowFromCenter(brace), FadeIn(total, scale=1.1), run_time=0.9)
    add = note("in a row, voltages add", cfg.VOLTAGE).next_to(total, DOWN, buff=0.3)
    scene.play(FadeIn(add), run_time=0.5)
    finish(scene, t, fill=lambda left: [Indicate(total, color=cfg.VOLTAGE, scale_factor=1.06)])
