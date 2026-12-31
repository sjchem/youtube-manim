"""Scene 15 — From your pocket to the Moon. A phone turns, and the camera dives through
its lens to the chip: photons sink into the silicon, each frees one electron, and the
electrons counted in 81 pixels draw a heart. A solar panel sends its electrons down a
wire to a lamp. In a dark eye one photon sets off one cell. Then the Moon: ultraviolet
strikes floating grains and electrons fly off; in a laboratory, dust hops a few
centimetres under an ultraviolet lamp; a probe circles over an almost empty sky; and
grains settle on a white space suit and stay there.
"""

from manim_scenes.machine_props import Bulb
from manim_scenes.moon_props import *
from manim_scenes.scene_01_dust import _pebble, _plus, _wavelet
from manim_scenes.stage3d import _polys_as_points

CHIP, JUMP = pm.CHIP, pm.JUMP


class Scene15Moon(Scene):
    def construct(self) -> None:
        play_scene(self)


class Wells(Body):
    """The chip: a block of silicon seen through, one tile per pixel at the bottom, as bright as its electrons are many."""

    STEP, DEEP = 0.52, 1.5

    def __init__(self, counts, full: float) -> None:
        super().__init__()
        self.counts, self.full, self.bias = counts, full, BACK
        self.tiles = [VMobject(stroke_width=1.4) for _ in range(CHIP.n ** 2)]
        self.walls = [VMobject(stroke_width=2.4, stroke_color=cfg.ICE_BLUE, fill_color=cfg.ICE_BLUE) for _ in range(4)]
        self.mob = VGroup(*self.tiles, *self.walls)

    def spot(self, i, j, y) -> np.ndarray:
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
        knots = np.array([[0.05, 0.08, 0.17], [0.32, 0.16, 0.36], [0.90, 0.36, 0.50], [1.0, 0.88, 0.84]])
        bright = np.stack([np.interp(level, [0, 0.35, 0.65, 1], knots[:, c]) for c in range(3)], axis=-1)
        for m, q, rgb in zip(self.tiles, quads, bright):
            m.points = _polys_as_points([q])
            m.fill_rgbas = np.array([[*rgb, 0.95 * visibility]])
            m.stroke_rgbas = np.array([[0.28, 0.33, 0.44, 0.8 * visibility]])
        w, lo, hi = n / 2 * self.STEP + 0.05, -self.DEEP - 0.02, 0.0
        faces = ([[-w, hi, -w], [w, hi, -w], [w, hi, w], [-w, hi, w]], [[-w, lo, w], [w, lo, w], [w, hi, w], [-w, hi, w]],
                 [[w, lo, -w], [w, lo, w], [w, hi, w], [w, hi, -w]], [[-w, lo, -w], [-w, lo, w], [w, lo, w], [w, lo, -w]])
        for m, f, a in zip(self.walls, faces, (0.07, 0.06, 0.04, 0.0)):
            m.points = _polys_as_points([stage.project(np.array(f), R)[0]])
            m.set_fill(opacity=a * visibility).set_stroke(opacity=0.55 * visibility)


