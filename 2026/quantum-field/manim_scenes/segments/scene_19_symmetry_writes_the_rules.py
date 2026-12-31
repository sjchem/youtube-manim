"""Scene 19 — symmetry writes the rules. "Gauge fields carry the
interactions." Three rows build: a photon tile for electromagnetism between
charged matter; eight teal gluon tiles for the strong interaction between
colour charges; W⁺, W⁻ and Z⁰ for the weak interaction, with a beta decay
n → p + e⁻ + ν̄. The gauge group SU(3)_C × SU(2)_L × U(1)_Y is boxed, each
factor coloured like its row. Symmetry as a rule-book: the electron–photon
vertex is allowed (green), a vertex where an electron simply vanishes into
two photons is forbidden (red). Noether (1918): three live symmetry rows —
a clock that ticks on (time → energy), a shape that slides (position →
momentum), a shape that turns (direction → angular momentum).
"""

from manim_scenes.common import *


class Scene19SymmetryWritesTheRules(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "19", "Symmetry writes the rules")
    lead = txt('gauge interactions', cfg.FONT["section"], cfg.WHITE).move_to(UP * 0.3)
    scene.play(FadeIn(lead, shift=UP * 0.15), run_time=0.8)

    # --- 1. Three families of force carriers ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(lead), run_time=0.4)
    em = VGroup(tile(r"\gamma", "photon", cfg.PHOTON, size=1.4, symbol_size=56))
    strong = VGroup(*[tile("g", "gluon", cfg.GLUON, size=1.0, symbol_size=44) for _ in range(8)]).arrange(RIGHT, buff=0.12)
    for g in strong:
        g.label.set_opacity(0)
    weak = VGroup(tile("W^+", "W plus", cfg.CYAN, size=1.4, symbol_size=52), tile("W^-", "W minus", cfg.CYAN, size=1.4, symbol_size=52),
                  tile("Z^0", "Z", cfg.CYAN, size=1.4, symbol_size=52)).arrange(RIGHT, buff=0.15)
    roles = VGroup(txt("electromagnetism · charged matter", cfg.FONT["body"], cfg.PHOTON),
                   txt("strong · colour charge", cfg.FONT["body"], cfg.GLUON),
                   txt("weak · beta decay", cfg.FONT["body"], cfg.CYAN))
    rows = VGroup()
    for icons, role in zip((em, strong, weak), roles):
        row = VGroup(icons, role).arrange(RIGHT, buff=0.5)
        rows.add(row)
    rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
    fit_width(rows, 13.8)
    rows.move_to(DOWN * 0.2)
    scene.play(FadeIn(rows[0], shift=RIGHT * 0.2), run_time=0.8)
    scene.wait(1.6)
    scene.play(LaggedStart(*[FadeIn(g, scale=0.7) for g in strong], lag_ratio=0.12), FadeIn(roles[1]), run_time=1.6)
    eight = txt("8", cfg.FONT["section"], cfg.GLUON).next_to(strong, UP, buff=0.12)
    scene.play(FadeIn(eight), run_time=0.4)
    scene.wait(1.0)
    scene.play(FadeIn(rows[2], shift=RIGHT * 0.2), run_time=0.8)
    beta = eq(r"n \to p + e^- + \bar{\nu}_e", cfg.FONT["body"], cfg.CYAN).move_to(DOWN * 3.4)
    play_in(scene, t, 2, Write(beta), run_time=1.2)

    # --- 2. The gauge symmetry --------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    group = eq([r"SU(3)_C", r"\times", r"SU(2)_L", r"\times", r"U(1)_Y"], cfg.FONT["title"], cfg.WHITE)
    paint(group, {0: cfg.GLUON, 2: cfg.CYAN, 4: cfg.PHOTON})
    framed = boxed(group, cfg.GOLD).move_to(UP * 2.8)
    scene.play(FadeOut(beta), FadeOut(eight), run_time=0.3)
    scene.play(rows.animate.scale(0.85).shift(DOWN * 0.3), run_time=0.4)
    scene.play(Write(group), run_time=1.6)
    play_in(scene, t, 3, FadeIn(framed.frame), run_time=0.6)

    # --- 3. Symmetry restricts couplings -----------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(rows), run_time=0.5)
    v1 = ORIGIN + LEFT * 3.6 + DOWN * 0.6
    allowed = VGroup(fermion_line(v1 + LEFT * 1.4 + DOWN * 1.4, v1), fermion_line(v1, v1 + LEFT * 1.4 + UP * 1.4),
                     photon_line(v1, v1 + RIGHT * 2.0), vertex(v1))
    v2 = RIGHT * 3.4 + DOWN * 0.6
    forbidden = VGroup(fermion_line(v2 + LEFT * 1.4 + DOWN * 1.4, v2), photon_line(v2, v2 + RIGHT * 1.8 + UP * 1.0),
                       photon_line(v2, v2 + RIGHT * 1.8 + DOWN * 1.0), vertex(v2))
    ok = VGroup(check_mark(0.3), txt("allowed", cfg.FONT["body"], cfg.VALID)).arrange(RIGHT, buff=0.25).next_to(allowed, DOWN, buff=0.5)
    no = VGroup(cross_mark(0.26), txt("forbidden", cfg.FONT["body"], cfg.RED)).arrange(RIGHT, buff=0.25).next_to(forbidden, DOWN, buff=0.5)
    scene.play(FadeIn(allowed), FadeIn(ok), run_time=1.0)
    scene.play(FadeIn(forbidden), FadeIn(no), run_time=1.0)
    play_in(scene, t, 4, Indicate(allowed, color=cfg.VALID, scale_factor=1.04),
            Indicate(forbidden, color=cfg.RED, scale_factor=1.04), run_time=0.7)

    # --- 4. Noether: symmetry ↔ conservation -------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(FadeOut(VGroup(framed, allowed, forbidden, ok, no)), run_time=0.6)
    noether = portrait("noether", "Emmy Noether", "1918", height=3.0).move_to(LEFT * 5.4 + UP * 0.4)
    scene.play(FadeIn(noether, shift=RIGHT * 0.2), run_time=0.8)
    clock = Knob(0.0)
    holder = VGroup()
    scene.add(holder)
    drive(holder, clock, 1.0)
    face = Circle(radius=0.42, stroke_color=cfg.WHITE, stroke_width=4, fill_opacity=0)
    slide_anchor = Dot(radius=0.001, fill_opacity=0)
    turn_anchor = Dot(radius=0.001, fill_opacity=0)
    hand = always_redraw(lambda: Line(face.get_center(), face.get_center() + 0.34 * np.array([np.sin(1.4 * clock.value),
                                                                                               np.cos(1.4 * clock.value), 0]),
                                      stroke_color=cfg.GOLD, stroke_width=5))
    slider = always_redraw(lambda: Square(0.6, stroke_color=cfg.CYAN, stroke_width=4, fill_color=cfg.CYAN, fill_opacity=0.25)
                           .move_to(slide_anchor.get_center() + RIGHT * 0.35 * np.sin(1.2 * clock.value)))
    turner = always_redraw(lambda: Triangle(stroke_color=cfg.PURPLE, stroke_width=4, fill_color=cfg.PURPLE, fill_opacity=0.25)
                           .scale(0.38).rotate(0.9 * clock.value).move_to(turn_anchor.get_center()))
    pairs = [("time shift", "energy", VGroup(face, hand)), ("position shift", "momentum", VGroup(slide_anchor, slider)),
             ("rotation", "angular momentum", VGroup(turn_anchor, turner))]
    table = VGroup()
    for k, (sym, law, icon) in enumerate(pairs):
        y = 1.6 - 1.45 * k
        icon_slot = np.array([-1.7, y, 0])
        if k == 0:
            face.move_to(icon_slot)
        elif k == 1:
            slide_anchor.move_to(icon_slot)
        else:
            turn_anchor.move_to(icon_slot)
        left = txt(sym, cfg.FONT["body"], cfg.WHITE).next_to(icon_slot, RIGHT, buff=0.7)
        arrow = Arrow(left.get_right() + RIGHT * 0.15, left.get_right() + RIGHT * 1.15, buff=0, color=cfg.MUTED, stroke_width=5)
        right = txt(law, cfg.FONT["body"], cfg.VALID).next_to(arrow, RIGHT, buff=0.2)
        table.add(VGroup(icon, left, arrow, right))
    for row in table:
        scene.play(FadeIn(row, shift=RIGHT * 0.15), run_time=0.9)
        scene.wait(2.8)

    # --- 5. Written in symmetry ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    final = result_label('symmetry', cfg.GOLD, cfg.FONT["section"]).move_to(DOWN * 3.3)
    scene.play(FadeIn(final, shift=UP * 0.15), run_time=0.8)
    finish(scene, t)
