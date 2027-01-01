"""Scene 02 — This is PsiField. The corkscrew turns slowly behind the title card with the channel logo. Then four
glimpses of what is coming: the corkscrew at the wall, a view straight down its axis with the letter i, hydrogen's
wave as a turning cloud, and a dark Sun that lights up.
"""

from manim_scenes.wave_props import *


class Scene02PsiField(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    add_background(scene, drift=True)
    t, _ = start(scene, "02")
    clock = Clock(scene)

    # --- 0. title ------------------------------------------------------------------------------------------------
    space = Space(scene, at=(0, -2.35, 0), zoom=0.93, yaw=-0.35, pitch=0.18)
    Corkscrew(space, lambda x: pm.runner((x + 7.5) / 15, 0.35 * clock(), 9, 0.25), -7.5, 7.5, height=0.95, power=0.85)
    logo = psifield_logo(1.9).move_to(UP * 3.0)
    card = title_card(cfg.PROJECT_TITLE, cfg.VIDEO_SUBTITLE).move_to(UP * 0.75)
    scene.play(FadeIn(logo), *space.light(1.0), run_time=0.8)
    scene.play(FadeIn(card, shift=UP * 0.15), *space.turn(yaw=-0.2), run_time=1.1)
    fill_to(scene, t, 1, *space.turn(yaw=0.1, rate_func=linear))

    # --- 1. four glimpses ----------------------------------------------------------------------------------------
    beat(scene, t, 1)
    t1 = beat_time(scene, 1)
    a = psi_space(scene, zoom=1.15, yaw=-0.55, pitch=0.2)
    shot = WallShot(a, u=0.20)
    dissolve(scene, a, space, run_time=0.6, others=[FadeOut(logo), FadeOut(card), shot.run(0.30)])
    drift_background(scene, False)
    scene.play(shot.run(0.66), *a.turn(yaw=-0.35), run_time=1.7)

    b = psi_space(scene, at=(-0.7, 0.1, 0), zoom=1.06, yaw=-1.3, pitch=0.10, distance=23)
    Corkscrew(b, lambda x: pm.runner((x + 7.6) / 15.2, 0.5 * clock(), 7, 0.3), -7.6, 7.6, height=1.15)
    letter = eq("i", 150, cfg.SIDE).move_to([5.9, 2.5, 0])
    dissolve(scene, b, a, run_time=0.6)
    scene.play(FadeIn(letter, scale=1.15), *b.turn(yaw=-1.0, rate_func=linear), run_time=1.1)
    cue(scene, t, t1 + 5.9)

    c = psi_space(scene, zoom=1.0, yaw=0.3, pitch=0.5)
    orbital(c, "3d2", clock, size=3.4, presence=1.0, power=1.2)
    dissolve(scene, c, b, run_time=0.7, others=[FadeOut(letter, rate_func=early(0.5))])
    ask = txt("What is actually waving?", cfg.FONT["title"], cfg.WHITE).move_to(DOWN * 3.05)
    cue(scene, t, t1 + 9.6)
    scene.play(FadeIn(ask), *c.turn(yaw=0.6, rate_func=linear), run_time=0.8)
    scene.play(*c.turn(yaw=1.1, rate_func=linear), run_time=max(t1 + 13.4 - (scene.time - t), 0.3))

    d = deep(scene, zoom=0.95, yaw=0.2, pitch=0.1, stars=1.0)
    sun = SunBall(d, clock, heat=0.05, corona=0.3)
    dissolve(scene, d, c, run_time=0.7, others=[FadeOut(ask, rate_func=early(0.5))])
    scene.play(d.set(sun, "heat", 1.15, rate_func=rush_into), d.set(sun, "corona", 1.5, rate_func=rush_into), run_time=1.6)
    finish(scene, t, fill=lambda s: [d.zoom(1.15, rate_func=linear)])
