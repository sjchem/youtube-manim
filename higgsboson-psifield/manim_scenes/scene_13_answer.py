"""Scene 13 — What is the Higgs boson, really? The answer. The question hangs over
the violet ocean; a strike makes it ring, and the ripple is named. On the energy
map the ball rocks in the valley, up the side and back. A bronze bell swings and
violet rings of sound run out of it: the field is the bell, the boson its sound.
Four particles spin beside a Higgs boson that has no spin. A 3D book with the
famous nickname on its cover closes the scene.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene13Answer(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "13")
    clock = Knob(0.0)

    # --- 0. The question ------------------------------------------------------------------------------------------------
    sea, ocean = ocean_stage((0.0, -2.5, 0.0), pitch=0.24, yaw=-0.14)
    drive(sea, clock, 1.0)
    question = title_card("What is it, really?", "the Higgs boson").scale(0.9).move_to(UP * 2.35)
    show(scene, sea, 0.9)
    play_in(scene, t, 1, FadeIn(question, shift=UP * 0.12), run_time=0.9)

    # --- 1. A ripple in the field that is always on ------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(question), sea.zoom_to(1.12), *sea.turn(yaw=0.0), run_time=1.6, rate_func=smooth)
    cue(scene, t, beat_time(scene, 1) + 12 / PACE)
    ocean.strike(0.0, 0.6, amp=1.9, core=1.5)
    scene.play(*sea.turn(yaw=0.08, pitch=0.30), run_time=3.2, rate_func=smooth)
    answer = boxed(txt("a ripple in the field that is always on", cfg.FONT["section"], cfg.HIGGS), cfg.HIGGS, buff=0.3).move_to(UP * 2.75)
    ocean.strike(0.0, 0.6, amp=1.5, core=1.5)
    cue(scene, t, beat_time(scene, 1) + 25 / PACE)
    scene.play(FadeIn(answer, shift=DOWN * 0.12), run_time=0.8)
    ocean.strike(0.0, 0.6, delay=0.4, amp=1.2, core=1.4)
    play_in(scene, t, 2, *sea.turn(yaw=-0.06), run_time=3.6, rate_func=smooth)

    # --- 2. The ball rocks -------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, sea, 0.6, FadeOut(answer))
    grid = np.linspace(0, 1.5, 300)
    v = pm.landscape(grid, 1.0)
    land = Stage((0.0, -1.1, 0.0), zoom=1.25, yaw=-0.25, pitch=0.42, sway=0.02, distance=18)
    drive(land, clock, 1.0)
    hat = Hat(land, lambda r: (pm.landscape(r, 1.0) - v.min()) / (v[-1] - v.min()), out=1.0, around=0.75)
    swing = Knob(0.0)
    hat.ball.pos = on_hat(hat.mesh, lambda: 1.0 + swing.value * np.sin(4.4 * clock.value), hat.around, lift=0.21)
    show(scene, land, 0.8)
    scene.play(swing.to(land, 0.30), run_time=1.6, rate_func=smooth)
    scene.play(*land.turn(yaw=0.0), run_time=2.4, rate_func=smooth)
    cue(scene, t, beat_time(scene, 2) + 17 / PACE)
    energy = chip(f"rocking energy  =  its mass  ≈  {fx(pm.MASS_MEV['higgs'] / 1000)} GeV", cfg.HIGGS).move_to(DOWN * 3.35)
    scene.play(FadeIn(energy, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 3, *land.turn(yaw=0.2), run_time=4.4, rate_func=smooth)

    # --- 3. The bell and its sound ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, land, 0.6, FadeOut(energy))
    tower = Stage((0.0, 0.3, 0.0), zoom=1.25, yaw=-0.2, pitch=0.14, sway=0.03, distance=18)
    drive(tower, clock, 1.0)
    ring = Knob(0.0)
    bell(tower, (0, 1.9, 0), lambda: 0.30 * ring.value * np.sin(3.4 * clock.value), size=1.35)
    a = np.linspace(0, 2 * PI, 90)
    count = 4

    def wave(k):
        def points():
            r = 1.25 + (1.65 * clock.value + 0.87 * k) % (0.87 * count)
            return np.column_stack([r * np.cos(a), np.full(90, -0.35), 0.75 * r * np.sin(a)])
        return points

    waves = []
    for k in range(count):
        c = Curve(wave(k), cfg.HIGGS, width=5, opacity=0.75)
        c.presence, c.bias = 0.0, -30
        waves.append(c)
        tower.add_body(c)
    show(scene, tower, 0.8)
    quiet = chip("the field: always there", cfg.WHITE).move_to(DOWN * 3.35)
    scene.play(FadeIn(quiet, shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 28 / PACE)
    sound = chip("the boson: the sound when we hit it", cfg.HIGGS).move_to(quiet)
    scene.play(ring.to(tower, 1.0), *[tower.fade(w, 0.8) for w in waves], run_time=1.0, rate_func=smooth)
    swap(scene, quiet, sound, 0.7)
    play_in(scene, t, 4, *tower.turn(yaw=0.1), run_time=5.0, rate_func=smooth)

    # --- 4. One of a kind --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, tower, 0.6, FadeOut(sound))
    kin = Stage((0.0, 0.3, 0.0), zoom=1.1, yaw=-0.15, pitch=0.24, sway=0.03, distance=18)
    drive(kin, clock, 1.0)
    group = []
    for x, name, color in ((-5.3, "e", cfg.ELECTRON), (-2.9, "u", cfg.QUARK), (2.9, "γ", cfg.PHOTON), (5.3, "W", cfg.WEAK)):
        ball = Ball((x, 0, 0), 0.5, color, name, layers=28)
        orbit = np.linspace(0.25, 2 * PI - 0.55, 70)
        tilt = mu.rotation_z(0.22)

        def loop(x=x, tilt=tilt, orbit=orbit):
            q = orbit + 3.0 * clock.value
            return np.array([x, 0, 0]) + np.column_stack([0.85 * np.cos(q), 0 * q, 0.85 * np.sin(q)]) @ tilt.T
        path = Curve(loop, cfg.WHITE, width=5)
        lead = GlowDots(lambda loop=loop: loop()[-1:], cfg.WHITE, radius=0.10, reach=2.4)
        axle = Tube(np.array([[x, 0, 0] + tilt @ np.array([0, -1.0, 0]), [x, 0, 0] + tilt @ np.array([0, 1.0, 0])]), cfg.MUTED, width=5)
        axle.bias = -0.6
        group.append((ball, path, lead, axle))
        hidden(*group[-1])
        kin.add_body(*group[-1])
    lone = Ball((0, 0, 0), 0.72, cfg.HIGGS, "H", layers=36)
    glow = Halo(lone, cfg.HIGGS, reach=2.7, layers=16, peak=0.32)
    hidden(lone, glow)
    kin.add_body(glow, lone)
    scene.add(kin)
    scene.play(LaggedStart(*[AnimationGroup(*[kin.fade(b, 1.0) for b in g]) for g in group], lag_ratio=0.2), run_time=2.0)
    spins = tracked("every other particle spins", 34, cfg.WHITE).move_to(UP * 2.75)
    scene.play(FadeIn(spins), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 16 / PACE)
    none = chip(f"the Higgs: spin {pm.HIGGS_SPIN}", cfg.HIGGS).move_to(DOWN * 2.6)
    scene.play(kin.fade(lone, 1.0), kin.fade(glow, 1.0), FadeIn(none, shift=UP * 0.1), run_time=0.9)
    play_in(scene, t, 5, *kin.turn(yaw=0.12), run_time=3.6, rate_func=smooth)

    # --- 5. A nickname -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, kin, 0.6, FadeOut(spins), FadeOut(none))
    desk = Stage((0.0, 0.35, 0.0), zoom=1.2, yaw=-0.75, pitch=0.16, sway=0.06, distance=18)
    pages = Block((0.05, 0, -0.02), (3.35, 4.55, 0.5), "#EFE8D6")
    front = Block((0, 0, 0.29), (3.5, 4.75, 0.08), "#5A41B8")
    back = Block((0, 0, -0.33), (3.5, 4.75, 0.08), "#5A41B8")
    front.bias, back.bias = 1.0, -1.0
    desk.add_body(back, pages, front)
    title = VGroup(txt("THE GOD", 40, cfg.WHITE), txt("PARTICLE", 40, cfg.WHITE), Line(LEFT * 1.1, RIGHT * 1.1, stroke_color=cfg.GOLD, stroke_width=4),
                   txt("Lederman", 32, cfg.GOLD), txt(str(pm.HISTORY["lederman_book"]), 32, cfg.GOLD)).arrange(DOWN, buff=0.28)
    desk.add_overlay(Tag(title, (0, 0.1, 0.34)))
    show(scene, desk, 0.8, *desk.turn(yaw=-0.46))
    cue(scene, t, beat_time(scene, 5) + 15 / PACE)
    nick = chip("a nickname, not a description", cfg.GOLD).move_to(DOWN * 3.35)
    scene.play(FadeIn(nick, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, desk, drift=0.06)
