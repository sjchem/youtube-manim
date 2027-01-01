"""Scene 04 — The atom that should die. The camera flies into a block of atoms and stops at one: an electron circling a
glowing nucleus. It radiates, spirals inwards (radius from the classical law) and crashes; then the whole block of
atoms goes out. A dark Sun and a dead atom stand side by side. Louis de Broglie, and a ball that becomes a wave. The
wave is bent round the nucleus: three crests fit, four fit, three and a half do not meet.
"""

from manim_scenes.wave_props import *


class Scene04Atom(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04")
    clock = Clock(scene)
    R = 2.5

    # --- 0. into the atoms ---------------------------------------------------------------------------------------
    block = psi_space(scene, zoom=0.55, yaw=-0.5, pitch=0.3, distance=18)
    life = Knob(1.0)
    spots = atom_block(5, 3.1)
    tilts = [mu.rotation_about(mu.unit(v), a) for v, a in zip(rng_of(81).normal(size=(len(spots), 3)), rng_of(82).uniform(0, 3, len(spots)))]
    ring = circle3d(0.95, samples=49)
    rings = np.stack([ring @ m.T + p for m, p in zip(tilts, spots)])
    start_angle = rng_of(83).uniform(0, 6.28, len(spots))

    def electrons() -> np.ndarray:
        a = start_angle + 3.2 * clock()
        p = np.column_stack([np.cos(a), 0 * a, np.sin(a)]) * 0.95 * life()
        return np.einsum("nij,nj->ni", np.array(tilts), p) + spots
    block.add(Strand(rings, cfg.WAVE, lambda: 0.50 * life(), soft=False, fade_depth=0.12))
    block.add(Motes(np.repeat(spots, 24, axis=0) + rng_of(84).normal(0, 0.05, (24 * len(spots), 3)), cfg.PROTON, lambda: 20.0 * (0.15 + 0.85 * life())))
    block.add(Motes(lambda: np.repeat(electrons(), 10, axis=0) + 0.02 * np.tile(rng_of(85).normal(size=(10, 3)), (len(spots), 1)), cfg.ELECTRON, lambda: 30.0 * life()))
    scene.play(*block.light(1.0), block.zoom(0.68, rate_func=linear), run_time=1.0)
    fill_to(scene, t, 1, block.zoom(2.2, rate_func=rush_into), *block.turn(yaw=0.1))

    # --- 1. a tiny solar system ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    atom = psi_space(scene, zoom=1.25, yaw=0.2, pitch=0.45)
    fall, omega = Knob(0.0), Knob(1.9)
    angle = Knob(0.0)
    drive(atom.stage, angle, omega)
    orbit = lambda: R * float(pm.ATOM.radius(fall()))                                # noqa: E731
    atom.add(Sparks(np.zeros((1, 3)), cfg.PROTON, 0.22, 1.0))
    track = atom.add(Strand(circle3d(R), cfg.WAVE, 0.35))

    def tail() -> np.ndarray:
        a = angle() - np.linspace(0, 2.0, 70)
        return orbit() * np.column_stack([np.cos(a), 0 * a, np.sin(a)])
    atom.add(Strand(tail, cfg.ELECTRON, lambda: np.linspace(1.5, 0, 70)))
    electron = atom.add(Sparks(lambda: orbit() * np.array([[np.cos(angle()), 0, np.sin(angle())]]), cfg.ELECTRON, 0.17, 1.2))
    dissolve(scene, atom, block, run_time=0.9)
    fill_to(scene, t, 2, *atom.turn(yaw=0.7, pitch=0.6), atom.zoom(1.35))

    # --- 2. it gives off light, and falls ------------------------------------------------------------------------
    beat(scene, t, 2)
    loops = np.linspace(0, 2 * np.pi, 101)

    def light_rings() -> np.ndarray:
        s = ((clock() * 0.9 + np.arange(7) / 7) % 1)[:, None]
        q = orbit() + s * 6.0
        return np.stack([q * np.cos(loops), 0 * q * loops, q * np.sin(loops)], -1)
    rays = atom.add(Strand(light_rings, cfg.CHANCE, lambda: np.repeat(0.5 * (1 - (clock() * 0.9 + np.arange(7) / 7) % 1)[:, None] ** 1.5, 101, 1)), presence=0.0)
    scene.play(atom.fade(rays, 1.0), *atom.turn(yaw=0.85), run_time=1.6)
    boom = Flash(atom, (0, 0, 0), "#DFF6FF", 0.5)
    left = time_left(scene, t, 3)
    scene.play(fall.to(atom.stage, 0.9999, rate_func=linear), omega.to(atom.stage, 17, rate_func=rush_into), atom.fade(track, 0.15), atom.zoom(1.6), run_time=max(left - 1.3, 0.5))
    electron.presence = 0.0
    play_in(scene, t, 3, boom.go(), atom.fade(rays, 0.0, rate_func=early(0.5)), run_time=1.2)

    # --- 3. every atom -------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    chip_ = psi_note(f"A classical atom lasts about {fx(pm.ATOM.lifetime * 1e12)} trillionths of a second")
    world = psi_space(scene, zoom=0.66, yaw=0.5, pitch=0.25, distance=18)
    world.picture.items += block.picture.items[1:]
    dissolve(scene, world, atom, run_time=0.8, others=[FadeIn(chip_)])
    cue(scene, t, beat_time(scene, 3) + 4.0)
    scene.play(life.to(world.stage, 0.0, rate_func=rush_into), *world.turn(yaw=0.7), run_time=1.5)
    fill_to(scene, t, 4, world.zoom(0.6, rate_func=linear))

    # --- 4. two broken things ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    both = deep(scene, zoom=1.0, yaw=0.0, pitch=0.12, stars=0.8)
    SunBall(both, clock, centre=(3.7, 0.2, 0), radius=1.7, heat=0.08, corona=0.4)
    spot = np.array([-3.7, 0.2, 0])
    both.add(Sparks(spot[None], cfg.PROTON, 0.20, 0.8))
    turn = lambda: (clock() * 0.34) % 1                                               # noqa: E731
    coil = lambda: np.column_stack([pm.ATOM.path(turn(), turns=4), np.zeros(900)])[:, [0, 2, 1]] * 1.75 @ mu.rotation_x(0.7).T + spot   # noqa: E731
    both.add(Strand(coil, cfg.ELECTRON, lambda: np.linspace(0.02, 0.8, 900)))
    both.add(Sparks(lambda: coil()[-1:], cfg.ELECTRON, 0.11))
    dissolve(scene, both, world, run_time=0.9, others=[FadeOut(chip_, rate_func=early(0.5))])
    labels = VGroup(txt("shouldn't last", cfg.FONT["body"]).move_to([-3.7, -2.55, 0]), txt("shouldn't shine", cfg.FONT["body"]).move_to([3.7, -2.55, 0]))
    cue(scene, t, beat_time(scene, 4) + 1.9)
    scene.play(FadeIn(labels[0]), run_time=0.6)
    scene.play(FadeIn(labels[1]), run_time=0.6)
    fill_to(scene, t, 5, *both.turn(yaw=0.12), both.zoom(1.06))

    # --- 5. de Broglie -------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    idea = psi_space(scene, at=(2.6, 0, 0), zoom=1.0, yaw=-0.12, pitch=0.1)
    spread = Knob(0.12)
    flying = Corkscrew(idea, lambda x: np.exp(-(x / (2.3 * spread())) ** 2) * np.exp(1j * (4.2 * x - 4 * clock())), -5, 5, height=1.15, lift=0.0).hidden()
    flying.axis.power = 0.05
    ball = idea.add(Orb(np.zeros((1, 3)), cfg.ELECTRON, 0.42))
    face = portrait("de_broglie", "Louis de Broglie", pm.HISTORY.de_broglie, 4.2).move_to([-4.9, 0.3, 0])
    dissolve(scene, idea, both, run_time=0.8, others=[FadeOut(labels, rate_func=early(0.5))])
    scene.play(FadeIn(face), run_time=0.9)
    cue(scene, t, beat_time(scene, 5) + 9.0)
    scene.play(idea.fade(ball, 0.0), *flying.fade(1.0), spread.to(idea.stage, 1.0), run_time=2.2)
    fill_to(scene, t, 6, *idea.turn(yaw=0.1))

    # --- 6. only some waves fit ----------------------------------------------------------------------------------
    beat(scene, t, 6)
    last = psi_space(scene, zoom=1.3, yaw=0.1, pitch=0.62)
    crests = Knob(3.0)
    last.add(Sparks(np.zeros((1, 3)), cfg.PROTON, 0.24))
    last.add(Strand(circle3d(2.3), cfg.MUTED, 0.15))
    phi = np.linspace(0, 2 * np.pi, 500)

    def bent(scale: float = 1.0) -> np.ndarray:
        h = 0.62 * scale * np.cos(crests() * phi - 2.4 * clock())
        return np.column_stack([2.3 * np.cos(phi), h, 2.3 * np.sin(phi)])
    miss = lambda: pm.ring_gap(crests())                                              # noqa: E731
    last.add(Strand(bent, lambda: C_WAVE * (1 - miss()) + C_WALL * miss(), 1.0))
    last.add(Strand(lambda: np.stack([bent(0)[::6], bent()[::6]], axis=1), cfg.WAVE, 0.25, soft=False))
    ends = last.add(Sparks(lambda: bent()[[0, -1]], cfg.WALL, 0.10, lambda: 1.2 * miss()))
    del ends
    dissolve(scene, last, idea, run_time=0.7, others=[FadeOut(face, rate_func=early(0.5))])
    t6 = beat_time(scene, 6)
    label = txt("3 waves", cfg.FONT["section"], cfg.WAVE).move_to(DOWN * 3.2)
    cue(scene, t, t6 + 4.8)
    scene.play(FadeIn(label), *last.turn(yaw=0.25), run_time=0.6)
    for n, words_, colour, when in ((4.0, "4 waves", cfg.WAVE, 6.2), (3.5, "3½ waves don't meet", cfg.WALL, 7.4), (4.0, "4 waves", cfg.WAVE, 10.6)):
        cue(scene, t, t6 + when)
        new = txt(words_, cfg.FONT["section"], colour).move_to(DOWN * 3.2)
        scene.play(crests.to(last.stage, n), fade_through(label, new), run_time=0.9)
        scene.remove(label)
        label = new
    finish(scene, t, last.stage, drift=0.3)
