"""Scene 11 — One dot at a time. A sheet of light runs at a plate with two narrow openings, passes through both, and its
two halves cross. Then electrons land on a glass screen one by one as gold dots: a few, a hundred, a thousand, and
thousands, until stripes stand out where the wave is strong (the dots are drawn from the same computed wave, squared).
The run is then replayed from nothing, and at the end wave and stripes are seen together.
"""

from manim_scenes.wave_props import *


class Scene11OneDot(Scene):
    def construct(self) -> None:
        play_scene(self)


PLATE, TOTAL = -3.4, 16000


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11")
    clock = Clock(scene)
    m = pm.SLITS
    SCREEN = PLATE + m.far
    lab = psi_space(scene, at=(0, 0.1, 0), zoom=0.86, yaw=-0.42, pitch=0.50)

    # the wave before and behind the plate, on a floor at mid-height
    zs = np.linspace(-3.4, 3.4, 170)
    before, behind = np.linspace(PLATE - 6.0, PLATE, 150), np.linspace(PLATE, SCREEN, 230)
    k = 2 * np.pi / m.lam
    X, Z = np.meshgrid(before, zs, indexing="ij")
    flat = np.exp(1j * k * (X - PLATE)) * np.clip((X - before[0]) / 2, 0, 1) * np.clip((3.4 - np.abs(Z)) / 1.0, 0, 1)
    X, Z = np.meshgrid(behind - PLATE, zs, indexing="ij")
    two = m.behind(X, Z)
    two = two / np.percentile(np.abs(two), 97)
    coming = Ripples(lab, clock, before, zs, 0.8 * flat, height=0.17, rate=5.0, power=0.55, front=before[0])
    passed = Ripples(lab, clock, behind, zs, two, height=0.20, rate=5.0, power=0.8, front=PLATE)
    g, o = m.gap / 2, m.open / 2
    edge = 3.4
    slabs = []
    for lo, hi in ((-edge, -g - o), (-g + o, g - o), (g + o, edge)):
        slabs += wall_sheet(lab, PLATE - 0.04, PLATE + 0.04, tall=1.55, deep=(hi - lo) / 2, color=cfg.MUTED, lines=7, power=0.34, centre=(0, 0, (lo + hi) / 2))
    frame = np.array([[SCREEN, a, b] for a, b in ((-1.7, -edge), (1.7, -edge), (1.7, edge), (-1.7, edge), (-1.7, -edge))])
    lab.add(Strand(frame, cfg.MUTED, 0.45))

    # the dots, in landing order
    land = m.dots(TOTAL)
    spots = np.column_stack([np.full(TOTAL, SCREEN), land[:, 1], land[:, 0]])
    count = Knob(0.0)
    dots = lab.add(Motes(lambda: spots[:int(count())], cfg.CHANCE, lambda: 1700 / (1 + count() / 32) ** 0.84, near=1.0))

    # --- 0. two openings -----------------------------------------------------------------------------------------
    scene.play(*lab.light(1.0), run_time=0.9)
    cue(scene, t, 2.2)
    scene.play(lab.set(coming, "front", PLATE + 0.5, rate_func=linear), run_time=2.2)
    cue(scene, t, 5.6)
    scene.play(lab.set(passed, "front", SCREEN + 0.6, rate_func=linear), *lab.turn(yaw=-0.30, pitch=0.66), run_time=3.6)
    fill_to(scene, t, 1, *lab.turn(yaw=-0.15, pitch=0.85), lab.zoom(0.95))

    # --- 1. one at a time ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    t1 = beat_time(scene, 1)
    model = note("simulated detections", [-5.15, 3.40, 0], cfg.FONT["small"])
    scene.play(lab.fade(coming.item, 0.0), lab.fade(passed.item, 0.0),
               *[lab.fade(slab, 0.0) for slab in slabs], FadeIn(model, rate_func=late(0.5)),
               *lab.turn(yaw=-1.02, pitch=0.16), lab.zoom(0.95), run_time=2.0)
    for n, when in ((1, 3.5), (2, 5.4), (3, 6.4), (4, 7.4), (5, 8.3), (6, 9.1)):
        cue(scene, t, t1 + when)
        boom = Flash(lab, spots[n - 1], cfg.CHANCE, 0.11)
        count.value = n
        scene.play(boom.go(), *lab.turn(yaw=-1.02 - 0.02 * n, rate_func=linear), run_time=0.65)
    fill_to(scene, t, 2, count.to(lab.stage, 9, rate_func=linear))

    # --- 2. keep going -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    t2 = beat_time(scene, 2)
    say = lambda n: txt(f"{rd.thousands(n)} hits", cfg.FONT["section"], cfg.CHANCE).move_to(DOWN * 3.3)    # noqa: E731
    hundred, thousand, all_ = say(100), say(1000), say(TOTAL)
    scene.play(count.to(lab.stage, 100, rate_func=linear), FadeIn(hundred, rate_func=late(0.4)), run_time=1.9)
    cue(scene, t, t2 + 2.5)
    scene.play(count.to(lab.stage, 1000, rate_func=rush_into), fade_through(hundred, thousand), *lab.turn(yaw=-1.22), run_time=2.2)
    scene.remove(hundred)
    fill_to(scene, t, 3, count.to(lab.stage, TOTAL, rate_func=rush_into), *lab.turn(yaw=-1.32), fade_through(thousand, all_))
    scene.remove(thousand)

    # --- 3. stripes ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    z = np.linspace(-edge, edge, 500)
    hill = lab.add(Strand(np.column_stack([np.full(500, SCREEN), 1.85 + 0.75 * m.screen(z), z]), cfg.CHANCE, lambda: 0.9), presence=0.0)
    cue(scene, t, beat_time(scene, 3) + 2.9)
    scene.play(lab.fade(hill, 1.0), lab.zoom(1.02), *lab.turn(yaw=-1.40), run_time=1.6)
    fill_to(scene, t, 4, *lab.turn(yaw=-1.50, pitch=0.12), lab.zoom(1.06))

    # --- 4. really done ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    note_ = psi_note(f"Electron interference: Italy {pm.HISTORY.italy}, Japan {pm.HISTORY.japan}", y=-3.35)
    scene.play(lab.fade(hill, 0.0), lab.fade(dots, 0.0), FadeOut(all_), run_time=0.7)
    count.value = 0
    dots.presence = 1.0
    scene.play(FadeIn(note_), count.to(lab.stage, 14, rate_func=linear), run_time=1.4)
    fill_to(scene, t, 5, count.to(lab.stage, 9000, rate_func=lambda a: a ** 3.2), *lab.turn(yaw=-1.40, rate_func=linear))

    # --- 5. the wave knows something -----------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(note_), FadeOut(model), lab.fade(coming.item, 0.70), lab.fade(passed.item, 0.85),
               *[lab.fade(slab, 0.65) for slab in slabs],
               *lab.turn(yaw=-0.95, pitch=0.42), lab.zoom(0.88), run_time=2.6)
    finish(scene, t, fill=lambda s: [*lab.turn(yaw=-0.62, pitch=0.55), count.to(lab.stage, TOTAL, rate_func=linear)])
