"""Scene 19 — Stay curious. The closing card in the house style: "THANK YOU
FOR WATCHING", a large gold SUBSCRIBE, a cyan rule, then two channel chips
side by side — Data Alchemist and eduX — with "Next: Heat
Transfer" in coral and "Stay curious." beneath.
"""

from manim_scenes.lesson_flow import *


class Scene19Subscribe(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "19", None)
    thank_you = txt("THANK YOU FOR WATCHING", 40, cfg.CYAN)
    subscribe = Text("SUBSCRIBE", font_size=96, color=cfg.GOLD, weight=BOLD)
    subscribe.set_stroke("#351F05", width=3, opacity=0.75, background=True)
    rule = Line(LEFT * 3.4, RIGHT * 3.4, color=cfg.CYAN, stroke_width=6)
    channels = VGroup(chip(cfg.CHANNEL, cfg.GOLD, cfg.FONT["section"]), txt("×", cfg.FONT["section"], cfg.MUTED),
                      chip(cfg.PARTNER, cfg.CYAN, cfg.FONT["section"])).arrange(RIGHT, buff=0.4)
    fit_width(channels, 12.0)
    nxt = txt("Next: Heat Transfer", cfg.FONT["body"], cfg.HEAT)
    curious = txt("Stay curious.", 44, cfg.WHITE)
    card = VGroup(thank_you, subscribe, rule, channels, nxt, curious).arrange(DOWN, buff=0.34).move_to([0, 0.1, 0])
    scene.play(FadeIn(thank_you, shift=DOWN * 0.1), run_time=0.6)
    scene.play(FadeIn(subscribe, scale=1.08), Create(rule), run_time=0.9)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in channels], lag_ratio=0.25), run_time=1.0)
    scene.play(FadeIn(nxt), run_time=0.5)
    scene.play(FadeIn(curious), run_time=0.5)
    finish(scene, t, fill=lambda s_: [Indicate(subscribe, color=cfg.GOLD, scale_factor=1.04)])
