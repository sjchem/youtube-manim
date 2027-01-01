"""Scene 08 — Trapped. An electron between two perfect walls, then its wave, pinned to
zero at both, moving like a plucked guitar string. The equation becomes a machine: a pen
starts at the left wall and follows the bending for a chosen energy. Too little misses
the right wall, too much overshoots, 0.38 eV lands. The energy climbs on: nothing fits
until two half-waves (×4), then three (×9). The steps that fit stay on the energy gauge.
"""

from manim_scenes.sch_props import *

X0, X1, MIDY, AMP = -6.3, 3.0, 0.1, 1.75
E1 = pm.BOX.energy(1)
GX, G0, G1 = 5.3, -2.9, 2.9           # the energy gauge
TOP_E = 10.2                          # in units of E1


class Scene08Trapped(Scene):
    def construct(self) -> None:
        play_scene(self)


def sx(x):
    return X0 + (X1 - X0) * np.asarray(x) / pm.BOX.length


def gauge_y(ratio: float) -> float:
    return G0 + (G1 - G0) * ratio / TOP_E


def trial(ratio: float, upto: float = 1.0) -> VGroup:
    """The wave the equation draws from the left wall for energy ``ratio`` × E₁, followed as far as ``upto``."""
    x, y = pm.shoot(ratio * E1)
    keep = max(int(upto * len(x)), 2)
    miss = abs(y[-1]) > 0.012
    tint = cfg.RED if miss and upto >= 1 else (cfg.ELECTRON if upto < 1 else cfg.GREEN)
    out = VGroup(curve(sx(x[:keep]), MIDY + AMP * y[:keep], cfg.ELECTRON, 7))
    out.add(glowing_dots(np.array([[sx(x[keep - 1]), MIDY + AMP * y[keep - 1], 0]]), tint, 0.16))
    if miss and upto >= 1:
        out.add(Line([X1, MIDY, 0], [X1, MIDY + AMP * y[-1], 0], stroke_color=cfg.RED, stroke_width=8))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08")
    clock = Clock(scene)
    walls = VGroup(wall(X0, -2.9, 2.9, -1), wall(X1, -2.9, 2.9, 1))
    zero = dashed_path([X0, MIDY, 0], [X1, MIDY, 0], cfg.MUTED, 3, 0.6)

    # --- 0. two walls -------------------------------------------------------------------------------------------
    walls.shift(RIGHT * 1.65)
    scene.play(FadeIn(walls), run_time=0.8)
    a, b = X0 + 1.65 + 0.25, X1 + 1.65 - 0.25

    def bounce() -> VGroup:
        u = (clock() * 0.42) % 2.0
        u = u if u < 1 else 2 - u
        return glowing_dots(np.array([[a + (b - a) * u, MIDY, 0]]), cfg.ELECTRON, 0.2)
    ball = ghost(scene, bounce)
    scene.play(ball.fade_to(1.0), run_time=0.5)
    title = txt("a particle in a box", cfg.FONT["section"], cfg.WALL).move_to([0, 3.45, 0])
    cue(scene, t, 8.0)
    scene.play(FadeIn(title), run_time=0.6)

    # --- 1. zero at both walls ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(ball.fade_to(0.0), FadeOut(title), run_time=0.4)
    xs = np.linspace(0, 1, 260)
    string = ghost(scene, lambda: wave(sx(xs) + 1.65, MIDY + 1.5 * np.sin(np.pi * xs) * np.cos(3.4 * clock()), MIDY, cfg.ELECTRON, 7, 0.16))
    pins = VGroup(*[VGroup(glow_dot([x, MIDY, 0], cfg.GOLD, 0.13), eq(r"\psi = 0", cfg.FONT["body"], cfg.WHITE).move_to([x + d, MIDY - 0.8, 0])) for x, d in ((X0 + 1.65, 1.2), (X1 + 1.65, -1.2))])
    cue(scene, t, beat_time(scene, 1) + 2.6)
    scene.play(FadeIn(pins), run_time=0.7)
    cue(scene, t, beat_time(scene, 1) + 5.2)
    scene.play(string.fade_to(1.0), run_time=0.8)

    # --- 2. the machine -----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(string.fade_to(0.0), FadeOut(pins), run_time=0.4)
    scene.play(walls.animate.shift(LEFT * 1.65), FadeIn(zero, rate_func=late(0.4)), run_time=0.6)
    ratio, pen = Knob(0.6), Knob(0.0)
    rail = VGroup(Line([GX, G0, 0], [GX, G1, 0], stroke_color=cfg.MUTED, stroke_width=10, stroke_opacity=0.45),
                  txt("energy", cfg.FONT["body"], cfg.TOTAL).move_to([GX, 3.45, 0]))
    bead_ = ghost(scene, lambda: VGroup(Line([GX, G0, 0], [GX, gauge_y(ratio()), 0], stroke_color=cfg.TOTAL, stroke_width=10), glow_dot([GX, gauge_y(ratio()), 0], cfg.TOTAL, 0.18)))
    scene.play(FadeIn(rail), bead_.fade_to(1.0), run_time=0.5)
    draw = ghost(scene, lambda: trial(ratio(), pen()))
    draw.alpha = 1.0
    cue(scene, t, beat_time(scene, 2) + 4.6)
    play_in(scene, t, 3, pen.to(draw, 1.0, rate_func=linear), run_time=3.6)
    pen.value = 1.0

    # --- 3. miss, overshoot, land -------------------------------------------------------------------------------
    beat(scene, t, 3)
    little = txt("too little", cfg.FONT["body"], cfg.RED).move_to([-1.65, 3.45, 0])
    much = txt("too much", cfg.FONT["body"], cfg.RED).move_to([-1.65, 3.45, 0])
    fits = result_label("it fits", cfg.GOLD, cfg.FONT["section"]).move_to([-1.65, 3.45, 0])
    scene.play(FadeIn(little), run_time=0.5)
    cue(scene, t, beat_time(scene, 3) + 3.0)
    scene.play(FadeOut(little), run_time=0.3)
    scene.play(ratio.to(draw, 1.5), run_time=1.5)
    scene.play(FadeIn(much), run_time=0.4)
    cue(scene, t, beat_time(scene, 3) + 6.4)
    scene.play(FadeOut(much), run_time=0.3)
    scene.play(ratio.to(draw, 1.0), run_time=1.6)
    steps = [VGroup(Line([GX - 0.5, gauge_y(n * n), 0], [GX + 0.5, gauge_y(n * n), 0], stroke_color=cfg.TOTAL, stroke_width=8),
                    eq(rf"E_{n}", cfg.FONT["body"], cfg.TOTAL).move_to([GX + 1.1, gauge_y(n * n), 0])) for n in (1, 2, 3)]
    scene.play(FadeIn(fits), FadeIn(steps[0]), Flash([X1, MIDY, 0], color=cfg.GOLD, line_length=0.4), run_time=0.8)

    # --- 4. two loops, three loops ------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(fits), run_time=0.3)
    scene.play(ratio.to(draw, 4.0, rate_func=smooth), run_time=3.6)
    two = result_label("two half-waves", cfg.GOLD, cfg.FONT["section"]).move_to([-1.65, 3.45, 0])
    scene.play(FadeIn(two), FadeIn(steps[1]), Flash([X1, MIDY, 0], color=cfg.GOLD, line_length=0.4), run_time=0.7)
    scene.play(FadeOut(two), run_time=0.3)
    scene.play(ratio.to(draw, 9.0, rate_func=smooth), run_time=2.9)
    three = result_label("three half-waves", cfg.GOLD, cfg.FONT["section"]).move_to([-1.65, 3.45, 0])
    play_in(scene, t, 5, FadeIn(three), FadeIn(steps[2]), Flash([X1, MIDY, 0], color=cfg.GOLD, line_length=0.4), run_time=0.7)

    # --- 5. quantum ---------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(three), run_time=0.3)
    only = txt("only certain steps", cfg.FONT["section"], cfg.TOTAL).move_to([-1.65, 3.45, 0])
    cue(scene, t, beat_time(scene, 5) + 3.0)
    scene.play(FadeIn(only), run_time=0.6)
    scene.play(ratio.to(draw, 4.0, rate_func=smooth), run_time=1.3)
    scene.play(ratio.to(draw, 1.0, rate_func=smooth), run_time=1.2)
    word = result_label("quantum", cfg.GOLD, cfg.FONT["hero"]).move_to([-1.65, -2.2, 0])
    scene.play(FadeIn(word, scale=0.85), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(VGroup(*[st[0] for st in steps]), color=cfg.WHITE, scale_factor=1.1)])
