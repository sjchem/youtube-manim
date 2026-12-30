"""Scene 01 — Dust that wouldn't fall. The Sun sets on a computed lunar plain where a
Surveyor lander stands. The ground goes dark, and a thin line of light stays on the
horizon. The camera flies toward it, among floating grains; sunlight strikes them,
electrons fly off and plus signs appear. Then one grain fills the frame: faint light
washes over it, a ring counts the months an electron should wait, and before the
count can begin the electron is gone. The question is left hanging over the grain.
"""

from manim_scenes.moon_props import *

VIOLET = rgb_hex(pm.VIOLET.nm)


class Scene01Dust(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "01")
    clock = Clock(scene)

    # --- 0. sunset on the Moon ---------------------------------------------------------------------------------------------
    shot = MoonShot(scene, presence=0.0, x=11.0, z=1.5, above=1.0, day=1.0, dusk=0.35, glow=0.0, lift=-0.10)
    robot = lander([-4.9, -3.55, 0], zoom=1.35, yaw=0.45)
    shade = Rectangle(width=FULL, height=10, stroke_width=0, fill_color="#03050A", fill_opacity=0.0)
    robot.presence = 0.0
    scene.add(robot)
    scene.play(shot.fade_to(1.0), robot.fade(robot, 1.0), run_time=1.0)
    scene.play(*shot.move(z=2.3), *robot.turn(yaw=0.36), run_time=3.0, rate_func=linear)
    where = VGroup(psi_note("Surveyor 7 · January 1968"), txt("illustration", cfg.FONT["small"], cfg.MUTED))
    where.arrange(DOWN, buff=0.11, aligned_edge=RIGHT).move_to([4.35, 3.30, 0])
    scene.play(FadeIn(where), *shot.move(z=2.5), run_time=0.8, rate_func=linear)
    scene.play(*shot.move(day=0.0, dusk=0.85, z=3.6), robot.fade(robot, 0.62), *robot.turn(yaw=0.24), run_time=4.2, rate_func=smooth)
    play_in(scene, t, 1, FadeOut(where), *shot.move(z=3.9), run_time=1.0, rate_func=linear)

    # --- 1. a line of light ----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(*shot.move(glow=1.0, z=4.6), run_time=2.2, rate_func=smooth)
    play_in(scene, t, 2, *shot.move(z=5.6, lift=-0.03), robot.glide([-5.3, -4.1, 0]), run_time=4.6, rate_func=smooth)

    # --- 2. floating dust ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    amount = Knob(0.0)
    haze = ghost(scene, shot.dust(clock, count=420, near=3.4, far=30, amount=amount))
    haze.alpha = 1.0
    scene.play(robot.glide([-8.6, -5.4, 0]), robot.zoom_to(1.9), robot.fade(robot, 0.0, rate_func=late(0.5)),
               *shot.move(z=7.2, above=0.55, lift=0.0), amount.to(haze, 0.6), run_time=3.2, rate_func=smooth)
    scene.remove(robot)
    play_in(scene, t, 3, *shot.move(z=8.2), amount.to(haze, 1.0), run_time=4.0, rate_func=linear)

    # --- 3. light knocks electrons out ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    lit, off, plus = Knob(0.0), Knob(0.0), Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 5)
    n = 13
    spots = np.column_stack([np.linspace(-6.6, 6.6, n) + rng.uniform(-0.35, 0.35, n), rng.uniform(-2.4, 1.0, n), np.zeros(n)])
    size = rng.uniform(0.10, 0.24, n)
    phase = rng.uniform(0, 1, n)
    away = mu.unit([1.0, -0.14, 0.0])
    grow = Knob(0.0)
    where = lambda: spots + np.column_stack([0.10 * np.sin(0.5 * clock() + 6 * phase), 0.12 * np.sin(0.7 * clock() + 9 * phase) + 0.5 * plus() * (phase - 0.2), 0 * phase])

    def grains() -> VGroup:
        return VGroup(*[_pebble(p, s * grow(), k) for k, (p, s) in enumerate(zip(where(), size))])

    def rays() -> VGroup:
        out = VGroup()
        for k, p in enumerate(where()):
            u = (0.55 * clock() + phase[k]) % 1.0
            if u < 0.62 and lit() > phase[k] * 0.8:
                out.add(_wavelet(p - away * (0.15 + 5.2 * (0.62 - u)), away, cfg.UV))
        return out

    def freed() -> VGroup:
        out = []
        for k, p in enumerate(where()):
            u = (0.55 * clock() + phase[k]) % 1.0
            if u >= 0.62 and off() > phase[k] * 0.8:
                a = 0.7 + 2.0 * phase[k]
                out.append(p + 4.0 * (u - 0.62) * np.array([np.cos(a), np.sin(a), 0]))
        return glowing_dots(np.array(out), cfg.ELECTRON, 0.065) if out else VGroup()

    def signs() -> VGroup:
        return VGroup(*[_plus(p, 0.10 + 0.35 * s, plus()) for p, s in zip(where(), size)]) if plus() > 0.02 else VGroup()
    near, beams, electrons, marks = ghost(scene, grains, rays, freed, signs)
    for g in (near, beams, electrons, marks):
        g.alpha = 1.0
    scene.play(grow.to(near, 1.0), *shot.move(z=8.9), run_time=1.3)
    scene.play(lit.to(near, 1.0), *shot.move(z=9.4), run_time=1.4, rate_func=linear)
    word = chip("electrons", cfg.ELECTRON).move_to([0, 3.35, 0])
    scene.play(off.to(near, 1.0), FadeIn(word), *shot.move(z=9.9), run_time=1.6, rate_func=linear)
    cue(scene, t, beat_time(scene, 3) + 6.6)
    scene.play(plus.to(near, 0.8), *shot.move(z=10.6), run_time=1.6, rate_func=linear)
    play_in(scene, t, 4, plus.to(near, 1.6), FadeOut(word), *shot.move(z=11.7), run_time=4.0, rate_func=linear)

    # --- 4. one grain, one electron ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    grain = Grain(scene, clock, at=[-2.3, -0.1, 0], size=0.5, presence=0.0, power=0.0, rate=0.09)
    scene.bring_to_front(near, marks)
    scene.play(grain.fade_to(1.0, rate_func=early(0.3)), grain.tween(grain, "size", 6.4), grain.tween(grain, "power", 0.85),
               near.fade_to(0.0), beams.fade_to(0.0), electrons.fade_to(0.0), marks.fade_to(0.0), haze.fade_to(0.0, rate_func=early(0.5)),
               *shot.move(glow=0.25, dusk=0.35, z=13.0), run_time=2.2, rate_func=smooth)
    scene.remove(near, beams, electrons, marks, haze)
    home = np.array([-0.35, 1.05, 0.0])
    bob = lambda: home + np.array([0.05 * np.sin(1.7 * clock()), 0.05 * np.sin(2.3 * clock() + 1), 0])
    flight = Knob(0.0)
    way = mu.unit([0.95, 0.62, 0.0])
    pos = lambda: bob() + way * 11.0 * flight() ** 1.15
    tail = lambda: bob() + way * 11.0 * max(flight() - 0.20, 0.0) ** 1.15
    one = ghost(scene, lambda: VGroup(*( [polyline([tail(), pos()], cfg.ELECTRON, 12, 0.25), polyline([tail(), pos()], cfg.ELECTRON, 4)] if flight() > 0.01 else []),
                                      dots([pos()], cfg.ELECTRON, 0.42, 0.14), dots([pos()], cfg.ELECTRON, 0.24, 0.30), dots([pos()], mu.mix(cfg.ELECTRON, cfg.WHITE, 0.5), 0.13)))
    scene.play(one.fade_to(1.0), run_time=0.7)
    dim = Knob(0.0)
    wash = ghost(scene, lambda: _faint_wave(clock(), grain.at + [0.0, 0.0, 0], dim()))
    wash.alpha = 1.0
    scene.play(dim.to(wash, 1.0), run_time=1.2)
    label = chip("the old model predicts a wait", cfg.WAVE).move_to([4.35, -2.55, 0])
    turn = Knob(0.0)
    dial = ghost(scene, waiting_ring([4.6, 0.35, 0], 1.55, turn))
    cue(scene, t, beat_time(scene, 4) + 6.6)
    scene.play(dial.fade_to(1.0), FadeIn(label), run_time=0.8)
    play_in(scene, t, 5, turn.to(dial, 0.055, rate_func=linear), run_time=6.0)

    # --- 5. gone -----------------------------------------------------------------------------------------------------------------------------------
    flash = Circle(radius=0.14, stroke_color=cfg.WHITE, stroke_width=6).move_to(bob())
    beat(scene, t, 5)
    scene.play(flight.to(one, 1.0, rate_func=linear), flash.animate(rate_func=early(0.55)).scale(9).set_stroke(opacity=0),
               FadeOut(label, rate_func=early(0.4)), run_time=1.15)
    scene.remove(flash, one)
    scene.play(turn.to(dial, 0.0), run_time=0.5)
    play_in(scene, t, 6, grain.tween(grain, "size", 6.7), dial.fade_to(0.0), run_time=1.3)

    # --- 6. why? ----------------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    why = VGroup(txt("Why didn't it", cfg.FONT["title"], cfg.WHITE), txt("have to wait?", cfg.FONT["title"], cfg.WHITE)).arrange(DOWN, buff=0.18).move_to([4.3, 0.45, 0])
    scene.play(FadeIn(why, shift=UP * 0.12), dim.to(wash, 0.55), run_time=0.9)
    finish(scene, t, fill=lambda s: [grain.tween(grain, "size", 7.3, rate_func=linear), dim.to(wash, 0.15, rate_func=linear), *shot.move(z=14.4, rate_func=linear)])


