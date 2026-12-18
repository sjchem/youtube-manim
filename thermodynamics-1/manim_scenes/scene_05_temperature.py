"""Scene 05 — Temperature is not internal energy. A projected 3D cup of hot
water and a large tank of water (``CUP_TANK``: 0.25 L and 250 L) stand side
by side, each with a thermometer reading the same temperature (60 °C).
"Which holds more internal energy?" — a three-second countdown. Then two
gold bars: the cup's is a sliver, the tank's towers, labelled ×1000 (U
scales with the amount). Chips: amount · substance · state. For a fixed
amount of ideal gas the picture simplifies: the hero cylinder on a hot plate
warms (orange heat arrows), its thermometer and the gold account tank rise
together; the plate goes, the gas returns to 300 K and the tank returns to
its old level (U depends only on T). Last, the account itself: the tank with
a dashed line at the old balance, and the gap between old and new levels
named ΔU.
"""

from manim_scenes.lesson_flow import *

CT = pm.CUP_TANK
KELVIN = CT.temperature_c + 273.15


class Scene05Temperature(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "05", "Temperature is not internal energy")

    # --- 0. a cup and a tank at the same temperature ---------------------------------------------------------------
    stage = Stage(at=[-1.2, -0.6, 0], zoom=1.0, yaw=0.25, pitch=0.3, distance=18)
    cup = Drum([-3.2, -1.05, 0.6], 0.48, 0.5, "#E8EEF4", axis=(0, 1, 0), sectors=2, stripe="#FFFFFF")
    cup_water = Disc([-3.2, -0.53, 0.6], 0.42, cfg.WATER, opacity=0.95)
    tank = Drum([1.4, -0.2, -0.4], 1.75, 1.35, cfg.STEEL, axis=(0, 1, 0), sectors=2, stripe="#7F95A6")
    tank_water = Disc([1.4, 1.17, -0.4], 1.65, cfg.WATER, opacity=0.95)
    cup_water.bias = tank_water.bias = 0.2
    stage.add_body(cup, cup_water, tank, tank_water)
    show(scene, stage, 1.0)
    therm_a = Thermometer(lambda: KELVIN, at=[-6.4, 0.1, 0], height=2.6)
    therm_b = Thermometer(lambda: KELVIN, at=[4.6, 0.6, 0], height=2.6)
    deg = f"{fx(CT.temperature_c)} °C"
    lab_a = txt(deg, cfg.FONT["body"], cfg.HOT).next_to(therm_a, DOWN, buff=0.2)
    lab_b = txt(deg, cfg.FONT["body"], cfg.HOT).next_to(therm_b, DOWN, buff=0.2)
    names = VGroup(txt("cup", cfg.FONT["body"], cfg.WHITE).move_to([-4.4, -2.2, 0]),
                   txt("tank", cfg.FONT["body"], cfg.WHITE).move_to([0.5, -3.1, 0]))
    scene.play(FadeIn(names), run_time=0.6)
    scene.play(FadeIn(therm_a), FadeIn(therm_b), run_time=0.8)
    play_in(scene, t, 1, FadeIn(lab_a), FadeIn(lab_b), run_time=0.6)

    # --- 1. predict: which holds more U? ---------------------------------------------------------------------------
    beat(scene, t, 1)
    ask = result_label("more internal energy?", cfg.GOLD, cfg.FONT["section"]).move_to([0, 3.0, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.6)
    countdown(scene, [0.0, 1.9, 0], 3)

    # --- 2. the tank: a thousand times the water, a thousand times U ---------------------------------------------------
    beat(scene, t, 2)
    hide(scene, stage, 0.6, FadeOut(ask), FadeOut(therm_a), FadeOut(therm_b), FadeOut(lab_a), FadeOut(lab_b),
         FadeOut(names))
    base_y, top = -2.4, 4.6
    bar_cup = Rectangle(width=1.3, height=max(top / CT.ratio, 0.03), stroke_width=0, fill_color=cfg.U_COLOR,
                        fill_opacity=0.95).move_to([-2.4, base_y, 0], aligned_edge=DOWN)
    bar_tank = Rectangle(width=1.3, height=top, stroke_width=0, fill_color=cfg.U_COLOR,
                         fill_opacity=0.95).move_to([0.6, base_y, 0], aligned_edge=DOWN)
    floor = Line([-4.0, base_y, 0], [2.2, base_y, 0], stroke_color=cfg.MUTED, stroke_width=3)
    labels = VGroup(txt("cup", cfg.FONT["body"], cfg.WHITE).next_to(bar_cup, DOWN, buff=0.25),
                    txt("tank", cfg.FONT["body"], cfg.WHITE).move_to([0.6, base_y - 0.45, 0]))
    u_tag = eq("U", cfg.FONT["section"], cfg.U_COLOR).move_to([-0.9, 2.6, 0])
    scene.play(Create(floor), FadeIn(labels), FadeIn(u_tag), run_time=0.6)
    scene.play(GrowFromEdge(bar_cup, DOWN), run_time=0.6)
    scene.play(GrowFromEdge(bar_tank, DOWN), run_time=1.6)
    times = result_label(f"×{fx(CT.ratio)}", cfg.U_COLOR, cfg.FONT["hero"]).move_to([4.6, 1.0, 0])
    scene.play(FadeIn(times, scale=1.1), run_time=0.7)
    same = chip("same T, very different U", cfg.RESULT, cfg.FONT["body"]).move_to([4.4, -1.0, 0])
    fit_width(same, 6.4)
    play_in(scene, t, 3, FadeIn(same, shift=UP * 0.1), run_time=0.7)

    # --- 3. amount, substance, state ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    trio = VGroup(*[chip(w, cfg.WHITE, cfg.FONT["body"]) for w in ("amount", "substance", "state")])
    trio.arrange(DOWN, buff=0.3).move_to([4.4, -1.4, 0])
    scene.play(FadeOut(same), run_time=0.3)
    play_in(scene, t, 4, LaggedStart(*[FadeIn(c, shift=LEFT * 0.1) for c in trio], lag_ratio=0.35), run_time=1.5)

    # --- 4. ideal gas: U depends only on T ------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    stage2, cyl = cylinder_stage(at=[-3.6, -0.6, 0], zoom=1.15, yaw=0.35, pitch=0.3, litres=2.0)
    arrows = hidden(*heat_vectors(cyl))
    stage2.add_overlay(*arrows)
    therm = Thermometer(lambda: cyl.temp(), at=[0.2, -0.1, 0], height=3.2, kelvin=True)
    account = AccountTank(at=[3.4, -0.4, 0], width=1.6, height=3.4, level=0.42)
    account.add_updater(lambda m: setattr(m.level, "value", 0.42 * cyl.temp() / pm.START.t))
    head = txt("ideal gas: U depends only on T", cfg.FONT["body"], cfg.WHITE).move_to([2.0, 2.9, 0])
    fit_width(head, 8.6)
    show(scene, stage2, 0.7)
    scene.play(FadeIn(therm), FadeIn(account), FadeIn(head, shift=DOWN * 0.1), run_time=0.8)
    old = account.mark(cfg.WHITE)
    scene.play(FadeIn(old), run_time=0.3)
    scene.play(*cyl.fade([cyl.plate, cyl.plate_glow], 1.0), *[stage2.fade(a, 1.0) for a in arrows], run_time=0.8)
    scene.play(cyl.to_temp(380), run_time=3.0)
    scene.play(*cyl.fade([cyl.plate, cyl.plate_glow], 0.0), *[stage2.fade(a, 0.0) for a in arrows], run_time=0.7)
    play_in(scene, t, 5, cyl.to_temp(pm.START.t), run_time=3.0)

    # --- 5. U is an account: we track ΔU -----------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage2, 0.5, FadeOut(therm), FadeOut(head), FadeOut(old))
    account.clear_updaters()
    account.add_updater(lambda m: m.refresh())
    scene.play(account.animate.move_to([-2.0, -0.4, 0]), run_time=0.8)
    title = result_label("an energy account", cfg.U_COLOR, cfg.FONT["section"]).move_to([3.0, 2.2, 0])
    scene.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.6)
    before = account.mark(cfg.WHITE)
    scene.play(FadeIn(before), run_time=0.3)
    scene.play(account.to(0.74), run_time=1.4)
    gap = Brace(Line([0, account.level_y(0.42), 0], [0, account.level_y(0.74), 0]), RIGHT, color=cfg.U_COLOR)
    gap.move_to([account.frame.get_right()[0] + 0.45, (account.level_y(0.42) + account.level_y(0.74)) / 2, 0])
    du = eq(r"\Delta U", cfg.FONT["title"], cfg.U_COLOR).next_to(gap, RIGHT, buff=0.25)
    scene.play(GrowFromCenter(gap), Write(du), run_time=0.9)
    track = txt("track the change", cfg.FONT["body"], cfg.WHITE).move_to([3.0, -1.6, 0])
    scene.play(FadeIn(track, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda left: [Indicate(du, color=cfg.WHITE, scale_factor=1.06)])
