"""Scene 07 — What decides resistance?

A projected 3D box of salt solution (``column_stage``) with a pale + plate
(left) and a − plate (right): "salt solution", "metal plates". A shaded cylindrical battery above
is wired to the plates (stage Segments that follow the box); the ions start to
drift (cations toward −, anions toward +) and a white "current" arrow appears
over the box. Name: V = I R, "R: how strongly the box opposes the current".

The box is 0.010 mol/L KCl, l = 1 cm, A = 1 cm² (``cm.COLUMN``): a live
readout R = 710 Ω. Predict: twice as long? (3-2-1.) The length knob slides
1 → 2 cm and the readout climbs to 1420 Ω: "doubles". Back to 1 cm, then the
end area 1 → 2 cm²: 355 Ω, "twice as many lanes: halves". Last, the name:
R = ρ l / A, with "ρ: resistivity — a property of the solution itself".
"""

from manim_scenes.lesson_flow import *


class Scene07Resistance(Scene):
    def construct(self) -> None:
        play_scene(self)


def ohm_readout(value, at) -> VGroup:
    """A big live 'R = 710 Ω' (coral)."""
    head = eq("R =", cfg.FONT["section"], cfg.RESIST)
    num = DecimalNumber(value(), num_decimal_places=0, font_size=84, color=cfg.RESIST, group_with_commas=False)
    unit = eq(r"\Omega", cfg.FONT["section"], cfg.RESIST)
    row = VGroup(head, num, unit).arrange(RIGHT, buff=0.22).move_to(at)
    anchor = row.get_left()

    def follow(m: VGroup) -> None:
        m[1].set_value(value())
        m.arrange(RIGHT, buff=0.22).move_to(anchor, aligned_edge=LEFT)

    row.add_updater(follow)
    return row


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "What decides resistance?")
    C = cm.COLUMN

    # --- 0. a box of salt solution between two plates ------------------------------------------------------------------------
    stage, ns = column_stage(at=[-1.9, -0.45, 0], zoom=1.15, unit=2.3, yaw=-0.5, pitch=0.28)
    h = ns.half
    sol = ns.label(txt("salt solution", cfg.FONT["small"], cfg.LIQUID_CU), lambda: h() * np.array([0, -1, 1]),
                   DOWN * 0.45)
    plates = ns.label(txt("metal plates", cfg.FONT["small"], cfg.WHITE), lambda: h() * np.array([-1, 1, 0]),
                      UP * 0.45 + LEFT * 0.4)
    show(scene, stage, 1.0)
    scene.play(stage.fade(sol, 1.0), *stage.turn(yaw=-0.62), run_time=1.0)
    scene.play(stage.fade(plates, 1.0), *stage.turn(yaw=-0.72), run_time=1.0)
    play_in(scene, t, 1, *stage.turn(yaw=-0.5), run_time=2.5)

    # --- 1. a voltage drives a current: V = I R -------------------------------------------------------------------------------
    beat(scene, t, 1)
    # Keep the battery fixed as length and area change, while the leads follow the plates.
    cell_y = 2.64
    plus = np.array([-.91, cell_y, 0])
    minus = np.array([.88, cell_y, 0])
    terminals = [Drum([-.78, cell_y, 0], .13, .13, "#BCC5CA", axis=(1, 0, 0), stripe="#8D9FA5"),
                 Drum([.73, cell_y, 0], .19, .15, "#9DAEB5", axis=(1, 0, 0), stripe="#76848A")]
    casing = Drum([0, cell_y, 0], .21, .74, "#397D75", axis=(1, 0, 0), stripe="#78AEA1")
    battery = Apparatus([0, cell_y, 0], casing, *terminals, bias=.25)
    sign_tags = [ns.label(txt(sign, cfg.FONT["tiny"], color), point, UP * .36)
                 for sign, color, point in (("+", cfg.PLUS, plus), ("−", cfg.MINUS, minus))]

    def top(sx):
        return lambda: np.array([sx * h()[0], cell_y, 0.0])

    wires = [Segment(lambda: np.array([-h()[0], h()[1], 0.0]), top(-1), "#8EA8B9", width=4, opacity=.95),
             Segment(lambda: np.array([h()[0], h()[1], 0.0]), top(1), "#8EA8B9", width=4, opacity=.95),
             Segment(top(-1), plus, "#8EA8B9", width=4, opacity=.95),
             Segment(minus, top(1), "#8EA8B9", width=4, opacity=.95)]
    for piece in (battery, *wires):
        piece.presence = 0.0
    stage.add_body(battery, *wires)
    current = Vector(lambda: np.array([-0.55 * h()[0], h()[1] + 0.55, 0.0]),
                     lambda: np.array([0.55 * h()[0], h()[1] + 0.55, 0.0]), cfg.CURRENT, width=0.07, tip=0.26)
    current.presence = 0.0
    stage.add_overlay(current)
    i_tag = ns.label(txt("current", cfg.FONT["small"], cfg.CURRENT), lambda: np.array([h()[0], h()[1] + 0.55, 0.0]),
                     RIGHT * 1.0)
    scene.play(stage.fade(sol, 0.0), stage.fade(plates, 0.0), *[stage.fade(w, 1.0) for w in wires],
               stage.fade(battery, 1.0), *[stage.fade(tag, 1.0) for tag in sign_tags], run_time=0.9)
    drift = drive(stage, ns.drift, 0.22)
    scene.play(stage.fade(current, 1.0), stage.fade(i_tag, 1.0), run_time=0.8)
    scene.wait(1.5)
    law = eq_chip(r"V = I\,R", cfg.WHITE, cfg.FONT["section"]).move_to([5.0, 1.5, 0])
    scene.play(FadeIn(law, shift=UP * 0.1), run_time=0.8)
    meaning = lines("R: how strongly", "the box opposes", "the current", color=cfg.RESIST, size=cfg.FONT["body"])
    meaning.move_to([5.0, -0.5, 0])
    play_in(scene, t, 2, FadeIn(meaning, shift=UP * 0.1), run_time=0.8)

    # --- 2. our box: 0.010 M KCl, 1 cm, 1 cm² → 710 Ω ---------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(law), FadeOut(meaning), run_time=0.5)
    kcl = VGroup(chem(f"{C.conc:.2f}\\ M\\ KCl", cfg.FONT["body"], cfg.WHITE)).move_to([5.0, 2.6, 0])
    length = length_marker(ns)
    for seg in length:
        seg.presence = 0.0
    l_tag = ns.label(eq(r"l", cfg.FONT["body"], cfg.WHITE), lambda: h() * np.array([0, -1, 1]), DOWN * 0.62)
    a_face = ns.label(eq(r"A", cfg.FONT["body"], cfg.WHITE), lambda: h() * np.array([1, 0, 0]), RIGHT * 0.55)
    scene.play(FadeIn(kcl), run_time=0.6)
    scene.play(*[stage.fade(seg, 1.0) for seg in length], stage.fade(l_tag, 1.0), stage.fade(a_face, 1.0), run_time=0.8)
    dims = VGroup(eq(rf"l = {C.length:.0f}\ \mathrm{{cm}}", cfg.FONT["body"], cfg.WHITE),
                  eq(rf"A = {C.area:.0f}\ \mathrm{{cm^2}}", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.3,
                                                                                               aligned_edge=LEFT)
    dims.move_to([5.0, 1.3, 0])
    scene.play(FadeIn(dims), run_time=0.7)
    scene.wait(1.5)
    r = ohm_readout(ns.r, [4.6, -0.6, 0])
    scene.play(FadeIn(r, scale=1.05), run_time=0.8)
    play_in(scene, t, 3, Indicate(r[1], color=cfg.GOLD, scale_factor=1.06), run_time=0.8)

    # --- 3. predict: twice as long? ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    ask = txt("twice as long: R = ?", cfg.FONT["body"], cfg.GOLD).move_to([4.6, -2.3, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    left = time_left(scene, t, 4)
    if left > 3.4:
        scene.wait(left - 3.3)
    countdown(scene, [4.6, -3.25, 0], 3)

    # --- 4. it doubles --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ask), run_time=0.3)
    scene.play(ns.length.to(stage, 2 * C.length), *stage.turn(yaw=-0.42), run_time=1.6)
    l2 = eq(rf"l = {2 * C.length:.0f}\ \mathrm{{cm}}", cfg.FONT["body"], cfg.GOLD).move_to(dims[0], aligned_edge=LEFT)
    doubled = txt("R doubles", cfg.FONT["body"], cfg.GOLD).move_to([4.6, -2.3, 0])
    play_in(scene, t, 5, FadeTransform(dims[0], l2), FadeIn(doubled, shift=UP * 0.1), run_time=0.7)

    # --- 5. twice the area: twice the lanes, half the resistance ------------------------------------------------------------------
    beat(scene, t, 5)
    l1 = eq(rf"l = {C.length:.0f}\ \mathrm{{cm}}", cfg.FONT["body"], cfg.WHITE).move_to(dims[0], aligned_edge=LEFT)
    scene.play(FadeOut(doubled), FadeTransform(l2, l1), ns.length.to(stage, C.length), run_time=1.2)
    scene.wait(1.0)
    scene.play(ns.area.to(stage, 2 * C.area), *stage.turn(yaw=-0.6), run_time=1.6)
    a2 = eq(rf"A = {2 * C.area:.0f}\ \mathrm{{cm^2}}", cfg.FONT["body"], cfg.GOLD).move_to(dims[1], aligned_edge=LEFT)
    halves = lines("twice the lanes:", "R halves", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([4.6, -2.5, 0])
    play_in(scene, t, 6, FadeTransform(dims[1], a2), FadeIn(halves, shift=UP * 0.1), run_time=0.8)

    # --- 6. R = ρ l / A --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    a1 = eq(rf"A = {C.area:.0f}\ \mathrm{{cm^2}}", cfg.FONT["body"], cfg.WHITE).move_to(dims[1], aligned_edge=LEFT)
    scene.play(FadeOut(halves), FadeTransform(a2, a1), ns.area.to(stage, C.area), run_time=1.0)
    r.clear_updaters()
    scene.play(FadeOut(VGroup(kcl, l1, a1, r)), run_time=0.5)
    name = eq_chip(r"R = \rho\,\frac{l}{A}", cfg.RESIST, cfg.FONT["title"]).move_to([4.6, 1.0, 0])
    scene.play(FadeIn(name, scale=1.05), run_time=0.9)
    rho = VGroup(VGroup(eq(r"\rho", cfg.FONT["section"], cfg.RESIST), txt(": resistivity,", cfg.FONT["body"], cfg.WHITE))
                 .arrange(RIGHT, buff=0.12),
                 lines("a property of", "the solution itself", color=cfg.WHITE, size=cfg.FONT["body"])).arrange(DOWN, buff=0.2)
    rho.move_to([4.6, -1.4, 0])
    scene.play(FadeIn(rho, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left_s: [*stage.turn(yaw=-0.45)])
