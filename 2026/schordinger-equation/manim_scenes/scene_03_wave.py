"""Scene 03 — An electron is a wave. De Broglie, 1924: a small ball opens into a
travelling wave. Then a 3D bench: electrons fly through a thin gold film to a screen.
First the soft spot that little balls would leave, then what electrons really draw:
rings, in the ratios of the metal's lattice planes. A live wave shortens as its
electron speeds up, λ = h/p. Last, a simulated microscope view of the rows of atoms
in a 6 nm dot.
"""

from manim_scenes.sch_props import *

FILM, SCREEN = -1.4, 3.0          # positions along the beam
RING = 1.02                       # screen radius of the first ring
SHOWN = 1500


class Scene03ElectronWave(Scene):
    def construct(self) -> None:
        play_scene(self)


def ball_to_wave(x: float, spread: float, t: float, y: float = 0.2) -> VGroup:
    """A dot (spread = 0) that opens into a travelling packet of waves (spread = 1)."""
    s = np.linspace(-1, 1, 260)
    wide = 0.25 + 3.9 * spread
    env = np.exp(-(s / 0.42) ** 2)
    out = VGroup()
    if spread > 0.02:
        out.add(curve(x + wide * s, y + 1.15 * spread * env * np.sin(2 * np.pi * (wide * s / 0.85 - 1.2 * t)), cfg.ELECTRON, 5, opacity=min(1.0, 2 * spread)))
    if spread < 0.98:
        out.add(glowing_dots(np.array([[x, y, 0]]), cfg.ELECTRON, 0.24, 1 - spread))
    return out


def on_screen(hits: np.ndarray) -> np.ndarray:
    """Landing points (in units of the first ring) as world points on the screen."""
    return np.column_stack([np.full(len(hits), SCREEN - 0.05), RING * hits[:, 0], RING * hits[:, 1]])


