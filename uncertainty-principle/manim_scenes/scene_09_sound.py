"""Scene 09 — The same trade-off in sound. The trade-off machine of scene 08
returns with new names: "in time" on the left, "frequencies" on the right, a
speaker between them. A long, steady note plays (``SOUND``: 440 Hz, Gaussian
envelope σ = 0.35 s); its spectrum, the FFT of the very sound that is played,
is one narrow spike at 440 Hz ("one narrow spike"). The note shrinks live into
a click (σ = 0.4 ms) while the spectrum spreads into a broad hill, and the
click plays ("sharp in time" / "no clear pitch"; "short sound → many
frequencies"). The carrier wiggles on the left are drawn slowed down (labelled).
Wi-Fi: two rows (``WIFI``, schematic pulses): a 20 MHz channel carrying a few
long pulses, then a 160 MHz channel carrying eight times as many short ones
in the same time ("fast Wi-Fi needs wide channels"). The close: two matched
rows, "sound: time ⇄ frequency" and "electron: position ⇄ momentum", then
"the limit is built into the wave".
"""

from manim_scenes.lesson_flow import *

S, W = pm.SOUND, pm.WIFI
F_DRAW = 9.0          # carrier wiggles per second as drawn (the real 440 Hz would be a solid block)
SIGMA_DRAWN_MIN = 0.012
F_SHOWN = 1000.0
TIME_G = Graph([-3.7, 0.75, 0], x_unit=2.7, y_unit=1.15, x_range=(-1.0, 1.0), y_range=(-1.1, 1.1), x_label="t",
               y_axis=False)
FREQ_G = Graph([1.0, -0.4, 0], x_unit=5.3 / F_SHOWN, y_unit=2.2, x_range=(0.0, F_SHOWN), y_range=(0, 1.1),
               x_label="f", y_axis=False, x_ticks=(S.f,), tick_tex={S.f: ""})
HZ_TAG = txt(f"{rd.fixed(S.f, 0)} Hz", cfg.FONT["tiny"], cfg.MUTED).next_to(FREQ_G.p(S.f, 0), DOWN, buff=0.18)


class Scene09Sound(Scene):
    def construct(self) -> None:
        play_scene(self)


def sigma_at(u: float) -> float:
    """u = 0: the long note; u = 1: the click (log-spaced in between)."""
    return float(np.exp(np.log(S.long_sigma) * (1 - u) + np.log(S.click_sigma) * u))


def time_signal(sigma: float) -> VGroup:
    s = max(sigma, SIGMA_DRAWN_MIN)
    xs = np.union1d(np.linspace(-1, 1, 700), np.clip(np.linspace(-6 * s, 6 * s, 220), -1, 1))
    env = np.exp(-xs ** 2 / (4 * s ** 2))
    pts = lambda ys: [TIME_G.p(x, y) for x, y in zip(xs, ys)]
    line = VMobject(fill_opacity=0).set_points_as_corners(pts(env * np.cos(TAU * F_DRAW * xs)))
    up = VMobject(fill_opacity=0).set_points_as_corners(pts(env))
    down = VMobject(fill_opacity=0).set_points_as_corners(pts(-env))
    return VGroup(up.set_stroke(cfg.X_COLOR, 3, 0.8), down.set_stroke(cfg.X_COLOR, 3, 0.8),
                  line.copy().set_stroke(cfg.PSI, 12, 0.12), line.set_stroke(cfg.PSI, 4))


def freq_signal(sigma: float) -> VGroup:
    f, a = S.spectrum(sigma)
    keep = f <= F_SHOWN
    f, a = f[keep], a[keep]
    top = [FREQ_G.p(x, y) for x, y in zip(f, a)]
    fill = Polygon(FREQ_G.p(f[0], 0), *top, FREQ_G.p(f[-1], 0), stroke_width=0, fill_color=cfg.K_COLOR,
                   fill_opacity=0.3)
    line = VMobject(fill_opacity=0).set_points_as_corners(top)
    return VGroup(fill, line.copy().set_stroke(cfg.K_COLOR, 12, 0.12), line.set_stroke(cfg.K_COLOR, 4))


def pulse_row(row: int, y: float) -> tuple[Graph, VGroup]:
    g = Graph([-3.5, y, 0], x_unit=2.75, y_unit=0.85, x_range=(-1.0, 1.0), y_range=(0, 1.1), x_label="t",
              y_axis=False, arrows=True)
    n = W.pulses[row]
    centres = -1 + (np.arange(n) + 0.5) * 2 / n
    s = W.pulse_sigma(row)
    f = lambda x: np.exp(-(np.subtract.outer(x, centres)) ** 2 / (2 * s ** 2)).sum(axis=-1)
    return g, g.curve(f, cfg.PSI, 4, samples=1400)


