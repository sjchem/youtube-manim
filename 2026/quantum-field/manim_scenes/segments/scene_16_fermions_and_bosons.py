"""Scene 16 — fermions and bosons. Two columns open: fermions (blue, spin
½) and bosons (gold, integer spin), each filling with example tiles. Under
them the operator rules: [a, a†] = 1 and {b, b†} = 1, the minus and plus
signs glowing. Then (b†)² = 0 (checked numerically in the model): one
fermion drops into a quantum-state box, a second is refused and bounces off
with a red cross. Atomic shells fill 2, then 8, from the Pauli rule, under
chips for the periodic table, bonds and stable matter. Bosons do the
opposite: gold photons pile into one box without limit and pour out as a
laser beam. Finally the two signs, − and +, face each other: one sign, two
worlds.
"""

from manim_scenes.common import *


class Scene16FermionsAndBosons(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "16", "Fermions and bosons")
    f_head = result_label("fermions", cfg.ELECTRON, cfg.FONT["title"]).move_to(LEFT * 3.8 + UP * 2.3)
    b_head = result_label("bosons", cfg.PHOTON, cfg.FONT["title"]).move_to(RIGHT * 3.8 + UP * 2.3)
    divider = DashedLine(UP * 2.8, DOWN * 3.4, color=cfg.MUTED, dash_length=0.15)
    scene.play(FadeIn(f_head, shift=RIGHT * 0.2), FadeIn(b_head, shift=LEFT * 0.2), Create(divider), run_time=1.2)

    # --- 1. Examples and spins -----------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    f_spin = eq(r"\text{spin } \tfrac{1}{2}, \tfrac{3}{2}, \dots", cfg.FONT["body"], cfg.ELECTRON).next_to(f_head, DOWN, buff=0.35)
    b_spin = eq(r"\text{spin } 0, 1, 2, \dots", cfg.FONT["body"], cfg.PHOTON).next_to(b_head, DOWN, buff=0.35)
    f_tiles = VGroup(tile("e", "electron", cfg.ELECTRON), tile("q", "quark", cfg.QUARK), tile(r"\nu", "neutrino", cfg.MATTER))
    b_tiles = VGroup(tile(r"\gamma", "photon", cfg.PHOTON), tile("g", "gluon", cfg.GLUON), tile("H", "Higgs", cfg.HIGGS))
    f_tiles.arrange(RIGHT, buff=0.3).move_to(LEFT * 3.8 + DOWN * 0.3)
    b_tiles.arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.8 + DOWN * 0.3)
    scene.play(FadeIn(f_spin), LaggedStart(*[FadeIn(x, scale=0.8) for x in f_tiles], lag_ratio=0.3), run_time=1.6)
    play_in(scene, t, 2, FadeIn(b_spin), LaggedStart(*[FadeIn(x, scale=0.8) for x in b_tiles], lag_ratio=0.3), run_time=1.6)

    # --- 2. Commutator vs anticommutator ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    b_rule = eq([r"[\hat{a}, \hat{a}^\dagger]", r"= 1"], cfg.FONT["section"], cfg.WHITE).move_to(RIGHT * 3.8 + DOWN * 2.6)
    f_rule = eq([r"\{\hat{b}, \hat{b}^\dagger\}", r"= 1"], cfg.FONT["section"], cfg.WHITE).move_to(LEFT * 3.8 + DOWN * 2.6)
    paint(b_rule, {0: cfg.PHOTON})
    paint(f_rule, {0: cfg.ELECTRON})
    scene.play(Write(b_rule), run_time=1.2)
    scene.wait(1.6)
    scene.play(Write(f_rule), run_time=1.2)
    words_row = VGroup(txt("anticommutator", cfg.FONT["small"], cfg.MUTED).next_to(f_rule, DOWN, buff=0.2),
                       txt("commutator", cfg.FONT["small"], cfg.MUTED).next_to(b_rule, DOWN, buff=0.2))
    play_in(scene, t, 3, FadeIn(words_row), run_time=0.6)

    # --- 3. (b†)² = 0: a second fermion is refused ----------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(f_head, b_head, divider, f_spin, b_spin, f_tiles, b_tiles, b_rule, f_rule, words_row)), run_time=0.6)
    zero = eq(r"\big(\hat{b}^\dagger\big)^2 = 0", 100, cfg.WHITE).move_to(UP * 2.4)
    scene.play(Write(zero), run_time=1.2)
    box = RoundedRectangle(width=2.6, height=1.6, corner_radius=0.2, stroke_color=cfg.ELECTRON, stroke_width=5,
                           fill_color=cfg.PANEL, fill_opacity=0.9).move_to(DOWN * 0.8)
    box_tag = txt("one complete quantum state", cfg.FONT["small"], cfg.MUTED).next_to(box, DOWN, buff=0.3)
    scene.play(FadeIn(box), FadeIn(box_tag), run_time=0.6)
    first = glow_dot(LEFT * 5 + UP * 0.6, cfg.ELECTRON, 0.2)
    scene.play(FadeIn(first), run_time=0.3)
    scene.play(first.animate.move_to(box.get_center()), run_time=1.0)
    second = glow_dot(RIGHT * 5 + UP * 0.6, cfg.ELECTRON, 0.2)
    scene.play(FadeIn(second), run_time=0.3)
    scene.play(second.animate.move_to(box.get_right() + RIGHT * 0.35 + UP * 0.2), run_time=0.8, rate_func=rate_functions.ease_in_quad)
    refuse = cross_mark(0.3).move_to(box.get_right() + RIGHT * 0.35 + UP * 0.2)
    scene.play(FadeIn(refuse), second.animate.shift(RIGHT * 2.5 + UP * 1.0).set_opacity(0.3), run_time=0.9)
    nothing = txt('no state', cfg.FONT["body"], cfg.RED).move_to(DOWN * 3.4)
    play_in(scene, t, 4, FadeIn(nothing), run_time=0.6)

    # --- 4. Pauli: shells and stable matter -------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(zero, box, box_tag, first, second, refuse, nothing)), run_time=0.5)
    pauli = portrait("pauli", "Wolfgang Pauli", "1925", height=3.0).move_to(LEFT * 5.2 + UP * 0.3)
    centre = RIGHT * 0.2 + DOWN * 0.1
    shells = VGroup(*[Circle(radius=r, stroke_color=cfg.MUTED, stroke_width=2.5, stroke_opacity=0.6, fill_opacity=0).move_to(centre)
                      for r in (1.0, 2.0)])
    nucleus = bead(centre, cfg.COPPER, 0.32, glow=0.6)
    electrons = VGroup(*[glow_dot(centre + 1.0 * np.array([np.cos(a), np.sin(a), 0]), cfg.ELECTRON, 0.11) for a in (0, np.pi)],
                       *[glow_dot(centre + 2.0 * np.array([np.cos(a), np.sin(a), 0]), cfg.ELECTRON, 0.11)
                         for a in np.linspace(0, 2 * np.pi, 8, endpoint=False) + 0.2])
    scene.play(FadeIn(pauli), FadeIn(shells), FadeIn(nucleus), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(e, scale=0.4) for e in electrons], lag_ratio=0.12), run_time=1.6)
    counts = VGroup(txt("2", cfg.FONT["body"], cfg.ELECTRON).move_to(centre + UP * 1.3 + RIGHT * 0.5),
                    txt("8", cfg.FONT["body"], cfg.ELECTRON).move_to(centre + UP * 2.35 + RIGHT * 1.2))
    built = VGroup(chip("atomic shells", cfg.VALID, cfg.FONT["small"]), chip("the periodic table", cfg.VALID, cfg.FONT["small"]),
                   chip("chemical bonds", cfg.VALID, cfg.FONT["small"]), chip("stable matter", cfg.VALID, cfg.FONT["small"]))
    built.arrange(DOWN, buff=0.3).move_to(RIGHT * 5.3 + DOWN * 0.1)
    scene.play(FadeIn(counts), LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in built], lag_ratio=0.3), run_time=1.6)

    # --- 5. Bosons crowd together: a laser -----------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(Group(pauli, shells, nucleus, electrons, counts, built)), run_time=0.5)
    cavity = RoundedRectangle(width=3.4, height=2.0, corner_radius=0.2, stroke_color=cfg.PHOTON, stroke_width=5,
                              fill_color=cfg.PANEL, fill_opacity=0.9).move_to(LEFT * 3.4)
    tag = txt("one mode", cfg.FONT["small"], cfg.MUTED).next_to(cavity, DOWN, buff=0.3)
    scene.play(FadeIn(cavity), FadeIn(tag), run_time=0.5)
    rng = np.random.default_rng(cfg.SEED + 16)
    piles = VGroup(*[glow_dot(cavity.get_center() + np.array([rng.uniform(-1.3, 1.3), rng.uniform(-0.7, 0.7), 0]), cfg.PHOTON, 0.08)
                     for _ in range(40)])
    scene.play(LaggedStart(*[FadeIn(p, scale=0.3) for p in piles], lag_ratio=0.05), run_time=1.8)
    beam = VGroup(*[Line(cavity.get_right(), RIGHT * 7.2 + UP * dy, stroke_color=cfg.PHOTON, stroke_width=w, stroke_opacity=o)
                    for dy, w, o in ((0, 30, 0.12), (0, 14, 0.3), (0, 5, 1.0))])
    laser = txt("a laser", cfg.FONT["section"], cfg.PHOTON).move_to(RIGHT * 3.6 + UP * 1.2)
    play_in(scene, t, 6, Create(beam), FadeIn(laser), run_time=1.2)

    # --- 6. One sign, two worlds ------------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(VGroup(cavity, tag, piles, beam, laser)), run_time=0.5)
    signs = VGroup(eq(r"\hat{a}\hat{a}^\dagger \,-\, \hat{a}^\dagger\hat{a}", 80, cfg.PHOTON),
                   eq(r"\hat{b}\hat{b}^\dagger \,+\, \hat{b}^\dagger\hat{b}", 80, cfg.ELECTRON)).arrange(DOWN, buff=0.6)
    scene.play(FadeIn(signs, scale=1.05), run_time=0.8)
    finish(scene, t, fill=lambda s: [Indicate(signs, color=cfg.WHITE, scale_factor=1.04, run_time=s)])
