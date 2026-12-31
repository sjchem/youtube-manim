"""Scene 04 — Matter waves. A name card "Louis de Broglie · 1924" and the chip
"matter behaves as a wave"; an electron glides across and a white wave grows
around its path. The prediction: a gold momentum meter at p = 1 beside the
electron's wave (``DEBROGLIE``: schematic wavelength 1.6 at p = 1) with a gold
λ ruler; "speed it up: longer or shorter?" and a 3-2-1 countdown. The meter
rises to p = 2, the live wave tightens and the ruler halves ("p × 2 → λ × ½"),
then λ = h/p. On its own screen, three lines arrive one by one: λ = h/p (h:
Planck's constant), k = 2π/λ ("wiggles"), p = ħk boxed, with ħ = h/2π as a
small note; then the chip "wiggles in space = momentum". The NCERT example:
an electron accelerated through 100 V, λ = h/p, boxed λ ≈ 0.123 nm, drawn to
scale against a row of atoms 0.2 nm across (illustrative size). An electron
microscope's picture of atoms: a soft hexagonal lattice of glowing atoms
(illustrative). Finally the perfect electron wave everywhere, with its purple
probability band |ψ|² flat across the frame: one sharp momentum (gold tick),
no place (teal cross) — "an ideal".
"""

from manim_scenes.lesson_flow import *

D = pm.DEBROGLIE
G = Graph([-2.2, 0.45, 0], x_unit=1.0, y_unit=1.0, x_range=(0, 8.8), y_range=(-1.1, 1.1), x_label="", y_axis=False,
          arrows=False)
ATOM_NM = 0.2        # illustrative atom diameter for the scale drawing (atoms are about 0.1–0.3 nm across)


class Scene04MatterWaves(Scene):
    def construct(self) -> None:
        play_scene(self)