def band(row: int, y: float, unit: float) -> VGroup:
    width = W.widths_mhz[row] * unit
    axis = Arrow([1.0, y, 0], [6.6, y, 0], buff=0, stroke_color=cfg.MUTED, stroke_width=3.2, tip_length=0.22,
                 max_tip_length_to_length_ratio=0.05)
    name = eq("f", cfg.FONT["small"], cfg.MUTED).next_to(axis.get_end(), DOWN, buff=0.14).align_to(axis.get_end(), RIGHT)
    block = Rectangle(width=width, height=0.85, stroke_color=cfg.K_COLOR, stroke_width=3, fill_color=cfg.K_COLOR,
                      fill_opacity=0.35).move_to([3.7, y + 0.425, 0])
    label = txt(f"{rd.fixed(W.widths_mhz[row], 0)} MHz channel", cfg.FONT["small"], cfg.K_COLOR)
    label.next_to(block, UP, buff=0.15)
    return VGroup(axis, name, block, label)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "The same trade-off in sound")
    u = Knob(0.0)

    # --- 0. the machine, renamed --------------------------------------------------------------------------------------------
    heads = VGroup(txt("in time", cfg.FONT["body"], cfg.X_COLOR).move_to([-3.7, 2.6, 0]),
                   txt("frequencies", cfg.FONT["body"], cfg.K_COLOR).move_to([3.65, 2.6, 0]))
    spk = speaker(cfg.WHITE, 0.62).move_to([0, 2.55, 0])
    divider = Line([0, 1.95, 0], [0, -1.95, 0], stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.45)
    scene.play(FadeIn(spk, scale=0.8), run_time=0.6)
    scene.play(FadeIn(TIME_G.axes), FadeIn(TIME_G.names), FadeIn(FREQ_G.axes), FadeIn(FREQ_G.names),
               FadeIn(FREQ_G.ticks), FadeIn(HZ_TAG), Create(divider), FadeIn(heads), run_time=0.9)
    play_in(scene, t, 1, pulse(spk), run_time=0.8)

    # --- 1. a long, steady note: one narrow spike --------------------------------------------------------------------------
    beat(scene, t, 1)
    wave = LiveDraw(lambda: time_signal(sigma_at(u())))
    spec = LiveDraw(lambda: freq_signal(sigma_at(u())))
    wave.alpha = spec.alpha = 0.0
    scene.add(wave, spec)
    play_tone(scene, "long_note")
    scene.play(wave.fade_to(1.0), pulse(spk, run_time=1.2), run_time=1.2)
    long_name = txt("a long note", cfg.FONT["small"], cfg.WHITE).move_to([-3.7, -0.95, 0])
    slow = note("wiggles drawn slowed down").move_to([-3.7, -1.75, 0])
    scene.play(FadeIn(long_name), FadeIn(slow), pulse(spk), run_time=0.8)
    scene.play(spec.fade_to(1.0), run_time=1.2)
    spike = txt("one narrow spike", cfg.FONT["small"], cfg.K_COLOR).move_to(FREQ_G.p(S.f, 1.0) + RIGHT * 2.0)
    point = Arrow(spike.get_left() + LEFT * 0.05, FREQ_G.p(S.f, 0.92) + RIGHT * 0.08, buff=0.05, stroke_color=cfg.K_COLOR,
                  stroke_width=4, tip_length=0.2, max_tip_length_to_length_ratio=0.3)
    scene.play(FadeIn(spike, shift=LEFT * 0.1), GrowArrow(point), run_time=0.7)
    clear_pitch = txt("a clear pitch", cfg.FONT["small"], cfg.MUTED).move_to([3.65, -1.55, 0])
    play_in(scene, t, 2, FadeIn(clear_pitch), run_time=0.5)

    # --- 2. now a very short click -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(spike), FadeOut(point), FadeOut(clear_pitch), FadeOut(long_name), run_time=0.4)
    press = squeeze_arrows(TIME_G.p(0, 0), 1.9, cfg.X_COLOR)
    scene.play(FadeIn(press), run_time=0.3)
    scene.play(u.to(wave, 1.0, rate_func=smooth),
               press.animate.become(squeeze_arrows(TIME_G.p(0, 0), 0.35, cfg.X_COLOR)), run_time=2.4)
    play_tone(scene, "click")
    play_in(scene, t, 3, FadeOut(press), pulse(spk, run_time=0.5), run_time=0.6)

    # --- 3. sharp in time, no clear pitch ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    sharp = txt("sharp in time", cfg.FONT["small"], cfg.X_COLOR).move_to([-3.7, -0.95, 0])
    broad = txt("no clear pitch", cfg.FONT["small"], cfg.K_COLOR).move_to([3.65, -1.55, 0])
    scene.play(FadeIn(sharp, shift=UP * 0.1), run_time=0.5)
    scene.wait(0.6)
    scene.play(FadeIn(broad, shift=UP * 0.1), run_time=0.5)
    scene.wait(1.0)
    rule = chip("short sound → many frequencies", cfg.GOLD, cfg.FONT["body"]).move_to([0, -2.75, 0])
    scene.play(FadeOut(slow), FadeIn(rule, shift=UP * 0.1), run_time=0.6)
    scene.wait(1.0)
    play_tone(scene, "click")
    play_in(scene, t, 4, pulse(spk, run_time=0.5), run_time=0.6)

    # --- 4. Wi-Fi: shorter pulses need a wider band -----------------------------------------------------------------------------
    beat(scene, t, 4)
    stop(wave, spec)
    clear(scene, run_time=0.6)
    wifi = VGroup(*[Arc(radius=r, start_angle=PI / 4, angle=PI / 2, stroke_color=cfg.WHITE, stroke_width=6)
                    for r in (0.22, 0.44, 0.66)], Dot([0, 0, 0], radius=0.08, color=cfg.WHITE))
    wifi.move_to([-1.2, 2.75, 0])
    head = txt("Wi-Fi", cfg.FONT["section"], cfg.WHITE).next_to(wifi, RIGHT, buff=0.3)
    scene.play(FadeIn(wifi, scale=0.8), FadeIn(head), run_time=0.6)
    unit = 4.6 / W.widths_mhz[1]
    rows = []
    for row, y in ((0, 0.75), (1, -1.85)):
        g, signal = pulse_row(row, y)
        tag = txt(("slower: long pulses", "faster: short pulses")[row], cfg.FONT["small"],
                  cfg.X_COLOR).move_to([-3.5, y + 1.45, 0])
        b = band(row, y, unit)
        scene.play(FadeIn(g.axes), FadeIn(g.names), FadeIn(tag), run_time=0.4)
        scene.play(Create(signal), run_time=1.6, rate_func=linear)
        scene.play(FadeIn(b[:2]), GrowFromCenter(b[2]), FadeIn(b[3]), run_time=0.8)
        rows.append(VGroup(g.group, signal, tag, b))
        scene.wait(0.5)
    schem = note("schematic pulses").move_to([-3.5, -2.55, 0])
    fast = chip("fast Wi-Fi needs wide channels", cfg.GREEN, cfg.FONT["body"]).move_to([0, -3.15, 0])
    scene.play(FadeIn(schem), run_time=0.4)
    play_in(scene, t, 5, FadeIn(fast, shift=UP * 0.1), run_time=0.6)

    # --- 5. sound and electron: the same rule ----------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, run_time=0.6)

    def pair_row(icon: Mobject, who: str, left: str, right: str, y: float) -> VGroup:
        icon.move_to([-5.2, y, 0])
        name = txt(who, cfg.FONT["body"], cfg.WHITE).next_to(icon, RIGHT, buff=0.35)
        a = txt(left, cfg.FONT["body"], cfg.X_COLOR)
        arrow = eq(r"\rightleftarrows", cfg.FONT["section"], cfg.WHITE)
        b = txt(right, cfg.FONT["body"], cfg.K_COLOR)
        trade = VGroup(a, arrow, b).arrange(RIGHT, buff=0.35).move_to([2.1, y, 0])
        return VGroup(icon, name, trade)

    sound_row = pair_row(speaker(cfg.WHITE, 0.6), "sound", "time", "frequency", 1.35)
    elec_row = pair_row(electron(radius=0.16), "electron", "position", "momentum", -0.05)
    scene.play(FadeIn(sound_row[:2]), run_time=0.5)
    scene.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in sound_row[2]], lag_ratio=0.3), run_time=1.0)
    scene.wait(2.0)
    scene.play(FadeIn(elec_row[:2]), run_time=0.5)
    scene.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in elec_row[2]], lag_ratio=0.3), run_time=1.0)
    scene.wait(2.4)
    icon = wave_icon(cfg.PSI, 1.0)
    built = txt("the limit is built into the wave", cfg.FONT["body"], cfg.RESULT)
    closing = VGroup(icon, built).arrange(RIGHT, buff=0.45).move_to([0, -1.9, 0])
    box = boxed(closing, cfg.RESULT)
    scene.play(FadeIn(closing, shift=UP * 0.1), Create(box.frame), run_time=0.9)
    finish(scene, t, fill=lambda left: [Indicate(icon, color=cfg.RESULT, scale_factor=1.08)])