def phone() -> Stage:
    """The back of a phone, with two lenses and a flash."""
    s = Stage(at=[0, -0.1, 0], zoom=1.15, yaw=-0.8, pitch=0.12, distance=16)
    s.add_body(Block(ORIGIN, (2.7, 5.4, 0.26), "#3C4C66", edge="#9FB6D6"))
    s.add_body(Block((-0.62, 1.65, 0.17), (1.15, 1.75, 0.10), "#2A3850", edge="#7F97BC")).bias = 1
    for y in (2.05, 1.25):
        s.add_body(Drum((-0.62, y, 0.28), 0.33, 0.07, "#94A6BF", axis=OUT, stripe="#94A6BF")).bias = 2
        s.add_body(Drum((-0.62, y, 0.35), 0.26, 0.02, "#0A1020", axis=OUT, stripe="#0A1020", rim="#5E7BA8")).bias = 3
        s.add_body(Drum((-0.62, y, 0.38), 0.13, 0.01, "#2C3F88", axis=OUT, stripe="#3A54B0", rim="#7FA0FF")).bias = 4
    for body in s.bodies:
        body.keep_in_frame = False
    return s


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "15")
    clock = Clock(scene)

    # --- 0. a phone, and the chip inside --------------------------------------------------------------------------------------------
    device = phone()
    show(scene, device, 0.7)
    scene.play(*device.turn(yaw=0.0), run_time=1.6)
    lens = np.array([-0.62, 2.05, 0.38])
    z = 12.0
    scene.play(device.zoom_to(z), device.glide(-lens * z), device.fade(device, 0.0, rate_func=late(0.3)), run_time=1.5, rate_func=rush_into)
    scene.remove(device)
    now = Knob(0.0)
    chip_ = Stage(at=[0, 0.55, 0], zoom=0.7, yaw=0.75, pitch=0.80, distance=22)
    full = float(CHIP.counts(1e9)[CHIP.picture == 1].mean()) * 1.05
    wells = chip_.add_body(Wells(lambda: CHIP.counts(now()), full))
    side = CHIP.n * wells.STEP + 0.18
    chip_.add_body(Block((0, -wells.DEEP - 0.12, 0), (side, 0.2, side), "#405A71", edge="#7293A8")).bias = BACK - 2
    i, j, when, depth = CHIP.rain
    jit = np.random.default_rng(cfg.SEED + 62).uniform(-0.15, 0.15, (CHIP.count, 2))
    slot = lambda y: wells.spot(i, j, y) + np.column_stack([jit[:, 0], 0 * jit[:, 0], jit[:, 1]])

    def falling() -> np.ndarray:
        s = (now() - when) / CHIP.drop
        return slot(-depth * wells.DEEP - s * 3.2)[(s > -1) & (s < 0)]

    def freed() -> np.ndarray:
        s = (now() - when) / CHIP.settle
        return slot(-wells.DEEP * (depth + (1 - depth) * np.clip(s, 0, 1) ** 2))[(s >= 0) & (s < 1.0)]
    chip_.add_body(Packets(falling, [0, -1, 0], rgb_hex(500), length=0.6, amp=0.10))
    chip_.add_body(GlowDots(freed, radius=0.10))
    chip_.presence = 0.0
    scene.add(chip_)
    scene.play(chip_.fade(chip_, 1.0), chip_.zoom_to(1.15), *chip_.turn(yaw=0.42, pitch=0.66), run_time=1.1, rate_func=rush_from)
    scene.play(now.to(chip_, CHIP.begin - CHIP.drop - 0.05, rate_func=linear), run_time=2.0)
    end = CHIP.begin + CHIP.span + CHIP.settle + 0.1
    word = chip("a photon frees an electron", cfg.ELECTRON).move_to([4.65, 3.3, 0])
    play_in(scene, t, 1, now.to(chip_, end, rate_func=linear), FadeIn(word, rate_func=early(0.12)), run_time=time_left(scene, t, 1) - 0.9)

    # --- 1. a solar panel, and an eye ---------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.45)
    _panel(scene, clock)
    cue(scene, t, beat_time(scene, 1) + 6.2)
    clear(scene, clock.motor, run_time=0.45)
    _eye(scene, t, clock)

    # --- 2. the Moon, and a laboratory -----------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.45)
    shot = MoonShot(scene, presence=0.0, x=6.0, z=6.0, above=0.55, day=0.0, dusk=0.8, glow=0.9, lift=0.02)
    _struck_grains(scene, t, clock, shot)
    cue(scene, t, beat_time(scene, 2) + 8.6)
    clear(scene, clock.motor, run_time=0.45)
    _lab(scene, t, clock)

    # --- 3. an empty sky --------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.45)
    high = MoonShot(scene, presence=0.0, x=14.0, z=3.0, above=2.6, day=1.0, dusk=0.35, glow=0.0, lift=-0.22)
    craft = _probe()
    craft.presence = 0.0
    scene.add(craft)
    scene.play(high.fade_to(1.0), craft.fade(craft, 1.0), run_time=0.9)
    rng = np.random.default_rng(cfg.SEED + 153)
    few = np.column_stack([rng.uniform(-8, 8, 14), rng.uniform(0.6, 4.0, 14), np.zeros(14)])
    thin = ghost(scene, lambda: glowing_dots(few + [0.12 * np.sin(0.4 * clock()), 0.05 * np.sin(0.7 * clock()), 0], cfg.DUST, 0.028, 0.85))
    note_ = psi_note(f"NASA's dust probe LADEE, {pm.HISTORY.ladee[0]}–{pm.HISTORY.ladee[1] % 100}").move_to([-2.9, 3.45, 0])
    scene.play(craft.glide([-0.6, 1.5, 0], rate_func=linear), *high.move(z=5.0, rate_func=linear), thin.fade_to(1.0), FadeIn(note_, rate_func=late(0.4)), run_time=3.6)
    scene.play(craft.glide([1.6, 1.7, 0], rate_func=linear), *high.move(z=6.4, rate_func=linear), run_time=3.0)
    less = txt("little dust at orbital height", cfg.FONT["body"], cfg.WHITE).move_to([-3.75, 2.35, 0])
    scene.play(FadeIn(less), craft.glide([2.2, 1.75, 0], rate_func=linear), *high.move(z=6.8, rate_func=linear), run_time=0.8)
    cue(scene, t, beat_time(scene, 3) + 9.8)
    open_ = result_label("still an open question", cfg.GOLD, cfg.FONT["body"]).move_to([-3.9, 1.5, 0])
    scene.play(FadeIn(open_), craft.glide([2.8, 1.8, 0], rate_func=linear), run_time=0.7)
    play_in(scene, t, 4, craft.glide([5.4, 2.0, 0], rate_func=linear), *high.move(z=8.2, rate_func=linear), run_time=3.6)

    # --- 4. dust that stays ------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.45)
    _suit(scene, t, clock)