def flight(targets: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Electrons on their way: straight to the film, then to their own target. ``u`` in 0..1."""
    x = -5.6 + (SCREEN + 5.6) * u
    after = np.clip((x - FILM) / (SCREEN - FILM), 0, 1)
    return np.column_stack([x, targets[:, 1] * after, targets[:, 2] * after])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03")
    clock = Clock(scene)

    # --- 0. de Broglie ------------------------------------------------------------------------------------------
    x, spread = Knob(0.6), Knob(0.0)
    pulse = ghost(scene, lambda: ball_to_wave(x(), spread(), clock(), 0.5))
    scene.play(pulse.fade_to(1.0), run_time=0.6)
    scene.play(x.to(pulse, 3.4), run_time=2.0)
    face = portrait("de_broglie", "Louis de Broglie", "1924", 3.3, [-4.6, 0.3, 0])
    cue(scene, t, 5.0)
    scene.play(FadeIn(face), run_time=0.8)
    cue(scene, t, 8.4)
    ask = txt("a wave?", cfg.FONT["title"], cfg.ELECTRON).move_to([3.4, -2.2, 0])
    scene.play(spread.to(pulse, 1.0), FadeIn(ask, rate_func=late(0.5)), run_time=2.0)

    # --- 1. rings -----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    s = Stage(at=[-0.3, 0.2, 0], zoom=1.12, yaw=0.62, pitch=0.24, distance=20, sway=0.04)
    gun = s.add_body(Drum((-5.9, 0, 0), 0.42, 0.55, "#55677D", axis=(1, 0, 0), stripe=cfg.STEEL))
    gun.keep_in_frame = False          # the camera leaves it behind when it closes in on the rings
    s.add_body(Drum((FILM, 0, 0), 0.95, 0.025, "#D9B44A", axis=(1, 0, 0), stripe="#E8CB74"))
    s.add_body(Hoop((FILM, 0, 0), 1.02, cfg.STEEL, axis=(1, 0, 0)))
    back = s.add_body(Block((SCREEN + 0.06, 0, 0), (0.12, 4.9, 4.9), "#0E3148", edge=cfg.MUTED))
    back.bias = -30
    smear, rings = on_screen(pm.RINGS.smear(500)), on_screen(pm.RINGS.hits(SHOWN))
    n_balls, n_rings, which = Knob(0.0), Knob(0.0), Knob(0.0)
    balls = s.add_body(GlowDots(lambda: smear[: int(n_balls())], cfg.MUTED, 0.035, bias=-20))
    marks = s.add_body(GlowDots(lambda: rings[: int(n_rings())], cfg.ELECTRON, 0.032, bias=-20))
    phase = np.arange(46) * 0.6180339887 % 1
    rng = np.random.default_rng(cfg.SEED + 3)
    pick = rng.integers(0, 500, 46)

    def flying() -> np.ndarray:
        u = (clock() * 0.55 + phase) % 1.0
        targets = (smear if which() < 0.5 else rings)[pick]
        return flight(targets, u)
    beam = s.add_body(GlowDots(flying, cfg.ELECTRON, 0.055))
    show(scene, s, 0.8)
    film = txt("thin metal film", cfg.FONT["small"], cfg.GOLD).move_to([-2.0, -2.9, 0])
    cue(scene, t, beat_time(scene, 1) + 3.6)
    scene.play(FadeIn(film), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 5.2)
    guess = txt("little balls", cfg.FONT["body"], cfg.MUTED).move_to([4.6, 3.55, 0])
    scene.play(FadeIn(guess, rate_func=early(0.3)), n_balls.to(s, 500, rate_func=linear), run_time=2.6)
    cue(scene, t, beat_time(scene, 1) + 8.6)
    scene.play(FadeOut(guess), s.fade(balls, 0.0), which.to(s, 1.0, rate_func=lambda a: float(a > 0.5)), run_time=0.5)
    real = txt("electrons", cfg.FONT["body"], cfg.ELECTRON).move_to([4.6, 3.55, 0])
    play_in(scene, t, 2, FadeIn(real, rate_func=early(0.2)), n_rings.to(s, SHOWN, rate_func=linear), run_time=5.4)

    # --- 2. so it has a wavelength ------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(film), FadeOut(real), s.fade(beam, 0.35), run_time=0.4)
    scene.play(*s.turn(yaw=1.05, pitch=0.12), s.glide([-1.9, 0.0, 0]), s.zoom_to(1.3), run_time=2.2)
    word = txt("a wavelength", cfg.FONT["section"], cfg.ELECTRON).move_to([-5.4, 3.3, 0])
    scene.play(FadeIn(word), run_time=0.6)
    play_in(scene, t, 3, *s.turn(yaw=1.12, rate_func=linear), run_time=1.6)

    # --- 3. faster, shorter -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, clock.motor, run_time=0.5)
    lam = Knob(4.2)
    run = SimpleNamespace(phase=0.0)
    motor = VMobject()

    def turn_over(_m, dt):
        run.phase += 2.6 * dt / lam() ** 2           # crests move with speed ∝ 1/λ
    motor.add_updater(turn_over)
    scene.add(motor)
    xs = np.linspace(-7.2, 7.2, 700)
    ride = ghost(scene, lambda: curve(xs, 1.55 + 0.95 * np.sin(2 * np.pi * (xs / lam() - run.phase)), cfg.ELECTRON, 6))
    speed = lambda: 1.0 / lam()
    gauge = ghost(scene, lambda: VGroup(Line([-3.2, -0.45, 0], [3.2, -0.45, 0], stroke_color=cfg.MUTED, stroke_width=10, stroke_opacity=0.4),
                                        Line([-3.2, -0.45, 0], [-3.2 + 6.4 * speed() * 0.95, -0.45, 0], stroke_color=cfg.BEND, stroke_width=10),
                                        glow_dot([-3.2 + 6.4 * speed() * 0.95, -0.45, 0], cfg.BEND, 0.16)))
    name = txt("speed", cfg.FONT["body"], cfg.BEND).move_to([-4.5, -0.45, 0])
    scene.play(ride.fade_to(1.0), gauge.fade_to(1.0), FadeIn(name), run_time=0.6)
    scene.play(lam.to(ride, 1.1, rate_func=smooth), run_time=3.4)
    rule = boxed(paint(eq([r"\lambda", "=", r"\frac{h}{p}"], cfg.FONT["title"]), {0: cfg.ELECTRON, 2: cfg.BEND}), cfg.GOLD, buff=0.22).move_to([0, -2.6, 0])
    scene.play(FadeIn(rule, shift=UP * 0.1), run_time=0.6)
    if time_left(scene, t, 4) > 1.0:
        play_in(scene, t, 4, lam.to(ride, 2.4), run_time=2.0)

    # --- 4. rows of atoms ---------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    near = Knob(0.0)
    side = lambda: 6.4 + 0.5 * near()
    spot = [-2.4, 0.05, 0]
    view = picture(scene, lambda px: microscope_pixels(pm.RED.size, px, 4.0), side, spot, px=640)
    frame = ghost(scene, lambda: VGroup(Square(side_length=side(), stroke_color=cfg.MUTED, stroke_width=4).move_to(spot)))
    scene.play(view.fade_to(1.0), frame.fade_to(1.0), run_time=0.9)
    words = VGroup(txt("rows of atoms", cfg.FONT["section"], cfg.WHITE), txt("inside one dot", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([4.7, 0.6, 0])
    cue(scene, t, beat_time(scene, 4) + 4.4)
    scene.play(FadeIn(words), run_time=0.7)
    honest = note("simulated image", [4.7, -1.0, 0])
    scene.play(FadeIn(honest), run_time=0.5)
    finish(scene, t, fill=lambda s: [near.to(view, 1.0, rate_func=linear)])
