"""Scene 26 — the temperature of a black hole. Stephen Hawking's portrait
(1974) beside the lensed black hole, which now sheds a faint stream of purple
quanta outward from its shadow. T_H = ħc³/8πGMk_B is boxed in gold; its four
constants light up in turn — G (gravity, cyan), ħ (quantum mechanics,
purple), c (relativity, gold), k_B (thermodynamics, coral). A computed curve
T ∝ 1/M: heavy black holes cold, light ones hot. A logarithmic temperature
axis from 10⁻¹⁸ to 10¹² K receives computed markers for M87*, Sagittarius A*,
one Sun, the Earth and a 10¹² kg black hole (≈ 62 nK for one Sun, ≈ 10⁻¹⁴ K
for Sgr A*, over 10¹¹ K for the small one). The cosmic microwave background
drops in as a line at 2.7 K: everything left of it is colder than the sky, so
stellar black holes absorb more than they radiate — and keep growing.
"""

from manim_scenes.common import *
from manim_scenes.cosmos import *


class Scene26HawkingTemperature(Scene):
    def construct(self) -> None:
        play_scene(self)


def quanta(hole: LensedHole, clock: Knob, count: int = 30, seed: int = 0) -> VGroup:
    """Faint Hawking quanta drifting outward from the shadow's edge (a picture, not a mechanism)."""
    rng = np.random.default_rng(seed)
    ang = rng.uniform(0, 2 * np.pi, count)
    ph = rng.uniform(0, 1, count)
    dots = VGroup(*[glow_dot(ORIGIN, cfg.QUANTUM, 0.03, reach=2.6) for _ in range(count)])

    def drift(group):
        c, r0 = hole.centre(), hole.shadow_radius()
        for dot, a, p in zip(group, ang, ph):
            s = (p + 0.12 * clock.value) % 1.0
            dot.move_to(c + (r0 * 1.05 + 3.4 * s) * np.array([np.cos(a), np.sin(a), 0]))
            dot.set_opacity(0.9 * (1 - s) * hole.presence)
    dots.add_updater(drift)
    drift(dots)
    return dots


