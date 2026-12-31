"""Scene 01 — The one-millimetre problem. A projected 3D shell-and-tube
exchanger turns slowly: steel tubes cut away to show the bundle, coral hot-oil
tracers zig-zagging around the baffles and blue cold-water tracers in the tubes.
Chips name "hot oil" and "cold water". An amber deposit then thickens on every
tube ("deposit: 1 mm", labelled illustrative). "How much performance can 1 mm
take away?" with "10 %?" and "30 %?" chips and a 3-second countdown. The
exchanger glides left; two bars for the overall coefficient U shrink from 484 to
142 W/(m²·K) and a gold "−71 %" box appears. Three questions follow one at a
time. The screen clears to "the transport of energy", then the title card with
the series line (Transport Phenomena · Part 02, Data Alchemist × eduX).
"""

from manim_scenes.lesson_flow import *

M, C, F = hm.MYSTERY, hm.CLEAN, hm.FOULED
BAR_X = 0.9
BAR_MAX = 5.0


class Scene01Hook(Scene):
    def construct(self) -> None:
        play_scene(self)


def u_bars() -> VGroup:
    """Overall coefficient U, clean and fouled, as horizontal bars (length ∝ U)."""
    head = txt("overall heat transfer coefficient U", cfg.FONT["small"], cfg.WHITE)
    fit_width(head, 6.6)
    head.move_to([BAR_X + 3.1, 2.55, 0])
    rows = VGroup()
    for k, (name, wall, color) in enumerate((("clean", C, cfg.STEEL), ("fouled", F, cfg.FOUL))):
        y = 1.15 - 1.55 * k
        bar = hbar(BAR_MAX * wall.u / C.u, color, 0.62).move_to([BAR_X, y, 0], aligned_edge=LEFT)
        name_mob = txt(name, cfg.FONT["small"], color).next_to(bar, UP, buff=0.14).align_to(bar, LEFT)
        value = eq(rf"{round(wall.u)}", cfg.FONT["label"], cfg.WHITE).next_to(bar, RIGHT, buff=0.22)
        rows.add(VGroup(bar, name_mob, value))
    unit = eq(r"\mathrm{W/(m^2\,K)}", cfg.FONT["small"], cfg.MUTED).move_to([BAR_X + 3.1, -1.55, 0])
    group = VGroup(head, rows, unit)
    group.head, group.rows, group.unit = head, rows, unit
    return group


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    dep = Knob(0.0)
    stage = exchanger_stage(at=[0, -0.1, 0], zoom=1.12, yaw=0.62, pitch=0.36, deposit=dep)
    show(scene, stage, 1.4)
    scene.play(*stage.turn(yaw=0.48, pitch=0.42), stage.zoom_to(1.2), run_time=3.2)
    hot = chip("hot oil", cfg.HOT, cfg.FONT["small"]).move_to([-4.6, 2.9, 0])
    cold = chip("cold water", cfg.COLD, cfg.FONT["small"]).move_to([4.4, -3.05, 0])
    scene.play(FadeIn(hot, shift=DOWN * 0.1), run_time=0.7)
    scene.play(FadeIn(cold, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 1, *stage.turn(yaw=0.38), run_time=4.0)

    # --- 1. a deposit builds up: 1 mm -----------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(hot), FadeOut(cold), run_time=0.5)
    scene.play(dep.to(stage, 0.32), *stage.turn(yaw=0.55, pitch=0.46), run_time=5.0, rate_func=smooth)
    mm = chip("deposit: 1 mm", cfg.FOUL, cfg.FONT["label"]).move_to([-4.2, 2.9, 0])
    note = txt("illustrative example", cfg.FONT["tiny"], cfg.MUTED).move_to([4.6, -3.25, 0])
    scene.play(FadeIn(mm, scale=1.08), FadeIn(note), run_time=0.8)
    play_in(scene, t, 2, *stage.turn(yaw=0.50), run_time=2.0)

    # --- 2. predict: how much performance does it take? ---------------------------------------------------
    beat(scene, t, 2)
    ask = txt("How much performance can 1 mm take away?", cfg.FONT["body"], cfg.ANCHOR)
    fit_width(ask, 9.0)
    guesses = VGroup(chip("10 %?", cfg.MUTED, cfg.FONT["label"]), chip("30 %?", cfg.MUTED, cfg.FONT["label"]))
    guesses.arrange(RIGHT, buff=0.3)
    VGroup(ask, guesses).arrange(RIGHT, buff=0.4).move_to([0, -3.05, 0])
    scene.play(FadeOut(note), FadeIn(ask, shift=UP * 0.1), stage.glide([0, 0.55, 0]), stage.zoom_to(1.05), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(g, scale=1.1) for g in guesses], lag_ratio=0.5), run_time=1.2)
    cue(scene, t, beat_time(scene, 3) - 3.08)
    countdown(scene, [6.6, 0.9, 0], 3)

    # --- 3. seventy-one percent ---------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(ask, guesses)), FadeOut(mm), stage.glide([-4.3, 0.0, 0]), stage.zoom_to(0.7),
               run_time=1.2)
    bars = u_bars()
    scene.play(FadeIn(bars.head), run_time=0.6)
    clean, fouled = bars.rows
    scene.play(GrowFromEdge(clean[0], LEFT), FadeIn(clean[1]), FadeIn(clean[2]), run_time=1.1)
    scene.wait(0.6)
    scene.play(GrowFromEdge(fouled[0], LEFT), FadeIn(fouled[1]), run_time=1.4, rate_func=rush_from)
    scene.play(FadeIn(fouled[2]), FadeIn(bars.unit), run_time=0.6)
    loss = boxed(eq(rf"-{M.loss_percent}\,\%", cfg.FONT["hero"], cfg.RESULT)).move_to([BAR_X + 3.2, -2.75, 0])
    scene.play(FadeIn(loss, scale=1.15), run_time=0.8)
    play_in(scene, t, 4, Indicate(fouled[0], color=cfg.FOUL, scale_factor=1.04), run_time=1.0)

    # --- 4. three questions --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(bars, loss)), stage.glide([0, 0.35, 0]), stage.zoom_to(0.98), run_time=1.2)
    question = None
    for q, c in (("How can something so thin do so much?", cfg.FOUL),
                 ("Why does heat cross some materials easily?", cfg.HEAT),
                 ("Why does faster flow carry heat away better?", cfg.VEL)):
        line = txt(q, cfg.FONT["body"], c).move_to([0, -3.1, 0])
        fit_width(line, 12.5)
        if question is None:
            scene.play(FadeIn(line, shift=UP * 0.1), run_time=0.7)
        else:
            scene.play(fade_through(question, line), run_time=0.8)
            scene.remove(question)
        question = line
        scene.wait(2.9)
    play_in(scene, t, 5, *stage.turn(yaw=0.5), run_time=1.5)

    # --- 5. the transport of energy; title --------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.7, FadeOut(question))
    answer = result_label("the transport of energy", cfg.HEAT, cfg.FONT["title"]).move_to([0, 0.4, 0])
    scene.play(FadeIn(answer, scale=1.05), run_time=1.0)
    scene.wait(2.8)
    scene.play(FadeOut(answer), run_time=0.6)
    card = title_card(cfg.PROJECT_TITLE.upper(), cfg.VIDEO_SUBTITLE, cfg.HEAT).move_to([0, 0.75, 0])
    series = txt(f"{cfg.SERIES_LABEL} · {cfg.EPISODE_LABEL}", cfg.FONT["label"], cfg.MUTED)
    partners = txt(f"{cfg.CHANNEL}  ×  {cfg.PARTNER}", cfg.FONT["body"], cfg.WHITE)
    VGroup(series, partners).arrange(DOWN, buff=0.25).next_to(card, DOWN, buff=0.6)
    scene.play(FadeIn(card, scale=1.04), run_time=1.3)
    scene.play(FadeIn(series, shift=UP * 0.1), FadeIn(partners, shift=UP * 0.1), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(card.title[0], color=cfg.HEAT, scale_factor=1.03)])
