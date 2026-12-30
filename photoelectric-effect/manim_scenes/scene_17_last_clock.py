"""Scene 17 — The last clock. A flash frees electrons from tungsten. For conduction electrons
the 2018 measurement is about forty attoseconds. The ruler of time returns with all three clocks: half a
year, three billionths of a second, almost nothing. The caesium of the opening comes
back in the same faint light, now drawn as photons; one electron catches one and
leaves. Then the electron itself turns into a wave, the next question. Closing card.
"""

from manim_scenes.photo_props import *

C = pm.CLOCK
VIOLET = rgb_hex(pm.VIOLET.nm)
TUNGSTEN = "#9FB0C0"


class Scene17TheLastClock(Scene):
    def construct(self) -> None:
        play_scene(self)


def electron_wave(x: float, spread: float, t: float, y: float = 0.2) -> VGroup:
    """A dot (spread = 0) that opens into a travelling packet of waves (spread = 1)."""
    s = np.linspace(-1, 1, 260)
    wide = 0.25 + 4.2 * spread
    env = np.exp(-(s / 0.42) ** 2)
    pts = np.column_stack([x + wide * s, y + 1.15 * spread * env * np.sin(2 * np.pi * (wide * s / 0.85 - 1.2 * t)), 0 * s])
    out = VGroup()
    if spread > 0.02:
        out.add(polyline(pts, cfg.ELECTRON, 16, 0.14 * spread), polyline(pts, mu.mix(cfg.ELECTRON, cfg.WHITE, 0.3), 5, min(1.0, 2 * spread)))
    if spread < 0.98:
        out.add(glowing_dots(np.array([[x, y, 0]]), cfg.ELECTRON, 0.24, 1 - spread))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "17", "The last clock")
    clock = Clock(scene)

    # --- 0. tungsten, 2018 --------------------------------------------------------------------------------------------------------
    go = Knob(0.0)                      # 0..0.4 the flash falls, then the electron leaves
    stage = Stage(at=[-3.4, -1.5, 0], zoom=1.35, yaw=0.5, pitch=0.38, distance=20, sway=0.05)
    glow = lambda: float(np.exp(-((go() - 0.42) / 0.09) ** 2))
    stage.add_body(Atoms(slab(7, 3, 7, 0.5), TUNGSTEN, 0.24, light=lambda: (cfg.UV, 0.95 * glow(), (0, 0, 0), 1.7)))
    src, hit = np.array([-1.5, 4.0, 0.3]), np.array([0.0, 0.25, 0.0])
    way = mu.unit(hit - src)
    off = np.array([0.35, 1.0, 0.2])
    gone = np.zeros((0, 3))
    stage.add_body(Packets(lambda: (src + (hit - src) * go() / 0.4)[None] if 0.01 < go() < 0.4 else gone, way, cfg.UV, length=0.8, amp=0.16, width=5))
    stage.add_body(GlowDots(lambda: (hit + off * 6.2 * (go() - 0.42))[None] if 0.42 <= go() < 0.99 else gone, radius=0.15))
    cue(scene, t, 0.9)
    show(scene, stage, 0.8)
    instant = txt("really instant?", cfg.FONT["section"], cfg.WHITE).move_to([4.1, 1.2, 0])
    cue(scene, t, 2.4)
    scene.play(FadeIn(instant), run_time=0.6)
    cue(scene, t, 4.6)
    scene.play(FadeOut(instant), run_time=0.35)
    head = VGroup(txt(str(rd.ATTO_YEAR), cfg.FONT["title"], cfg.GOLD), txt("tungsten", cfg.FONT["body"], TUNGSTEN),
                  txt("conduction electrons", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.18).move_to([4.1, 2.2, 0])
    scene.play(FadeIn(head), run_time=0.6)
    play_in(scene, t, 1, go.to(stage, 1.0, rate_func=linear), run_time=2.6)

    # --- 1. forty attoseconds -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    n = fx(C.atto * 1e18)
    value = VGroup(txt("about", cfg.FONT["small"], cfg.MUTED), boxed(txt(f"{n} attoseconds", cfg.FONT["section"], cfg.WHITE), cfg.GOLD)).arrange(DOWN, buff=0.28).move_to([4.1, 0.1, 0])
    go.value = 0.0
    scene.play(FadeIn(value, shift=UP * 0.1, rate_func=early(0.3)), go.to(stage, 1.0, rate_func=linear), run_time=2.6)
    small = eq(r"1\ \text{attosecond} = 10^{-18}\ \text{s}", cfg.FONT["small"], cfg.WHITE).move_to([4.1, -1.7, 0])
    go.value = 0.0
    scene.play(FadeIn(small, rate_func=early(0.3)), go.to(stage, 1.0, rate_func=linear), run_time=2.6)
    slow = note("extreme slow motion", [4.1, -2.7, 0])
    play_in(scene, t, 2, FadeIn(slow), run_time=0.5)

    # --- 2. the ruler again ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    ruler = TimeRuler([0, -0.4, 0])
    scene.play(FadeIn(ruler.group), run_time=0.7)
    flags = [ruler.flag(C.wave, "wave: half a year", cfg.WAVE, 1.0, side=-1.35),
             ruler.flag(C.beams, "1928: less than this", cfg.GOLD, 2.1),
             ruler.flag(C.atto, f"2018: {n} attoseconds", cfg.ELECTRON, 1.0, side=0.95)]
    for flag, at in zip(flags, (2.5, 5.0, 8.6)):
        cue(scene, t, beat_time(scene, 2) + at)
        scene.play(FadeIn(flag, shift=DOWN * 0.3), run_time=0.7)
    runner = glow_dot(flags[0].foot, cfg.WHITE, 0.16)
    scene.play(FadeIn(runner), run_time=0.3)
    play_in(scene, t, 3, runner.animate(rate_func=smooth).move_to(flags[2].foot), run_time=2.6)

    # --- 3. our metal once more ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    step = 0.52
    home = np.array([step, 0.36, 0.0])
    fly = mu.unit([0.62, 1.0, 0.25])
    gonek, catch = Knob(0.0), Knob(0.0)
    metal = Stage(at=[0, -1.35, 0], zoom=1.22, yaw=0.45, pitch=0.42, distance=20, sway=0.06)
    metal.add_body(Atoms(slab(9, 3, 9, step), cfg.CAESIUM, 0.25, light=lambda: (VIOLET, 0.9 * float(np.exp(-((catch() - 1.0) / 0.12) ** 2)), (step, 0, 0), 0.8)))
    down = mu.unit([0.42, -1.0, -0.1])
    rng = np.random.default_rng(cfg.SEED + 91)
    foot = np.column_stack([rng.uniform(-1.9, 1.9, 9), np.full(9, 0.25), rng.uniform(-1.9, 1.9, 9)])
    phase = np.arange(9) * 0.6180339887 % 1

    def faint() -> np.ndarray:
        """A few photons, far apart: faint light."""
        u = (clock() * 0.30 + phase) % 1.0
        at = foot - down * 5.0 * (1 - u)[:, None]
        return at[(u < 0.97) & (at[:, 1] < 2.7)]           # below the words
    metal.add_body(Packets(faint, down, VIOLET, length=0.6, amp=0.12))
    metal.add_body(Packets(lambda: (home - down * 5.0 * (1 - catch()))[None] if 0.02 < catch() < 0.99 else gone, down, cfg.UV, length=0.85, amp=0.17, width=6))
    lucky = metal.add_body(GlowDots(lambda: (home + fly * 4.6 * gonek())[None], radius=0.14))
    trail = metal.add_body(Curve(lambda: np.array([home + fly * 4.6 * max(gonek() - 0.45, 0), home + fly * 4.6 * gonek()]) if gonek() > 0.01 else np.zeros((0, 3)), cfg.ELECTRON, width=4, bias=TOP - 1))
    show(scene, metal, 0.9)
    lumps_word = txt("energy in lumps", cfg.FONT["body"], cfg.UV).move_to([-4.9, 2.9, 0])
    cue(scene, t, beat_time(scene, 3) + 3.6)
    scene.play(FadeIn(lumps_word), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 6.2)
    scene.play(catch.to(metal, 1.0, rate_func=linear), run_time=1.1)
    scene.play(gonek.to(metal, 1.0, rate_func=rush_from), catch.to(metal, 1.5), run_time=1.3)
    lucky.presence = trail.presence = 0.0
    answer = result_label("no saving up", cfg.GOLD, cfg.FONT["section"]).move_to([4.3, 2.9, 0])
    scene.play(FadeIn(answer, shift=UP * 0.1), run_time=0.7)
    # and again
    gonek.value = catch.value = 0.0
    lucky.presence = 1.0
    if time_left(scene, t, 4) > 2.9:
        scene.play(catch.to(metal, 1.0, rate_func=linear), run_time=1.0)
        trail.presence = 1.0
        scene.play(gonek.to(metal, 1.0, rate_func=rush_from), catch.to(metal, 1.5), run_time=1.2)
        lucky.presence = trail.presence = 0.0

    # --- 4. could a particle act like a wave? -------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    x, spread = Knob(-6.5), Knob(0.0)
    pulse = ghost(scene, lambda: electron_wave(x(), spread(), clock(), 0.4))
    word = txt("an electron", cfg.FONT["body"], cfg.ELECTRON).move_to([0, 2.8, 0])
    scene.play(pulse.fade_to(1.0), FadeIn(word), x.to(pulse, -5.2, rate_func=linear), run_time=0.8)
    scene.play(x.to(pulse, 0.0, rate_func=rush_from), run_time=3.0)
    ask = txt("could a particle act like a wave?", cfg.FONT["section"], cfg.GOLD).move_to([0, -2.4, 0])
    cue(scene, t, beat_time(scene, 4) + 4.8)
    scene.play(spread.to(pulse, 1.0), FadeIn(ask, rate_func=late(0.5)), run_time=2.0)

    # --- 5. goodbye -------------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    card = subscribe_card()
    scene.play(FadeIn(card, scale=0.95), run_time=0.9)
    finish(scene, t, fill=lambda s: [card.animate(rate_func=linear).scale(1.03)])
