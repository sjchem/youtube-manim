"""Scene 16 — Morning. Two protons drift together in the Sun's core, too slow to touch. The wave turns, its tail slips
through the hill, and a flash fills the frame. Light pours out of the Sun, crosses space and reaches a small blue world.
The Sun rises over that world's edge. Then the channel card.
"""

from manim_scenes.wave_props import *


class Scene16Morning(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16")
    clock = Clock(scene)

    # --- 0. right now --------------------------------------------------------------------------------------------
    sky = deep(scene, zoom=1.0, yaw=-0.2, pitch=0.12, stars=1.0)
    SunBall(sky, clock, heat=1.1, corona=1.5)
    scene.play(*sky.light(1.0), sky.zoom(1.1, rate_func=linear), run_time=2.4)
    cue(scene, t, 4.0)
    core = deep(scene, zoom=1.0, yaw=0.0, pitch=0.15, stars=0, distance=18)
    hot_fog(core, clock, presence=0.8)
    gap = Knob(8.5)
    core.add(Orb(lambda: np.array([[-gap() / 2, 0, 0], [gap() / 2, 0, 0]]), cfg.PROTON, 0.5, heat=0.35))
    scene.play(sky.zoom(8.0, rate_func=rush_into), *core.light(1.0, rate_func=late(0.5)), run_time=1.8)
    sky.close()
    fill_to(scene, t, 1, gap.to(core.stage, 3.6, rate_func=rush_from), core.zoom(1.2), *core.turn(yaw=0.2))

    # --- 1. the possible happens ---------------------------------------------------------------------------------
    beat(scene, t, 1)
    t1 = beat_time(scene, 1)
    slope = psi_space(scene, at=(1.3, -0.1, 0), zoom=1.35, yaw=0.05, pitch=0.24)
    hill = Hills(slope, scale=2.0, top=4.6, base=-2.3)
    slope.add(Orb(np.array([[0, hill.base + 0.3, 0]]), cfg.PROTON, 0.30, heat=0.4))
    LeakingWave(slope, clock, hill)
    dissolve(scene, slope, core, run_time=0.9)
    scene.play(slope.zoom(1.50), *slope.turn(yaw=0.2, pitch=0.18), run_time=t1 + 8.0 - (scene.time - t))
    boom = Flash(slope, (0, 0.2, 0), cfg.CHANCE, 0.95)
    play_in(scene, t, 2, boom.go(), run_time=2.9)

    # --- 2. eight minutes ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    t2 = beat_time(scene, 2)
    way = deep(scene, zoom=1.0, yaw=0.0, pitch=0.1, stars=1.0)
    sun = np.array([-4.15, 0.15, 0])
    radius = 2.35
    SunBall(way, clock, centre=sun, radius=radius, heat=1.15, corona=1.20)
    earth = np.array([5.05, 0.30, 0])
    globe(way, 0.62, centre=earth)
    r = rng_of(161)
    count = 1150
    lane = np.clip(r.normal(0, 1, (count, 2)), -2.4, 2.4)
    tilt, phase = r.uniform(0.6, 1.4, count), r.uniform(0, 1, count)
    start_x, end_x = sun[0] + radius * 0.9, earth[0] - 0.45
    flow = Knob(0.0)

    def rays():
        s = (phase + 0.16 * tilt * clock()) % 1
        wide = (0.62 * (1 - s) + 0.20 * s)[:, None] * lane
        x = start_x + (end_x - start_x) * s
        return np.column_stack([x, sun[1] + (earth[1] - sun[1]) * s + wide[:, 0], wide[:, 1]])
    way.add(Motes(rays, "#FFD27A", lambda: 31 * np.clip((start_x + flow() * (end_x - start_x + 0.8) - rays()[:, 0]) / 0.8, 0, 1)))
    dissolve(scene, way, slope, run_time=1.1)
    cue(scene, t, t2 + 5.0)
    minutes = txt(f"about {fx(pm.SUN.light_minutes)} minutes", cfg.FONT["title"], cfg.CHANCE).move_to([0.6, -2.72, 0])
    scale = note("distances compressed", [0.6, -3.50, 0], cfg.FONT["small"])
    scene.play(flow.to(way.stage, 1.0, rate_func=linear), FadeIn(minutes, rate_func=late(0.4)),
               FadeIn(scale, rate_func=late(0.4)), run_time=3.2)
    fill_to(scene, t, 3, way.zoom(1.04), way.glide([-0.15, 0, 0]))

    # --- 3. sunrise ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    dawn = deep(scene, zoom=1.0, stars=0.8, sway=0.0)
    limb = Sunrise(dawn, rise=0.12)
    dissolve(scene, dawn, way, run_time=1.1, others=[FadeOut(VGroup(minutes, scale), rate_func=early(0.5))])
    fill_to(scene, t, 4, dawn.set(limb, "rise", 1.0, rate_func=smooth))

    # --- 4. thank you --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    drift_background(scene, True)
    card = subscribe_card()
    scene.play(*dawn.light(0.0), FadeIn(card, rate_func=late(0.6)), run_time=1.8)
    dawn.close()
    finish(scene, t, fill=lambda s: [Wait(s)])