def _pebble(at, r: float, k: int) -> VGroup:
    """A small rough grain: an uneven outline, lit from the upper left."""
    if r < 0.01:
        return VGroup()
    rng = np.random.default_rng(cfg.SEED + 300 + k)
    a = np.linspace(0, 2 * np.pi, 11, endpoint=False)
    shape = (1 + rng.uniform(-0.22, 0.22, 11))[:, None] * np.column_stack([np.cos(a), np.sin(a), 0 * a])
    out = VGroup()
    for scale, shift, tone in ((1.0, 0.0, 0.34), (0.78, 0.14, 0.68), (0.45, 0.30, 0.98)):
        pts = np.asarray(at) + r * (shape * scale + np.array([-shift, shift, 0]))
        out.add(VMobject(stroke_width=0, fill_color=mu.shade(cfg.DUST, tone), fill_opacity=1).set_points_smoothly([*pts, pts[0]]))
    return out


def _plus(at, reach: float, alpha: float) -> VGroup:
    at = np.asarray(at) + np.array([reach + 0.12, reach + 0.08, 0])
    a = min(alpha, 1.0)
    return VGroup(*[Line(at - d * 0.11, at + d * 0.11, stroke_color=cfg.GOLD, stroke_width=5, stroke_opacity=a) for d in (RIGHT, UP)])


