"""Sequence 28 — seventy kilograms. A person beside a "70 kg" chip and the
question "how much from the Higgs field?". Zoom in through a magnifier: an atom,
a cyan electron cloud around a tiny coral nucleus. The electrons' share: a 70 kg
bar beside a sliver for "all your electrons ≈ 20 g" (computed from the body's
composition), violet-tagged "mass from the Higgs field". Then the nucleus,
a cluster of coral protons and grey neutrons: "almost everything is here". Last,
inside a proton: two up quarks and a down quark on rose gluon lines, "their
masses come from the Higgs field too".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene28SeventyKilograms(Scene):
    def construct(self) -> None:
        play_scene(self)


def nucleus(centre, count: int = 14, seed: int = 28, radius: float = 0.46) -> VGroup:
    rng = np.random.default_rng(cfg.SEED + seed)
    g = VGroup()
    for k in range(count):
        offset = rng.normal(0, 0.75, 3) * np.array([1, 1, 0])
        g.add(token("p" if k % 2 == 0 else "n", radius, glow=0.3,
                    color=cfg.MATTER if k % 2 == 0 else cfg.STEEL).move_to(np.asarray(centre) + offset))
    return g


def play_scene(scene: Scene) -> None:
    t = start(scene, "28")

    # --- 0. Seventy kilograms -----------------------------------------------------------------------------------------------------
    body = person(4.2, cfg.WHITE).move_to(LEFT * 4.2 + DOWN * 0.3)
    kg = chip(f"{fx(pm.BODY_KG, 0)} kg", cfg.WHITE, cfg.FONT["section"]).move_to(LEFT * 1.4 + UP * 1.6)
    ask = result_label("how much from the Higgs field?", cfg.HIGGS, cfg.FONT["section"]).move_to(RIGHT * 2.6 + DOWN * 0.4)
    fit_width(ask, 9.0)
    scene.play(FadeIn(body, shift=UP * 0.2), FadeIn(kg), run_time=1.0)
    cue(scene, t, 4.6)
    play_in(scene, t, 1, FadeIn(ask, shift=UP * 0.1), run_time=0.9)

    # --- 1. Zoom in: atoms --------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    lens = Circle(radius=0.45, stroke_color=cfg.WHITE, stroke_width=4).move_to(body.get_center() + UP * 0.4)
    scene.play(FadeOut(VGroup(kg, ask)), Create(lens), run_time=0.7)
    atom = atom_view(RIGHT * 1.8 + DOWN * 0.1, 2.4, nucleus=0.16)
    big = Circle(radius=2.9, stroke_color=cfg.WHITE, stroke_width=4).move_to(atom.get_center())
    rays = VGroup(Line(lens.get_top(), big.get_top(), stroke_color=cfg.WHITE, stroke_width=2, stroke_opacity=0.5),
                  Line(lens.get_bottom(), big.get_bottom(), stroke_color=cfg.WHITE, stroke_width=2, stroke_opacity=0.5))
    scene.play(Create(rays), Create(big), FadeIn(atom, scale=0.5), run_time=1.4)
    labels = VGroup(txt("electron cloud", cfg.FONT["label"], cfg.LEPTON).move_to(RIGHT * 5.6 + UP * 2.2),
                    txt("tiny nucleus", cfg.FONT["label"], cfg.MATTER).move_to(RIGHT * 5.6 + DOWN * 2.4))
    play_in(scene, t, 2, FadeIn(labels, shift=LEFT * 0.1), run_time=0.9)

    # --- 2. The electrons: about twenty grams ------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(VGroup(lens, rays, big, atom, labels, body)), run_time=0.7)
    base_y = -2.6
    full_h = 5.0
    total = Rectangle(width=1.4, height=full_h, stroke_color=cfg.MUTED, stroke_width=2, fill_color=cfg.MUTED,
                      fill_opacity=0.3).move_to([-2.4, base_y + full_h / 2, 0])
    sliver_h = max(full_h * pm.body_electron_kg() / pm.BODY_KG, 0.03)
    sliver = Rectangle(width=1.4, height=sliver_h, stroke_width=0, fill_color=cfg.LEPTON, fill_opacity=1)
    sliver.move_to([-2.4, base_y + sliver_h / 2, 0])
    whole = txt(f"you: {fx(pm.BODY_KG, 0)} kg", cfg.FONT["label"], cfg.WHITE).next_to(total, UP, buff=0.25)
    grams = round(1000 * pm.body_electron_kg() / 10) * 10
    tag = VGroup(txt(f"all your electrons ≈ {fx(grams, 0)} g", cfg.FONT["label"], cfg.LEPTON),
                 txt("mass from the Higgs field", cfg.FONT["small"], cfg.HIGGS)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    tag.move_to(RIGHT * 2.4 + DOWN * 2.1)
    pointer = Arrow(tag.get_left() + LEFT * 0.1, sliver.get_right() + RIGHT * 0.05, buff=0.1, color=cfg.LEPTON, stroke_width=4)
    scene.play(FadeIn(total), FadeIn(whole), run_time=0.8)
    scene.play(GrowFromEdge(sliver, DOWN), GrowArrow(pointer), FadeIn(tag), run_time=1.0)
    play_in(scene, t, 3, Indicate(sliver, color=cfg.WHITE, scale_factor=1.5), run_time=1.0)

    # --- 3. Almost everything is in the nuclei ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(total, sliver, whole, tag, pointer)), run_time=0.6)
    core = nucleus(UP * 0.2)
    here = txt("almost everything is here", cfg.FONT["body"], cfg.MATTER).move_to(DOWN * 2.6)
    names = VGroup(txt("protons", cfg.FONT["label"], cfg.MATTER), txt("neutrons", cfg.FONT["label"], cfg.STEEL))
    names.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 4.2 + UP * 0.4)
    scene.play(LaggedStart(*[FadeIn(n, scale=1.3) for n in core], lag_ratio=0.06), FadeIn(names), run_time=1.4)
    play_in(scene, t, 4, FadeIn(here, shift=UP * 0.1), run_time=0.7)

    # --- 4. Inside a proton: three quarks ----------------------------------------------------------------------------------------
    beat(scene, t, 4)
    clock = Knob(0.0)
    proton = proton_view(LEFT * 0.4 + UP * 0.2, 2.0, clock, seed=28)
    drive(proton.rim, clock, 1.0)
    scene.play(FadeOut(VGroup(core, names, here)), run_time=0.6)
    scene.add(proton)
    names2 = VGroup(txt("two up quarks", cfg.FONT["label"], cfg.QUARK), txt("one down quark", cfg.FONT["label"], cfg.QUARK))
    names2.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 4.6 + UP * 0.8)
    scene.play(FadeIn(names2, shift=LEFT * 0.1), run_time=0.8)
    cue(scene, t, beat_time(scene, 4) + 4.4)
    too = chip("their masses: from the Higgs field too", cfg.HIGGS, cfg.FONT["label"]).move_to(DOWN * 3.0)
    scene.play(FadeIn(too, shift=UP * 0.1), run_time=0.8)
    finish(scene, t)
    proton.rim.clear_updaters()
