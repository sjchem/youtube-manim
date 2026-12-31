"""Scene 12 — Why it didn't wait. The grain of Moon dust returns with its question. Then
two patches of the same metal under the same faint light. On the left a wave: every
column creeps up together. On the right photons: one falls, one single column shoots
through the price, and its electron is gone. That is the answer. More light brings
more hits; a rain of red photons never reaches the sheet. A glowing heater and the Sun
make the same point on skin. Then the photon's energy, minus the price, leaves the
speed: Einstein's equation.
"""

from manim_scenes.moon_props import *

F, VIO, RED, CS = pm.FIELD, pm.VIOLET, pm.RED, pm.CAESIUM


class Scene12Answer(Scene):
    def construct(self) -> None:
        play_scene(self)


class PhotonPatch:
    """The metal under photons. ``shoot`` runs one event: 0..1 the photon falls, 1..2 its electron flies."""

    WAY = np.array([0.48, -1.0, 0.0])

    def __init__(self, at, zoom: float, *, yaw: float = 0.5, pitch: float = 0.36) -> None:
        self.stage = s = Stage(at=at, zoom=zoom, yaw=yaw, pitch=pitch, distance=22, sway=0.05)
        self.shoot, self.cell = Knob(0.0), F.lucky
        hue = rgb_hex(VIO.nm)
        self.field = s.add_body(EnergyField(self.heights, CS.phi, hue))
        s.add_body(Packets(self.falling, self.WAY, hue, length=0.9, amp=0.17, width=5.5))
        s.add_body(GlowDots(self.electron, radius=0.18))
        s.add_body(Curve(self.trail, cfg.ELECTRON, width=5, bias=TOP - 1))
        s.add_body(GlowDots(lambda: self.tip()[None] if 0.98 < self.shoot() < 1.25 else np.zeros((0, 3)), "#FFFFFF", radius=0.30))

    def heights(self) -> np.ndarray:
        u = self.shoot() - 1.0
        rise = 0.0 if u <= 0 else min(u / 0.14, 1.0) * (1 - smooth(np.clip((u - 0.45) / 0.45, 0, 1)))
        return F.photon(VIO.nm, float(rise), self.cell)

    def base(self) -> np.ndarray:
        return self.field.top(*self.cell, 0.0)

    def tip(self) -> np.ndarray:
        return self.field.top(*self.cell, CS.phi)

    def falling(self) -> np.ndarray:
        u = self.shoot()
        return (self.base() - self.WAY * 3.7 * (1 - u))[None] if 0.02 < u < 0.99 else np.zeros((0, 3))

    def path(self, s: float) -> np.ndarray:
        return self.tip() + mu.unit([0.52, 1.0, 0.1]) * 2.45 * s

    def electron(self) -> np.ndarray:
        u = self.shoot() - 1.12
        return self.path(u / 0.88)[None] if 0 < u < 0.88 else np.zeros((0, 3))

    def trail(self) -> np.ndarray:
        u = (self.shoot() - 1.12) / 0.88
        return np.array([self.path(max(u - 0.3, 0)), self.path(u)]) if 0.02 < u < 1 else np.zeros((0, 3))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12")
    clock = Clock(scene)

    # --- 0. the grain asks again ------------------------------------------------------------------------------------------------------
    grain = Grain(scene, clock, at=[-2.6, 0.0, 0], size=5.2, presence=0.0, power=0.85, rate=0.10)
    scene.play(grain.fade_to(1.0), grain.tween(grain, "size", 5.6), run_time=1.1)
    spot = np.array([-0.75, 0.85, 0])
    one = ghost(scene, lambda: glowing_dots((spot + [0.05 * np.sin(1.7 * clock()), 0.05 * np.sin(2.3 * clock()), 0])[None], cfg.ELECTRON, 0.14))
    scene.play(one.fade_to(1.0), run_time=0.5)
    why = VGroup(txt("Why didn't it", cfg.FONT["title"], cfg.WHITE), txt("have to wait?", cfg.FONT["title"], cfg.WHITE)).arrange(DOWN, buff=0.18).move_to([4.3, 0.3, 0])
    cue(scene, t, 3.2)
    scene.play(FadeIn(why, shift=UP * 0.12), run_time=0.7)
    play_in(scene, t, 1, grain.tween(grain, "size", 6.2, rate_func=linear), run_time=3.6)

    # --- 1. a wave, and photons ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    share, hue = Knob(0.02), rgb_hex(VIO.nm)
    left = Stage(at=[-3.95, -1.75, 0], zoom=0.98, yaw=0.5, pitch=0.36, distance=22, sway=0.05)
    wave_field = left.add_body(EnergyField(lambda: F.wave(share()), CS.phi, hue))
    left.add_body(WaveSheet(clock, hue, F.n / 2 * wave_field.step, top=3.9, floor=lambda: 0.05 + share() * CS.phi * wave_field.unit_y))
    patch = PhotonPatch([3.95, -1.75, 0], 0.98)
    right = patch.stage
    names = [chip("old wave model", cfg.WAVE).move_to([-3.95, 3.45, 0]), chip("photon model", cfg.UV).move_to([3.95, 3.45, 0])]
    for s in (left, right):
        s.presence = 0.0
        scene.add(s)
    scene.play(left.fade(left, 1.0), FadeIn(names[0]), run_time=0.8)
    scene.play(share.to(left, 0.10, rate_func=linear), run_time=2.6)
    cue(scene, t, beat_time(scene, 1) + 5.0)
    scene.play(right.fade(right, 1.0), FadeIn(names[1]), share.to(left, 0.13, rate_func=linear), run_time=0.9)
    cue(scene, t, beat_time(scene, 1) + 10.0)
    play_in(scene, t, 2, left.fade(left, 0.30), names[0].animate.set_opacity(0.3), right.zoom_to(1.10), right.glide([3.6, -1.95, 0]), share.to(left, 0.17, rate_func=linear), run_time=3.2)

    # --- 2. one photon, one electron ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    shoot = patch.shoot
    scene.play(shoot.to(right, 1.0, rate_func=linear), run_time=1.3)
    scene.play(shoot.to(right, 1.40, rate_func=linear), run_time=1.9)              # slow motion: the price paid at once
    play_in(scene, t, 3, shoot.to(right, 2.0, rate_func=linear), run_time=1.6)

    # --- 3. the answer ---------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    answer = result_label("one hit is enough", cfg.GOLD, cfg.FONT["title"]).move_to([-4.0, 0.9, 0])
    scene.play(left.fade(left, 0.0), FadeOut(names[0]), run_time=0.4)
    scene.remove(left)
    others = ((2, 6), (7, 3), (3, 2), (6, 7), (1, 4), (4, 5))
    shown, k = False, 0
    while time_left(scene, t, 4) > 1.9:
        patch.cell, shoot.value = others[k % len(others)], 0.0
        k += 1
        scene.play(shoot.to(right, 2.0, rate_func=linear), run_time=1.7)
        if not shown and time_left(scene, t, 4) < 7.6:
            scene.play(FadeIn(answer, scale=1.12), run_time=0.6)
            shown = True
    shoot.value = 0.0

    # --- 4. more light, and red light -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    rain = Clock(scene)
    nm, rate = Knob(VIO.nm), Knob(3.0)
    big = Stage(at=[-2.25, -2.0, 0], zoom=1.20, yaw=0.5, pitch=0.30, distance=22, sway=0.06)
    tint = lambda: rgb_hex(nm())
    field = big.add_body(EnergyField(lambda: F.rain(nm(), rain(), rate=rate(), seed=4), CS.phi, tint))
    rng = np.random.default_rng(cfg.SEED + 120)
    n = 28
    xz, phase, rank = rng.uniform(-1.9, 1.9, (n, 2)), rng.uniform(0, 1, n), (np.arange(n) + 0.5) / n
    many = Knob(0.12)

    def drops() -> np.ndarray:
        s = (rain() * 0.8 + phase) % 1.0
        return np.column_stack([xz[:, 0], 0.3 + 3.3 * (1 - s), xz[:, 1]])[rank < many()]

    def freed() -> np.ndarray:
        s = (rain() * 0.8 + phase + 0.02) % 1.0
        on = (rank < many()) & (s < 0.55) & (rain() > 0.8) & (nm() < CS.edge)
        up = CS.phi * field.unit_y + 2.2 * s / 0.55 * (0.7 + 0.3 * rank[::-1])
        return np.column_stack([xz[:, 0] + 1.1 * s, up, xz[:, 1]])[on]
    big.add_body(Packets(drops, [0, -1, 0], tint, length=0.6, amp=0.12))
    big.add_body(GlowDots(freed, radius=0.10))
    show(scene, big, 0.5)
    cue(scene, t, beat_time(scene, 4) + 1.9)
    a = txt("more photons", cfg.FONT["body"], cfg.UV).move_to([5.0, 1.9, 0])
    b = txt("more electrons", cfg.FONT["body"], cfg.ELECTRON).move_to([5.0, 1.1, 0])
    c = txt("no faster", cfg.FONT["body"], cfg.KINETIC).move_to([5.0, 0.3, 0])
    rate.value = 14.0
    scene.play(many.to(big, 1.0), FadeIn(a), run_time=1.0)
    scene.play(FadeIn(b), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 5.0)
    scene.play(FadeIn(c), run_time=0.5)
    cue(scene, t, beat_time(scene, 4) + 6.4)
    scene.play(FadeOut(VGroup(a, b, c)), many.to(big, 0.0), run_time=0.6)
    nm.value = RED.nm
    small = result_label("too little energy", mu.mix(rgb_hex(RED.nm), cfg.WHITE, 0.3)).move_to([4.65, 1.3, 0])
    scene.play(many.to(big, 1.0), FadeIn(small, rate_func=late(0.4)), run_time=1.4)
    play_in(scene, t, 5, *big.turn(yaw=0.22, pitch=0.18), run_time=6.0)

    # --- 5. a heater and the Sun ------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, clock.motor, run_time=0.5)
    _summer(scene, t, clock)

    # --- 6. Einstein's equation ----------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, clock.motor, run_time=0.5)
    _equation(scene, t)


