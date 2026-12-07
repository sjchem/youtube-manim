"""Sequence 37 — the structure of nothing. The old idea first: a heavy ball,
"mass: just something stuff has", in muted grey. Then an empty dark frame,
"empty space", and inside it the violet Higgs sea fades up: "a hidden
structure". Particles glide over the sea: the electron skims fast; the up quark,
the W and the top wade ever slower, each wrapped in a violet halo that grows
with its grip on the field (sizes from the measured masses): "its interactions
set the masses". In 2012 the sea is struck and a violet Higgs bead rises from the
ripple, "4 July 2012: a ripple caught". Then the realisation in two linked chips:
"the properties of matter ⟷ the nature of the vacuum". Last, the camera pulls
back over the sea as stars come out and the film's title returns.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene37StructureOfNothing(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "37")
    H = pm.HISTORY

    # --- 0. Mass: just a property of stuff? ------------------------------------------------------------------------------------------
    ball = bowling_ball(1.1).move_to(LEFT * 2.6 + DOWN * 0.2)
    old = VGroup(txt("for centuries:", cfg.FONT["label"], cfg.MUTED),
                 txt("mass is just something", cfg.FONT["body"], cfg.WHITE),
                 txt("stuff has", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.18).move_to(RIGHT * 3.0 + DOWN * 0.1)
    scene.play(FadeIn(ball, shift=DOWN * 0.2), run_time=1.0)
    scene.play(FadeIn(old, shift=LEFT * 0.1), run_time=1.0)
    play_in(scene, t, 1, Indicate(ball, color=cfg.MUTED, scale_factor=1.03), run_time=1.0)

    # --- 1. Empty space has a hidden structure -------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(ball, old)), run_time=0.6)
    box = DashedVMobject(RoundedRectangle(corner_radius=0.3, width=11.6, height=5.6, stroke_color=cfg.MUTED, stroke_width=3),
                         num_dashes=80).move_to(DOWN * 0.4)
    empty = txt("empty space", cfg.FONT["section"], cfg.MUTED).move_to(UP * 3.1)
    scene.play(Create(box), FadeIn(empty), run_time=1.0)
    stage, sea = sea_stage(DOWN * 1.6, zoom=1.0, yaw=-0.35, pitch=0.36)
    hidden_ = result_label("a hidden structure", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 3.1)
    cue(scene, t, beat_time(scene, 1) + 3.4)
    show(scene, stage, 1.6, fade_through(empty, hidden_), FadeOut(box))
    scene.remove(empty)
    play_in(scene, t, 2, *stage.turn(yaw=-0.15), run_time=1.6)

    # --- 2. Particles wade through it: interactions set the masses -----------------------------------------------------------------
    beat(scene, t, 2)
    M = pm.MASS_MEV
    kinds = [("e", "electron", 1.0), ("u", "up", 0.0), ("W", "W", -1.0), ("t", "top", -2.0)]
    glide = Knob(0.0)
    movers = VGroup()
    heaviest = np.log10(M["top"] / M["electron"])
    for k, (kind, name, y) in enumerate(kinds):
        grip = np.log10(M[name] / M["electron"]) / heaviest if name != "W" else np.log10(M["W"] / M["electron"]) / heaviest
        aura = halo(0.3 + 0.42 * grip, cfg.HIGGS, layers=7, peak_opacity=0.24)
        bead_ = token(kind, 0.34, glow=0.5)
        group = VGroup(aura, bead_)
        span = 12.4 * (1 - 0.7 * grip)   # heavier: a stronger grip, a slower wade (schematic)
        group.add_updater(lambda m, span=span, y=y: m.move_to(np.array([-6.4 + glide.value * span, 1.55 + 0.75 * y, 0])))
        movers.add(group)
    scene.play(FadeOut(hidden_), run_time=0.5)
    scene.add(movers)
    scene.play(glide.to(movers, 1.0, rate_func=smooth), run_time=6.5)
    sets = result_label("its interactions set the masses", cfg.HIGGS, cfg.FONT["label"]).move_to(UP * 3.1)
    fit_width(sets, 12.0)
    scene.play(FadeIn(sets, shift=DOWN * 0.1), run_time=0.8)
    play_in(scene, t, 3, Indicate(movers[-1], color=cfg.HIGGS, scale_factor=1.12), run_time=1.2)

    # --- 3. In 2012: a ripple caught ----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    movers.clear_updaters()
    scene.play(FadeOut(VGroup(movers, sets)), run_time=0.6)
    sea.strike(0.0, 0.0, amp=0.6)
    month, day, year = H["announcement"]
    when = chip(f"{day} {month} {year}", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.1)
    rise = token("H", 0.5, glow=1.0).move_to(stage.screen_point(np.array([0.0, 1.3, 0.0])))
    caught = txt("a ripple of the field, caught", cfg.FONT["label"], cfg.HIGGS).move_to(UP * 2.2)
    scene.play(FadeIn(when, shift=DOWN * 0.1), run_time=0.8)
    scene.play(FadeIn(rise, shift=UP * 0.6, scale=0.5), FadeIn(caught), run_time=1.2)
    play_in(scene, t, 4, Indicate(rise, color=cfg.WHITE, scale_factor=1.15), run_time=1.0)

    # --- 4. Matter and the vacuum are linked --------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(when, rise, caught)), run_time=0.6)
    not_particle = txt("not just a new particle", cfg.FONT["label"], cfg.MUTED).move_to(UP * 3.2)
    matter = chip("the properties of matter", cfg.WHITE, cfg.FONT["body"])
    vacuum = chip("the nature of the vacuum", cfg.HIGGS, cfg.FONT["body"])
    link = DoubleArrow(LEFT * 0.6, RIGHT * 0.6, color=cfg.GOLD, stroke_width=6, buff=0)
    linked = VGroup(matter, link, vacuum).arrange(RIGHT, buff=0.3).move_to(UP * 2.1)
    fit_width(linked, 13.0)
    scene.play(FadeIn(not_particle), run_time=0.7)
    cue(scene, t, beat_time(scene, 4) + 4.4)
    scene.play(FadeIn(matter, shift=RIGHT * 0.1), run_time=0.7)
    scene.play(GrowFromCenter(link), FadeIn(vacuum, shift=LEFT * 0.1), run_time=0.9)
    play_in(scene, t, 5, *stage.turn(yaw=0.2), run_time=3.0)

    # --- 5. The title returns -----------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    stars = Starfield(presence=0.0, drift=0.03, seed=cfg.SEED + 37)
    scene.add(stars)
    scene.bring_to_back(stars)
    title = film_title().move_to(UP * 1.6)
    scene.play(FadeOut(VGroup(not_particle, linked)), stars.tween("presence", 0.85), stage.zoom_to(0.8), run_time=1.6)
    sea.launch(-8.0, speed=2.2, amp=0.35)
    scene.play(FadeIn(title, scale=1.04), run_time=1.6)
    finish(scene, t, stage, drift=0.3)
