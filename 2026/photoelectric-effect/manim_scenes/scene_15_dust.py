"""Scene 15 — Sunlight and Moon dust. Photons fall on a tilted solar panel, electrons
run out of it through a wire, and a lamp glows. Then the Moon: ultraviolet strikes
the ground, electrons fly off, the grains turn positive, and the finest dust hovers
above the craters, an idea that is still being studied.
"""

from manim_scenes.photo_props import *
from manim_scenes.stage3d import _polys_as_points

DUST = pm.DUST


class Scene15SunAndDust(Scene):
    def construct(self) -> None:
        play_scene(self)


def ground_height(x, z):
    """Low hills with three craters (rims raised, floors sunk)."""
    x, z = np.asarray(x, dtype=float), np.asarray(z, dtype=float)
    y = 0.10 * np.sin(0.9 * x + 0.4) * np.cos(0.8 * z) + 0.05 * np.sin(2.3 * x - 1.7 * z) + 0.035 * np.maximum(-z - 1.0, 0) ** 2
    for cx, cz, r, deep in ((-2.7, 0.3, 1.15, 0.55), (2.4, -0.9, 0.85, 0.42), (3.6, 1.7, 0.6, 0.3), (0.2, 1.9, 0.5, 0.25)):
        d = np.hypot(x - cx, z - cz) / r
        y = y - deep * np.exp(-(d / 0.72) ** 4) + 0.42 * deep * np.exp(-((d - 1.05) / 0.30) ** 2)
    return y


class Ground(Body):
    """A lit landscape of small quads, drawn from back to front."""

    def __init__(self, x_half: float, z_from: float, z_to: float, nx: int, nz: int) -> None:
        super().__init__()
        self.bias = BACK
        x, z = np.linspace(-x_half, x_half, nx + 1), np.linspace(z_from, z_to, nz + 1)
        X, Z = np.meshgrid(x, z, indexing="ij")
        P = np.stack([X, ground_height(X, Z), Z], axis=-1)
        self.quads = np.stack([P[:-1, :-1], P[1:, :-1], P[1:, 1:], P[:-1, 1:]], axis=2).reshape(-1, 4, 3)
        n = np.cross(self.quads[:, 2] - self.quads[:, 0], self.quads[:, 1] - self.quads[:, 3])
        n /= np.linalg.norm(n, axis=1, keepdims=True)
        n[n[:, 1] < 0] *= -1
        light = np.clip(n @ mu.unit([-0.85, 0.55, 0.25]), 0, 1)
        self.shade = (0.10 + 1.0 * light)[:, None] * np.array([[0.74, 0.76, 0.80]])
        self.cells = [VMobject(stroke_width=1.0) for _ in self.quads]
        self.mob = VGroup(*self.cells)
        self.drawn = None

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        view = (R.tobytes(), stage.zoom, visibility, *stage.center_point())
        if view == self.drawn:          # the camera rests: nothing to redraw
            return
        self.drawn = view
        flat = self.quads.reshape(-1, 3)
        screen, _, depth = stage.project(flat, R)
        screen = screen.reshape(-1, 4, 3)
        for m, q, rgb in zip(self.cells, screen, np.clip(self.shade, 0, 1)):
            m.points = _polys_as_points([q])
            m.fill_rgbas = m.stroke_rgbas = np.array([[*rgb, visibility]])
        self.mob.submobjects = [self.cells[i] for i in np.argsort(depth.reshape(-1, 4).mean(axis=1))]


class Grains(Atoms):
    """Dust: ``where()`` gives the centres every frame."""

    def __init__(self, where, color: str, radius: float) -> None:
        super().__init__(where(), color, radius)
        self.where, self.bias = where, TOP / 2

    def place(self, stage, R, visibility) -> None:
        self.points = self.where()
        super().place(stage, R, visibility)