def _panel(scene: Scene, clock) -> None:
    """Photons on a tilted panel, electrons down a wire, a lamp that glows."""
    gold = rgb_hex(585)
    stage = Stage(at=[-2.6, -0.2, 0], zoom=1.30, yaw=0.42, pitch=0.34, distance=22)
    c, s = np.cos(0.42), np.sin(0.42)
    turn = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    half = np.array([2.1, 0.09, 1.5])
    on_panel = lambda a, y, b: np.stack([a, y, b], axis=-1) @ turn.T
    stage.add_body(Block((0, 0, 0), 2 * half, "#526B80", pose=lambda: turn))
    stage.add_body(Block(on_panel(0.0, 0.106, 0.0), (4.02, 0.04, 2.82), "#1D549A", pose=lambda: turn, edge="#719ABD")).bias = 0.14
    xs, zs = np.linspace(-2.01, 2.01, 7), np.linspace(-1.41, 1.41, 5)
    stage.add_body(Mesh(lambda: on_panel(*np.broadcast_arrays(xs[None, :], 0.129, zs[:, None])), "#A9D2FF", width=2.0, opacity=0.66, bins=1)).bias = 0.24
    way = mu.unit([5.6, -6.2, -1.0])
    rng = np.random.default_rng(cfg.SEED + 81)
    n = 26
    landing = on_panel(rng.uniform(-1.8, 1.8, n), np.full(n, 0.13), rng.uniform(-1.3, 1.3, n))
    offs, free = np.arange(n) * 0.6180339887 % 1, rng.uniform(-1, 1, (n, 2))
    run = Knob(0.0)
    stage.add_body(Packets(lambda: landing - way * 3.9 * (1 - (clock() * 0.6 + offs) % 1.0)[:, None], way, gold, length=0.6, amp=0.1))
    stage.add_body(GlowDots(lambda: on_panel(((free[:, 0] + 1) / 2 - clock() * 0.22) % 1.0 * 2 * half[0] - half[0], np.full(n, 0.18), free[:, 1] * 1.3)[(np.arange(n) + 0.5) / n < run()], radius=0.075))
    for body in stage.bodies:
        body.keep_in_frame = False
    a, b = stage.screen_point(on_panel(half[0], 0.0, 0.0)), stage.screen_point(on_panel(-half[0], -half[1], 0.6))
    lamp_at = np.array([5.0, 0.9, 0])
    path = np.array([b, [b[0], -3.1, 0], [lamp_at[0] - 0.12, -3.1, 0], lamp_at + [-0.12, -0.95, 0], lamp_at + [0.12, -0.95, 0], [lamp_at[0] + 0.12, -2.6, 0], [a[0] + 0.8, -2.6, 0], [a[0] + 0.8, a[1], 0], a])
    seg = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))])
    wire = VGroup(polyline(path, mu.shade(cfg.MUTED, 0.45), 9), polyline(path, cfg.MUTED, 3.5))

    def beads() -> VMobject:
        m = 34
        d = ((np.arange(m) / m * seg[-1] + clock() * 1.5) % seg[-1])[np.arange(m) / m < run()]
        return glowing_dots(np.column_stack([np.interp(d, seg, path[:, k]) for k in range(3)]), cfg.ELECTRON, 0.06) if len(d) else VGroup()

    def bulb() -> VGroup:
        g = run()
        return VGroup(halo(2.0, "#FFD98A", 12, 0.10 * g).move_to(lamp_at),
                      Circle(radius=0.78, stroke_color=cfg.ICE_BLUE, stroke_width=3.5, fill_color="#FFE6A5", fill_opacity=0.06 + 0.55 * g).move_to(lamp_at),
                      Arc(radius=0.62, start_angle=1.9, angle=0.8, arc_center=lamp_at, stroke_color=cfg.WHITE, stroke_width=5, stroke_opacity=0.5),
                      polyline([lamp_at + [-0.22, -0.7, 0], lamp_at + [-0.2, 0.05, 0], lamp_at + [-0.07, 0.25, 0], lamp_at + [0.07, 0.02, 0], lamp_at + [0.2, 0.25, 0], lamp_at + [0.22, -0.7, 0]], mu.mix("#8B94A0", "#FFFBEA", g), 4),
                      *[RoundedRectangle(width=0.66 - 0.05 * k, height=0.13, corner_radius=0.05, stroke_width=0, fill_color=cfg.STEEL, fill_opacity=1).move_to(lamp_at + [0, -0.80 - 0.16 * k, 0]) for k in range(3)])
    show(scene, stage, 0.5, FadeIn(wire))
    flow, lit = ghost(scene, beads, bulb)
    scene.play(flow.fade_to(1.0), lit.fade_to(1.0), run_time=0.4)
    scene.play(run.to(stage, 1.0, rate_func=linear), run_time=2.2)


