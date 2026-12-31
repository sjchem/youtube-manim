"""Scene 14 — Heat in a ring. A beveled metal ring with temperature colours, top half
hot (100 °C, orange-red) and bottom half cold (0 °C, ice blue)
(``HEAT.temperature``). A marker follows the projected rim as it
unrolls beside the ring. On the graph, the temperature against position
round the ring is a square wave about the dashed 50 °C line; bars below show
its odd harmonics 1×, 3×, 5×, 7× (``HEAT.amplitude``). Heat treats each
harmonic separately: each bar only shrinks. Prediction (countdown): which
fades fastest? Time runs (illustrative times ``HEAT.snapshots``): the 7× and
5× bars collapse first while the 1× bar barely moves; chips give the rates —
3× fades 9 times faster, 5× 25 times faster (``HEAT.fade_rate`` = n²). The
sharp edges of the graph melt into one gentle wave and then flatten to 50 °C
everywhere, the ring's colours following. "one hard problem → many easy
ones" closes the scene.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.thermal_mesh import metal_ring

H = pm.HEAT
RING_C = np.array([-4.7, 0.55, 0.0])
RING_R = 1.7
SEGMENTS = 120
TG = Graph([-1.5, 0.35, 0], x_unit=6.9, y_unit=0.022, x_range=(0, 1.04), y_range=(0, 108), x_label="",
           y_ticks=(H.cold, H.mean, H.hot), tick_size=30)
BAR_BASE = -2.75
BAR_X0 = -0.9


class Scene14HeatRing(Scene):
    def construct(self) -> None:
        play_scene(self)


def heat_color(temp: float) -> str:
    a = float(np.clip((temp - H.cold) / (H.hot - H.cold), 0, 1))
    return mu.mix(cfg.ICE, cfg.HOT, a)


class Ring(Stage):
    """A tilted annulus whose surface samples the same field as the plot."""

    def __init__(self, s: Callable[[], float], *, presence: float = 1.0) -> None:
        super().__init__(at=RING_C, pitch=0.46, distance=26, presence=presence)
        self.add_body(metal_ring(RING_R, SEGMENTS, lambda angles: (H.temperature(angles, s()) - H.cold) /
                                 (H.hot - H.cold), cfg.ICE, cfg.HOT))

    def sample_point(self, fraction: float) -> np.ndarray:
        """The scan marker follows the center of the visible front face."""
        angle = TAU * fraction
        return self.screen_point([RING_R * np.cos(angle), RING_R * np.sin(angle), 0.23])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "14", "Heat in a ring")
    s = ValueTracker(0.0)

    # --- 0. a metal ring, half hot, half cold ------------------------------------------------------------------------------
    ring = Ring(s.get_value, presence=0)
    scene.add(ring)
    scene.play(ring.fade(ring, 1.0), run_time=1.0)
    hot = txt(f"{fx(H.hot)} °C", cfg.FONT["section"], cfg.HOT).move_to(RING_C + UP * (RING_R + 0.75))
    cold = txt(f"{fx(H.cold)} °C", cfg.FONT["section"], cfg.ICE).move_to(RING_C + DOWN * (RING_R + 0.75))
    scene.play(FadeIn(hot, shift=DOWN * 0.1), run_time=0.6)
    scene.play(FadeIn(cold, shift=UP * 0.1), run_time=0.6)
    metal = note("a metal ring, half hot and half cold", size=cfg.FONT["small"]).move_to([1.6, 0.55, 0])
    play_in(scene, t, 1, FadeIn(metal), *ring.turn(pitch=0.28), run_time=1.25)

    # --- 1. around the ring: a square wave -----------------------------------------------------------------------------------
    beat(scene, t, 1)
    mid_line = TG.hline(H.mean, cfg.MUTED, 2.5, 0.7, x0=0, x1=1.0)
    curve = live(VGroup(), lambda: TG.curve(lambda x: H.temperature(TAU * np.asarray(x), s.get_value()), 0, 1.0,
                                            heat_color(H.hot), 5, samples=500))
    walker = ValueTracker(0.0)
    sweep_dot = live(VGroup(), lambda: glow_dot(ring.sample_point(walker.get_value()), cfg.SUM, 0.10))
    around = txt("around the ring", cfg.FONT["small"], cfg.MUTED).next_to(TG.p(1.0, 0), DOWN, buff=0.2)
    scene.play(FadeOut(metal), run_time=0.3)
    scene.play(FadeIn(TG.axes), FadeIn(around), FadeIn(TG.ticks), FadeIn(mid_line), run_time=0.5)
    partial = TG.trace(lambda x: H.temperature(TAU * np.asarray(x), 0.0), walker.get_value, heat_color(H.hot), 5)
    scene.add(sweep_dot, partial)
    scene.play(walker.animate(rate_func=linear).set_value(1.0), run_time=3.2)
    freeze(partial, sweep_dot)
    scene.remove(partial, sweep_dot)
    scene.add(curve)
    square = chip("a square wave", cfg.GOLD, cfg.FONT["small"]).move_to(TG.p(0.75, 95))
    scene.play(FadeIn(square), run_time=0.5)
    bars = live(VGroup(), lambda: VGroup(*[
        Rectangle(width=0.7, height=max(1.9 * H.amplitude(n, s.get_value()) / H.amplitude(1), 0.02), stroke_width=0,
                  fill_color=cfg.harmonic_color(n), fill_opacity=0.92)
        .move_to([BAR_X0 + 1.2 * k, BAR_BASE + max(1.9 * H.amplitude(n, s.get_value()) / H.amplitude(1), 0.02) / 2, 0])
        for k, n in enumerate(H.shown_harmonics)]))
    bar_names = VGroup(*[txt(f"{n}×", 30, cfg.harmonic_color(n)).move_to([BAR_X0 + 1.2 * k, BAR_BASE - 0.3, 0])
                         for k, n in enumerate(H.shown_harmonics)])
    floor = Line([BAR_X0 - 0.6, BAR_BASE, 0], [BAR_X0 + 1.2 * 3 + 0.6, BAR_BASE, 0], stroke_color=cfg.MUTED, stroke_width=2.5)
    odd = txt("the same odd harmonics", cfg.FONT["small"], cfg.MUTED).move_to([4.6, -1.4, 0])
    play_in(scene, t, 2, FadeIn(floor), FadeIn(bars), FadeIn(bar_names), FadeIn(odd), run_time=0.8)

    # --- 2. each harmonic simply fades ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(odd), FadeOut(square), run_time=0.4)
    rule = VGroup(
        txt("each harmonic", cfg.FONT["small"], cfg.WHITE),
        txt("simply fades,", cfg.FONT["small"], cfg.GOLD),
        txt("keeping its shape", cfg.FONT["small"], cfg.WHITE),
    ).arrange(DOWN, buff=0.16).move_to([5.25, -1.65, 0])
    times = note("illustrative times").move_to([-4.7, -3.3, 0])
    scene.play(FadeIn(rule, shift=UP * 0.1), FadeIn(times), FadeOut(hot), FadeOut(cold), run_time=0.7)
    play_in(scene, t, 3, s.animate(rate_func=linear).set_value(H.snapshots[1]), run_time=3.5)

    # --- 3. predict ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    ask = VGroup(txt("which fades", cfg.FONT["body"], cfg.GOLD), txt("fastest?", cfg.FONT["body"], cfg.GOLD)) \
        .arrange(DOWN, buff=0.15).move_to([4.6, -1.05, 0])
    scene.play(FadeOut(rule), run_time=0.3)
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.5)
    countdown(scene, [4.6, -2.65, 0], 3)
    beat(scene, t, 4)

    # --- 4. the fast ones: n² times faster ----------------------------------------------------------------------------------
    scene.play(FadeOut(ask), run_time=0.3)
    scene.play(s.animate(rate_func=smooth).set_value(H.snapshots[2]), run_time=4.0)
    rates = VGroup(*[VGroup(txt(f"{n}×", cfg.FONT["body"], cfg.harmonic_color(n)),
                            txt(f"fades {fx(H.fade_rate(n))}× faster", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.25)
                     for n in H.shown_harmonics[1:3]]).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.4, -1.7, 0])
    scene.play(FadeIn(rates[0], shift=UP * 0.1), run_time=0.5)
    scene.wait(1.2)
    play_in(scene, t, 5, FadeIn(rates[1], shift=UP * 0.1), run_time=0.5)

    # --- 5. the edges melt; one gentle wave; flat at 50 °C ---------------------------------------------------------------------
    beat(scene, t, 5)
    melt = txt("sharp edges melt first", cfg.FONT["body"], cfg.GOLD).move_to([4.4, -1.7, 0])
    scene.play(FadeOut(rates), run_time=0.3)
    scene.play(FadeIn(melt), s.animate(rate_func=smooth).set_value(H.snapshots[3]), run_time=2.7)
    scene.play(s.animate(rate_func=rate_functions.ease_out_sine).set_value(H.snapshots[4]), run_time=3.5)
    flat = chip(f"{fx(H.mean)} °C everywhere", cfg.GOLD, cfg.FONT["body"]).move_to([4.4, -1.7, 0])
    scene.play(FadeOut(melt), run_time=0.3)
    play_in(scene, t, 6, FadeIn(flat, shift=UP * 0.1), run_time=0.5)

    # --- 6. why Fourier invented his series --------------------------------------------------------------------------------
    beat(scene, t, 6)
    why = VGroup(txt("one hard problem", cfg.FONT["body"], cfg.MISS), txt("→", cfg.FONT["body"], cfg.MUTED),
                 txt("many easy ones", cfg.FONT["body"], cfg.GREEN)).arrange(RIGHT, buff=0.3).move_to([1.9, 3.2, 0])
    scene.play(FadeIn(why, shift=DOWN * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(why[2], color=cfg.GREEN, scale_factor=1.06)])
