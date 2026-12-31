"""Scene 10 — A machine shop in a bulb. Millikan's portrait beside his oil drops,
hanging between two plates. Then the trouble: on a bright clean metal, stray gas
settles into a dull skin and the electrons stop. So the camera enters a glass bulb:
a wheel with sodium, potassium and lithium, and a small knife moved by a magnet from
outside. The knife peels a shaving off, the wheel turns the shining face to the light,
and electrons fly. Shave, turn, measure, again and again, for ten years.
"""

from manim_scenes.machine_props import *


class Scene10MachineShop(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10")
    clock = Clock(scene)

    # --- 0. the careful doubter ------------------------------------------------------------------------------------------------------
    face = portrait("millikan", "Robert Millikan", "", 4.2, [-3.9, 0.1, 0])
    scene.play(FadeIn(face, scale=0.94), run_time=1.0)
    oil = Stage(at=[3.7, 0.35, 0], zoom=1.05, yaw=0.40, pitch=0.24, distance=20, sway=0.08)
    for y in (-1.75, 1.75):
        oil.add_body(Drum((0, y, 0), 2.35, 0.12, cfg.BRASS, axis=UP, stripe=cfg.BRASS))
    rng = np.random.default_rng(cfg.SEED + 101)
    n = 34
    home = np.column_stack([1.8 * rng.uniform(-1, 1, n), rng.uniform(-1.35, 1.35, n), 1.2 * rng.uniform(-1, 1, n)])
    pace, lead = rng.uniform(0.05, 0.28, n), 0
    home[lead], pace[lead] = [0.2, 0.15, 0.6], 0.0

    def drops() -> np.ndarray:
        p = home.copy()
        p[:, 1] = (home[:, 1] + 1.4 - pace * clock()) % 2.8 - 1.4
        p[lead, 1] = 0.15 + 0.05 * np.sin(2.1 * clock())
        return p
    oil.add_body(GlowDots(lambda: np.delete(drops(), lead, axis=0), cfg.GOLD, radius=0.045))
    oil.add_body(GlowDots(lambda: drops()[lead][None], cfg.GOLD, radius=0.12))
    cue(scene, t, 2.4)
    show(scene, oil, 0.9)
    held = chip("a drop of oil, held by electric force", cfg.GOLD).move_to([3.7, -3.1, 0])
    scene.play(FadeIn(held), run_time=0.6)
    cue(scene, t, 9.7)
    scene.play(FadeOut(held), run_time=0.3)
    doubt = result_label("expects Einstein to be wrong", cfg.WAVE, cfg.FONT["body"]).move_to([3.7, -3.1, 0])
    play_in(scene, t, 1, FadeIn(doubt, shift=UP * 0.1), run_time=0.7)

    # --- 1. a skin -----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    skin = Knob(0.0)
    metal = Stage(at=[0, -1.85, 0], zoom=1.45, yaw=0.62, pitch=0.36, distance=20, sway=0.06)
    grid = slab(11, 2, 7, 0.52)
    metal.add_body(Atoms(grid, "#E8EDF3", 0.25, light=lambda: (cfg.UV, 0.35, (0, 0, 0), 2.0)))
    top = slab(11, 1, 7, 0.52, top=0.36) + np.array([0.0, 0.0, 0.0])
    order = rng.permutation(len(top)) / len(top)
    start_at = top + np.column_stack([rng.uniform(-2.5, 2.5, len(top)), rng.uniform(3.2, 4.6, len(top)), rng.uniform(-1.5, 1.5, len(top))])
    dirt = metal.add_body(Atoms(top, "#6B6154", 0.24))
    settle = dirt.place

    def settling(stage, R, visibility):
        u = np.clip((skin() * 1.35 - order) / 0.35, 0, 1)[:, None]
        dirt.points = start_at + (top - start_at) * u ** 0.8
        show_ = (u[:, 0] > 0.01)
        settle(stage, R, visibility)
        for cell, on in zip(dirt.cells, show_):
            if not on:
                for m in cell:
                    m.points = np.zeros((0, 3))
    dirt.place = settling
    way = mu.unit([0.55, -1.0, -0.1])
    m = 16
    spots = np.column_stack([rng.uniform(-2.0, 2.0, m), np.full(m, 0.3), rng.uniform(-1.2, 1.2, m)])
    phase = np.arange(m) * 0.6180339887 % 1
    lean = np.column_stack([rng.uniform(-0.5, 0.7, m), np.ones(m), rng.uniform(-0.3, 0.3, m)])

    def light() -> np.ndarray:
        s = (0.5 * clock() + phase) % 1.0
        return (spots - way * 5.0 * (1 - s / 0.55)[:, None])[s < 0.55]

    def free() -> np.ndarray:
        s = ((0.5 * clock() + phase) % 1.0 - 0.55) / 0.45
        on = (s > 0) & (order[:m] > skin() * 1.25 - 0.1)
        return (spots + lean * (3.6 * s)[:, None])[on]
    metal.add_body(Packets(light, way, cfg.UV, length=0.65, amp=0.11))
    metal.add_body(GlowDots(free, radius=0.08))
    show(scene, metal, 0.8)
    clean = chip("clean metal", cfg.WHITE).move_to([5.3, 2.6, 0])
    scene.play(FadeIn(clean), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 4.8)
    scene.play(FadeOut(clean), run_time=0.3)
    dull = chip("a thin skin forms", cfg.DUST).move_to([5.0, 2.6, 0])
    scene.play(skin.to(metal, 1.0, rate_func=linear), FadeIn(dull, rate_func=late(0.5)), run_time=3.4)
    play_in(scene, t, 2, *metal.turn(yaw=0.45), run_time=2.6)

    # --- 2. into the bulb ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    shop = Workshop(clock, at=[0, -0.05, 0], zoom=0.55, dull=1.0)
    stage = shop.stage
    stage.yaw = 0.95
    magnet = _magnet(shop)
    show(scene, stage, 0.7)
    scene.play(stage.zoom_to(1.06), *stage.turn(yaw=0.40), shop.turn.to(stage, 1.5), run_time=3.4)
    names = [txt(name, cfg.FONT["body"], tint) for name, tint in METALS]
    names = [stage.add_overlay(Tag(name, lambda k=k: 2.45 * shop.way(k), off)) for k, (name, off) in enumerate(zip(names, ([-0.35, 0.35, 0], [0.35, -0.1, 0], [0.45, 0.15, 0])))]
    hidden(*names)
    for k, name in enumerate(names):
        cue(scene, t, beat_time(scene, 2) + 5.0 + 0.95 * k)
        scene.play(stage.fade(name, 1.0), run_time=0.4)
    knife = chip("knife", cfg.WHITE)
    pull = chip("magnet", cfg.TEAL).move_to([5.9, -2.6, 0])
    cue(scene, t, beat_time(scene, 2) + 8.7)
    knife.move_to(stage.screen_point(shop.face + [0.4, 1.05, 0]) + np.array([0.1, 0.62, 0]))
    scene.play(*[stage.fade(name, 0.0, rate_func=early(0.3)) for name in names], shop.turn.to(stage, 3.0), FadeIn(knife), run_time=0.9)
    for body in magnet:
        body.presence = 0.0
    cue(scene, t, beat_time(scene, 2) + 10.8)
    scene.play(*[stage.fade(b, 1.0) for b in magnet], FadeIn(pull), run_time=0.7)
    play_in(scene, t, 3, FadeOut(knife, rate_func=late(0.3)), FadeOut(pull, rate_func=late(0.3)), *stage.turn(yaw=0.30), run_time=1.9)

    # --- 3. shave, turn, light ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    home_face = lambda: (shop.ARM + shop.LONG + 0.05) * LEFT
    beam_on = shop.light
    src = np.array([-6.4, 0.0, 0.0])
    violet = rgb_hex(pm.VIOLET.nm)
    stage.add_body(Beam(src, home_face(), violet, r0=0.30, r1=0.40, normal=(1, 0, 0), strength=lambda: 0.20 * beam_on()))
    k_ = np.arange(9) * 0.6180339887 % 1
    side = np.column_stack([0 * k_, rng.uniform(-0.3, 0.3, 9), rng.uniform(-0.3, 0.3, 9)])

    def rays() -> np.ndarray:
        s = (0.55 * clock() + k_) % 1.0
        return (src + side + (home_face() - src) * s[:, None])[(k_ < beam_on()) & (s < 0.96)]
    count = 22
    lean2 = np.column_stack([-np.ones(count), rng.uniform(-0.9, 0.9, count), rng.uniform(-0.5, 0.5, count)])
    k2, base = rng.uniform(0, 1, count), np.column_stack([np.zeros(count), rng.uniform(-0.35, 0.35, count), rng.uniform(-0.35, 0.35, count)])
    gate = Knob(0.0)

    def fly() -> np.ndarray:
        s = (0.75 * clock() + k2) % 1.0
        return (home_face() + base + lean2 * (1.75 * s)[:, None])[(k2 < gate()) & (gate() > 0.02)]
    stage.add_body(Packets(rays, RIGHT, violet, length=0.55, amp=0.10))
    stage.add_body(GlowDots(fly, radius=0.07))
    scene.play(stage.zoom_to(1.42), stage.glide([-1.35, 0.0, 0]), *stage.turn(yaw=-0.62, pitch=0.16), run_time=1.0)
    scene.play(shop.cut.to(stage, 1.0, rate_func=linear), shop.fresh[0].to(stage, 1.0, rate_func=lambda a: smooth(np.clip((a - 0.2) / 0.5, 0, 1))), run_time=2.6)
    fresh = chip("fresh metal", cfg.WHITE).move_to([1.7, -3.4, 0])
    scene.play(FadeIn(fresh), run_time=0.4)
    cue(scene, t, beat_time(scene, 3) + 5.4)
    shop.cut.value = 0.0
    scene.play(FadeOut(fresh, rate_func=early(0.3)), stage.zoom_to(1.12), stage.glide([0.6, 0, 0]), *stage.turn(yaw=0.42, pitch=0.20), shop.turn.to(stage, 4.5), run_time=1.6)
    cue(scene, t, beat_time(scene, 3) + 7.4)
    scene.play(beam_on.to(stage, 1.0), run_time=0.8)
    scene.play(gate.to(stage, 1.0), run_time=0.8)
    go = chip("electrons", cfg.ELECTRON).move_to([-5.4, 2.9, 0])
    play_in(scene, t, 4, FadeIn(go, rate_func=early(0.3)), *stage.turn(yaw=0.42), run_time=3.2)

    # --- 4. ten years ----------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(go), stage.zoom_to(0.80), stage.glide([0, -0.55, 0]), run_time=0.8)
    words = result_label("“a machine shop in vacuo”", cfg.GOLD).move_to([0, 3.35, 0])
    scene.play(FadeIn(words), run_time=0.6)
    years = Knob(0.0)
    pips = ghost(scene, lambda: _pips(years(), [0, -3.55, 0]))
    cue(scene, t, beat_time(scene, 4) + 2.8)
    scene.play(pips.fade_to(1.0), run_time=0.4)
    left = time_left(scene, t, 5) - 1.3
    each = left / 4
    turn = shop.turn()
    for k in range(4):                                             # shave, turn, measure, and again
        shop.cut.value = 0.0
        turn += 1.0
        scene.play(shop.cut.to(stage, 1.0, rate_func=early(0.45)), shop.turn.to(stage, turn, rate_func=late(0.45)),
                   beam_on.to(stage, 0.15, rate_func=there_and_back), *[f.to(stage, 1.0) for f in shop.fresh],
                   years.to(pips, 2.5 * (k + 1), rate_func=linear), run_time=each)
    finish(scene, t, stage, drift=0.3)


def _pips(years: float, at) -> VGroup:
    """Ten lamps, one for every year of the work."""
    out = VGroup()
    for k in range(10):
        p = np.asarray(at, dtype=float) + RIGHT * (k - 4.5) * 0.62
        f = float(np.clip(years - k, 0, 1))
        out.add(Circle(radius=0.17, stroke_color=cfg.GOLD, stroke_width=3, stroke_opacity=0.35 + 0.65 * f, fill_color=cfg.GOLD, fill_opacity=f).move_to(p))
        if f > 0.5:
            out.add(dots([p], cfg.GOLD, 0.33, 0.14 * f))
    return out


def _magnet(shop: Workshop) -> list:
    """A horseshoe magnet outside the glass; it follows the knife."""
    s = shop.stage
    lift = lambda: 1.05 - 2.0 * shop.cut()
    out = []
    for dy, tint in ((0.42, "#E0564A"), (-0.42, "#4A7BE0")):
        out.append(s.add_body(Block(lambda dy=dy: np.array([4.75, 0.5 * lift() + dy, 0]), (0.9, 0.30, 0.42), tint)))
        out.append(s.add_body(Block(lambda dy=dy: np.array([4.22, 0.5 * lift() + dy, 0]), (0.18, 0.30, 0.42), "#D5DCE4")))
    out.append(s.add_body(Block(lambda: np.array([5.30, 0.5 * lift(), 0]), (0.30, 1.14, 0.42), "#8A93A0")))
    for body in out:
        body.keep_in_frame = False
        body.presence = 0.0
    return out
