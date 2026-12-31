"""Scene 14 — Your turn, and the endless machine. The challenge
(``CHALLENGE``): the hero cylinder pushed in by a blue arrow (150 J of work
on the gas) while orange arrows leave through the floor (50 J of heat
released), with the two givens beside it. "ΔU = ?" and a four-second
countdown. The answer on its own screen, three lines in their colours:
w = +150 J, q = −50 J, ΔU = +100 J (boxed). Then the cycle: a closed loop on
a p–V graph traced by a gold dot that returns to its start — "back to the
start: ΔU = 0", so net work out must equal net energy in. The payers appear
one by one: fuel, a battery, incoming heat, a falling weight. Last, a 3D
wheel spinning on its own labelled "work forever, nothing pays?" is struck
through in red: it would break the first law.
"""

from manim_scenes.lesson_flow import *

C = pm.CHALLENGE


class Scene14YourTurn(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Your turn, and the endless machine")

    # --- 0. the challenge ------------------------------------------------------------------------------------------
    stage, cyl = cylinder_stage(at=[-3.8, -0.7, 0], zoom=1.15, yaw=0.35, pitch=0.3, litres=2.4, pump=True,
                                glass_top=height_of(2.4) + PISTON_T + 0.2)
    push = hidden(work_vector(cyl, down=True, length=1.0))
    leave = hidden(*heat_vectors(cyl, inward=False))
    stage.add_overlay(push, *leave)
    turn = result_label("your turn", cfg.GOLD, cfg.FONT["title"]).move_to([3.4, 2.7, 0])
    show(scene, stage, 0.7, FadeIn(turn, shift=DOWN * 0.1))
    scene.play(stage.fade(push, 1.0), cyl.to_litres(1.7), run_time=1.6)
    given_w = VGroup(txt("work on the gas", cfg.FONT["body"], cfg.WORK),
                     txt(f"{fx(C.w)} J", cfg.FONT["title"], cfg.WORK)).arrange(DOWN, buff=0.15).move_to([3.4, 1.0, 0])
    scene.play(FadeIn(given_w, shift=LEFT * 0.1), run_time=0.7)
    scene.wait(1.2)
    scene.play(*[stage.fade(a, 1.0) for a in leave], run_time=0.6)
    given_q = VGroup(txt("heat released", cfg.FONT["body"], cfg.HEAT),
                     txt(f"{fx(C.heat_out)} J", cfg.FONT["title"], cfg.HEAT)).arrange(DOWN, buff=0.15).move_to([3.4, -1.0, 0])
    scene.play(FadeIn(given_q, shift=LEFT * 0.1), run_time=0.7)
    ask = eq(r"\Delta U=\,?", cfg.FONT["title"], cfg.U_COLOR).move_to([3.4, -2.7, 0])
    play_in(scene, t, 1, FadeIn(ask, scale=1.05), run_time=0.6)

    # --- 1. pause and try it ------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    cue(scene, t, beat_time(scene, 1) + 1.5)
    countdown(scene, [0.2, 2.4, 0], 4)

    # --- 2. the answer ---------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.5, FadeOut(turn), FadeOut(given_w), FadeOut(given_q), FadeOut(ask))
    rows = VGroup(eq(rf"w={rd.joules_tex(C.w)}", cfg.FONT["title"], cfg.WORK),
                  eq(rf"q={rd.joules_tex(C.q)}", cfg.FONT["title"], cfg.HEAT),
                  eq(rf"\Delta U={rd.joules_tex(C.du)}", cfg.FONT["title"], cfg.U_COLOR)).arrange(DOWN, buff=0.45)
    rows.move_to([0, 0.2, 0])
    scene.play(FadeIn(rows[0], shift=RIGHT * 0.1), run_time=0.6)
    scene.wait(1.0)
    scene.play(FadeIn(rows[1], shift=RIGHT * 0.1), run_time=0.6)
    scene.wait(1.2)
    scene.play(FadeIn(rows[2], shift=RIGHT * 0.1), run_time=0.6)
    play_in(scene, t, 3, Create(glow_frame(rows[2], cfg.RESULT, buff=0.18)), run_time=0.6)

    # --- 3. a full cycle: back to the start, ΔU = 0 ------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    g = PVGraph(at=[-2.8, -0.3, 0], x_length=6.6, y_length=5.2)
    centre, rv, rp = np.array([2.0, 2.0]), 0.85, 0.8
    loop = ParametricFunction(lambda a: g.c2p(centre[0] + rv * np.cos(a), centre[1] + rp * np.sin(a)), t_range=[0, TAU],
                              color=cfg.GOLD, stroke_width=6)
    phase = ValueTracker(PI)
    dot = always_redraw(lambda: glow_dot(g.c2p(centre[0] + rv * np.cos(phase.get_value()),
                                               centre[1] + rp * np.sin(phase.get_value())), cfg.GOLD, 0.12))
    scene.play(Create(g.axes), run_time=0.8)
    scene.play(Create(loop), run_time=1.2)
    scene.add(dot)
    scene.play(phase.animate(rate_func=linear).set_value(PI - TAU), run_time=4.0)
    back = result_label("back to the start", cfg.GOLD, cfg.FONT["section"]).move_to([4.4, 1.6, 0])
    zero = eq(r"\Delta U_{\mathrm{cycle}}=0", cfg.FONT["title"], cfg.U_COLOR).move_to([4.4, 0.3, 0])
    scene.play(FadeIn(back, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 4, FadeIn(zero, shift=UP * 0.1), run_time=0.6)

    # --- 4. work out must be paid for --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    dot.clear_updaters()
    scene.play(FadeOut(back), run_time=0.25)
    scene.play(zero.animate.move_to([4.4, 2.6, 0]), run_time=0.35)
    paid = txt("net work out = net energy in", cfg.FONT["body"], cfg.WHITE).move_to([4.4, 1.4, 0])
    fit_width(paid, 6.2)
    scene.play(FadeIn(paid), run_time=0.6)
    payers = VGroup(*[chip(w, c, cfg.FONT["body"]) for w, c in (("fuel", cfg.CORAL), ("a battery", cfg.CYAN),
                                                                 ("heat in", cfg.HEAT), ("a falling weight", cfg.PEXT))])
    payers.arrange_in_grid(rows=2, cols=2, buff=(0.4, 0.4)).move_to([4.4, -0.6, 0])
    fit_width(payers, 6.4)
    for p in payers:
        scene.play(FadeIn(p, shift=UP * 0.1), run_time=0.45)
        scene.wait(0.75)
    play_in(scene, t, 5, Wait(), run_time=0.1)

    # --- 5. the endless machine breaks the first law ----------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    wheel_stage = Stage(at=[-2.6, -0.4, 0], zoom=1.25, yaw=0.5, pitch=0.2, distance=16)
    spin = Knob(0.0)
    wheel = Drum([0, 0, 0], 1.7, 0.22, cfg.STEEL, axis=(0, 0, 1), spin=spin, sectors=8, stripe=cfg.GOLD)
    axle = Drum([0, 0, 0], 0.18, 0.6, "#3B5568", axis=(0, 0, 1), sectors=2)
    wheel_stage.add_body(axle, wheel)
    drive(wheel_stage, spin, 2.4)
    show(scene, wheel_stage, 0.6)
    claim = VGroup(txt("work forever,", cfg.FONT["section"], cfg.WHITE),
                   txt("nothing pays?", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([3.9, 1.2, 0])
    scene.play(FadeIn(claim, shift=LEFT * 0.1), run_time=0.7)
    x = cross_mark(1.0).move_to([-2.6, -0.4, 0])
    scene.play(Create(x), run_time=0.6)
    breaks = result_label("breaks the first law", cfg.RED, cfg.FONT["section"]).move_to([3.9, -0.9, 0])
    scene.play(FadeIn(breaks, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, wheel_stage)