class BulbGlass(Body):
    """A transparent pear-shaped envelope with soft, curved reflections."""

    def __init__(self) -> None:
        super().__init__()
        shape = np.array([(0.25, -0.22), (0.25, 0.02), (0.29, 0.19), (0.47, 0.37),
                          (0.61, 0.57), (0.64, 0.77), (0.59, 0.98), (0.47, 1.15),
                          (0.30, 1.27), (0.12, 1.32), (0.0, 1.33)])
        phase = np.linspace(0, TAU, 48, endpoint=False)
        r, y = shape.T
        self.shell = np.stack([r[:, None] * np.cos(phase), np.broadcast_to(y[:, None], (len(y), len(phase))),
                               r[:, None] * np.sin(phase)], axis=-1).reshape(-1, 3)
        p = shape[3:9]
        self.reflect = [
            np.column_stack([p[:, 0] * np.cos(a), p[:, 1], p[:, 0] * np.sin(a)])
            for a in (2.19, 2.26, 2.34)
        ]
        self.rim = VMobject(stroke_color=cfg.ICE_BLUE, stroke_width=2.7, fill_color=cfg.ICE_BLUE)
        self.shine = [VMobject(stroke_color=cfg.WHITE, stroke_width=w) for w in (5, 2.5, 1.3)]
        self.mob = VGroup(self.rim, *self.shine)
        self.bias = 2.0

    def place(self, stage, R, visibility) -> None:
        self.depth_key = 0.0
        hull = mu.convex_hull_2d(stage.project(self.shell, R)[0][:, :2])
        outline = np.column_stack([hull, np.zeros(len(hull))])
        self.rim.set_points_smoothly([*outline, outline[0]])
        self.rim.set_stroke(opacity=0.78 * visibility).set_fill(opacity=0.055 * visibility)
        for m, arc, alpha in zip(self.shine, self.reflect, (0.14, 0.29, 0.48)):
            m.set_points_smoothly(stage.project(arc, R)[0])
            m.set_stroke(opacity=alpha * visibility)


