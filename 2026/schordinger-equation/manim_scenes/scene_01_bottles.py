"""Scene 01 — Same material, different colour. Five glass vials stand on a dark table
in front of an ultraviolet lamp. The lamp comes on and the vials light up one after
another: 470, 520, 575, 600 and 630 nm. Two labels point out that the material
stays the same and the size changes. Red and blue stay bright while the viewer
guesses which holds the smallest crystals. The equation appears as one line above
the glowing row, then the title card.
"""

from manim_scenes.sch_props import *


class Scene01Bottles(Scene):
    def construct(self) -> None:
        play_scene(self)


def equation(size: int | None = None) -> MathTex:
    """The lesson's one line, in its colours: bending green, landscape orange, total gold, ψ ice blue."""
    line = eq([r"-\frac{\hbar^2}{2m}", r"\frac{d^2", r"\psi", r"}{dx^2}", r"+", r"V", r"\psi", r"=", r"E", r"\psi"], size or cfg.FONT["section"])
    return paint(line, {0: cfg.BEND, 1: cfg.BEND, 2: cfg.ELECTRON, 3: cfg.BEND, 5: cfg.LAND, 6: cfg.ELECTRON, 8: cfg.TOTAL, 9: cfg.ELECTRON})


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    row = Bottles(at=(0, -1.9, 0), zoom=1.22, yaw=-0.52, pitch=0.30)
    s = row.stage

    # --- 0. five bottles, one lamp ------------------------------------------------------------------------------
    show(scene, s, 1.2, *s.turn(yaw=-0.30, pitch=0.23))
    scene.play(*s.turn(yaw=-0.12, rate_func=linear), run_time=3.6)
    scene.play(row.lamp.to(s, 1.0, rate_func=rush_from), run_time=0.8)

    # --- 1. five colours ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    for k in range(5):
        cue(scene, t, beat_time(scene, 1) + 0.86 * k)
        scene.play(row.light_up(k, rate_func=rush_from), run_time=0.7)
    play_in(scene, t, 2, *s.turn(yaw=0.06), run_time=1.4)

    # --- 2. only the size differs -------------------------------------------------------------------------------
    beat(scene, t, 2)
    same = txt("same material", cfg.FONT["section"], cfg.WHITE).move_to([-3.5, 3.25, 0])
    size = txt("different size", cfg.FONT["section"], cfg.WALL).move_to([3.5, 3.25, 0])
    scene.play(FadeIn(same), run_time=0.6)
    cue(scene, t, beat_time(scene, 2) + 3.0)
    scene.play(FadeIn(size), run_time=0.6)
    play_in(scene, t, 3, *s.turn(yaw=0.24), run_time=time_left(scene, t, 3))

    # --- 3. a guess ---------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(same), FadeOut(size), run_time=0.4)
    ask = txt("Which holds the smallest crystals?", cfg.FONT["section"], cfg.GOLD).move_to([0, 3.35, 0])
    scene.play(FadeIn(ask), *[row.light_up(k, 0.22) for k in (1, 2, 3)], run_time=0.9)
    cue(scene, t, beat_time(scene, 3) + 4.2)
    scene.play(row.light_up(4, 0.45), rate_func=there_and_back, run_time=0.8)
    scene.play(row.light_up(0, 0.45), rate_func=there_and_back, run_time=0.8)
    cue(scene, t, beat_time(scene, 4) - 3.4)
    countdown(scene, [6.3, 3.3, 0], 3)

    # --- 4. one line --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(ask), *[row.light_up(k, 1.0) for k in range(5)], run_time=0.6)
    line = equation(cfg.FONT["title"]).move_to([0, 2.95, 0])
    cue(scene, t, beat_time(scene, 4) + 2.0)
    scene.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.15) for p in line], lag_ratio=0.12), run_time=1.6)
    frame = glow_frame(line, cfg.GOLD, buff=0.25)
    cue(scene, t, beat_time(scene, 4) + 4.6)
    scene.play(FadeIn(frame), run_time=0.7)
    play_in(scene, t, 5, *s.turn(yaw=-0.05, rate_func=linear), run_time=3.8)

    # --- 5. title -----------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(line), FadeOut(frame), s.glide([0, -3.3, 0]), run_time=0.7)
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to([0, 2.05, 0])
    scene.play(FadeIn(card, scale=0.96), run_time=1.0)
    finish(scene, t, s, drift=0.12)
