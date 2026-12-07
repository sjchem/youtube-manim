"""Sequence 24 — turning energy into matter. Two schematic protons, each a
rose bag of jiggling quarks and gluons, fly in from left and right; one quark
from each lights up as they meet: "one piece from each hits head on". A flash,
and new particles burst outward (W, Z, a muon, an electron, a top quark): "new
particles from energy", with E = mc² and a reversed arrow "energy → mass". A
counter of collisions climbs to the computed ≈ 3 billion while a single violet
dot marks one Higgs boson. A per-second counter shows hundreds of millions of
collisions a second (2012, computed from luminosity × cross-section). Last, an H
token appears at the collision point and falls apart into two photons long
before reaching a distant detector ring: "nobody sees it directly".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene24EnergyToMatter(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "24")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. Two bags of quarks and gluons: one piece from each collides ----------------------------------------------------------
    gap = Knob(5.0)
    left = proton_view(ORIGIN, 1.3, clock, seed=24)
    right = proton_view(ORIGIN, 1.3, clock, seed=25)
    for i, p in enumerate((left, right)):
        sign = -1 if i == 0 else 1
        p.add_updater(lambda m, s=sign: m.shift(np.array([s * gap.value, 0.2, 0]) - m.rim.get_center()))
    bag = txt("not a solid ball: a bag of quarks and gluons", cfg.FONT["label"], cfg.STRONG).move_to(UP * 3.0)
    fit_width(bag, 13.4)
    scene.add(left, right)
    scene.play(FadeIn(bag, shift=DOWN * 0.1), gap.to(motor, 3.2), run_time=2.0)
    cue(scene, t, beat_time(scene, 0) + 5.6)
    scene.play(gap.to(motor, 1.05, rate_func=rush_into), run_time=1.6)
    hits = VGroup(*[halo(0.45, cfg.GOLD, layers=6, peak_opacity=0.6).move_to(p.quarks[0]) for p in (left, right)])
    one = chip("one piece from each hits head on", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 3.0)
    play_in(scene, t, 1, FadeIn(hits), FadeIn(one, shift=UP * 0.1), run_time=0.8)

    # --- 1. Energy becomes new particles: E = mc² in reverse ------------------------------------------------------------------------
    beat(scene, t, 1)
    for p in (left, right):
        p.clear_updaters()
        p.strings.clear_updaters()
        for q in p.quarks:
            q.clear_updaters()
    flash = VGroup(halo(1.5, cfg.GOLD, layers=10, peak_opacity=0.6), glow_dot(ORIGIN, cfg.WHITE, 0.25)).move_to(UP * 0.2)
    decorative(flash)
    scene.play(FadeOut(VGroup(left, right, hits, bag, one)), GrowFromCenter(flash), run_time=0.7)
    kinds = ("W", "Z", "mu", "e", "t", "b")
    debris = VGroup(*[token(k, 0.34) for k in kinds])
    angles = np.linspace(0.3, 2 * PI + 0.3, len(kinds), endpoint=False)
    for d in debris:
        d.move_to(UP * 0.2)
    scene.play(FadeOut(flash, scale=1.4), *[d.animate.move_to(UP * 0.2 + 2.3 * np.array([np.cos(a), 0.8 * np.sin(a), 0]))
                                            for d, a in zip(debris, angles)], run_time=1.2)
    new = txt("new particles, made from energy", cfg.FONT["label"], cfg.WHITE).move_to(UP * 3.0)
    scene.play(FadeIn(new, shift=DOWN * 0.1), run_time=0.7)
    cue(scene, t, beat_time(scene, 1) + 6.2)
    emc = eq(["E_0", "=", "m", "c^2"], cfg.FONT["section"])
    paint(emc, {0: cfg.ENERGY, 2: cfg.MATTER})
    emc.move_to(DOWN * 2.8 + LEFT * 3.0)
    reverse = VGroup(txt("energy", cfg.FONT["label"], cfg.ENERGY), txt("→", cfg.FONT["label"], cfg.WHITE),
                     txt("mass", cfg.FONT["label"], cfg.MATTER)).arrange(RIGHT, buff=0.2).move_to(DOWN * 2.8 + RIGHT * 3.0)
    play_in(scene, t, 2, Write(emc), FadeIn(reverse, shift=LEFT * 0.1), run_time=1.2)

    # --- 2. A Higgs boson in about one collision in three billion ---------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(debris, new, emc, reverse)), run_time=0.6)
    dots = VGroup(*[Dot(radius=0.05, color=cfg.MUTED, fill_opacity=0.6) for _ in range(40 * 16)]).arrange_in_grid(
        rows=16, cols=40, buff=0.16).move_to(DOWN * 0.3)
    decorative(dots)
    count = Knob(0.0)
    billions = pm.collisions_per_higgs() / 1e9
    readout_ = always_redraw(lambda: txt(f"{fx(count.value, 1)} billion collisions", cfg.FONT["body"], cfg.WHITE)
                             .move_to(UP * 3.0))
    scene.play(FadeIn(dots, lag_ratio=0.002), run_time=1.0)
    scene.add(readout_)
    scene.play(count.to(readout_, float(round(billions)), rate_func=linear), run_time=2.6)
    one_h = VGroup(halo(0.5, cfg.HIGGS, layers=7, peak_opacity=0.6), Dot(radius=0.09, color=cfg.HIGGS)).move_to(dots[333])
    tag = chip("one Higgs boson", cfg.HIGGS, cfg.FONT["label"]).move_to(DOWN * 3.2)
    play_in(scene, t, 3, FadeIn(one_h, scale=2), FadeIn(tag, shift=UP * 0.1), run_time=0.9)

    # --- 3. Hundreds of millions of collisions every second -------------------------------------------------------------------
    beat(scene, t, 3)
    readout_.clear_updaters()
    rate = pm.collisions_per_second_2012()
    power = int(np.log10(rate))
    sup = str(power).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
    per_second = VGroup(txt("in 2012: hundreds of millions", cfg.FONT["label"], cfg.MUTED),
                        txt(f"≈ {int(rate // 10 ** power)} × 10{sup} collisions every second", cfg.FONT["body"], cfg.GOLD))
    per_second.arrange(DOWN, buff=0.15)
    per_second.move_to(UP * 2.85)
    fit_width(per_second, 13.4)
    scene.play(FadeOut(readout_), run_time=0.4)
    scene.play(FadeIn(per_second, shift=DOWN * 0.1), run_time=0.6)
    play_in(scene, t, 4, LaggedStart(*[Indicate(d, color=cfg.GOLD, scale_factor=2.0) for d in dots[::37]], lag_ratio=0.05),
            run_time=2.0)

    # --- 4. Nobody sees it directly ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    motor.clear_updaters()
    scene.play(FadeOut(VGroup(dots, one_h, tag, per_second)), run_time=0.6)
    scene.remove(motor)
    detector = Circle(radius=2.6, stroke_color=cfg.MEASURE, stroke_width=10, stroke_opacity=0.6).move_to(DOWN * 0.2)
    d_tag = txt("detector", cfg.FONT["small"], cfg.MEASURE).next_to(detector, RIGHT, buff=0.2)
    higgs = token("H", 0.32).move_to(DOWN * 0.2)
    scene.play(Create(detector), FadeIn(d_tag), run_time=0.8)
    scene.play(FadeIn(higgs, scale=1.5), run_time=0.4)
    split = Knob(0.0)
    rays = always_redraw(lambda: VGroup(*[photon_wave(DOWN * 0.2, DOWN * 0.2 + s * 2.55 * split.value * np.array([np.cos(0.5), np.sin(0.5), 0]),
                                                      cfg.LIGHT, cycles=2 + 5 * split.value, amp=0.12)
                                          for s in (1, -1)]) if split.value > 0.03 else VGroup())
    scene.add(rays)
    scene.play(FadeOut(higgs, scale=0.3), split.to(rays, 1.0, rate_func=rush_from), run_time=0.8)
    rays.clear_updaters()
    never = chip("gone long before the detector: never seen directly", cfg.HIGGS, cfg.FONT["label"]).move_to(DOWN * 3.25)
    fit_width(never, 13.6)
    scene.play(FadeIn(never, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(detector, color=cfg.GOLD, scale_factor=1.02, run_time=s)])
