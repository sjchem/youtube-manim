"""Sequence 32 — why the Higgs matters. The Sun glows on the left; on the
right, the step that powers it: a proton turning into a neutron through the weak
force (p → n, W on the arrow). Without the Higgs field that step changes, and the
Sun's glow flickers and dims under a "?". Then a row of what we would lose,
dimmed one by one: atoms, molecules, a planet, and a person, "no one to ask the
question". The real message as a diagram: the Higgs field at the top, arrows to
the electron, quarks, W and Z, and from them down to "atoms · chemistry · stars ·
us". Last, a foundation built from the ground up: the violet "Higgs field" block
at the bottom, then particles, atoms, and stars & life on top: "not the source
of all mass, part of the foundation".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene32WhyItMatters(Scene):
    def construct(self) -> None:
        play_scene(self)


def sun(at, radius: float = 1.5) -> VGroup:
    glow = halo(radius * 1.9, cfg.GOLD, layers=10, peak_opacity=0.2).move_to(at)
    disc = Circle(radius=radius, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=1).move_to(at)
    disc.set_sheen_direction(UL).set_fill([cfg.WHITE, cfg.GOLD, cfg.ENERGY])
    group = VGroup(glow, disc)
    group.glow, group.disc = glow, disc
    return group


def molecule(at, scale: float = 0.6) -> VGroup:
    at = np.asarray(at, dtype=float)
    o = at
    h1, h2 = at + scale * np.array([-0.8, -0.55, 0]), at + scale * np.array([0.8, -0.55, 0])
    return VGroup(Line(o, h1, stroke_color=cfg.WHITE, stroke_width=6), Line(o, h2, stroke_color=cfg.WHITE, stroke_width=6),
                  bead(o, cfg.CORAL, 0.42 * scale, glow=0.4), bead(h1, cfg.WHITE, 0.3 * scale, glow=0.3),
                  bead(h2, cfg.WHITE, 0.3 * scale, glow=0.3))


def play_scene(scene: Scene) -> None:
    t = start(scene, "32")

    # --- 0. The Sun runs on the weak force --------------------------------------------------------------------------------------------
    star = sun(LEFT * 3.6 + UP * 0.2)
    scene.play(FadeIn(star, scale=0.9), run_time=1.2)
    p, n = token("p", 0.5), token("n", 0.5, color=cfg.STEEL)
    VGroup(p, n).arrange(RIGHT, buff=2.4).move_to(RIGHT * 3.2 + UP * 0.9)
    arrow = Arrow(p.get_right(), n.get_left(), buff=0.15, color=cfg.WEAK, stroke_width=6)
    via = txt("weak force", cfg.FONT["label"], cfg.WEAK).next_to(arrow, UP, buff=0.3)
    scene.play(FadeIn(p, scale=0.8), run_time=0.5)
    scene.play(GrowArrow(arrow), FadeIn(via), run_time=0.8)
    scene.play(FadeIn(n, scale=0.8), run_time=0.5)
    powers = txt("the step that powers the Sun", cfg.FONT["label"], cfg.WHITE).move_to(RIGHT * 3.2 + DOWN * 0.6)
    fit_width(powers, 6.6)
    scene.play(FadeIn(powers, shift=UP * 0.1), run_time=0.7)
    cue(scene, t, 7.6)
    ask = txt("?", cfg.FONT["hero"], cfg.WHITE).move_to(star.disc)
    no_higgs = chip("without the Higgs field: changed", cfg.RED, cfg.FONT["label"]).move_to(RIGHT * 3.2 + DOWN * 1.9)
    fit_width(no_higgs, 6.6)
    scene.play(FadeIn(no_higgs, shift=UP * 0.1), Wiggle(arrow), run_time=1.0)
    play_in(scene, t, 1, star.glow.animate.set_opacity(0.15), star.disc.animate.set_fill(opacity=0.35), FadeIn(ask, scale=1.2),
            run_time=1.6)

    # --- 1. What we would lose --------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(star, ask, p, n, arrow, via, powers, no_higgs)), run_time=0.6)
    xs = [-4.8, -1.6, 1.6, 4.8]
    things = [atom_view(RIGHT * xs[0] + UP * 0.4, 0.9, nucleus=0.12), molecule(RIGHT * xs[1] + UP * 0.6, 1.1),
              globe_sprite(RIGHT * xs[2] + UP * 0.4, 0.95), person(2.0, cfg.WHITE).move_to(RIGHT * xs[3] + UP * 0.4)]
    names = VGroup(*[txt(w, cfg.FONT["label"], cfg.WHITE).move_to(RIGHT * x + DOWN * 1.2)
                     for w, x in zip(("atoms", "chemistry", "planets", "us"), xs)])
    scene.play(LaggedStart(*[FadeIn(m, scale=0.85) for m in things], lag_ratio=0.2),
               LaggedStart(*[FadeIn(n_) for n_ in names], lag_ratio=0.2), run_time=1.6)
    nobody = result_label("and no one to ask the question", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 2.6)
    fit_width(nobody, 13.0)
    scene.play(LaggedStart(*[m.animate.set_opacity(0.15) for m in things], lag_ratio=0.35),
               LaggedStart(*[n_.animate.set_opacity(0.3) for n_ in names], lag_ratio=0.35), run_time=2.4)
    play_in(scene, t, 2, FadeIn(nobody, shift=UP * 0.1), run_time=0.8)

    # --- 2. The real message ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(Group(*things, names, nobody)), run_time=0.6)
    field = result_label("the Higgs field", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 2.9)
    not_most = txt("not most of your mass", cfg.FONT["small"], cfg.MUTED).next_to(field, DOWN, buff=0.2)
    scene.play(FadeIn(field, shift=DOWN * 0.1), run_time=0.8)
    scene.play(FadeIn(not_most), run_time=0.6)
    row = VGroup(token("e", 0.42), token("u", 0.42), token("d", 0.42), token("W", 0.42), token("Z", 0.42))
    row.arrange(RIGHT, buff=0.9).move_to(DOWN * 0.2)
    down = VGroup(*[Arrow(np.array([0.3 * m.get_x(), not_most.get_bottom()[1] - 0.1, 0]), m.get_center() + UP * 0.55, buff=0.05,
                          color=cfg.HIGGS, stroke_width=4, max_tip_length_to_length_ratio=0.12) for m in row])
    cue(scene, t, beat_time(scene, 2) + 4.6)
    scene.play(LaggedStart(*[GrowArrow(a) for a in down], lag_ratio=0.15), run_time=1.2)
    scene.play(LaggedStart(*[FadeIn(m, scale=0.8) for m in row], lag_ratio=0.15), run_time=1.2)
    sets = VGroup(txt("sets", cfg.FONT["label"], cfg.HIGGS), txt("their masses", cfg.FONT["label"], cfg.HIGGS))
    sets.arrange(DOWN, buff=0.12).move_to(RIGHT * 5.2 + UP * 1.7)
    scene.play(FadeIn(sets, shift=LEFT * 0.1), run_time=0.7)
    world = chip("atoms · chemistry · stars · us", cfg.GREEN, cfg.FONT["body"]).move_to(DOWN * 2.6)
    fit_width(world, 12.0)
    up_arrows = VGroup(*[Arrow(m.get_center() + DOWN * 0.55, world.get_top() + RIGHT * 0.9 * (k - 2), buff=0.05, color=cfg.GREEN,
                               stroke_width=4, max_tip_length_to_length_ratio=0.12) for k, m in enumerate(row)])
    cue(scene, t, beat_time(scene, 2) + 10.2)
    scene.play(LaggedStart(*[GrowArrow(a) for a in up_arrows], lag_ratio=0.1), FadeIn(world, shift=UP * 0.1), run_time=1.4)
    play_in(scene, t, 3, Indicate(world, color=cfg.WHITE, scale_factor=1.04), run_time=1.0)

    # --- 3. Part of the foundation ---------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(field, not_most, row, down, sets, world, up_arrows)), run_time=0.6)
    layers = [("the Higgs field", cfg.HIGGS), ("particles", cfg.LEPTON), ("atoms", cfg.TEAL), ("stars & life", cfg.GOLD)]
    blocks = VGroup()
    for k, (name, color) in enumerate(layers):
        box = RoundedRectangle(corner_radius=0.12, width=7.6 - 0.8 * k, height=0.9, stroke_color=color, stroke_width=3,
                               fill_color=color, fill_opacity=0.28 if k else 0.55).move_to(DOWN * (2.8 - 1.02 * k))
        blocks.add(VGroup(box, txt(name, cfg.FONT["label"], cfg.WHITE).move_to(box)))
    not_all = txt("not the source of all mass", cfg.FONT["label"], cfg.MUTED).move_to(UP * 2.9)
    found = result_label("part of the foundation", cfg.HIGGS, cfg.FONT["section"]).move_to(UP * 2.0)
    scene.play(FadeIn(not_all, shift=DOWN * 0.1), run_time=0.7)
    scene.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in blocks], lag_ratio=0.35), run_time=2.4)
    scene.play(FadeIn(found, scale=1.06), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(blocks[0], color=cfg.WHITE, scale_factor=1.03, run_time=s)])
