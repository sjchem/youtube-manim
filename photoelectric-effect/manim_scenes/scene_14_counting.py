"""Scene 14 — Counting photons. A photomultiplier in 3D: one photon frees one
electron, and plate after plate turns it into 3, 9, 27 and 81. Then a camera chip:
photons sink into the silicon, each frees one electron, and the electrons counted
in 81 pixels draw a heart. Last, a night photo grows photon by photon, from grain
to a clear picture.
"""

from manim_scenes.photo_props import *
from manim_scenes.stage3d import _polys_as_points
from manim import RESAMPLING_ALGORITHMS

A, CHIP, CAM = pm.CASCADE, pm.CHIP, pm.CAMERA


class Scene14CountingPhotons(Scene):
    def construct(self) -> None:
        play_scene(self)


class Wells(Body):
    """The chip: a block of silicon seen through, with one tile per pixel at the bottom,
    as bright as the number of electrons collected there."""

    STEP, DEEP = 0.52, 1.5

    def __init__(self, counts, full: float) -> None:
        super().__init__()
        self.counts, self.full, self.bias = counts, full, BACK
        self.tiles = [VMobject(stroke_width=1.4) for _ in range(CHIP.n ** 2)]
        self.walls = [VMobject(stroke_width=2.4, stroke_color=cfg.ICE_BLUE, fill_color=cfg.ICE_BLUE) for _ in range(4)]
        self.mob = VGroup(*self.tiles, *self.walls)

    def spot(self, i, j, y) -> np.ndarray:
        """World point in pixel (i, j) at height y (the lit face is y = 0)."""
        m = (CHIP.n - 1) / 2
        return np.stack([(np.asarray(i) - m) * self.STEP, np.broadcast_to(y, np.shape(i)), (np.asarray(j) - m) * self.STEP], axis=-1)

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        n, h = CHIP.n, self.STEP * 0.46
        ii, jj = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
        mid = self.spot(ii.ravel(), jj.ravel(), -self.DEEP)
        ring = h * np.array([[-1, 0, -1], [1, 0, -1], [1, 0, 1], [-1, 0, 1]])
        quads = stage.project((mid[:, None] + ring[None]).reshape(-1, 3), R)[0].reshape(-1, 4, 3)
        level = np.clip(np.asarray(self.counts(), dtype=float).ravel() / self.full, 0, 1)
        dark, bright = _tone(np.zeros(1))[0], _tone(level)
        for m, q, rgb in zip(self.tiles, quads, bright):
            m.points = _polys_as_points([q])
            m.fill_rgbas = np.array([[*rgb, 0.95 * visibility]])
            m.stroke_rgbas = np.array([[*(0.6 * dark + 0.25), 0.8 * visibility]])
        w = n / 2 * self.STEP + 0.05
        lo, hi = -self.DEEP - 0.02, 0.0
        faces = ([[-w, hi, -w], [w, hi, -w], [w, hi, w], [-w, hi, w]], [[-w, lo, w], [w, lo, w], [w, hi, w], [-w, hi, w]],
                 [[w, lo, -w], [w, lo, w], [w, hi, w], [w, hi, -w]], [[-w, lo, -w], [-w, lo, w], [w, lo, w], [w, lo, -w]])
        for m, f, a in zip(self.walls, faces, (0.07, 0.06, 0.04, 0.0)):
            m.points = _polys_as_points([stage.project(np.array(f), R)[0]])
            m.set_fill(opacity=a * visibility).set_stroke(opacity=0.55 * visibility)


