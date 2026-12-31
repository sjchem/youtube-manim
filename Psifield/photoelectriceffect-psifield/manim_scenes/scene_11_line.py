"""Scene 11 — The straight line. A glowing slope of voltage in 3D: electrons roll up it,
the slow ones turn back, the fast ones get over. The slope rises until the fastest
stops exactly at the top. Then five slopes stand side by side, one for every colour
Millikan could use; each rises only as high as it must. The camera swings round to the
front, and the five tops lie on one straight line. Its slope is Planck's constant. The
line dims, and the words of the same paper appear: the theory is abandoned.
"""

from manim_scenes.moon_props import *
from manim_scenes.stage3d import prism

V0 = pm.TUBE.v0
HALF, WIDE, RISE = 3.4, 1.6, 2.9        # the single hill: half length, half width, height drawn for one volt
SPEED = 0.62
H = pm.HILLS
GAP_X, UP_Y = 6.1, 3.3                  # five hills: width of the row (half), height for one volt


class Scene11Line(Scene):
    def construct(self) -> None:
        play_scene(self)


def slope_point(x, z, volts: float) -> np.ndarray:
    """A point on the single hill; x is the fraction of the way up."""
    x = np.asarray(x, dtype=float)
    return np.stack([-HALF + 2 * HALF * x, volts * RISE * x, np.broadcast_to(z, x.shape)], axis=-1)


class Roller:
    """Electrons on many lanes; each climbs, and crosses or rolls back, by ``Tube.place``."""

    def __init__(self, clock: Clock, volts: Knob, gap: float = 0.26, seed: int = 4) -> None:
        self.clock, self.volts = clock, volts
        rng = np.random.default_rng(cfg.SEED + seed)
        table = pm.TUBE.energies(24)
        table[np.argmax(table)] = 0.995 * V0          # one in 24 is as fast as the light allows: it only just fails at V0
        self.k = np.concatenate([rng.permutation(table) for _ in range(16)])
        self.start = np.arange(len(self.k)) * gap
        self.z = rng.uniform(-0.85, 0.85, len(self.k)) * WIDE

    def points(self) -> np.ndarray:
        t, v, out = self.clock(), self.volts(), []
        for k, s, z in zip(self.k, self.start, self.z):
            age = t - s
            if 0 < age < 14 and age < pm.Tube.arrival(k, -v, SPEED):
                out.append(slope_point(float(pm.Tube.place(age, k, -v, SPEED)), z, v) + [0, 0.12, 0])
        return np.array(out) if out else np.zeros((0, 3))