def lamp(at, glow: Knob):
    """A glass bulb, with a wound filament, metal screw base and foot contact."""
    stage = Stage(at=at, zoom=1.23, yaw=0.24, pitch=0.23, distance=24)
    stage.add_body(Drum((0, -0.42, 0), 0.245, 0.21, "#688298", axis=UP))
    for y in (-0.55, -0.45, -0.35, -0.25):
        stage.add_body(Drum((0, y, 0), 0.262, 0.023, "#A0BBCE", axis=UP, rim=cfg.ICE_BLUE))
    stage.add_body(Drum((0, -0.67, 0), 0.17, 0.042, "#314557", axis=UP))
    stage.add_body(Drum((0, -0.73, 0), 0.095, 0.027, "#CAA16B", axis=UP))
    for x in (-0.19, 0.19):
        stage.add_body(Curve([[x * 0.56, -0.31, 0], [x, 0.53, 0]],
                             "#9CA7AB", width=2.5, glow=False))
    t = np.linspace(0, 1, 125)
    points = np.column_stack([-0.19 + 0.38 * t, 0.53 + 0.046 * np.sin(14 * np.pi * t),
                              0.046 * (np.cos(14 * np.pi * t) - 1)])
    stage.add_body(Curve(points, "#A9957D", width=2.3, glow=False))
    coil = stage.add_body(Curve(points, "#FFE6A5", width=3.0))
    coil.presence = 0.0
    stage.add_body(BulbGlass())

    def warm() -> VGroup:
        centre = stage.screen_point([0, 0.53, 0])
        return VGroup(*[Circle(radius=0.40 + 0.30 * k, stroke_width=0, fill_color="#FFD98A",
                               fill_opacity=0.065 * glow()).move_to(centre) for k in range(1, 5)])

    return stage, coil, warm


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15", "Sunlight and Moon dust", x=1.2)
    clock = Clock(scene)
    gold = rgb_hex(585)

    # --- 0. a solar panel ------------------------------------------------------------------------------------------------------
    stage = Stage(at=[-2.7, -0.65, 0], zoom=1.25, yaw=0.42, pitch=0.34, distance=22)
    lean = 0.42
    c, s = np.cos(lean), np.sin(lean)
    turn = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    half = np.array([2.1, 0.09, 1.5])
    on_panel = lambda a, y, b: np.stack([a, y, b], axis=-1) @ turn.T
    stage.add_body(Block((0, 0, 0), 2 * half, "#526B80", pose=lambda: turn))
    active = stage.add_body(Block(on_panel(0.0, 0.106, 0.0), (4.02, 0.04, 2.82), "#184777",
                                  pose=lambda: turn, edge="#719ABD"))
    active.bias = 0.14
    xs, zs = np.linspace(-2.01, 2.01, 7), np.linspace(-1.41, 1.41, 5)
    grid = stage.add_body(Mesh(lambda: on_panel(*np.broadcast_arrays(xs[None, :], 0.129, zs[:, None])), "#A9D2FF", width=2.0, opacity=0.66, bins=1))
    grid.bias = 0.24
    sun = np.array([-5.6, 6.2, 1.0])
    way = mu.unit(-sun)
    light, run = Knob(0.0), Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 81)
    spot = np.column_stack([rng.uniform(-1.8, 1.8, 24), rng.uniform(-1.3, 1.3, 24)])
    offs = np.arange(24) * 0.6180339887 % 1
    landing = on_panel(spot[:, 0], np.full(24, 0.13), spot[:, 1])

    def rain() -> np.ndarray:
        u = (clock() * 0.55 + offs) % 1.0
        on = rng_keep < light()
        return (landing - way * 4.45 * (1 - u)[:, None])[on]
    rng_keep = (np.arange(24) * 0.7548776662) % 1.0
    stage.add_body(Packets(rain, way, gold, length=0.6, amp=0.1))
    # free electrons drift through the panel to its lower edge
    free = np.random.default_rng(cfg.SEED + 82).uniform(-1, 1, (26, 2))
    stage.add_body(GlowDots(lambda: on_panel(((free[:, 0] + 1) / 2 - clock() * 0.22) % 1.0 * 2 * half[0] - half[0], np.full(26, 0.18), free[:, 1] * 1.3)[(np.arange(26) + 0.5) / 26 < run()],
                            radius=0.075))
    cue(scene, t, 0.8)
    show(scene, stage, 0.7)
    a = stage.screen_point(on_panel(half[0], 0.0, 0.0))
    b = stage.screen_point(on_panel(-half[0], -half[1], 0.6))
    bulb, filament, glass_glow = lamp([5.15, -0.73, 0], run)
    foot = bulb.screen_point((0, -0.755, 0))
    sleeve = bulb.screen_point((-0.245, -0.48, 0))
    path = np.array([b, [b[0], -3.15, 0], [foot[0], -3.15, 0], foot, sleeve,
                     [sleeve[0], -2.54, 0], [a[0] + 0.82, -2.54, 0], [a[0] + 0.82, a[1], 0], a])
    seg = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))])
    wire = VGroup(polyline(path, mu.shade(cfg.MUTED, 0.45), 9), polyline(path, cfg.MUTED, 3.5))

    def beads() -> VMobject:
        n = 34
        d = (np.arange(n) / n * seg[-1] + clock() * 1.3) % seg[-1]
        d = d[np.arange(n) / n < run()]
        return glowing_dots(np.column_stack([np.interp(d, seg, path[:, k]) for k in range(3)]), cfg.ELECTRON, 0.06) if len(d) else VGroup()
    flow, glow = ghost(scene, beads, glass_glow)
    show(scene, bulb, 0.6, FadeIn(wire), flow.fade_to(1.0), glow.fade_to(1.0))
    scene.bring_to_front(flow, glow, bulb)
    cue(scene, t, 2.6)
    scene.play(light.to(stage, 1.0), run_time=1.6)
    cue(scene, t, 5.2)
    play_in(scene, t, 1, run.to(stage, 1.0, rate_func=linear), bulb.fade(filament, 1.0, rate_func=linear), run_time=2.4)
    word = VGroup(txt("photons free electrons", cfg.FONT["body"], cfg.ELECTRON), txt("inside the panel", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.2).move_to([4.0, 3.1, 0])
    play_in(scene, t, 1, FadeIn(word), run_time=0.6)

    # --- 1. the Moon ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    begin = clock()
    moon = Stage(at=[0, -2.1, 0], zoom=1.35, yaw=0.0, pitch=0.30, distance=16)
    moon.add_body(Ground(8.4, -4.6, 5.9, 70, 44))
    lift, uv, plus = Knob(0.0), Knob(0.0), Knob(0.0)
    g = DUST.grains
    rest = ground_height(g[:, 0], g[:, 1]) + 0.06
    where = lambda: np.column_stack([g[:, 0] + 0.10 * lift() * np.sin(0.5 * clock() + g[:, 4]), rest + DUST.lift(clock(), lift()), g[:, 1]])
    moon.add_body(Grains(where, "#D9D3C4", 0.075))
    down = mu.unit([0.55, -1.0, -0.1])
    drops = np.column_stack([rng.uniform(-5.2, 5.2, 26), rng.uniform(-0.6, 2.0, 26)])
    foot = np.column_stack([drops[:, 0], ground_height(drops[:, 0], drops[:, 1]), drops[:, 1]])

    def sunlight() -> np.ndarray:
        u = (clock() * 0.6 + offs26) % 1.0
        at = foot - down * 5.6 * (1 - u)[:, None]
        return at[(keep26 < uv()) & (at[:, 1] < 3.1)]           # below the labels
    offs26, keep26 = np.arange(26) * 0.6180339887 % 1, np.arange(26) * 0.7548776662 % 1
    moon.add_body(Packets(sunlight, down, cfg.UV, length=0.6, amp=0.1))
    leap = np.column_stack([rng.uniform(-0.6, 0.6, 26), np.ones(26), rng.uniform(-0.3, 0.3, 26)])

    def freed() -> np.ndarray:
        """Each photon's electron leaves just after it lands."""
        u = (clock() * 0.6 + offs26) % 1.0
        on = (keep26 < uv()) & (u < 0.62) & (clock() - begin > 3.6)
        return (foot + leap * (4.4 * u)[:, None])[on]
    moon.add_body(GlowDots(freed, radius=0.075))
    signed = np.argsort(-DUST.lift(0.0, 1.0))[:9]
    tags = [moon.add_overlay(Tag(txt("+", cfg.FONT["body"], cfg.GOLD), lambda i=i: where()[i], [0.24, 0.12, 0])) for i in signed]
    hidden(*tags)
    for tag in tags:
        for m in tag.mob.get_family():
            m._is_decorative = True
    stars = VGroup(*[Dot([x, y, 0], radius=r, color=cfg.WHITE, fill_opacity=o) for x, y, r, o in
                     zip(rng.uniform(-8.2, 8.2, 60), rng.uniform(0.2, 4.6, 60), rng.uniform(0.012, 0.035, 60), rng.uniform(0.3, 0.9, 60))])
    decorative(stars)
    scene.play(FadeIn(stars), run_time=0.3)
    show(scene, moon, 0.8)
    air = txt("no air", cfg.FONT["body"], cfg.WHITE).move_to([-5.0, 3.3, 0])
    cue(scene, t, beat_time(scene, 1) + 1.9)
    scene.play(FadeIn(air), uv.to(moon, 1.0), run_time=1.0)
    ray = txt("ultraviolet", cfg.FONT["body"], cfg.UV).move_to([0.0, 3.3, 0])
    scene.play(FadeIn(ray), run_time=0.5)
    charged = txt("charged dust", cfg.FONT["body"], cfg.GOLD).move_to([5.0, 3.3, 0])
    cue(scene, t, beat_time(scene, 1) + 7.0)
    scene.play(FadeIn(charged), *[moon.fade(tag, 1.0) for tag in tags], run_time=0.9)

    # --- 2. hovering dust ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(air), FadeOut(ray), lift.to(moon, 1.0), run_time=3.2)
    study = note("an idea, still being studied", [-4.2, 3.3, 0], cfg.FONT["small"])
    cue(scene, t, beat_time(scene, 2) + 4.6)
    scene.play(FadeIn(study), run_time=0.6)
    finish(scene, t, fill=lambda s: [lift.to(moon, 1.3, rate_func=there_and_back)])
