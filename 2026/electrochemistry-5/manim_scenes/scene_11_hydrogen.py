"""Scene 11 — The hydrogen round trip.

A loop of four stations round a circle: "spare electricity" (a sun), "electrolyser: splits water", "stored H₂" (a tank), "fuel cell →
electricity". Gold beads run round the loop.

Predict: "all the energy back?" inside the loop, with a countdown.

A voltage ladder (volts upward): a dashed line at the reversible 1.23 V
(``bm.LOOP.reversible``, from Part 4's ΔG); a gold bar up to 1.83 V
"electrolyser (part 4)" (``bm.LOOP.electrolyser``) and a green bar to 0.70 V
"fuel cell under load · illustrative" (``bm.LOOP.fuel_cell``). Chip "same
electrons both ways".

Energy as area, same charge (same width): the gold 1.83 V block; the green
0.70 V block slides over it; "≈ 38 % back" (``bm.LOOP.back_fraction``); note
"before storage and compression losses".

Close: the tank with an arrow in and out, "hydrogen: an energy carrier, not a
source"; chip "only as clean as the electricity that made it".
"""

from manim_scenes.lesson_flow import *


class Scene11Hydrogen(Scene):
    def construct(self) -> None:
        play_scene(self)


def sun_icon(at, r: float = 0.4) -> VGroup:
    core = Circle(radius=r, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=1)
    rays = VGroup(*[Line(r * 1.25 * np.array([math.cos(a), math.sin(a), 0]), r * 1.7 * np.array([math.cos(a), math.sin(a), 0]),
                         stroke_color=cfg.GOLD, stroke_width=4) for a in np.arange(8) * TAU / 8])
    return VGroup(core, rays).move_to(at)


def tank_icon(at, h: float = 1.2) -> VGroup:
    # Project a steel pressure vessel once. The result can move as an ordinary icon in the loop.
    stage = Stage(yaw=0.22, pitch=0.19, distance=22)
    shell = "#4E91AC"
    axis = (0, 1, 0)
    r = h * 0.235
    stage.add_body(
        Drum([0, -h * 0.04, 0], r, h * 0.30, shell, axis=axis, stripe=shell, rim="#9DC8D8"),
        Ball([0, h * 0.24, 0], r, shell, layers=18),
        Drum([0, -h * 0.34, 0], r * 0.92, h * 0.025, "#435968", axis=axis, stripe="#435968"),
        Drum([0, h * 0.46, 0], r * 0.30, h * 0.050, "#8DA9B3", axis=axis, stripe="#8DA9B3"),
        Block([0, h * 0.52, 0], (h * 0.21, h * 0.06, h * 0.08), "#AD8860", edge="#D3B289"),
    )
    body = stage.world.copy()
    name = txt("H₂", int(h * 30), cfg.WHITE).move_to(stage.screen_point([0, -h * 0.035, r]))
    return VGroup(body, name).move_to(at)



