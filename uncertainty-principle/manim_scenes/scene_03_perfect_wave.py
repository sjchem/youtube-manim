"""Scene 03 — The problem with a perfect wave. One sky-blue sine wave
(``PERFECT``: wavelength 1.6) runs across the whole frame and slides steadily
to the right, its ends fading into the edges ("forever" both ways); a tuning
fork hums beside it. The wave stops with a peak on every multiple of λ. Gold
rulers measure peak to peak at three places: the same λ each time. "Where is
this wave?" — a 3-2-1 countdown, then a teal pointer lands on one peak, hops
to the next and the next, and finally every peak lights teal at once: no
place is special. A verdict panel: "wavelength: sharp" with a green tick,
"position: nowhere" with a red cross. A small electron glows and melts into
the wave: in a moment, it becomes an electron.
"""

from manim_scenes.lesson_flow import *

W = pm.PERFECT
HALF = 7.4
G = Graph([0, 0.7, 0], x_unit=1.0, y_unit=1.3, x_range=(-HALF, HALF), y_range=(-1.1, 1.1), x_label="", y_axis=False,
          arrows=False)


class Scene03PerfectWave(Scene):
    def construct(self) -> None:
        play_scene(self)


def faded_wave(shift: float, color: str = cfg.SKY, width: float = 5) -> VGroup:
    """The wave, shifted right by ``shift``, fading out over the last 1.6 units at each edge."""
    group = VGroup()
    edges = np.linspace(-HALF, HALF, 37)
    for a, b in zip(edges[:-1], edges[1:]):
        m = (a + b) / 2
        fade = float(np.clip((HALF - abs(m)) / 1.6, 0, 1))
        seg = G.path(lambda x: W.at(x - shift), a, b, 30).set_stroke(color, width, fade)
        glow = seg.copy().set_stroke(color, width * 3, 0.13 * fade)
        group.add(glow, seg)
    return group


