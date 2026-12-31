"""Scene 14 — The surprise about your weight. A dust person stands on a 3D scale:
70 kg. Seventy one-kilogram blocks appear; the part that comes from the Higgs
field does not even fill one. A churning proton shows where the rest is: trapped
energy. The common belief is struck out in red. Then the switch goes off, an
atom swells to ten times its size and its electrons drift away for good. The
person returns on the ocean, held in shape.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene14Weight(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14")
    clock = Knob(0.0)

    # --- 0. Seventy kilograms -----------------------------------------------------------------------------------------------
    room = Stage((0.0, -2.35, 0.0), zoom=1.12, yaw=-0.3, pitch=0.24, sway=0.04, distance=18)
    drive(room, clock, 1.0)
    room.add_body(Disc((0, -0.42, 0), 3.4, cfg.ELECTRON, soft=True, opacity=0.14, bias=-60))
    plate = Drum((0, -0.2, 0), 1.25, 0.16, cfg.STEEL, axis=(0, 1, 0), stripe=cfg.STEEL, sectors=2)
    plate.bias = -20
    room.add_body(plate)
    person = Person(room, clock, at=(0.0, 0.0, 0.0), size=1.15)
    show(scene, room, 1.0)
    cue(scene, t, beat_time(scene, 0) + 16 / PACE)
    reading = chip(f"{fx(pm.BODY_KG)} kg", cfg.WHITE, cfg.FONT["title"]).move_to(RIGHT * 4.3 + UP * 0.8)
    scene.play(FadeIn(reading, shift=LEFT * 0.12), run_time=0.6)
    play_in(scene, t, 1, *room.turn(yaw=0.15), run_time=3.0, rate_func=smooth)

    # --- 1. Less than one of them ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, room, 0.6, FadeOut(reading))
    yard = Stage((0.0, -0.35, 0.0), zoom=0.86, yaw=-0.5, pitch=0.55, sway=0.02, distance=22)
    kilos = []
    for i in range(int(pm.BODY_KG)):
        x, z = -5.4 + 1.2 * (i % 10), -3.0 + 1.0 * (i // 10)
        block = Block((x, 0.0, z), (0.92, 0.72, 0.78), "#55708F")
        block.presence = 0.0
        kilos.append(block)
        yard.add_body(block)
    scene.add(yard)
    scene.play(LaggedStart(*[yard.fade(b, 1.0) for b in kilos], lag_ratio=0.025), run_time=2.6)
    scene.play(*yard.turn(yaw=-0.25), run_time=2.4, rate_func=smooth)
    cue(scene, t, beat_time(scene, 1) + 26 / PACE)
    # The front middle block fills with violet up to the true share of one kilogram.
    share = pm.body_higgs_rest_mass_kg()
    pour, lift = Knob(0.0), Knob(0.0)
    last = kilos[64]
    x, z = -5.4 + 1.2 * 4, -3.0 + 1.0 * 6

    def liquid():
        fill.half[1] = max(0.36 * share * pour.value, 0.004)
        return np.array([x, lift.value - 0.36 + fill.half[1], z])

    fill = Block(liquid, (0.92, 0.72, 0.78), cfg.HIGGS)
    shell = Block(lambda: (x, lift.value, z), (0.96, 0.76, 0.82), cfg.WHITE, opacity=0.14, edge=cfg.WHITE)
    fill.bias, shell.bias = 30, 31
    hidden(fill, shell)
    yard.add_body(fill, shell)
    scene.play(yard.fade(last, 0.0), yard.fade(shell, 1.0), yard.fade(fill, 1.0), run_time=0.6)
    little = chip("from the Higgs field: less than 1 kg", cfg.HIGGS).move_to(UP * 3.3)
    scene.play(pour.to(yard, 1.0), lift.to(yard, 1.35), FadeIn(little, shift=DOWN * 0.1),
               *[yard.fade(block, 0.48) for block in kilos if block is not last], run_time=1.4, rate_func=smooth)
    play_in(scene, t, 2, *yard.turn(yaw=-0.1), run_time=2.6, rate_func=smooth)

    # --- 2. Trapped energy ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    inside = Stage((0.0, 0.25, 0.0), zoom=1.5, yaw=-0.2, pitch=0.15, sway=0.06, distance=16)
    drive(inside, clock, 1.0)
    proton = Proton(inside, clock, size=1.15, sea_dots=260)
    hot = Ball((0, 0, 0), 0.9, cfg.GLUON)
    heat = Halo(hot, cfg.GLUON, reach=3.0, layers=18, peak=0.26)
    heat.bias, heat.presence = -90, 0.0
    inside.add_body(heat)
    dive(scene, yard, inside, FadeOut(little), run_time=1.6, out=1.8)
    scene.play(*inside.turn(yaw=0.1), run_time=2.8, rate_func=smooth)
    cue(scene, t, beat_time(scene, 2) + 22 / PACE)
    rest = chip(f"trapped energy: about {fx(100 - 100 * share / pm.BODY_KG)} % of you", cfg.GLUON).move_to(DOWN * 3.35)
    scene.play(inside.fade(heat, 1.0), FadeIn(rest, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 3, inside.zoom_to(1.65), *inside.turn(yaw=0.3), run_time=4.0, rate_func=smooth)

    # --- 3. The misunderstanding ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(inside.fade(inside, 0.22), FadeOut(rest), run_time=0.5)
    myth = txt("The Higgs makes you heavy", cfg.FONT["title"], cfg.WARNING).move_to(UP * 0.2)
    shade = decorative(Rectangle(width=12.0, height=1.8, stroke_width=0, fill_color=cfg.BG, fill_opacity=0.75).move_to(myth))
    scene.play(FadeIn(shade), FadeIn(myth, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 4, Create(strike(myth, width=12)), run_time=0.6)

    # --- 4. Turn it off -------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    lines = [m for m in scene.mobjects if isinstance(m, Line)]
    scene.play(inside.fade(inside, 0.0), FadeOut(Group(shade, myth, *lines)), run_time=0.5)
    retire_stage(scene, inside)
    lab = Stage((-1.0, 0.1, 0.0), zoom=2.3, yaw=-0.2, pitch=0.2, sway=0.0, distance=26)
    drive(lab, clock, 1.0)
    Atom(lab, clock, size=0.42, dots=2, protons=6, neutrons=6, dot_radius=0.001)
    rng = np.random.default_rng(cfg.SEED + 14)
    n = 420
    radii = np.clip(rng.gamma(3.0, 0.5, n) / 1.9, 0.15, 1.7)
    u = rng.normal(size=(n, 3))
    u /= np.linalg.norm(u, axis=1, keepdims=True)
    size, away = Knob(0.36), Knob(0.0)
    phase = rng.uniform(0, 2 * PI, n)
    cloud = GlowDots(lambda: (u * (radii * size.value)[:, None]) @ mu.rotation_y(0.4 * clock.value).T + u * (16 * away.value * (0.3 + rng_share))[:, None],
                     cfg.ELECTRON, radius=0.036, reach=3.2, alpha=lambda: 0.5 + 0.5 * np.clip(np.sin(1.9 * clock.value + phase), 0, 1))
    rng_share = rng.random(n)
    cloud.keep_in_frame = False
    ring = np.linspace(0, 2 * PI, 70)
    before = Curve(0.36 * 1.7 * np.column_stack([np.cos(ring), np.sin(ring), 0 * ring]), cfg.WHITE, width=4)
    before.bias = 50
    lab.add_body(cloud, before)
    show(scene, lab, 0.6)
    on = Knob(1.0)
    switch = toggle(on, width=2.4).move_to(RIGHT * 5.3 + UP * 2.7)
    scene.play(FadeIn(switch, scale=0.9), run_time=0.5)
    switch.add_updater(lambda m: m.follow())
    cue(scene, t, beat_time(scene, 4) + 21 / PACE)
    grow = chip(f"electron {round(1 / pm.LIGHTER_ELECTRON)} × lighter: atom {fx(pm.bohr_radius_scale(pm.LIGHTER_ELECTRON))} × wider", cfg.ELECTRON).move_to(DOWN * 3.35)
    scene.play(size.to(lab, 0.36 * pm.bohr_radius_scale(pm.LIGHTER_ELECTRON), rate_func=smooth), on.to(switch, pm.LIGHTER_ELECTRON),
               lab.zoom_to(0.72), FadeIn(grow, shift=UP * 0.1), run_time=3.2)
    cue(scene, t, beat_time(scene, 4) + 38 / PACE)
    none = chip("no electron mass: no atoms", cfg.WARNING).move_to(grow)
    scene.play(on.to(switch, 0.0), run_time=0.35)
    swap(scene, grow, none, 0.6)
    left = time_left(scene, t, 5) - 0.1
    scene.play(away.to(lab, 1.0, rate_func=rate_functions.ease_in_quad), lab.fade(before, 0.0), run_time=min(left, 4.6))

    # --- 5. A shape -----------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    switch.clear_updaters()
    hide(scene, lab, 0.5, FadeOut(switch), FadeOut(none))
    sea, ocean = ocean_stage((0.0, -2.5, 0.0), pitch=0.24, yaw=-0.15)
    drive(sea, clock, 1.0)
    whole = Person(sea, clock, at=(0.0, ocean.rise - 0.04, 0.8), size=1.12)
    whole.leave.value = 0.5
    show(scene, sea, 0.7)
    scene.play(whole.leave.to(sea, 0.0), run_time=2.6, rate_func=smooth)
    cue(scene, t, beat_time(scene, 5) + 12 / PACE)
    shape = chip("less than 1 kg, holding your shape", cfg.HIGGS).move_to(DOWN * 3.35)
    scene.play(FadeIn(shape, shift=DOWN * 0.1), run_time=0.6)
    finish(scene, t, sea, drift=0.2)
