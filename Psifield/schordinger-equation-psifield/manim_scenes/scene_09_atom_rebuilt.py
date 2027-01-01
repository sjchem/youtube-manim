"""Scene 09 — The atom, rebuilt. A straight corkscrew bends round a nucleus until its ends meet. It becomes a cloud
that the nucleus pulls in; beside it, a curve of energy against size shows the price of being squeezed. A dot rolls in
the curve and settles at the balance. Hydrogen then fills the frame, computed from the equation, and four higher
shapes follow, turning. One drop between two shapes sends out a red wave, and the red of glowing clouds in space.
"""

from manim_scenes.wave_props import *


class Scene09AtomRebuilt(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09")
    clock = Clock(scene)

    # --- 0. wrap it round ----------------------------------------------------------------------------------------
    ring = psi_space(scene, zoom=1.05, yaw=-0.25, pitch=0.42)
    ring.add(Sparks(np.zeros((1, 3)), cfg.PROTON, 0.24))
    R, bend = 2.35, Knob(0.02)
    s = np.linspace(-np.pi, np.pi, 700)

    def spine(q):
        w = bend()
        return np.column_stack([R / w * np.sin(w * q), 0 * q, R / w * (1 - np.cos(w * q)) - R]), np.column_stack([np.sin(w * q), 0 * q, -np.cos(w * q)])
    wave = lambda q: np.exp(1j * (4 * q - 3.0 * clock()))                              # noqa: E731

    def rope(q=s, k: float = 1.0):
        p, out = spine(q)
        w = 0.72 * k * wave(q)
        return p + np.column_stack([0 * q, w.real, 0 * q]) + out * w.imag[:, None]
    ribs = np.linspace(-np.pi, np.pi, 120)
    ring.add(Strand(rope, lambda: phase_light(wave(s)), 1.0))
    ring.add(Strand(lambda: np.stack([spine(ribs)[0], rope(ribs)], axis=1), lambda: np.repeat(phase_light(wave(ribs)), 2, axis=0), np.tile([0.10, 0.45], (120, 1)), soft=False))
    scene.play(*ring.light(1.0), run_time=0.9)
    cue(scene, t, 2.9)
    scene.play(bend.to(ring.stage, 1.0), *ring.turn(yaw=0.0, pitch=0.62), run_time=2.9)
    fill_to(scene, t, 1, *ring.turn(yaw=0.18, rate_func=linear), ring.zoom(1.12, rate_func=linear))

    # --- 1. pull and squeeze -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    t1 = beat_time(scene, 1)
    duel = psi_space(scene, at=(-3.7, 0.15, 0), zoom=1.0, yaw=0.1, pitch=0.2)
    size = Knob(3.2)
    pts, _ = pm.cloud("1s")
    hue = lambda: C_WAVE * np.cos(1.9 * clock()) ** 2 + C_SIDE * np.sin(1.9 * clock()) ** 2      # noqa: E731
    duel.add(Motes(lambda: pts * 0.43 * size(), hue, lambda: 1.1 * np.clip(size(), 0.35, 2) ** 1.1))
    duel.add(Sparks(np.zeros((1, 3)), cfg.PROTON, 0.13))
    dissolve(scene, duel, ring, run_time=1.0, others=[size.to(duel.stage, 2.7)])
    spot = lambda a, e: np.array([0.95 + 1.42 * a, -0.15 + 0.155 * e, 0.0])            # noqa: E731
    sizes = np.linspace(0.425, 4.1, 260)
    axes = VGroup(Line(spot(0, -15.5), spot(0, 14), stroke_color=cfg.MUTED, stroke_width=3), Line(spot(0, -15.5), spot(4.4, -15.5), stroke_color=cfg.MUTED, stroke_width=3))
    names = VGroup(txt("energy", cfg.FONT["small"], cfg.MUTED).move_to(spot(0, 14) + UP * 0.35), txt("size", cfg.FONT["small"], cfg.MUTED).move_to(spot(4.0, -15.5) + DOWN * 0.38))
    curve = VMobject(stroke_color=cfg.TEAL, stroke_width=8).set_points_smoothly([spot(a, e) for a, e in zip(sizes, pm.HYDROGEN.squeezed(sizes))])
    dot = glow_dot(ORIGIN, cfg.CHANCE, 0.13)
    dot.add_updater(lambda m: m.move_to(spot(size(), float(pm.HYDROGEN.squeezed(size())))))
    scene.play(Create(axes), FadeIn(names), run_time=0.8)
    scene.play(Create(curve), run_time=1.0)
    dot.update()
    scene.add(dot)
    cue(scene, t, t1 + 4.2)
    scene.play(size.to(duel.stage, 0.9), *duel.turn(yaw=0.25), run_time=2.2)
    price = txt("squeezing costs energy", cfg.FONT["label"], cfg.TEAL).move_to([4.9, 1.6, 0])
    scene.play(size.to(duel.stage, 0.45), FadeIn(price, rate_func=late(0.5)), *duel.turn(yaw=0.35), run_time=2.0)
    fill_to(scene, t, 2, *duel.turn(yaw=0.45, rate_func=linear))

    # --- 2. the balance ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    t2 = beat_time(scene, 2)
    for goal, how_long in ((1.9, 1.1), (0.68, 0.9), (1.3, 0.8), (0.9, 0.7), (1.0, 0.6)):
        scene.play(size.to(duel.stage, goal), run_time=how_long)
    balance = txt("balance", cfg.FONT["body"], cfg.CHANCE).move_to(spot(1.0, -13.6) + DOWN * 1.05 + RIGHT * 0.5)
    scene.play(FadeIn(balance), FadeOut(price), run_time=0.7)
    cue(scene, t, t2 + 8.6)
    scene.play(duel.zoom(1.25), *duel.turn(yaw=0.6), run_time=1.6)
    fill_to(scene, t, 3, *duel.turn(yaw=0.8, rate_func=linear))

    # --- 3. hydrogen ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    tour = psi_space(scene, zoom=0.75, yaw=-0.3, pitch=0.35)
    shapes = {name: orbital(tour, name, clock, size=q, turn=0.22, power=p) for name, q, p in
              (("1s", 5.4, 1.5), ("2p1", 4.0, 1.25), ("3d1", 3.9, 1.3), ("3d2", 3.9, 1.3), ("4f2", 4.3, 1.45))}
    shapes["1s"].presence = 1.0
    dot.clear_updaters()
    dissolve(scene, tour, duel, run_time=1.1, others=[FadeOut(m, rate_func=early(0.5)) for m in (axes, names, curve, dot, balance)] + [tour.zoom(0.95)])
    scale = psi_note(f"Hydrogen: about {fx(2 * pm.BOHR * 1e9, 1)} nanometres across", y=-3.35)
    cue(scene, t, beat_time(scene, 3) + 4.6)
    scene.play(FadeIn(scale), tour.zoom(1.05), *tour.turn(yaw=-0.1), run_time=1.0)
    fill_to(scene, t, 4, tour.zoom(1.18, rate_func=linear), *tour.turn(yaw=0.25, rate_func=linear))

    # --- 4. new shapes -------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    t4 = beat_time(scene, 4)
    scene.play(FadeOut(scale), tour.fade(shapes["1s"], 0.0), tour.fade(shapes["2p1"], 1.0), tour.zoom(1.0), *tour.turn(yaw=0.5, pitch=0.62), run_time=1.2)
    scene.play(*tour.turn(yaw=0.9, pitch=0.95, rate_func=linear), run_time=2.3)
    for old, new, when, yaw, pitch in (("2p1", "3d1", 3.6, 1.3, 0.30), ("3d1", "3d2", 7.2, 1.8, 0.75), ("3d2", "4f2", 10.9, 2.4, 0.35)):
        cue(scene, t, t4 + when)
        scene.play(tour.fade(shapes[old], 0.0), tour.fade(shapes[new], 1.0), *tour.turn(yaw=yaw - 0.25, pitch=pitch), run_time=1.1)
        scene.play(*tour.turn(yaw=yaw, pitch=pitch + 0.1, rate_func=linear), run_time=2.3)
    fill_to(scene, t, 5, *tour.turn(yaw=2.55, rate_func=linear))

    # --- 5. one exact red ----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    t5 = beat_time(scene, 5)
    drop = psi_space(scene, zoom=1.0, yaw=0.2, pitch=0.55)
    high, low = orbital(drop, "3d2", clock, size=3.6, turn=0.35, power=1.2, presence=1.0), orbital(drop, "2p1", clock, size=3.6 * 11 / 20, turn=0.2, power=0.8)
    gone = Knob(0.0)
    q = np.linspace(-1.7, 1.7, 300)
    way = np.array([0.92, 0.05, 0.39]) / np.linalg.norm([0.92, 0.05, 0.39])
    red = drop.add(Strand(lambda: np.outer(q + gone(), way) + np.outer(0.95 * np.exp(-(q / 0.85) ** 2) * np.cos(9 * q - 6 * clock()), [0, 1, 0]), cfg.HYDROGEN_RED,
                          lambda: 2.6 * np.exp(-(q / 1.1) ** 2)), presence=0.0)
    boom = Flash(drop, (0, 0, 0), cfg.HYDROGEN_RED, 0.32)
    dissolve(scene, drop, tour, run_time=0.9)
    cue(scene, t, t5 + 3.6)
    scene.play(drop.fade(high, 0.0), drop.fade(low, 1.0), boom.go(), run_time=1.0)
    scene.play(drop.fade(red, 1.0, rate_func=early(0.2)), gone.to(drop.stage, 9.5, rate_func=linear), *drop.turn(yaw=0.0), run_time=3.0)
    sky = deep(scene, zoom=1.0, stars=1.2, sway=0.0)
    cloud = nebula(sky, presence=1.0)
    dissolve(scene, sky, drop, run_time=1.2, others=[sky.set(cloud, "zoom", 1.06, rate_func=linear)])
    colour = txt(f"{fx(pm.HYDROGEN.line(3, 2))} nm", cfg.FONT["title"], cfg.WHITE).move_to([-5.3, 3.0, 0])
    honest = note("illustration", [5.8, -3.55, 0])
    scene.play(FadeIn(colour), FadeIn(honest), sky.set(cloud, "zoom", 1.10, rate_func=linear), run_time=0.9)
    fill_to(scene, t, 6, sky.set(cloud, "zoom", 1.36, rate_func=linear))

    # --- 6. a wave of what? --------------------------------------------------------------------------------------
    beat(scene, t, 6)
    last = psi_space(scene, zoom=1.05, yaw=-0.75, pitch=0.22)
    Corkscrew(last, lambda x: np.clip((8.6 - np.abs(x)) / 2.4, 0, 1) * np.exp(1j * (2.3 * x - 2.6 * clock())), -8.6, 8.6, height=1.45)
    dissolve(scene, last, sky, run_time=1.0, others=[FadeOut(colour, rate_func=early(0.5)), FadeOut(honest, rate_func=early(0.5))])
    what = txt("a wave of what?", cfg.FONT["title"], cfg.CHANCE).move_to(DOWN * 3.1)
    cue(scene, t, beat_time(scene, 6) + 5.9)
    scene.play(FadeIn(what, shift=UP * 0.1), *last.turn(yaw=-0.6), run_time=0.9)
    finish(scene, t, last.stage, drift=0.3)
