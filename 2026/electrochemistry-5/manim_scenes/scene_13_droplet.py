"""Scene 13 — The battery under a raindrop (the answer to the central question).

A drop of salt water on clean iron in cross-section (``DropletView``); caption
"one drop of salty water on clean iron".

Oxygen: salmon O₂ molecules are drawn more densely at the thin rim
(``bm.DROP.oxygen``); short arrows from the air into the rim and a long one
down to the centre; tags "thin edge: O₂ arrives easily" and "thick centre: O₂
runs short".

Predict: "where will the iron dissolve?" with two chips, "oxygen-rich edge" and
"oxygen-poor centre", and a countdown. Answer: the centre glows coral, "anode:
O₂-poor"; the rim glows cyan, "cathode: O₂-rich" (``bm.DROP.zone``); gold
electrons run outward through the iron, amber Fe²⁺ drift out and purple OH⁻ in;
a rust ring grows between the zones and a pit deepens at the centre.

The Evans drop in 3D (``evans_plate``): a steel plate seen from above with one
drop; the indicators develop — blue centre "Fe²⁺ · anode", pink rim "OH⁻ ·
cathode", the rust ring between; note "with two indicators (ferroxyl test)".

The checklist: four rows "anode", "cathode", "electrolyte", "electron path",
ticked under "battery" and then under "drop"; chip "a tiny galvanic cell,
short-circuited through its own metal".

The answer: split screen. Left, the lithium-ion cell discharging, its
electrons round the wire through "a device", chip "halves apart → work". Right,
a small drop cell running, chip "side by side → heat". Across the top: "the
same electron transfer"; boxed below: "a battery directs electrons; corrosion
wastes them".

Salt: purple Cl⁻ beads (one labelled) appear in the drop and the ions speed up; chips "ions
carry current easily" and "Cl⁻ attacks protective films"; note "why sea air is
hard on cars and bridges".
"""

from manim_scenes.lesson_flow import *


