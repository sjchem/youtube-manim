"""Scene 14 — Switching on the Sun. Stars and two names. Two protons on their hill of wire: one climbs, turns back, and
becomes a wave whose tail reaches into the hill. One gold point among thousands stands for one chance in six million.
Pairs meet and fall apart until one proton turns into a neutron. Flashes go off all over the core, and the dark Sun
blazes up. Two people walk under the stars. Last, a litre of the Sun's core beside a litre of you.
"""

from manim_scenes.wave_props import *


class Scene14SunOn(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14")
    clock = Clock(scene)

    # --- 0. up into the stars ------------------------------------------------------------------------------------
    sky = deep(scene, zoom=1.0, yaw=0.0, pitch=0.0, stars=0)
    starfield(sky, 2600, power=2.6, seed=14)
    names = VGroup(txt(str(pm.HISTORY.stars), cfg.FONT["title"], cfg.GOLD), txt("Robert Atkinson", cfg.FONT["section"]), txt("Fritz Houtermans", cfg.FONT["section"])).arrange(DOWN, buff=0.35)
    scene.play(*sky.light(1.0), *sky.turn(yaw=0.25, pitch=-0.15, rate_func=linear), run_time=1.0)
    scene.play(FadeIn(names, shift=UP * 0.1), *sky.turn(yaw=0.5, pitch=-0.3, rate_func=linear), run_time=1.0)
    fill_to(scene, t, 1, *sky.turn(yaw=2.0, pitch=-1.1, rate_func=linear))

    # --- 1. the hill again ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    t1 = beat_time(scene, 1)
    hillside = psi_space(scene, at=(0.6, 0.2, 0), zoom=1.05, yaw=0.25, pitch=0.30)
    hill = Hills(hillside, scale=2.0, top=4.6, base=-2.3)
    TURN = LeakingWave.TURN
    hillside.add(Orb(np.array([[0, hill.base + 0.3, 0]]), cfg.PROTON, 0.30, heat=0.4))
    far = Knob(7.0)
    other = hillside.add(Orb(lambda: hill.on(far(), np.pi, 0.30)[None], cfg.PROTON, 0.30, heat=0.4))
    dissolve(scene, hillside, sky, run_time=0.9, others=[FadeOut(names, rate_func=early(0.5))])
    cue(scene, t, t1 + 2.2)
    scene.play(far.to(hillside.stage, TURN, rate_func=rush_from), *hillside.turn(yaw=0.1), run_time=2.6)
    scene.play(far.to(hillside.stage, 7.0, rate_func=rush_into), *hillside.turn(yaw=0.0), run_time=2.4)

    wave = LeakingWave(hillside, clock, hill).rope.hidden()
    cue(scene, t, t1 + 8.9)
    scene.play(hillside.fade(other, 0.0), *wave.fade(1.0), run_time=1.3)
    fill_to(scene, t, 2, hillside.zoom(1.43), hillside.glide([1.25, -0.05, 0]), *hillside.turn(yaw=0.12, pitch=0.22))

    # --- 2. one in six million -----------------------------------------------------------------------------------
    beat(scene, t, 2)
    t2 = beat_time(scene, 2)
    odds = psi_space(scene, zoom=9.0, yaw=0.2, pitch=0.2, distance=30)
    many = rng_of(141).uniform(-1, 1, (16000, 3)) * np.array([13, 8, 9])
    odds.add(Motes(many, cfg.PROTON, 6.5, near=1.2))
    odds.add(Sparks(np.zeros((1, 3)), cfg.CHANCE, lambda: 0.12 / odds.stage.zoom ** 0.8, 1.6))
    dissolve(scene, odds, hillside, run_time=0.9)
    text = VGroup(
        txt(f"About 1 in {fx(1 / pm.SUN.leak() / 1e6)} million", cfg.FONT["title"], cfg.CHANCE),
        txt("tunnelling chance for a typical pair", cfg.FONT["label"], cfg.WHITE),
    ).arrange(DOWN, buff=0.25).move_to(DOWN * 2.85)
    scene.play(odds.zoom(0.95), *odds.turn(yaw=0.6), run_time=4.6)
    cue(scene, t, t2 + 5.6)
    scene.play(FadeIn(text), *odds.turn(yaw=0.65, rate_func=linear), run_time=0.7)
    scene.play(*odds.turn(yaw=0.85, rate_func=linear), run_time=max(t2 + 8.6 - (scene.time - t), 0.3))
    core = deep(scene, zoom=0.72, yaw=0.0, pitch=0.1, stars=0, distance=18)
    hot_fog(core, clock, presence=0.65)
    core_sea(core, clock, presence=1.0, count=150, speed=2.8)
    dissolve(scene, core, odds, run_time=0.9, others=[FadeOut(text, rate_func=early(0.5))])
    fill_to(scene, t, 3, core.zoom(0.95, rate_func=linear), *core.turn(yaw=0.4, rate_func=linear))

    # --- 3. most pairs fall apart --------------------------------------------------------------------------------
    beat(scene, t, 3)
    t3 = beat_time(scene, 3)
    pair = deep(scene, zoom=1.4, yaw=0.15, pitch=0.15, stars=0)
    hot_fog(pair, clock, presence=0.3, seed=9)
    gap, changed = Knob(9.0), Knob(0.0)
    body = lambda: np.array([[-gap() / 2, 0, 0], [gap() / 2, 0, 0]]) @ mu.rotation_z(0.25 + 0.5 * clock()).T     # noqa: E731
    grey = rgb("#C9D3E6")
    pair.add(Orb(body, lambda: np.stack([C_PROTON, C_PROTON * (1 - changed()) + grey * changed()]), 0.52, heat=0.35))
    dissolve(scene, pair, core, run_time=0.7, others=[gap.to(pair.stage, 0.98, rate_func=linear)])
    scene.play(gap.to(pair.stage, 0.92), run_time=0.7)
    scene.play(gap.to(pair.stage, 10.0, rate_func=rush_into), run_time=0.9)
    gap.value = 9.0
    scene.play(gap.to(pair.stage, 0.92, rate_func=linear), run_time=0.9)
    cue(scene, t, t3 + 5.0)
    out = Knob(0.0)
    bits = pair.add(Sparks(lambda: np.array([[1.0, 0.5, 0.2], [-0.7, 1.0, -0.1]]) * out() * 6, "#DFF0FF", 0.10, lambda: 1.2 * (out() > 0.01) * (1 - out())))
    del bits
    label = txt("one becomes a neutron", cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.1)
    scene.play(changed.to(pair.stage, 1.0), out.to(pair.stage, 1.0, rate_func=rush_from), FadeIn(label), run_time=1.5)
    ages = txt("billions of years", cfg.FONT["title"], cfg.CHANCE).move_to(DOWN * 3.1)
    cue(scene, t, t3 + 9.4)
    scene.play(fade_through(label, ages), pair.zoom(1.55), run_time=0.9)
    scene.remove(label)
    fill_to(scene, t, 4, *pair.turn(yaw=0.5, rate_func=linear))

    # --- 4. somebody's turn --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    turn_ = deep(scene, zoom=1.0, yaw=0.3, pitch=0.1, stars=0, distance=18)
    hot_fog(turn_, clock, presence=0.6)
    core_sea(turn_, clock, presence=1.0, count=145, speed=2.4)
    few = sparkle(turn_, clock, 7, presence=0.0, every=5.0, radius=0.42)
    lots = sparkle(turn_, clock, 50, presence=0.0, every=6.0, seed=16, half=(10, 6, 8))
    dissolve(scene, turn_, pair, run_time=0.9, others=[FadeOut(ages, rate_func=early(0.5)), turn_.fade(few, 1.0)])
    scene.play(turn_.zoom(0.8, rate_func=linear), *turn_.turn(yaw=0.0, rate_func=linear), run_time=3.2)
    fill_to(scene, t, 5, turn_.fade(lots, 1.0), turn_.zoom(0.55), *turn_.turn(yaw=-0.4))

    # --- 5. the Sun shines ---------------------------------------------------------------------------------------
    beat(scene, t, 5)
    t5 = beat_time(scene, 5)
    day = deep(scene, zoom=2.6, yaw=-0.2, pitch=0.12, stars=1.0)
    sun = SunBall(day, clock, heat=0.02, corona=0.3)
    dissolve(scene, day, turn_, run_time=1.3, others=[day.zoom(1.5)])
    scene.play(day.set(sun, "heat", 1.15, rate_func=rush_into), day.set(sun, "corona", 1.7, rate_func=rush_into), day.zoom(1.0), run_time=2.4)
    burn = psi_note(f"About {fx(round(pm.SUN.burn, -2))} million tonnes of hydrogen a second", y=-3.35)
    scene.play(FadeIn(burn), day.zoom(0.98, rate_func=linear), run_time=0.8)
    fill_to(scene, t, 6, day.zoom(0.9, rate_func=linear), *day.turn(yaw=0.15, rate_func=linear))
    del t5

    # --- 6. a walk at night --------------------------------------------------------------------------------------
    beat(scene, t, 6)
    t6 = beat_time(scene, 6)
    night = deep(scene, zoom=1.0, stars=0, sway=0.0)
    glow = Plate(lambda canvas, view, level: canvas.light.__iadd__((np.linspace(0, 1, canvas.h, dtype=np.float32)[:, None, None] ** 2.5 * np.array([0.035, 0.075, 0.17], dtype=np.float32)) * level))
    night.add(glow)
    dim_, bright = starfield(night, 1800, power=1.4, seed=17), starfield(night, 1500, power=3.4, seed=18, presence=0.0)
    del dim_
    line = lambda x: -2.35 + 0.28 * np.sin(0.33 * x + 0.6) + 0.10 * np.sin(0.9 * x)    # noqa: E731
    xs = np.linspace(-9.2, 9.2, 60)
    ground = VMobject(stroke_color="#5B7296", stroke_width=2, stroke_opacity=0.6, fill_color="#04060B", fill_opacity=1)
    ground.set_points_as_corners([[a, line(a), 0] for a in xs] + [[9.2, -5.2, 0], [-9.2, -5.2, 0], [-9.2, line(-9.2), 0]])
    along = Knob(-5.0)
    people = VGroup()
    for off, tall, phase, coat in ((0.0, 1.55, 0.0, 1.0), (0.85, 1.42, 1.1, 1.25)):
        w = Walker(clock, tall, 4.2, phase, coat)
        w.add_updater(lambda m, off=off, tall=tall: m.shift(np.array([along() + off, line(along() + off) + 0.10, 0]) - (m[1].get_bottom() - UP * 0.55 * tall / 1.75)))
        w.update()
        people.add(w)
    dissolve(scene, night, day, run_time=1.1, others=[FadeOut(burn, rate_func=early(0.5)), FadeIn(ground), FadeIn(people)])
    scene.play(along.to(night.stage, -2.6, rate_func=linear), run_time=t6 + 7.4 - (scene.time - t))
    scene.play(along.to(night.stage, -1.8, rate_func=linear), night.fade(bright, 1.0), run_time=2.6)
    quote = VGroup(txt("“Since yesterday,", cfg.FONT["section"]), txt("I've known why they shine.”", cfg.FONT["section"])).arrange(DOWN, buff=0.25).move_to([0, 2.3, 0])
    credit = note("as Houtermans told the story").next_to(quote, DOWN, buff=0.35)
    scene.play(along.to(night.stage, -0.55, rate_func=linear), run_time=max(t6 + 14.0 - (scene.time - t), 0.3))
    scene.play(FadeIn(quote), FadeIn(credit), along.to(night.stage, -0.3, rate_func=linear), run_time=0.9)
    fill_to(scene, t, 7, along.to(night.stage, 0.6, rate_func=linear))

    # --- 7. a litre of each --------------------------------------------------------------------------------------
    beat(scene, t, 7)
    t7 = beat_time(scene, 7)
    for w in people:
        w.clear_updaters()
        w.legs.clear_updaters()
    scale = psi_space(scene, at=(0, 0.45, 0), zoom=1.0, yaw=0.0, pitch=0.24)
    suns, mine = pm.SUN.core_power / 1000, pm.SUN.body_power / pm.SUN.body_volume / 1000        # watts per litre
    rng = rng_of(142)
    corner = np.array([[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], dtype=float) * 1.15
    edges = np.array([[corner[i], corner[j]] for i in range(8) for j in range(i + 1, 8) if (corner[i] != corner[j]).sum() == 1])
    spin = lambda: mu.rotation_y(0.4 + 0.25 * clock()).T                               # noqa: E731
    for x, watts, colour in ((-3.7, suns, "#FF8A3C"), (3.7, mine, "#FF6F7D")):
        c = np.array([x, 0, 0])
        mist = rng.uniform(-1.15, 1.15, (26000, 3))
        scale.add(Motes(lambda c=c, mist=mist: mist @ spin() + c, colour, 4.8 * watts / mine))
        scale.add(Strand(lambda c=c: edges @ spin() + c, cfg.MUTED, 0.72))
    dissolve(scene, scale, night, run_time=0.9, others=[FadeOut(m, rate_func=early(0.5)) for m in (ground, people, quote, credit)])
    left = VGroup(txt("1 litre of Sun's core", cfg.FONT["label"]), txt(f"{fx(suns, 1)} watts", cfg.FONT["section"], cfg.CHANCE)).arrange(DOWN, buff=0.25).move_to([-3.7, -2.75, 0])
    right = VGroup(txt("1 litre of you", cfg.FONT["label"]), txt(f"{fx(mine, 1)} watts", cfg.FONT["section"], cfg.CHANCE)).arrange(DOWN, buff=0.25).move_to([3.7, -2.75, 0])
    cue(scene, t, t7 + 4.0)
    scene.play(FadeIn(left), run_time=0.7)
    cue(scene, t, t7 + 6.4)
    scene.play(FadeIn(right), run_time=0.7)
    finish(scene, t, scale.stage, drift=0.2)
