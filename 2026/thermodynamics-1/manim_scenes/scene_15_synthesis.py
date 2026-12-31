"""Scene 15 — What the first law cannot tell us, and the synthesis. Two rows:
"balances the account ✓", "chooses a direction ?". Direction, shown twice:
a lit 3D block cools as the other warms. The orange arrow shows heat
flowing toward the colder block. The reverse arrow is struck out in red
("never by itself"). Then the 3D vacuum box shows gas spreading, with
"gathers back on one side?" crossed out. "Direction → entropy (later)".
Two three-row screens recap the system and boundary, heat and work, then
the energy balance and the distinction between state and path. The opening images return as one line each, explained: the warm
pump (q ≈ 0, w > 0, ΔU > 0), the lifting piston (w < 0), the gas into a
vacuum (q = 0, w = 0, ΔU = 0) — one boxed rule, ΔU = q + w. Next time:
enthalpy, for reactions with the atmosphere pushing back. Subscribe card.
"""

from manim_scenes.lesson_flow import *


class Scene15Synthesis(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "What the first law cannot tell us")

    # --- 0. balances, but no direction ---------------------------------------------------------------------------------
    r1 = VGroup(txt("balances the account", cfg.FONT["section"], cfg.WHITE), check_mark(0.34)).arrange(RIGHT, buff=0.5)
    r2 = VGroup(txt("chooses a direction", cfg.FONT["section"], cfg.WHITE),
                txt("?", cfg.FONT["title"], cfg.GOLD)).arrange(RIGHT, buff=0.5)
    rows = VGroup(r1, r2).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to([0, 0.3, 0])
    scene.play(FadeIn(r1, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.6)
    play_in(scene, t, 1, FadeIn(r2, shift=UP * 0.1), run_time=0.7)

    # --- 1. hot → cold only; the gas never re-gathers ----------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.4)
    metal = Stage(at=[0, 0.25, 0], yaw=-0.26, pitch=0.36, distance=24)
    hot = Block([-3.7, 0, 0], (2.35, 1.65, 1.25), cfg.HOT)
    cold = Block([3.7, 0, 0], (2.35, 1.65, 1.25), cfg.ICE)
    metal.add_body(hot, cold)
    tags = VGroup(
        txt("hot", cfg.FONT["body"], cfg.HOT).move_to([-3.7, -1.25, 0]),
        txt("cold", cfg.FONT["body"], cfg.ICE).move_to([3.7, -1.25, 0]),
    )
    fwd = flow_arrow([-2.20, 0.72, 0], [2.20, 0.72, 0], cfg.HEAT)
    rev = flow_arrow([2.20, -0.25, 0], [-2.20, -0.25, 0], cfg.MUTED)
    show(scene, metal, 0.6, FadeIn(tags))
    scene.play(FadeIn(fwd, shift=RIGHT * 0.2), run_time=0.6)
    mean_color = (np.array(hot.rgb) + np.array(cold.rgb)) / 2
    exchange = [metal.tween(lambda body=body: body.rgb, lambda rgb, body=body: setattr(body, "rgb", rgb),
                            interpolate(body.rgb, mean_color, 0.45), mode="vector") for body in (hot, cold)]
    scene.play(*exchange, *metal.turn(yaw=-0.14), run_time=0.8)
    scene.play(FadeIn(rev, shift=LEFT * 0.2), run_time=0.5)
    never = VGroup(cross_mark(0.3).move_to([0, -0.25, 0]),
                   txt("never by itself", cfg.FONT["body"], cfg.RED).move_to([0, -1.2, 0]))
    scene.play(Create(never[0]), FadeIn(never[1]), run_time=0.6)
    scene.wait(1.2)
    hide(scene, metal, 0.5, FadeOut(VGroup(tags, fwd, rev, never)))
    stage = Stage(at=[-1.6, -0.3, 0], zoom=1.2, yaw=0.3, pitch=0.3, distance=18)
    box = VacuumBox(stage, n=100, seed=7)
    box.partition.presence = 0.0
    box.lift.value = 1.0
    show(scene, stage, 0.6)
    scene.wait(2.0)
    regather = txt("gathers back on one side?", cfg.FONT["body"], cfg.WHITE).move_to([-1.6, 2.7, 0])
    x = cross_mark(0.3).next_to(regather, RIGHT, buff=0.35)
    scene.play(FadeIn(regather), run_time=0.5)
    play_in(scene, t, 2, Create(x), run_time=0.5)

    # --- 2. direction needs entropy ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    later = chip("direction → entropy (later)", cfg.GOLD, cfg.FONT["body"]).move_to([4.6, -2.4, 0])
    fit_width(later, 6.0)
    play_in(scene, t, 3, FadeIn(later, shift=UP * 0.1), run_time=0.6)

    # --- 3. the synthesis table --------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.5, FadeOut(regather), FadeOut(x), FadeOut(later))
    head = txt("what we built", cfg.FONT["section"], cfg.GOLD).move_to([0, 3.25, 0])
    scene.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
    rule = Line([0.6, 2.4, 0], [0.6, -2.25, 0], stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.5)
    scene.play(Create(rule), run_time=0.4)
    colors = [cfg.BOUNDARY, cfg.HEAT, cfg.WORK, cfg.U_COLOR, cfg.U_COLOR, cfg.WHITE]
    for indices in ((0, 1, 2), (3, 5, 4)):
        page = VGroup()
        for k, index in enumerate(indices):
            words_, latex = pm.SYNTHESIS[index]
            y = 1.6 - 1.45 * k
            left = txt(words_, cfg.FONT["body"], cfg.WHITE).move_to([-2.9, y, 0])
            fit_width(left, 6.5)
            right = eq(latex, cfg.FONT["section"], colors[index]).move_to([3.9, y, 0])
            fit_width(right, 5.6)
            row = VGroup(left, right)
            scene.play(FadeIn(row, shift=UP * 0.1), run_time=0.75)
            page.add(row)
            scene.wait(2.2)
        if indices[-1] == 2:
            scene.play(FadeOut(page), run_time=0.45)
    beat(scene, t, 4)

    # --- 4. the opening images, explained ------------------------------------------------------------------------------------------
    clear(scene, run_time=0.5)
    stories = [("warm pump", r"q\approx 0,\ w>0\ \Rightarrow\ \Delta U>0", cfg.HOT),
               ("lifting piston", r"w<0", cfg.WORK),
               ("gas into a vacuum", r"q=0,\ w=0\ \Rightarrow\ \Delta U=0", cfg.PEXT)]
    lines = VGroup()
    for name, latex, color in stories:
        row = VGroup(txt(name, cfg.FONT["section"], color), eq(latex, cfg.FONT["section"] * 1.1, cfg.WHITE)).arrange(RIGHT, buff=0.5)
        lines.add(row)
    lines.arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to([0, 1.0, 0])
    fit_width(lines, 12.6)
    for row in lines:
        scene.play(FadeIn(row, shift=UP * 0.1), run_time=0.5)
        scene.wait(1.0)
    one = boxed(paint(eq([r"\Delta U", "=", "q", "+", "w"], cfg.FONT["title"]), {0: cfg.U_COLOR, 2: cfg.HEAT, 4: cfg.WORK}))
    one.move_to([0, -2.0, 0])
    play_in(scene, t, 5, FadeIn(one, scale=1.05), run_time=0.7)

    # --- 5. next time: enthalpy ---------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    nxt = chip("next time", cfg.CYAN, cfg.FONT["small"]).move_to([0, 2.4, 0])
    push = txt("reactions with the atmosphere pushing back", cfg.FONT["body"], cfg.WHITE).move_to([0, 1.2, 0])
    fit_width(push, 12.0)
    room = txt("energy spent making room", cfg.FONT["body"], cfg.PEXT).move_to([0, 0.3, 0])
    name = result_label("→ enthalpy", cfg.GOLD, cfg.FONT["title"]).move_to([0, -1.1, 0])
    scene.play(FadeIn(nxt), FadeIn(push, shift=UP * 0.1), run_time=0.8)
    scene.wait(1.6)
    scene.play(FadeIn(room, shift=UP * 0.1), run_time=0.6)
    scene.wait(2.2)
    play_in(scene, t, 6, FadeIn(name, shift=UP * 0.1), run_time=0.8)

    # --- 6. subscribe --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    card = subscribe_card()
    scene.play(FadeIn(card.thank_you, shift=DOWN * 0.1), FadeIn(card.subscribe, scale=1.08), run_time=0.9)
    scene.play(Create(card.rule), FadeIn(card.tagline, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(card.subscribe, color=cfg.GOLD, scale_factor=1.04)])