def _eye(scene: Scene, t: float, clock) -> None:
    """One photon crosses a dark eye and sets off one cell of the retina."""
    eye = Stage(at=[0.2, 0.1, 0], zoom=1.10, yaw=-0.30, pitch=0.12, distance=20, sway=0.06)
    ball = eye.add_body(Bulb(ORIGIN, 2.9))
    ball.bias = BACK
    eye.add_body(Drum((-2.55, 0, 0), 1.35, 0.05, "#3F6E8C", axis=RIGHT, stripe="#4F84A6", sectors=24, rim="#8FC1DC"))
    eye.add_body(Drum((-2.61, 0, 0), 0.62, 0.03, "#05070C", axis=RIGHT, stripe="#05070C", rim="#8FC1DC")).bias = 0.3
    lens = eye.add_body(Drum((-2.0, 0, 0), 0.95, 0.16, cfg.ICE_BLUE, axis=RIGHT, stripe=cfg.ICE_BLUE, opacity=0.28))
    lens.bias = 0.2
    u = Knob(0.0)
    heads, rods = [], []
    for a in np.linspace(-0.62, 0.62, 11):
        for b in (-0.30, 0.0, 0.30):
            d = np.array([np.cos(a) * np.cos(b), np.sin(a), np.cos(a) * np.sin(b)])
            heads.append(2.25 * d)
            rods.append(d)
    lucky = 19
    for k, d in enumerate(rods):
        tint = "#7A6FA8"
        rod = eye.add_body(Drum(2.45 * d, 0.075, 0.20, tint, axis=d, stripe=tint, rim="#B5A9E6"))
        if k == lucky:
            hot, cold, place = np.array(mu._hex_to_rgb("#FFE7A8")), rod.rgb.copy(), rod.place

            def placed(stage, R, visibility, rod=rod, place=place):
                f = float(np.clip((u() - 1) / 0.12, 0, 1))
                rod.rgb = rod.stripe_rgb = cold + (hot - cold) * f
                place(stage, R, visibility)
            rod.place = placed
    aim, src = heads[lucky], np.array([-7.6, 0.5, 0.2])
    way = mu.unit(aim - src)
    eye.add_body(Packets(lambda: (src + (aim - src) * u())[None] if 0.01 < u() < 0.99 else np.zeros((0, 3)), way, rgb_hex(505), length=0.95, amp=0.17, width=5.5))
    nerve = np.array([[2.75, aim[1], 0], [3.3, 0.6 * aim[1] - 0.1, 0], [4.2, -0.35, 0], [5.6, -0.45, 0], [8.6, -0.5, 0]])
    s_ = np.linspace(0, 1, 80)
    track = np.column_stack([np.interp(s_, np.linspace(0, 1, 5), nerve[:, k]) for k in range(3)])
    eye.add_body(Tube(np.array([[2.9, -0.2, 0], [4.2, -0.4, 0], [8.8, -0.5, 0]]), "#8A5F6E", width=26, opacity=0.8)).bias = -3
    eye.add_body(GlowDots(lambda: track[np.clip((np.array([0, 0.05, 0.1]) + (u() - 1.12) / 0.75) * 79, 0, 79).astype(int)] if 1.12 < u() < 1.86 else np.zeros((0, 3)), cfg.GOLD, radius=0.12))
    burst = ghost(scene, lambda: halo(1.0, cfg.GOLD, 10, 0.30 * float(np.exp(-((u() - 1.08) / 0.16) ** 2))).move_to(eye.screen_point(aim)))
    for body in eye.bodies:
        body.keep_in_frame = False
    show(scene, eye, 0.6)
    burst.alpha = 1.0
    label = chip("a single photon", rgb_hex(505)).move_to([-5.3, 3.2, 0])
    cue(scene, t, beat_time(scene, 1) + 9.6)
    scene.play(FadeIn(label), u.to(eye, 1.0, rate_func=linear), run_time=1.7)
    cell = chip("a single cell", cfg.GOLD).move_to([4.8, 3.2, 0])
    scene.play(u.to(eye, 1.95, rate_func=linear), FadeIn(cell, rate_func=early(0.3)), run_time=1.9)
    play_in(scene, t, 2, *eye.turn(yaw=-0.10), run_time=2.0)


