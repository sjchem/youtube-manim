"""Scene 14 — So what is light? A stream of tiny bullets, struck out. Then two slits in
3D: one photon at a time ripples across the floor from both slits, and lands on the
screen as a single dot, here, and here. Thousands of dots later there are stripes. It
travels like a wave and lands like a particle. Last, the 1986 test: single photons
meet a half mirror with a detector on each side, and only one of them ever clicks.
"""

from manim_scenes.moon_props import *

SP, SL = pm.SPLITTER, pm.SLITS
VIOLET = rgb_hex(pm.VIOLET.nm)
ARM = 3.9                                   # from the half mirror to each detector
WIDE, TALL = 5.2, 3.9                       # the screen: half width, height
Z_SRC, Z_WALL, Z_SCR = 5.2, 1.7, -3.0
GAP = 1.7                                   # between the slits
LAM = 2 * WIDE / (2 * SL.fringes) * GAP / (Z_WALL - Z_SCR)      # ripples whose stripes fall where the dots do


class Scene14Light(Scene):
    def construct(self) -> None:
        play_scene(self)


class SlitRoom:
    """Source, wall with two slits, a floor on which the light's wave is drawn, and a screen."""

    def __init__(self, clock) -> None:
        self.clock = clock
        self.stage = s = Stage(at=[0, -0.85, 0], zoom=0.95, yaw=0.42, pitch=0.50, distance=22)
        self.front, self.power, self.landed, self.fresh, self.fly = Knob(0.0), Knob(0.0), Knob(0.0), Knob(0.0), Knob(0.0)
        s.add_body(Block((0, TALL / 2, Z_SCR - 0.08), (2 * WIDE + 0.3, TALL, 0.12), "#0B1626", edge="#6FA3C4")).bias = BACK - 5
        x, z = np.linspace(-WIDE, WIDE, 64), np.linspace(Z_WALL - 0.06, Z_SCR + 0.05, 34)
        self.X, self.Z = np.meshgrid(x, z)
        self.r1, self.r2 = np.hypot(self.X - GAP / 2, self.Z - Z_WALL), np.hypot(self.X + GAP / 2, self.Z - Z_WALL)
        s.add_body(Mesh(self.water, "#744A84", heat=self.heat, hot="#FFD9EC", bins=6, width=1.8, opacity=0.95)).bias = BACK
        gaps = 0.20
        for a, b in ((-WIDE, -GAP / 2 - gaps), (-GAP / 2 + gaps, GAP / 2 - gaps), (GAP / 2 + gaps, WIDE)):
            s.add_body(Block(((a + b) / 2, 0.42, Z_WALL), (b - a, 0.84, 0.14), "#4B6785", edge="#9CC3DA"))
        self.lamp = s.add_body(Drum((0, 0.35, Z_SRC), 0.30, 0.42, cfg.STEEL, axis=OUT, stripe=cfg.STEEL))
        s.add_body(Packets(lambda: np.array([[0, 0.35, Z_SRC - 0.5 - (Z_SRC - Z_WALL - 0.6) * self.fly()]]) if 0.02 < self.fly() < 0.98 else np.zeros((0, 3)),
                           [0, 0, -1], cfg.UV, length=0.9, amp=0.17, width=5))
        self.spots = np.column_stack([WIDE * 0.96 * SL.dots[:, 0], TALL * (0.5 + 0.46 * SL.dots[:, 1]), np.full(SL.count, Z_SCR)])
        self.few = s.add_body(GlowDots(lambda: self.spots[:min(int(self.landed()), 60)], cfg.UV, radius=0.055))
        self.many = s.add_body(GlowDots(lambda: self.spots[60:int(self.landed())], cfg.UV, radius=0.030))
        s.add_body(GlowDots(lambda: self.spots[int(self.landed()) - 1][None] if self.fresh() > 0.03 and self.landed() >= 1 else np.zeros((0, 3)), "#FFFFFF", radius=lambda: 0.05 + 0.22 * self.fresh()))

        for body in s.bodies:
            body.keep_in_frame = False

    def wave(self) -> np.ndarray:
        k, w = TAU / LAM, 7.0
        out = np.zeros_like(self.X)
        for r in (self.r1, self.r2):
            out += np.cos(k * r - w * self.clock()) / np.sqrt(1 + 1.2 * r) * np.clip((self.front() - r) / 0.5, 0, 1)
        return out * self.power()

    def water(self) -> np.ndarray:
        return np.stack([self.X, 0.17 * self.wave(), self.Z], axis=-1)

    def heat(self) -> np.ndarray:
        return np.clip(0.75 * np.abs(self.wave()) + 0.35 * self.wave(), 0, 1)


