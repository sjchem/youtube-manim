"""Scene 10 — alternating current goes nowhere. Two lanes of electrons: DC
drifts steadily one way; AC sloshes back and forth. I = I0 sin ωt is drawn
as a live sine whose zero crossings flash: at 50 Hz, 100 reversals per
second. Then a zoom to the micrometre scale: one electron's average position
swings through ±0.23 µm (computed) beside the outline of a 2 µm bacterium at
the same scale. A city skyline lights up: energy delivered, not electrons.
The scene ends on the next question.
"""

from manim_scenes.common import *

AC = pm.AC
UM = 3.4     # screen units per micrometre in the zoomed view


class Scene10Alternating(Scene):
    def construct(self) -> None:
        play_scene(self)


def lane(y: float, label: str, color: str) -> tuple[VGroup, VGroup]:
    pipe = VGroup(Line([-5.6, y + 0.45, 0], [5.6, y + 0.45, 0]), Line([-5.6, y - 0.45, 0], [5.6, y - 0.45, 0]))
    pipe.set_stroke(cfg.COPPER, 5, opacity=0.8)
    tag = txt(label, cfg.FONT["body"], color).next_to(pipe, LEFT, buff=0.3)
    return pipe, tag


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "10", "Alternating current goes nowhere")
    clock = Knob(0.0)
    dc_pipe, dc_tag = lane(1.1, "DC", cfg.CURRENT)
    ac_pipe, ac_tag = lane(-1.4, "AC", cfg.GOLD)
    rng = np.random.default_rng(cfg.SEED + 10)
    xs = rng.uniform(-5.4, 5.4, 18)
    ys = rng.uniform(-0.3, 0.3, 18)
    dc = VGroup(*[electron_dot(ORIGIN, 0.09) for _ in xs])
    ac = VGroup(*[electron_dot(ORIGIN, 0.09) for _ in xs])
    # Keep the whole AC excursion inside the pipe; only the mean drift is drawn.
    ac_xs = xs * (4.4 / 5.4)
    tracked = int(np.argmin(np.abs(xs)))
    for charges in (dc, ac):
        ring = Circle(radius=0.18, stroke_color=cfg.WHITE, stroke_width=2.2)
        ring.add_updater(lambda m, charges=charges: m.move_to(charges[tracked]))
        charges.add(ring)

    def move_dc(m):
        for d, x, y in zip(m, xs, ys):
            d.move_to([((x - 0.9 * clock.value) + 5.4) % 10.8 - 5.4, 1.1 + y, 0])

    def move_ac(m):
        for d, x, y in zip(m, ac_xs, ys):
            d.move_to([x - 0.8 * np.sin(2.2 * clock.value), -1.4 + y, 0])

    move_dc(dc)
    move_ac(ac)
    dc[-1].move_to(dc[tracked])
    ac[-1].move_to(ac[tracked])
    dc.add_updater(move_dc)
    ac.add_updater(move_ac)
    drive(dc, clock, 1.0)
    scene.play(FadeIn(dc_pipe), FadeIn(dc_tag), FadeIn(dc), run_time=0.8)
    scene.play(FadeIn(ac_pipe), FadeIn(ac_tag), FadeIn(ac), run_time=0.8)
    flips = caption("average drift · motion slowed down", cfg.GOLD)
    scene.play(FadeIn(flips), run_time=0.6)

    # --- 2. I = I0 sin ωt ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    for m in (dc, ac):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(dc_pipe, dc_tag, ac_pipe, ac_tag, dc, ac, flips)), run_time=0.5)
    axes = plot_axes((0, 0.04), (-1.3, 1.3), x_length=11.0, y_length=4.0, at=DOWN * 0.6, x_label="t", y_label="I")
    wave = curve_on(axes, lambda s: np.sin(AC.omega * s), 0, 0.04, cfg.GOLD, samples=300)
    law = eq(r"I(t) = I_0 \sin(\omega t)", cfg.FONT["section"], cfg.WHITE).move_to(UP * 2.8)
    scene.play(FadeIn(axes), Write(law), run_time=1.0)
    scene.play(Create(wave), run_time=1.4)

    # --- 3. 50 Hz: 100 reversals per second ------------------------------------------------------------------------
    beat(scene, t, 2)
    zeros = VGroup(*[glow_dot(axes.c2p(k / (2 * AC.frequency), 0), cfg.RED, 0.1) for k in range(1, 4)])
    rate = eq(rf"{fx(AC.frequency)}\ \text{{Hz}} \ \Rightarrow\ {AC.reversals_per_second}\ \text{{reversals per second}}",
              cfg.FONT["body"], cfg.GOLD).move_to(DOWN * 3.4)
    fit_width(rate, 13.6)
    scene.play(LaggedStart(*[FadeIn(z, scale=2) for z in zeros], lag_ratio=0.3), run_time=1.0)
    scene.play(FadeIn(rate), run_time=0.8)

    # --- 4. The micrometre zoom ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    phase = Knob(0.0)
    centre = UP * 0.4 + LEFT * 3.8
    amp = AC.amplitude_um * UM
    track = Line(centre + LEFT * amp, centre + RIGHT * amp, stroke_color=cfg.GOLD, stroke_width=4)
    ends = VGroup(Line(centre + LEFT * amp + DOWN * 0.3, centre + LEFT * amp + UP * 0.3),
                  Line(centre + RIGHT * amp + DOWN * 0.3, centre + RIGHT * amp + UP * 0.3)).set_stroke(cfg.GOLD, 4)
    mover = electron_dot(centre, 0.15)
    mover.add_updater(lambda m: m.move_to(centre + RIGHT * amp * np.sin(phase.value)))
    drive(mover, phase, 2 * PI * 0.8)
    size = eq(rf"\pm {fx(AC.amplitude_um, 2)}\ \mu\text{{m}}", cfg.FONT["section"], cfg.GOLD).move_to(centre + UP * 1.3)
    scene.play(FadeIn(mover), Create(track), FadeIn(ends), run_time=0.8)
    scene.play(FadeIn(size, shift=DOWN * 0.1), run_time=0.7)
    peak = txt("peak current 1 A, same 1 mm² wire", cfg.FONT["small"], cfg.MUTED).move_to(DOWN * 3.3)
    scene.play(FadeIn(peak), run_time=0.6)

    # --- 5. Smaller than a bacterium ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    length = pm.BACTERIUM_UM * UM
    bug = RoundedRectangle(width=length, height=0.9 * UM / 1.2, corner_radius=0.9 * UM / 2.4, stroke_color=cfg.VALID,
                           stroke_width=5, fill_color=cfg.VALID, fill_opacity=0.12).move_to(RIGHT * 2.8 + UP * 0.4)
    bug_label = txt(f"bacterium ≈ {fx(pm.BACTERIUM_UM)} µm", cfg.FONT["small"], cfg.VALID).next_to(bug, DOWN, buff=0.35)
    scale_bar = VGroup(Line(ORIGIN, RIGHT * UM, stroke_color=cfg.WHITE, stroke_width=5),
                       txt("1 µm", cfg.FONT["tiny"], cfg.WHITE)).arrange(DOWN, buff=0.12).move_to(LEFT * 3.8 + DOWN * 1.6)
    scene.play(Create(bug), FadeIn(bug_label), FadeIn(scale_bar), run_time=1.0)
    jiggle = caption("they mostly jiggle in place", cfg.ELECTRON)
    scene.play(fade_through(peak, jiggle), run_time=0.7)

    # --- 6. Yet it powers cities ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    mover.clear_updaters()
    clear(scene, run_time=0.5)
    rng = np.random.default_rng(cfg.SEED + 11)
    city = VGroup()
    x = -6.4
    while x < 6.2:
        w = rng.uniform(0.6, 1.2)
        h = rng.uniform(1.2, 4.0)
        tower = Rectangle(width=w, height=h, stroke_color=cfg.MUTED, stroke_width=2, fill_color=cfg.PANEL_2, fill_opacity=1)
        tower.move_to([x + w / 2, -2.6 + h / 2, 0])
        city.add(tower)
        x += w + 0.12
    windows = VGroup()
    for tower in city:
        for yy in np.arange(tower.get_bottom()[1] + 0.3, tower.get_top()[1] - 0.2, 0.45):
            for xx in np.linspace(tower.get_left()[0] + 0.18, tower.get_right()[0] - 0.18, 2):
                if rng.random() < 0.7:
                    windows.add(Square(0.14, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=0.9).move_to([xx, yy, 0]))
    ground = Line([-7, -2.6, 0], [7, -2.6, 0], stroke_color=cfg.MUTED, stroke_width=3)
    scene.play(FadeIn(city), Create(ground), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(w) for w in windows], lag_ratio=0.01), run_time=1.6)
    msg = VGroup(txt("energy delivered", cfg.FONT["body"], cfg.ENERGY), eq(r"\neq", cfg.FONT["section"], cfg.RED),
                 txt("electrons delivered", cfg.FONT["body"], cfg.ELECTRON)).arrange(RIGHT, buff=0.4).move_to(UP * 3.0)
    scene.play(FadeIn(msg), run_time=0.8)

    # --- 7. Why can electrons move at all? ------------------------------------------------------------------------------------
    beat(scene, t, 6)
    q = VGroup(txt("Why can electrons move", cfg.FONT["title"], cfg.WHITE),
               txt("through copper at all?", cfg.FONT["title"], cfg.COPPER)).arrange(DOWN, buff=0.25)
    clear(scene, run_time=0.5)
    scene.play(FadeIn(q, shift=UP * 0.15), run_time=0.6)
    finish(scene, t, fill=lambda s: [q.animate.scale(1.04)])
