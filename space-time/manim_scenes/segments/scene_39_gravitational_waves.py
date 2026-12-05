"""Sequence 39 — ripples in spacetime. Two black holes orbit closer and closer
(computed inspiral law) while gold wave rings spread outward from them at
light speed. The computed chirp, the waveform's frequency and amplitude
climbing to the merger, draws itself above three chips: 14 September 2015,
more than a billion light-years away, announced 11 February 2016. A ring of
free test masses stretches one way and squeezes the other, back and forth
(computed plus polarisation, exaggerated). LIGO's L: two 4 km arms whose end
mirrors swing in and out of step (exaggerated), with the computed change,
ΔL ≈ 4 × 10⁻¹⁸ m, a few thousandths of a proton's width. Last, chips:
geometry is alive: it evolves, oscillates, carries energy.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene39GravitationalWaves(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "39")

    # --- 0. Orbiting masses send out waves --------------------------------------------------------------------
    centre = DOWN * 0.2
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)
    pair = Inspiral(merge_at=14.0, a0=1.5, omega0=1.5)

    def holes():
        a = pair.separation(clock.value) / 2
        ph = float(pair.phase(clock.value))
        d = np.array([np.cos(ph), np.sin(ph), 0])
        return VGroup(*[Circle(radius=0.3, stroke_color=cfg.HORIZON, stroke_width=3, fill_color=cfg.VOID,
                               fill_opacity=1).move_to(centre + s * a * d) for s in (-1, 1)])

    def rings():
        group = VGroup()
        for k in range(8):
            r = 1.2 + ((clock.value * 1.1 + k * 0.9) % 7.2)
            group.add(Circle(radius=r, stroke_color=cfg.LIGHT, stroke_width=3, stroke_opacity=max(0, 0.7 * (1 - r / 8.4)))
                      .move_to(centre))
        return group

    waves = always_redraw(rings)
    binary = always_redraw(holes)
    scene.add(waves, binary)
    scene.wait(3.4)
    label = chip("gravitational waves", cfg.LIGHT, cfg.FONT["body"]).move_to(UP * 3.0)
    at_c = txt("at the speed of light", cfg.FONT["small"], cfg.WHITE).move_to(DOWN * 3.1)
    scene.play(FadeIn(label), FadeIn(at_c), run_time=0.8)
    play_in(scene, t, 1, Indicate(label, color=cfg.WHITE, scale_factor=1.03), run_time=1.2)

    # --- 1. LIGO, 2015: a chirp -------------------------------------------------------------------------------
    beat(scene, t, 1)
    waves.clear_updaters()
    binary.clear_updaters()
    motor.clear_updaters()
    scene.play(FadeOut(VGroup(waves, binary, label, at_c)), run_time=0.6)
    ts = np.linspace(0.0, 1.06, 1600)
    h, _ = pm.chirp(ts)
    width, amp = 11.0, 0.9
    pts = [np.array([-width / 2 + width * (s / ts[-1]), 1.4 + amp * y / np.max(np.abs(h)), 0]) for s, y in zip(ts, h)]
    trace = VMobject(stroke_color=cfg.LIGHT, stroke_width=3).set_points_as_corners(pts)
    shape = txt("signal shape, computed", cfg.FONT["tiny"], cfg.MUTED).move_to(LEFT * 4.4 + UP * 2.9)
    scene.play(Create(trace, rate_func=linear), FadeIn(shape), run_time=2.6)
    detected, announced = pm.LIGO_DATE, pm.LIGO_ANNOUNCED
    chips = VGroup(chip(f"{detected[1]} {detected[0]} {detected[2]}", cfg.GOLD, cfg.FONT["body"]),
                   chip(f"> {int(pm.GW150914_DISTANCE_BLY)} billion light-years", cfg.WHITE, cfg.FONT["small"]),
                   chip(f"announced {announced[1]} {announced[0]} {announced[2]}", cfg.MUTED, cfg.FONT["small"]))
    chips.arrange(DOWN, buff=0.35).move_to(DOWN * 1.6)
    for c in chips:
        scene.play(FadeIn(c, shift=UP * 0.1), run_time=0.7)
        scene.wait(2.6)
    play_in(scene, t, 2, Indicate(trace, color=cfg.WHITE, scale_factor=1.0), run_time=1.0)

    # --- 2. Stretch one way, squeeze the other ----------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(trace, shape, chips)), run_time=0.6)
    phase = Knob(0.0)
    angles = np.linspace(0, 2 * PI, 20, endpoint=False)
    ring = always_redraw(lambda: VGroup(*[glow_dot(np.array([x, y - 0.2, 0]), cfg.GEOMETRY, 0.09)
                                          for x, y in pm.plus_ring(angles, 0.45, phase.value, 2.0)]))
    ghost = DashedVMobject(Circle(radius=2.0, stroke_color=cfg.MUTED, stroke_width=2).move_to(DOWN * 0.2), num_dashes=40)
    free = txt("freely falling test masses", cfg.FONT["small"], cfg.GEOMETRY).move_to(DOWN * 3.2)
    note = txt("exaggerated", cfg.FONT["tiny"], cfg.MUTED).move_to(RIGHT * 5.4 + UP * 3.2)
    scene.play(FadeIn(ghost), FadeIn(free), FadeIn(note), run_time=0.6)
    scene.add(ring)
    play_in(scene, t, 3, phase.to(ring, 6 * PI, rate_func=linear), run_time=8.0)

    # --- 3. LIGO's arms --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    ring.clear_updaters()
    scene.play(FadeOut(VGroup(ring, ghost, free)), run_time=0.6)
    at = LEFT * 4.4 + DOWN * 2.4
    arm = 4.4
    ligo = interferometer(at=at, arm=arm)
    wobble = Knob(0.0)

    def mirrors():
        s = 0.18 * np.sin(wobble.value)
        mx = RoundedRectangle(width=0.16, height=0.7, corner_radius=0.05, stroke_width=0, fill_color=cfg.METAL,
                              fill_opacity=1).move_to(at + RIGHT * (arm + s))
        my = RoundedRectangle(width=0.7, height=0.16, corner_radius=0.05, stroke_width=0, fill_color=cfg.METAL,
                              fill_opacity=1).move_to(at + UP * (arm - s))
        return VGroup(Line(at, at + RIGHT * (arm + s), stroke_color=cfg.GOLD, stroke_width=4),
                      Line(at, at + UP * (arm - s), stroke_color=cfg.GOLD, stroke_width=4), mx, my)

    live_arms = always_redraw(mirrors)
    km = int(pm.LIGO_ARM / 1e3)
    tags = VGroup(txt(f"{km} km", cfg.FONT["small"], cfg.MEASURE).next_to(ligo.arm_x, DOWN, buff=0.4),
                  txt(f"{km} km", cfg.FONT["small"], cfg.MEASURE).next_to(ligo.arm_y, LEFT, buff=0.4))
    scene.play(FadeIn(ligo.splitter), FadeIn(tags), run_time=0.6)
    scene.add(live_arms)
    change = eq(rf"\Delta L \approx {sci(pm.ligo_arm_change_m(), 0)}\ \text{{m}}", cfg.FONT["title"], cfg.WHITE)
    change.move_to(RIGHT * 3.2 + UP * 1.2)
    fit_width(change, 6.4)
    proton = txt("a few thousandths of a proton's width", cfg.FONT["small"], cfg.CORAL).next_to(change, DOWN, buff=0.45)
    fit_width(proton, 6.6)
    scene.play(wobble.to(live_arms, 4 * PI, rate_func=linear), FadeIn(change), run_time=3.2)
    play_in(scene, t, 4, wobble.to(live_arms, 6 * PI, rate_func=linear), FadeIn(proton), run_time=2.4)

    # --- 4. Geometry is alive --------------------------------------------------------------------------------
    beat(scene, t, 4)
    live_arms.clear_updaters()
    scene.play(FadeOut(VGroup(ligo.splitter, live_arms, tags, change, proton, note)), run_time=0.6)
    alive = txt("spacetime's geometry is alive", cfg.FONT["title"], cfg.GEOMETRY).move_to(UP * 1.2)
    fit_width(alive, 12.4)
    scene.play(FadeIn(alive, scale=1.04), run_time=1.0)
    verbs = VGroup(*[chip(w, c, cfg.FONT["body"]) for w, c in (("evolves", cfg.SPACETIME), ("oscillates", cfg.GEOMETRY),
                                                                ("carries energy", cfg.ENERGY))]).arrange(RIGHT, buff=0.5)
    verbs.move_to(DOWN * 0.8)
    scene.play(LaggedStart(*[FadeIn(v, shift=UP * 0.15) for v in verbs], lag_ratio=0.3), run_time=1.6)
    finish(scene, t, fill=lambda s: [Indicate(alive, color=cfg.WHITE, scale_factor=1.02, run_time=s)])
