"""Scene 07 — What is waving? A smeared electron cloud is crossed out. A wave with three half-waves
hangs in a box above a detector strip, and one electron is found at one spot. Then
4,000 electrons, drawn from |ψ|², land one by one and pile up in three clumps. Max Born
appears; the curve |ψ|² fits the clumps. Three short lines settle what ψ is and is not.
"""

from manim_scenes.sch_props import *

N, COUNT = 3, 4000
X0, X1 = -6.3, 6.3
TOP, MID, STRIP = 2.45, -0.45, (-3.05, -1.35)


class Scene07WhatIsPsi(Scene):
    def construct(self) -> None:
        play_scene(self)


def sx(x):
    return X0 + (X1 - X0) * np.asarray(x) / pm.BOX.length


def landed(count: int) -> np.ndarray:
    """Screen points of the first ``count`` electrons."""
    x = pm.BOX.hits(N, COUNT)[:count]
    y = np.random.default_rng(cfg.SEED + 77).uniform(STRIP[0] + 0.12, STRIP[1] - 0.12, COUNT)[:count]
    return np.column_stack([sx(x), y, np.zeros(count)])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07")
    clock = Clock(scene)
    xs = np.linspace(0, 1, 400)
    psi = pm.BOX.wave(N, xs) / np.sqrt(2)

    # --- 0. a smeared electron? ---------------------------------------------------------------------------------
    sign = eq(r"\psi\,?", 150, cfg.ELECTRON).move_to([-3.9, 0.3, 0])
    scene.play(FadeIn(sign, scale=0.8), run_time=0.8)
    smear = picture(scene, lambda px: cloud_pixels(lambda x, y, z: pm.dot_cloud(x, y, z, 1.0) * (1 + 0.22 * np.sin(5 * x + 1.3 * clock()) * np.sin(4 * y - clock())),
                                                   np.eye(3), px, 1.15, gain=0.7, depth=26), 5.2, [3.5, 0.3, 0], px=240)
    cue(scene, t, 5.4)
    scene.play(smear.fade_to(1.0), run_time=1.2)
    cross = cross_mark(1.5).move_to([3.5, 0.3, 0])
    cue(scene, t, 9.6)
    scene.play(Create(cross), run_time=0.6)

    # --- 1. one whole electron ----------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.5)
    base = Line([X0, TOP, 0], [X1, TOP, 0], stroke_color=cfg.MUTED, stroke_width=2.5, stroke_opacity=0.6)
    upper = wave(sx(xs), TOP + 0.95 * psi, TOP)
    name = eq(r"\psi", cfg.FONT["title"], cfg.ELECTRON).move_to([-7.1, TOP, 0])
    plate = Rectangle(width=X1 - X0 + 0.3, height=STRIP[1] - STRIP[0], stroke_color=cfg.MUTED, stroke_width=3, fill_color=cfg.PANEL, fill_opacity=0.9).move_to([0, sum(STRIP) / 2, 0])
    scene.play(FadeIn(VGroup(base, upper)), FadeIn(name), FadeIn(plate), run_time=0.7)
    n = Knob(0.0)
    fallen = ghost(scene, lambda: glowing_dots(landed(int(n())), cfg.ELECTRON, 0.026 + 0.05 * float(np.clip(1 - n() / 60, 0, 1)), 0.9))
    fallen.alpha = 1.0
    cue(scene, t, beat_time(scene, 1) + 2.2)
    n.value = 1.0
    first = landed(1)[0]
    scene.play(Flash(first, color=cfg.WHITE, line_length=0.35, flash_radius=0.3), run_time=0.7)
    ring = Circle(radius=0.32, stroke_color=cfg.WHITE, stroke_width=4).move_to(first)
    whole = txt("one electron, one spot", cfg.FONT["body"], cfg.WHITE).move_to([0, MID + 0.15, 0])
    scene.play(FadeIn(ring), FadeIn(whole), run_time=0.5)

    # --- 2. thousands -------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(ring), FadeOut(whole), run_time=0.35)
    scene.play(n.to(fallen, 12, rate_func=linear), run_time=2.2)
    times = ghost(scene, live_number(lambda: int(n()), "electrons found", [0, MID + 0.15, 0], size=cfg.FONT["body"], color=cfg.ELECTRON))
    scene.play(times.fade_to(1.0), n.to(fallen, 60, rate_func=linear), run_time=1.0)
    play_in(scene, t, 3, n.to(fallen, COUNT, rate_func=rush_into), run_time=6.4)
    n.value = float(COUNT)

    # --- 3. Max Born --------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(times.fade_to(0.0), run_time=0.3)
    lift = Knob(0.0)
    chance = ghost(scene, lambda: VGroup(area(sx(xs), STRIP[0] + 0.05 + lift() * 1.55 * psi ** 2, STRIP[0] + 0.05, cfg.CHANCE, 0.25), curve(sx(xs), STRIP[0] + 0.05 + lift() * 1.55 * psi ** 2, cfg.CHANCE, 7)))
    face = portrait("born", "Max Born", "", 1.8, [-4.2, 0.35, 0])
    scene.play(FadeIn(face), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 1.9)
    scene.play(chance.fade_to(1.0, rate_func=early(0.3)), lift.to(chance, 1.0), run_time=1.6)
    law = boxed(stacked(eq(r"|\psi|^2", cfg.FONT["section"], cfg.CHANCE),
                         txt("probability density", cfg.FONT["small"], cfg.WHITE),
                         buff=0.18, aligned=ORIGIN), cfg.GOLD).move_to([4.15, 0.35, 0])
    scene.play(FadeIn(law), run_time=0.6)

    # --- 4. what psi is not -------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, clock.motor, run_time=0.5)
    rows = VGroup(*[VGroup(eq(sym, cfg.FONT["title"], tint), txt(text, cfg.FONT["section"], cfg.WHITE)) for sym, tint, text in
                    ((r"\psi", cfg.ELECTRON, "is not a path"), (r"\psi", cfg.ELECTRON, "is not the chance"), (r"|\psi|^2", cfg.CHANCE, "is probability density"))])
    for row, y in zip(rows, (2.0, 0.2, -1.7)):
        row[0].move_to([-3.6, y, 0])
        row[1].move_to([0, y, 0]).align_to([-2.0, 0, 0], LEFT)
    marks = [cross_mark(0.34).move_to([5.2, 2.0, 0]), cross_mark(0.34).move_to([5.2, 0.2, 0]), check_mark(0.42).move_to([5.2, -1.7, 0])]
    for k, at in enumerate((0.6, 3.0, 5.4)):
        cue(scene, t, beat_time(scene, 4) + at)
        scene.play(FadeIn(rows[k]), Create(marks[k]), run_time=0.7)
    frame = glow_frame(VGroup(rows[2], marks[2]), cfg.GOLD, buff=0.3)
    scene.play(FadeIn(frame), run_time=0.5)
    finish(scene, t, fill=lambda s: [Indicate(rows[2][0], color=cfg.CHANCE, scale_factor=1.12, rate_func=there_and_back)])
