"""Scene 10 — Hit empty space. A fish swims in still 3D water; a gold ball hits
the surface and a wave rolls past it. Peter Higgs' portrait beside the violet
ocean: one knock, one ripple, one new particle. Then the Large Hadron Collider
under its green ground, with beams running both ways and speeding up. Two
protons full of quarks and gluons meet head on. In the flash, new particles
spray out as curved coloured tracks around E = mc².
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene10Collider(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10")
    clock = Knob(0.0)

    # --- 0. The fish ------------------------------------------------------------------------------------------------------
    tank = Stage((0.0, -0.2, 0.0), zoom=1.05, yaw=-0.35, pitch=0.24, sway=0.03, distance=18)
    drive(tank, clock, 1.0)
    hit = Knob(-1.0)          # seconds since the ball met the water
    surface = lambda X, Z: calm(X, Z, clock.value, 0.03) + ring_wave(X, Z, hit.value, amp=0.95, k=2.6, speed=2.3) * np.exp(-0.16 * max(hit.value, 0))  # noqa: E731
    water = field_sheet(tank, surface, "#4FA9E8", y0=1.25, span_x=6.0, span_z=2.6, nx=70, nz=21, heat_scale=0.75, opacity=0.8)
    tank.add_body(Grid((0, -2.3, 0), (1, 0, 0), (0, 0, 1), (-6, 6), (-2.6, 2.6), step=1.3, color="#4FA9E8", opacity=0.2))
    swim = Knob(-3.4)

    def fish_at():
        lift = float(surface(np.array([[swim.value]]), np.array([[0.4]]))[0, 0])
        return np.array([swim.value, -0.75 + 0.07 * np.sin(1.7 * clock.value) + 0.75 * lift, 0.4])
    fish(tank, clock, fish_at, size=0.78)
    rng = np.random.default_rng(cfg.SEED + 10)
    specks = rng.uniform([-5.8, -2.2, -2.4], [5.8, 1.0, 2.4], (70, 3))
    bubbles = GlowDots(lambda: np.column_stack([specks[:, 0], (specks[:, 1] + 2.2 + 0.25 * clock.value) % 3.2 - 2.2, specks[:, 2]]),
                       "#9FD4FF", radius=0.028, alpha=0.55)
    tank.add_body(bubbles)
    drop = Knob(5.2)
    stone = Ball(lambda: np.array([0.0, drop.value, 0.0]), 0.3, cfg.GOLD, layers=22)
    stone.keep_in_frame = False
    stone.presence = 0.0
    tank.add_body(stone)
    show(scene, tank, 1.0)
    scene.play(swim.to(tank, -1.2, rate_func=linear), *tank.turn(yaw=-0.15), run_time=max(beat_time(scene, 0) + 20 / PACE - float(scene.time) + t, 2))
    stone.presence = 1.0
    scene.play(drop.to(tank, 1.2, rate_func=rate_functions.ease_in_quad), run_time=0.7)
    hit.value = 0.0
    left = time_left(scene, t, 1) - 0.05
    scene.play(hit.to(tank, left, rate_func=linear), drop.to(tank, -2.0, rate_func=rate_functions.ease_out_quad),
               tank.fade(stone, 0.0, rate_func=lambda a: min(3 * a, 1)), swim.to(tank, -0.2, rate_func=linear), *tank.turn(yaw=0.1), run_time=left)

    # --- 1. Peter Higgs' point ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, tank, 0.6)
    sea, ocean = ocean_stage((1.6, -2.6, 0.0), pitch=0.28, yaw=-0.1)
    drive(sea, clock, 1.0)
    face = portrait("higgs", "Peter Higgs", pm.HISTORY["papers"], height=3.3).move_to(LEFT * 5.0 + UP * 1.35)
    show(scene, sea, 0.8, FadeIn(face, shift=RIGHT * 0.15))
    cue(scene, t, beat_time(scene, 1) + 17 / PACE)
    ocean.strike(0.6, 1.2, amp=1.5)
    scene.play(*sea.turn(yaw=0.0), run_time=1.6, rate_func=smooth)
    rise = Knob(0.0)
    boson = Ball(lambda: np.array([0.6, ocean.rise + 0.4 + 2.1 * rise.value, 1.2]), 0.42, cfg.HIGGS, "H", layers=30)
    glow = Halo(boson, cfg.HIGGS, reach=3.0, layers=16, peak=0.32)
    hidden(boson, glow)
    sea.add_body(glow, boson)
    cue(scene, t, beat_time(scene, 1) + 27 / PACE)
    scene.play(sea.fade(boson, 1.0), sea.fade(glow, 1.0), rise.to(sea, 1.0), run_time=1.3, rate_func=smooth)
    play_in(scene, t, 2, *sea.turn(yaw=0.08), run_time=3.0, rate_func=smooth)

    # --- 2. The ring ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    hide(scene, sea, 0.6, FadeOut(face))
    site = Stage((0.0, 0.2, 0.0), zoom=1.0, yaw=-0.5, pitch=0.62, sway=0.03, distance=24)
    turns, pace = Knob(0.0), Knob(0.6)
    drive(site, turns, pace)
    ring = lhc_ring(site, turns, radius=3.6, depth=-0.4)
    ring.tags["ALICE"].presence = ring.tags["LHCb"].presence = 0.0
    show(scene, site, 1.0)
    where = chip(f"{fx(pm.LHC_CIRCUMFERENCE_M / 1000)} km around", cfg.MEASURE).move_to(DOWN * 3.35)
    cue(scene, t, beat_time(scene, 2) + 12 / PACE)
    scene.play(FadeIn(where, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 3, *site.turn(yaw=-0.1, pitch=0.5), run_time=4.6, rate_func=smooth)

    # --- 3. Almost light speed ----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    slow = chip(f"about {fx(pm.speed_shortfall_m_s())} m/s slower than light", cfg.QUARK).move_to(DOWN * 3.35)
    scene.play(FadeOut(where), pace.to(site, 3.2), site.zoom_to(1.08), site.glide((0.0, 0.5, 0.0)), run_time=1.6, rate_func=smooth)
    cue(scene, t, beat_time(scene, 3) + 9 / PACE)
    scene.play(FadeIn(slow, shift=UP * 0.1), run_time=0.6)
    scene.play(*site.turn(yaw=0.15), run_time=2.4, rate_func=smooth)
    laps = chip(f"more than {1000 * int(pm.laps_per_second() // 1000):,} laps a second".replace(",", " "), cfg.QUARK).move_to(slow)
    cue(scene, t, beat_time(scene, 3) + 22 / PACE)
    swap(scene, slow, laps, 0.7)
    play_in(scene, t, 4, *site.turn(yaw=0.4), pace.to(site, 4.4), run_time=4.0, rate_func=smooth)

    # --- 4. The crash -----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    tight = Stage((0.0, 0.0, 0.0), zoom=1.25, yaw=-0.25, pitch=0.18, sway=0.04, distance=18)
    drive(tight, clock, 1.0)
    gap = Knob(9.5)
    a = Proton(tight, clock, at=lambda: np.array([-gap.value, 0, 0]), size=0.78, seed=1, sea_dots=120)
    b = Proton(tight, clock, at=lambda: np.array([gap.value, 0, 0]), size=0.78, names=("u", "d", "u"), seed=2, sea_dots=120)
    for p in (a, b):
        for body in (*p.quarks, *p.strings, p.sea):
            body.keep_in_frame = False
    dive(scene, site, tight, FadeOut(laps), run_time=1.3, out=2.2)
    scene.play(gap.to(tight, 3.1), run_time=2.0, rate_func=smooth)
    until = time_left(scene, t, 5) - 1.45
    scene.play(gap.to(tight, 2.5), *tight.turn(yaw=0.0), run_time=max(until, 0.4), rate_func=linear)
    scene.play(gap.to(tight, 0.0), run_time=0.45, rate_func=rate_functions.ease_in_quad)
    core = Ball((0, 0, 0), 0.24, cfg.WHITE, layers=16)
    bang = Halo(core, cfg.GLUON, reach=11.0, layers=24, peak=0.5)
    core.keep_in_frame = bang.keep_in_frame = False
    hidden(core, bang)
    tight.add_body(bang, core)
    play_in(scene, t, 5, *a.show(0.0, 0.0), *b.show(0.0, 0.0), tight.fade(core, 1.0), tight.fade(bang, 1.0), run_time=0.35)

    # --- 5. Energy becomes mass ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    spray = Tracks(tight, count=20, reach=2.95)
    scene.play(*[tight.fade(c, 0.85) for c in spray.curves], spray.grow.to(tight, 0.35), tight.fade(bang, 0.35),
               tight.glide((0.0, -0.75, 0.0)), run_time=0.9)
    law = eq(["E", "=", "m", "c^2"], 88)
    paint(law, {0: cfg.GLUON, 2: cfg.HIGGS})
    box = boxed(law, cfg.WHITE, buff=0.32).move_to(UP * 2.85)
    dark = decorative(Rectangle(width=box.width, height=box.height, stroke_width=0, fill_color=cfg.BG, fill_opacity=0.86).move_to(box))
    note = txt("schematic collision", cfg.FONT["small"], cfg.MUTED).move_to(DOWN * 3.35 + RIGHT * 4.65)
    scene.play(FadeIn(dark), FadeIn(box, shift=DOWN * 0.12), FadeIn(note), spray.grow.to(tight, 0.5), run_time=0.8)
    scene.play(spray.grow.to(tight, 1.0), *tight.turn(yaw=0.4), run_time=4.4, rate_func=rate_functions.ease_out_quad)
    finish(scene, t, tight, drift=0.22, fill=lambda q: [tight.zoom_to(1.27)])
