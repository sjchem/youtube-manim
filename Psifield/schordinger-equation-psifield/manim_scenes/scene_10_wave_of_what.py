"""Scene 10 — A wave of what? An ocean of light points, then air squeezed into sound, then the corkscrew with a question
mark. Schrödinger's guess: a real cloud of charge. The cloud is let go and spreads, rings of turning phase running
outward. Beside a wire Earth drawn to scale, one second of spreading already covers a region. But every look finds one
gold dot, each time somewhere else. Wave and dot end up in the same picture.
"""

from manim_scenes.wave_props import *


class Scene10WaveOfWhat(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10")
    clock = Clock(scene)

    # --- 0. water, air, and this ---------------------------------------------------------------------------------
    sea = psi_space(scene, at=(0, -1.0, 0), zoom=1.0, yaw=0.2, pitch=0.24)
    gx, gz = np.meshgrid(np.linspace(-13, 13, 250), np.linspace(-13, 8, 170), indexing="ij")
    gx, gz = gx.reshape(-1), gz.reshape(-1)

    def swell():
        c = clock()
        return 0.42 * np.sin(0.9 * gx + 0.3 * gz - 1.7 * c) + 0.22 * np.sin(1.5 * gx - 0.9 * gz - 2.1 * c) + 0.10 * np.sin(2.9 * gx + 1.9 * gz - 3.0 * c)
    water = sea.add(Motes(lambda: np.column_stack([gx, swell(), gz]), "#3FA9F5", lambda: 11 * np.clip(0.45 + 0.9 * swell(), 0.08, 1.6), near=1.6))
    rng = rng_of(101)
    air0 = np.column_stack([rng.uniform(-10, 10, 15000), rng.uniform(-1.5, 3.3, 15000), rng.uniform(-2, 2, 15000)])
    air = sea.add(Motes(lambda: air0 + np.outer(0.52 * np.sin(1.7 * air0[:, 0] - 4.2 * clock()), [1, 0, 0]), "#DCE8F5", 11), presence=0.0)
    wave = Corkscrew(sea, lambda x: np.clip((9 - np.abs(x)) / 2.4, 0, 1) * np.exp(1j * (2.3 * x - 2.6 * clock())), -9, 9, height=1.35, centre=(0, 1.0, 0)).hidden()
    names = [txt(w, cfg.FONT["section"]).move_to(UP * 3.2) for w in ("water", "air")]
    scene.play(*sea.light(1.0), FadeIn(names[0]), run_time=0.7)
    cue(scene, t, 1.9)
    scene.play(sea.fade(water, 0.0), sea.fade(air, 1.0), fade_through(*names), *sea.turn(yaw=0.0, pitch=0.12), run_time=0.7)
    scene.remove(names[0])
    cue(scene, t, 3.7)
    what = txt("?", 110, cfg.CHANCE).move_to(UP * 3.0)
    scene.play(sea.fade(air, 0.0), *wave.fade(1.0), fade_through(names[1], what), *sea.turn(yaw=-0.45, pitch=0.2), run_time=0.9)
    scene.remove(names[1])
    fill_to(scene, t, 1, *sea.turn(yaw=-0.2, rate_func=linear))

    # --- 1. Schrödinger's guess ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    guess = psi_space(scene, at=(2.7, 0.1, 0), zoom=1.0, yaw=0.0, pitch=0.3)
    pts, _ = pm.cloud("1s")
    hue = lambda: C_WAVE * np.cos(1.3 * clock()) ** 2 + C_SIDE * np.sin(1.3 * clock()) ** 2       # noqa: E731
    guess.add(Motes(pts * 0.95, hue, 3.2))
    face = portrait("schrodinger", "Erwin Schrödinger", "1926", 4.3).move_to([-4.9, 0.3, 0])
    dissolve(scene, guess, sea, run_time=0.9, others=[FadeOut(what, rate_func=early(0.5))])
    scene.play(FadeIn(face), run_time=0.7)
    words_ = txt("a cloud of charge?", cfg.FONT["section"], cfg.WHITE).move_to([2.7, -3.2, 0])
    cue(scene, t, beat_time(scene, 1) + 4.4)
    scene.play(FadeIn(words_), *guess.turn(yaw=0.2, rate_func=linear), run_time=0.8)
    fill_to(scene, t, 2, *guess.turn(yaw=0.7, rate_func=linear), guess.zoom(1.1, rate_func=linear))

    # --- 2. let it go --------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    free = psi_space(scene, zoom=1.0, yaw=0.1, pitch=0.3)
    wide = Knob(0.55)
    unit = rng_of(102).normal(size=(60000, 3))
    r2 = (unit ** 2).sum(axis=1)

    def rings():
        # the phase of a spreading packet grows with distance squared: rings that turn
        side = np.sin(1.1 * r2 * np.clip(wide() - 0.55, 0, 3) - 2.0 * clock())[:, None] ** 2
        return C_WAVE * (1 - side) + C_SIDE * side
    free.add(Motes(lambda: unit * wide(), rings, lambda: 2.4 * np.clip(wide(), 0.5, 3.4) ** 1.2))
    dissolve(scene, free, guess, run_time=0.9, others=[FadeOut(face, rate_func=early(0.5)), FadeOut(words_, rate_func=early(0.5))])
    cue(scene, t, beat_time(scene, 2) + 1.7)
    fill_to(scene, t, 3, wide.to(free.stage, 4.6, rate_func=lambda a: a ** 1.5), *free.turn(yaw=0.6))

    # --- 3. after one second -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    t3 = beat_time(scene, 3)
    planet = deep(scene, at=(0, -0.1, 0), zoom=1.0, yaw=0.0, pitch=0.3, stars=1.0)
    E = 2.75
    globe(planet, E, centre=(-2.4, 0, 0))
    span = pm.FREE.one_second / 12742 * 2 * E            # width of the cloud on the same scale
    second = Knob(0.0)
    cloud_at = np.array([2.9, 0.4, 0])
    planet.add(Motes(lambda: unit[:24000] * span / 4 * second() * 1.0 + cloud_at, hue, lambda: 1.1 * np.clip(second(), 0.1, 1)))
    planet.add(Sparks(cloud_at[None], cfg.ELECTRON, 0.07, lambda: 1.0 - 0.9 * second()))
    dissolve(scene, planet, free, run_time=0.9)
    earth = txt("Earth", cfg.FONT["label"], cfg.MUTED).move_to([-2.4, -3.45, 0])
    small = txt("one electron", cfg.FONT["label"]).move_to([2.9, 1.85, 0])
    scene.play(FadeIn(earth), FadeIn(small), run_time=0.6)
    cue(scene, t, t3 + 3.6)
    clock_ = txt("after 1 second", cfg.FONT["body"], cfg.CHANCE).move_to([3.9, -1.5, 0])
    scene.play(second.to(planet.stage, 1.0, rate_func=linear), *planet.turn(yaw=-0.06, rate_func=linear), FadeIn(clock_, rate_func=late(0.4)), run_time=2.4)
    wide_label = txt(f"about {rd.thousands(round(pm.FREE.one_second, -2))} km", cfg.FONT["section"], cfg.WHITE).move_to([3.9, -2.3, 0])
    scene.play(FadeIn(wide_label), *planet.turn(yaw=-0.08, rate_func=linear), run_time=0.8)
    fill_to(scene, t, 4, *planet.turn(yaw=-0.22, rate_func=linear))

    # --- 4. one dot, always --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    t4 = beat_time(scene, 4)
    look = psi_space(scene, zoom=1.0, yaw=0.2, pitch=0.3)
    fog = look.add(Motes(unit * 1.9, lambda: C_WAVE * np.cos(1.0 * r2 - 2 * clock())[:, None] ** 2 + C_SIDE * np.sin(1.0 * r2 - 2 * clock())[:, None] ** 2, 4.0))
    dissolve(scene, look, planet, run_time=0.9, others=[FadeOut(m, rate_func=early(0.5)) for m in (earth, small, clock_, wide_label)])
    places = unit[[11, 27, 40, 66]] * 1.9
    label = txt("one dot", cfg.FONT["section"], cfg.CHANCE).move_to(DOWN * 3.2)
    for k, when in enumerate((3.1, 5.2, 7.2, 9.2)):
        cue(scene, t, t4 + when)
        dot = look.add(Sparks(places[k][None], cfg.CHANCE, 0.10, 1.3), presence=0.0)
        boom = Flash(look, places[k], cfg.CHANCE, 0.14)
        scene.play(look.fade(fog, 0.0, rate_func=early(0.4)), look.fade(dot, 1.0, rate_func=early(0.3)), boom.go(), *([FadeIn(label)] if k == 1 else []), run_time=0.9)
        if k < 3:
            cue(scene, t, t4 + when + 1.3)
            scene.play(look.fade(fog, 0.9), look.fade(dot, 0.0), *look.turn(yaw=0.2 + 0.15 * (k + 1), rate_func=linear), run_time=0.6)
    fill_to(scene, t, 5, *look.turn(yaw=0.75, rate_func=linear))

    # --- 5. both -------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    how = txt("How can both be true?", cfg.FONT["title"], cfg.WHITE).move_to(DOWN * 3.2)
    scene.play(look.fade(fog, 0.75), FadeOut(label), look.zoom(1.15), run_time=1.6)
    cue(scene, t, beat_time(scene, 5) + 4.0)
    scene.play(FadeIn(how), run_time=0.8)
    finish(scene, t, look.stage, drift=0.35)
