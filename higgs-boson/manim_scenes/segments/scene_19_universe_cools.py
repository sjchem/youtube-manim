"""Sequence 19 — the universe cools. Stars rush inward to a blinding point
as the clock runs back to the beginning. A searing soup: coloured particles
zip about in a red-gold glow, with "≈ 10⁻¹¹ s after the Big Bang" and
"≈ 2 × 10¹⁵ degrees" computed from the crossover temperature. The Higgs
landscape at that temperature: a computed warm potential V(r, T) drawn as a 3D
bowl (rescaled to a fixed rim height), with a gold ball at zero. As a thermometer
falls, the bottom rises into a hump and a valley opens; the ball follows the
computed lowest point out to the valley. An inset curve of the field's value
against temperature rises smoothly, not in a step: "a smooth crossover, like fog
lifting". The inset sits above the landscape with clear space below its
temperature-axis label.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *
from manim_scenes.depth_occlusion import MeshFrontLayer


class Scene19UniverseCools(Scene):
    def construct(self) -> None:
        play_scene(self)


R_MAX = 1.5
T_HOT = 1.25


def shown_height(r: np.ndarray, temperature: float) -> np.ndarray:
    """The warm potential rescaled so that its lowest point sits at 0 and its rim at 1 (schematic)."""
    grid = np.linspace(0, R_MAX, 200)
    v = pm.warm_hat(grid, temperature)
    low, rim = float(v.min()), float(pm.warm_hat(R_MAX, temperature))
    return (pm.warm_hat(r, temperature) - low) / max(rim - low, 1e-6)


def soup(seed: int, count: int = 60) -> VGroup:
    rng = np.random.default_rng(cfg.SEED + seed)
    colors = [cfg.LEPTON, cfg.QUARK, cfg.LIGHT, cfg.WEAK, cfg.STRONG, cfg.HIGGS]
    dots = VGroup()
    for k in range(count):
        d = Dot([rng.uniform(-6.5, 6.5), rng.uniform(-3.0, 2.6), 0], radius=0.09, color=colors[k % len(colors)])
        a = rng.uniform(0, 2 * PI)
        d.v = 4.0 * np.array([np.cos(a), np.sin(a), 0])
        dots.add(d)

    lo, hi = np.array([-6.6, -3.1]), np.array([6.6, 2.7])

    def zip_about(group, dt):
        steps = max(1, int(np.ceil(dt / 0.04)))   # small steps: bounces stay correct even at storyboard frame rates
        for d in group:
            p = d.get_center()[:2].copy()
            for _ in range(steps):
                p += d.v[:2] * dt / steps
                for axis in range(2):
                    if p[axis] < lo[axis]:
                        p[axis] = 2 * lo[axis] - p[axis]
                        d.v[axis] *= -1
                    elif p[axis] > hi[axis]:
                        p[axis] = 2 * hi[axis] - p[axis]
                        d.v[axis] *= -1
            d.move_to([p[0], p[1], 0])

    dots.add_updater(zip_about)
    return dots


def play_scene(scene: Scene) -> None:
    t = start(scene, "19")

    # --- 0. Back to the beginning ----------------------------------------------------------------------------------------------
    stars = Starfield(presence=0.8, drift=0.05, seed=cfg.SEED + 19)
    scene.add(stars)
    flash = VGroup(halo(2.4, cfg.GOLD, layers=12, peak_opacity=0.5), glow_dot(ORIGIN, cfg.WHITE, 0.35))
    back = chip("back to the very beginning", cfg.GOLD, cfg.FONT["label"]).move_to(UP * 3.1)
    scene.play(FadeIn(back, shift=DOWN * 0.1), run_time=0.8)
    play_in(scene, t, 1, stars.tween("presence", 0.0), GrowFromCenter(flash), run_time=2.4)

    # --- 1. A searing soup ------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.remove(stars)
    glow = Rectangle(width=20, height=12, stroke_width=0, fill_color=cfg.CORAL, fill_opacity=0.12)
    decorative(glow)
    hot = soup(19)
    scene.play(FadeOut(flash, scale=1.6), FadeIn(glow), FadeOut(back), run_time=0.8)
    scene.add(hot)
    exponent = int(round(np.log10(pm.crossover_time_s())))
    when = chip(f"≈ 10^{exponent} s after the Big Bang".replace(f"10^{exponent}", "10" + str(exponent).translate(
        str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))), cfg.GOLD, cfg.FONT["label"]).move_to(UP * 3.2 + LEFT * 3.4)
    kelvin = pm.crossover_kelvin()
    power = int(np.floor(np.log10(kelvin)))
    heat = chip(f"≈ {fx(round(kelvin / 10 ** power), 0)} × 10" + str(power).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
                + " degrees", cfg.RED, cfg.FONT["label"]).move_to(UP * 3.2 + RIGHT * 3.6)
    scene.play(FadeIn(when, shift=DOWN * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 1) + 4.2)
    play_in(scene, t, 2, FadeIn(heat, shift=DOWN * 0.1), run_time=0.7)

    # --- 2. Then, the landscape was a bowl ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    temp = Knob(T_HOT)
    stage, mesh = hat_stage(DOWN * 1.6, zoom=1.05, yaw=0.7, pitch=0.3, shape=lambda r: shown_height(r, temp.value),
                            r_max=R_MAX, scale_y=1.9)
    th = Knob(0.6)
    rider = Ball(on_hat(mesh, lambda: pm.vacuum_value(temp.value), lambda: th.value, lift=0.2), 0.2, cfg.GOLD)
    stage.add_body(rider)
    stage.add_body(MeshFrontLayer(mesh, (rider,)))
    rider.keep_in_frame = True
    hot.clear_updaters()
    scene.play(FadeOut(hot), FadeOut(VGroup(when, heat)), glow.animate.set_fill(opacity=0.07), run_time=0.7)
    show(scene, stage, 1.2)
    sym = chip("field = 0: symmetry on display", cfg.GOLD, cfg.FONT["label"]).move_to(UP * 2.0)
    play_in(scene, t, 3, FadeIn(sym, shift=DOWN * 0.1), *stage.turn(yaw=0.4), run_time=1.6)

    # --- 3. It cools: a hump and a valley appear --------------------------------------------------------------------------------
    beat(scene, t, 3)
    meter = bar_meter(lambda: temp.value, T_HOT, at=RIGHT * 6.2 + DOWN * 0.4, height=3.6, width=0.5, color=cfg.RED)
    m_tag = txt("temperature", cfg.FONT["small"], cfg.RED).next_to(meter.frame, UP, buff=0.2).shift(LEFT * 0.6)
    scene.play(FadeOut(sym), FadeIn(meter), FadeIn(m_tag), run_time=0.7)
    play_in(scene, t, 4, temp.to(stage, 0.0, rate_func=smooth), glow.animate.set_fill(opacity=0.0),
            *stage.turn(yaw=0.0), run_time=7.0)

    # --- 4. Smoothly, like fog lifting -------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    meter.fill.clear_updaters()
    scene.play(FadeOut(VGroup(meter, m_tag)), run_time=0.5)
    axes = plot_axes((0, T_HOT, 0.5), (0, 1.2, 0.5), x_length=3.8, y_length=2.0, at=UP * 2.7 + LEFT * 3.9,
                     x_label=r"\text{temperature}", y_label=r"\text{field}", label_size=cfg.FONT["tiny"])
    axes.keep_in_frame = True
    curve = curve_on(axes, lambda x: pm.vacuum_value(x), 0.0, T_HOT, cfg.HIGGS, width=5)
    scene.play(FadeIn(axes), Create(curve), run_time=1.6)
    smooth_ = chip("a smooth crossover, like fog lifting", cfg.HIGGS, cfg.FONT["label"]).move_to(DOWN * 3.3)
    fit_width(smooth_, 13.4)
    scene.play(FadeIn(smooth_, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, stage, drift=0.3)
