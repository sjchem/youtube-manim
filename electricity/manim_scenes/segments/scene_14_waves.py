"""Scene 14 — electrons are waves. Louis de Broglie's portrait (1924); an
electron dot unfolds into a wave. λ = h/p: a live wave whose wavelength
shrinks as a momentum bar grows. Erwin Schrödinger's portrait and Hψ = Eψ.
On a 3D stage, a little planetary orbit is crossed out and replaced by a
probability cloud of glowing points sampled from the hydrogen-like 1s
density |ψ|². An isolated atom's potential well with its ladder of discrete
levels (E_n ∝ −1/n²). Two wells slide toward each other.
"""

from manim_scenes.common import *


class Scene14Waves(Scene):
    def construct(self) -> None:
        play_scene(self)


def well_curve(centre_x: float, width: float = 2.8, depth: float = 2.6, y0: float = 1.4) -> Callable[[float], float]:
    return lambda x: y0 - depth / np.sqrt(1 + ((x - centre_x) / 0.45) ** 2)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "14", "Electrons are waves")
    broglie = portrait("de_broglie", "Louis de Broglie", pm.HISTORY["de_broglie"], height=3.6).move_to(LEFT * 4.4 + UP * 0.2)
    scene.play(FadeIn(broglie, shift=RIGHT * 0.2), run_time=0.9)
    dot = electron_dot(RIGHT * 2.4 + UP * 0.3, 0.18)
    wave = wave_curve(lambda x: np.sin(3.2 * x), -1.0, 6.0, cfg.QUANTUM, y0=0.3, scale_y=0.8, width=6)
    scene.play(FadeIn(dot, scale=1.5), run_time=0.6)
    scene.play(FadeOut(dot), Create(wave), run_time=1.6)
    likes = txt("particles with wave-like properties", cfg.FONT["body"], cfg.QUANTUM).move_to(RIGHT * 2.4 + DOWN * 2.2)
    scene.play(FadeIn(likes), run_time=0.7)

    # --- 2. lambda = h / p ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    p = Knob(1.0)
    law = eq(r"\lambda = \frac{h}{p}", cfg.FONT["hero"], cfg.WHITE).move_to(RIGHT * 2.4 + UP * 2.4)
    live_wave = live(VGroup(), lambda: wave_curve(lambda x: np.sin(3.2 * p.value * x), -1.0, 6.0, cfg.QUANTUM, y0=0.1,
                                                  scale_y=0.8, width=6))
    bar = bar_meter(lambda: p.value, 3.0, at=RIGHT * 6.6 + DOWN * 1.0, height=2.4, width=0.5, color=cfg.ELECTRON, label="p")
    scene.play(FadeOut(wave), FadeOut(likes), FadeIn(live_wave), Write(law), FadeIn(bar), run_time=1.0)
    scene.play(p.to(live_wave, 2.6, rate_func=smooth), run_time=2.4)
    shorter = txt("more momentum, shorter wavelength", cfg.FONT["small"], cfg.ELECTRON).move_to(RIGHT * 2.0 + DOWN * 2.4)
    scene.play(FadeIn(shorter), run_time=0.6)

    # --- 3. Schrodinger ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    live_wave.clear_updaters()
    schro = portrait("schrodinger", "Erwin Schrödinger", pm.HISTORY["schrodinger"], height=3.6).move_to(LEFT * 4.4 + UP * 0.2)
    eqn = eq([r"\hat H\,", r"\psi", "=", r"E\,", r"\psi"], cfg.FONT["hero"], cfg.WHITE).move_to(RIGHT * 2.4 + UP * 0.3)
    paint(eqn, {1: cfg.QUANTUM, 4: cfg.QUANTUM})
    scene.play(FadeOut(VGroup(live_wave, law, bar, shorter)), fade_through(broglie, schro), run_time=0.9)
    scene.play(Write(eqn), run_time=1.4)
    name = txt("the wave equation", cfg.FONT["body"], cfg.MUTED).next_to(eqn, DOWN, buff=0.5)
    scene.play(FadeIn(name), run_time=0.6)

    # --- 4. Not a planet: a probability cloud --------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    spin = Knob(0.0)
    stage = Stage((0.0, -0.2, 0.0), zoom=1.15, yaw=0.3, pitch=0.35, sway=0.02, spin=0.15)
    nucleus = Ball(ORIGIN, 0.22, cfg.ION, layers=18)
    orbit = Curve(np.array([[2.0 * np.cos(a), 0.0, 2.0 * np.sin(a)] for a in np.linspace(0, 2 * PI, 80)]), cfg.MUTED, width=3,
                  glow=False)
    planet = Ball(lambda: np.array([2.0 * np.cos(spin.value), 0.0, 2.0 * np.sin(spin.value)]), 0.14, cfg.ELECTRON, layers=12)
    stage.add_body(orbit, nucleus, planet)
    drive(stage, spin, 2.2)
    show(scene, stage, 0.8)
    wrong = VGroup(txt("a tiny planet?", cfg.FONT["body"], cfg.RED), cross_mark(0.25)).arrange(RIGHT, buff=0.3).move_to(UP * 3.0)
    scene.play(FadeIn(wrong), run_time=0.7)
    rng = np.random.default_rng(cfg.SEED + 14)
    r = rng.gamma(3.0, 0.45, 900)          # r^2 e^{-2r/a}: the 1s radial distribution
    direction = rng.normal(size=(900, 3))
    direction /= np.linalg.norm(direction, axis=1, keepdims=True)
    cloud = GlowDots(direction * r[:, None] * 1.25, cfg.QUANTUM, radius=0.04, reach=2.2)
    cloud.presence = 0.0
    stage.add_body(cloud)
    density = eq(r"|\psi|^2", cfg.FONT["title"], cfg.QUANTUM).move_to(RIGHT * 5.2 + UP * 1.0)
    prob = txt("probability density", cfg.FONT["body"], cfg.QUANTUM).move_to(DOWN * 3.3)
    scene.play(stage.fade(orbit, 0.0), stage.fade(planet, 0.0), FadeOut(wrong), stage.fade(cloud, 1.0), run_time=1.6)
    scene.play(Write(density), FadeIn(prob), run_time=1.0)

    # --- 5. Discrete levels in an isolated atom ------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.6, FadeOut(density), FadeOut(prob))
    top, depth, core = 2.5, 5.2, 0.55
    well = wave_curve(lambda x: top - depth / np.sqrt(1 + (x / core) ** 2), -5.0, 5.0, cfg.MUTED, width=5, glow=False)
    well.shift(UP * 0.3)
    levels, labels = VGroup(), VGroup()
    for n in range(1, 4):
        y = 1.9 - 4.0 / n ** 2
        half = 0.92 * core * np.sqrt((depth / (top - y)) ** 2 - 1)
        levels.add(level(y + 0.3, -half, half, cfg.STATE, 5))
        lab = eq(f"n={n}", cfg.FONT["small"], cfg.STATE)
        lab.next_to(levels[-1], RIGHT if n != 3 else LEFT, buff=0.3)
        labels.add(lab)
    scene.play(Create(well), run_time=0.8)
    scene.play(LaggedStart(*[Create(l) for l in levels], lag_ratio=0.25), FadeIn(labels), run_time=1.4)
    ladder = caption("only certain energies: a ladder of levels", cfg.STATE)
    scene.play(FadeIn(ladder), run_time=0.6)

    # --- 6. Bring atoms together --------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    group = VGroup(well, levels, labels)
    scene.play(FadeOut(ladder), FadeOut(labels), run_time=0.4)
    group.remove(labels)
    twin = group.copy()
    scene.play(group.animate.scale(0.7).shift(LEFT * 3.4), FadeIn(twin.scale(0.7).shift(RIGHT * 3.4)), run_time=1.0)
    finish(scene, t, fill=lambda s: [group.animate.shift(RIGHT * 1.2), twin.animate.shift(LEFT * 1.2)])