def _summer(scene: Scene, t: float, clock) -> None:
    """Skin under a red-hot heater, and skin under the Sun's ultraviolet."""
    rng = np.random.default_rng(cfg.SEED + 121)
    skin = "#C98E6C"
    stages = []
    for x in (-3.9, 3.9):
        s = Stage(at=[x, -1.75, 0], zoom=0.96, yaw=0.35, pitch=0.30, distance=22, sway=0.05)
        stages.append(s)
    warm, sunny = stages
    hits = np.column_stack([rng.uniform(-1.9, 1.9, 6), np.full(6, 0.3), rng.uniform(-0.9, 0.9, 6)])
    phase = np.arange(6) / 6
    fall = lambda: (0.30 * clock() + phase) % 1.0
    warm.add_body(Atoms(slab(9, 2, 5, 0.52), skin, 0.26, light=lambda: ("#FF5A3C", 0.30 + 0.06 * np.sin(2 * clock()), (0, 0, 0), 3.0)))
    sun_skin = sunny.add_body(Atoms(slab(9, 2, 5, 0.52), skin, 0.26))
    # the heater: three glowing bars in front of a reflector
    warm.add_body(Block((0, 4.35, -0.3), (4.6, 1.7, 0.14), "#6E7A88", edge="#AEB9C6"))
    for y in (3.85, 4.35, 4.85):
        warm.add_body(Drum((0, y, 0), 0.11, 2.05, "#FF6A3A", axis=RIGHT, stripe="#FF8A5A", rim="#FFC9A0"))
        warm.add_body(Curve(np.array([[-2.05, y, 0.12], [2.05, y, 0.12]]), "#FF5A2A", width=8, bias=3))
    n = 54
    x, z, p = rng.uniform(-2.0, 2.0, n), rng.uniform(-1.0, 1.0, n), rng.uniform(0, 1, n)

    def heat() -> np.ndarray:
        s = (0.55 * clock() + p) % 1.0
        return np.column_stack([x, 3.4 - 3.1 * s, z])
    warm.add_body(Packets(heat, [0, -1, 0], rgb_hex(RED.nm), length=0.42, amp=0.06, width=3.2))
    # the Sun: a bright disc with a corona, and a few large ultraviolet photons
    centre = np.array([0.0, 4.55, 0.0])
    glow = ghost(scene, lambda: VGroup(halo(2.0 + 0.06 * np.sin(1.3 * clock()), "#FFD27A", 12, 0.10).move_to(sunny.screen_point(centre)),
                                       dots([sunny.screen_point(centre)], "#FFE9B0", 0.72), dots([sunny.screen_point(centre)], "#FFFBEA", 0.52)))
    way = lambda k: mu.unit(hits[k] - centre)

    def ultra(k: int) -> Callable[[], np.ndarray]:
        def at() -> np.ndarray:
            s = fall()[k] / 0.6
            return (centre + (hits[k] - centre) * (0.18 + 0.82 * s))[None] if s < 1 else np.zeros((0, 3))
        return at
    for k in range(6):
        sunny.add_body(Packets(ultra(k), way(k), cfg.UV, length=0.8, amp=0.17, width=5.5))

    def damage() -> tuple:
        s = fall()
        k = int(np.argmin(np.where(s >= 0.6, s, 9)))
        return cfg.UV, 1.0 * float(np.clip(1 - (s[k] - 0.6) / 0.4, 0, 1)) if s[k] >= 0.6 else 0.0, hits[k] - [0, 0.3, 0], 0.55
    sun_skin.light = damage
    sunny.add_body(GlowDots(lambda: np.array([hits[k] + mu.unit([np.cos(a), 1.2, 0.3 * np.sin(3 * a)]) * 1.3 * (s - 0.6) / 0.4 for k, s in enumerate(fall()) if s > 0.6 for a in (0.6, 1.6, 2.6)] or np.zeros((0, 3))), cfg.UV, radius=0.05))
    for s in stages:
        for body in s.bodies:
            body.keep_in_frame = False
        s.presence = 0.0
        scene.add(s)
    scene.play(warm.fade(warm, 1.0), run_time=0.7)
    a = txt("less energy per photon", cfg.FONT["small"], mu.mix(rgb_hex(RED.nm), cfg.WHITE, 0.35)).move_to([-3.9, -3.5, 0])
    cue(scene, t, beat_time(scene, 5) + 5.4)
    scene.play(FadeIn(a), run_time=0.5)
    cue(scene, t, beat_time(scene, 5) + 9.4)
    scene.play(sunny.fade(sunny, 1.0), glow.fade_to(1.0), run_time=0.8)
    b = txt("more energy per UV photon", cfg.FONT["small"], cfg.UV).move_to([3.9, -3.5, 0])
    cue(scene, t, beat_time(scene, 5) + 12.6)
    play_in(scene, t, 6, FadeIn(b), run_time=0.5)


