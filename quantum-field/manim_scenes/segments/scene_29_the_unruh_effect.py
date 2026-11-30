"""Scene 29 — the Unruh effect. A spacetime diagram (space across, time up)
with 45° light lines. Two detectors set out from the same event: a cyan one
drifting at constant velocity along a straight worldline, and a gold one
accelerating forever along a hyperbola (computed Rindler worldline). The
inertial detector's counter stays at zero; the accelerated detector
flickers with seeded clicks and glows warm. Unruh (1976), with Fulling and
Davies; T_U = ħa/(2πck_B) boxed. A table computed by the model: 9.81 m/s²
→ 3.98×10⁻²⁰ K, 10⁶ → 4.05×10⁻¹⁵ K, 10¹⁵ → 4.05×10⁻⁶ K, and the
acceleration for 1 K, 2.47×10²⁰ m/s², highlighted with "hard to observe".
"""

from manim_scenes.common import *


class Scene29TheUnruhEffect(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "29", "The Unruh effect")
    o = LEFT * 3.0 + DOWN * 3.0
    s = 1.25
    axes = VGroup(Arrow(o + LEFT * 0.4, o + RIGHT * 6.4, buff=0, color=cfg.MUTED, stroke_width=4),
                  Arrow(o + DOWN * 0.2, o + UP * 6.4, buff=0, color=cfg.MUTED, stroke_width=4))
    names = VGroup(eq("x", cfg.FONT["section"], cfg.MUTED).next_to(axes[0], RIGHT, buff=0.15),
                   eq("t", cfg.FONT["section"], cfg.MUTED).next_to(axes[1], UP, buff=0.1))
    lights = VGroup(DashedLine(o, o + np.array([6.0, 6.0, 0]), color=cfg.PHOTON, dash_length=0.15),
                    DashedLine(o + RIGHT * 6.0, o + UP * 6.0, color=cfg.PHOTON, dash_length=0.15).set_opacity(0.0))
    scene.play(Create(axes), FadeIn(names), Create(lights[0]), run_time=1.2)
    det = txt("two ideal particle detectors", cfg.FONT["body"], cfg.WHITE).move_to(RIGHT * 4.0 + UP * 2.8)
    play_in(scene, t, 1, FadeIn(det), run_time=0.6)

    # --- 1. Two worldlines -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    tau = np.linspace(0, 1.75, 120)
    hx, ht = pm.rindler_worldline(tau, a=1.0)
    start_pt = o + RIGHT * s * 1.0
    hyper = VMobject(stroke_color=cfg.GOLD, stroke_width=7).set_points_smoothly([o + RIGHT * s * x + UP * s * y for x, y in zip(hx, ht)])
    straight = Line(start_pt, start_pt + s * np.array([0.9, 3.4, 0]), stroke_color=cfg.CYAN, stroke_width=7)
    tags = VGroup(txt("constant velocity", cfg.FONT["small"], cfg.CYAN).next_to(straight.get_end(), LEFT, buff=0.2),
                  txt("constant acceleration", cfg.FONT["small"], cfg.GOLD).next_to(hyper.get_end(), RIGHT, buff=0.2))
    fit_width(tags[1], 3.0)
    tags[1].next_to(hyper.get_end(), DOWN, buff=0.2).shift(LEFT * 0.6)
    scene.play(Create(straight), Create(hyper), run_time=2.0)
    play_in(scene, t, 2, FadeIn(tags), run_time=0.6)

    # --- 2. Clicks ------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(det), run_time=0.3)
    zero = VGroup(txt("clicks:", cfg.FONT["body"], cfg.CYAN), txt("0", cfg.FONT["section"], cfg.CYAN)).arrange(RIGHT, buff=0.3)
    zero.move_to(RIGHT * 4.6 + UP * 2.8)
    scene.play(FadeIn(zero), run_time=0.5)
    rng = np.random.default_rng(cfg.SEED + 29)
    picks = np.sort(rng.uniform(0.15, 1.0, 14))
    flashes = [glow_dot(hyper.point_from_proportion(p), cfg.ORANGE, 0.1, reach=4.0) for p in picks]
    warm = VGroup(txt("warm glow:", cfg.FONT["body"], cfg.GOLD), txt("thermal", cfg.FONT["section"], cfg.ORANGE)).arrange(RIGHT, buff=0.3)
    warm.move_to(RIGHT * 4.6 + UP * 1.7)
    scene.play(LaggedStart(*[FadeIn(f, scale=3) for f in flashes], lag_ratio=0.18), FadeIn(warm), run_time=3.0)
    play_in(scene, t, 3, Indicate(zero[1], color=cfg.WHITE), run_time=0.8)

    # --- 3. Unruh 1976 and the formula -----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(axes, names, lights, straight, hyper, tags, zero, warm, *flashes)), run_time=0.6)
    unruh = portrait("unruh", "William Unruh", "1976", height=3.0).move_to(LEFT * 4.8 + UP * 0.6)
    also = txt('Fulling · Davies', cfg.FONT["small"], cfg.MUTED).next_to(unruh, DOWN, buff=0.55)
    scene.play(FadeIn(unruh), FadeIn(also), run_time=0.9)
    law = eq([r"T_U", r"=", r"\frac{\hbar\, a}{2\pi c\, k_B}"], 96, cfg.WHITE)
    paint(law, {0: cfg.ORANGE})
    framed = boxed(law).move_to(RIGHT * 2.4 + UP * 0.4)
    scene.play(Write(law), run_time=1.6)
    scene.play(FadeIn(framed.frame), run_time=0.5)
    symbols = VGroup(eq(r"a:\ \text{proper acceleration}", cfg.FONT["small"], cfg.MUTED),
                     eq(r"k_B:\ \text{Boltzmann constant}", cfg.FONT["small"], cfg.MUTED)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    symbols.next_to(framed, DOWN, buff=0.45)
    play_in(scene, t, 4, FadeIn(symbols), run_time=0.7)

    # --- 4. Absurdly small numbers ------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(Group(unruh, also, symbols)), run_time=0.4)
    scene.play(framed.animate.scale(0.65).move_to(UP * 2.8 + LEFT * 3.8), run_time=0.4)
    head_row = VGroup(eq(r"a\ (\mathrm{m/s^2})", cfg.FONT["body"], cfg.MUTED), eq(r"T_U\ (\mathrm{K})", cfg.FONT["body"], cfg.MUTED))
    rows = VGroup()
    for a in pm.UNRUH_TABLE:
        left = qd.fixed(a, 2) if a < 100 else rf"10^{{{int(round(np.log10(a)))}}}"
        rows.add(VGroup(eq(left, cfg.FONT["section"], cfg.WHITE), eq(qd.sci_tex(pm.unruh_temperature(a), 2), cfg.FONT["section"], cfg.ORANGE)))
    table = VGroup(head_row, *rows)
    for k, row in enumerate(table):
        row[0].move_to([-2.4, 1.3 - 1.0 * k, 0])
        row[1].move_to([2.6, 1.3 - 1.0 * k, 0])
    rule = Line([-4.6, 0.85, 0], [4.8, 0.85, 0], stroke_color=cfg.MUTED, stroke_width=2)
    scene.play(FadeIn(head_row), Create(rule), run_time=0.6)
    for k, row in enumerate(rows):
        scene.play(FadeIn(row, shift=UP * 0.15), run_time=0.7)
        scene.wait(1.6 if k == 0 else 0.8)
    earth = txt("Earth", cfg.FONT["small"], cfg.MUTED).next_to(rows[0][0], LEFT, buff=0.4)
    play_in(scene, t, 5, FadeIn(earth), run_time=0.6)

    # --- 5. One kelvin --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    one_k = VGroup(eq(qd.sci_tex(pm.unruh_acceleration_for(1.0), 2), cfg.FONT["section"], cfg.GOLD), eq(r"1", cfg.FONT["section"], cfg.GOLD))
    one_k[0].move_to([-2.4, 1.3 - 4.0, 0])
    one_k[1].move_to([2.6, 1.3 - 4.0, 0])
    frame_row = glow_frame(one_k, cfg.GOLD, buff=0.25)
    scene.play(FadeIn(one_k, shift=UP * 0.15), FadeIn(frame_row), run_time=1.0)
    hard = chip('direct detection: difficult', cfg.RED, cfg.FONT["body"]).move_to(RIGHT * 3.2 + UP * 2.8)
    fit_width(hard, 7.0)
    scene.play(FadeIn(hard), run_time=0.7)
    scene.wait(1.6)
    scene.play(FadeOut(VGroup(table, rule, earth, one_k, frame_row, framed)), run_time=0.6)
    axis = log_axis(0, 21, length=12.6, at=DOWN * 0.6, tick_every=3, label_size=30)
    a_tag = eq(r"a\ (\mathrm{m/s^2})", cfg.FONT["body"], cfg.MUTED).next_to(axis, UP, buff=0.5).align_to(axis, LEFT)
    pos = Knob(pm.G_EARTH)
    marker = always_redraw(lambda: glow_dot([axis.x_of(pos.value), axis.y, 0], cfg.GOLD, 0.14))
    reading = always_redraw(lambda: eq(rf"T_U \sim 10^{{{int(np.floor(np.log10(pm.unruh_temperature(pos.value)) + 0.5))}}}\ \mathrm{{K}}", cfg.FONT["section"],
                                       cfg.ORANGE).move_to(DOWN * 2.6))
    scene.play(FadeIn(axis), FadeIn(a_tag), FadeIn(marker), FadeIn(reading), run_time=0.8)
    span = pm.unruh_acceleration_for(1.0) / pm.G_EARTH
    gap = VGroup(txt("about", cfg.FONT["body"], cfg.GOLD), eq(rf"10^{{{int(np.log10(span))}}}", cfg.FONT["section"], cfg.GOLD),
                 txt("times Earth's gravity", cfg.FONT["body"], cfg.GOLD)).arrange(RIGHT, buff=0.25).move_to(UP * 1.4)
    scene.play(pos.to(marker, pm.unruh_acceleration_for(1.0), rate_func=lambda a: smooth(a)), run_time=3.0)
    scene.play(FadeIn(gap), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(gap, color=cfg.WHITE, scale_factor=1.03, run_time=s)])