def _tone(level: np.ndarray) -> np.ndarray:
    """Night-photo colours: deep blue, through steel, to warm white."""
    knots = np.array([[0.03, 0.07, 0.14], [0.13, 0.27, 0.42], [0.55, 0.62, 0.62], [1.0, 0.95, 0.80]])
    at = np.clip(np.asarray(level, dtype=float), 0, 1)
    return np.stack([np.interp(at, [0, 0.35, 0.65, 1], knots[:, c]) for c in range(3)], axis=-1)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Counting photons")
    violet = rgb_hex(pm.VIOLET.nm)

    # --- 0. an avalanche --------------------------------------------------------------------------------------------------------
    u, dive = Knob(0.0), Knob(0.0)
    stage = Stage(at=[0, 0.75, 0], zoom=1.18, yaw=0.16, pitch=0.24, distance=24)
    stage.add_body(GlassTube(5.45, 1.55))
    stage.add_body(Drum((A.window[0] - 0.12, 0, 0), 1.1, 0.05, cfg.CAESIUM, axis=(1, 0, 0), stripe=cfg.CAESIUM))
    for x, y in A.plates:
        tilt = -0.30 if y < 0 else 0.30
        c, s = np.cos(tilt), np.sin(tilt)
        turn = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
        stage.add_body(Block((x, y * 1.02, 0), (1.35, 0.1, 1.7), cfg.STEEL, pose=lambda turn=turn: turn))
    stage.add_body(Drum((A.collector[0] + 0.08, 0, 0), 0.95, 0.06, cfg.CURRENT, axis=(1, 0, 0), stripe=cfg.CURRENT))
    entry = np.array(A.window) + [-0.2, 0, 0]
    way = mu.unit([1.0, -0.42, 0.0])
    stage.add_body(Packets(lambda: (entry - way * 3.0 * (1 - dive()))[None] if 0.02 < dive() < 0.99 else np.zeros((0, 3)), way, violet, length=0.8, amp=0.15, width=5))
    stage.add_body(GlowDots(lambda: A.points(u()), radius=0.085))
    cue(scene, t, 1.0)
    show(scene, stage, 0.8)
    stops = [*[np.array([x, y, 0]) for x, y in A.plates], np.array(A.collector)]
    numbers = VGroup(*[txt(str(A.count(k)), cfg.FONT["title"], cfg.ELECTRON).move_to([stage.screen_point((np.array(stops[k]) + (np.array(A.window) if k == 0 else stops[k - 1])) / 2)[0], -2.25, 0])
                       for k in range(A.hops)])
    cue(scene, t, 2.9)
    scene.play(dive.to(stage, 1.0, rate_func=linear), run_time=0.9)
    lead = beat_time(scene, 1) - 1.5
    marks = np.linspace(4.0, lead - 1.3, A.hops)
    for k in range(A.hops):
        cue(scene, t, float(marks[k]))
        scene.play(u.to(stage, k + 0.9999, rate_func=linear), FadeIn(numbers[k], shift=UP * 0.1, rate_func=early(0.4)), run_time=1.3)
        u.value = float(k + 1)
    many = note("three per hit: illustrative", [0, -3.35, 0])
    play_in(scene, t, 1, FadeIn(many), run_time=0.5)

    # --- 1. the chip in a camera ----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, run_time=0.5)
    now = Knob(0.0)
    chip = Stage(at=[-2.4, 0.4, 0], zoom=1.21, yaw=0.64, pitch=0.79, distance=22)
    full = float(CHIP.counts(1e9)[CHIP.picture == 1].mean()) * 1.05
    wells = chip.add_body(Wells(lambda: CHIP.counts(now()), full))
    package_width = CHIP.n * wells.STEP + 0.18
    substrate = chip.add_body(Block((0, -wells.DEEP - 0.12, 0), (package_width, 0.2, package_width),
                                     "#405A71", edge="#7293A8"))
    substrate.bias = BACK - 2
    i, j, when, depth = CHIP.rain
    jit = np.random.default_rng(cfg.SEED + 62).uniform(-0.15, 0.15, (CHIP.count, 2))
    slot = lambda y: wells.spot(i, j, y) + np.column_stack([jit[:, 0], 0 * jit[:, 0], jit[:, 1]])

    def falling() -> np.ndarray:
        s = (now() - when) / CHIP.drop
        on = (s > -1) & (s < 0)
        y = -depth * wells.DEEP - s * 3.6
        return slot(y)[on]

    def freed() -> np.ndarray:
        s = (now() - when) / CHIP.settle
        on = (s >= 0) & (s < 1.0)
        y = -wells.DEEP * (depth + (1 - depth) * np.clip(s, 0, 1) ** 2)
        return slot(y)[on]
    chip.add_body(Packets(falling, [0, -1, 0], rgb_hex(500), length=0.6, amp=0.10))
    chip.add_body(GlowDots(freed, radius=0.10))
    cue(scene, t, beat_time(scene, 1) + 1.2)
    show(scene, chip, 0.8)
    name = txt("camera chip", cfg.FONT["section"], cfg.WHITE).move_to([4.9, 2.2, 0])
    scene.play(FadeIn(name), *chip.turn(yaw=0.42, pitch=0.62), run_time=1.4)
    inside = VGroup(txt("one photon", cfg.FONT["body"], rgb_hex(500)), txt("frees one electron", cfg.FONT["body"], cfg.ELECTRON),
                    txt("inside the silicon", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.25).move_to([4.9, 0.2, 0])
    cue(scene, t, beat_time(scene, 1) + 5.4)
    scene.play(now.to(chip, CHIP.begin - CHIP.drop - 0.05, rate_func=linear), FadeIn(inside, rate_func=late(0.4)), run_time=2.6)
    end = CHIP.begin + CHIP.span + CHIP.settle + 0.1
    count = txt("count the electrons", cfg.FONT["body"], cfg.GOLD).move_to([4.9, -1.9, 0])
    cue(scene, t, beat_time(scene, 1) + 9.3)
    play_in(scene, t, 2, now.to(chip, end, rate_func=linear), FadeIn(count, rate_func=early(0.15)), run_time=time_left(scene, t, 2) - 0.7)

    # --- 2. a photo in the dark --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.45)
    photons, shown = Knob(1.6), Knob(0.0)

    def pixels() -> np.ndarray:
        rgb = _tone(CAM.exposure(photons()) ** 0.9)
        return np.dstack([rgb * 255, np.full(rgb.shape[:2], 255 * shown())]).astype(np.uint8)
    photo = ImageMobject(pixels())
    photo.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
    photo.set_height(5.7).move_to([-2.2, 0.35, 0])
    photo.add_updater(lambda m: setattr(m, "pixel_array", pixels()))
    frame = Rectangle(width=photo.width + 0.1, height=photo.height + 0.1, stroke_color=cfg.WHITE, stroke_width=4).move_to(photo)
    scene.add(photo)
    few = txt("few photons", cfg.FONT["body"], cfg.MUTED).move_to([5.3, 1.7, 0])
    lots = txt("many photons", cfg.FONT["body"], cfg.GOLD).move_to([5.3, 1.7, 0])
    grain = txt("grainy", cfg.FONT["section"], cfg.WHITE).move_to([5.3, 0.6, 0])
    clean = txt("clear", cfg.FONT["section"], cfg.WHITE).move_to([5.3, 0.6, 0])
    scene.play(shown.to(frame, 1.0), FadeIn(frame), FadeIn(few), run_time=0.7)
    scene.play(photons.to(frame, 3.0, rate_func=linear), FadeIn(grain, rate_func=late(0.4)), run_time=2.6)
    cue(scene, t, beat_time(scene, 2) + 4.2)
    scene.play(FadeOut(few), FadeOut(grain), run_time=0.35)
    scene.play(photons.to(frame, 90.0, rate_func=lambda a: a ** 2.4), FadeIn(lots, rate_func=early(0.2)), FadeIn(clean, rate_func=late(0.3)),
               run_time=max(time_left(scene, t, 3) - 1.2, 1.0))
    finish(scene, t)
