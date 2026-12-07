"""Sequence 33 — a finished map with blank spaces. The Standard Model fills in
as a table of beads: three generations of quarks and leptons, the force carriers,
and the violet Higgs placed last with a green check, "every predicted particle:
found". The table shrinks to the left; six blank cards marked "?" appear: six
open mysteries. Mystery one, the couplings: a huge glowing top quark beside a
tiny electron, "≈ 340 000× stronger grip on the Higgs field" (computed from the
masses), "why?". Mystery two, neutrinos: an electron beside a barely-there
neutrino, "at least a million times lighter" (from the KATRIN limit), with "Higgs
field?" or "something new?". Mystery three, dark matter: a spinning galaxy of
dots inside a dim dark halo, "most matter: invisible", and a dashed bridge from
the Higgs bead with a "?".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene33BlankSpaces(Scene):
    def construct(self) -> None:
        play_scene(self)


TABLE = [  # (kind, symbol, column, row) — three generations, then force carriers
    ("u", "u", 0, 0), ("c", "c", 1, 0), ("t", "t", 2, 0),
    ("d", "d", 0, 1), ("s", "s", 1, 1), ("b", "b", 2, 1),
    ("e", r"e", 0, 2), ("mu", r"\mu", 1, 2), ("tau", r"\tau", 2, 2),
    ("nu", r"\nu_e", 0, 3), ("nu", r"\nu_\mu", 1, 3), ("nu", r"\nu_\tau", 2, 3),
    ("g", "g", 3, 0), ("gamma", r"\gamma", 3, 1), ("Z", "Z", 3, 2), ("W", "W", 3, 3),
]


def standard_model(cell: float = 1.05, radius: float = 0.4) -> tuple[VGroup, VGroup]:
    beads = VGroup()
    for kind, symbol, col, row in TABLE:
        color = cfg.QUARK if row < 2 and col < 3 else None
        beads.add(token(kind, radius, glow=0.35, symbol=symbol, color=color).move_to(
            RIGHT * (col * cell + (0.25 if col == 3 else 0)) + DOWN * row * cell))
    higgs = token("H", radius * 1.15, glow=0.8).move_to(RIGHT * (4 * cell + 0.6) + DOWN * 1.5 * cell)
    return beads, higgs


def galaxy(at, clock: Knob, *, count: int = 240, radius: float = 2.2, seed: int = 33) -> VMobject:
    rng = np.random.default_rng(cfg.SEED + seed)
    arm = rng.integers(0, 2, count)
    r = radius * np.sqrt(rng.uniform(0.02, 1, count))
    phase = arm * PI + 2.2 * r / radius + rng.normal(0, 0.25, count)
    at = np.asarray(at, dtype=float)

    def build():
        a = phase + clock.value * 0.6 / (0.4 + r)
        g = VGroup(*[Dot(at + np.array([ri * np.cos(ai), 0.55 * ri * np.sin(ai), 0]), radius=0.042,
                         color=cfg.WHITE if ri < 0.5 else cfg.LIGHT, fill_opacity=0.85) for ri, ai in zip(r, a)])
        decorative(g)
        return g

    return always_redraw(build)


def play_scene(scene: Scene) -> None:
    t = start(scene, "33")

    # --- 0. The Standard Model, completed -----------------------------------------------------------------------------------------
    beads, higgs = standard_model()
    table = VGroup(beads, higgs).move_to(LEFT * 0.4 + DOWN * 0.3)
    name = result_label("the Standard Model", cfg.WHITE, cfg.FONT["section"]).move_to(UP * 3.0)
    scene.play(FadeIn(name, shift=DOWN * 0.1), LaggedStart(*[FadeIn(b, scale=0.6) for b in beads], lag_ratio=0.06),
               run_time=2.4)
    scene.play(FadeIn(higgs, scale=1.6), run_time=0.9)
    tick = check_mark(0.4).next_to(higgs, UP, buff=0.35)
    cue(scene, t, 5.4)
    found = txt("every predicted particle: found", cfg.FONT["label"], cfg.GREEN).move_to(DOWN * 3.2)
    fit_width(found, 12.0)
    scene.play(Create(tick), Flash(higgs, color=cfg.HIGGS, line_length=0.35, num_lines=14), run_time=0.8)
    play_in(scene, t, 1, FadeIn(found, shift=UP * 0.1), run_time=0.8)

    # --- 1. Six blank spaces ----------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(VGroup(name, found, tick)), table.animate.scale(0.62).move_to(LEFT * 4.2 + DOWN * 0.1), run_time=1.0)
    cards = VGroup()
    for k in range(6):
        box = RoundedRectangle(corner_radius=0.15, width=1.6, height=2.0, stroke_color=cfg.GOLD, stroke_width=3,
                               fill_color=cfg.PANEL, fill_opacity=0.9)
        cards.add(VGroup(box, txt("?", cfg.FONT["hero"], cfg.GOLD).move_to(box),
                         txt(f"{k + 1}", cfg.FONT["small"], cfg.MUTED).next_to(box.get_corner(UL), DR, buff=0.12)))
    cards.arrange_in_grid(rows=2, cols=3, buff=0.35).move_to(RIGHT * 2.8 + DOWN * 0.1)
    six = result_label("new mysteries", cfg.GOLD, cfg.FONT["section"]).move_to(UP * 3.0)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards], lag_ratio=0.12), run_time=1.6)
    play_in(scene, t, 2, FadeIn(six, shift=DOWN * 0.1), run_time=0.8)

    # --- 2. Mystery one: the couplings ------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    head = chip("1 · the couplings", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.0)
    scene.play(FadeOut(VGroup(table, cards)), fade_through(six, head), run_time=0.9)
    scene.remove(six)
    top = token("t", 1.25, glow=0.9).move_to(LEFT * 3.0 + DOWN * 0.1)
    electron = token("e", 0.22, glow=0.4).move_to(RIGHT * 0.6 + DOWN * 0.1)
    names = VGroup(txt("top quark", cfg.FONT["label"], cfg.QUARK).move_to(LEFT * 3.0 + DOWN * 2.0),
                   txt("electron", cfg.FONT["label"], cfg.LEPTON).move_to(RIGHT * 0.6 + DOWN * 0.9))
    scene.play(FadeIn(top, scale=0.6), FadeIn(electron, scale=0.6), FadeIn(names), run_time=1.0)
    ratio = round(pm.top_to_electron(), -4)
    grip = VGroup(txt(f"≈ {fx(ratio, 0)}×".replace(f"{ratio:.0f}", f"{ratio:,.0f}".replace(",", " ")), cfg.FONT["section"], cfg.HIGGS),
                  txt("stronger grip on", cfg.FONT["label"], cfg.WHITE),
                  txt("the Higgs field", cfg.FONT["label"], cfg.WHITE)).arrange(DOWN, buff=0.18).move_to(RIGHT * 4.3 + UP * 0.3)
    cue(scene, t, beat_time(scene, 2) + 4.0)
    scene.play(FadeIn(grip, shift=LEFT * 0.1), run_time=0.9)
    why = result_label("why? nobody knows", cfg.GOLD, cfg.FONT["label"]).move_to(DOWN * 2.8)
    cue(scene, t, beat_time(scene, 2) + 8.4)
    play_in(scene, t, 3, FadeIn(why, shift=UP * 0.1), run_time=0.8)

    # --- 3. Mystery two: neutrinos --------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    head2 = chip("2 · neutrinos", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.0)
    scene.play(FadeOut(VGroup(top, names, grip, why)), fade_through(head, head2), electron.animate.scale(2.6).move_to(LEFT * 3.6),
               run_time=1.0)
    scene.remove(head)
    nu = token("nu", 0.07, glow=0.2, symbol=" ").move_to(LEFT * 0.4)
    nu_glow = halo(0.5, cfg.LEPTON, layers=6, peak_opacity=0.08).move_to(nu)
    decorative(nu_glow)
    labels = VGroup(txt("electron", cfg.FONT["label"], cfg.LEPTON).next_to(electron, DOWN, buff=0.5),
                    txt("neutrino", cfg.FONT["label"], cfg.LEPTON).move_to(LEFT * 0.4 + DOWN * 1.1))
    scene.play(FadeIn(nu_glow), FadeIn(nu), FadeIn(labels), run_time=0.9)
    lighter = VGroup(txt("at least", cfg.FONT["label"], cfg.WHITE),
                     txt("a million × lighter", cfg.FONT["body"], cfg.LEPTON)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.8 + UP * 1.1)
    scene.play(FadeIn(lighter, shift=LEFT * 0.1), run_time=0.8)
    options = VGroup(chip("the Higgs field?", cfg.HIGGS, cfg.FONT["label"]), txt("or", cfg.FONT["label"], cfg.MUTED),
                     chip("something new?", cfg.GOLD, cfg.FONT["label"])).arrange(RIGHT, buff=0.3).move_to(RIGHT * 1.8 + DOWN * 2.5)
    fit_width(options, 8.4)
    cue(scene, t, beat_time(scene, 3) + 6.4)
    play_in(scene, t, 4, LaggedStart(*[FadeIn(o, shift=UP * 0.1) for o in options], lag_ratio=0.3), run_time=1.2)

    # --- 4. Mystery three: dark matter -------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    head3 = chip("3 · dark matter", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.0)
    scene.play(FadeOut(VGroup(electron, nu, nu_glow, labels, lighter, options)), fade_through(head2, head3), run_time=0.8)
    scene.remove(head2)
    clock = Knob(0.0)
    centre = LEFT * 2.6 + DOWN * 0.2
    dark = VGroup(halo(2.7, cfg.VIOLET, layers=10, peak_opacity=0.1).move_to(centre),
                  DashedVMobject(Circle(radius=2.6, stroke_color=cfg.VIOLET, stroke_width=2.5).move_to(centre), num_dashes=40))
    decorative(dark[0])
    stars = galaxy(centre, clock)
    drive(stars, clock, 1.0)
    scene.play(FadeIn(dark), run_time=0.8)
    scene.add(stars)
    invisible = VGroup(txt("most matter:", cfg.FONT["label"], cfg.WHITE),
                       txt("invisible", cfg.FONT["section"], cfg.VIOLET)).arrange(DOWN, buff=0.15).move_to(RIGHT * 3.4 + UP * 1.4)
    scene.play(FadeIn(invisible, shift=LEFT * 0.1), run_time=0.8)
    h = token("H", 0.45, glow=0.8).move_to(RIGHT * 3.4 + DOWN * 1.6)
    bridge = DashedLine(h.get_left() + LEFT * 0.2, dark[1].get_right() + LEFT * 0.4, color=cfg.HIGGS, stroke_width=4,
                        dash_length=0.15)
    q = txt("a bridge?", cfg.FONT["label"], cfg.HIGGS).next_to(bridge, DOWN, buff=0.25)
    cue(scene, t, beat_time(scene, 4) + 4.6)
    scene.play(FadeIn(h, scale=0.7), Create(bridge), FadeIn(q), run_time=1.2)
    finish(scene, t, fill=lambda s: [Indicate(h, color=cfg.WHITE, scale_factor=1.1, run_time=s)])
    stars.clear_updaters()
