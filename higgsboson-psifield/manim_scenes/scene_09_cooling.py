"""Scene 09 — The moment the field switched on. Galaxies and stars rush together
into one blazing point. Out of the flash comes the hot early universe: coloured
particles streaking through a 3D box, all at light speed, while the energy
landscape is a plain bowl with the ball at zero and the switch is off. The
universe cools: the middle of the bowl rises, the ball slides out and the switch
lights up. The particles slow, and an atom forms. The scene ends on the calm
ocean and one question: how do you prove it is there?
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene09Cooling(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09")
    clock = Knob(0.0)

    # --- 0. Run time backwards ----------------------------------------------------------------------------------------
    past = Stage((0.0, 0.0, 0.0), zoom=1.0, yaw=-0.3, pitch=0.2, sway=0.04, distance=18)
    drive(past, clock, 1.0)
    pull = Knob(0.0)
    sky(past, count=320, span=(20, 11, 14), depth=0.0, pull=pull)
    rng = np.random.default_rng(cfg.SEED + 9)
    homes = rng.uniform(-1, 1, (15, 3)) * [7.0, 3.6, 4.0]
    for k, home in enumerate(homes):
        n = 110
        r, arm = rng.random(n) ** 0.6 * rng.uniform(0.5, 1.05), rng.integers(0, 2, n) * PI
        a = arm + 3.4 * r + rng.normal(0, 0.25, n)
        disk = np.column_stack([r * np.cos(a), 0.04 * rng.normal(size=n), r * np.sin(a)])
        tilt = mu.rotation_x(rng.uniform(-1.2, 1.2)) @ mu.rotation_z(rng.uniform(-0.8, 0.8))
        swirl = GlowDots(lambda home=home, disk=disk, tilt=tilt: home * (1 - pull.value) + (1 - 0.75 * pull.value)
                         * disk @ mu.rotation_y(0.35 * clock.value).T @ tilt.T,
                         ("#DCD6FF", "#CFE3FF", "#FFE4BF")[k % 3], radius=0.021, reach=3.0)
        swirl.keep_in_frame = False
        past.add_body(swirl)
    fire = Ball((0, 0, 0), 0.5, "#FFE1A8", layers=20)
    blaze = Halo(fire, cfg.ORANGE, reach=9.0, layers=22, peak=0.55)
    fire.keep_in_frame = blaze.keep_in_frame = False
    hidden(fire, blaze)
    past.add_body(blaze, fire)
    show(scene, past, 1.0)
    scene.play(*past.turn(yaw=-0.1), run_time=1.8, rate_func=smooth)
    flash = decorative(Rectangle(width=20, height=12, stroke_width=0, fill_color="#FFB766", fill_opacity=0))
    flash.set_z_index(50)
    left = time_left(scene, t, 1) - 0.75
    scene.play(pull.to(past, 0.985, rate_func=rate_functions.ease_in_cubic), past.turn(yaw=0.5)[0],
               past.fade(blaze, 1.0, rate_func=lambda a: smooth(max((a - 0.6) / 0.4, 0))),
               past.fade(fire, 1.0, rate_func=lambda a: smooth(max((a - 0.7) / 0.3, 0))), run_time=left)
    scene.add(flash)
    scene.play(flash.animate.set_fill(opacity=0.68), past.zoom_to(2.4), run_time=0.6)

    # --- 1. The hot universe, and its bowl ------------------------------------------------------------------------------
    beat(scene, t, 1)
    retire_stage(scene, past)
    early = Stage((0.0, 0.0, 0.0), zoom=1.0, yaw=0.0, pitch=0.1, sway=0.05, distance=15)
    soup = Soup(early, each=24, box=(13.0, 7.2, 8.0))
    scene.add(early)
    scene.play(flash.animate.set_fill(opacity=0.0), run_time=1.0)
    scene.remove(flash)
    age = eq_chip(rf"10^{{{round(np.log10(pm.crossover_time_s()))}}}\ \text{{s}}", cfg.WHITE)
    heat = eq_chip(rf"\approx {rd.sci_tex(pm.crossover_kelvin(), 1)}\ {{}}^\circ\text{{C}}", cfg.ORANGE)
    age.move_to(UP * 3.2 + LEFT * 5.2)
    heat.move_to(UP * 3.2 + RIGHT * 4.7)
    scene.play(FadeIn(age, shift=DOWN * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) + 13 / PACE)
    scene.play(FadeIn(heat, shift=DOWN * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) + 24 / PACE)
    warmth, blur = Knob(1.55), Knob(1.0)
    land = Stage((0.0, -1.95, 0.0), zoom=1.2, yaw=-0.3, pitch=0.38, sway=0.03, distance=18)
    drive(land, clock, 1.0)
    hat = Hat(land, lambda r: cooling_height(r, warmth.value), r_max=1.5)
    # Heat keeps the ball jittering about the lowest point.
    where = lambda: pm.vacuum_value(warmth.value) + 0.10 * blur.value * np.sin(5.1 * clock.value) * np.sin(1.7 * clock.value)  # noqa: E731
    hat.ball.pos = on_hat(hat.mesh, where, hat.around, lift=0.21)
    show(scene, land, 1.0, early.fade(early, 0.12))
    play_in(scene, t, 2, *land.turn(yaw=0.0), run_time=5.0, rate_func=smooth)

    # --- 2. Nothing has mass -------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    on = Knob(0.0)
    scene.play(land.fade(land, 0.0), early.fade(early, 1.0), FadeOut(heat), FadeOut(age), run_time=0.7)
    scene.play(*early.turn(yaw=0.35), early.zoom_to(1.08), run_time=3.6, rate_func=smooth)
    same = chip("everything at the speed of light", cfg.WHITE).move_to(DOWN * 3.3)
    scene.play(FadeIn(same, shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 2) + 14 / PACE)
    switch = toggle(on, width=2.5).move_to(UP * 2.75)
    scene.play(FadeIn(switch, scale=0.9), run_time=0.6)
    play_in(scene, t, 3, *early.turn(yaw=0.1), run_time=5.0, rate_func=smooth)

    # --- 3. It cools ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(same), land.fade(land, 1.0), early.fade(early, 0.10), early.zoom_to(1.0),
               switch.animate.move_to(RIGHT * 5.4 + UP * 2.9), run_time=0.8)
    switch.add_updater(lambda m: m.follow())
    # A thermometer: its level is the same number that shapes the landscape.
    glass = RoundedRectangle(width=0.5, height=4.2, corner_radius=0.249, stroke_color=cfg.MUTED, stroke_width=3,
                             fill_color=cfg.PANEL, fill_opacity=0.9).move_to(LEFT * 6.3 + UP * 0.2)
    level = RoundedRectangle(width=0.32, height=3.9, corner_radius=0.159, stroke_width=0, fill_color=cfg.ORANGE, fill_opacity=1)

    def fill_glass(m):
        share = np.clip(warmth.value / 1.6, 0.09, 1)
        m.become(RoundedRectangle(width=0.32, height=3.95 * share, corner_radius=0.159, stroke_width=0, fill_opacity=1,
                                  fill_color=mu.mix(cfg.ELECTRON, cfg.ORANGE, share)).align_to(glass, DOWN).shift(UP * 0.12)
                 .set_x(glass.get_x()))
    fill_glass(level)
    gauge_name = txt("heat", cfg.FONT["small"], cfg.ORANGE).next_to(glass, DOWN, buff=0.2)
    scene.play(FadeIn(glass), FadeIn(level), FadeIn(gauge_name), run_time=0.5)
    level.add_updater(fill_glass)
    vac = lambda a: pm.vacuum_value(1.55 + (0.22 - 1.55) * a)  # noqa: E731
    length = max(beat_time(scene, 3) + 21 / PACE - (float(scene.time) - t), 4.0)
    scene.play(warmth.to(land, 0.22, rate_func=linear), blur.to(land, 0.25, rate_func=linear), soup.speed.to(early, 0.45),
               on.to(switch, 1.0, rate_func=lambda a: min(vac(a), 1.0)), *land.turn(yaw=0.25, pitch=0.44), land.glide((0.0, -1.35, 0.0)), run_time=length)
    smoothly = chip("smoothly, like mist clearing", cfg.HIGGS).move_to(DOWN * 3.35)
    scene.play(FadeIn(smoothly, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 4, hat.around.to(land, 1.9), *land.turn(yaw=0.4), run_time=4.0, rate_func=smooth)

    # --- 4. Now atoms can form -----------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    level.clear_updaters()
    switch.clear_updaters()
    scene.play(land.fade(land, 0.0), early.fade(early, 1.0), FadeOut(Group(glass, level, gauge_name, smoothly, switch)), run_time=0.7)
    retire_stage(scene, land)
    scene.play(soup.speed.to(early, 0.14), *early.turn(yaw=-0.1), run_time=2.0, rate_func=smooth)
    cue(scene, t, beat_time(scene, 4) + 8 / PACE)
    small = Stage((0.0, 0.2, 0.0), zoom=1.7, yaw=-0.3, pitch=0.25, sway=0.05, distance=16)
    drive(small, clock, 1.0)
    Atom(small, clock, size=1.3, dots=420, protons=2, neutrons=2, seed=2)
    dive(scene, early, small, run_time=1.8, out=1.7)
    first = chip(f"first atoms: {fx(pm.RECOMBINATION_YR / 1000)} 000 years", cfg.ELECTRON).move_to(DOWN * 3.35)
    cue(scene, t, beat_time(scene, 4) + 17 / PACE)
    scene.play(FadeIn(first, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 5, *small.turn(yaw=0.25), run_time=4.0, rate_func=smooth)

    # --- 5. Only a story --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, small, 0.6, FadeOut(first))
    sea, ocean = ocean_stage((0.0, -2.5, 0.0), pitch=0.25, yaw=-0.1)
    show(scene, sea, 0.9)
    cue(scene, t, beat_time(scene, 5) + 13 / PACE)
    ask = title_card("How do you prove it?", "the same everywhere").scale(0.82).move_to(UP * 2.2)
    scene.play(FadeIn(ask, shift=UP * 0.12), run_time=0.9)
    finish(scene, t, sea, drift=0.14)
