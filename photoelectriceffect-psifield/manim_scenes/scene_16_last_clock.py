"""Scene 16 — The last clock. A crystal of tungsten in extreme slow motion: a flash, and
an electron leaves after about forty attoseconds. On a ruler of time that measurement
and the wave's half a year stand at opposite ends. Then the Moon once more: the line of
light on the horizon, one grain of dust, one electron, one photon. It leaves. The last
line stays over the horizon, and the closing card follows.
"""

from manim_scenes.moon_props import *

C = pm.CLOCK
TUNGSTEN = "#9FB0C0"


class Scene16LastClock(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "16")
    clock = Clock(scene)

    # --- 0. tungsten --------------------------------------------------------------------------------------------------------------------
    go = Knob(0.0)                      # 0..0.4 the flash falls, then the electron leaves
    stage = Stage(at=[-2.6, -0.35, 0], zoom=1.35, yaw=0.65, pitch=0.38, distance=20, sway=0.05)
    glow = lambda: float(np.exp(-((go() - 0.42) / 0.09) ** 2))
    stage.add_body(Atoms(slab(8, 3, 7, 0.5), TUNGSTEN, 0.24, light=lambda: (cfg.UV, 0.95 * glow(), (0, 0, 0), 1.7)))
    src, hit = np.array([-1.5, 4.0, 0.3]), np.array([0.0, 0.25, 0.0])
    off, gone = np.array([0.35, 1.0, 0.2]), np.zeros((0, 3))
    stage.add_body(Packets(lambda: (src + (hit - src) * go() / 0.4)[None] if 0.01 < go() < 0.4 else gone, mu.unit(hit - src), cfg.UV, length=0.9, amp=0.18, width=5.5))
    stage.add_body(GlowDots(lambda: (hit + off * 6.2 * (go() - 0.42))[None] if 0.42 <= go() < 0.99 else gone, radius=0.16))
    show(scene, stage, 0.8)
    head = VGroup(txt(str(pm.HISTORY.tungsten), cfg.FONT["title"], cfg.GOLD), txt("tungsten", cfg.FONT["body"], TUNGSTEN)).arrange(DOWN, buff=0.18).move_to([4.2, 2.5, 0])
    cue(scene, t, 1.6)
    scene.play(FadeIn(head), go.to(stage, 1.0, rate_func=linear), run_time=3.0)
    n = fx(C.atto * 1e18)
    value = VGroup(txt("about", cfg.FONT["small"], cfg.MUTED), txt(n, 110, cfg.WHITE), txt("attoseconds", cfg.FONT["section"], cfg.WHITE)).arrange(DOWN, buff=0.16).move_to([4.2, -0.1, 0])
    cue(scene, t, 5.4)
    go.value = 0.0
    scene.play(FadeIn(value, shift=UP * 0.1, rate_func=early(0.3)), go.to(stage, 1.0, rate_func=linear), *stage.turn(yaw=0.45), run_time=3.2)
    unit = psi_note("1 attosecond = a billionth of a billionth of a second").scale(0.92).move_to([0, -3.45, 0])
    go.value = 0.0
    scene.play(FadeIn(unit, rate_func=early(0.3)), go.to(stage, 1.0, rate_func=linear), run_time=3.0)
    go.value = 0.0
    play_in(scene, t, 1, go.to(stage, 0.40, rate_func=linear), run_time=1.6)

    # --- 1. a moment, not half a year -------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    clear(scene, clock.motor, run_time=0.45)
    ruler = TimeRuler([0, -0.4, 0])
    scene.play(FadeIn(ruler.group), run_time=0.45)
    a = ruler.flag(C.atto, f"{n} attoseconds", cfg.ELECTRON, 1.3, side=0.9)
    b = ruler.flag(C.wave, "half a year", cfg.WAVE, 1.3, side=-0.6)
    scene.play(FadeIn(a, shift=DOWN * 0.3), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 2.9)
    scene.play(FadeIn(b, shift=DOWN * 0.3), run_time=0.5)
    runner = glow_dot(b.foot, cfg.WHITE, 0.17)
    play_in(scene, t, 2, runner.animate(rate_func=smooth).move_to(a.foot), run_time=2.4)

    # --- 2. the horizon, one more time ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    runner.clear_updaters()
    clear(scene, clock.motor, run_time=0.45)
    shot = MoonShot(scene, presence=0.0, x=11.0, z=1.5, above=1.0, day=0.0, dusk=0.8, glow=0.0, lift=-0.06)
    haze = ghost(scene, shot.dust(clock, count=420, near=3.4, far=30))
    scene.play(shot.fade_to(1.0), *shot.move(z=2.2, rate_func=linear), run_time=0.9)
    cue(scene, t, beat_time(scene, 2) + 2.0)
    scene.play(*shot.move(glow=1.0, z=4.2), haze.fade_to(1.0, rate_func=late(0.5)), run_time=2.4)
    scene.play(*shot.move(z=6.6, lift=0.0, above=0.7), run_time=1.6, rate_func=linear)
    grain = Grain(scene, clock, at=[-1.8, -0.1, 0], size=0.5, presence=0.0, power=0.0, rate=0.09)
    cue(scene, t, beat_time(scene, 2) + 6.6)
    scene.play(grain.fade_to(1.0, rate_func=early(0.3)), grain.tween(grain, "size", 6.0), grain.tween(grain, "power", 0.85), haze.fade_to(0.0, rate_func=early(0.5)),
               *shot.move(glow=0.35, dusk=0.4, z=8.4), run_time=1.8, rate_func=smooth)
    home = np.array([0.05, 1.05, 0.0])
    bob = lambda: home + np.array([0.05 * np.sin(1.7 * clock()), 0.05 * np.sin(2.3 * clock() + 1), 0])
    flight, catch = Knob(0.0), Knob(0.0)
    out = mu.unit([0.95, 0.62, 0.0])
    pos = lambda s: bob() + out * 11.0 * max(s, 0.0) ** 1.15
    one = ghost(scene, lambda: VGroup(*([polyline([pos(flight() - 0.2), pos(flight())], cfg.ELECTRON, 12, 0.25), polyline([pos(flight() - 0.2), pos(flight())], cfg.ELECTRON, 4)] if flight() > 0.01 else []),
                                      dots([pos(flight())], cfg.ELECTRON, 0.42, 0.14), dots([pos(flight())], cfg.ELECTRON, 0.24, 0.30), dots([pos(flight())], mu.mix(cfg.ELECTRON, cfg.WHITE, 0.5), 0.13)))
    start_ = np.array([-9.0, 3.4, 0])

    def packet() -> VGroup:
        u = catch()
        if not 0.01 < u < 0.995:
            return VGroup()
        head = start_ + (bob() - start_) * u
        way = mu.unit(bob() - start_)
        side = np.array([-way[1], way[0], 0])
        s = np.linspace(0, 1, 70)
        pts = head - way * (1.7 * s)[:, None] + side * (0.30 * np.sin(np.pi * s) * np.sin(8 * np.pi * s))[:, None]
        return VGroup(polyline(pts, cfg.UV, 20, 0.16), polyline(pts, cfg.UV, 10, 0.28), polyline(pts, mu.mix(cfg.UV, cfg.WHITE, 0.4), 5))
    photon = ghost(scene, packet)
    photon.alpha = 1.0
    scene.play(one.fade_to(1.0), run_time=0.5)
    left = time_left(scene, t, 3) - 0.8
    scene.play(catch.to(photon, 1.0, rate_func=linear), grain.tween(grain, "size", 6.3, rate_func=linear), run_time=max(min(left, 2.6), 0.8))
    flash = Circle(radius=0.14, stroke_color=cfg.WHITE, stroke_width=6).move_to(bob())
    play_in(scene, t, 3, flight.to(one, 1.0, rate_func=linear), flash.animate(rate_func=early(0.6)).scale(11).set_stroke(opacity=0), run_time=1.1)
    scene.remove(flash, one, photon)

    # --- 3. the last line -----------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(grain.tween(grain, "size", 1.0), grain.fade_to(0.0, rate_func=late(0.4)), haze.fade_to(1.0, rate_func=late(0.5)), *shot.move(glow=1.0, dusk=0.8, z=9.0), run_time=1.5)
    first = txt("It never left too early.", cfg.FONT["title"], cfg.WHITE).move_to([0, 2.75, 0])
    scene.play(FadeIn(first, shift=UP * 0.12), *shot.move(z=9.3, rate_func=linear), run_time=0.8)
    second = txt("We just had the wrong idea about light.", cfg.FONT["section"], cfg.GOLD).move_to([0, 1.65, 0])
    cue(scene, t, beat_time(scene, 3) + 3.2)
    scene.play(FadeIn(second, shift=UP * 0.12), *shot.move(z=9.7, rate_func=linear), run_time=0.8)
    play_in(scene, t, 4, *shot.move(z=11.4, rate_func=linear), run_time=3.8)

    # --- 4. goodbye -------------------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    card = subscribe_card()
    scene.play(FadeIn(card, scale=0.95), run_time=0.9)
    finish(scene, t, fill=lambda s: [card.animate(rate_func=linear).scale(1.03)])
