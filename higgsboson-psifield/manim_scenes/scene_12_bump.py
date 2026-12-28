"""Scene 12 — The bump. Two-flash masses pile up as a long row of 3D bars and form
a smooth slope. Something violet begins to stand out at 125 GeV; the slope is
taken away and the bump is left alone. Twenty-two coins flip and all land heads:
that is what five sigma means. On 4 July 2012 two experiments show the same
bump. Peter Higgs' portrait closes the scene above a glowing violet ocean, with
48 years drawn as one line. The data are simulated and labelled so.
"""

from manim_scenes.common import *
from manim_scenes.higgs_props import *


class Scene12Bump(Scene):
    def construct(self) -> None:
        play_scene(self)


# Seeds of the two simulated samples: picked so that chance wiggles do not hide the bump.
SEEDS = (132, 39)


def heads_mark() -> VGroup:
    """A tiny portrait bust: the "heads" side of a coin."""
    ink = "#5A3F10"
    face = Circle(radius=0.12, stroke_width=0, fill_color=ink, fill_opacity=1).shift(UP * 0.11)
    body = Sector(radius=0.24, angle=PI, stroke_width=0, fill_color=ink, fill_opacity=1).shift(DOWN * 0.26)
    return VGroup(face, body)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "12")
    clock = Knob(0.0)
    higgs = pm.MASS_MEV["higgs"] / 1000

    # --- 0. Sort them by mass -------------------------------------------------------------------------------------------
    lab = Stage((0.0, -2.05, 0.0), zoom=1.05, yaw=-0.32, pitch=0.20, sway=0.0, distance=22)
    drive(lab, clock, 1.0)
    bars = DataBars(lab, seed=SEEDS[0], magnify=8.0)
    # Pairs rain down into their bins while the bars fill.
    rng = np.random.default_rng(cfg.SEED + 12)
    masses = rng.permutation(np.concatenate(pm.histogram_events(cfg.SEED + SEEDS[0], 1.0)))[:55]
    fall = rng.uniform(0, 4.8, len(masses))
    rain = GlowDots(lambda: np.column_stack([[bars.x(m) for m in masses], 4.9 - (fall + 3.2 * clock.value) % 4.8, 0 * masses]),
                    cfg.PHOTON, radius=0.042, reach=2.2, alpha=0.58)
    rain.bias, rain.keep_in_frame = -20, False
    lab.add_body(rain)
    note = txt("simulated data", cfg.FONT["small"], cfg.MUTED).move_to(UP * 3.45 + RIGHT * 5.0)
    axis = txt("mass of the pair (GeV)", cfg.FONT["label"], cfg.MUTED).move_to(DOWN * 3.43)
    count_label = txt("Photon pairs per bin", cfg.FONT["small"], cfg.WHITE).move_to(UP * 3.4 + LEFT * 4.6)
    show(scene, lab, 0.9, FadeIn(note), FadeIn(axis), FadeIn(count_label))
    play_in(scene, t, 1, bars.fraction.to(lab, 0.16, rate_func=linear), run_time=6.0)

    # --- 1. A slope, then something else --------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(bars.fraction.to(lab, 0.45, rate_func=linear), lab.fade(bars.slope, 1.0), *lab.turn(yaw=-0.25), run_time=3.4)
    left = time_left(scene, t, 2) - 0.05
    scene.play(bars.fraction.to(lab, 1.0, rate_func=linear), *lab.turn(yaw=0.0),
               lab.fade(rain, 0.0), run_time=left)

    # --- 2. 125 GeV -------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    excess = txt("Background subtracted", cfg.FONT["small"], cfg.WHITE).move_to(count_label)
    scene.play(lab.fade(bars.slope, 0.0), bars.strip.to(lab, 1.0), lab.glide((0.0, -1.10, 0.0)),
               fade_through(count_label, excess), run_time=1.6, rate_func=smooth)
    here = txt(f"{fx(higgs)} GeV", cfg.FONT["title"], cfg.HIGGS).move_to(LEFT * 1.0 + UP * 2.68)
    scene.play(FadeIn(here, shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 2) + 13 / PACE)
    protons = chip(f"≈ {fx(pm.higgs_in_proton_masses())} × a proton", cfg.QUARK).move_to(RIGHT * 4.6 + UP * 1.9)
    scene.play(FadeIn(protons, shift=UP * 0.1), run_time=0.6)
    play_in(scene, t, 3, *lab.turn(yaw=0.03), run_time=3.4, rate_func=smooth)

    # --- 3. Could it be luck? -----------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, lab, 0.6, FadeOut(Group(here, protons, note, axis, excess)))
    table = Stage((0.0, 0.15, 0.0), zoom=1.0, yaw=-0.12, pitch=0.12, sway=0.03, distance=20)
    n = round(pm.coin_heads_in_a_row(5))
    flips = [Knob(0.0) for _ in range(n)]
    coins, heads = [], []
    for i, flip in enumerate(flips):
        x, y = -6.0 + 1.2 * (i % 11), 0.75 - 1.5 * (i // 11)
        spin = lambda flip=flip: mu.rotation_x(-5 * PI * (1 - flip.value))  # noqa: E731
        hop = lambda flip=flip, x=x, y=y: np.array([x, y + 0.9 * np.sin(PI * flip.value), 0.0])  # noqa: E731
        coin = Drum(hop, 0.5, 0.07, "#F0BC4A", pose=spin, stripe="#F0BC4A", sectors=2, rim="#FFE7AE")
        coin.presence = 0.0
        coins.append(coin)
        table.add_body(coin)
        head = Tag(heads_mark(), (x, y, 0.09))
        head.presence = 0.0
        heads.append(head)
        table.add_overlay(head)
    scene.add(table)
    test = chip("the test: five sigma", cfg.MEASURE).move_to(UP * 3.15)
    cue(scene, t, beat_time(scene, 3) + 5 / PACE)
    scene.play(FadeIn(test, shift=DOWN * 0.1), LaggedStart(*[table.fade(c, 1.0) for c in coins], lag_ratio=0.06), run_time=1.8)
    odds = chip("luck alone: 1 in 3.5 million", cfg.WHITE).move_to(DOWN * 2.95)
    cue(scene, t, beat_time(scene, 3) + 20 / PACE)
    scene.play(FadeIn(odds, shift=UP * 0.1), run_time=0.6)
    cue(scene, t, beat_time(scene, 3) + 30 / PACE)
    left = time_left(scene, t, 4) - 1.7
    late = lambda a: smooth(max((a - 0.8) / 0.2, 0))  # noqa: E731
    scene.play(LaggedStart(*[AnimationGroup(f.to(table, 1.0, rate_func=smooth), table.fade(h, 1.0, rate_func=late)) for f, h in zip(flips, heads)],
                           lag_ratio=0.16), run_time=min(left, 5.4))
    streak = chip(f"like {n} heads in a row", cfg.GOLD).move_to(test)
    swap(scene, test, streak, 0.6)
    play_in(scene, t, 4, *table.turn(yaw=0.1), run_time=0.9, rate_func=smooth)

    # --- 4. Two teams ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, table, 0.5, FadeOut(streak), FadeOut(odds))
    month, day, year = pm.HISTORY["announcement"]
    date = tracked(f"{day} {month} {year}", 44, cfg.GOLD).move_to(UP * 3.2)
    scene.play(FadeIn(date), run_time=0.5)
    cards = []
    for x, name, seed in ((-3.7, "ATLAS", SEEDS[0]), (3.7, "CMS", SEEDS[1])):
        side = Stage((x, -0.91, 0.0), zoom=1.0, yaw=-0.35, pitch=0.24, sway=0.03, distance=20)
        data = DataBars(side, seed=seed, width=5.6, tall=1.5, deep=0.5, magnify=14.0, ticks=(125,), drop=0.50)
        data.fraction.value = data.strip.value = 1.0
        label = txt(name, cfg.FONT["section"], cfg.MEASURE).move_to([x, 2.05, 0])
        sigma = chip("5 sigma", cfg.GREEN).move_to([x, -2.95, 0])
        cards.append((side, data, label, sigma))
    cue(scene, t, beat_time(scene, 4) + 11 / PACE)
    for side, data, label, _ in cards:
        data.fraction.value = 0.05
        show(scene, side, 0.6, FadeIn(label))
        scene.play(data.fraction.to(side, 1.0), run_time=1.3, rate_func=smooth)
    small = txt("simulated data", cfg.FONT["tiny"], cfg.MUTED).move_to(DOWN * 3.5)
    scene.play(*[FadeIn(c[3], shift=UP * 0.1) for c in cards], FadeIn(small), run_time=0.6)
    play_in(scene, t, 5, *cards[0][0].turn(yaw=0.0), *cards[1][0].turn(yaw=0.0), run_time=2.6, rate_func=smooth)

    # --- 5. Forty-eight years ------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(Group(date, small, *[m for c in cards for m in c[2:]])), *[c[0].fade(c[0], 0.0) for c in cards], run_time=0.6)
    for c in cards:
        retire_stage(scene, c[0])
    sea, ocean = ocean_stage((0.0, -3.0, 0.0), pitch=0.22, yaw=-0.08)
    ocean.gleam.value = 0.5
    face = portrait("higgs", "Peter Higgs", f"{rd.age_in_the_room()} years old", height=3.9).move_to(UP * 1.25)
    face.year.next_to(face.frame, RIGHT, buff=0.35)  # beside the photo: on its corner it would cover his hair
    show(scene, sea, 0.9, FadeIn(face, shift=UP * 0.12))
    cue(scene, t, beat_time(scene, 5) + 10 / PACE)
    y = -2.35
    line = Line([-5.2, y, 0], [5.2, y, 0], stroke_color=cfg.GOLD, stroke_width=6)
    ends = [VGroup(Dot([x, y, 0], radius=0.13, color=cfg.GOLD), txt(str(v), cfg.FONT["label"], cfg.WHITE).move_to([x, y - 0.55, 0]))
            for x, v in ((-5.2, pm.HISTORY["papers"]), (5.2, year))]
    scene.play(FadeIn(ends[0]), run_time=0.4)
    scene.play(Create(line), run_time=2.0, rate_func=smooth)
    wait = txt(f"{pm.years_waited()} years", cfg.FONT["body"], cfg.GOLD).move_to([0, y - 0.6, 0])
    scene.play(FadeIn(ends[1]), FadeIn(wait), run_time=0.5)
    ocean.strike(0.0, 2.0, amp=0.7)
    finish(scene, t, sea, drift=0.1, fill=lambda q: [ocean.gleam.to(sea, 1.0)])