def row_x(f) -> np.ndarray:
    """Place of a frequency (10¹⁴ Hz) along the row of hills."""
    lo, hi = H.frequencies[0], H.frequencies[-1]
    return -GAP_X * 0.80 + 1.60 * GAP_X * (np.asarray(f) - lo) / (hi - lo)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "11")
    clock = Clock(scene)
    clock.t = 7.0

    # --- 0. a hill of voltage ----------------------------------------------------------------------------------------------------------
    volts = Knob(0.0)
    stage = Stage(at=[-0.3, -1.75, 0], zoom=1.22, yaw=0.55, pitch=0.44, distance=22, sway=0.03)
    xs, zs = np.linspace(0, 1, 15), np.linspace(-WIDE, WIDE, 7)
    shape = lambda: prism([(-HALF, -0.22), (HALF, -0.22), (HALF, volts() * RISE), (-HALF, 0)], WIDE)[0]
    faces = prism([(-HALF, -0.22), (HALF, -0.22), (HALF, 0), (-HALF, 0)], WIDE)[1]
    stage.add_body(Solid(shape, faces, "#7A4F30", edge="#B48253", bias=BACK - 1))
    stage.add_body(Mesh(lambda: np.array([slope_point(xs, z, volts()) for z in zs]), cfg.VOLTS, width=2.3, opacity=0.8, bins=2)).bias = BACK
    stage.add_body(Curve(lambda: slope_point(xs, WIDE, volts()), cfg.VOLTS, width=4, glow=True, bias=BACK + 1))
    stage.add_body(Drum((-HALF - 0.1, 0.55, 0), 1.0, 0.06, cfg.CAESIUM, axis=(1, 0, 0), stripe=cfg.CAESIUM))
    roll = Roller(clock, volts)
    crowd = stage.add_body(GlowDots(roll.points, radius=0.10))
    show(scene, stage, 0.9)
    cue(scene, t, 4.2)
    scene.play(volts.to(stage, 0.42), *stage.turn(yaw=0.32, pitch=0.30), run_time=2.2)
    word = chip("voltage pushes back", cfg.VOLTS).move_to([4.75, -2.75, 0])
    scene.play(FadeIn(word), run_time=0.5)
    slow = txt("slow: back down", cfg.FONT["body"], cfg.WHITE).move_to([-4.6, 2.6, 0])
    fast = txt("fast: over the top", cfg.FONT["body"], cfg.KINETIC).move_to([4.2, 2.6, 0])
    cue(scene, t, 9.6)
    scene.play(FadeIn(slow), run_time=0.5)
    cue(scene, t, 11.4)
    play_in(scene, t, 1, FadeIn(fast), run_time=0.5)

    # --- 1. raise it ---------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(slow), FadeOut(fast), FadeOut(word), volts.to(stage, 0.75, rate_func=linear), run_time=2.0)
    scene.play(volts.to(stage, V0, rate_func=linear), run_time=1.6)
    u = Knob(0.0)
    ride = lambda: slope_point(float(np.clip(pm.Tube.place(u() * 2 / (SPEED * np.sqrt(V0)), V0, -V0, SPEED), 0, 1)), 0.0, volts()) + np.array([0, 0.15, 0])
    stage.add_body(GlowDots(lambda: ride()[None], cfg.KINETIC, radius=0.19))
    scene.play(u.to(stage, 1.0, rate_func=linear), stage.fade(crowd, 0.35), run_time=3.2)
    height = stage.add_overlay(Vector(lambda: np.array([HALF + 0.55, 0, 0]), lambda: np.array([HALF + 0.55, volts() * RISE, 0]), cfg.KINETIC, width=0.12))
    hidden(height)
    play_in(scene, t, 2, stage.fade(height, 1.0), run_time=0.6)

    # --- 2. the prediction -------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, clock.motor, run_time=0.5)
    row = Stage(at=[0, -1.95, 0], zoom=0.92, yaw=0.62, pitch=0.34, distance=26)
    row.add_body(Grid((0, -0.02, 0), (1, 0, 0), (0, 0, 1), (-7.2, 7.2), (-2.8, 3.2), step=0.6, opacity=0.4)).bias = BACK - 5
    rise, tops = [Knob(0.0) for _ in H.waves], []
    hues = [rgb_hex(w) for w in H.waves]
    centres = row_x(H.frequencies)
    for x, top, r, hue in zip(centres, H.heights, rise, hues):
        w = 0.62
        verts = lambda x=x, top=top, r=r: np.array([[x - w, 0, 2.3], [x + w, 0, 2.3], [x + w, 0, -1.2], [x - w, 0, -1.2],
                                                     [x - w, max(top * UP_Y * r(), 0.01), -1.2], [x + w, max(top * UP_Y * r(), 0.01), -1.2]])
        row.add_body(Solid(verts, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (0, 4, 3)], mu.shade(hue, 0.62), edge=mu.mix(hue, cfg.WHITE, 0.35)))
        point = lambda x=x, top=top, r=r: np.array([x, top * UP_Y * r(), -1.2])
        tops.append(row.add_body(GlowDots(lambda p=point: p()[None], hue, radius=0.17)))
    ends = np.array([[x, y * UP_Y, -1.2] for x, y in ((row_x(pm.CAESIUM.threshold), 0.0), (centres[-1] + 0.75, H.heights[-1] + pm.H_EV * 1e14 * 0.75 * (H.frequencies[-1] - H.frequencies[0]) / (1.6 * GAP_X)))])
    dash = np.linspace(0, 1, 60)
    guess = [row.add_body(Segment(ends[0] + (ends[1] - ends[0]) * a, ends[0] + (ends[1] - ends[0]) * b, cfg.WHITE, width=3.5, opacity=0.8)) for a, b in zip(dash[::2], dash[1::2])]
    for g in guess:
        g.bias = TOP / 2
    hidden(*guess, *tops)
    show(scene, row, 0.6)
    claim = chip("Einstein's prediction: a straight line", cfg.WHITE).move_to([-3.4, 3.3, 0])
    model = txt("caesium model", cfg.FONT["small"], cfg.MUTED).move_to([4.75, 3.3, 0])
    cue(scene, t, beat_time(scene, 2) + 3.4)
    scene.play(LaggedStart(*[row.fade(g, 1.0) for g in guess], lag_ratio=0.06), run_time=2.6)
    play_in(scene, t, 3, FadeIn(claim), FadeIn(model), *row.turn(yaw=0.50), run_time=1.6)

    # --- 3. one colour, then another --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    climb = Knob(0.0)
    which = {"k": 0}

    def climber() -> np.ndarray:
        k, a = which["k"], climb()
        x, top = centres[k], H.heights[k] * UP_Y
        return np.array([[x, top * a + 0.16, 2.3 - 3.5 * a]]) if a > 0.01 else np.zeros((0, 3))
    row.add_body(GlowDots(climber, cfg.ELECTRON, radius=0.13))
    each = (time_left(scene, t, 4) - 0.2) / len(rise)
    for k, r in enumerate(rise):
        which["k"], climb.value = k, 0.0
        scene.play(r.to(row, 1.0, rate_func=early(0.55)), climb.to(row, 1.0, rate_func=smooth), row.fade(tops[k], 1.0, rate_func=late(0.35)), run_time=each)
    climb.value = 0.0

    # --- 4. a straight line --------------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    grow = Knob(0.0)
    line = row.add_body(Curve(lambda: np.array([ends[0], ends[0] + (ends[1] - ends[0]) * max(grow(), 1e-3)]), cfg.GOLD, width=9, bias=TOP - 2))
    for m in tops:
        m.bias = TOP
    axis = txt("Higher light frequency →", cfg.FONT["small"], cfg.MUTED).move_to([0, -3.30, 0])
    play_in(scene, t, 5, grow.to(row, 1.0), *row.turn(yaw=0.0, pitch=0.05),
            FadeOut(claim, rate_func=early(0.3)), FadeIn(axis, rate_func=late(0.45)),
            *[row.fade(g, 0.0) for g in guess], run_time=2.2)

    # --- 5. Planck's constant -------------------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    slope = result_label("its slope: Planck's constant", cfg.GOLD).move_to([-2.9, 2.9, 0])
    scene.play(FadeIn(slope, shift=UP * 0.1), run_time=0.7)
    mant = pm.HISTORY.millikan_h * 1e34
    note_ = psi_note(f"Millikan, 1916:  h = {fx(mant, 2)}      today:  {fx(pm.H * 1e34, 2)}").move_to([-2.9, 1.85, 0])
    cue(scene, t, beat_time(scene, 5) + 2.6)
    scene.play(FadeIn(note_), run_time=0.6)
    unit = note(r"× 10⁻³⁴ joule seconds", [-2.9, 1.05, 0])
    scene.play(FadeIn(unit), run_time=0.4)
    cue(scene, t, beat_time(scene, 5) + 8.6)
    right = result_label("the equation is right", cfg.GREEN, cfg.FONT["section"]).move_to([-2.9, 2.9, 0])
    scene.play(FadeOut(slope), FadeOut(note_), FadeOut(unit), run_time=0.4)
    scene.play(FadeIn(right, scale=1.12), *row.turn(yaw=-0.22, pitch=0.14), run_time=1.4)
    play_in(scene, t, 6, *row.turn(yaw=-0.34, pitch=0.18), run_time=4.4)

    # --- 6. abandoned -----------------------------------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(right, axis, model)), row.fade(row, 0.12), run_time=0.7)
    who = portrait("millikan", "Robert Millikan", "1916", 3.3, [-5.0, 0.2, 0])
    scene.play(FadeIn(who), run_time=0.8)
    quote = VGroup(txt("“…now been pretty", cfg.FONT["title"], cfg.WHITE), txt("generally abandoned”", cfg.FONT["title"], cfg.WAVE)).arrange(DOWN, buff=0.28).move_to([2.2, 0.6, 0])
    cue(scene, t, beat_time(scene, 6) + 5.2)
    scene.play(FadeIn(quote[0], shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(quote[1], shift=UP * 0.1), run_time=0.7)
    finish(scene, t, row, drift=0.12)