class Scene13Droplet(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "13", "The battery under a raindrop")
    D = bm.DROP

    # --- 0. one drop of salty water on iron ---------------------------------------------------------------------------
    tau = ValueTracker(0.0)
    drop = DropletView(tau, at=[0, -0.9, 0], R=4.2, H=1.9)
    scene.play(FadeOut(head), FadeIn(drop), run_time=0.8)
    cap = txt("one drop of salty water on clean iron", cfg.FONT["body"], cfg.WATER_O).move_to([0, 2.7, 0])
    scene.play(FadeIn(cap, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 1, tau.animate.set_value(2.0), run_time=4.0, rate_func=linear)

    # --- 1. oxygen reaches the thin edge easily -----------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(cap), run_time=0.3)
    rim_x = D.cathode_edge * drop.R + 0.35
    top_c = drop.point(0, drop.H)
    arrows = VGroup(*[Arrow(drop.point(s * rim_x, 1.6), drop.point(s * rim_x, 0.55), buff=0, color=cfg.OXYGEN,
                            stroke_width=6, max_tip_length_to_length_ratio=0.3) for s in (-1, 1)],
                    Arrow(top_c + UP * 0.9, drop.point(0, 0.25), buff=0, color=cfg.OXYGEN, stroke_width=4,
                          stroke_opacity=0.6, max_tip_length_to_length_ratio=0.12))
    easy = txt("thin edge: O₂ arrives easily", cfg.FONT["small"], cfg.OXYGEN).move_to([3.7, 2.4, 0])
    short = txt("thick centre: O₂ runs short", cfg.FONT["small"], cfg.MUTED).move_to([-3.4, 2.4, 0])
    scene.play(GrowArrow(arrows[0]), GrowArrow(arrows[1]), FadeIn(easy), tau.animate.set_value(3.0), run_time=1.2)
    scene.play(GrowArrow(arrows[2]), FadeIn(short), tau.animate.set_value(4.0), run_time=1.2)
    play_in(scene, t, 2, tau.animate.set_value(5.5), run_time=2.0, rate_func=linear)

    # --- 2. predict: edge or centre? --------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(arrows), FadeOut(easy), FadeOut(short), run_time=0.4)
    ask = txt("where will the iron dissolve?", cfg.FONT["body"], cfg.GOLD).move_to([0, 3.0, 0])
    opts = VGroup(chip("oxygen-rich edge", cfg.OXYGEN, cfg.FONT["small"]),
                  chip("oxygen-poor centre", cfg.MUTED, cfg.FONT["small"])).arrange(RIGHT, buff=0.8).move_to([0, 2.05, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    scene.play(FadeIn(opts), run_time=0.5)
    left = time_left(scene, t, 3)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [0, -3.2, 0], 3)

    # --- 3. the centre: anode; the rim: cathode -----------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(ask), opts[0].animate.set_opacity(0.25), Indicate(opts[1], color=cfg.ANODIC), run_time=0.8)
    scene.play(FadeOut(opts), drop.zones.animate.set_value(1.0), run_time=0.8)
    an = lines("anode", "O₂-poor", color=cfg.ANODIC, size=cfg.FONT["small"], buff=0.08).move_to(drop.point(0, -1.55))
    ca = VGroup(*[lines("cathode", "O₂-rich", color=cfg.CATHODIC, size=cfg.FONT["small"], buff=0.08)
                  .move_to(drop.point(s * (D.cathode_edge + 1) / 2 * drop.R, -1.55)) for s in (-1, 1)])
    scene.play(FadeIn(an), FadeIn(ca), run_time=0.6)
    scene.play(drop.flow.animate.set_value(1.0), tau.animate.set_value(7.0), run_time=1.5, rate_func=linear)
    play_in(scene, t, 4, tau.animate.set_value(11.0), drop.ring.animate.set_value(0.5), run_time=5.6, rate_func=linear)

    # --- 4. the Evans drop: indicators show it ------------------------------------------------------------------------
    beat(scene, t, 4)
    drop.clear_updaters()
    clear(scene, run_time=0.5)
    show_k = Knob(0.0)
    plate, pn = evans_plate([0, -0.1, 0], show=show_k, zoom=1.1, yaw=0.35, pitch=0.75)
    show(scene, plate, 0.8)
    ind = note("with two indicators (ferroxyl test)").move_to([0, 3.2, 0])
    scene.play(FadeIn(ind), run_time=0.4)
    scene.play(show_k.to(plate, 1.0), plate.turn(yaw=0.55), run_time=4.0, rate_func=smooth)
    spots = {}
    for key, point in (("blue", [0, 0.03, 0]), ("pink", [pn.radius * 0.93, 0.03, 0]),
                       ("ring", [0, 0.03, pn.radius * (D.anode_edge + D.cathode_edge) / 2])):
        probe = pn.label(Dot(radius=0.01, fill_opacity=0), np.array(point))
        probe.presence = 1.0          # invisible: placed only so we can read its screen point
        spots[key] = probe
    plate.refresh()
    marks = VGroup()
    for key, words, col, at in (("blue", ("blue: Fe²⁺", "anode"), "#6F9BFF", [-5.3, 1.3, 0]),
                                ("pink", ("pink: OH⁻", "cathode"), cfg.INDICATOR_PINK, [5.3, 1.3, 0]),
                                ("ring", ("rust ring",), cfg.RUST, [4.6, -2.7, 0])):
        label = lines(*words, color=col, size=cfg.FONT["small"], buff=0.06).move_to(at)
        tip = spots[key].content.get_center()
        start_pt = label.get_bottom() + DOWN * 0.1 if key != "ring" else label.get_left() + LEFT * 0.1
        marks.add(VGroup(label, Arrow(start_pt, tip, buff=0.08, color=col, stroke_width=4,
                                      max_tip_length_to_length_ratio=0.12)))
    for mark in marks:
        scene.play(FadeIn(mark[0]), GrowArrow(mark[1]), run_time=0.6)
        scene.wait(1.5)
    play_in(scene, t, 5, Indicate(marks[2][0], color=cfg.RUST), run_time=0.8)

    # --- 5. every part of a cell is here ------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, plate, 0.5, FadeOut(ind), FadeOut(marks))
    parts = ("anode", "cathode", "electrolyte", "electron path")
    rows = VGroup(*[txt(p, cfg.FONT["body"], cfg.WHITE).move_to([-3.6, 1.4 - 1.0 * k, 0]) for k, p in enumerate(parts)])
    cols = VGroup(txt("battery", cfg.FONT["body"], cfg.GREEN).move_to([1.2, 2.4, 0]),
                  txt("drop", cfg.FONT["body"], cfg.WATER_O).move_to([4.2, 2.4, 0]))
    scene.play(FadeIn(rows), FadeIn(cols), run_time=0.7)
    ticks_b = VGroup(*[check_mark(0.24).move_to([1.2, 1.4 - 1.0 * k, 0]) for k in range(4)])
    ticks_d = VGroup(*[check_mark(0.24).move_to([4.2, 1.4 - 1.0 * k, 0]) for k in range(4)])
    scene.play(LaggedStart(*[Create(m) for m in ticks_b], lag_ratio=0.25), run_time=1.6)
    scene.wait(0.6)
    scene.play(LaggedStart(*[Create(m) for m in ticks_d], lag_ratio=0.45), run_time=3.4)
    tiny = chip("a tiny galvanic cell, short-circuited through its own metal", cfg.GOLD, cfg.FONT["small"])
    tiny.move_to([0, -3.0, 0])
    fit_width(tiny, 13.6)
    play_in(scene, t, 6, FadeIn(tiny, shift=UP * 0.1), run_time=0.7)

    # --- 6. the answer: same electron transfer; work vs heat -----------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    same = txt("the same electron transfer", cfg.FONT["section"], cfg.ELECTRON).move_to([0, 3.15, 0])
    scene.play(FadeIn(same, shift=DOWN * 0.1), run_time=0.7)
    divider = DashedLine([0, 2.4, 0], [0, -2.0, 0], stroke_color=cfg.MUTED, stroke_width=2)
    soc = Knob(1.0)
    cell, ns = liion_stage([-3.7, -0.1, 0], soc=soc, zoom=0.56, yaw=0.42, pitch=0.26)
    show(scene, cell, 0.7, FadeIn(divider))
    dev = ns.label(chip_of("a device", cfg.GOLD, cfg.FONT["tiny"]), ns.load_point, UP * 0.32)
    scene.play(cell.fade(dev, 1.0), soc.to(cell, 0.85), run_time=1.2, rate_func=linear)
    tau2 = ValueTracker(0.0)
    small = DropletView(tau2, at=[3.7, -0.6, 0], R=2.7, H=1.25, n_o2=18)
    small.zones.set_value(1.0)
    small.flow.set_value(1.0)
    small.ring.set_value(0.6)
    scene.play(FadeIn(small), soc.to(cell, 0.75), tau2.animate.set_value(1.2), run_time=1.0, rate_func=linear)
    work = chip("halves apart → work", cfg.GREEN, cfg.FONT["small"]).move_to([-3.7, -2.4, 0])
    heat = chip("side by side → heat", cfg.RED, cfg.FONT["small"]).move_to([3.7, -2.4, 0])
    scene.play(FadeIn(work, shift=UP * 0.1), soc.to(cell, 0.55), tau2.animate.set_value(3.5), run_time=2.6,
               rate_func=linear)
    scene.play(FadeIn(heat, shift=UP * 0.1), soc.to(cell, 0.35), tau2.animate.set_value(6.0), run_time=2.6,
               rate_func=linear)
    answer = boxed(txt("a battery directs electrons; corrosion wastes them", cfg.FONT["body"], cfg.RESULT))
    answer.move_to([0, -3.3, 0])
    fit_width(answer, 13.8)
    scene.play(FadeIn(answer, shift=UP * 0.1), soc.to(cell, 0.25), tau2.animate.set_value(7.5), run_time=1.6,
               rate_func=linear)
    play_in(scene, t, 7, soc.to(cell, 0.05), tau2.animate.set_value(12.0), run_time=6.0, rate_func=linear)

    # --- 7. salt makes it worse ----------------------------------------------------------------------------------------
    beat(scene, t, 7)
    small.clear_updaters()
    clear(scene, run_time=0.5)
    tau3 = ValueTracker(0.0)
    salty = DropletView(tau3, at=[0, -1.0, 0], R=4.2, H=1.9)
    salty.zones.set_value(1.0)
    salty.flow.set_value(1.0)
    salty.ring.set_value(0.5)
    scene.play(FadeIn(salty), run_time=0.6)
    cl = VGroup()
    for k, x in enumerate(np.linspace(-3.1, 3.1, 7)):
        top = 1.9 * math.sqrt(max(0.0, 1 - (x / 4.2) ** 2)) ** 0.9
        y = min(0.55 + 0.4 * (k % 2), top - 0.3)
        cl.add(bead(salty.point(x, y), cfg.ANION, 0.13))
    cl_t = txt("Cl⁻", cfg.FONT["small"], cfg.ANION).next_to(cl[3], UP, buff=0.12)
    cl.add(cl_t)
    scene.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in cl], lag_ratio=0.1), tau3.animate.set_value(3.0),
               run_time=1.6, rate_func=linear)
    c1 = chip("ions carry current easily", cfg.CATION, cfg.FONT["small"]).move_to([-3.4, 2.8, 0])
    c2 = chip("Cl⁻ attacks protective films", cfg.ANION, cfg.FONT["small"]).move_to([3.4, 2.8, 0])
    scene.play(FadeIn(c1, shift=DOWN * 0.1), tau3.animate.set_value(6.5), run_time=2.0, rate_func=linear)
    scene.play(FadeIn(c2, shift=DOWN * 0.1), tau3.animate.set_value(10.0), run_time=2.0, rate_func=linear)
    sea = note("why sea air is hard on cars and bridges").move_to([0, -3.3, 0])
    scene.play(FadeIn(sea), tau3.animate.set_value(12.0), run_time=1.2, rate_func=linear)
    finish(scene, t, fill=lambda s: [tau3.animate(rate_func=linear).set_value(12.0 + 2.4 * s)])
