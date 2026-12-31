"""Sequence 38 — stay curious. Stars over a calm violet sea; a single Higgs
bead glows above the sheet beside "thanks for watching" and, larger,
"stay curious".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene38Subscribe(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "38")
    stars = Starfield(presence=0.8, drift=0.03, seed=cfg.SEED + 38)
    scene.add(stars)
    stage, sea = sea_stage(DOWN * 2.2, zoom=0.95, yaw=-0.3, pitch=0.32, swell=0.05)
    thanks = txt("thanks for watching", cfg.FONT["body"], cfg.WHITE).move_to(UP * 2.3)
    curious = result_label("stay curious", cfg.HIGGS, cfg.FONT["hero"]).move_to(UP * 1.1)
    h = token("H", 0.38, glow=1.0).move_to(UP * 2.3 + LEFT * 3.2)
    thanks.next_to(h, RIGHT, buff=0.4)
    VGroup(h, thanks).move_to(UP * 2.3)
    show(scene, stage, 1.2, FadeIn(thanks, shift=UP * 0.1), FadeIn(h, scale=0.6))
    scene.play(FadeIn(curious, scale=1.05), run_time=1.2)
    sea.launch(-8.0, speed=2.0, amp=0.3)
    finish(scene, t, stage, drift=0.3)
