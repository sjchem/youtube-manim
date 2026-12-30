"""Scene 08 — A hill for electrons. The space between the plates becomes a 3D slope
whose height is the retarding voltage. A stream of electrons rolls up: slow ones
turn back, fast ones cross. The hill rises until, at 0.96 V, even the fastest one
stops at the very top: the stopping voltage. Then the textbook graph, current
against voltage, for faint and bright light: two heights, one starting point.
"""

from manim_scenes.photo_props import *

V0 = pm.TUBE.v0
HALF, WIDE, RISE = 3.1, 1.35, 2.9        # half length, half width, height drawn for one volt
SIDE = 5.35
SPEED = 0.62


class Scene08TheHill(Scene):
    def construct(self) -> None:
        play_scene(self)


def slope_point(x: float | np.ndarray, z, volts: float) -> np.ndarray:
    """A point on the hill: x is the fraction of the way up."""
    x = np.asarray(x, dtype=float)
    return np.stack([-HALF + 2 * HALF * x, volts * RISE * x, np.broadcast_to(z, x.shape)], axis=-1)


class Roller:
    """Electrons on seven lanes; each climbs, and crosses or rolls back, by ``Tube.place``."""

    def __init__(self, clock: Clock, volts: Knob, gap: float = 0.36, seed: int = 4) -> None:
        self.clock, self.volts = clock, volts
        rng = np.random.default_rng(cfg.SEED + seed)
        table = pm.TUBE.energies(24)
        self.k = np.concatenate([rng.permutation(table) for _ in range(12)])
        self.start = np.arange(len(self.k)) * gap
        self.z = rng.uniform(-0.85, 0.85, len(self.k)) * WIDE

    def points(self) -> np.ndarray:
        t, v = self.clock(), self.volts()
        out = []
        for k, s, z in zip(self.k, self.start, self.z):
            age = t - s
            if 0 < age < 14 and age < pm.Tube.arrival(k, -v, SPEED):
                p = slope_point(float(pm.Tube.place(age, k, -v, SPEED)), z, v)
                out.append(p + [0, 0.12, 0])
        return np.array(out) if out else np.zeros((0, 3))


