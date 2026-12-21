"""Scene 01 — The electricity hidden inside matter. Three 3D-rendered devices light up
one at a time: a phone (its screen glows), an electric car (headlights)
and a flashlight (a lens and beam), each with a small battery badge. They retire,
and a projected 3D cylindrical battery turns slowly while three chips —
"turbine", "fuel", "generator" — are struck out in red, then "just chemistry"
in gold. The hero shot: a 3D beaker of blue copper-sulfate solution with a zinc
strip (``reaction_beaker_stage``); the time-lapse runs: a copper coat creeps
over the zinc, the blue fades, warm wisps rise and a thermometer climbs
25 → 41 °C (``pm.BEAKER``, illustrative). A dark bulb beside it: "no current".
The beaker glides left; on the right the same reaction runs in a 3D Daniell
cell (``cell_stage``): the switch closes, gold electrons stream through the
wire and the bulb lights. The central question appears in gold: "How can a
chemical reaction power a circuit?". Title card: Electrochemistry — How
Chemistry Creates Electricity, Visual Chemistry · Electrochemistry · Part 1,
Data Alchemist.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.opening_devices import CircuitBulb, device_plate


class Scene01Hook(Scene):
    def construct(self) -> None:
        play_scene(self)


def battery_stage(at, zoom: float = 1.0) -> Stage:
    stage = Stage(at=at, zoom=zoom, yaw=0.3, pitch=0.3, spin=0.35, distance=16)
    can = Drum([0, -0.1, 0], 0.62, 1.25, "#1F6F78", axis=(0.0, 1.0, 0.0), sectors=2, stripe="#2A8C97")
    cap = Drum([0, 1.28, 0], 0.22, 0.1, cfg.SILVER, axis=(0.0, 1.0, 0.0), sectors=2)
    base = Drum([0, -1.38, 0], 0.6, 0.04, cfg.SILVER, axis=(0.0, 1.0, 0.0), sectors=2)
    stage.add_body(can, base, cap)
    plus = Tag(charge_mark("+", 48), [0, 1.7, 0])
    stage.add_overlay(plus)
    return stage


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")

    # --- 0. three devices light up ---------------------------------------------------------------------------------------
    devices = (
        ("phone", "phone", -4.65, [-4.65, 0.58, 0], 3.12),
        ("car", "electric car", 0.0, [0.0, 0.61, 0], 2.93),
        ("flashlight", "flashlight", 4.35, [4.72, 0.60, 0], 2.14),
    )
    props = Group()
    names = VGroup()
    badges = VGroup()
    for model, label, x, at, height in devices:
        prop = device_plate(model, at, height)
        lit = device_plate(model, at, height, powered=True)
        name = txt(label, cfg.FONT["small"], cfg.MUTED).move_to([x, -1.55, 0])
        badge = battery_badge([x, -2.4, 0])
        props.add(prop)
        names.add(name)
        badges.add(badge)
        scene.play(FadeIn(prop, shift=UP * 0.15), FadeIn(name), run_time=0.55)
        scene.play(Transform(prop, lit), FadeIn(badge, scale=1.2), run_time=0.6)
    play_in(scene, t, 1, *[Indicate(b, color=cfg.GREEN, scale_factor=1.1) for b in badges], run_time=0.8)

    # --- 1. no turbine, no fuel, no generator: just chemistry ----------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(*[FadeOut(m) for m in (*props, names, badges)], run_time=0.5)
    cell3d = battery_stage([-3.6, 0.0, 0], 1.25)
    show(scene, cell3d, 0.7)
    chips = VGroup(*[chip(word, cfg.WHITE, cfg.FONT["body"]) for word in ("turbine", "flame", "generator")])
    chips.arrange(DOWN, buff=0.4).move_to([2.6, 1.0, 0])
    strikes = VGroup()
    for c in chips:
        scene.play(FadeIn(c, shift=LEFT * 0.15), run_time=0.4)
        strikes.add(strike(c, cfg.RED))
        scene.play(Create(strikes[-1]), run_time=0.3)
    just = result_label("just chemistry", cfg.GOLD, cfg.FONT["section"]).move_to([2.6, -2.1, 0])
    play_in(scene, t, 2, FadeIn(just, shift=UP * 0.1), run_time=0.7)

    # --- 2. zinc in copper sulfate: the time-lapse -----------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, cell3d, 0.5, FadeOut(chips), FadeOut(strikes), FadeOut(just))
    stage, bk = reaction_beaker_stage(at=[-1.6, -0.2, 0], zoom=1.18, yaw=0.28, pitch=0.26)
    show(scene, stage, 0.8)
    zn_t = Tag(txt("zinc", cfg.FONT["small"], cfg.ZINC), [0.0, 1.65, 0], UP * 0.35)
    cu_t = Tag(lines("copper sulfate", "solution", color=cfg.COPPER_ION, size=cfg.FONT["small"]), [1.3, -1.0, 0],
               RIGHT * 1.9)
    stage.add_overlay(zn_t, cu_t)
    hidden(zn_t, cu_t)
    scene.play(stage.fade(zn_t, 1.0), stage.fade(cu_t, 1.0), run_time=0.6)
    lapse = note("time-lapse · illustrative").move_to([5.3, -3.3, 0])
    scene.play(FadeIn(lapse), run_time=0.4)
    play_in(scene, t, 3, bk.clock.to(stage, 0.75, rate_func=linear), *stage.turn(yaw=0.5),
            stage.fade(zn_t, 0.0, rate_func=squish_rate_func(smooth, 0, 0.12)), run_time=5.0)

    # --- 3. nothing lights up; it just gets warm -----------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(stage.fade(cu_t, 0.0), run_time=0.3)
    therm = Thermometer(bk.temp, at=[3.0, 0.4, 0], height=3.0, low=15, high=50)
    dark = device_plate("bulb", [5.65, 1.36, 0], 2.04)
    none = txt("no current", cfg.FONT["small"], cfg.RED).move_to([5.65, -0.02, 0])
    scene.play(FadeIn(therm), FadeIn(dark), FadeIn(none), run_time=0.6)
    play_in(scene, t, 4, bk.clock.to(stage, 1.0, rate_func=smooth), *stage.turn(yaw=0.62), run_time=3.0)

    # --- 4. the same reaction through a wire: the bulb glows --------------------------------------------------------------------
    beat(scene, t, 4)
    therm.clear_updaters()
    scene.play(FadeOut(therm), FadeOut(dark), FadeOut(none), FadeOut(lapse),
               stage.glide([-4.6, -0.6, 0]), stage.zoom_to(0.78), run_time=0.9)
    cell, ns = cell_stage(at=[2.7, -0.55, 0], zoom=0.8, yaw=0.16, pitch=0.24)
    ns.switch.value = 0.0
    ns.bulb_show.value = 0.0
    cell.add_body(CircuitBulb(ns.centre, ns.current))
    show(scene, cell, 0.9)
    scene.wait(0.8)
    scene.play(ns.switch.to(cell, 1.0, rate_func=rush_into), run_time=0.5)
    ns.rate, ns.running = 0.04, True
    play_in(scene, t, 5, ns.current.to(cell, 1.0), *cell.turn(yaw=0.24), run_time=1.2)

    # --- 5. the question -------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    same = chip("same reaction", cfg.WHITE, cfg.FONT["body"]).move_to([0, -3.4, 0])
    scene.play(stage.glide([-4.4, -0.75, 0]), stage.zoom_to(0.74),
               cell.glide([2.9, -0.74, 0]), cell.zoom_to(0.74), FadeIn(same), run_time=0.8)
    scene.wait(0.8)
    q = VGroup(result_label("How can a chemical reaction", cfg.GOLD, cfg.FONT["section"]),
               result_label("power a circuit?", cfg.GOLD, cfg.FONT["section"])).arrange(DOWN, buff=0.22)
    q.move_to([0.0, 3.03, 0])
    play_in(scene, t, 6, FadeIn(q, shift=DOWN * 0.1), run_time=0.9)

    # --- 6. title card ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    hide(scene, stage, 0.5)
    hide(scene, cell, 0.5, FadeOut(q), FadeOut(same))
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 0.6, 0])
    series = txt(f"{cfg.SERIES_LABEL} · {cfg.PROJECT_PART}", cfg.FONT["body"], cfg.WHITE).move_to([0, -1.5, 0])
    brand = txt(cfg.CHANNEL, cfg.FONT["small"], cfg.MUTED).move_to([0, -2.35, 0])
    spark = VGroup(*[electron_badge(0.09).move_to([x, -0.95, 0]) for x in np.linspace(-3.2, 3.2, 9)])
    scene.play(FadeIn(card, scale=1.04), run_time=1.0)
    scene.play(FadeIn(series, shift=UP * 0.1), FadeIn(brand), LaggedStart(*[FadeIn(s) for s in spark], lag_ratio=0.12),
               run_time=0.9)
    finish(scene, t, fill=lambda left: [card.animate(rate_func=there_and_back).scale(1.02),
                                        spark.animate(rate_func=linear).shift(RIGHT * 0.6)])
