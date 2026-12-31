"""Scene 12 — Where does the work come from? A close shot of the isothermal
expansion: the piston rises 1 L → 3 L, a blue arrow carries work out, the
thermometer stays at 300 K and the gold U tank stays level — "yet it did
work". "Where from?" with a countdown; the camera pulls back to reveal the
glowing reservoir plate and orange arrows entering: heat. One short block on
its own screen: ΔU = 0, so q + w = 0, so q = −w. The two routes as paired
bars (from ``ISOTHERMAL``): reversible — work out ≈ 330 J and heat in
≈ 330 J; sudden — 200 J and 200 J; the same ΔU = 0 under both; "path
dependence". Then the reservoir goes and a bronze jacket wraps the cylinder:
the loaded piston rises against 1 bar (``INSULATED``: 1 L → 2.2 L) with no
heat in; the temperature follows the model's energy balance down to 220 K,
the molecules turn ice blue and the U tank drops. Closing line: expansion
does not automatically mean cooling — it depends on which transfers are
allowed.
"""

from manim_scenes.lesson_flow import *

ISO, INS = pm.ISOTHERMAL, pm.INSULATED


class Scene12WhereFrom(Scene):
    def construct(self) -> None:
        play_scene(self)


def pair(x: float, work: float, heat: float, name: str, top: float = 380.0, height: float = 3.4) -> VGroup:
    base = -2.2
    bars = VGroup()
    for k, (value, color) in enumerate(((work, cfg.WORK), (heat, cfg.HEAT))):
        h = height * value / top
        bar = Rectangle(width=1.1, height=h, stroke_width=0, fill_color=color, fill_opacity=0.9)
        bar.move_to([x - 0.9 + 1.8 * k, base, 0], aligned_edge=DOWN)
        bars.add(bar)
    def say(value: float) -> str:
        return rd.joules(value, False, 1 if abs(value - round(value)) < 1e-6 else 10)

    labels = VGroup(txt(say(work), cfg.FONT["small"], cfg.WORK).next_to(bars[0], UP, buff=0.15),
                    txt(say(heat), cfg.FONT["small"], cfg.HEAT).next_to(bars[1], UP, buff=0.15))
    title = txt(name, cfg.FONT["body"], cfg.WHITE).move_to([x, base - 0.45, 0])
    group = VGroup(bars, labels, title)
    group.bars, group.labels, group.title = bars, labels, title
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12", "Where does the work come from?")

    # --- 0. constant T, constant U, yet work ----------------------------------------------------------------------
    stage, cyl = cylinder_stage(at=[-3.6, -0.75, 0], zoom=1.2, yaw=0.35, pitch=0.2, litres=ISO.start.v,
                                glass_top=height_of(ISO.v2) + PISTON_T + 0.1)
    out = hidden(work_vector(cyl, down=False, length=0.9))
    stage.add_overlay(out)
    therm = Thermometer(lambda: cyl.temp(), at=[0.4, -0.3, 0], height=3.0, kelvin=True)
    tank = AccountTank(at=[2.6, -0.5, 0], width=1.3, height=3.0, level=0.5)
    show(scene, stage, 0.6)
    scene.play(FadeIn(therm), FadeIn(tank), stage.fade(out, 1.0), run_time=0.7)
    line = tank.mark()
    scene.add(line)
    scene.play(cyl.to_litres(ISO.v2), run_time=4.4)
    yet = result_label("yet it did work", cfg.WORK, cfg.FONT["section"]).move_to([5.4, 2.4, 0])
    fit_width(yet, 4.4)
    play_in(scene, t, 1, FadeIn(yet, shift=DOWN * 0.1), run_time=0.6)

    # --- 1. where from? ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ask = result_label("where from?", cfg.GOLD, cfg.FONT["section"]).move_to([5.4, 1.2, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.5)
    countdown(scene, [5.4, -0.6, 0], 3)

    # --- 2. the reservoir: q + w = 0 ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    arrows = hidden(*heat_vectors(cyl))
    stage.add_overlay(*arrows)
    scene.play(FadeOut(ask), FadeOut(yet), stage.zoom_to(1.0), stage.glide([-3.6, -0.9, 0]),
               *cyl.fade([cyl.plate, cyl.plate_glow], 1.0), run_time=1.4)
    scene.play(*[stage.fade(a, 1.0) for a in arrows], run_time=0.6)
    res = chip("reservoir: heat in", cfg.HEAT, cfg.FONT["body"]).move_to([-3.6, 3.0, 0])
    scene.play(FadeIn(res), run_time=0.5)
    block = VGroup(eq(r"\Delta U=0", cfg.FONT["title"], cfg.U_COLOR), paint(eq(["q", "+", "w", "=0"], cfg.FONT["title"]),
                                                                            {0: cfg.HEAT, 2: cfg.WORK}),
                   paint(eq(["q", "=", "-w"], cfg.FONT["title"]), {0: cfg.HEAT, 2: cfg.WORK}))
    block.arrange(DOWN, buff=0.35).move_to([5.3, 0.3, 0])
    scene.play(FadeOut(therm), FadeOut(tank), FadeOut(line), run_time=0.4)
    for row in block:
        scene.play(FadeIn(row, shift=UP * 0.1), run_time=0.5)
        scene.wait(0.6)
    play_in(scene, t, 3, Create(glow_frame(block[2], cfg.RESULT, buff=0.15)), run_time=0.5)

    # --- 3. two routes as bars ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.5)
    clear(scene, run_time=0.4)
    rev = pair(-3.6, ISO.reversible_work_out, ISO.q(), "reversible")
    sud = pair(3.6, ISO.work_out(1), ISO.q(1), "sudden")
    key = VGroup(VGroup(Square(0.3, stroke_width=0, fill_color=cfg.WORK, fill_opacity=1), txt("work out", cfg.FONT["small"],
                                                                                              cfg.WORK)).arrange(RIGHT, buff=0.2),
                 VGroup(Square(0.3, stroke_width=0, fill_color=cfg.HEAT, fill_opacity=1), txt("heat in", cfg.FONT["small"],
                                                                                              cfg.HEAT)).arrange(RIGHT, buff=0.2))
    key.arrange(RIGHT, buff=0.8).move_to([0, 3.0, 0])
    base = Line([-5.6, -2.2, 0], [5.6, -2.2, 0], stroke_color=cfg.MUTED, stroke_width=3)
    scene.play(Create(base), FadeIn(key), FadeIn(rev.title), FadeIn(sud.title), run_time=0.6)
    scene.play(GrowFromEdge(rev.bars[0], DOWN), FadeIn(rev.labels[0]), run_time=0.9)
    scene.wait(1.6)
    scene.play(GrowFromEdge(rev.bars[1], DOWN), FadeIn(rev.labels[1]), run_time=0.9)
    scene.wait(1.8)
    play_in(scene, t, 4, GrowFromEdge(sud.bars[0], DOWN), GrowFromEdge(sud.bars[1], DOWN), FadeIn(sud.labels),
            run_time=1.2)

    # --- 4. same ΔU = 0, different q and w ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    zero = VGroup(eq(r"\Delta U=0", cfg.FONT["section"], cfg.U_COLOR).move_to([-3.6, 2.05, 0]),
                  eq(r"\Delta U=0", cfg.FONT["section"], cfg.U_COLOR).move_to([3.6, 2.05, 0]))
    scene.play(FadeIn(zero), run_time=0.6)
    path = chip("path dependence", cfg.RESULT, cfg.FONT["small"]).move_to([0, -0.9, 0])
    scene.wait(1.9)
    play_in(scene, t, 5, FadeIn(path, scale=1.05), run_time=0.6)

    # --- 5. take the reservoir away: insulate ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    stage2, ins = cylinder_stage(at=[-3.6, -1.1, 0], zoom=1.15, yaw=0.35, pitch=0.26, litres=INS.start.v, loads=1,
                                 jacket=True, glass_top=height_of(INS.v2) + PISTON_T + 0.15)
    ins.couple(INS.temperature_at)
    push = hidden(work_vector(ins, down=False, length=0.8))
    push.start = lambda: ins.piston_top() + np.array([0.95, 0.1, 0.0])
    push.end = lambda: ins.piston_top() + np.array([0.95, 1.0, 0.0])
    stage2.add_overlay(push)
    therm2 = Thermometer(lambda: ins.temp(), at=[0.4, -0.3, 0], height=3.0, kelvin=True)
    tank2 = AccountTank(at=[2.6, -0.5, 0], width=1.3, height=3.0, level=0.6)
    tank2.add_updater(lambda m: setattr(m.level, "value", 0.6 * ins.temp() / INS.start.t))
    show(scene, stage2, 0.6, FadeIn(therm2), FadeIn(tank2))
    no_q = eq_chip(r"q=0", cfg.HEAT, cfg.FONT["body"]).move_to([5.6, 2.4, 0])
    scene.play(FadeIn(no_q), run_time=0.5)
    play_in(scene, t, 6, stage2.fade(push, 1.0), run_time=0.5)

    # --- 6. U falls, T falls --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(ins.to_litres(INS.v2), run_time=4.0)
    falls = result_label("U falls, T falls", cfg.ICE, cfg.FONT["section"]).move_to([5.4, 1.1, 0])
    fit_width(falls, 4.4)
    scene.play(FadeIn(falls, shift=DOWN * 0.1), run_time=0.6)
    scene.wait(1.4)
    depends = VGroup(*[txt(line, cfg.FONT["small"], cfg.WHITE) for line in
                       ("expansion ≠ cooling:", "it depends on", "the transfers")]).arrange(DOWN, buff=0.14)
    fit_width(depends, 3.7)
    depends.move_to([5.35, -1.0, 0])
    scene.play(FadeIn(depends, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, stage2)
