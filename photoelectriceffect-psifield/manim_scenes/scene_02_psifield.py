"""Scene 02 — This is PsiField. Grains of dust drift out of the dark and the logo and
title appear among them while the backdrop strands move. Then three glimpses turn
side by side: a spark between two brass balls, a wheel with a knife inside a glass
bulb, and a line of glowing points. They fade, and one grain of dust is left.
"""

from manim_scenes.machine_props import *


class Scene02PsiField(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    add_background(scene, drift=True)
    t, _ = start(scene, "02")
    clock = Clock(scene)
    rng = np.random.default_rng(cfg.SEED + 20)
    n = 150
    home = np.column_stack([rng.uniform(-8.4, 8.4, n), rng.uniform(-4.6, 4.6, n)])
    pace, size = rng.uniform(0.05, 0.22, n), 0.012 + 0.030 * rng.uniform(0, 1, n) ** 2.5

    def drift() -> VGroup:
        q = clock()
        x = (home[:, 0] + pace * q + 8.6) % 17.2 - 8.6
        y = home[:, 1] + 0.12 * np.sin(0.5 * q + 7 * pace * 10)
        p = np.column_stack([x, y])
        out = VGroup()
        for lo, hi in ((0, 0.018), (0.018, 0.03), (0.03, 1)):
            k = (size >= lo) & (size < hi)
            out.add(dots(p[k], cfg.DUST, float(size[k].mean()) * 2, 0.12), dots(p[k], cfg.DUST, float(size[k].mean()), 0.75))
        return out
    dust = ghost(scene, drift)

    # --- 0. the title ------------------------------------------------------------------------------------------------------
    logo = psifield_logo(2.4).move_to(UP * 2.35)
    title = title_card("The Electron\nThat Left Too Early", cfg.VIDEO_SUBTITLE).move_to(DOWN * 1.15)
    scene.play(dust.fade_to(1.0), FadeIn(logo, scale=0.92), run_time=1.1)
    cue(scene, t, 1.9)
    scene.play(FadeIn(title, shift=UP * 0.15), run_time=1.1)
    play_in(scene, t, 1, logo.animate(rate_func=linear).scale(1.03), title.animate(rate_func=linear).scale(1.02), run_time=6.0)

    # --- 1. three glimpses -------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(logo), FadeOut(title), run_time=0.7)
    gap = Stage(at=[-5.35, 0.0, 0], zoom=1.0, yaw=0.35, pitch=0.16, distance=20, sway=0.10)
    for sign in (-1, 1):
        gap.add_body(Ball(sign * UP * 0.72, 0.42, cfg.BRASS, layers=20))
        gap.add_body(Drum((0, sign * 1.62, 0), 0.10, 0.52, cfg.BRASS, axis=UP))
    fire = ghost(scene, lambda: VGroup(spark(gap.screen_point([0, 0.32, 0]), gap.screen_point([0, -0.32, 0]), int(clock() * 13), jitter=0.24, width=5.5, color=cfg.GOLD),
                                       halo(0.95, cfg.GOLD, 5, 0.10).move_to(gap.screen_point(ORIGIN))))
    shop = Workshop(clock, at=[0, -0.15, 0], zoom=0.62, bulb=True)
    shop.turn.value = 0.4
    points = Stage(at=[5.35, -0.2, 0], zoom=0.95, yaw=-0.45, pitch=0.12, distance=20, sway=0.12)
    tops = np.column_stack([np.linspace(-1.6, 1.6, 5), np.linspace(-1.15, 1.25, 5), np.zeros(5)])
    points.add_body(Curve(np.array([tops[0] - 0.22 * (tops[-1] - tops[0]), tops[-1] + 0.16 * (tops[-1] - tops[0])]), cfg.GOLD, width=4))
    for p, w in zip(tops, pm.HILLS.waves):
        points.add_body(GlowDots(np.array([p]), rgb_hex(w), 0.13))
        points.add_body(Segment(p, [p[0], -1.7, 0], rgb_hex(w), width=4, opacity=0.6))
    points.add_body(Grid((0, -1.7, 0), (1, 0, 0), (0, 0, 1), (-2.2, 2.2), (-1.1, 1.1), step=0.55, opacity=0.6))
    names = [tracked(text, 30, color, 1400).move_to([x, -3.0, 0]) for text, color, x in
             (("the spark", cfg.GOLD, -5.35), ("the workshop", cfg.TEAL, 0.0), ("the doubter's line", cfg.WHITE, 5.35))]
    cue(scene, t, beat_time(scene, 1) + 1.0)
    show(scene, gap, 0.7, fire.fade_to(1.0), FadeIn(names[0], shift=UP * 0.1))
    cue(scene, t, beat_time(scene, 1) + 3.4)
    show(scene, shop.stage, 0.8, FadeIn(names[1], shift=UP * 0.1))
    scene.play(shop.turn.to(shop.stage, 2.0), run_time=1.6)
    cue(scene, t, beat_time(scene, 1) + 6.6)
    show(scene, points, 0.8, FadeIn(names[2], shift=UP * 0.1))
    scene.play(shop.turn.to(shop.stage, 3.4), *points.turn(yaw=-0.1), run_time=2.2)
    cue(scene, t, beat_time(scene, 1) + 11.5)
    scene.play(*[s.fade(s, 0.0) for s in (gap, shop.stage, points)], fire.fade_to(0.0), *[FadeOut(m) for m in names], run_time=0.7)
    for s in (gap, shop.stage, points):
        for member in s.get_family():
            member.clear_updaters()
        scene.remove(s)
    scene.remove(fire)
    grain = Grain(scene, clock, at=[0, 0.1, 0], size=1.4, presence=0.0, power=0.8, rate=0.25)
    scene.play(grain.fade_to(1.0), run_time=0.6)
    finish(scene, t, fill=lambda s: [grain.tween(grain, "size", 2.3, rate_func=linear)])
