"""Scene 30 — horizons and Hawking. Two phasors turn in opposite senses:
positive frequency (cyan) and negative frequency (purple), and a chip says
the split depends on whose clock you use. Two clocks tick, one steadily
(inertial), one at a changing rate (accelerating). The Bogoliubov relation
b̂ = αâ + βâ† is boxed with β glowing: one observer's vacuum contains the
other's particles, shown as a |0⟩ box whose b̂†b̂ counter reads more than
zero. A spacetime diagram returns with the Rindler horizon: the region the
accelerating observer can never see is shaded, dashed entanglement links
cross the horizon, and the visible side reads "thermal". Hawking (1974): a
3D black hole — a dark sphere, a glowing photon ring and a tilted accretion
disc — with faint gold quanta streaming outward; T_H = ħc³/8πGMk_B and
computed temperatures for 1, 10 and 100 solar masses, heavier is colder.
Final chips: not directly measured; analogues explored; particle content
can depend on the observer.
"""

from manim_scenes.common import *


class Scene30HorizonsAndHawking(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "30", "Horizons and Hawking")
    clock = Knob(0.0)
    holder = VGroup()
    scene.add(holder)
    drive(holder, clock, 1.0)
    phasors = VGroup()
    for centre, sign, color, name in ((LEFT * 3.4, 1, cfg.CYAN, "positive frequency"), (RIGHT * 3.4, -1, cfg.FIELD, "negative frequency")):
        ring = Circle(radius=1.3, stroke_color=cfg.MUTED, stroke_width=3, fill_opacity=0).move_to(centre + UP * 0.3)
        arrow = always_redraw(lambda c=centre, s=sign, col=color: Arrow(c + UP * 0.3, c + UP * 0.3 + 1.3 * np.array(
            [np.cos(-s * 2.0 * clock.value), np.sin(-s * 2.0 * clock.value), 0]), buff=0, color=col, stroke_width=8))
        label = eq(r"e^{-i\omega t}" if sign > 0 else r"e^{+i\omega t}", cfg.FONT["section"], color).next_to(ring, UP, buff=0.3)
        tag = txt(name, cfg.FONT["small"], color).next_to(ring, DOWN, buff=0.3)
        phasors.add(VGroup(ring, arrow, label, tag))
    scene.play(FadeIn(phasors), run_time=1.0)
    whose = chip('observer-dependent modes', cfg.GOLD, cfg.FONT["body"]).move_to(DOWN * 3.3)
    fit_width(whose, 13.4)
    scene.wait(4.0)
    play_in(scene, t, 1, FadeIn(whose), run_time=0.8)

    # --- 1. Different clocks, a Bogoliubov transformation ------------------------------------------------------------------------------
    beat(scene, t, 1)
    for p in phasors:
        p[1].clear_updaters()
    scene.play(FadeOut(phasors), FadeOut(whose), run_time=0.5)
    clocks = VGroup()
    for centre, rate, color, name in ((LEFT * 4.6, lambda c: 1.6 * c, cfg.CYAN, "inertial"),
                                      (LEFT * 1.4, lambda c: 1.6 * np.sinh(0.6 * c) / 0.6, cfg.GOLD, "accelerating")):
        face = Circle(radius=0.9, stroke_color=color, stroke_width=4, fill_opacity=0).move_to(centre + UP * 0.6)
        hand = always_redraw(lambda f=face, r=rate, col=color: Line(f.get_center(), f.get_center() + 0.75 * np.array(
            [np.sin(r(clock.value) % (2 * np.pi)), np.cos(r(clock.value) % (2 * np.pi)), 0]), stroke_color=col, stroke_width=6))
        tag = txt(name, cfg.FONT["small"], color).next_to(face, DOWN, buff=0.3)
        clocks.add(VGroup(face, hand, tag))
    clock.value = 0.0
    scene.play(FadeIn(clocks), run_time=0.8)
    bog = eq([r"\hat{b}", r"=", r"\alpha\,\hat{a}", r"+", r"\beta\,\hat{a}^\dagger"], cfg.FONT["title"], cfg.WHITE)
    paint(bog, {0: cfg.GOLD, 2: cfg.CYAN, 4: cfg.FIELD})
    framed = boxed(bog).move_to(RIGHT * 3.6 + UP * 0.6)
    bog_tag = txt("Bogoliubov transformation", cfg.FONT["small"], cfg.MUTED).next_to(framed, DOWN, buff=0.3)
    scene.play(Write(bog), run_time=1.6)
    scene.play(FadeIn(framed.frame), FadeIn(bog_tag), run_time=0.6)
    play_in(scene, t, 2, Indicate(bog[4], color=cfg.WHITE, scale_factor=1.2), run_time=1.0)

    # --- 2. One vacuum, the other's particles ------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    count = eq(r"\langle 0_{\text{inertial}}|\,\hat{b}^\dagger\hat{b}\,|0_{\text{inertial}}\rangle = |\beta|^2 > 0", cfg.FONT["body"], cfg.GOLD)
    count.move_to(DOWN * 3.0)
    fit_width(count, 13.4)
    play_in(scene, t, 3, Write(count), run_time=1.4)

    # --- 3. The horizon --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for c in clocks:
        c[1].clear_updaters()
    scene.play(FadeOut(VGroup(clocks, framed, bog_tag, count)), run_time=0.5)
    o = DOWN * 0.4
    shade = Polygon(o + np.array([-3.2, -3.2, 0]), o + np.array([3.2, 3.2, 0]), o + np.array([-3.2, 3.2, 0]), stroke_width=0,
                    fill_color=cfg.FIELD, fill_opacity=0.18)
    horizon = Line(o + np.array([-3.2, -3.2, 0]), o + np.array([3.2, 3.2, 0]), stroke_color=cfg.FIELD, stroke_width=6)
    past = DashedLine(o + np.array([-3.2, 3.2, 0]), o + np.array([3.2, -3.2, 0]), color=cfg.MUTED, dash_length=0.15)
    tau = np.linspace(-1.4, 1.4, 120)
    hx, ht = pm.rindler_worldline(tau, a=1.0)
    hyper = VMobject(stroke_color=cfg.GOLD, stroke_width=7).set_points_smoothly([o + 1.5 * np.array([x, y, 0]) for x, y in zip(hx, ht)])
    hz_tag = txt("horizon", cfg.FONT["body"], cfg.FIELD).move_to(o + np.array([2.6, 3.4, 0]))
    never = txt("never seen", cfg.FONT["body"], cfg.FIELD).move_to(o + np.array([-2.0, 1.4, 0]))
    scene.play(FadeIn(shade), Create(horizon), Create(past), Create(hyper), run_time=1.4)
    scene.play(FadeIn(hz_tag), FadeIn(never), run_time=0.6)
    # Each point in the visible wedge is entangled with its mirror image behind the horizon.
    links = VGroup(*[DashedLine(o + np.array([x, y, 0]), o + np.array([-x, y, 0]), color=cfg.GOLD, dash_length=0.1)
                     for x, y in ((1.2, -0.4), (1.9, 0.0), (2.6, 0.4))])
    thermal = chip("looks thermal", cfg.ORANGE, cfg.FONT["body"]).move_to(RIGHT * 4.6 + DOWN * 1.6)
    scene.play(LaggedStart(*[Create(l) for l in links], lag_ratio=0.3), FadeIn(thermal), run_time=1.6)
    print_tag = txt('vacuum entanglement', cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 3.1)
    play_in(scene, t, 4, FadeIn(print_tag), run_time=0.7)

    # --- 4. Hawking radiation --------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(shade, horizon, past, hyper, hz_tag, never, links, thermal, print_tag)), run_time=0.5)
    clock2 = Knob(0.0)
    stage = Stage((-3.0, 0.0, 0.0), zoom=1.0, yaw=0.0, pitch=0.3, sway=0.03)
    hole = Ball((0, 0, 0), 1.1, "#05070C")
    ring = Curve(np.array([[1.45 * np.cos(a), 1.45 * np.sin(a), 0] for a in np.linspace(0, 2 * np.pi, 80)]), cfg.GOLD, width=5)
    disc = Disc((0, 0, 0), 2.4, cfg.ORANGE, normal=(0.0, 1.0, 0.25), opacity=0.25, soft=True)
    rng = np.random.default_rng(cfg.SEED + 30)
    dirs = rng.normal(size=(60, 3))
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    phase = rng.uniform(0, 1, 60)
    quanta = GlowDots(lambda: dirs * (1.4 + 2.2 * ((phase + 0.18 * clock2.value) % 1.0))[:, None], cfg.GOLD, radius=0.04,
                      alpha=lambda: 0.8 * (1 - (phase + 0.18 * clock2.value) % 1.0))
    stage.add_body(disc, Halo(hole, cfg.GOLD, reach=1.9, peak=0.2), hole, ring, quanta)
    drive(stage, clock2, 1.0)
    show(scene, stage, 0.9)
    hawking = chip("1974 · Stephen Hawking", cfg.GOLD, cfg.FONT["body"]).move_to(RIGHT * 3.6 + UP * 2.9)
    law = eq(r"T_H = \frac{\hbar c^3}{8\pi G M k_B}", cfg.FONT["title"], cfg.WHITE).move_to(RIGHT * 3.6 + UP * 1.1)
    scene.play(FadeIn(hawking), Write(law), run_time=1.6)
    masses = (1, 10, 100)
    temps = [pm.hawking_temperature(m * pm.M_SUN) for m in masses]
    rows = VGroup(*[VGroup(eq(rf"{m}\,M_\odot", cfg.FONT["body"], cfg.WHITE), eq(rf"{qd.sci_tex(T, 1)}\ \mathrm{{K}}", cfg.FONT["body"], cfg.ORANGE))
                    .arrange(RIGHT, buff=0.6) for m, T in zip(masses, temps)]).arrange(DOWN, buff=0.3, aligned_edge=RIGHT)
    rows.move_to(RIGHT * 3.6 + DOWN * 1.5)
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in rows], lag_ratio=0.4), run_time=1.6)
    colder = chip("heavier → colder", cfg.CYAN, cfg.FONT["body"]).move_to(RIGHT * 3.6 + DOWN * 3.4)
    play_in(scene, t, 5, FadeIn(colder), run_time=0.6)

    # --- 5. Status and lesson -------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.6, FadeOut(VGroup(hawking, law, rows, colder)))
    status = VGroup(VGroup(cross_mark(0.2), txt('direct detection: unconfirmed', cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3),
                    VGroup(check_mark(0.24), txt("laboratory analogues explored", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.3))
    status.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(UP * 1.2)
    fit_width(status, 13.4)
    scene.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in status], lag_ratio=0.6), run_time=1.6)
    lesson = boxed(txt('observer-dependent particles', cfg.FONT["section"], cfg.GOLD)).move_to(DOWN * 1.6)
    fit_width(lesson, 13.6)
    scene.play(FadeIn(lesson, scale=1.04), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(lesson, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