def _wavelet(head, way, color: str, length: float = 0.75, amp: float = 0.11) -> VGroup:
    """A short packet of light with its head at ``head``."""
    s = np.linspace(0, 1, 34)
    side = np.array([-way[1], way[0], 0.0])
    pts = np.asarray(head) - way * (s * length)[:, None] + side * (amp * np.sin(np.pi * s) * np.sin(6 * np.pi * s))[:, None]
    return VGroup(polyline(pts, color, 11, 0.16), polyline(pts, mu.mix(color, cfg.WHITE, 0.3), 3.4))


def _faint_wave(t: float, at, strength: float) -> VGroup:
    """Smooth, faint violet ripples rolling in from the upper left over the grain."""
    out = VGroup()
    if strength < 0.02:
        return out
    way = mu.unit([1.0, -0.62, 0.0])
    side = np.array([-way[1], way[0], 0.0])
    b = np.linspace(-3.0, 3.0, 24)
    for k in range(9):
        u = ((0.32 * t + k / 9) % 1.0)
        centre = np.asarray(at) - way * (6.4 * (1 - u) - 1.4)
        fade = np.sin(np.pi * u) ** 0.8 * strength
        pts = centre + side * b[:, None] - way * (0.045 * b ** 2)[:, None]
        out.add(polyline(pts, cfg.UV, 9, 0.07 * fade), polyline(pts, cfg.UV, 2.6, 0.55 * fade))
    return out
