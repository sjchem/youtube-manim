"""Sequence 22 — a scalar particle. Higgs spin zero is contrasted with nonzero quantum spin, using circling icons only as shorthand rather than literal rotating tops. The comparison row uses evenly spaced particle centres, with room for their glows and animated spin arrows at both edges. Electric neutrality is a separate property. A lifetime comparison shows how short-lived the Higgs is. Three sparse badges summarize its properties. The myth that individual bosons hand out mass is crossed out; the background field supplies rest masses, and the boson is an excitation. Two photon traces lead into detection.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene22StrangeParticle(Scene):
    def construct(self) -> None:
        play_scene(self)


def spin_ring(centre, radius: float, color: str, clock: Knob, rate: float = 2.0) -> VMobject:
    """A curved arrow circling a particle (its spin), turning with the clock."""
    def build() -> VMobject:
        a0 = rate * clock.value
        arc = Arc(radius=radius, start_angle=a0, angle=1.6 * PI, arc_center=np.asarray(centre, dtype=float),
                  stroke_color=color, stroke_width=4)
        arc.add_tip(tip_length=0.18, tip_width=0.18)
        return arc
    return always_redraw(build)


def play_scene(scene: Scene) -> None:
    t = start(scene, "22")

    # --- 0. Unlike any particle before ---------------------------------------------------------------------------------------------
    higgs = token("H", 1.0).move_to(UP * 0.3)
    unlike = txt("unlike any particle before it", cfg.FONT["body"], cfg.HIGGS).move_to(DOWN * 2.2)
    scene.play(FadeIn(higgs, scale=1.3), run_time=1.0)
    play_in(scene, t, 1, FadeIn(unlike, shift=UP * 0.1), run_time=0.8)

    # --- 1. No spin -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)
    others = VGroup(*[token(k, 0.42) for k in ("e", "u", "gamma", "W")])
    # Place cores explicitly so the wide glows cannot push the electron off-screen.
    for index, particle in enumerate(others):
        particle.move_to([-5.9 + 2.9 * index, 0.3, 0.0])
        particle.keep_in_frame = True
    higgs.keep_in_frame = True
    scene.play(FadeOut(unlike), higgs.animate.scale(0.55).move_to(RIGHT * 5.7 + UP * 0.3), run_time=0.9)
    scene.play(LaggedStart(*[FadeIn(o, scale=1.2) for o in others], lag_ratio=0.15), run_time=1.0)
    rings = VGroup(*[spin_ring(o.get_center(), 0.62, o.tint, clock) for o in others])
    for ring in rings:
        ring.keep_in_frame = True
    scene.add(rings)
    spins = txt("nonzero quantum spin", cfg.FONT["label"], cfg.WHITE).move_to(others.get_center() + DOWN * 1.7)
    scene.play(FadeIn(spins), run_time=0.6)
    zero = chip("spin 0", cfg.HIGGS, cfg.FONT["label"]).next_to(higgs, DOWN, buff=0.6)
    cue(scene, t, beat_time(scene, 1) + 5.4)
    play_in(scene, t, 2, FadeIn(zero, shift=UP * 0.1), run_time=0.8)

    # --- 2. No charge ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    charge = chip("charge 0", cfg.HIGGS, cfg.FONT["label"]).next_to(zero, DOWN, buff=0.3)
    play_in(scene, t, 3, FadeIn(charge, shift=UP * 0.1), run_time=0.8)

    # --- 3. Extraordinarily short-lived -----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    for r_ in rings:
        r_.clear_updaters()
    scene.play(FadeOut(VGroup(others, rings, spins, zero, charge)), higgs.animate.move_to(UP * 2.4 + LEFT * 5.2), run_time=0.8)
    power = int(np.ceil(np.log10(pm.higgs_lifetime_s())))
    life = txt("lives < 10" + str(power).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")) + " s", cfg.FONT["section"],
               cfg.HIGGS).next_to(higgs, RIGHT, buff=0.5)
    scene.play(FadeIn(life, shift=LEFT * 0.1), run_time=0.8)
    count = pm.higgs_light_distance_fm() / pm.nucleus_diameter_fm(238)
    n_show = int(np.ceil(count)) + 2
    size = 1.5
    row = VGroup()
    rng = np.random.default_rng(cfg.SEED + 22)
    for k in range(n_show):
        centre = np.array([-5.4 + size / 2 + k * size, -1.0, 0])
        blob = VGroup(*[Dot(centre + rng.normal(0, 0.18, 3) * np.array([1, 1, 0]), radius=0.11,
                            color=cfg.CORAL if j % 2 else cfg.STEEL) for j in range(22)])
        row.add(VGroup(Circle(radius=size / 2 - 0.08, stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.5).move_to(centre),
                       blob))
    nuclei = txt("atomic nuclei", cfg.FONT["small"], cfg.MUTED).next_to(row, DOWN, buff=0.3)
    cue(scene, t, beat_time(scene, 3) + 6.0)
    scene.play(LaggedStart(*[FadeIn(n) for n in row], lag_ratio=0.12), FadeIn(nuclei), run_time=1.0)
    x0 = -5.4
    x1 = x0 + count * size
    beam = Knob(0.0)
    light = always_redraw(lambda: Line([x0, -1.0, 0], [x0 + (x1 - x0) * beam.value + 1e-3, -1.0, 0], stroke_color=cfg.LIGHT,
                                       stroke_width=8))
    scene.add(light)
    scene.play(beam.to(light, 1.0, rate_func=linear), run_time=1.6)
    light.clear_updaters()
    few = chip("light crosses only a few nuclei", cfg.LIGHT, cfg.FONT["label"]).move_to(DOWN * 3.0)
    play_in(scene, t, 4, FadeIn(few, shift=UP * 0.1), run_time=0.7)

    # --- 4. The first fundamental scalar --------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(life, row, nuclei, light, few)), higgs.animate.scale(1.5).move_to(UP * 1.2), run_time=0.8)
    badges = VGroup(chip("spin 0", cfg.HIGGS, cfg.FONT["label"]), chip("charge 0", cfg.HIGGS, cfg.FONT["label"]),
                    chip("no preferred direction", cfg.HIGGS, cfg.FONT["label"])).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.6)
    first = result_label("the first fundamental scalar", cfg.GOLD, cfg.FONT["section"]).move_to(DOWN * 2.2)
    scene.play(LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in badges], lag_ratio=0.3), run_time=1.2)
    play_in(scene, t, 5, FadeIn(first, scale=1.05), run_time=0.9)

    # --- 5. A myth: the boson does not hand out mass --------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(badges, first)), higgs.animate.scale(0.7).move_to(LEFT * 4.0 + UP * 1.0), run_time=0.8)
    electron = token("e", 0.42).move_to(RIGHT * 1.0 + UP * 1.0)
    throw = Arrow(higgs.get_right(), electron.get_left(), buff=0.25, color=cfg.MATTER, stroke_width=5)
    lump = txt("mass", cfg.FONT["small"], cfg.MATTER).next_to(throw, UP, buff=0.1)
    scene.play(FadeIn(electron), GrowArrow(throw), FadeIn(lump), run_time=1.0)
    cross = strike(VGroup(throw, lump, electron), cfg.RED, 9)
    wrong = chip("myth: the boson hands out mass", cfg.RED, cfg.FONT["label"]).move_to(RIGHT * 1.8 + UP * 2.6)
    scene.play(Create(cross), FadeIn(wrong), run_time=0.8)
    right = VGroup(txt("mass comes from the field", cfg.FONT["body"], cfg.HIGGS),
                   txt("the boson is a ripple in it", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.25).move_to(DOWN * 1.8)
    cue(scene, t, beat_time(scene, 5) + 5.0)
    scene.play(FadeIn(right[0], shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 6, FadeIn(right[1], shift=UP * 0.1), run_time=0.7)

    # --- 6. Catch the traces --------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    motor.clear_updaters()
    scene.play(FadeOut(VGroup(electron, throw, lump, cross, wrong, right)), higgs.animate.move_to(ORIGIN + UP * 0.2), run_time=0.8)
    scene.remove(motor)
    split = Knob(0.0)
    rays = always_redraw(lambda: VGroup(
        photon_wave(UP * 0.2 + np.array([0.5, 0.25, 0]) * split.value * 0.4, UP * 0.2 + np.array([5.8, 2.4, 0]) * split.value,
                    cfg.LIGHT, cycles=3 + 6 * split.value, amp=0.15),
        photon_wave(UP * 0.2 - np.array([0.5, 0.25, 0]) * split.value * 0.4, UP * 0.2 - np.array([5.8, 2.4, 0]) * split.value,
                    cfg.LIGHT, cycles=3 + 6 * split.value, amp=0.15)) if split.value > 0.02 else VGroup())
    scene.add(rays)
    traces = chip("catch the traces it leaves", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 2.6)
    scene.play(FadeOut(higgs, scale=0.4), split.to(rays, 1.0, rate_func=rush_from), run_time=1.4)
    scene.play(FadeIn(traces, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [split.to(rays, 1.12, rate_func=linear)])
    rays.clear_updaters()
