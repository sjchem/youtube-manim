"""Sequence 10 — the field that never switches off. The violet field sheet
returns, named "the Higgs field". A scalar field: chips say "a strength at
every point" and "no arrow, no direction" while the camera swings a long way
round and the sheet looks the same from every side. The key idea: a level
marker rises from the dashed zero plane to the sheet, "not zero". Atoms,
electrons and photons hover above the sheet and are taken away one by one; the
sheet does not move. The camera pulls back as stars appear: "everywhere". The
value, measured through the weak force: a boxed "≈ 246 GeV" (computed from the
Fermi constant). Closing: "empty space is not empty" and the question of how a
field gives mass.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene10NeverZero(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "10")
    stars = Starfield(presence=0.0, drift=0.03, seed=cfg.SEED + 10)
    scene.add(stars)

    # --- 0. The Higgs field ------------------------------------------------------------------------------------------------
    stage, sea = sea_stage(DOWN * 1.7, zoom=1.15, yaw=-0.4, pitch=0.36)
    name = result_label("the Higgs field", cfg.HIGGS, cfg.FONT["hero"]).move_to(UP * 2.7)
    show(scene, stage, 1.4, FadeIn(name, scale=1.08))
    play_in(scene, t, 1, *stage.turn(yaw=-0.2), run_time=2.4)

    # --- 1. A scalar field: a strength, no direction -----------------------------------------------------------------------
    beat(scene, t, 1)
    scalar = chip("a scalar field", cfg.HIGGS, cfg.FONT["body"]).move_to(UP * 2.9)
    strength = chip("a strength at every point", cfg.WHITE, cfg.FONT["label"])
    nodir = chip("no arrow, no direction", cfg.WHITE, cfg.FONT["label"])
    VGroup(strength, nodir).arrange(RIGHT, buff=0.5).move_to(UP * 1.85)
    scene.play(fade_through(name, scalar), run_time=1.0)
    scene.remove(name)
    scene.play(FadeIn(strength, shift=UP * 0.1), run_time=0.7)
    scene.play(FadeIn(nodir, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 2, *stage.turn(yaw=1.35), run_time=6.5, rate_func=smooth)

    # --- 2. Not zero ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(scalar, strength, nodir)), *stage.turn(yaw=-0.3, pitch=0.3), run_time=2.0)
    marker = level_marker(stage, sea, 3.6, 1.0, label="not zero")
    key = result_label("even in empty space", cfg.WHITE, cfg.FONT["section"]).move_to(UP * 2.8)
    scene.play(*[stage.fade(m, 1.0) for m in marker.items], run_time=0.9)
    play_in(scene, t, 3, FadeIn(key, shift=UP * 0.1), run_time=0.9)

    # --- 3. Remove everything: it stays, everywhere -------------------------------------------------------------------------
    beat(scene, t, 3)
    things = VGroup(atom_view(LEFT * 4.6 + UP * 1.1, 0.55), token("e", 0.36).move_to(LEFT * 1.8 + UP * 1.7),
                    token("gamma", 0.36).move_to(RIGHT * 0.6 + UP * 1.3), atom_view(RIGHT * 4.9 + UP * 1.8, 0.5),
                    photon_wave(LEFT * 3.6 + UP * 2.3, LEFT * 2.6 + UP * 2.3, cycles=3))
    scene.play(FadeOut(key), LaggedStart(*[FadeIn(m, scale=0.8) for m in things], lag_ratio=0.15), run_time=1.2)
    scene.play(LaggedStart(*[FadeOut(m, shift=UP * 0.6) for m in things], lag_ratio=0.35), run_time=2.6)
    still = result_label("still there", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 2.8)
    scene.play(FadeIn(still), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 6.2)
    everywhere = result_label("everywhere", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 2.8)
    play_in(scene, t, 4, fade_through(still, everywhere), stars.tween("presence", 0.8), stage.zoom_to(0.75), *stage.turn(pitch=0.42),
            run_time=3.0)
    scene.remove(still)

    # --- 4. The value: about 246 GeV -------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    via = chip("measured through the weak force", cfg.WEAK, cfg.FONT["label"]).move_to(UP * 2.9)
    value = boxed(eq(rf"\approx {fx(pm.vev_gev(), 0)}\ \text{{GeV}}", cfg.FONT["section"], cfg.HIGGS)).move_to(UP * 1.6)
    scene.play(fade_through(everywhere, via), stage.zoom_to(1.05), *stage.turn(pitch=0.34), run_time=1.4)
    scene.remove(everywhere)
    play_in(scene, t, 5, FadeIn(value, scale=1.08), run_time=1.0)

    # --- 5. Empty space is not empty ------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(via, value)), *[stage.fade(m, 0.0) for m in marker.items], run_time=0.8)
    notempty = result_label("empty space is not empty", cfg.WHITE, cfg.FONT["section"]).move_to(UP * 2.8)
    scene.play(FadeIn(notempty, shift=UP * 0.1), run_time=0.9)
    cue(scene, t, beat_time(scene, 5) + 4.4)
    how = result_label("but how does a field give mass?", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 2.8)
    fit_width(how, 13.4)
    scene.play(fade_through(notempty, how), run_time=1.0)
    scene.remove(notempty)
    sea.launch(-8.0, speed=2.2, amp=0.4)
    finish(scene, t, stage, drift=0.3)
