"""Scene 09 — The stopwatch. Flashes of light meet a schematic potassium hydride surface,
and electrons leave with it: Lawrence and Beams, 1928, less than three billionths
of a second. A logarithmic ruler of time then shows how far that is from the
wave's half a year. The three promises come back, and all three are struck out.
"""

from manim_scenes.photo_props import *

C = pm.CLOCK


class Scene09TheStopwatch(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "The stopwatch")
    # --- 0. short flashes --------------------------------------------------------------------------------------------------
    step = 0.5
    grid = slab(7, 2, 7, step)
    beat_no = Knob(0.0)            # flashes so far; the fraction is the phase inside one flash
    phase = lambda: beat_no() % 1.0
    glow = lambda: float(np.exp(-((phase() - 0.30) / 0.05) ** 2))
    violet = rgb_hex(pm.VIOLET.nm)
    stage = Stage(at=[-3.6, -1.5, 0], zoom=1.35, yaw=0.5, pitch=0.38, distance=20, sway=0.05)
    stage.add_body(Atoms(grid, cfg.MUTED, 0.24, light=lambda: (violet, 0.95 * glow(), (0, 0, 0), 2.4)))
    src, hit = np.array([-1.4, 4.1, 0.3]), np.array([0, 0.25, 0])
    way = mu.unit(hit - src)
    offs = np.random.default_rng(cfg.SEED + 8).uniform(-0.55, 0.55, (9, 3)) * [1, 0.7, 1]
    far = np.linalg.norm(hit - src)
    stage.add_body(Packets(lambda: src + way * far * phase() / 0.30 + offs if 0.02 < phase() < 0.30 else np.zeros((0, 3)), way, violet, length=0.55))
    rng = np.random.default_rng(cfg.SEED + 14)
    lean = np.column_stack([rng.uniform(0.0, 0.9, 6), np.ones(6), rng.uniform(-0.5, 0.5, 6)])
    base = np.column_stack([rng.uniform(-1, 1, 6), np.full(6, 0.3), rng.uniform(-1, 1, 6)])
    stage.add_body(GlowDots(lambda: base + lean * 6.4 * (phase() - 0.30) if 0.30 <= phase() < 0.85 else np.zeros((0, 3)), radius=0.11))
    cue(scene, t, 1.2)
    show(scene, stage, 0.7)
    who = VGroup(txt("Lawrence and Beams", cfg.FONT["body"], cfg.WHITE), txt("1928", cfg.FONT["label"], cfg.MUTED)).arrange(DOWN, buff=0.18).move_to([4.2, 2.3, 0])
    scene.play(FadeIn(who), beat_no.to(stage, 1.0, rate_func=linear), run_time=2.6)
    left = time_left(scene, t, 1) - 0.1
    scene.play(beat_no.to(stage, 3.0, rate_func=linear), run_time=left)

    # --- 1. three billionths -----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    less = VGroup(txt("less than", cfg.FONT["small"], cfg.MUTED), boxed(eq(rf"{fx(C.beams * 1e9)}\times 10^{{-9}}\ \text{{s}}", cfg.FONT["title"], cfg.WHITE), cfg.GOLD)).arrange(DOWN, buff=0.3).move_to([4.2, 0.0, 0])
    scene.play(FadeIn(less, shift=UP * 0.1, rate_func=early(0.3)), beat_no.to(stage, 4.0, rate_func=linear), run_time=2.4)
    slow = note("potassium hydride · slow motion", [4.2, -2.2, 0])
    play_in(scene, t, 2, beat_no.to(stage, 5.0, rate_func=linear), FadeIn(slow, rate_func=early(0.2)), run_time=2.4)

    # --- 2. the ruler of time --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    ruler = TimeRuler([0, 0.2, 0])
    scene.play(Create(ruler.rail), run_time=0.7)
    scene.play(LaggedStart(*[FadeIn(k, shift=UP * 0.1) for k in ruler.ticks], lag_ratio=0.06), FadeIn(ruler.names), run_time=1.6)
    wave = ruler.flag(C.wave, "wave: half a year", cfg.WAVE, 1.0, side=-1.35)
    cue(scene, t, beat_time(scene, 2) + 6.6)
    scene.play(FadeIn(wave, shift=DOWN * 0.3), run_time=0.7)
    real = ruler.flag(C.beams, "stopwatch: less than this", cfg.GOLD, 1.0)
    cue(scene, t, beat_time(scene, 2) + 9.0)
    scene.play(FadeIn(real, shift=DOWN * 0.3), run_time=0.7)
    span = VMobject(stroke_color=cfg.WAVE, stroke_width=6).set_points_smoothly([ruler.group.get_center() * 0 + np.array(p) for p in
            ([ruler.x(C.wave), -0.75, 0], [(ruler.x(C.wave) + ruler.x(C.beams)) / 2, -1.55, 0], [ruler.x(C.beams), -0.75, 0])])
    gap = txt("over a million billion times shorter", cfg.FONT["body"], cfg.WHITE).move_to([(ruler.x(C.wave) + ruler.x(C.beams)) / 2, -2.2, 0])
    play_in(scene, t, 3, Create(span), FadeIn(gap), run_time=1.4)

    # --- 3. nobody has ever seen the wait -----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    cross = cross_mark(0.42).move_to(wave.body)
    cue(scene, t, beat_time(scene, 3) + 2.6)
    scene.play(Create(cross), run_time=0.7)

    # --- 4. all three broken --------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    cards = VGroup(*[promise(k + 1, text, width=7.4).move_to([0, 2.0 - 1.45 * k, 0]) for k, text in enumerate(PROMISES)])
    scene.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in cards], lag_ratio=0.25), run_time=1.0)
    for c in cards:
        scene.play(Create(strike(c.label)), c.back.animate.set_stroke(cfg.RED), run_time=0.45)
    end = txt("light is doing something else", cfg.FONT["body"], cfg.WHITE).move_to([0, -2.75, 0])
    play_in(scene, t, 5, FadeIn(end), run_time=0.8)
    finish(scene, t, fill=lambda s: [end.animate(rate_func=there_and_back).set_color(cfg.GOLD)])
