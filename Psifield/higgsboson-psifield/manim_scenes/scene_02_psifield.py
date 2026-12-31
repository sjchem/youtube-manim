"""Scene 02 — This is PsiField. The nickname "God particle" appears and is
struck through in red. Three glimpses turn slowly side by side: a landscape
with a ball in its valley, a ring of racing protons, and a person of light.
They melt away, and the PsiField logo fades in above the film's title while
the backdrop strands drift.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene02PsiField(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    add_background(scene, drift=True)
    t, _ = start(scene, "02")
    clock = Knob(0.0)

    # --- 0. The nickname ----------------------------------------------------------------------------------------
    name = txt("“the God particle”", 92, cfg.WHITE).move_to(UP * 0.4)
    glow = decorative(name.copy().set_fill(opacity=0).set_stroke(cfg.GOLD, width=12, opacity=0.13))
    scene.play(FadeIn(glow), FadeIn(name, shift=UP * 0.12), run_time=1.0)
    scene.play(name.animate.scale(1.04), glow.animate.scale(1.04), run_time=1.6, rate_func=linear)
    line = Line(name.get_left() + LEFT * 0.35, name.get_right() + RIGHT * 0.35, stroke_color=cfg.RED, stroke_width=11)
    scene.play(Create(line), run_time=0.6)
    why = chip("not the physicists' choice", cfg.RED).move_to(DOWN * 1.5)
    scene.play(FadeIn(why, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 1, VGroup(name, glow, line).animate(rate_func=linear).scale(1.03), run_time=3.2)

    # --- 1. Three glimpses ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(name), FadeOut(glow), FadeOut(line), FadeOut(why), run_time=0.5)
    hill = Stage((-5.35, -0.45, 0.0), zoom=0.55, yaw=-0.3, pitch=0.4, sway=0.05)
    hat = Hat(hill, lambda r: cooling_height(r, 0.0), out=1.0, tall=2.2)
    ring = Stage((0.0, 0.25, 0.0), zoom=0.66, yaw=0.2, pitch=0.6, sway=0.05)
    drive(ring, clock, 1.0)
    prop = lhc_ring(ring, clock, radius=3.2, beam_speed=1.5, ground=False)
    for tag in prop.tags.values():
        tag.presence = 0.0
    you = Stage((5.35, -1.35, 0.0), zoom=0.82, yaw=-0.3, pitch=0.1, sway=0.08)
    Person(you, clock, dots=1100)
    names = [tracked(text, 30, color, 1400).move_to([x, -2.75, 0])
             for text, color, x in (("the switch", cfg.HIGGS, -5.35), ("the hunt", cfg.TEAL, 0.0), ("you", cfg.PERSON, 5.35))]
    show(scene, hill, 0.9, FadeIn(names[0], shift=UP * 0.1))
    scene.play(hat.around.to(hill, 3.2), *hill.turn(yaw=0.0), run_time=2.4, rate_func=smooth)
    show(scene, ring, 0.9, FadeIn(names[1], shift=UP * 0.1), hat.around.to(hill, 3.9))
    scene.play(*ring.turn(yaw=0.6), hat.around.to(hill, 5.4), run_time=2.8, rate_func=smooth)
    show(scene, you, 0.9, FadeIn(names[2], shift=UP * 0.1), *ring.turn(yaw=0.8))
    play_in(scene, t, 2, *ring.turn(yaw=1.7), hat.around.to(hill, 8.2), *you.turn(yaw=0.35), run_time=8.0, rate_func=smooth)

    # --- 2. This is PsiField ----------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(*[s.fade(s, 0.0) for s in (hill, ring, you)], *[FadeOut(n) for n in names], run_time=0.7)
    for s in (hill, ring, you):
        retire_stage(scene, s)
    logo = psifield_logo(2.4).move_to(UP * 2.3)
    title = title_card("What Is the Higgs Boson,\nReally?", cfg.VIDEO_SUBTITLE).move_to(DOWN * 1.2)
    scene.play(FadeIn(logo, scale=0.92), run_time=1.0)
    scene.play(FadeIn(title, shift=UP * 0.15), run_time=1.0)
    finish(scene, t, fill=lambda s: [logo.animate(rate_func=linear).scale(1.03),
                                     title.animate(rate_func=linear).scale(1.02)])
