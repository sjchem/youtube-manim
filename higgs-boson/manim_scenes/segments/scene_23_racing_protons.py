"""Sequence 23 — racing protons. The lit LHC ring returns under its green
ground grid, now seen from close in: "back to CERN, from the inside". A
hydrogen atom (a coral proton in a cyan electron cloud) loses its electron,
which flies off, leaving a lone proton: "strip the electrons: protons". Back on
the ring, coral and rose bunches race opposite ways; chips: "> 1 000
superconducting magnets" and a thermometer comparison, LHC magnets at 1.9 K
against outer space at 2.7 K (both from the model). Speed: "≈ 8 m/s slower than
light" and a lap counter that runs to the computed laps in one second. Then a
flash at each of the four crossing points: "the beams cross: collisions".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *
from utils.higgs_data import LHC_DIPOLES


class Scene23RacingProtons(Scene):
    def construct(self) -> None:
        play_scene(self)


def ring_stage(at=ORIGIN, **kwargs) -> tuple[Stage, SimpleNamespace]:
    stage = Stage(at, zoom=kwargs.pop("zoom", 1.1), yaw=kwargs.pop("yaw", 0.3), pitch=kwargs.pop("pitch", 0.5), sway=0.03,
                  distance=24)
    clock = Knob(0.0)
    ring = lhc_ring(stage, clock, radius=3.4, depth=0.0, beam_speed=1.4)
    drive(stage, clock, 1.0)
    return stage, ring


def play_scene(scene: Scene) -> None:
    t = start(scene, "23")

    # --- 0. Back to CERN --------------------------------------------------------------------------------------------------------------
    stage, ring = ring_stage(DOWN * 0.3, zoom=0.95, yaw=0.2, pitch=0.62)
    inside = chip("back to CERN, from the inside", cfg.MEASURE, cfg.FONT["label"]).move_to(UP * 3.3)
    show(scene, stage, 1.2, FadeIn(inside, shift=DOWN * 0.1))
    play_in(scene, t, 1, stage.zoom_to(1.25), *stage.turn(yaw=0.6, pitch=0.42), run_time=2.0)

    # --- 1. Hydrogen: strip the electron ---------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.7, FadeOut(inside))
    atom = atom_view(ORIGIN + UP * 0.2, 1.4, nucleus=0.22)
    h_tag = txt("hydrogen", cfg.FONT["body"], cfg.LEPTON).move_to(UP * 2.6)
    scene.play(FadeIn(atom, scale=0.8), FadeIn(h_tag), run_time=1.0)
    electron = token("e", 0.26).move_to(atom.get_center() + RIGHT * 1.0 + UP * 0.4)
    scene.play(FadeIn(electron), run_time=0.4)
    proton = token("p", 0.42).move_to(atom.get_center())
    scene.play(FadeOut(atom.cloud), electron.animate.move_to(RIGHT * 6.2 + UP * 2.6).set_opacity(0.0),
               FadeTransform(atom.core, proton), FadeOut(VGroup(atom[1])), run_time=1.4)
    p_tag = txt("a proton", cfg.FONT["body"], cfg.MATTER).move_to(UP * 2.6)
    play_in(scene, t, 2, fade_through(h_tag, p_tag), run_time=0.9)
    scene.remove(h_tag)

    # --- 2. Steered by superconducting magnets, colder than space ----------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(proton, p_tag, electron)), run_time=0.5)
    stage2, ring2 = ring_stage(DOWN * 0.6 + LEFT * 1.6, zoom=1.0, yaw=0.5, pitch=0.5)
    for tag in ring2.tags.values():
        tag.presence = 0.0
    show(scene, stage2, 1.0)
    magnets = chip(f"> {fx(1000 * (LHC_DIPOLES // 1000), 0)} superconducting magnets", cfg.MEASURE, cfg.FONT["label"])
    magnets.move_to(UP * 3.2 + LEFT * 1.6)
    scene.play(FadeIn(magnets, shift=DOWN * 0.1), *stage2.turn(yaw=0.8), run_time=1.2)
    top = pm.CMB_K * 1.25
    cold = bar_chart([pm.MAGNET_K, pm.CMB_K], ["magnets", "space"], [cfg.CYAN, cfg.MUTED], at=RIGHT * 5.0 + DOWN * 0.6,
                     width=3.9, height=3.2, top=top, bar_width=0.8,
                     value_labels=[f"{fx(pm.MAGNET_K, 1)} K", f"{fx(pm.CMB_K, 1)} K"], name_size=cfg.FONT["small"])
    cue(scene, t, beat_time(scene, 2) + 5.6)
    scene.play(Create(cold.base), FadeIn(cold.names), *[GrowFromEdge(b, DOWN) for b in cold.bars], run_time=1.2)
    colder = VGroup(txt("colder than", cfg.FONT["small"], cfg.CYAN), txt("outer space", cfg.FONT["small"], cfg.CYAN))
    colder.arrange(DOWN, buff=0.1).next_to(cold, UP, buff=0.35)
    play_in(scene, t, 3, FadeIn(cold.tops), FadeIn(colder, shift=DOWN * 0.1), run_time=0.8)

    # --- 3. Almost light speed: 11 000 laps a second ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(cold, colder, magnets)), run_time=0.6)
    slower = chip(f"≈ {fx(round(pm.speed_shortfall_m_s()), 0)} m/s slower than light", cfg.GOLD, cfg.FONT["label"])
    slower.move_to(UP * 3.2 + LEFT * 1.6)
    scene.play(FadeIn(slower, shift=DOWN * 0.1), run_time=0.8)
    laps = Knob(0.0)
    counter = always_redraw(lambda: VGroup(txt("laps in one second", cfg.FONT["small"], cfg.MUTED),
                                           txt(f"{round(laps.value):,}".replace(",", " "), cfg.FONT["title"], cfg.GOLD)).arrange(DOWN, buff=0.2)
                            .move_to(RIGHT * 5.0 + DOWN * 0.4))
    scene.add(counter)
    cue(scene, t, beat_time(scene, 3) + 5.2)
    play_in(scene, t, 4, laps.to(counter, pm.laps_per_second(), rate_func=linear), run_time=4.0)

    # --- 4. At four points, the beams cross ------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    counter.clear_updaters()
    scene.play(FadeOut(VGroup(counter, slower)), *[stage2.fade(tag, 1.0) for tag in ring2.tags.values()], run_time=0.8)
    flashes = VGroup()
    for name, angle in IP_ANGLES.items():
        p = stage2.screen_point(np.array([3.4 * np.cos(angle), 0.0, 3.4 * np.sin(angle)]))
        flashes.add(VGroup(halo(0.55, cfg.GOLD, layers=7, peak_opacity=0.55), glow_dot(ORIGIN, cfg.WHITE, 0.1)).move_to(p))
    decorative(flashes)
    collide = chip("the beams cross: collisions", cfg.GOLD, cfg.FONT["label"]).move_to(UP * 3.2 + LEFT * 1.6)
    scene.play(LaggedStart(*[GrowFromCenter(f) for f in flashes], lag_ratio=0.2), FadeIn(collide, shift=DOWN * 0.1),
               run_time=1.2)
    scene.play(FadeOut(flashes, scale=1.5), run_time=0.6)
    finish(scene, t, stage2, drift=0.3)
