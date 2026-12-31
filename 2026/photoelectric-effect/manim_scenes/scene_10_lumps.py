"""Scene 10 — Light comes in lumps. Einstein's portrait, 1905. A smooth violet wave
breaks up into photons. Three photons, red, green and violet, stand beside bars
of their energy, and E = hν is written. Then two copies of the metal: the wave
lifts all 81 columns a little; one photon lifts a single column straight through
the coral sheet, and its electron flies off, the lesson's answer. Finally red
photons rain down: column after column jumps to 1.91 eV, falls short and drains.
"""

from manim_scenes.photo_props import *

RED, GREEN, VIO = pm.RED, pm.GREEN, pm.VIOLET
F = pm.FIELD


class Scene10LightInLumps(Scene):
    def construct(self) -> None:
        play_scene(self)


def lumps(t: float, mix: float, y: float = 0.1) -> VGroup:
    """A long wave (mix = 0) that gathers into separate packets (mix = 1), moving right."""
    xs = np.linspace(-1.9, 7.0, 420)
    gap = 1.75
    u = ((xs - 1.1 * t) / gap) % 1.0
    env = (1 - mix) + mix * np.exp(-((u - 0.5) / 0.13) ** 2)
    edge = np.clip((xs + 1.9) / 0.8, 0, 1) * np.clip((7.0 - xs) / 0.8, 0, 1)
    ys = y + 0.62 * env * edge * np.sin(2 * np.pi * (xs - 1.1 * t) / 0.36)
    pts = np.column_stack([xs, ys, 0 * xs])
    hue = rgb_hex(VIO.nm)
    return VGroup(polyline(pts, hue, 13, 0.14), polyline(pts, mu.mix(hue, cfg.WHITE, 0.25), 4))


