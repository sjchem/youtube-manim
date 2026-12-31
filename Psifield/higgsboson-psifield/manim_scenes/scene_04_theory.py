"""Scene 04 — A beautiful theory with a hole. A yellow globe (the electric
force) and a coral one (the weak force) spiral together into one white globe.
Out of it come four identical messengers on a turning ring. Then nature
disagrees: the photon flies off to the horizon, and a W sits on a balance
against a heap of protons. A probability gauge fills past one hundred percent
and turns red. Portraits of 1964 appear, and beneath them empty space itself
begins to move: the violet ocean rises.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene04Theory(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "04")
    clock = Knob(0.0)

    # --- 0. Two forces, one disguise ------------------------------------------------------------------------------
    pair = Stage((0.0, 0.25, 0.0), zoom=1.1, yaw=-0.2, pitch=0.35, sway=0.04, distance=18)
    drive(pair, clock, 1.0)
    apart, turn = Knob(3.6), Knob(0.0)
    spot = lambda k: apart.value * np.array([np.cos(turn.value + k * PI), 0.0, np.sin(turn.value + k * PI)])  # noqa: E731
    globes = [Ball(lambda: spot(1), 0.85, cfg.PHOTON, layers=34), Ball(lambda: spot(0), 0.85, cfg.WEAK, layers=34)]
    halos = [Halo(g, c, reach=2.6, layers=14, peak=0.22) for g, c in zip(globes, (cfg.PHOTON, cfg.WEAK))]
    rng = np.random.default_rng(cfg.SEED + 4)
    way = rng.normal(size=(150, 3))
    way /= np.linalg.norm(way, axis=1, keepdims=True)
    phase = rng.random(150)
    sparks = [GlowDots(lambda k=k: spot(k) + way * (0.95 + 1.5 * ((phase + 0.35 * clock.value) % 1.0))[:, None], c, radius=0.03,
                       alpha=lambda: 1 - ((phase + 0.35 * clock.value) % 1.0)) for k, c in ((1, cfg.PHOTON), (0, cfg.WEAK))]
    one = Ball((0, 0, 0), 1.05, cfg.WHITE, layers=36)
    one_glow = Halo(one, cfg.WHITE, reach=2.8, layers=16, peak=0.2)
    hidden(one, one_glow)
    pair.add_body(*halos, *globes, *sparks, one_glow, one)
    show(scene, pair, 1.0)
    names = VGroup(tracked("electric", 32, cfg.PHOTON).move_to(LEFT * 4.0 + DOWN * 2.55),
                   tracked("weak", 32, cfg.WEAK).move_to(RIGHT * 4.0 + DOWN * 2.55))
    scene.play(FadeIn(names), run_time=0.6)
    scene.play(*pair.turn(yaw=0.0), run_time=5.4, rate_func=smooth)
    play_in(scene, t, 1, apart.to(pair, 0.0), turn.to(pair, 2 * PI), *[pair.fade(b, 0.0, rate_func=rate_functions.ease_in_expo) for b in (*globes, *halos, *sparks)],
            *[pair.fade(b, 1.0, rate_func=rate_functions.ease_in_quart) for b in (one, one_glow)],
            FadeOut(names, rate_func=lambda a: smooth(min(a / 0.3, 1.0))), run_time=3.4, rate_func=rate_functions.ease_in_quad)

    # --- 1. Four messengers -----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    spread, spin, size = Knob(0.0), Knob(0.0), 0.62
    family = (("γ", cfg.PHOTON), ("W⁺", cfg.WEAK), ("W⁻", cfg.WEAK), ("Z", cfg.WEAK))
    drive(pair, spin, 0.42)
    balls = []
    for k, (label, color) in enumerate(family):
        where = lambda k=k: 3.0 * spread.value * np.array([np.cos(spin.value + k * PI / 2), 0.0, np.sin(spin.value + k * PI / 2)])  # noqa: E731
        b = Ball(where, size, color, label, layers=30)
        g = Halo(b, color, reach=2.2, peak=0.2)
        hidden(b, g)
        balls.append((b, g))
        pair.add_body(g, b)
    a = np.linspace(0, 2 * np.pi, 120)
    orbit = Curve(lambda: 3.0 * max(spread.value, 1e-3) * np.column_stack([np.cos(a), 0 * a, np.sin(a)]), cfg.WHITE, width=2.2, opacity=0.45)
    orbit.presence = 0.0
    pair.add_body(orbit)
    scene.play(spread.to(pair, 1.0), pair.fade(orbit, 1.0), *[pair.fade(b, 1.0) for bg in balls for b in bg],
               pair.fade(one, 0.0), pair.fade(one_glow, 0.35), run_time=1.6, rate_func=smooth)
    play_in(scene, t, 2, *pair.turn(yaw=0.2, pitch=0.42), run_time=8.0, rate_func=smooth)

    # --- 2. One family, no mass -----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    promise = chip("in the theory, none of them has mass", cfg.GREEN).move_to(DOWN * 3.0)
    scene.play(FadeIn(promise, shift=UP * 0.1), run_time=0.7)
    play_in(scene, t, 3, pair.fade(one_glow, 0.9), *pair.turn(yaw=0.4), run_time=6.0, rate_func=smooth)

    # --- 3. Nature disagreed -----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    flight = Knob(0.0)
    photon, photon_glow = balls[0]
    here = photon.where().copy()
    photon.pos = lambda: here + flight.value * np.array([12.0, 3.4, -14.0])
    photon.keep_in_frame = False
    scene.play(FadeOut(promise), run_time=0.4)
    scene.play(flight.to(pair, 1.0), pair.fade(orbit, 0.0), pair.fade(one_glow, 0.0), run_time=2.2, rate_func=rate_functions.ease_in_quad)
    hide(scene, pair, 0.6)
    scale = Stage((0.0, 0.1, 0.0), zoom=1.12, yaw=-0.3, pitch=0.2, sway=0.04, distance=20)
    drive(scale, clock, 1.0)
    tilt = Knob(0.24)
    pivot = np.array([0.0, 1.75, 0.0])
    arm = lambda s: pivot + 2.9 * np.array([s * np.cos(tilt.value), s * np.sin(tilt.value), 0.0])  # noqa: E731
    pan = lambda s: arm(s) + [0, -2.35, 0]  # noqa: E731
    scale.add_body(Drum((0, -2.3, 0), 1.0, 0.12, cfg.STEEL, axis=(0, 1, 0), sectors=2, stripe=cfg.STEEL),
                   Tube(np.array([[0, -2.3, 0], pivot]), cfg.STEEL, width=12), Tube(lambda: np.array([arm(-1), arm(1)]), cfg.STEEL, width=11),
                   Ball(pivot, 0.16, cfg.GOLD, layers=12))
    for s in (-1, 1):
        scale.add_body(Drum(lambda s=s: pan(s), 1.12, 0.05, cfg.GOLD, axis=(0, 1, 0), sectors=2, stripe=cfg.GOLD))
        for q in (0.5, 2.6, 4.7):
            scale.add_body(Segment(lambda s=s: arm(s), lambda s=s, q=q: pan(s) + 1.08 * np.array([np.cos(q), 0, np.sin(q)]), cfg.MUTED, width=2, opacity=0.6))
    heavy = Ball(lambda: pan(-1) + [0, 0.78, 0], 0.72, cfg.WEAK, "W", layers=36)
    glow = Halo(heavy, cfg.WEAK, reach=2.1, peak=0.2)
    heavy.bias = glow.bias = 3
    count = int(round(pm.MASS_MEV["W"] / pm.MASS_MEV["proton"]))
    heap = heap_points(count, 0.155)
    fill = Knob(0.0)
    protons = Dots(lambda: (pan(1) + [0, 0.07, 0]) + heap[: max(1, int(round(fill.value * count)))], cfg.QUARK, radius=0.155)
    protons.bias = 3
    scale.add_body(glow, heavy, protons)
    show(scene, scale, 0.8)
    scene.play(fill.to(scale, 1.0, rate_func=linear), tilt.to(scale, 0.0, rate_func=rate_functions.ease_in_quint), *scale.turn(yaw=-0.05), run_time=5.0)
    equal = chip(f"1 W  ≈  {count} protons", cfg.WHITE).move_to(DOWN * 3.2)
    play_in(scene, t, 4, FadeIn(equal, shift=UP * 0.1), run_time=0.7)

    # --- 4. The equations break ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, scale, 0.5, FadeOut(equal))
    level, shake = Knob(0.0), Knob(0.0)
    gauge = Stage((0.0, 0.15, 0.0), zoom=1.05, yaw=-0.42, pitch=0.24, sway=0.04, distance=18)
    drive(gauge, clock, 1.0)
    top = 2.6
    wobble = lambda: shake.value * 0.05 * np.array([np.sin(41 * clock.value), 0, np.cos(37 * clock.value)])  # noqa: E731

    # The blocks read their own height just before they are drawn.
    def column_at():
        column.half[1] = max(0.5 * top * min(level.value, 1.0), 0.005)
        return np.array([0, -2.1 + column.half[1], 0]) + wobble()

    def over_at():
        over.half[1] = max(0.5 * top * (level.value - 1.0), 0.005)
        return np.array([0, -2.1 + top + over.half[1], 0]) + wobble()

    column = Block(column_at, (1.1, 0.02, 1.1), cfg.CYAN)
    over = Block(over_at, (1.1, 0.02, 1.1), cfg.RED)
    over.presence = 0.0
    frame = [Curve(np.array([[-0.75, -2.1 + top, z], [0.75, -2.1 + top, z]]), cfg.WHITE, width=3) for z in (-0.75, 0.75)]
    frame += [Curve(np.array([[x, -2.1 + top, -0.75], [x, -2.1 + top, 0.75]]), cfg.WHITE, width=3) for x in (-0.75, 0.75)]
    floor = Grid((0, -2.1, 0), (1, 0, 0), (0, 0, 1), (-4, 4), (-2.4, 2.4), step=0.8, opacity=0.3)
    gauge.add_body(floor, column, over, *frame)
    limit = Tag(txt("100 %", cfg.FONT["label"], cfg.WHITE), (0.75, -2.1 + top, 0.75), offset=RIGHT * 1.0)
    gauge.add_overlay(limit)
    show(scene, gauge, 0.6)
    chance = tracked("chance of a collision", 30, cfg.CYAN).move_to(UP * 3.45)
    scene.play(FadeIn(chance), level.to(gauge, 0.8), run_time=1.8, rate_func=smooth)
    scene.play(level.to(gauge, 1.0), shake.to(gauge, 0.6), run_time=0.9, rate_func=linear)
    over.presence = 1.0
    broken = chip("impossible", cfg.RED, cfg.FONT["body"]).move_to(DOWN * 3.3)
    scene.play(level.to(gauge, 1.75), shake.to(gauge, 1.6), run_time=2.0, rate_func=linear)
    scene.play(FadeIn(broken, scale=1.15), run_time=0.4)
    play_in(scene, t, 5, *gauge.turn(yaw=-0.25), run_time=2.6)

    # --- 5. 1964: change empty space ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, gauge, 0.5, FadeOut(chance), FadeOut(broken))
    sea, ocean = ocean_stage((0.0, -3.4, 0.0), pitch=0.24, level=0.0)
    ocean.gleam.value = 0.15
    sea.presence = 0.0
    scene.add(sea)
    year = pm.HISTORY["papers"]
    cards = Group(portrait("brout", "Robert Brout", year, height=2.5), portrait("englert", "François Englert", year, height=2.5),
                  portrait("higgs", "Peter Higgs", year, height=2.5)).arrange(RIGHT, buff=1.1, aligned_edge=UP).move_to(UP * 1.75)
    moments = (2.6, 3.6, 5.4)
    others = txt("and Guralnik, Hagen, Kibble", cfg.FONT["small"], cfg.MUTED).move_to(DOWN * 0.85)
    for card, when in zip(cards, moments):
        cue(scene, t, beat_time(scene, 5) + when)
        scene.play(FadeIn(card, shift=UP * 0.12), run_time=0.7)
    scene.play(FadeIn(others), sea.fade(sea, 0.5), run_time=0.9)
    cue(scene, t, beat_time(scene, 5) + 28 / PACE)
    ocean.strike(2.4, 2.6, delay=1.0, amp=0.8)
    scene.play(sea.fade(sea, 1.0), ocean.level.to(sea, 1.0), ocean.gleam.to(sea, 1.0), run_time=2.2, rate_func=smooth)
    finish(scene, t, sea, drift=0.15)
