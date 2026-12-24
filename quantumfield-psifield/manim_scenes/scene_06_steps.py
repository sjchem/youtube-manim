"""Scene 06 — Energy climbs in steps. Max Planck's portrait beside a hot glowing
ball that throws off light in separate lumps. A 3D swing whose height may only
jump between the steps of a staircase (labelled analogy). The swing gives way
to a sheet of the light field: each step up adds one glowing lump to its
ripple. Blue and red light side by side with E = hf, the blue lump bigger.
Then a lamp pours out so many photons that the dots melt into a smooth glow.
"""

from manim_scenes.common import *
from manim_scenes.field_props import *


class Scene06Steps(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06")

    # --- 0. Planck: energy traded in lumps ------------------------------------------------------------------------
    clock = Knob(0.0)
    face = portrait("planck", "Max Planck", pm.HISTORY["planck"], height=4.0).move_to(LEFT * 4.5 + UP * 0.3)
    hot = Stage((2.6, 0.2, 0.0), zoom=1.25, yaw=0.0, pitch=0.2, sway=0.05)
    coal = Ball((0, 0, 0), 0.85, cfg.GLUON, layers=30)
    hot.add_body(Halo(coal, cfg.GLUON, reach=2.6, peak=0.4), coal)
    rng = np.random.default_rng(cfg.SEED + 6)
    rays = rng.normal(size=(26, 3))
    rays /= np.linalg.norm(rays, axis=1, keepdims=True)
    ages = rng.random(26)
    lumps = GlowDots(lambda: rays * (0.9 + 2.6 * ((ages + 0.22 * clock.value) % 1.0))[:, None], cfg.PHOTON, radius=0.075,
                     reach=3.2, alpha=lambda: 1 - ((ages + 0.22 * clock.value) % 1.0) ** 3)
    hot.add_body(lumps)
    drive(hot, clock, 1.0)
    show(scene, hot, 1.0, FadeIn(face, shift=RIGHT * 0.15))
    play_in(scene, t, 1, *hot.turn(yaw=0.6), hot.zoom_to(1.4), run_time=9.6)

    # --- 1. A swing that climbs a staircase -------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, hot, 0.7, FadeOut(face))
    stage = Stage((0.0, -0.4, 0.0), zoom=1.12, yaw=-0.35, pitch=0.3, sway=0.03, distance=24)
    step = Knob(0.0)
    swing_clock = Knob(0.0)
    drive(stage, swing_clock, 1.0)
    top = np.array([-3.1, 2.6, 0.0])

    def level_height(n):
        return -1.7 + 0.72 * pm.oscillator_level(n)

    def bob():
        # The turning height rises by one equal step per level.
        rise = 0.27 * (2 * step.value + 1)
        angle = np.arccos(np.clip(1 - rise / 3.6, -1, 1)) * np.sin(2.6 * swing_clock.value)
        return top + 3.6 * np.array([np.sin(angle), -np.cos(angle), 0.0])

    seat = Ball(bob, 0.3, cfg.CYAN, layers=20)
    pivot = Ball(top, 0.1, cfg.GRAY, layers=8)
    rope = Tube(lambda: np.array([top, bob()]), cfg.STEEL, width=6)
    beam_bar = Block(top + [0, 0.1, 0], (2.2, 0.14, 0.3), cfg.STEEL)
    swing = [rope, pivot, beam_bar, seat]
    stairs = []
    for n in range(4):
        height = level_height(n) + 2.1
        stairs.append(Block((1.4 + 1.15 * n, -2.1 + height / 2, 0.0), (1.15, height, 1.7),
                            mu.mix(cfg.PANEL_2, cfg.CYAN, 0.12 + 0.12 * n), edge=cfg.CYAN))

    def on_step():
        n = step.value
        k = int(np.floor(n + 1e-6))
        f = n - k
        return np.array([1.4 + 1.15 * n, level_height(k) + (level_height(k + 1) - level_height(k)) * min(1.0, 2.2 * f)
                         + 0.25 + 0.5 * np.sin(np.pi * f), 0.0])

    marker = Ball(on_step, 0.25, cfg.GOLD, layers=18)
    marker_glow = Halo(marker, cfg.GOLD, reach=3.0, peak=0.3)
    stage.add_body(*swing, *stairs, marker_glow, marker)
    show(scene, stage, 0.9)
    analogy = chip("analogy", cfg.MUTED, cfg.FONT["tiny"]).move_to(LEFT * 6.2 + DOWN * 3.2)
    scene.play(FadeIn(analogy), run_time=0.5)
    play_in(scene, t, 2, *stage.turn(yaw=-0.15), run_time=2.0)
    for n in (1, 2, 3):
        play_in(scene, t, 2, step.to(stage, n), run_time=0.9, rate_func=smooth)
        play_in(scene, t, 2, *stage.turn(yaw=stage.yaw + 0.07), run_time=1.5)
    play_in(scene, t, 2, step.to(stage, 0.0), run_time=1.6)

    # --- 2. One step, one lump of energy in the field ----------------------------------------------------------------
    beat(scene, t, 2)
    amount = Knob(0.0)

    def ripple(X, Z):
        return calm(X, Z, swing_clock.value) + 0.42 * np.sqrt(np.maximum(amount.value, 0)) * packet(
            X, Z, -3.4, 1.0, k=2.6, width=0.95, phase=3 * swing_clock.value)

    sheet = field_sheet(stage, ripple, cfg.PHOTON, y0=-0.9, span_x=2.7, span_z=2.2, nx=40, nz=25, centre=(-3.4, 0.0),
                        presence=0.0)
    beads = [Ball(lambda i=i: np.array([-3.75 + 0.7 * i, 1.55 + 0.08 * np.sin(2 * swing_clock.value + i), 0.0]), 0.24,
                  cfg.PHOTON, layers=16) for i in range(2)]
    glows = [Halo(b, cfg.PHOTON, reach=3.0, peak=0.35) for b in beads]
    hidden(*beads, *glows)
    stage.add_body(*glows, *beads)
    scene.play(*[stage.fade(b, 0.0) for b in swing], FadeOut(analogy), stage.fade(sheet, 1.0), run_time=0.9)
    for n in (1, 2):
        scene.play(step.to(stage, n), amount.to(stage, n), stage.fade(beads[n - 1], 1.0), stage.fade(glows[n - 1], 1.0),
                   run_time=0.9)
        play_in(scene, t, 3, *stage.turn(yaw=stage.yaw - 0.08), run_time=1.1)
    scene.play(step.to(stage, 2.35, rate_func=there_and_back), run_time=1.1)
    play_in(scene, t, 3, *stage.turn(yaw=-0.1, pitch=0.4), run_time=3.0)

    # --- 3. E = hf: blue lumps beat red lumps ---------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.7)
    light = Stage((0.0, -0.35, 0.0), zoom=1.15, yaw=-0.3, pitch=0.25, sway=0.03, distance=24)
    drive(light, clock, 1.0)
    xs = np.linspace(-5.2, 2.6, 260)
    trains = []
    red, blue = "#FF5C5C", "#5C8DFF"
    for y, wave, color in ((1.15, pm.BLUE_NM, blue), (-1.35, pm.RED_NM, red)):
        k = 2 * np.pi / (wave / 450 * 0.95)
        size = 0.62 * pm.photon_energy_j(wave) / pm.photon_energy_j(pm.BLUE_NM)
        trains.append(Curve(lambda y=y, k=k: np.column_stack([xs, y + 0.5 * np.sin(k * xs - 4.0 * clock.value), 0 * xs]),
                            color, width=5))
        ball = Ball((4.2, y, 0.0), size, color, layers=30)
        trains += [Halo(ball, color, reach=2.2, peak=0.3), ball]
    hidden(*trains)
    light.add_body(*trains)
    scene.add(light)
    law = boxed(eq([r"E", r"=", r"h", r"f"], cfg.FONT["title"]), cfg.GOLD).move_to(UP * 3.2)
    scene.play(light.fade(trains[0], 1.0), light.fade(trains[3], 1.0), run_time=1.0)
    scene.play(FadeIn(law, shift=DOWN * 0.1), run_time=0.8)
    scene.play(*[light.fade(b, 1.0) for b in (trains[4], trains[5])], run_time=0.9)
    scene.play(*[light.fade(b, 1.0) for b in (trains[1], trains[2])], run_time=0.9)
    play_in(scene, t, 4, *light.turn(yaw=0.0, pitch=0.32), run_time=7.5)

    # --- 4. So many lumps that light looks smooth --------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, light, 0.7, FadeOut(law))
    lamp = Stage((0.0, 0.2, 0.0), zoom=1.1, yaw=0.0, pitch=0.2, sway=0.05)
    drive(lamp, clock, 1.0)
    bulb = Ball((0, 0, 0), 0.55, "#FFF1C4", layers=30)
    smooth_light = Halo(bulb, cfg.PHOTON, reach=8.0, layers=22, peak=0.32)
    crowd = []
    for i in range(5):
        d = rng.normal(size=(120 * (i + 1), 3))
        d /= np.linalg.norm(d, axis=1, keepdims=True)
        a = rng.random(len(d))
        crowd.append(GlowDots(lambda d=d, a=a: d * (0.6 + 3.6 * ((a + 0.25 * clock.value) % 1.0))[:, None], cfg.PHOTON,
                              radius=0.055 - 0.007 * i, reach=2.6))
    hidden(smooth_light, *crowd)
    lamp.add_body(smooth_light, bulb, *crowd)
    show(scene, lamp, 0.8, lamp.fade(crowd[0], 1.0))
    count = chip(f"1 watt of green light · about {rd.fixed(pm.photons_per_second(1.0) / 1e18, 0)} billion billion photons/s",
                 cfg.PHOTON).move_to(DOWN * 3.3)
    scene.play(LaggedStart(*[lamp.fade(c, 1.0) for c in crowd[1:]], lag_ratio=0.5), run_time=3.2)
    scene.play(FadeIn(count, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, lamp, fill=lambda s: [lamp.fade(smooth_light, 1.0), *[lamp.fade(c, 0.12) for c in crowd]])
