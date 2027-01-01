"""Scene 15 — The part nobody knows. A corkscrew with a hole torn in the middle. A round wave spreads smoothly, then one
look leaves a single gold dot and nothing else. A cat made of points sits up and lies curled at once in a box of light.
Three pictures stand for three answers. The i beside a corkscrew, then two ordinary waves without it. The equation
returns over its wave.
"""

from manim_scenes.wave_props import *


class Scene15Open(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15")
    clock = Clock(scene)

    # --- 0. a hole -----------------------------------------------------------------------------------------------
    torn = psi_space(scene, zoom=1.05, yaw=-0.5, pitch=0.2)
    hole = Knob(0.0)
    full = lambda x: np.clip((8.8 - np.abs(x)) / 2.4, 0, 1)                            # noqa: E731
    Corkscrew(torn, lambda x: full(x) * np.clip((np.abs(x) - hole()) / 0.7 + (hole() < 0.02), 0, 1) * np.exp(1j * (2.4 * x - 2.6 * clock())), -8.8, 8.8, height=1.45).axis.power = 0.0
    scene.play(*torn.light(1.0), run_time=0.9)
    cue(scene, t, 2.3)
    what = txt("?", 130, cfg.CHANCE)
    scene.play(hole.to(torn.stage, 1.6), FadeIn(what, rate_func=late(0.5)), *torn.turn(yaw=-0.3), run_time=1.8)
    fill_to(scene, t, 1, *torn.turn(yaw=-0.15, rate_func=linear))

    # --- 1. where did it go? -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    t1 = beat_time(scene, 1)
    pond = psi_space(scene, zoom=1.0, yaw=0.3, pitch=0.62)
    xs, zs = np.linspace(-7.5, 7.5, 270), np.linspace(-6, 6, 215)
    X, Z = np.meshgrid(xs, zs, indexing="ij")
    r = np.hypot(X, Z)
    sheet = Ripples(pond, clock, xs, zs, np.exp(4.2j * r) * np.exp(-(r / 4.4) ** 2), height=0.34, rate=3.4, power=1.1)
    reach = Knob(0.4)
    base_power = sheet.item.power
    flat = r.reshape(-1)
    sheet.item.power = lambda: base_power() * np.clip((reach() - flat) / 0.8, 0, 1)
    dissolve(scene, pond, torn, run_time=0.8, others=[FadeOut(what, rate_func=early(0.5))])
    scene.play(reach.to(pond.stage, 9.0, rate_func=linear), *pond.turn(yaw=0.45, rate_func=linear), run_time=max(t1 + 4.4 - (scene.time - t), 0.5))
    spot = np.array([2.1, 0.1, 1.2])
    boom = Flash(pond, spot, cfg.CHANCE, 0.3)
    dot = pond.add(Sparks(spot[None], cfg.CHANCE, 0.14, 1.3), presence=0.0)
    scene.play(boom.go(), pond.fade(sheet.item, 0.0, rate_func=early(0.3)), pond.fade(dot, 1.0, rate_func=early(0.2)), run_time=1.3)
    rest = txt("Where did the rest go?", cfg.FONT["title"]).move_to(DOWN * 3.1)
    cue(scene, t, t1 + 7.0)
    scene.play(FadeIn(rest), pond.fade(sheet.item, 0.13), run_time=0.9)
    fill_to(scene, t, 2, pond.fade(sheet.item, 0.0), *pond.turn(yaw=0.7, rate_func=linear))

    # --- 2. the cat ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    t2 = beat_time(scene, 2)
    den = psi_space(scene, at=(0, 0.35, 0), zoom=1.3, yaw=-0.35, pitch=0.16)
    awake, curled = cat_points(True), cat_points(False)
    sway = Knob(0.0)
    up = den.add(Motes(awake, cfg.WAVE, 6.5), presence=1.0)
    lie = den.add(Motes(curled, cfg.SIDE, 7.0), presence=0.0)
    c = np.array([[a, b, d] for a in (-2.4, 2.4) for b in (-1.38, 1.9) for d in (-1.3, 1.3)], dtype=float)
    den.add(Strand(np.array([[c[i], c[j]] for i in range(8) for j in range(i + 1, 8) if (c[i] != c[j]).sum() == 1]), cfg.MUTED, 0.7))
    atom = np.array([1.75, 1.15, 0.0])
    den.add(Sparks(atom[None], cfg.PROTON, 0.10, 1.0))
    den.add(Strand(lambda: circle3d(0.34, 0.9, 1.4 * clock()) + atom, cfg.ELECTRON, 0.6))
    dissolve(scene, den, pond, run_time=0.9, others=[FadeOut(rest, rate_func=early(0.5))])
    scene.play(*den.turn(yaw=-0.1, rate_func=linear), run_time=max(t2 + 8.9 - (scene.time - t), 0.5))
    for a, b in ((0.0, 1.0), (1.0, 0.0), (0.0, 1.0), (0.55, 0.55)):
        scene.play(den.fade(up, a), den.fade(lie, b), *den.turn(yaw=den.stage.yaw + 0.08, rate_func=linear), run_time=1.15)
    both = txt("both at once?", cfg.FONT["title"], cfg.CHANCE).move_to(DOWN * 3.1)
    cue(scene, t, t2 + 15.0)
    scene.play(FadeIn(both), run_time=0.8)
    fill_to(scene, t, 3, *den.turn(yaw=0.5, rate_func=linear))

    # --- 3. three answers ----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    t3 = beat_time(scene, 3)
    trio = psi_space(scene, at=(0, 0.35, 0), zoom=1.12, yaw=0.0, pitch=0.42)
    on = [Knob(0.0) for _ in range(3)]
    g = np.linspace(-1.7, 1.7, 105)
    GX, GZ = np.meshgrid(g, g, indexing="ij")
    gr = np.hypot(GX, GZ)
    ripple = (np.exp(7j * gr) * np.clip((1.75 - gr) / 0.6, 0, 1)).reshape(-1)

    def sea_(x, power):
        now = lambda: ripple * np.exp(-3j * clock())                                    # noqa: E731
        trio.add(Motes(lambda: np.column_stack([GX.reshape(-1) + x, 0.16 * now().real, GZ.reshape(-1)]), lambda: phase_light(now()), lambda: 7.5 * np.abs(ripple) * power()))
    sea_(-4.9, lambda: on[0]() * np.clip(1.15 - 0.5 * ((clock() * 0.45) % 2.6), 0, 1) * ((clock() * 0.45) % 2.6 < 1.3))
    trio.add(Sparks(np.array([[-4.3, 0.1, 0.5]]), cfg.CHANCE, 0.13, lambda: 1.2 * on[0]() * ((clock() * 0.45) % 2.6 >= 1.3)))
    # the same world nine times over, each with its own dot
    tiles, spots = [], []
    r9 = rng_of(151)
    for a in (-1.25, 0, 1.25):
        for b in (-1.25, 0, 1.25):
            tiles.append([[a + p * 0.52, 0, b + q * 0.52] for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))])
            spots.append([a + r9.uniform(-0.35, 0.35), 0.05, b + r9.uniform(-0.35, 0.35)])
    trio.add(Strand(np.array(tiles, dtype=float), cfg.WAVE, lambda: 0.7 * on[1](), soft=False))
    trio.add(Sparks(np.array(spots), cfg.CHANCE, 0.085, lambda: 1.1 * on[1]()))
    sea_(4.9, lambda: 0.8 * on[2]())
    trio.add(Sparks(lambda: np.array([[4.9 + 0.95 * np.cos(0.8 * clock()), 0.25, 0.95 * np.sin(1.2 * clock())]]), cfg.CHANCE, 0.13, lambda: 1.2 * on[2]()))
    dissolve(scene, trio, den, run_time=0.8, others=[FadeOut(both, rate_func=early(0.5)), on[0].to(trio.stage, 1.0)])
    names = VGroup(*[txt(w, cfg.FONT["label"]).move_to([x, -2.75, 0]) for w, x in (("the rest vanishes", -5.3), ("many worlds", 0), ("a missing piece", 5.3))])
    scene.play(FadeIn(names[0]), run_time=0.6)
    for k, when in ((1, 4.0), (2, 9.0)):
        cue(scene, t, t3 + when)
        scene.play(on[k].to(trio.stage, 1.0), FadeIn(names[k]), run_time=0.9)
    fill_to(scene, t, 4, *trio.turn(yaw=0.12, pitch=0.5, rate_func=linear))

    # --- 4. the i, still argued over -----------------------------------------------------------------------------
    beat(scene, t, 4)
    t4 = beat_time(scene, 4)
    desk = psi_space(scene, at=(1.4, 0, 0), zoom=1.0, yaw=-0.5, pitch=0.2)
    edge = lambda x: np.clip((5.6 - np.abs(x)) / 1.8, 0, 1)                            # noqa: E731
    psi = lambda x: edge(x) * np.exp(1j * (2.6 * x - 2.4 * clock()))                   # noqa: E731
    rope = Corkscrew(desk, psi, -5.6, 5.6, height=1.4)
    x = np.linspace(-5.6, 5.6, 700)
    pair = [desk.add(Strand(lambda part=part, y=y: np.column_stack([x, y + 1.0 * getattr(psi(x), part), 0 * x]), colour, lambda: 0.9 * edge(x) ** 0.5), presence=0.0)
            for part, y, colour in (("real", 1.45, cfg.WAVE), ("imag", -1.45, cfg.SIDE))]
    letter = eq("i", 190, cfg.SIDE).move_to([-6.1, 0.2, 0])
    dissolve(scene, desk, trio, run_time=0.8, others=[FadeOut(names, rate_func=early(0.5)), FadeIn(letter, rate_func=late(0.5))])
    first = txt(f"{pm.HISTORY.real_test} · One real-number model fails", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.2)
    cue(scene, t, t4 + 2.9)
    scene.play(FadeIn(first), run_time=0.7)
    second = txt("Later work · Different rules for combining systems", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.2)
    cue(scene, t, t4 + 10.0)
    scene.play(*rope.fade(0.0), *[desk.fade(p, 1.0) for p in pair], fade_through(first, second), letter.animate.set_opacity(0.18), *desk.turn(yaw=-0.1, pitch=0.05), run_time=1.5)
    scene.remove(first)
    fill_to(scene, t, 5, *desk.turn(yaw=0.05, rate_func=linear))

    # --- 5. the line again ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    home = psi_space(scene, at=(0, -1.7, 0), zoom=1.0, yaw=-0.5, pitch=0.2)
    Corkscrew(home, lambda x: full(x) * np.exp(1j * (2.4 * x - 2.6 * clock())), -8.8, 8.8, height=1.1)
    line = equation(cfg.FONT["hero"]).move_to([0, 1.7, 0])
    dissolve(scene, home, desk, run_time=0.9, others=[FadeOut(second, rate_func=early(0.5)), FadeOut(letter, rate_func=early(0.5)), FadeIn(line, rate_func=late(0.5))])
    finish(scene, t, home.stage, drift=0.3)
