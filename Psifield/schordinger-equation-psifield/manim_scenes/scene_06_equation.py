"""Scene 06 — What the equation says. The line appears, large. Then one part at a time lights up while the picture
below acts it out: psi is the corkscrew (with the channel's own logo beside it); the bending part makes the curls lazy
or tight; V is a red landscape with a valley and a hill under the wave; the left side sets the wave in motion. The
symbols give way to plain words: change = bend + land. Hydrogen's colours, a crystal and a chip flash by. At the end
only the i is left.
"""

from manim_scenes.wave_props import *


class Scene06Equation(Scene):
    def construct(self) -> None:
        play_scene(self)


def dim(line: MathTex, bright: Sequence[int], low: float = 0.22) -> list[Animation]:
    return [part.animate.set_fill(opacity=1.0 if k in bright else low) for k, part in enumerate(line)]


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "06")
    clock = Clock(scene)
    ticking = Knob(0.0)
    phase = Knob(0.0)
    space = psi_space(scene, at=(0, -1.15, 0), zoom=1.0, yaw=-0.35, pitch=0.24)
    drive(space.stage, phase, ticking)
    curls, ground = Knob(7.0), Knob(0.0)
    land = lambda q: ground() * (-0.95 * np.exp(-((q + 3.2) / 1.5) ** 2) + 1.25 * np.exp(-((q - 2.9) / 1.3) ** 2))      # noqa: E731

    xs = np.linspace(-7.5, 7.5, 1100)

    def psi(q):
        # over high land the curls open out, in a valley they tighten: k ∝ √(E − V)
        k = np.sqrt(np.clip(1 - 0.62 * land(xs), 0.05, None)) * curls() * 2 * np.pi / 15
        total = np.concatenate([[0], np.cumsum((k[1:] + k[:-1]) / 2 * np.diff(xs))])
        size = np.clip((7.5 - np.abs(q)) / 2.0, 0, 1) ** 0.8
        return size * np.exp(1j * (np.interp(q, xs, total) - phase()))
    wave = Corkscrew(space, psi, -7.5, 7.5, height=1.0, samples=1200, ribs=160, power=0.9).hidden()

    gx, gz = np.linspace(-7.5, 7.5, 90), np.linspace(-1.9, 1.9, 9)

    def sheet() -> np.ndarray:
        y = -1.75 + land(gx)
        return np.stack([np.column_stack([gx, y, np.full(90, z)]) for z in gz])

    def cross() -> np.ndarray:
        q = gx[::3]
        y = -1.75 + land(q)
        return np.stack([np.column_stack([q, y, np.full(len(q), z)]) for z in (-1.9, 1.9)], axis=1)
    earth = [space.add(Strand(sheet, cfg.WALL, 0.8, soft=False), presence=0.0), space.add(Strand(cross, cfg.WALL, 0.55, soft=False), presence=0.0)]

    # --- 0. here it is -------------------------------------------------------------------------------------------
    line = equation(cfg.FONT["hero"]).move_to([0, 0.4, 0])
    scene.play(*space.light(1.0), LaggedStart(*[FadeIn(p, shift=UP * 0.12) for p in line], lag_ratio=0.10), run_time=1.8)
    cue(scene, t, 5.6)
    scene.play(line.animate.scale(0.80).move_to([0, 2.95, 0]), *wave.fade(0.55), run_time=1.3)
    fill_to(scene, t, 1, *space.turn(yaw=-0.28, rate_func=linear))

    # --- 1. psi --------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(*dim(line, (2, 5, 8)), *wave.fade(1.0), run_time=0.8)
    logo = psifield_logo(1.7).move_to([0, -3.15, 0])
    cue(scene, t, beat_time(scene, 1) + 5.3)
    scene.play(FadeIn(logo, scale=1.1), *space.turn(yaw=-0.22, rate_func=linear), run_time=0.8)
    fill_to(scene, t, 2, *space.turn(yaw=-0.12, rate_func=linear))

    # --- 2. bend -------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    t2 = beat_time(scene, 2)
    scene.play(FadeOut(logo), *dim(line, (4,)), run_time=0.7)
    cue(scene, t, t2 + 2.6)
    slow = txt("slow electron", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.2)
    scene.play(curls.to(space.stage, 3.2), FadeIn(slow), run_time=1.5)
    cue(scene, t, t2 + 6.0)
    fast = txt("fast electron", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.2)
    scene.play(curls.to(space.stage, 14.0), fade_through(slow, fast), run_time=1.6)
    scene.remove(slow)
    fill_to(scene, t, 3, *space.turn(yaw=0.05, rate_func=linear))

    # --- 3. the land ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    t3 = beat_time(scene, 3)
    scene.play(FadeOut(fast), *dim(line, (7,)), curls.to(space.stage, 8.0), *[space.fade(e, 1.0) for e in earth], run_time=1.0)
    cue(scene, t, t3 + 2.6)
    scene.play(ground.to(space.stage, 1.0), *space.turn(yaw=0.16, pitch=0.30), run_time=2.0)
    fill_to(scene, t, 4, *space.turn(yaw=0.32, rate_func=linear))

    # --- 4. what it does next ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    t4 = beat_time(scene, 4)
    scene.play(*dim(line, (0, 1)), ticking.to(space.stage, 2.6), run_time=1.0)
    plain = VGroup(txt("what it does next", cfg.FONT["body"], cfg.WHITE), eq("=", cfg.FONT["section"]), txt("how it bends", cfg.FONT["body"], cfg.TEAL),
                   eq("+", cfg.FONT["section"]), txt("the land", cfg.FONT["body"], cfg.WALL)).arrange(RIGHT, buff=0.35).move_to([0, 1.2, 0])
    cue(scene, t, t4 + 5.0)
    scene.play(*dim(line, range(9)), space.glide([0, -1.75, 0]), run_time=0.7)
    for part, when in ((plain[2], 7.1), (plain[3:], 8.6), (plain[:2], 10.6)):
        cue(scene, t, t4 + when)
        scene.play(FadeIn(part, shift=UP * 0.1), run_time=0.6)
    fill_to(scene, t, 5, *space.turn(yaw=0.45, rate_func=linear))

    # --- 5. everything ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    t5 = beat_time(scene, 5)
    gifts = psi_space(scene, at=(0, -0.55, 0), zoom=1.0, yaw=0.0, pitch=0.16)
    on = [Knob(0.0) for _ in range(3)]
    lines = [(6.56, "#FF3B30", 0.9), (4.86, "#38C9FF", -0.1), (4.34, "#5A6BFF", -0.55), (4.10, "#9A5BFF", -0.85)]
    for _, colour, dx in lines:
        gifts.add(Strand(np.array([[-4.9 + dx, -1.3, 0], [-4.9 + dx, 1.3, 0]]), colour, lambda: 1.3 * on[0]()))
    g = (np.arange(4) - 1.5) * 0.66
    lattice = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    spin = lambda: lattice @ mu.rotation_y(0.5 + 0.35 * clock()).T                    # noqa: E731
    bonds = [(i, j) for i in range(64) for j in range(i + 1, 64) if abs(np.linalg.norm(lattice[i] - lattice[j]) - 0.66) < 1e-6]
    gifts.add(Strand(lambda: np.stack([spin()[[i for i, _ in bonds]], spin()[[j for _, j in bonds]]], axis=1), cfg.MUTED, lambda: 0.5 * on[1](), soft=False))
    gifts.add(Orb(spin, "#9FC3DE", 0.13, heat=0.1, power=lambda: on[1]()))
    rng = rng_of(95)
    wires = []
    for _ in range(46):
        p = np.round(rng.uniform(-1.35, 1.35, 2) / 0.18) * 0.18
        path = [p.copy()]
        for _ in range(4):
            p = np.clip(p + np.array([[1, 0], [0, 1], [-1, 0], [0, -1]])[rng.integers(4)] * 0.18 * rng.integers(1, 6), -1.35, 1.35)
            path.append(p.copy())
        wires.append([[4.9 + a, b, 0] for a, b in path])
    wires = np.array(wires)
    gifts.add(Strand(wires, cfg.WAVE, lambda: 0.5 * on[2](), soft=False))

    def pulses() -> np.ndarray:
        s = (0.35 * clock() + np.arange(46) * 0.37) % 1 * 4
        k = np.minimum(s.astype(int), 3)
        f = (s - k)[:, None]
        return wires[np.arange(46), k] * (1 - f) + wires[np.arange(46), k + 1] * f
    gifts.add(Sparks(pulses, cfg.ELECTRON, 0.035, lambda: 0.9 * on[2]()))
    names = VGroup(*[txt(w, cfg.FONT["label"]).move_to([a, -2.75, 0]) for w, a in (("colours of atoms", -4.9), ("strength of steel", 0), ("computer chips", 4.9))])
    scene.bring_to_front(line, plain)
    dissolve(scene, gifts, space, run_time=0.8, others=[FadeOut(plain, rate_func=early(0.5))])
    for k, when in enumerate((2.3, 4.3, 5.9)):
        cue(scene, t, t5 + when)
        scene.play(on[k].to(gifts.stage, 1.0), FadeIn(names[k]), run_time=0.8)
    fill_to(scene, t, 6, *gifts.turn(yaw=0.18, rate_func=linear))

    # --- 6. the i ------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    t6 = beat_time(scene, 6)
    scene.play(*[k.to(gifts.stage, 0.0) for k in on], FadeOut(names), *dim(line, (0,), 0.15), run_time=0.9)
    big = eq("i", 260, cfg.SIDE).move_to([0, -0.6, 0])
    glow = Knob(0.0)
    gifts.add(Sparks(np.array([[0, 0, 0]]), cfg.SIDE, 0.8, lambda: glow() * (0.20 + 0.03 * np.sin(2 * clock()))))
    cue(scene, t, t6 + 2.4)
    scene.play(TransformFromCopy(line[0], big), glow.to(gifts.stage, 1.0), run_time=1.3)
    finish(scene, t, fill=lambda s: [big.animate(rate_func=linear).scale(1.12)])
