"""Scene 04 — The crack in the spark. Hertz's portrait, then his bench in 3D: a big
spark between two brass balls, and across the table a broken ring of wire with a
tiny spark of its own. Rose wavefronts cross the gap: light is a wave, case closed.
A dark box comes down over the ring and the small spark weakens. A sheet of glass
stops the pale violet ultraviolet; a sheet of quartz lets it through. The camera
goes into the ring's gap, where ultraviolet knocks electrons out of the brass. Last,
his portrait again, beside a smooth wave with a crack running through it.
"""

from manim_scenes.moon_props import *

BIG = np.array([-4.55, 0.3, 0.0])
RING = np.array([4.3, 0.3, 0.0])
GAP = RING + LEFT * 1.25
PANE_X = 0.15
INSULATOR = "#52738F"


class Scene04Spark(Scene):
    def construct(self) -> None:
        play_scene(self)


def fronts(stage: Stage, t: float, color: str, stop: float, phase: float = 0.0, width: float = 3.8, speed: float = 2.4, tall: float = 1.4) -> VGroup:
    """Sections of the spreading wavefronts, projected with the bench."""
    out, span = VGroup(), 7.4
    for k in range(6):
        r = ((t * speed + phase + k * span / 6) % span) + 0.5
        if BIG[0] + r > stop:
            continue
        fade = min((r - 0.5) / 0.6, 1.0) * max(1 - r / (span + 1.2), 0.15)
        half = min(0.42, tall / r)
        a = np.linspace(-half, half, 35)
        screen = stage.project(BIG + r * np.column_stack([np.cos(a), np.sin(a), 0 * a]))[0]
        out.add(polyline(screen, color, width * 3.2, 0.14 * fade), polyline(screen, color, width, 0.85 * fade))
    return out


def bench() -> Stage:
    stage = Stage(at=[0, 0.25, 0], zoom=1.04, yaw=0.25, pitch=0.31, distance=24)
    stage.add_body(Block((0, -1.88, 0), (11.8, 0.29, 2.85), "#283D50", edge="#47637A"))
    for x in (BIG[0], RING[0]):
        stage.add_body(Drum((x, -1.64, 0), 0.55, 0.095, INSULATOR, axis=UP))
    stage.add_body(Drum((BIG[0], -0.99, 0), 0.115, 0.57, cfg.BRASS, axis=UP))
    stage.add_body(Drum((BIG[0] - 0.62, -0.13, -0.38), 0.13, 1.60, INSULATOR, axis=UP))
    span = np.array([0.62, 0, 0.38])
    stage.add_body(Drum((BIG[0] - 0.31, 1.40, -0.19), 0.085, np.linalg.norm(span) / 2, cfg.BRASS, axis=span))
    stage.add_body(Drum((BIG[0], 1.25, 0), 0.09, 0.19, cfg.BRASS, axis=UP))
    for sign in (-1, 1):
        stage.add_body(Ball(BIG + sign * UP * 0.55, 0.29, cfg.BRASS, layers=18))
    stage.add_body(Drum((RING[0], -1.29, 0), 0.10, 0.31, INSULATOR, axis=UP))
    a = np.linspace(np.pi + 0.14, 3 * np.pi - 0.14, 85)
    loop = RING + 1.25 * np.column_stack([np.cos(a), np.sin(a), 0 * a])
    stage.add_body(Curve(loop, "#744E2F", width=10, glow=False))
    stage.add_body(Curve(loop, cfg.BRASS, width=4.4, glow=False, bias=0.015))
    for end in (loop[0], loop[-1]):
        stage.add_body(Ball(end, 0.12, cfg.BRASS, layers=14))
    return stage