def photon_icon(light: pm.Light, at) -> VGroup:
    """One wave packet; its wavelength on screen is in proportion to the light's."""
    at = np.asarray(at, dtype=float)
    s = np.linspace(-1, 1, 160)
    pts = np.column_stack([at[0] + 0.95 * s, at[1] + 0.36 * np.exp(-(s / 0.45) ** 2) * np.sin(2 * np.pi * 0.95 * s / (0.30 * light.nm / VIO.nm)), 0 * s])
    hue = rgb_hex(light.nm)
    return VGroup(polyline(pts, hue, 13, 0.16), polyline(pts, mu.mix(hue, cfg.WHITE, 0.2), 4.5))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "Light comes in lumps")
    clock = Clock(scene)

    # --- 0. a clerk in a patent office ----------------------------------------------------------------------------------------
    face = portrait("einstein", "Albert Einstein", "photo: 1947", 3.1, [-4.9, 0.0, 0])
    year = txt("1905", 110, cfg.GOLD).move_to([2.4, 0.4, 0])
    cue(scene, t, 0.9)
    scene.play(FadeIn(year), run_time=0.8)
    cue(scene, t, 5.6)
    scene.play(FadeIn(face), run_time=1.0)

    # --- 1. smooth, or in lumps? ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    mix = Knob(0.0)
    ray = ghost(scene, lambda: lumps(clock(), mix()))
    scene.play(FadeOut(year), run_time=0.4)
    smooth_name = txt("smooth?", cfg.FONT["section"], cfg.WAVE).move_to([2.55, -1.6, 0])
    scene.play(ray.fade_to(1.0), FadeIn(smooth_name), run_time=0.8)
    cue(scene, t, beat_time(scene, 1) + 2.9)
    scene.play(FadeOut(smooth_name), mix.to(ray, 1.0), run_time=1.8)
    photon = txt("photons", cfg.FONT["title"], cfg.UV).move_to([2.55, -1.6, 0])
    cue(scene, t, beat_time(scene, 1) + 6.6)
    scene.play(FadeIn(photon), run_time=0.7)

    # --- 2. the colour decides -----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    rows = VGroup()
    x0, unit = -1.2, 1.75
    for k, light in enumerate((RED, GREEN, VIO)):
        y = 2.0 - 1.35 * k
        icon = photon_icon(light, [-5.4, y, 0])
        bar = Rectangle(width=unit * light.photon, height=0.62, stroke_width=0, fill_color=rgb_hex(light.nm), fill_opacity=0.95).move_to([x0 + unit * light.photon / 2, y, 0])
        nm = txt(f"{fx(light.nm)} nm", cfg.FONT["small"], cfg.MUTED).move_to([-2.9, y, 0])
        ev = txt(f"{fx(light.photon, 2)} eV", cfg.FONT["body"], cfg.WHITE).next_to(bar, RIGHT, buff=0.3)
        rows.add(VGroup(icon, nm, bar, ev))
    starts = (4.0, 5.6, 6.8)
    for row, at in zip(rows, starts):
        cue(scene, t, beat_time(scene, 2) + at)
        scene.play(FadeIn(row[0]), FadeIn(row[1]), GrowFromEdge(row[2], LEFT), FadeIn(row[3], rate_func=late(0.4)), run_time=1.0)
    law = boxed(paint(eq(["E", "=", "h", r"\nu"], cfg.FONT["title"]), {0: cfg.GOLD, 3: cfg.CYAN}), cfg.GOLD).move_to([0, -2.7, 0])
    cue(scene, t, beat_time(scene, 2) + 9.6)
    scene.play(FadeIn(law, shift=UP * 0.1), run_time=0.8)

    # --- 3. everybody a little, or one everything ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    share, jump, fly, dive = Knob(0.0), Knob(0.0), Knob(0.0), Knob(0.0)
    hue = rgb_hex(VIO.nm)
    left = Stage(at=[-3.95, -1.62, 0], zoom=0.93, yaw=0.5, pitch=0.36, distance=22, sway=0.05)
    right = Stage(at=[3.95, -1.62, 0], zoom=0.93, yaw=0.5, pitch=0.36, distance=22, sway=0.05)
    wave_field = left.add_body(EnergyField(lambda: F.wave(share()), pm.CAESIUM.phi, hue))
    left.add_body(WaveSheet(clock, hue, F.n / 2 * wave_field.step, top=3.9, floor=lambda: 0.05 + share() * pm.CAESIUM.phi * wave_field.unit_y))
    lump_field = right.add_body(EnergyField(lambda: F.photon(VIO.nm, jump()), pm.CAESIUM.phi, hue))
    cell = lump_field.top(*F.lucky, 0.0)
    way = np.array([-0.35, -1.0, 0.0])
    right.add_body(Packets(lambda: (cell - way * 4.6 * (1 - dive()))[None] if 0 < dive() < 0.995 else np.zeros((0, 3)), way, hue, length=0.8, amp=0.15, width=5))
    peak = lump_field.top(*F.lucky, pm.CAESIUM.phi)
    out = mu.unit([0.5, 1.0, 0.1])
    right.add_body(GlowDots(lambda: (peak + out * 3.4 * fly())[None] if 0 < fly() < 0.999 else np.zeros((0, 3)), radius=0.17))
    names = VGroup(txt("wave", cfg.FONT["section"], cfg.WAVE).move_to([-3.95, 3.3, 0]), txt("photon", cfg.FONT["section"], cfg.UV).move_to([3.95, 3.3, 0]))
    for s in (left, right):
        s.presence = 0.0
        scene.add(s)
    scene.play(left.fade(left, 1.0), right.fade(right, 1.0), FadeIn(names), run_time=0.8)
    scene.play(share.to(left, 0.22, rate_func=linear), run_time=3.6)
    cue(scene, t, beat_time(scene, 3) + 6.0)
    scene.play(dive.to(right, 1.0, rate_func=linear), share.to(left, 0.27, rate_func=linear), run_time=1.0)
    scene.play(jump.to(right, 1.0, rate_func=rush_from), share.to(left, 0.29, rate_func=linear), run_time=0.45)
    scene.play(fly.to(right, 1.0, rate_func=linear), jump.to(right, 0.0, rate_func=late(0.5)), share.to(left, 0.33, rate_func=linear), run_time=1.6)
    a = txt("all a little", cfg.FONT["body"], cfg.WAVE).move_to([-3.95, -3.35, 0])
    b = txt("one gets everything", cfg.FONT["body"], cfg.WHITE).move_to([3.95, -3.35, 0])
    scene.play(FadeIn(a), FadeIn(b), run_time=0.6)

    def again(upto: int) -> None:
        """Another photon, another electron, while the wave still saves up."""
        while time_left(scene, t, upto) > 2.9:
            dive.value = fly.value = jump.value = 0.0
            s = share()
            scene.play(dive.to(right, 1.0, rate_func=linear), share.to(left, min(s + 0.03, 0.8), rate_func=linear), run_time=0.8)
            scene.play(jump.to(right, 1.0, rate_func=rush_from), run_time=0.35)
            scene.play(fly.to(right, 1.0, rate_func=linear), jump.to(right, 0.0, rate_func=late(0.5)), share.to(left, min(s + 0.06, 0.8), rate_func=linear), run_time=1.4)
    again(4)

    # --- 4. the answer -------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(a), FadeOut(b), run_time=0.35)
    answer = result_label("one photon, one electron: no saving up", cfg.GOLD, cfg.FONT["section"]).move_to([0, -3.3, 0])
    scene.play(FadeIn(answer, shift=UP * 0.1), run_time=0.7)
    again(5)

    # --- 5. red falls short ----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, clock.motor, run_time=0.5)
    rain = Clock(scene)
    red = rgb_hex(RED.nm)
    big = Stage(at=[-2.6, -1.95, 0], zoom=1.35, yaw=0.5, pitch=0.30, distance=22, sway=0.06)
    field = big.add_body(EnergyField(lambda: F.rain(RED.nm, rain(), rate=7.0), pm.CAESIUM.phi, red))
    rng = np.random.default_rng(cfg.SEED + 40)
    starts_xz = rng.uniform(-1.9, 1.9, (16, 2))
    offs = rng.uniform(0, 1, 16)
    drop = lambda: np.column_stack([starts_xz[:, 0], 4.2 * (1 - (rain() * 0.8 + offs) % 1.0), starts_xz[:, 1]])
    big.add_body(Packets(drop, [0, -1, 0], red, length=0.6, amp=0.12))
    show(scene, big, 0.7)
    words = VGroup(txt("one red photon:", cfg.FONT["small"], cfg.WHITE), txt(f"{fx(RED.photon, 2)} eV", cfg.FONT["section"], red),
                   txt("price:", cfg.FONT["small"], cfg.WHITE), txt(f"{fx(pm.CAESIUM.phi, 2)} eV", cfg.FONT["section"], cfg.PRICE)).arrange(DOWN, buff=0.22).move_to([4.9, 0.9, 0])
    scene.play(FadeIn(words[:2]), run_time=0.6)
    scene.play(FadeIn(words[2:]), run_time=0.6)
    short = result_label("always too little", cfg.RED, cfg.FONT["body"]).move_to([4.9, -1.9, 0])
    cue(scene, t, beat_time(scene, 5) + 6.4)
    scene.play(FadeIn(short), run_time=0.6)
    finish(scene, t, big)