def _struck_grains(scene: Scene, t: float, clock, shot: MoonShot) -> None:
    """A few grains over the evening horizon: ultraviolet in, electrons out."""
    haze = ghost(scene, shot.dust(clock, count=260, near=3.0, far=26, amount=lambda: 1.0))
    rng = np.random.default_rng(cfg.SEED + 150)
    n = 9
    spots = np.column_stack([np.linspace(-6.0, 6.0, n), rng.uniform(-1.7, 1.6, n), 0 * np.arange(n)])
    size, phase, away = rng.uniform(0.18, 0.36, n), rng.uniform(0, 1, n), mu.unit([1.0, -0.14, 0.0])
    where = lambda: spots + np.column_stack([0.10 * np.sin(0.5 * clock() + 6 * phase), 0.12 * np.sin(0.7 * clock() + 9 * phase), 0 * phase])

    def drawing() -> VGroup:
        out = VGroup()
        for k, (p, r) in enumerate(zip(where(), size)):
            u = (0.55 * clock() + phase[k]) % 1.0
            out.add(_pebble(p, r, k + 40), _plus(p, 0.10 + 0.35 * r, 1.0))
            if u < 0.62:
                out.add(_wavelet(p - away * (0.2 + 5.2 * (0.62 - u)), away, cfg.UV))
            else:
                a = 0.7 + 2.0 * phase[k]
                out.add(glowing_dots((p + 4.2 * (u - 0.62) * np.array([np.cos(a), np.sin(a), 0]))[None], cfg.ELECTRON, 0.075))
        return out
    near = ghost(scene, drawing)
    scene.play(shot.fade_to(1.0), haze.fade_to(1.0), near.fade_to(1.0), run_time=0.9)
    air = chip("no air: ultraviolet gets through", cfg.UV).move_to([0, 3.4, 0])
    scene.play(FadeIn(air), *shot.move(z=6.4, rate_func=linear), run_time=0.7)
    scene.play(*shot.move(z=8.6, rate_func=linear), run_time=5.4)


