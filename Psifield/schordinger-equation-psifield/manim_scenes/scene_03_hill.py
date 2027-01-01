"""Scene 03 — A hill too high. The push between two protons as a tall hill of red wire with one proton on top; the
other rolls up its foot and back down. Two marks compare the climb with Mount Everest: 8,849 m and about 21 m. A
crowd of protons of every speed tries from all sides, and every one turns back. Arthur Eddington's portrait and
his reply; then the year 1926, and a faint corkscrew approaching the same hill.
"""

from manim_scenes.wave_props import *


class Scene03Hill(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03")
    clock = Clock(scene)
    S = pm.SUN

    # --- 0. a push is a hill -------------------------------------------------------------------------------------
    space = psi_space(scene, at=(0, -0.55, 0), zoom=1.0, yaw=0.15, pitch=1.25)
    hill = Hills(space, presence=0.0)
    top = [0, hill.base + hill.top + 0.28, 0]
    flat = Knob(0.0)
    began = clock()
    r = lambda: meeting(clock() - began + 0.4, 5.2, 3.0, 6.9)                       # noqa: E731
    space.add(Orb(lambda: np.array([[0, hill.base + 0.3 + (top[1] - hill.base - 0.3) * flat(), 0]]), cfg.PROTON, 0.3))
    ball = space.add(Orb(lambda: hill.on(r(), above=0.28)[None], cfg.PROTON, 0.28))
    trail_r = np.linspace(3.0, 6.9, 60)
    scene.play(*space.light(1.0), *[space.fade(i, 0.35) for i in hill.items], run_time=1.0)
    cue(scene, t, 7.0)
    scene.play(*[space.fade(i, 1.0) for i in hill.items], flat.to(space.stage, 1.0), *space.turn(pitch=0.34, yaw=0.3), run_time=2.6)
    fill_to(scene, t, 1, *space.turn(yaw=0.48, rate_func=linear))

    # --- 1. Everest ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    high = txt(f"{rd.thousands(S.everest)} m", cfg.FONT["section"], cfg.WHITE).move_to([3.1, 3.25, 0])
    everest = note("if the hill were Mount Everest").next_to(high, DOWN, buff=0.18, aligned_edge=LEFT)
    line = DashedLine([0.55, 3.25, 0], [1.75, 3.25, 0], color=cfg.MUTED, stroke_width=3)
    scene.play(FadeIn(high), FadeIn(everest), Create(line), *space.turn(yaw=0.56, rate_func=linear), run_time=1.0)
    path = space.add(Strand(np.array([hill.on(q, above=0.02) for q in trail_r]), cfg.PROTON, 0.8), presence=0.0)
    cue(scene, t, beat_time(scene, 1) + 5.4)
    low = txt(f"about {fx(S.climb)} m", cfg.FONT["section"], cfg.PROTON).move_to([-5.4, 1.0, 0])
    why = note("a typical proton", [-5.4, 0.28, 0])
    scale = note("hill not drawn to scale", [5.6, -3.45, 0])
    scene.play(FadeIn(low), FadeIn(why), FadeIn(scale), space.fade(path, 1.0), run_time=0.9)
    fill_to(scene, t, 2, *space.turn(yaw=0.74, rate_func=linear))

    # --- 2. every proton in the Sun ------------------------------------------------------------------------------
    beat(scene, t, 2)
    rng = rng_of(72)
    count = 46
    angle, phase = rng.uniform(0, 2 * np.pi, count), rng.uniform(0, 1, count)
    nearest = np.clip(1 / rng.gamma(1.5, 0.28, count), 1.05, 6.0)
    pace = 2.6 + 1.3 * rng.random(count)

    def crowd() -> np.ndarray:
        d = np.array([meeting(clock() + p * q, q, n, 7.0) for p, q, n in zip(phase, pace, nearest)])
        return np.column_stack([d * np.cos(angle), hill.height(d) + 0.18, d * np.sin(angle)])
    many = space.add(Orb(crowd, cfg.PROTON, 0.17), presence=0.0)
    scene.play(*[FadeOut(m) for m in (high, everest, line, low, why, scale)], space.fade(path, 0.0), space.fade(ball, 0.0), space.fade(many, 1.0), run_time=0.9)
    row = VGroup(eq(r"\Psi", cfg.FONT["body"], cfg.GOLD), txt("Fast enough: 1 in", cfg.FONT["small"]), eq(rf"10^{{{-S.log_over:.0f}}}", cfg.FONT["small"]),
                 txt("·  Protons in the Sun:", cfg.FONT["small"]), eq(rf"10^{{{S.log_protons:.0f}}}", cfg.FONT["small"])).arrange(RIGHT, buff=0.2)
    back = RoundedRectangle(width=row.width + 0.7, height=row.height + 0.4, corner_radius=0.22, stroke_color=cfg.GOLD, stroke_width=2, fill_color=cfg.PANEL, fill_opacity=0.92)
    odds = VGroup(back, row.move_to(back)).move_to(DOWN * 3.05)
    cue(scene, t, beat_time(scene, 2) + 2.6)
    scene.play(FadeIn(odds, shift=UP * 0.15), *space.turn(yaw=0.9, pitch=0.5), run_time=1.6)
    fill_to(scene, t, 3, *space.turn(yaw=1.3, pitch=0.62), space.zoom(1.1))

    # --- 3. a hotter place ---------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(odds), space.fade(many, 0.0), *[space.fade(i, 0.30) for i in hill.items], space.glide([0, -5.2, 0]), run_time=1.0)
    card = portrait("eddington", "Arthur Eddington", pm.HISTORY.eddington, 4.3).move_to([-4.7, 0.3, 0])
    scene.play(FadeIn(card), *space.turn(yaw=1.45, rate_func=linear), run_time=1.0)
    quote = VGroup(txt("“…go and find", cfg.FONT["hero"]), txt("a hotter place.”", cfg.FONT["hero"])).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([2.9, 0.85, 0])
    cite = note("to those who said stars aren't hot enough").next_to(quote, DOWN, buff=0.45, aligned_edge=LEFT)
    cue(scene, t, beat_time(scene, 3) + 10.6)
    scene.play(FadeIn(quote, shift=UP * 0.1), FadeIn(cite), *space.turn(yaw=1.6, rate_func=linear), run_time=1.1)
    fill_to(scene, t, 4, *space.turn(yaw=1.8, rate_func=linear))

    # --- 4. 1926 -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(quote), FadeOut(cite), FadeOut(card), run_time=0.7)
    year = result_label(str(pm.HISTORY.eddington), cfg.GOLD, 120).move_to([4.4, 2.5, 0])
    reach = Knob(0.0)
    env = lambda x: np.exp(-((x + 9.5 - 6.2 * reach()) / 1.5) ** 2)                   # noqa: E731
    wave = Corkscrew(space, lambda x: env(x) * np.exp(1j * (5.2 * x - 5.5 * clock())), -9, -0.5, height=0.75, centre=(0, hill.base + 0.95, 0)).hidden()
    wave.axis.power = 0.0
    scene.play(*[space.fade(i, 0.85) for i in hill.items], *space.turn(yaw=0.25, pitch=0.3), space.glide([0, -0.55, 0]), run_time=1.6)
    cue(scene, t, beat_time(scene, 4) + 2.6)
    scene.play(FadeIn(year, scale=1.1), run_time=0.8)
    scene.play(*wave.fade(1.0), reach.to(space.stage, 0.25, rate_func=linear), run_time=1.0)
    finish(scene, t, fill=lambda s: [reach.to(space.stage, 1.0, rate_func=linear), *space.turn(yaw=0.0)])
