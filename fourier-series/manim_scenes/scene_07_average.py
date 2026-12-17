"""Scene 07 — Average away the rest. The three clocks turn as one tangled tip
(question on the right). The camera locks at 3 (teal viewfinder, chip): the
gold 3× clock now stands still, pointing right, while the indigo and coral
clocks spin. In one cycle, ``CHORD.samples`` = 24 white snapshot dots are
stamped where the tip is, at evenly spaced moments. Then one spinning clock
alone (right panel): its snapshots spread evenly round its circle, and when
the dots slide together to their average they meet at the centre (green). The
coral clock does the same: spinning clocks average to zero. Back to the
mixture: its 24 dots slide together and land exactly on the frozen clock's
tip, ``CHORD.lock(3)`` = 1/3 at angle 0 (gold arrow, boxed size and angle).
With the camera at 2 the new dots average to the centre: no 2× clock. "lock,
then average" names the method.
"""

from manim_scenes.lesson_flow import *

C = pm.CHORD
P = Plane([-3.0, -0.35, 0], 1.9)
RING_R = 3.15
Q = Plane([3.9, -0.25, 0], 1.35)       # the single-clock panel
SIDE_X = 3.9
PERIOD = 4.0
T0 = 0.06


class Scene07Average(Scene):
    def construct(self) -> None:
        play_scene(self)


def snapshot_times() -> np.ndarray:
    return np.arange(C.samples) / C.samples


def dots_at(plane: Plane, zs, color=cfg.SUM, radius: float = 0.075) -> VGroup:
    return VGroup(*[Dot(plane.p(z), radius=radius, fill_color=color, fill_opacity=0.95) for z in zs])