def tuning_fork(at, color: str = cfg.STEEL) -> VGroup:
    prongs = VGroup(*[RoundedRectangle(width=0.13, height=1.2, corner_radius=0.06, stroke_width=0, fill_color=color,
                                       fill_opacity=1).shift(RIGHT * d * 0.22 + UP * 0.6) for d in (-1, 1)])
    yoke = Arc(radius=0.22, start_angle=PI, angle=PI, stroke_color=color, stroke_width=9)
    handle = RoundedRectangle(width=0.12, height=0.8, corner_radius=0.05, stroke_width=0, fill_color=color,
                              fill_opacity=1).shift(DOWN * 0.62)
    hum = VGroup(*[Arc(radius=r, start_angle=-0.6, angle=1.2, stroke_color=cfg.SKY, stroke_width=4, stroke_opacity=0.8)
                   .shift(RIGHT * 0.3 + UP * 0.75) for r in (0.35, 0.6)])
    fork = VGroup(prongs, yoke, handle, hum).move_to(at)
    fork.hum = hum
    return fork


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "The problem with a perfect wave")

    # --- 0. one perfect wave, forever ---------------------------------------------------------------------------------------
    slide = ValueTracker(-3 * W.wavelength)
    live_wave = LiveDraw(lambda: faded_wave(slide.get_value()))
    live_wave.alpha = 0.0
    scene.add(live_wave)
    fork = tuning_fork([-5.9, -2.2, 0]).scale(1.5)
    forever = VGroup(txt("← forever", cfg.FONT["small"], cfg.MUTED).move_to([-5.7, 2.35, 0]),
                     txt("forever →", cfg.FONT["small"], cfg.MUTED).move_to([5.7, 2.35, 0]))
    scene.play(live_wave.fade_to(1.0), FadeIn(fork), run_time=1.0)
    scene.play(slide.animate(rate_func=linear).set_value(0.0), FadeIn(forever, run_time=1.0),
               Indicate(fork.hum, color=cfg.SKY, scale_factor=1.15, run_time=1.2), run_time=7.0)
    stop(live_wave)
    play_in(scene, t, 1, FadeOut(fork), run_time=0.5)

    # --- 1. a perfectly sharp wavelength -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    peaks = W.peaks(-HALF + 1.0, HALF - 1.0)
    rulers = VGroup()
    for a in (peaks[0], peaks[len(peaks) // 2 - 1], peaks[-2]):
        b = a + W.wavelength
        r = bracket(G.p(a, 1.32), G.p(b, 1.32), cfg.P_COLOR, r"\lambda", label_side=UP, buff=0.12)
        guides = VGroup(G.vline(a, 1.0, 1.32, cfg.P_COLOR, 2, 0.6), G.vline(b, 1.0, 1.32, cfg.P_COLOR, 2, 0.6))
        rulers.add(VGroup(guides, r))
    scene.play(FadeOut(forever), run_time=0.3)
    for r in rulers:
        scene.play(FadeIn(r, shift=DOWN * 0.1), run_time=0.7)
        scene.wait(0.6)
    same = txt("the same at every peak", cfg.FONT["body"], cfg.P_COLOR).move_to([0, -2.2, 0])
    play_in(scene, t, 2, FadeIn(same, shift=UP * 0.1), run_time=0.6)

    # --- 2. where is this wave? -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(rulers), FadeOut(same), run_time=0.4)
    ask = txt("Where is this wave?", cfg.FONT["section"], cfg.WHITE).move_to([0, -1.85, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [0, -3.05, 0], 3)
    play_in(scene, t, 3, FadeOut(ask), run_time=0.3)

    # --- 3. that peak? this one? every peak ----------------------------------------------------------------------------------
    beat(scene, t, 3)

    def pointer(x: float) -> VGroup:
        tip = G.p(x, 1.12)
        tri = Triangle(fill_color=cfg.X_COLOR, fill_opacity=1, stroke_width=0).scale(0.2).rotate(PI).move_to(tip + UP * 0.25)
        return VGroup(tri, Line(tip + UP * 0.45, tip + UP * 0.95, stroke_color=cfg.X_COLOR, stroke_width=5))

    centre = int(np.argmin(np.abs(np.array(peaks))))
    order = [centre, centre + 1, centre + 2]
    marker = pointer(peaks[order[0]])
    words = ["that peak?", "why not this one?", "or this one?"]
    say_ = txt(words[0], cfg.FONT["body"], cfg.X_COLOR).move_to([0, -2.1, 0])
    scene.play(FadeIn(marker, shift=DOWN * 0.2), FadeIn(say_), run_time=0.6)
    for j, w in zip(order[1:], words[1:]):
        new_say = txt(w, cfg.FONT["body"], cfg.X_COLOR).move_to([0, -2.1, 0])
        scene.play(marker.animate.move_to(pointer(peaks[j])), FadeOut(say_), run_time=0.6)
        scene.play(FadeIn(new_say), run_time=0.3)
        say_ = new_say
        scene.wait(0.4)
    every = VGroup(*[pointer(x) for x in peaks])
    scene.play(FadeOut(say_), run_time=0.3)
    scene.play(ReplacementTransform(VGroup(marker), every), run_time=0.9)
    special = txt("no place is special", cfg.FONT["section"], cfg.X_COLOR).move_to([0, -2.1, 0])
    play_in(scene, t, 4, FadeIn(special, shift=UP * 0.1), run_time=0.6)

    # --- 4. sharp wavelength, no position ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(special), FadeOut(every), run_time=0.4)
    rows = VGroup(
        VGroup(txt("wavelength:", cfg.FONT["body"], cfg.P_COLOR), txt("sharp", cfg.FONT["body"], cfg.WHITE), check_mark(0.3)),
        VGroup(txt("position:", cfg.FONT["body"], cfg.X_COLOR), txt("nowhere", cfg.FONT["body"], cfg.WHITE), cross_mark(0.24)),
    )
    for row in rows:
        row.arrange(RIGHT, buff=0.3)
    rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, -2.35, 0])
    verdict = on_panel(rows, cfg.MUTED, 0.3, 0.97)
    scene.play(FadeIn(verdict.back), FadeIn(rows[0], shift=RIGHT * 0.1), run_time=0.7)
    play_in(scene, t, 5, FadeIn(rows[1], shift=RIGHT * 0.1), run_time=0.7)

    # --- 5. soon, an electron ----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    e = electron(G.p(0, 1.0) + UP * 1.35, 0.14)
    scene.play(FadeIn(e, scale=0.5), run_time=0.5)
    scene.play(e.animate.move_to(G.p(0, 0)).scale(1.6).set_opacity(0), run_time=1.0)
    finish(scene, t, fill=lambda left: [Indicate(verdict, color=cfg.WHITE, scale_factor=1.0)])