def play_scene(scene: Scene) -> None:
    t, head = start(scene, "11", "The hydrogen round trip")
    L = bm.LOOP

    # --- 0. the loop -------------------------------------------------------------------------------------------------
    c, R = np.array([0, -0.35, 0]), 2.35
    spots = [c + R * np.array([math.cos(a), math.sin(a), 0]) for a in (PI, PI / 2, 0, -PI / 2)]
    ring = Circle(radius=R, stroke_color=cfg.MUTED, stroke_width=3, stroke_opacity=0.6).move_to(c)
    icons = VGroup(sun_icon(spots[0]), chip("electrolyser", cfg.GOLD, cfg.FONT["small"]).move_to(spots[1]),
                   tank_icon(spots[2]), chip("fuel cell", cfg.GREEN, cfg.FONT["small"]).move_to(spots[3]))
    words = VGroup(txt("spare electricity", cfg.FONT["small"], cfg.GOLD).next_to(icons[0], LEFT, buff=0.3),
                   txt("splits water", cfg.FONT["tiny"], cfg.MUTED).next_to(icons[1], UP, buff=0.15),
                   txt("stored", cfg.FONT["small"], cfg.HYDROGEN).next_to(icons[2], RIGHT, buff=0.3),
                   txt("→ electricity", cfg.FONT["tiny"], cfg.GREEN).next_to(icons[3], DOWN, buff=0.15))
    scene.play(FadeOut(head), Create(ring), run_time=0.6)
    phase = ValueTracker(0.0)
    beads = always_redraw(lambda: VGroup(*[bead(c + R * np.array([math.cos(PI - TAU * (k / 8 + phase.get_value())),
                                                                   math.sin(PI - TAU * (k / 8 + phase.get_value())), 0]),
                                                 cfg.ELECTRON, 0.08, glow=1.0) for k in range(8)]))
    for icon, word in zip(icons, words):
        scene.play(FadeIn(icon, scale=0.85), FadeIn(word), run_time=0.6)
        scene.wait(1.3)
    scene.add(beads)
    play_in(scene, t, 1, phase.animate.set_value(0.5), run_time=3.0, rate_func=linear)

    # --- 1. predict: all the energy back? --------------------------------------------------------------------------
    beat(scene, t, 1)
    ask = lines("all the energy", "back?", color=cfg.GOLD, size=cfg.FONT["body"])
    ask.move_to(c)
    scene.play(FadeIn(ask), phase.animate.set_value(0.65), run_time=0.8, rate_func=linear)
    left = time_left(scene, t, 2)
    if left > 3.4:
        scene.play(phase.animate.set_value(0.65 + 0.1 * (left - 3.3)), run_time=left - 3.3, rate_func=linear)
    countdown(scene, [5.6, 2.8, 0], 3)

    # --- 2. the voltage ladder ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    beads.clear_updaters()
    clear(scene, run_time=0.5)
    unit = 2.6
    base = np.array([-2.5, -2.6, 0])
    axis = Arrow(base + LEFT * 0.4, base + LEFT * 0.4 + UP * (L.electrolyser * unit + 0.6), buff=0, color=cfg.MUTED,
                 stroke_width=4)
    v_t = txt("volts", cfg.FONT["tiny"], cfg.MUTED).next_to(axis, UP, buff=0.1)
    scene.play(GrowArrow(axis), FadeIn(v_t), run_time=0.5)
    rev = DashedLine(base + LEFT * 0.4 + UP * L.reversible * unit, base + RIGHT * 6.6 + UP * L.reversible * unit,
                     stroke_color=cfg.WHITE, stroke_width=3)
    rev_t = txt(f"{rd.fixed(L.reversible, 2)} V reversible", cfg.FONT["small"], cfg.WHITE)
    rev_t.next_to(rev.get_end(), UP, buff=0.12).align_to(rev, RIGHT)
    scene.play(Create(rev), FadeIn(rev_t), run_time=0.8)
    scene.wait(2.4)
    ely = Rectangle(width=1.3, height=L.electrolyser * unit, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.85)
    ely.move_to(base + RIGHT * 1.9, aligned_edge=DOWN)
    ely_t = VGroup(txt(f"{rd.fixed(L.electrolyser, 2)} V", cfg.FONT["small"], cfg.GOLD),
                   txt("electrolyser (part 4)", cfg.FONT["tiny"], cfg.GOLD)).arrange(DOWN, buff=0.08)
    ely_t.next_to(ely, UP, buff=0.15)
    scene.play(GrowFromEdge(ely, DOWN), run_time=1.2)
    scene.play(FadeIn(ely_t), run_time=0.4)
    scene.wait(2.2)
    fc = Rectangle(width=1.3, height=L.fuel_cell * unit, stroke_width=0, fill_color=cfg.GREEN, fill_opacity=0.85)
    fc.move_to(base + RIGHT * 4.4, aligned_edge=DOWN)
    fc_t = VGroup(txt(f"{rd.fixed(L.fuel_cell, 2)} V", cfg.FONT["small"], cfg.GREEN),
                  txt("fuel cell under load", cfg.FONT["tiny"], cfg.GREEN),
                  note("illustrative")).arrange(DOWN, buff=0.08).next_to(fc, RIGHT, buff=0.3).align_to(fc, UP)
    scene.play(GrowFromEdge(fc, DOWN), run_time=1.0)
    scene.play(FadeIn(fc_t), run_time=0.4)
    play_in(scene, t, 3, Indicate(fc, color=cfg.GREEN, scale_factor=1.03), run_time=0.8)

    # --- 3. same electrons both ways: energy follows voltage ----------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    same = chip("same electrons both ways", cfg.ELECTRON, cfg.FONT["small"]).move_to([0, 3.2, 0])
    scene.play(FadeIn(same, shift=DOWN * 0.1), run_time=0.5)
    w = 4.2
    big = energy_block(L.electrolyser, 1.0, unit=1.0, color=cfg.GOLD)
    big.rect.stretch_to_fit_width(w).stretch_to_fit_height(L.electrolyser * unit)
    big.move_to([-1.8, -2.6, 0], aligned_edge=DOWN)
    small = energy_block(L.fuel_cell, 1.0, unit=1.0, color=cfg.GREEN)
    small.rect.stretch_to_fit_width(w).stretch_to_fit_height(L.fuel_cell * unit)
    small.rect.set_fill(opacity=0.85)
    small.move_to([-1.8, -2.6, 0], aligned_edge=DOWN).shift(RIGHT * 7.0)
    in_t = txt("energy in", cfg.FONT["small"], cfg.WHITE).move_to(big.get_top() + DOWN * 0.45)
    scene.play(GrowFromEdge(big, DOWN), FadeIn(in_t), run_time=0.8)
    scene.play(FadeIn(small), run_time=0.3)
    scene.play(small.animate.shift(LEFT * 7.0), run_time=1.2, rate_func=smooth)
    back = boxed(txt(f"≈ {round(100 * L.back_fraction)} % back", cfg.FONT["section"], cfg.RESULT)).move_to([3.9, -0.4, 0])
    scene.play(FadeIn(back, scale=1.1), run_time=0.6)
    loss = note("before storage and compression losses").move_to([3.9, -1.7, 0])
    play_in(scene, t, 4, FadeIn(loss), run_time=0.5)

    # --- 4. an energy carrier, not a source --------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    tank = tank_icon([0, 0.2, 0], 2.4)
    arrow_in = Arrow([-4.0, 0.2, 0], [-0.9, 0.2, 0], buff=0, color=cfg.GOLD, stroke_width=7)
    arrow_out = Arrow([0.9, 0.2, 0], [4.0, 0.2, 0], buff=0, color=cfg.GREEN, stroke_width=7)
    in_w = txt("electricity in", cfg.FONT["small"], cfg.GOLD).next_to(arrow_in, UP, buff=0.15)
    out_w = txt("electricity out", cfg.FONT["small"], cfg.GREEN).next_to(arrow_out, UP, buff=0.15)
    scene.play(FadeIn(tank, scale=0.9), run_time=0.5)
    scene.play(GrowArrow(arrow_in), FadeIn(in_w), run_time=0.6)
    scene.play(GrowArrow(arrow_out), FadeIn(out_w), run_time=0.6)
    carrier = txt("hydrogen: an energy carrier, not a source", cfg.FONT["body"], cfg.HYDROGEN).move_to([0, 2.6, 0])
    scene.play(FadeIn(carrier, shift=DOWN * 0.1), run_time=0.6)
    clean = chip("only as clean as the electricity that made it", cfg.GREEN, cfg.FONT["small"]).move_to([0, -2.4, 0])
    scene.play(FadeIn(clean, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda s: [Indicate(tank, color=cfg.HYDROGEN, scale_factor=1.04)])