class Table:
    """The mirror table: lamp on the left, half mirror in the middle, one detector straight on, one to the back."""

    AHEAD, BACK_ = np.array([ARM, 0, 0]), np.array([0, 0, -ARM])
    LAMP = np.array([-4.4, 0, 0])

    def __init__(self) -> None:
        self.stage = s = Stage(at=[-1.2, -0.75, 0], zoom=1.14, yaw=-0.30, pitch=0.62, distance=24)
        s.add_body(Block((0, -0.95, -1.65), (10.3, 0.22, 6.0), "#22394B", edge="#476279")).bias = BACK
        for at, size in ((self.LAMP, 0.72), (ORIGIN, 0.86), (self.AHEAD, 0.84), (self.BACK_, 0.84)):
            s.add_body(Block((at[0], -0.72, at[2]), (size, 0.24, size), "#4A6073"))
        s.add_body(Drum(self.LAMP, 0.32, 0.45, cfg.STEEL, axis=RIGHT, stripe=cfg.STEEL))
        s.add_body(Drum(self.LAMP + RIGHT * 0.47, 0.23, 0.025, cfg.ICE_BLUE, axis=RIGHT))
        s.add_body(Block((0, 0, 0), (2.3, 1.3, 0.07), cfg.ICE_BLUE, heading=np.pi / 4, opacity=0.45, edge=cfg.ICE_BLUE))
        s.add_body(Drum(self.AHEAD + [0.3, 0, 0], 0.55, 0.3, cfg.CURRENT, axis=(1, 0, 0), stripe=cfg.CURRENT))
        s.add_body(Drum(self.BACK_ + [0, 0, -0.3], 0.55, 0.3, cfg.CURRENT, axis=(0, 0, 1), stripe=cfg.CURRENT))
        for way in (self.LAMP, self.AHEAD, self.BACK_):
            s.add_body(Segment(way * 0.93, way * 0.08, cfg.MUTED, width=2.0, opacity=0.35))
        self.u, self.through = Knob(0.0), True          # 0 lamp, 1 mirror, 2 detector
        gone = np.zeros((0, 3))
        style = dict(length=0.95, amp=0.19, width=5.5)
        s.add_body(Packets(lambda: (self.LAMP * (1 - self.u()))[None] if 0 < self.u() <= 1 else gone, RIGHT, VIOLET, **style))
        s.add_body(Packets(lambda: (self.AHEAD * (self.u() - 1))[None] if 1 < self.u() < 2 and self.through else gone, RIGHT, VIOLET, **style))
        s.add_body(Packets(lambda: (self.BACK_ * (self.u() - 1))[None] if 1 < self.u() < 2 and not self.through else gone, (0, 0, -1), VIOLET, **style))
        for body in s.bodies:
            body.keep_in_frame = False

    def flash(self) -> VGroup:
        k = float(np.clip((self.u() - 1.88) / 0.08, 0, 1) * np.clip((2.35 - self.u()) / 0.30, 0, 1))
        if k < 0.02:
            return VGroup()
        at = self.stage.screen_point(self.AHEAD if self.through else self.BACK_)
        return VGroup(halo(1.2, cfg.GOLD, 10, 0.38 * k).move_to(at),
                      Circle(radius=0.40, color=cfg.GOLD, stroke_width=5, stroke_opacity=k).move_to(at))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14")
    clock = Clock(scene)

    # --- 0. bullets? ----------------------------------------------------------------------------------------------------------------
    rng = np.random.default_rng(cfg.SEED + 140)
    n = 16
    lane, off = np.column_stack([rng.uniform(-1.1, 1.1, n), rng.uniform(-0.9, 0.9, n)]), np.arange(n) * 0.6180339887 % 1
    gun = Stage(at=[0, 0.1, 0], zoom=1.25, yaw=0.45, pitch=0.24, distance=16)

    def bullets() -> np.ndarray:
        s = (0.42 * clock() + off) % 1.0
        return np.column_stack([-7.5 + 15 * s, lane[:, 0], lane[:, 1]])
    balls = gun.add_body(Atoms(bullets(), cfg.UV, 0.24))
    place = balls.place

    def live(stage, R, visibility):
        balls.points = bullets()
        place(stage, R, visibility)
    balls.place = live
    show(scene, gun, 0.7)
    ask = txt("tiny bullets?", cfg.FONT["title"], cfg.WHITE).move_to([0, 2.9, 0])
    scene.play(FadeIn(ask), run_time=0.5)
    cue(scene, t, 3.9)
    scene.play(Create(strike(ask)), gun.fade(gun, 0.35), run_time=0.6)
    play_in(scene, t, 1, *gun.turn(yaw=0.20), run_time=3.2)

    # --- 1. one at a time ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    room = SlitRoom(clock)
    s = room.stage
    show(scene, s, 0.7)
    each = (time_left(scene, t, 2) - 0.6) / 6
    for k in range(6):
        room.fly.value, room.front.value, room.power.value = 0.0, 0.0, 1.0
        scene.play(room.fly.to(s, 1.0, rate_func=linear), run_time=each * 0.28)
        scene.play(room.front.to(s, 5.4, rate_func=linear), run_time=each * 0.50)
        room.landed.value, room.fresh.value = k + 1.0, 1.0
        scene.play(room.fresh.to(s, 0.0), room.power.to(s, 0.0), run_time=each * 0.22)

    # --- 2. stripes ----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    room.front.value = 9.0
    left = time_left(scene, t, 3)
    scene.play(room.landed.to(s, SL.count, rate_func=lambda a: a ** 2.4), room.power.to(s, 0.55, rate_func=early(0.15)), *s.turn(yaw=0.0, pitch=0.34), run_time=left - 1.6)
    stripes = chip("simulated interference pattern", cfg.WAVE).move_to([0, 3.55, 0])
    play_in(scene, t, 3, FadeIn(stripes), run_time=0.6)

    # --- 3. both, and neither ----------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    a = txt("a wave pattern", cfg.FONT["body"], cfg.WAVE).move_to([-4.9, -3.4, 0])
    b = txt("one dot at a time", cfg.FONT["body"], cfg.UV).move_to([4.9, -3.4, 0])
    scene.play(FadeOut(stripes), room.power.to(s, 1.0), FadeIn(a), run_time=0.8)
    cue(scene, t, beat_time(scene, 3) + 2.6)
    scene.play(FadeIn(b), run_time=0.6)
    play_in(scene, t, 4, *s.turn(yaw=-0.35, pitch=0.54), run_time=9.0)

    # --- 4. a photon does not split ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    table = Table()
    stage, u = table.stage, table.u
    flash = ghost(scene, table.flash)
    flash.alpha = 1.0
    show(scene, stage, 0.7)
    scene.bring_to_front(flash)
    year = txt(str(pm.HISTORY.splitter), cfg.FONT["title"], cfg.GOLD).move_to([5.6, 3.2, 0])
    stage.yaw = -0.95
    scene.play(*stage.turn(yaw=-0.30), run_time=beat_time(scene, 4) + 6.0 - (scene.time - t))
    scene.play(FadeIn(year), run_time=0.5)
    names = VGroup(txt("half mirror", cfg.FONT["small"], cfg.ICE_BLUE).move_to([-1.6, -2.9, 0]))
    scene.play(FadeIn(names), run_time=0.5)
    rest = time_left(scene, t, 5) - 2.6
    count = 7
    each = rest / count
    for ahead in SP.through[:count]:
        table.through, u.value = ahead, 0.0
        scene.play(u.to(stage, 2.04, rate_func=early(0.72)), run_time=each)
    u.value = 0.0
    whole = result_label("a photon doesn't split", cfg.GOLD).move_to([0, -3.3, 0])
    scene.play(FadeOut(names), run_time=0.3)
    scene.play(FadeIn(whole, shift=UP * 0.1), run_time=0.6)
    finish(scene, t, fill=lambda k: [u.to(stage, 2.04, rate_func=early(0.72))])