def merge(scene: Scene, dots: VGroup, plane: Plane, mean: complex, run_time: float = 1.6) -> VGroup:
    """All snapshot dots slide to their average; a green glow is left there."""
    target = plane.p(mean)
    scene.play(*[d.animate.move_to(target).set_fill(cfg.AVERAGE) for d in dots], run_time=run_time,
               rate_func=rate_functions.ease_in_out_cubic)
    mark = glow_dot(target, cfg.AVERAGE, 0.13)
    scene.play(FadeIn(mark, scale=1.6), FadeOut(dots), run_time=0.5)
    return mark


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "Average away the rest")
    clock = ValueTracker(T0)
    cam = {"m": 0}
    camera = lambda: TAU * cam["m"] * clock.get_value()

    # --- 0. one tangled tip -------------------------------------------------------------------------------------------
    chain_ = ClockChain(P, C.clocks, clock.get_value, camera=camera, arm_width=0.085)
    trail = Trail(P, lambda ts: pm.tip(C.clocks, ts), clock.get_value, cfg.SUM, start=T0, window=0.45, width=4)
    scene.add(trail, chain_)
    scene.play(FadeIn(chain_), run_time=0.6)
    ask = VGroup(txt("one moving tip.", cfg.FONT["body"], cfg.SUM),
                 txt("How do we read off", cfg.FONT["body"], cfg.WHITE),
                 txt("just one clock?", cfg.FONT["body"], cfg.GOLD)).arrange(DOWN, buff=0.22).move_to([SIDE_X, 0.3, 0])
    scene.play(clock.animate(rate_func=linear).set_value(1.0), FadeIn(ask[0]), run_time=PERIOD * (1 - T0))
    play_in(scene, t, 1, clock.animate(rate_func=linear).set_value(2.0), FadeIn(ask[1:], shift=UP * 0.1),
            run_time=PERIOD)

    # --- 1. lock at 3, take 24 snapshots -------------------------------------------------------------------------------
    beat(scene, t, 1)
    m_lock = C.harmonics[1]
    freeze(trail)
    clock.set_value(0.0)
    cam["m"] = m_lock
    view = CameraRing(P.centre, RING_R)
    tag = chip(f"camera locked at {fx(m_lock)}", cfg.CAMERA, cfg.FONT["small"]).move_to([P.centre[0], 3.15, 0])
    scene.play(FadeOut(trail), FadeOut(ask), FadeIn(view, scale=1.05), FadeIn(tag, shift=DOWN * 0.1), run_time=0.9)
    count_chip = chip(f"{fx(C.samples)} snapshots in one cycle", cfg.SUM, cfg.FONT["small"]).move_to([SIDE_X, 2.3, 0])
    scene.play(FadeIn(count_chip), run_time=0.5)
    times = snapshot_times()
    mix_z = pm.in_camera(pm.tip(C.clocks, times), times, m_lock)
    stamps = dots_at(P, mix_z)
    shown = live(VGroup(), lambda: VGroup(*[stamps[k].copy() for k in range(C.samples)
                                            if times[k] <= clock.get_value() + 1e-6]))
    flash = live(VGroup(), lambda: glow_dot(P.p(chain_.tip()), cfg.SUM, 0.1)
                 if min(abs(clock.get_value() * C.samples - np.round(clock.get_value() * C.samples)), 1) < 0.18 else VGroup())
    scene.add(shown, flash)
    play_in(scene, t, 2, clock.animate(rate_func=linear).set_value(1.0), run_time=6.5)
    freeze(shown, flash)
    scene.remove(flash)
    scene.remove(shown)
    scene.add(stamps)

    # --- 2. one spinning clock alone: its average is the centre ----------------------------------------------------------
    beat(scene, t, 2)
    scene.play(chain_.fade_to(0.18), stamps.animate.set_opacity(0.18), FadeOut(count_chip), run_time=0.6)

    def lone(index: int):
        n = C.harmonics[index]
        clock_ = C.clocks[index]
        zs = pm.in_camera(clock_.at(times), times, m_lock) / float(C.sizes[index])
        rim = Circle(radius=Q.unit, stroke_color=cfg.harmonic_color(n), stroke_width=3, stroke_opacity=0.6).move_to(Q.centre)
        hub = Dot(Q.centre, radius=0.05, fill_color=cfg.MUTED)
        title = txt(f"the {fx(n)}× clock alone", cfg.FONT["body"], cfg.harmonic_color(n)).move_to([SIDE_X, 2.3, 0])
        arrow = VecArrow(Q.centre, Q.p(zs[0]), cfg.harmonic_color(n), width=0.07)
        return SimpleNamespace(zs=zs, rim=rim, hub=hub, title=title, arrow=arrow, dots=dots_at(Q, zs, cfg.harmonic_color(n), 0.085))

    for index, upto in ((0, 3), (2, 4)):
        one = lone(index)
        scene.play(FadeIn(one.title), Create(one.rim), FadeIn(one.hub), FadeIn(one.arrow), run_time=0.6)
        scene.play(LaggedStart(*[FadeIn(d, scale=1.8) for d in one.dots], lag_ratio=0.12), run_time=2.0)
        scene.play(FadeOut(one.arrow), run_time=0.3)
        mean = complex(np.mean(one.zs))
        mark = merge(scene, one.dots, Q, mean, 1.4)
        zero = result_label("average: the centre", cfg.AVERAGE, cfg.FONT["body"]).move_to([SIDE_X, -2.3, 0])
        scene.play(FadeIn(zero, shift=UP * 0.1), run_time=0.5)
        if index == 0:
            beat(scene, t, 3)
            scene.play(*[FadeOut(m) for m in (one.title, one.rim, one.hub, mark, zero)], run_time=0.5)
        else:
            rule = txt("spinning clocks → 0", cfg.FONT["section"], cfg.AVERAGE).move_to([SIDE_X, -2.3, 0])
            scene.play(FadeTransform(zero, rule), run_time=0.6)
            spin_out = VGroup(one.title, one.rim, one.hub, mark, rule)
            beat(scene, t, upto)

    # --- 4. the mixture: only the frozen clock survives -------------------------------------------------------------------
    scene.play(FadeOut(spin_out), chain_.fade_to(1.0), stamps.animate.set_opacity(1.0), run_time=0.7)
    survivor = C.lock(m_lock)
    mark = merge(scene, stamps, P, survivor, 1.8)
    gold = VecArrow(P.p(0), P.p(survivor), cfg.harmonic_color(m_lock), width=0.09)
    scene.add(gold)
    scene.play(chain_.fade_to(0.25), gold.grow_in(), run_time=0.8)
    answer = VGroup(txt("lands on the frozen clock", cfg.FONT["body"], cfg.WHITE),
                    VGroup(txt("size", cfg.FONT["body"], cfg.MUTED),
                           eq(size_tex(abs(survivor)).replace(r"\tfrac", r"\frac"), cfg.FONT["section"],
                              cfg.harmonic_color(m_lock)),
                           txt("   angle", cfg.FONT["body"], cfg.MUTED),
                           txt(f"{fx(np.degrees(np.angle(survivor)))}°", cfg.FONT["section"], cfg.ANGLE))
                    .arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.35).move_to([SIDE_X, 0.3, 0])
    scene.play(FadeIn(answer[0], shift=UP * 0.1), run_time=0.6)
    scene.play(FadeIn(answer[1], shift=UP * 0.1), run_time=0.6)
    box = glow_frame(answer[1], cfg.RESULT, buff=0.22)
    play_in(scene, t, 5, Create(box), run_time=0.6)

    # --- 5. camera at 2: nothing there ---------------------------------------------------------------------------------
    beat(scene, t, 5)
    m_none = C.locks[1]
    scene.play(*[FadeOut(m) for m in (answer, box, gold, mark)], FadeTransform(
        tag, chip(f"camera at {fx(m_none)}", cfg.CAMERA, cfg.FONT["small"]).move_to(tag)), chain_.fade_to(1.0), run_time=0.7)
    cam["m"] = m_none
    clock.set_value(0.0)
    zs2 = pm.in_camera(pm.tip(C.clocks, times), times, m_none)
    dots2 = dots_at(P, zs2)
    shown2 = live(VGroup(), lambda: VGroup(*[dots2[k].copy() for k in range(C.samples)
                                             if times[k] <= clock.get_value() + 1e-6]))
    scene.add(shown2)
    scene.play(clock.animate(rate_func=linear).set_value(1.0), run_time=4.0)
    freeze(shown2)
    scene.remove(shown2)
    scene.add(dots2)
    mark2 = merge(scene, dots2, P, C.lock(m_none), 1.5)
    nothing = VGroup(txt("the centre:", cfg.FONT["body"], cfg.AVERAGE),
                     txt(f"no {fx(m_none)}× clock", cfg.FONT["body"], cfg.MISS)).arrange(DOWN, buff=0.2).move_to([SIDE_X, 0.9, 0])
    scene.play(FadeIn(nothing, shift=UP * 0.1), run_time=0.6)
    method = result_label("lock, then average", cfg.GOLD, cfg.FONT["section"]).move_to([SIDE_X, -1.4, 0])
    scene.play(FadeIn(method, shift=UP * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda left: [Indicate(method, color=cfg.GOLD, scale_factor=1.06)])