def _lab(scene: Scene, t: float, clock) -> None:
    """A vacuum chamber: an ultraviolet lamp over a bed of dust, and grains that hop a few centimetres."""
    k = 0.62                                   # drawn height of one centimetre
    room = Stage(at=[-0.8, -2.15, 0], zoom=1.25, yaw=0.45, pitch=0.24, distance=20, sway=0.05)
    room.add_body(Drum((0, -0.22, 0), 2.75, 0.20, "#4B5A6C", axis=UP, stripe="#4B5A6C"))
    rng = np.random.default_rng(cfg.SEED + 151)
    r, a = 2.45 * np.sqrt(rng.uniform(0, 1, 150)), rng.uniform(0, TAU, 150)
    room.add_body(Atoms(np.column_stack([r * np.cos(a), 0.02 + 0 * r, r * np.sin(a)]), "#A2988A", 0.17)).bias = 3
    share = Knob(0.0)

    def hopping() -> np.ndarray:
        p = JUMP.at(clock(), share())
        return np.column_stack([1.7 * p[:, 0], 0.14 + k * p[:, 1], 1.5 * p[:, 2]])
    flying = room.add_body(Atoms(hopping(), cfg.DUST, 0.085))
    flying.bias = 6
    place = flying.place

    def live(stage, R, visibility):
        flying.points = hopping()
        place(stage, R, visibility)
    flying.place = live
    src = np.array([-2.6, 4.7, 0.6])
    power = Knob(0.0)
    room.add_body(Beam(src, (0, 0.1, 0), cfg.UV, r0=0.2, r1=2.1, strength=lambda: 0.11 * power()))
    axis = mu.unit(np.array([0, 0.1, 0]) - src)
    room.add_body(Drum(src - axis * 0.3, 0.32, 0.32, "#55677D", axis=axis, stripe=cfg.STEEL))
    for body in room.bodies:
        body.keep_in_frame = False
    show(scene, room, 0.6)
    where = chip(f"Colorado, {pm.HISTORY.lab_dust}", cfg.TEAL).move_to([5.2, 3.3, 0])
    scene.play(power.to(room, 1.0), FadeIn(where), run_time=0.8)
    scene.play(share.to(room, 1.0), run_time=1.6)
    post = np.array([3.05, 0, 0])
    rule = room.add_body(Segment(post, post + UP * k * JUMP.top_cm, cfg.WHITE, width=4, opacity=0.9))
    ticks = [room.add_body(Segment(post + UP * k * c, post + UP * k * c + RIGHT * 0.22, cfg.WHITE, width=3, opacity=0.9)) for c in range(int(JUMP.top_cm) + 1)]
    tag = room.add_overlay(Tag(txt(f"{fx(JUMP.top_cm)} cm", cfg.FONT["body"], cfg.WHITE), post + UP * k * JUMP.top_cm, [0.95, 0.05, 0]))
    hidden(rule, *ticks, tag)
    play_in(scene, t, 3, *[room.fade(x, 1.0) for x in (rule, *ticks, tag)], run_time=0.7)
    left = time_left(scene, t, 3) - 0.1
    if left > 0.6:
        scene.play(*room.turn(yaw=0.25), run_time=left)


def _probe() -> Stage:
    """A small eight-sided probe wrapped in solar cells, with an antenna and a dust telescope."""
    s = Stage(at=[-3.2, 1.3, 0], zoom=0.62, yaw=0.5, pitch=0.18, distance=18, spin=0.10)
    a = np.arange(8) * TAU / 8 + PI / 8
    ring = lambda r, y: np.column_stack([r * np.cos(a), np.full(8, y), r * np.sin(a)])
    faces = [tuple(range(8)), tuple(range(8, 16)), *[(k, (k + 1) % 8, 8 + (k + 1) % 8, 8 + k) for k in range(8)]]
    for y0, y1, r0, r1, tint, over in ((-1.5, -1.1, 0.8, 1.15, "#C9A24B", 1), (-1.1, 0.3, 1.15, 1.15, "#2F62AC", 2), (0.3, 1.0, 1.15, 0.8, "#3C74C4", 3)):
        s.add_body(Solid(np.vstack([ring(r0, y0), ring(r1, y1)]), faces, tint, edge="#9CC3F0")).bias = over
    s.add_body(Drum((0, 1.05, 0), 0.8, 0.05, "#8C96A3", axis=UP, stripe="#9AA6B4")).bias = 4
    s.add_body(Tube(np.array([[0, 1.1, 0], [0, 1.9, 0]]), "#C4CEDA", width=5)).bias = 5
    s.add_body(Drum((0, 1.95, 0), 0.16, 0.10, "#D5DCE4", axis=UP, stripe="#D5DCE4")).bias = 6
    s.add_body(Drum((0.45, 1.25, 0.1), 0.24, 0.20, "#D9A648", axis=(0.3, 1, 0.1), stripe="#D9A648")).bias = 5
    for body in s.bodies:
        body.keep_in_frame = False
    return s


def _suit(scene: Scene, t: float, clock) -> None:
    """White cloth, moving gently, and dust that settles on it and does not leave."""
    cloth = Cloth(scene, clock, presence=0.0)
    scene.play(cloth.fade_to(1.0), cloth.tween(cloth, "dust", 0.05), run_time=0.7)
    name = chip("space suit", cfg.WHITE).move_to([-5.6, 3.4, 0])
    scene.play(cloth.tween(cloth, "dust", 0.5, rate_func=linear), cloth.tween(cloth, "zoom", 1.15, rate_func=linear), FadeIn(name, rate_func=early(0.2)), run_time=3.6)
    finish(scene, t, fill=lambda s: [cloth.tween(cloth, "dust", 1.0, rate_func=linear), cloth.tween(cloth, "zoom", 1.45, rate_func=linear)])
