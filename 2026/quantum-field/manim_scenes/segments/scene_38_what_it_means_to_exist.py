"""Scene 38 — what it means to exist. The glowing hand returns with the
opening question. The ladder of matter replays: molecules → atoms →
electrons and nuclei → quarks and gluons. Then everything dissolves into a
turning 3D tower of five field sheets — electron, electromagnetic, quark,
gluon, Higgs — each carrying its quanta. Five short discovery prompts replace one another beneath the tower (vacuum structure, correlations across space, shifted atomic
levels, energy into particles, mass from interacting fields). Three short questions follow one at a time over the moving field tower. A seeded star field, a hand and a light ray share "the
same underlying laws". Finally three short closing phrases appear over a calm moving sheet while the full conclusion is narrated.
"""

from manim_scenes.common import *

FIELDS = (("electron", cfg.ELECTRON), ("electromagnetic", cfg.PHOTON), ("quark", cfg.QUARK), ("gluon", cfg.GLUON), ("Higgs", cfg.HIGGS))


class Scene38WhatItMeansToExist(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "38", "What it means to exist")
    hand = hand_shape(4.2).move_to(LEFT * 3.6 + DOWN * 0.2)
    question = VGroup(txt("What is reality", cfg.FONT["title"], cfg.WHITE), txt("made of?", cfg.FONT["title"], cfg.GOLD)).arrange(DOWN, buff=0.2)
    question.move_to(RIGHT * 3.0)
    scene.play(Create(hand), run_time=1.4)
    play_in(scene, t, 1, FadeIn(question, shift=UP * 0.15), run_time=0.8)

    # --- 1. The ladder of matter --------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(hand), FadeOut(question), run_time=0.5)
    steps = VGroup(chip("molecules", cfg.CYAN, cfg.FONT["body"]), chip("atoms", cfg.GOLD, cfg.FONT["body"]),
                   chip("electrons & nuclei", cfg.ELECTRON, cfg.FONT["body"]), chip("quarks & gluons", cfg.QUARK, cfg.FONT["body"]))
    steps.arrange(RIGHT, buff=0.7)
    fit_width(steps, 13.6)
    steps.move_to(UP * 0.2)
    arrows = VGroup(*[Arrow(steps[i].get_right(), steps[i + 1].get_left(), buff=0.08, color=cfg.MUTED, stroke_width=4) for i in range(3)])
    play_in(scene, t, 2, LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in steps], lag_ratio=0.45),
            LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.45), run_time=3.0)

    # --- 2. Everything dissolves into fields ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(steps), FadeOut(arrows), run_time=0.6)
    clock = Knob(0.0)
    tower = Stage((0.0, -0.2, 0.0), zoom=0.66, yaw=-0.3, pitch=0.3, spin=0.06, sway=0.02, distance=60.0)
    for k, (name, color) in enumerate(FIELDS):
        y0 = 4.4 - 2.2 * k
        field_sheet(tower, lambda x, z, k=k: calm(x, z, clock.value + k, 0.04)
                    + packet(x, z, ((-5.0 + 2.1 * k + (0.9 + 0.2 * k) * clock.value + 6.0) % 12.0) - 6.0, 0.6, k=3.0 + 0.4 * k, width=0.7),
                    color, y0=y0, nx=46, nz=9, span_z=2.0, width=1.8, opacity=0.8, glow=False)
    drive(tower, clock, 1.0)
    show(scene, tower, 1.2)
    manifest = txt('field excitations', cfg.FONT["body"], cfg.WHITE).move_to(DOWN * 3.1)
    fit_width(manifest, 13.4)
    scene.play(FadeIn(manifest), run_time=0.8)

    # --- 3. What the vacuum and fields do -----------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(manifest), tower.zoom_to(0.46), tower.glide((0.0, 0.25, 0.0)), run_time=0.8)
    facts = ["vacuum structure", "correlations", "atomic shifts", "particle creation", "field energy"]
    ring = VGroup()
    for fact in facts:
        c = chip(fact, cfg.VALID, cfg.FONT["small"])
        fit_width(c, 5.0)
        ring.add(c.move_to(DOWN * 3.05))
    previous = None
    for c in ring:
        transition = fade_through(previous, c) if previous is not None else FadeIn(c, scale=0.9)
        scene.play(transition, run_time=0.6)
        scene.wait(1.9)
        previous = c

    # --- 4. Questions that remain ---------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(previous), run_time=0.6)
    asks = VGroup(chip('Vacuum structure?', cfg.FIELD, cfg.FONT["body"]),
                  chip('Quantum gravity?', cfg.FIELD, cfg.FONT["body"]),
                  chip('A deeper theory?', cfg.FIELD, cfg.FONT["body"]))
    for question in asks:
        question.move_to(DOWN * 3.05)
    fit_width(asks, 13.4)
    previous = None
    for a in asks:
        transition = fade_through(previous, a) if previous is not None else FadeIn(a, shift=UP * 0.15)
        scene.play(transition, run_time=0.7)
        scene.wait(2.8)
        previous = a

    # --- 5. The same laws everywhere --------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, tower, 0.5, FadeOut(previous))
    rng = np.random.default_rng(cfg.SEED + 38)
    stars = VGroup(*[Dot([x, y, 0], radius=rng.uniform(0.015, 0.05), color=mu.mix(cfg.WHITE, cfg.CYAN, rng.uniform(0, 0.6)))
                     .set_opacity(rng.uniform(0.4, 1.0)) for x, y in rng.uniform([-7.6, -4.2], [7.6, 4.2], (220, 2))])
    small_hand = hand_shape(2.6).move_to(RIGHT * 4.4 + DOWN * 0.6)
    ray = photon_line(LEFT * 5.8 + UP * 2.4, RIGHT * 3.4 + UP * 0.6, cfg.PHOTON, waves=16)
    same = txt('the same laws', cfg.FONT["section"], cfg.GOLD).move_to(DOWN * 3.2)
    scene.play(FadeIn(stars, lag_ratio=0.005), run_time=1.0)
    scene.play(Create(ray), FadeIn(small_hand), run_time=1.4)
    scene.play(FadeIn(same, shift=UP * 0.15), run_time=0.7)

    # --- 6. The closing line ------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(ray, small_hand, same)), stars.animate.set_opacity(0.35), run_time=0.8)
    clock2 = Knob(0.0)
    calm_stage = Stage((0.0, -2.9, 0.0), zoom=1.0, yaw=-0.2, pitch=0.5, sway=0.02)
    field_sheet(calm_stage, lambda x, z: calm(x, z, clock2.value, 0.08) + packet(x, z, -5.0 + 1.0 * clock2.value, 0.45), cfg.FIELD,
                nx=60, nz=10, opacity=0.5, glow=False)
    drive(calm_stage, clock2, 1.0)
    line1 = txt('Quantum fields', cfg.FONT["section"], cfg.WHITE)
    line2 = txt('One shared framework', cfg.FONT["section"], cfg.GOLD)
    line3 = txt('Countless possibilities', cfg.FONT["section"], cfg.GOLD)
    closing = VGroup(line1, line2, line3).arrange(DOWN, buff=0.35)
    fit_width(closing, 13.8)
    closing.move_to(UP * 1.2)
    show(scene, calm_stage, 0.8, FadeIn(line1, shift=UP * 0.15))
    scene.wait(3.0)
    scene.play(FadeIn(line2, shift=UP * 0.15), run_time=0.9)
    scene.play(FadeIn(line3, shift=UP * 0.15), run_time=0.9)
    finish(scene, t, calm_stage)