def _minus() -> VGroup:
    """The sign of the collector: a round badge, so the minus cannot be read as a stray line."""
    return VGroup(Circle(radius=0.3, stroke_color=cfg.VOLTS, stroke_width=4.5, fill_color=cfg.PANEL, fill_opacity=1),
                  Line(LEFT * 0.15, RIGHT * 0.15, stroke_color=cfg.VOLTS, stroke_width=7))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "A hill for electrons")
    clock = Clock(scene)
    clock.t = 6.0
    volts = Knob(0.0)
    stage = Stage(at=[-2.2, -1.6, 0], zoom=1.11, yaw=0.49, pitch=0.46, distance=22, sway=0.035)
    xs, zs = np.linspace(0, 1, 13), np.linspace(-WIDE, WIDE, 6)
    ground = lambda: np.array([slope_point(xs, z, volts()) for z in zs])
    def wedge():
        return prism([(-HALF, -0.22), (HALF, -0.22), (HALF, volts() * RISE), (-HALF, 0)], WIDE)[0]

    _, faces = prism([(-HALF, -0.22), (HALF, -0.22), (HALF, 0), (-HALF, 0)], WIDE)
    stage.add_body(Solid(wedge, faces, "#734D34", edge="#B48253", bias=BACK - 1))
    mesh = stage.add_body(Mesh(ground, cfg.VOLTS, width=2.3, opacity=0.75, bins=2))
    mesh.bias = BACK
    stage.add_body(Curve(lambda: slope_point(xs, WIDE, volts()), cfg.VOLTS, width=3, glow=False, bias=BACK + 1))
    stage.add_body(Drum((-HALF - 0.1, 0.55, 0), 0.9, 0.06, cfg.CAESIUM, axis=(1, 0, 0), stripe=cfg.CAESIUM))
    stage.add_body(Drum(lambda: np.array([HALF + 0.35, volts() * RISE + 0.5, 0]), 0.9, 0.06, cfg.STEEL, axis=(1, 0, 0), stripe=cfg.STEEL))
    roll = Roller(clock, volts)
    crowd = stage.add_body(GlowDots(roll.points, radius=0.095))

    # --- 0. flat ground ---------------------------------------------------------------------------------------------------------
    cue(scene, t, 1.2)
    show(scene, stage, 0.9)

    # --- 1. a slope -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    minus = stage.add_overlay(Tag(_minus(), lambda: np.array([HALF + 0.35, volts() * RISE + 0.5, 0]), [0.95, 0.35, 0]))
    hidden(minus)
    scene.play(stage.fade(minus, 1.0), volts.to(stage, 0.42), *stage.turn(yaw=0.26, pitch=0.30), run_time=2.0)
    slow = txt("slow: roll back", cfg.FONT["small"], cfg.WHITE).move_to([SIDE, 0.0, 0])
    fast = txt("fast: get over", cfg.FONT["small"], cfg.KINETIC).move_to([SIDE, 0.8, 0])
    cue(scene, t, beat_time(scene, 1) + 7.2)
    scene.play(FadeIn(slow), run_time=0.6)
    cue(scene, t, beat_time(scene, 1) + 9.6)
    scene.play(FadeIn(fast), run_time=0.6)

    # --- 2. raise it --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    height = ghost(scene, live_number(volts, "volts", [SIDE, -1.35, 0], decimals=2, color=cfg.VOLTS, size=56))
    scene.play(FadeOut(slow), FadeOut(fast), height.fade_to(1.0), run_time=0.5)
    scene.play(volts.to(stage, 0.72, rate_func=linear), run_time=3.2)
    scene.play(volts.to(stage, V0, rate_func=linear), run_time=2.4)
    # one last electron, the fastest of all
    u = Knob(0.0)
    top_time = pm.Tube.arrival(V0 * 0.99999, -V0, SPEED) / 2 + 1e-6
    ride = lambda: slope_point(float(np.clip(pm.Tube.place(u() * 2 / (SPEED * np.sqrt(V0)), V0, -V0, SPEED), 0, 1)), 0.0, volts()) + np.array([0, 0.15, 0])
    champion = stage.add_body(GlowDots(lambda: ride()[None], cfg.KINETIC, radius=0.17))
    crowd.presence = 0.35
    play_in(scene, t, 3, u.to(stage, 1.0, rate_func=linear), run_time=3.6)

    # --- 3. the stopping voltage ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    name = txt("stopping voltage", cfg.FONT["body"], cfg.VOLTS).move_to([SIDE - 0.1, 1.55, 0])
    value = boxed(eq(rf"V_0 = {fx(V0, 2)}\ \text{{V}}", cfg.FONT["section"], cfg.VOLTS), cfg.VOLTS).move_to([SIDE - 0.1, 0.4, 0])
    scene.play(FadeIn(name), height.fade_to(0.0), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 3.4)
    scene.play(FadeIn(value), run_time=0.6)
    energy = VGroup(txt("fastest electrons:", cfg.FONT["small"], cfg.WHITE), txt(f"{fx(V0, 2)} eV", cfg.FONT["section"], cfg.KINETIC)).arrange(DOWN, buff=0.2).move_to([SIDE - 0.1, -1.5, 0])
    cue(scene, t, beat_time(scene, 3) + 8.2)
    scene.play(FadeIn(energy, shift=UP * 0.1), run_time=0.7)

    # --- 4. the textbook graph -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.6)
    axes = plot_axes((-1.3, 2.3), (0, 1.15), x_length=11.0, y_length=5.0, at=[-0.4, 0.15, 0], x_label="V", y_label="I", x_color=cfg.VOLTS, y_color=cfg.CURRENT)
    zero = dashed_path(axes.c2p(0, 0), axes.c2p(0, 1.1), cfg.MUTED, 2.5, 0.6)
    zero_name = txt("0", cfg.FONT["tiny"], cfg.MUTED).next_to(axes.c2p(0, 0), DOWN, buff=0.2)
    scene.play(FadeIn(axes), FadeIn(zero), FadeIn(zero_name), run_time=0.7)
    draw = lambda b, w: curve_on(axes, lambda v: pm.TUBE.current(v, b), -V0, 2.15, cfg.UV if b < 0.7 else rgb_hex(pm.VIOLET.nm), w)
    low, high = draw(0.5, 7), draw(1.0, 7)
    dim_name = txt("faint light", cfg.FONT["small"], cfg.UV).next_to(axes.c2p(1.75, 0.5), UP, buff=0.2)
    lit_name = txt("bright light", cfg.FONT["small"], mu.mix(rgb_hex(400), cfg.WHITE, 0.35)).next_to(axes.c2p(1.75, 1.0), UP, buff=0.2)
    scene.play(Create(low), run_time=1.5)
    scene.play(FadeIn(dim_name), Create(high), run_time=1.5)
    scene.play(FadeIn(lit_name), run_time=0.4)
    spot = glow_dot(axes.c2p(-V0, 0), cfg.VOLTS, 0.17)
    tag = VGroup(txt("same start", cfg.FONT["small"], cfg.VOLTS), eq(rf"-V_0 = -{fx(V0, 2)}\ \text{{V}}", cfg.FONT["label"], cfg.VOLTS)).arrange(DOWN, buff=0.16).next_to(axes.c2p(-V0, 0), DOWN, buff=0.3)
    cue(scene, t, beat_time(scene, 4) + 7.4)
    scene.play(FadeIn(spot, scale=0.5), FadeIn(tag), run_time=0.7)
    small = note("curve shapes: schematic", [4.8, -3.3, 0])
    scene.play(FadeIn(small), run_time=0.4)
    finish(scene, t, fill=lambda s: [spot.animate(rate_func=there_and_back).scale(1.5)])
