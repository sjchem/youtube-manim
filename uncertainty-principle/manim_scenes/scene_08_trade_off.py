"""Scene 08 — The trade-off machine. Two panels share one knob, Δx (``TRADE``,
scaled units, labelled "illustrative units"). Left, "in space": the packet in
white inside its teal envelope, with a teal Δx bracket and a live readout.
Right, "wavenumbers": its gold spread with a gold Δk bracket and readout.
Start wide: Δx = 2, Δk = ¼ ("waves almost identical"). The prediction:
"squeeze to half: what happens on the right?" with a 3-2-1 countdown. Teal
arrows press the packet to Δx = 1 and the right panel doubles (Δk = ½, "× 2");
again to Δx = ½ and it reaches Δk = 1 ("× 4"). A product readout
Δx·Δk = 0.50 sits between them, and a three-row table fills: 2 × ¼, 1 × ½,
½ × 1 — always ½. Finally the knob wobbles freely (wide, narrow, wide)
while the product stays locked at 0.50, and the chip names it: a wave can't
be narrow in space and in wavenumber at once.
"""

from manim_scenes.lesson_flow import *

T = pm.TRADE
S_WIDE, S_MID, S_NARROW = T.sigmas
LEFT_G = Graph([-3.75, 0.95, 0], x_unit=0.52, y_unit=1.15, x_range=(-6.4, 6.4), y_range=(-1.1, 1.1), x_label="x",
               y_axis=False)
RIGHT_G = Graph([3.75, -0.15, 0], x_unit=0.98, y_unit=2.0, x_range=(-3.3, 3.3), y_range=(0, 1.1), x_label="k",
                y_axis=False)