def cracked_wave(t: float, crack: float, x0: float = -2.2, x1: float = 7.2, at: float = 2.9) -> VGroup:
    """A smooth rose wave; as ``crack`` goes 0 → 1 a jagged break opens through it."""
    xs = np.linspace(x0, x1, 240)
    fade = np.clip((xs - x0) / 1.2, 0, 1) * np.clip((x1 - xs) / 1.2, 0, 1)
    ys = 0.3 + 0.95 * fade * np.sin(1.9 * (xs - 1.3 * t)) - 0.30 * crack * (xs > at)
    out, gap = VGroup(), 0.10 * crack
    for part in (xs <= at - gap, xs > at + gap):
        pts = np.column_stack([xs[part], ys[part], 0 * xs[part]])
        out.add(polyline(pts, cfg.WAVE, 22, 0.13), polyline(pts, cfg.WAVE, 6.5))
    if crack > 0.02:
        rng = np.random.default_rng(cfg.SEED + 404)
        s = np.linspace(-1, 1, 15)
        zig = np.column_stack([at + 0.20 * rng.uniform(-1, 1, 15), 0.2 + 2.5 * crack * s, 0 * s])
        out.add(polyline(zig, cfg.GOLD, 26, 0.14 * crack), polyline(zig, cfg.GOLD, 12, 0.25 * crack), polyline(zig, "#FFF4D6", 4.5, crack))
    return out


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04")
    clock = Clock(scene)

    # --- 0. Hertz, and two sparks ------------------------------------------------------------------------------------------------
    face = portrait("hertz", "Heinrich Hertz", "1887", 3.9, [0, 0.1, 0])
    cue(scene, t, 0.3)
    scene.play(FadeIn(face, scale=0.94), run_time=1.1)
    scene.play(face.animate(rate_func=linear).scale(1.05), run_time=5.0)
    scene.play(FadeOut(face), run_time=0.5)
    parts = bench()
    parts.yaw = 0.62
    p = parts.screen_point
    big, small, over = Knob(0.0), Knob(0.0), Knob(0.0)
    tick = lambda: int(clock() * 13)

    def fire() -> VGroup:
        out = VGroup()
        if big() > 0.03:
            k = parts.zoom / 1.04
            out.add(spark(p(BIG + UP * 0.27), p(BIG + DOWN * 0.27), tick(), cfg.GOLD, jitter=0.24 * k, width=6.0),
                    halo((0.75 + 0.12 * np.sin(31 * clock())) * k, cfg.GOLD, 6, 0.16).move_to(p(BIG)))
        if small() > 0.03 and (small() > 0.6 or tick() % 3 == 0):
            k = parts.zoom / 1.04
            out.add(halo((0.22 + 0.55 * small()) * k ** 0.4, cfg.UV, 12 if k > 2 else 6, (0.10 + 0.14 * small()) / k ** 0.5).move_to(p(GAP)),
                    spark(p(GAP + UP * 0.10), p(GAP + DOWN * 0.10), tick(), strands=2, jitter=0.12 * small() * k, width=(1.4 + 3.6 * small()) * k ** 0.5, seed=5))
        return out
    flames = ghost(scene, fire)
    flames.alpha = 1.0
    show(scene, parts, 0.7)
    scene.bring_to_front(flames)
    scene.play(big.to(flames, 1.0, rate_func=early(0.2)), *parts.turn(yaw=0.30), run_time=1.9)
    cue(scene, t, 11.6)
    scene.play(small.to(flames, 1.0, rate_func=early(0.3)), *parts.turn(yaw=0.18), run_time=2.2)
    play_in(scene, t, 1, parts.zoom_to(1.10), run_time=2.6)

    # --- 1. radio waves -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    radio = ghost(scene, lambda: fronts(parts, clock(), cfg.WAVE, GAP[0] - 0.1, width=5.5, speed=2.0, tall=2.1))
    scene.play(radio.fade_to(1.0), parts.zoom_to(1.04), run_time=0.8)
    name = chip("radio waves", cfg.WAVE).move_to([0, 3.35, 0])
    cue(scene, t, beat_time(scene, 1) + 2.6)
    scene.play(FadeIn(name), run_time=0.5)
    cue(scene, t, beat_time(scene, 1) + 7.4)
    wave = result_label("light is a wave", cfg.WAVE).move_to([0, 3.35, 0])
    scene.play(FadeOut(name), run_time=0.3)
    scene.play(FadeIn(wave, scale=1.25), run_time=0.5)
    play_in(scene, t, 2, wave.animate(rate_func=there_and_back).scale(1.08), run_time=1.2)

    # --- 2. a dark box ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    drop = Knob(0.0)
    box = parts.add_body(Block(lambda: RING + np.array([0.0, 0.05 + 3.6 * (1 - drop()), 0]), (3.3, 3.2, 2.2), "#1B2433", opacity=0.62, edge="#8FA6B8"))
    box.bias = 5.0
    box.keep_in_frame = False                     # it comes down from above
    hidden(box)
    scene.play(FadeOut(wave), radio.fade_to(0.0), run_time=0.5)
    cue(scene, t, beat_time(scene, 2) + 1.8)
    scene.play(parts.fade(box, 1.0, rate_func=early(0.4)), drop.to(parts, 1.0), run_time=1.9)
    cue(scene, t, beat_time(scene, 2) + 6.0)
    play_in(scene, t, 3, small.to(flames, 0.28), run_time=1.0)

    # --- 3. glass and quartz ---------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(drop.to(parts, 0.0), parts.fade(box, 0.0, rate_func=late(0.5)), small.to(flames, 1.0), run_time=1.1)
    inserted, clearness = Knob(0.0), Knob(0.0)
    foot = parts.add_body(Block((PANE_X, -1.59, 0), (0.34, 0.29, 2.30), "#425C70"))
    pane = parts.add_body(Block(lambda: [PANE_X, 0.16 + 2.4 * (1 - inserted()), 0], (0.19, 3.22, 2.24), "#6DB8D9", opacity=0.26, edge=cfg.ICE_BLUE))
    quartz = parts.add_body(Block(lambda: [PANE_X, 0.16 + 2.4 * (1 - clearness()), 0], (0.19, 3.22, 2.24), "#E9E4FF", opacity=0.16, edge=cfg.WHITE))
    pane.keep_in_frame = quartz.keep_in_frame = False
    hidden(foot, pane, quartz)
    stop = lambda: PANE_X - 0.1 if inserted() > 0.7 else GAP[0] - 0.1
    gold, violet = ghost(scene, lambda: fronts(parts, clock(), cfg.GOLD, GAP[0] - 0.1, 0.55, 2.8), lambda: fronts(parts, clock(), cfg.UV, stop(), 0.0, 4.4))
    scene.play(gold.fade_to(0.55), violet.fade_to(1.0), parts.fade(foot, 1.0), run_time=0.6)
    glass_name = txt("glass", cfg.FONT["body"], cfg.ICE_BLUE).move_to([0.1, -3.3, 0])
    scene.play(parts.fade(pane, 1.0, rate_func=early(0.4)), inserted.to(parts, 1.0), FadeIn(glass_name), run_time=0.9)
    scene.play(small.to(flames, 0.25), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 5.3)
    quartz_name = txt("quartz", cfg.FONT["body"], cfg.WHITE).move_to([0.1, -3.3, 0])
    scene.play(inserted.to(parts, 0.0), parts.fade(pane, 0.0, rate_func=late(0.5)), FadeOut(glass_name), run_time=0.7)
    scene.play(parts.fade(quartz, 1.0, rate_func=early(0.4)), clearness.to(parts, 1.0), small.to(flames, 1.0, rate_func=late(0.4)), FadeIn(quartz_name), run_time=0.9)
    uv = result_label("ultraviolet", cfg.UV).move_to([0, 3.35, 0])
    cue(scene, t, beat_time(scene, 3) + 8.2)
    scene.play(FadeIn(uv, shift=UP * 0.1), run_time=0.6)
    # and once more: glass stops it, quartz lets it through
    cue(scene, t, beat_time(scene, 3) + 10.3)
    scene.play(FadeOut(quartz_name), run_time=0.25)
    scene.play(clearness.to(parts, 0.0), parts.fade(quartz, 0.0, rate_func=late(0.5)), inserted.to(parts, 1.0), parts.fade(pane, 1.0, rate_func=early(0.4)),
               FadeIn(glass_name, rate_func=late(0.5)), small.to(flames, 0.25, rate_func=late(0.3)), run_time=1.0)
    cue(scene, t, beat_time(scene, 3) + 13.0)
    scene.play(FadeOut(glass_name), run_time=0.25)
    play_in(scene, t, 4, inserted.to(parts, 0.0), parts.fade(pane, 0.0, rate_func=late(0.5)), clearness.to(parts, 1.0), parts.fade(quartz, 1.0, rate_func=early(0.4)),
            FadeIn(quartz_name, rate_func=late(0.5)), small.to(flames, 1.0, rate_func=late(0.3)), run_time=1.0)

    # --- 4. inside the gap ------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    zoomed = 5.2
    for body in parts.bodies:
        body.keep_in_frame = False                # the camera goes inside the ring
    target = np.array([1.4, 0.0, 0]) - (p(GAP) - parts.center_point()) * zoomed / parts.zoom
    scene.play(FadeOut(uv), FadeOut(quartz_name), gold.fade_to(0.0), violet.fade_to(0.0, rate_func=early(0.4)), *[parts.fade(b, 0.0, rate_func=early(0.4)) for b in (foot, quartz)],
               parts.zoom_to(zoomed), parts.glide(target), small.to(flames, 0.75), big.to(flames, 0.0), run_time=1.9)
    phase = np.arange(10) * 0.6180339887 % 1
    rng = np.random.default_rng(cfg.SEED + 41)
    aim = np.column_stack([rng.uniform(-0.09, 0.09, 10), np.where(np.arange(10) % 2, 0.165, -0.165), 0.10 + 0 * phase])
    way = RIGHT

    def rays() -> np.ndarray:
        s = (0.45 * clock() + phase) % 1.0
        at = GAP + aim - way * 1.6 * (1 - s / 0.6)[:, None]
        return at[(s < 0.6)]

    def freed() -> np.ndarray:
        s = ((0.45 * clock() + phase) % 1.0 - 0.6) / 0.4
        on = s > 0
        d = np.column_stack([0.25 * rng_side, -np.sign(aim[:, 1]) * 0.30, 0 * phase])
        return (GAP + aim + d * s[:, None])[on]
    rng_side = rng.uniform(-1, 1, 10)
    hit = parts.add_body(Packets(rays, way, cfg.UV, length=0.20, amp=0.035, width=4.5))
    off = parts.add_body(GlowDots(freed, radius=0.030))
    hidden(hit, off)
    scene.play(parts.fade(hit, 1.0), parts.fade(off, 1.0), run_time=0.6)
    a, b = chip("ultraviolet in", cfg.UV).move_to([-5.0, 2.7, 0]), chip("electrons out", cfg.ELECTRON).move_to([5.2, 2.7, 0])
    scene.play(FadeIn(a), FadeIn(b), run_time=0.5)
    play_in(scene, t, 5, *parts.turn(yaw=0.02), run_time=5.0)

    # --- 5. the crack -------------------------------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    clear(scene, clock.motor, run_time=0.6)
    again = portrait("hertz", "Heinrich Hertz", "1857 – 1894", 3.3, [-5.0, 0.1, 0])
    crack = Knob(0.0)
    line = ghost(scene, lambda: cracked_wave(clock(), crack()))
    scene.play(FadeIn(again), line.fade_to(1.0), run_time=0.9)
    cue(scene, t, beat_time(scene, 5) + 8.6)
    scene.play(crack.to(line, 1.0, rate_func=rush_into), run_time=1.0)
    finish(scene, t, fill=lambda s: [again.animate(rate_func=linear).scale(1.03), crack.to(line, 1.12, rate_func=there_and_back)])