def momentum_meter(p: Callable[[], float], at) -> VGroup:
    meter = bar_meter(p, D.momenta[-1] * 1.25, at=at, height=3.0, width=0.6, color=cfg.P_COLOR)
    name = eq("p", cfg.FONT["section"], cfg.P_COLOR).next_to(meter.frame, DOWN, buff=0.2)
    word = txt("momentum", cfg.FONT["small"], cfg.P_COLOR).next_to(meter.frame, UP, buff=0.2)
    return VGroup(meter, name, word)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04", "Matter waves")

    # --- 0. de Broglie's bold guess -----------------------------------------------------------------------------------------
    card = VGroup(txt("Louis de Broglie", cfg.FONT["section"], cfg.WHITE), txt(str(D.year), cfg.FONT["section"], cfg.GOLD)) \
        .arrange(RIGHT, buff=0.45).move_to([0, 2.55, 0])
    scene.play(FadeIn(card, shift=DOWN * 0.1), run_time=0.8)
    along = ValueTracker(-6.6)
    e = electron([-6.6, -0.6, 0], 0.13)
    e.add_updater(lambda m: m.move_to([along.get_value(), -0.6, 0]))
    W0 = Graph([-6.8, -0.6, 0], x_unit=1.0, y_unit=0.7, x_range=(0, 13.6), y_range=(-1.1, 1.1), x_label="", y_axis=False,
               arrows=False)
    grow = LiveDraw(lambda: W0.curve(lambda x: np.cos(TAU * x / D.lam_base) * np.clip((along.get_value() + 6.8 - x) / 1.5, 0, 1)
                                     * np.exp(-((x - along.get_value() - 6.8) / 3.2) ** 2), cfg.PSI, 4,
                                     x0=0, x1=13.6, samples=900))
    scene.add(grow, e)
    scene.play(along.animate.set_value(5.6), run_time=4.2, rate_func=linear)
    guess = chip("matter behaves as a wave", cfg.SKY, cfg.FONT["body"]).move_to([0, -2.6, 0])
    play_in(scene, t, 1, FadeIn(guess, shift=UP * 0.1), run_time=0.6)

    # --- 1. predict: faster → longer or shorter? -------------------------------------------------------------------------
    beat(scene, t, 1)
    stop(e, grow)
    clear(scene, run_time=0.5)
    p = Knob(D.momenta[0])
    meter = momentum_meter(p, [-5.3, 0.2, 0])
    wave = LiveDraw(lambda: G.curve(lambda x: np.cos(TAU * x / D.schematic_wavelength(p())), cfg.PSI, 5, samples=700))
    ruler = LiveDraw(lambda: bracket(G.p(0, 1.35), G.p(D.schematic_wavelength(p()), 1.35), cfg.P_COLOR, r"\lambda",
                                     label_side=UP, buff=0.12))
    wave.alpha = ruler.alpha = 0.0
    scene.add(meter, wave, ruler)
    scene.play(wave.fade_to(1.0), ruler.fade_to(1.0), run_time=0.8)
    ask = txt("speed it up: longer or shorter?", cfg.FONT["body"], cfg.WHITE).move_to([1.4, -1.8, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [1.4, -3.0, 0], 3)
    play_in(scene, t, 2, FadeOut(ask), run_time=0.3)

    # --- 2. shorter: double p, half λ --------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(p.to(wave, D.momenta[1]), run_time=2.2)
    times = VGroup(eq(r"p\times 2", cfg.FONT["section"], cfg.P_COLOR), eq(r"\rightarrow", cfg.FONT["section"], cfg.MUTED),
                   eq(r"\lambda\times\tfrac{1}{2}", cfg.FONT["section"], cfg.P_COLOR)).arrange(RIGHT, buff=0.3)
    times.move_to([-0.3, -2.0, 0])
    scene.play(FadeIn(times, shift=UP * 0.1), run_time=0.6)
    law = eq_chip(r"\lambda = \frac{h}{p}", cfg.WHITE, cfg.FONT["section"]).move_to([4.7, -2.0, 0])
    play_in(scene, t, 3, FadeIn(law, shift=UP * 0.1), run_time=0.7)

    # --- 3. h, k and p = ħk ------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    stop(wave, ruler, meter)
    clear(scene, run_time=0.5)
    l1 = eq(r"\lambda = \frac{h}{p}", cfg.FONT["section"], cfg.WHITE)
    l2 = eq(r"k = \frac{2\pi}{\lambda}", cfg.FONT["section"], cfg.K_COLOR)
    l3 = eq(r"p = \hbar\,k", cfg.FONT["hero"], cfg.P_COLOR)
    lines = VGroup(l1, l2, l3).arrange(DOWN, buff=0.5).move_to([-2.2, 0.1, 0])
    notes = VGroup(txt("h: Planck's constant, tiny and fixed", cfg.FONT["small"], cfg.MUTED).next_to(l1, RIGHT, buff=0.7),
                   txt("k: how many wiggles", cfg.FONT["small"], cfg.MUTED).next_to(l2, RIGHT, buff=0.7))
    scene.play(FadeIn(l1, shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(notes[0]), run_time=0.5)
    scene.wait(1.6)
    scene.play(FadeIn(l2, shift=UP * 0.1), FadeIn(notes[1]), run_time=0.7)
    scene.wait(2.0)
    box = boxed(l3, cfg.RESULT)
    hbar = eq(r"\hbar = \frac{h}{2\pi}", cfg.FONT["small"], cfg.MUTED).next_to(box, RIGHT, buff=0.7)
    play_in(scene, t, 4, FadeIn(l3, shift=UP * 0.1), Create(box.frame), FadeIn(hbar), run_time=1.0)

    # --- 4. wiggles in space are momentum -----------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(l1, l2, notes, hbar)), run_time=0.4)
    scene.play(VGroup(l3, box.frame).animate.move_to([0, 1.2, 0]), run_time=0.6)
    same = chip("one wavenumber = one momentum", cfg.P_COLOR, cfg.FONT["body"]).move_to([0, -0.6, 0])
    play_in(scene, t, 5, FadeIn(same, shift=UP * 0.1), run_time=0.6)

    # --- 5. the textbook example: 100 V → 0.123 nm -------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.5)
    given = VGroup(electron(ORIGIN, 0.13), txt(f"accelerated through {D.volts:.0f} V", cfg.FONT["body"], cfg.WHITE)) \
        .arrange(RIGHT, buff=0.35).move_to([0, 2.55, 0])
    scene.play(FadeIn(given, shift=DOWN * 0.1), run_time=0.7)
    answer = boxed(eq(rf"\lambda \approx {fx(D.wavelength_nm, 3)}\ \text{{nm}}", cfg.FONT["section"], cfg.WHITE),
                   cfg.RESULT).move_to([0, 1.25, 0])
    scene.play(FadeIn(answer.body, shift=UP * 0.1), Create(answer.frame), run_time=0.9)
    # to scale: one nanometre = 9 screen units
    nm = 10.0
    x0 = -4.5
    atoms = VGroup(*[Circle(radius=ATOM_NM * nm / 2, stroke_color=cfg.PERIWINKLE, stroke_width=3, fill_color=cfg.PERIWINKLE,
                            fill_opacity=0.18).move_to([x0 + ATOM_NM * nm * (j + 0.5), -1.25, 0]) for j in range(5)])
    lam = D.wavelength_nm * nm
    S = Graph([x0, -1.25, 0], x_unit=1.0, y_unit=0.55, x_range=(0, ATOM_NM * nm * 5), y_range=(-1, 1), x_label="",
              y_axis=False, arrows=False)
    ewave = S.curve(lambda x: np.cos(TAU * x / lam), cfg.PSI, 4, samples=700)
    ruler = bracket(S.p(0, -2.75), S.p(lam, -2.75), cfg.P_COLOR, rf"{fx(D.wavelength_nm, 3)}\ \text{{nm}}", label_side=RIGHT)
    scene.play(LaggedStart(*[FadeIn(a) for a in atoms], lag_ratio=0.2), run_time=1.0)
    scene.play(Create(ewave), FadeIn(ruler), run_time=1.2)
    scale_note = note(f"to scale · atoms ≈ {ATOM_NM} nm across (illustrative)").move_to([3.4, 0.35, 0])
    play_in(scene, t, 6, FadeIn(scale_note), run_time=0.5)

    # --- 6. electron microscopes picture rows of atoms ------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.5)
    lattice = VGroup()
    for r in range(-3, 4):
        for c in range(-8, 9):
            x = c * 0.78 + (0.39 if r % 2 else 0)
            y = r * 0.68 + 0.1
            if abs(x) < 6.4:
                lattice.add(glow_dot([x, y, 0], cfg.PERIWINKLE, 0.09, reach=2.6))
    scene.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in lattice], lag_ratio=0.01), run_time=1.6)
    micro = VGroup(txt("an electron microscope's view of atoms", cfg.FONT["body"], cfg.WHITE),
                   note("illustrative")).arrange(DOWN, buff=0.15).move_to([0, -3.0, 0])
    micro_back = on_panel(micro, cfg.MUTED, 0.25, 0.97)
    play_in(scene, t, 7, FadeIn(micro_back, shift=UP * 0.1), run_time=0.6)

    # --- 7. a perfect electron wave: one momentum, no place ------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    F = Graph([0, 1.2, 0], x_unit=1.0, y_unit=1.0, x_range=(-7.2, 7.2), y_range=(-1.1, 1.1), x_label="", y_axis=False,
              arrows=False)
    everywhere = F.curve(lambda x: np.cos(TAU * x / D.lam_base), cfg.PSI, 4, samples=900)
    P = Graph([0, -1.4, 0], x_unit=1.0, y_unit=0.9, x_range=(-7.2, 7.2), y_range=(0, 1.1), x_label="", y_axis=False,
              arrows=False)
    band = VGroup(P.fill(lambda x: 0.8 + 0 * x, cfg.PROB, 0.3), P.curve(lambda x: 0.8 + 0 * x, cfg.PROB, 4))
    band_name = eq(r"|\psi|^2", cfg.FONT["body"], cfg.PROB).move_to(P.p(-6.2, 1.25))
    scene.play(Create(everywhere), run_time=1.0)
    scene.play(FadeIn(band, shift=UP * 0.1), FadeIn(band_name), run_time=0.8)
    flat = txt("the same chance everywhere", cfg.FONT["small"], cfg.PROB).move_to(P.p(1.6, 1.25))
    scene.play(FadeIn(flat), run_time=0.5)
    rows = VGroup(VGroup(txt("one sharp momentum", cfg.FONT["body"], cfg.P_COLOR), check_mark(0.28)).arrange(RIGHT, buff=0.25),
                  VGroup(txt("no place", cfg.FONT["body"], cfg.X_COLOR), cross_mark(0.22)).arrange(RIGHT, buff=0.25)) \
        .arrange(RIGHT, buff=1.2).move_to([0, -2.4, 0])
    scene.play(FadeIn(rows[0], shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(rows[1], shift=UP * 0.1), run_time=0.6)
    ideal = note("an ideal: a real electron needs a different wave").move_to([0, -3.35, 0])
    scene.play(FadeIn(ideal), run_time=0.5)
    finish(scene, t, fill=lambda left: [Indicate(rows[1], color=cfg.X_COLOR, scale_factor=1.0)])
