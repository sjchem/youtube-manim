"""Scene 08 — Too early. A crystal of metal under a lamp that is dimmed again and
again: fewer electrons, never later. In 1928 the light becomes a train of very short
flashes. Then a road through time: every gate is ten times shorter than the last. The
camera starts at the wave's answer, half a year, and flies through a day, an hour, a
second, a millionth, to a stopwatch at three billionths of a second, where electrons
are already far ahead. The number of times too early is written out in zeros, and the
third promise falls.
"""

from manim_scenes.moon_props import *

ROAD, C = pm.ROAD, pm.CLOCK
STEP = 7.0                      # world distance between two gates
WIDE, TALL = 3.3, 3.5
EYE = 1.45                      # height of the camera above the road


class Scene08TooEarly(Scene):
    def construct(self) -> None:
        play_scene(self)


class TimeRoad:
    """The road, drawn by its own small camera. ``s`` is the camera's place, in gates."""

    FOCAL = 5.4

    def __init__(self, clock, s: Knob) -> None:
        self.clock, self.s = clock, s
        self.names = {g: txt(name, 60, self.tint(g)) for g, name in ROAD.signs}
        rng = np.random.default_rng(cfg.SEED + 88)
        n = 420
        side = rng.choice([-1, 1], n)
        self.stars = np.column_stack([side * rng.uniform(4.5, 26, n), rng.uniform(-3, 17, n), rng.uniform(-10, 21 * STEP, n)])

    @staticmethod
    def tint(gate: float) -> str:
        if gate == 0:
            return cfg.WAVE
        return cfg.GOLD if gate > 15.5 else cfg.WHITE

    def project(self, p: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Screen points and depths. x to the right, y up, z along the road."""
        p = np.atleast_2d(np.asarray(p, dtype=float))
        z = np.maximum(p[:, 2] - self.s() * STEP, 1e-3)
        k = self.FOCAL / z
        return np.column_stack([p[:, 0] * k, (p[:, 1] - EYE) * k - 0.2, 0 * z]), p[:, 2] - self.s() * STEP

    def draw(self) -> VGroup:
        out = VGroup()
        here = self.s() * STEP
        # stars
        q, d = self.project(self.stars)
        for lo, hi, r, a in ((1.5, 20, 0.035, 0.85), (20, 50, 0.022, 0.6), (50, 999, 0.014, 0.4)):
            on = (d > lo) & (d <= hi) & (np.abs(q[:, 0]) < 8.6) & (np.abs(q[:, 1]) < 4.9)
            out.add(dots(q[on], cfg.WHITE, r, a))
        # road: two bright edges, rails and cross ties that run toward us
        far = here + 95
        near = here + 1.2
        for x, w, a in ((-WIDE, 4.5, 0.9), (WIDE, 4.5, 0.9), (-WIDE / 3, 2, 0.35), (WIDE / 3, 2, 0.35)):
            line = self.project([[x, 0, near], [x, 0, far]])[0]
            out.add(polyline(line, cfg.CYAN, w * 3, 0.10 * a), polyline(line, cfg.CYAN, w, a))
        for z in np.arange(np.ceil(near / (STEP / 4)), far / (STEP / 4)) * STEP / 4:
            depth = z - here
            out.add(polyline(self.project([[-WIDE, 0, z], [WIDE, 0, z]])[0], cfg.CYAN, 2, 0.45 * np.exp(-depth / 26)))
        # gates, far ones first
        signs = dict(ROAD.signs)
        gates = sorted({float(k) for k in range(0, 16)} - {0.0} | set(signs), reverse=True)
        for g in gates:
            depth = (g - self.s()) * STEP
            if not 1.0 < depth < 62:
                continue
            tint, named = self.tint(g) if g in signs else "#5E86A8", g in signs
            fade = float(np.clip((62 - depth) / 16, 0, 1) * np.clip((depth - 1.0) / 1.6, 0, 1))
            arch = self.project([[-WIDE, 0, g * STEP], [-WIDE, TALL, g * STEP], [WIDE, TALL, g * STEP], [WIDE, 0, g * STEP]])[0]
            w = float(np.clip(46 / depth, 1.4, 9)) * (1.0 if named else 0.55)
            out.add(polyline(arch, tint, w * 3.2, 0.13 * fade), polyline(arch, tint, w, fade * (1.0 if named else 0.65)))
            if named:
                size = 0.62 * self.FOCAL / depth
                if 0.10 < size < 1.6:
                    label = self.names[g].copy()
                    label.set_height(max(label.height, 0.35) * size * 1.5).move_to(self.project([[0, TALL + 0.62, g * STEP]])[0][0])
                    label.set_opacity(fade)
                    for m in label.get_family():
                        m._tile_label = m._is_decorative = True
                    out.add(label)
        return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08")
    clock = Clock(scene)
    violet = rgb_hex(pm.VIOLET.nm)

    # --- 0. dimmer and dimmer, then flashes --------------------------------------------------------------------------------------------
    stage = Stage(at=[0, -1.75, 0], zoom=1.42, yaw=0.55, pitch=0.34, distance=20, sway=0.06)
    lit = Knob(1.0)
    pulse = Knob(-1.0)                       # ≥ 0: the flash is on its way down (0..1), then electrons fly (1..2)
    src = np.array([-3.6, 4.6, 0.6])
    beamy = Knob(1.0)
    stage.add_body(Atoms(slab(9, 2, 7, 0.52), cfg.CAESIUM, 0.25, light=lambda: (cfg.UV, 0.65 * beamy() * lit() + 0.9 * float(np.exp(-((pulse() - 1.0) / 0.10) ** 2)), (0, 0, 0), 1.6)))
    beam = stage.add_body(Beam(src, (0, 0.3, 0), violet, r0=0.16, r1=1.35, strength=lambda: 0.22 * lit() * beamy()))
    rng = np.random.default_rng(cfg.SEED + 81)
    n = 40
    home = np.column_stack([rng.uniform(-1.2, 1.2, n), np.full(n, 0.3), rng.uniform(-1.0, 1.0, n)])
    way = np.column_stack([rng.uniform(-0.55, 0.75, n), np.ones(n), rng.uniform(-0.4, 0.4, n)])
    phase, rank = rng.uniform(0, 1, n), rng.permutation(n) / n
    speed = rng.uniform(0.6, 1.0, n)

    def steady() -> np.ndarray:
        s = (clock() / 1.6 + phase) % 1.0
        on = (rank < lit() * beamy()) & (beamy() > 0.02)
        return (home + way * (4.4 * speed * s)[:, None])[on]

    def burst() -> np.ndarray:
        s = pulse() - 1.0
        return home + way * (4.4 * speed * s)[:, None] if 0 < s < 1 else np.zeros((0, 3))
    stage.add_body(GlowDots(steady, radius=0.08))
    stage.add_body(GlowDots(burst, radius=0.08))
    fly = np.array([0, 0.35, 0]) - src
    shell = lambda: src + fly * float(np.clip(pulse(), 0, 1))
    flash = stage.add_body(Disc(shell, lambda: 0.35 + 0.95 * float(np.clip(pulse(), 0, 1)), cfg.UV, normal=mu.unit(fly), opacity=0.34))
    flash.bias = TOP / 2
    hidden(flash)
    show(scene, stage, 0.8)
    label = txt("dimmer…", cfg.FONT["body"], cfg.UV).move_to([5.4, 2.7, 0])
    scene.play(FadeIn(label), lit.to(stage, 0.45), run_time=1.6)
    scene.play(lit.to(stage, 0.18), run_time=1.8)
    scene.play(lit.to(stage, 0.07), run_time=1.6)
    cue(scene, t, 7.0)
    who = chip("Lawrence & Beams  ·  1928", cfg.TEAL).move_to([-4.4, 3.45, 0])
    scene.play(FadeOut(label), beamy.to(stage, 0.0), FadeIn(who), run_time=0.7)
    while time_left(scene, t, 1) > 1.7:
        pulse.value, flash.presence = 0.0, 1.0
        scene.play(pulse.to(stage, 1.0, rate_func=linear), run_time=0.55)
        flash.presence = 0.0
        scene.play(pulse.to(stage, 2.0, rate_func=linear), run_time=0.95)
    pulse.value = -1.0

    # --- 1. the road ----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.6)
    s = Knob(-3.6)
    road = TimeRoad(clock, s)
    view = ghost(scene, road.draw)
    scene.play(view.fade_to(1.0), s.to(view, -3.0, rate_func=linear), run_time=1.0)
    scene.play(s.to(view, -1.55, rate_func=smooth), run_time=6.2)
    says = txt("the old model predicts this wait", cfg.FONT["body"], cfg.WAVE).move_to([0, -3.35, 0])
    cue(scene, t, beat_time(scene, 1) + 8.0)
    scene.play(FadeIn(says), run_time=0.6)
    play_in(scene, t, 2, s.to(view, -1.30, rate_func=linear), run_time=4.0)

    # --- 2. fly ----------------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    # (seconds into the beat, camera): each named gate passes as it is spoken
    last = ROAD.gate(C.beams)
    marks = np.array([[0.0, -1.30], [1.0, 1.9], [2.0, 3.3], [3.1, 6.7], [4.8, 9.8], [6.3, 12.9], [8.6, last - 1.35], [10.2, last - 1.15], [16.0, last - 1.0]])
    from scipy.interpolate import PchipInterpolator
    track = PchipInterpolator(marks[:, 0], marks[:, 1])
    now = Knob(0.0)
    s.__class__ = _Follower
    s.source = lambda: float(track(now()))
    ahead = ghost(scene, lambda: _runaways(road, clock(), now()))
    ahead.alpha = 1.0
    scene.play(now.to(view, 8.6, rate_func=linear), FadeOut(says, rate_func=early(0.08)), run_time=8.6)
    turn = lambda: 0.02 + 0.004 * np.sin(clock())
    watch = ghost(scene, stopwatch([-5.1, -0.7, 0], 1.15, turn, cfg.GOLD))
    scene.play(watch.fade_to(1.0), now.to(view, 9.4, rate_func=linear), run_time=0.8)
    out = result_label("already out", cfg.ELECTRON).move_to([5.0, -0.7, 0])
    cue(scene, t, beat_time(scene, 2) + 11.2)
    scene.play(FadeIn(out, scale=1.15), now.to(view, 12.0, rate_func=linear), run_time=0.7)
    play_in(scene, t, 3, now.to(view, 16.0, rate_func=linear), run_time=3.8)

    # --- 3. a million billion times --------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(view.fade_to(0.08), ahead.fade_to(0.20), watch.fade_to(0.0), FadeOut(out), run_time=0.5)
    number = txt("Over a million billion", 76, cfg.WHITE).move_to([0, 0.85, 0])
    under = txt("times sooner than predicted", cfg.FONT["section"], cfg.GOLD).move_to([0, -0.55, 0])
    scene.play(FadeIn(number, shift=UP * 0.12), run_time=1.1)
    scene.play(FadeIn(under, shift=UP * 0.1), run_time=0.6)
    card = promise(3, PROMISES[2]).move_to([0, -2.6, 0])
    cue(scene, t, beat_time(scene, 3) + 5.6)
    scene.play(FadeIn(card), run_time=0.5)
    scene.play(Create(strike(card.label)), card.back.animate.set_stroke(cfg.RED), run_time=0.6)
    finish(scene, t, fill=lambda k: [number.animate(rate_func=linear).scale(1.05), under.animate(rate_func=linear).scale(1.05)])


class _Follower(Knob):
    """A knob that takes its value from another one."""

    source: Callable[[], float]

    def __call__(self) -> float:
        return self.source()


def _runaways(road: TimeRoad, t: float, now: float) -> VGroup:
    """Electrons far ahead on the road, past the last gate."""
    if now < 7.0:
        return VGroup()
    rng = np.random.default_rng(cfg.SEED + 8)
    n = 26
    z0 = ROAD.gate(C.beams) * STEP + 1.5
    s = (t * 0.22 + rng.uniform(0, 1, n)) % 1.0
    p = np.column_stack([rng.uniform(-2.6, 2.6, n), rng.uniform(0.3, 3.0, n), z0 + 34 * s])
    q, d = road.project(p)
    out = VGroup()
    a = min((now - 7.0) / 1.5, 1.0)
    for lo, hi in ((0, 12), (12, 22), (22, 99)):
        on = (d > lo) & (d <= hi)
        if on.any():
            out.add(glowing_dots(q[on], cfg.ELECTRON, float(np.clip(0.85 / d[on].mean(), 0.03, 0.12)), a))
    return out
