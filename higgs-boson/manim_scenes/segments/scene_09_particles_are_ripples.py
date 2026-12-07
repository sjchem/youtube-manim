"""Sequence 09 — particles are excitations of fields. Three compact field sheets distinguish electron, electromagnetic and quark fields. A particle packet replaces the tiny-marble picture. Identical electron packets show a shared underlying field. The vacuum is the lowest-energy state; zero average value does not erase the field or its quantum fluctuations. The violet Higgs background rises above zero.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene09ParticlesAreRipples(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "09")

    # --- 0. The universe is filled with fields -------------------------------------------------------------------------
    fields = [("electron field", cfg.LEPTON, UP * 2.2), ("photon field", cfg.LIGHT, UP * 0.3),
              ("quark fields", cfg.QUARK, DOWN * 1.6)]
    stages, seas, names = [], [], VGroup()
    for k, (name, color, at) in enumerate(fields):
        stage, sea = sea_stage(at + RIGHT * 1.6, zoom=0.62, yaw=-0.3, pitch=0.5, level=0.0, color=color, nx=40, nz=9, span_z=1.9,
                               zero_plane=False, swell=0.05)
        stages.append(stage)
        seas.append(sea)
        names.add(txt(name, cfg.FONT["label"], color).move_to(at + LEFT * 5.2 + UP * 0.1))
    for stage, name in zip(stages, names):
        show(scene, stage, 0.8, FadeIn(name, shift=RIGHT * 0.15))
    film = chip("see our quantum field theory film", cfg.MUTED, cfg.FONT["small"]).move_to(DOWN * 3.1)
    cue(scene, t, beat_time(scene, 0) + 5.0)
    scene.play(FadeIn(film, shift=UP * 0.1), run_time=0.7)
    for k, sea in enumerate(seas):
        sea.launch(-5.5, speed=2.6, delay=0.4 * k, amp=0.3)
    play_in(scene, t, 1, *stages[1].turn(yaw=-0.2), run_time=3.0)

    # --- 1. Particles are ripples, not marbles -------------------------------------------------------------------------
    beat(scene, t, 1)
    for stage in stages[1:]:
        hide(scene, stage, 0.5)
    hide(scene, stages[0], 0.5, FadeOut(names), FadeOut(film))
    stage, sea = sea_stage(DOWN * 1.1, zoom=1.2, yaw=-0.35, pitch=0.4, level=0.0, color=cfg.LEPTON)
    marble = bead(LEFT * 5.0 + UP * 2.4, cfg.STEEL, 0.38, glow=0.3)
    marble_tag = txt("a tiny marble?", cfg.FONT["label"], cfg.MUTED).next_to(marble, RIGHT, buff=0.35)
    show(scene, stage, 1.2, FadeIn(marble), FadeIn(marble_tag))
    cross = strike(VGroup(marble, marble_tag), cfg.RED)
    scene.play(Create(cross), run_time=0.5)
    sea.launch(-8.0, speed=2.2, amp=0.6, width=0.65)
    ripple_tag = caption("a ripple: a packet of energy", cfg.LEPTON, y=3.0)
    cue(scene, t, beat_time(scene, 1) + 4.8)
    scene.play(FadeOut(VGroup(marble, marble_tag, cross)), run_time=0.5)
    scene.play(FadeIn(ripple_tag, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 2, *stage.turn(yaw=-0.15), run_time=3.0)

    # --- 2. Every electron is identical ----------------------------------------------------------------------------------
    beat(scene, t, 2)
    sea.launch(-8.0, speed=2.2, amp=0.6, width=0.65)
    sea.launch(-8.0, speed=2.2, amp=0.6, width=0.65, delay=2.4)
    one = caption("an electron: a ripple in the electron field", cfg.LEPTON, y=3.0)
    fit_width(one, 13.6)
    scene.play(fade_through(ripple_tag, one), run_time=0.9)
    scene.remove(ripple_tag)
    cue(scene, t, beat_time(scene, 2) + 7.2)
    same = caption("every electron identical: the same field", cfg.WHITE, y=3.0)
    fit_width(same, 13.6)
    play_in(scene, t, 3, fade_through(one, same), *stage.turn(yaw=0.0), run_time=1.2)
    scene.remove(one)

    # --- 3. Calm field: the vacuum ----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    vacuum = caption("the vacuum: lowest energy", cfg.WHITE, y=3.0)
    scene.play(fade_through(same, vacuum), sea.swell.to(stage, 0.0), run_time=1.6)
    scene.remove(same)
    sea.ripples.clear()
    at_zero = chip("average value = 0", cfg.LEPTON, cfg.FONT["label"]).move_to(RIGHT * 4.6 + UP * 1.6)
    play_in(scene, t, 4, FadeIn(at_zero, shift=UP * 0.1), *stage.turn(yaw=-0.25, pitch=0.3), run_time=2.0)

    # --- 4. ...but one field breaks the rule ------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.7, FadeOut(vacuum), FadeOut(at_zero))
    stage2, sea2 = sea_stage(DOWN * 1.2, zoom=1.2, yaw=-0.25, pitch=0.3, level=0.0)
    show(scene, stage2, 0.8)
    odd = result_label("one field breaks the rule", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 2.9)
    scene.play(sea2.level.to(stage2, 1.0, rate_func=smooth), FadeIn(odd, shift=UP * 0.1), run_time=2.2)
    marker = level_marker(stage2, sea2, 4.6, 1.2, label="?")
    scene.play(*[stage2.fade(m, 1.0) for m in marker.items], run_time=0.6)
    finish(scene, t, stage2, drift=0.3)