def _equation(scene: Scene, t: float) -> None:
    """hν − φ = K_max, as three glowing bars and then as symbols."""
    unit = 1.25
    hue, K = rgb_hex(VIO.nm), pm.k_max(VIO.nm)
    s = Stage(at=[-3.7, -2.75, 0], zoom=1.0, yaw=0.45, pitch=0.20, distance=24, sway=0.05)
    s.add_body(Grid((0, -0.02, 0), (1, 0, 0), (0, 0, 1), (-3.2, 3.2), (-1.6, 1.6), step=0.4, opacity=0.4)).bias = BACK
    whole, cut, lift = Knob(0.0), Knob(0.0), Knob(0.0)

    def tower(x, lo, hi, colour):
        """A bar between two live heights, in eV."""
        body = s.add_body(Block(lambda: np.array([x(), unit * (lo() + hi()) / 2, 0]), (1.35, 1.0, 1.2), colour, edge=mu.mix(colour, cfg.WHITE, 0.5)))
        place = body.place

        def placed(stage, R, visibility):
            body.half[1] = max(unit * (hi() - lo()) / 2, 0.005)
            place(stage, R, visibility)
        body.place = placed
        return body
    photon_bar = tower(lambda: -1.6, lambda: 0.0, lambda: VIO.photon * whole(), hue)
    price_bar = tower(lambda: 1.2, lambda: 0.0, lambda: CS.phi * max(cut(), 1e-3), cfg.PRICE)
    rest_bar = tower(lambda: 1.2, lambda: CS.phi, lambda: CS.phi + K * max(lift(), 1e-3), cfg.KINETIC)
    price_bar.presence = rest_bar.presence = 0.0
    show(scene, s, 0.5)
    parts = [eq(r"h\nu", 88, mu.mix(hue, cfg.WHITE, 0.35)), eq("-", 88), eq(r"\phi", 88, cfg.PRICE), eq("=", 88), eq(r"K_{\max}", 88, cfg.KINETIC)]
    VGroup(*parts).arrange(RIGHT, buff=0.32).move_to([3.4, 1.4, 0])
    words = [txt("energy of one photon", cfg.FONT["body"], mu.mix(hue, cfg.WHITE, 0.35)),
             txt("the price of leaving", cfg.FONT["body"], cfg.PRICE),
             txt("maximum energy of motion", cfg.FONT["body"], cfg.KINETIC)]
    for w in words:
        w.move_to([3.6, -0.6, 0])
    scene.play(whole.to(s, 1.0), FadeIn(parts[0]), FadeIn(words[0]), run_time=1.0)
    cue(scene, t, beat_time(scene, 6) + 2.7)
    price_bar.presence = 1.0
    scene.play(FadeOut(words[0]), run_time=0.25)
    scene.play(cut.to(s, 1.0), FadeIn(parts[1]), FadeIn(parts[2]), FadeIn(words[1]), run_time=1.0)
    cue(scene, t, beat_time(scene, 6) + 4.9)
    rest_bar.presence = 1.0
    scene.play(FadeOut(words[1]), run_time=0.25)
    scene.play(lift.to(s, 1.0), FadeIn(parts[3]), FadeIn(parts[4]), FadeIn(words[2]), run_time=1.0)
    frame = glow_frame(VGroup(*parts), cfg.GOLD, 0.35)
    cue(scene, t, beat_time(scene, 6) + 8.2)
    scene.play(FadeIn(frame), run_time=0.7)
    finish(scene, t, s, drift=0.3)