def play_scene(scene: Scene) -> None:
    t = start(scene, "26")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Hawking, 1974: black holes glow ---------------------------------------------------------------
    hawking = portrait("hawking", "Stephen Hawking", pm.HISTORY["hawking"], height=3.6).move_to(LEFT * 4.8 + UP * 0.2)
    hole, stars = hero(scene, RIGHT * 2.4 + UP * 0.2, zoom=0.34, inclination=1.36)
    glow = quanta(hole, clock, seed=cfg.SEED + 26)
    scene.play(FadeIn(hawking, shift=RIGHT * 0.2), hole.tween("presence", 1.0), stars.tween("presence", 0.5), run_time=1.4)
    scene.wait(3.0)
    scene.add(glow)
    words = VGroup(chip("temperature", cfg.CORAL, cfg.FONT["body"]), chip("predicted glow", cfg.QUANTUM, cfg.FONT["body"]))
    words.arrange(RIGHT, buff=0.5).move_to(RIGHT * 2.4 + DOWN * 3.0)
    scene.play(FadeIn(words[0], shift=UP * 0.15), run_time=0.7)
    scene.wait(1.4)
    play_in(scene, t, 1, FadeIn(words[1], shift=UP * 0.15), run_time=0.7)

    # --- 1. The Hawking temperature ----------------------------------------------------------------------------
    beat(scene, t, 1)
    glow.clear_updaters()
    scene.play(FadeOut(hawking), FadeOut(words), FadeOut(glow), hole.tween("presence", 0.0), stars.tween("presence", 0.2),
               run_time=0.7)
    retire(scene, hole)
    law = eq([r"T_H", r"=", r"\frac{\hbar", r"c^3", r"}{8\pi", r"G", r"M", r"k_B}"], 80)
    framed = boxed(law).move_to(UP * 0.9)
    scene.play(Write(law), run_time=1.8)
    play_in(scene, t, 2, FadeIn(framed.frame), run_time=0.7)

    # --- 2. Four branches of physics ------------------------------------------------------------------------
    beat(scene, t, 2)
    meanings = ((5, "G", "gravity", cfg.SPACETIME), (2, r"\hbar", "quantum", cfg.QUANTUM), (3, "c", "relativity", cfg.GOLD),
                (7, "k_B", "thermodynamics", cfg.CORAL))
    tags = VGroup()
    for k, (index, symbol, name, color) in enumerate(meanings):
        tag = VGroup(eq(symbol, cfg.FONT["section"], color), txt(name, cfg.FONT["small"], color)).arrange(DOWN, buff=0.15)
        tag.move_to([-5.1 + 3.4 * k, -2.0, 0])
        tags.add(tag)
        scene.play(law[index].animate.set_color(color), FadeIn(tag, shift=UP * 0.15), run_time=0.8)
        scene.wait(1.6)
    play_in(scene, t, 3, Indicate(framed, color=cfg.WHITE, scale_factor=1.02), run_time=0.8)

    # --- 3. Heavier is colder: T ∝ 1/M ---------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(tags), framed.animate.scale(0.6).to_corner(UL, buff=0.5), run_time=0.7)
    axes = plot_axes((0, 5, 1), (0, 5, 1), x_length=7.0, y_length=4.0, at=RIGHT * 1.2 + DOWN * 0.4, x_label="M",
                     y_label="T", x_color=cfg.WHITE, y_color=cfg.CORAL)
    curve = curve_on(axes, lambda m: 1.0 / m, 0.21, 5.0, cfg.CORAL)
    cold = glow_dot(axes.c2p(4.2, 1 / 4.2), cfg.BLUE, 0.12)
    hot = glow_dot(axes.c2p(0.32, 1 / 0.32), cfg.WHITE, 0.12)
    cold_tag = txt("big: cold", cfg.FONT["small"], cfg.BLUE).next_to(cold, UP, buff=0.3)
    hot_tag = txt("small: hot", cfg.FONT["small"], cfg.WHITE).next_to(hot, RIGHT, buff=0.3)
    scene.play(Create(axes), Create(curve), run_time=1.4)
    play_in(scene, t, 4, FadeIn(cold), FadeIn(cold_tag), FadeIn(hot), FadeIn(hot_tag), run_time=0.8)

    # --- 4. A computed temperature ladder ---------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(axes, curve, cold, hot, cold_tag, hot_tag)), run_time=0.6)
    axis = log_axis(-18, 12, 13.0, at=DOWN * 0.2, tick_every=6, label_size=30)
    unit = txt("kelvin", cfg.FONT["small"], cfg.MUTED).move_to(RIGHT * 5.6 + DOWN * 1.2)
    scene.play(Create(axis[0]), FadeIn(axis[1]), FadeIn(unit), run_time=0.8)
    temps = {k: pm.hawking_temperature(m) for k, m in pm.HAWKING_TABLE.items()}
    entries = [("m87", "M87*", None), ("sgr_a", "Sgr A*", rf"\approx {qd.power_tex(temps['sgr_a'])}\,\mathrm{{K}}"),
               ("sun", "1 Sun", rf"\approx {fx(round(temps['sun'] * 1e9))}\,\mathrm{{nK}}"), ("earth", "Earth", None),
               ("mountain", r"10¹² kg", rf"> 10^{{11}}\,\mathrm{{K}}")]
    marks = VGroup()
    for k, (key, name, value) in enumerate(entries):
        x = axis.x_of(temps[key])
        up = 1 if k % 2 == 0 else -1
        stem = Line([x, axis.y, 0], [x, axis.y + up * 1.1, 0], stroke_color=cfg.CORAL, stroke_width=3)
        dot = glow_dot([x, axis.y, 0], cfg.CORAL, 0.09)
        label = txt(name, cfg.FONT["small"], cfg.WHITE).move_to([x, axis.y + up * 1.45, 0])
        group = VGroup(stem, dot, label)
        if value:
            group.add(eq(value, cfg.FONT["small"], cfg.CORAL).next_to(label, UP if up > 0 else DOWN, buff=0.15))
        marks.add(group)
    for mark, wait in zip(marks, (0.6, 1.4, 3.0, 1.2, 3.4)):
        scene.play(FadeIn(mark, shift=UP * 0.1), run_time=0.6)
        scene.wait(wait)
    play_in(scene, t, 5, Wait(0.1), run_time=0.1)

    # --- 5. Colder than the sky: still growing ------------------------------------------------------------
    beat(scene, t, 5)
    x_cmb = axis.x_of(pm.CMB_K)
    cmb = DashedLine([x_cmb, axis.y - 2.0, 0], [x_cmb, axis.y + 2.6, 0], color=cfg.CYAN, dash_length=0.15, stroke_width=4)
    cmb_tag = txt(f"CMB {fx(pm.CMB_K, 1)} K", cfg.FONT["body"], cfg.CYAN).next_to(cmb, UP, buff=0.12)
    colder = Rectangle(width=x_cmb - axis.x_of(1e-18), height=4.6, stroke_width=0, fill_color=cfg.CYAN, fill_opacity=0.07)
    colder.move_to([(x_cmb + axis.x_of(1e-18)) / 2, axis.y + 0.3, 0])
    scene.play(Create(cmb), FadeIn(cmb_tag), FadeIn(colder), run_time=1.2)
    growing = chip("colder than the background", cfg.CYAN, cfg.FONT["small"]).move_to(DOWN * 3.15)
    scene.wait(3.0)
    scene.play(FadeIn(growing, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(cmb_tag, color=cfg.WHITE, scale_factor=1.05, run_time=s)])