class Scene08TradeOff(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "The trade-off machine")
    sig = Knob(S_WIDE)
    packet = lambda: T.packet(sig())

    # --- 0. two panels ------------------------------------------------------------------------------------------------------
    wave = LiveDraw(lambda: VGroup(
        LEFT_G.path(packet().envelope, samples=260).set_stroke(cfg.X_COLOR, 3, 0.85),
        LEFT_G.path(lambda x: -packet().envelope(x), samples=260).set_stroke(cfg.X_COLOR, 3, 0.85),
        LEFT_G.curve(packet().wave, cfg.PSI, 4, samples=900)))
    spec = LiveDraw(lambda: VGroup(RIGHT_G.fill(lambda u: packet().spectrum(u + T.k0), cfg.K_COLOR, 0.28),
                                   RIGHT_G.curve(lambda u: packet().spectrum(u + T.k0), cfg.K_COLOR, 4, samples=300)))
    wave.alpha = spec.alpha = 0.0
    scene.add(wave, spec)
    heads = VGroup(txt("bell-shaped packet", cfg.FONT["body"], cfg.X_COLOR).move_to([-3.75, 2.6, 0]),
                   txt("wavenumbers", cfg.FONT["body"], cfg.K_COLOR).move_to([3.75, 2.6, 0]))
    divider = Line([0, 2.4, 0], [0, -1.95, 0], stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.45)
    scene.play(FadeIn(LEFT_G.axes), FadeIn(LEFT_G.names), FadeIn(RIGHT_G.axes), FadeIn(RIGHT_G.names), Create(divider),
               run_time=0.8)
    scene.play(wave.fade_to(1.0), FadeIn(heads[0]), run_time=0.9)
    scene.play(spec.fade_to(1.0), FadeIn(heads[1]), run_time=0.9)
    units = note("illustrative units").move_to([0, -3.45, 0])
    play_in(scene, t, 1, FadeIn(units), run_time=0.4)

    # --- 1. start wide: Δx = 2, Δk = ¼ --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    dxb = LiveDraw(lambda: bracket(LEFT_G.p(-sig(), -1.45), LEFT_G.p(sig(), -1.45), cfg.X_COLOR, None))
    dkb = LiveDraw(lambda: bracket(RIGHT_G.p(-1 / (2 * sig()), -0.42), RIGHT_G.p(1 / (2 * sig()), -0.42), cfg.K_COLOR, None))
    dxb.alpha = dkb.alpha = 0.0
    scene.add(dxb, dkb)
    rx = readout(r"\Delta x =", lambda: packet().dx, 2, "", cfg.X_COLOR, size=46).move_to([-3.75, -1.6, 0])
    rk = readout(r"\Delta k =", lambda: packet().dk, 2, "", cfg.K_COLOR, size=46).move_to([3.75, -1.6, 0])
    scene.play(dxb.fade_to(1.0), FadeIn(rx), run_time=0.8)
    scene.wait(0.8)
    scene.play(dkb.fade_to(1.0), FadeIn(rk), run_time=0.8)
    same = txt("waves almost identical", cfg.FONT["small"], cfg.MUTED).move_to([3.75, -2.6, 0])
    play_in(scene, t, 2, FadeIn(same), run_time=0.5)

    # --- 2. predict ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(same), run_time=0.3)
    ask = txt("squeeze to half: what happens on the right?", cfg.FONT["body"], cfg.WHITE).move_to([0, -2.7, 0])
    scene.play(FadeOut(units), FadeIn(ask), run_time=0.5)
    countdown(scene, [6.4, 1.5, 0], 3)
    play_in(scene, t, 3, FadeOut(ask), run_time=0.3)

    # --- 3. half as wide → twice the spread ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    press = squeeze_arrows(LEFT_G.p(0, 0), S_WIDE * LEFT_G.xu * 1.6, cfg.X_COLOR)
    scene.play(FadeIn(press), run_time=0.3)
    scene.play(sig.to(wave, S_MID), press.animate.become(squeeze_arrows(LEFT_G.p(0, 0), S_MID * LEFT_G.xu * 1.6, cfg.X_COLOR)),
               run_time=2.4)
    x2 = eq(r"\times 2", cfg.FONT["section"], cfg.K_COLOR).move_to([6.4, 1.6, 0])
    play_in(scene, t, 4, FadeIn(x2, scale=1.2), run_time=0.5)

    # --- 4. a quarter of the width → four times ---------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(sig.to(wave, S_NARROW),
               press.animate.become(squeeze_arrows(LEFT_G.p(0, 0), S_NARROW * LEFT_G.xu * 1.6, cfg.X_COLOR)),
               FadeOut(x2), run_time=2.4)
    x4 = eq(r"\times 4", cfg.FONT["section"], cfg.K_COLOR).move_to([6.4, 1.6, 0])
    play_in(scene, t, 5, FadeIn(x4, scale=1.2), FadeOut(press), run_time=0.5)

    # --- 5. multiply: always one half -------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(x4), run_time=0.3)
    rows = VGroup()
    for p in T.cases:
        dx_t, dk_t = rd.frac_tex(rd.frac(p.dx)), rd.frac_tex(rd.frac(p.dk))
        rows.add(eq([dx_t, r"\times", dk_t, "=", rd.frac_tex(rd.frac(p.product))], cfg.FONT["body"], cfg.WHITE))
        paint(rows[-1], {0: cfg.X_COLOR, 2: cfg.K_COLOR, 4: cfg.RESULT})
    rows.arrange(RIGHT, buff=1.0).move_to([0, -2.75, 0])
    for row in rows:
        scene.play(FadeIn(row, shift=UP * 0.1), run_time=0.6)
        scene.wait(0.6)
    prod = boxed(eq(r"\Delta x\,\Delta k = \tfrac{1}{2}", cfg.FONT["section"], cfg.WHITE), cfg.RESULT).move_to([0, -2.75, 0])
    scene.play(FadeOut(rows), run_time=0.35)
    play_in(scene, t, 6, FadeIn(prod.body, shift=UP * 0.1), Create(prod.frame), run_time=0.8)

    # --- 6. locked: a property of all waves -------------------------------------------------------------------------------------
    beat(scene, t, 6)
    rp = readout(r"\Delta x\,\Delta k =", lambda: packet().product, 2, "", cfg.RESULT, size=50).move_to([0, -2.75, 0])
    scene.play(FadeOut(prod), run_time=0.35)
    scene.play(FadeIn(rp), run_time=0.4)
    scene.play(sig.to(wave, 1.6), run_time=1.6)
    scene.play(sig.to(wave, 0.7), run_time=1.4)
    trade = chip("narrow in space ⇄ wide in wavenumber", cfg.GOLD, cfg.FONT["body"]).move_to([0, 2.75, 0])
    scene.play(FadeOut(heads), run_time=0.3)
    scene.play(FadeIn(trade, shift=UP * 0.1), run_time=0.5)
    finish(scene, t, fill=lambda left: [sig.to(wave, S_MID)])
