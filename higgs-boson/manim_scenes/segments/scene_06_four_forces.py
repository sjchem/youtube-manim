"""Sequence 06 — four forces and their messengers. A "1960s" chip and four
panels, one per force. Gravity: a planet with a moon on a live orbit.
Electromagnetism: a small atom that gives off a gold photon. Strong: a
schematic proton whose two up quarks and one down quark jiggle on curly rose
gluon lines. Weak: a down quark turns into an up quark (a coral d → u), with a
small Sun glowing ("helps power the Sun"). Then two electrons trade a gold
photon packet back and forth and drift apart, with an on-screen note that the
skaters are an analogy. Finally the messengers line up beside their forces:
γ for electromagnetism, g for the strong force, and W⁺, W⁻ and Z in amber for
the weak force. Their centres are spaced explicitly so the glows and the
Z particle stay inside the frame, including entrance and emphasis animations.
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene06FourForces(Scene):
    def construct(self) -> None:
        play_scene(self)


SPOTS = {"gravity": LEFT * 3.45 + UP * 1.45, "electromagnetism": RIGHT * 3.45 + UP * 1.45,
         "strong": LEFT * 3.45 + DOWN * 1.75, "weak": RIGHT * 3.45 + DOWN * 1.75}
COLORS = {"gravity": cfg.MUTED, "electromagnetism": cfg.LIGHT, "strong": cfg.STRONG, "weak": cfg.WEAK}


def force_card(name: str) -> VGroup:
    back = panel(6.4, 2.85, COLORS[name], 0.7).move_to(SPOTS[name])
    label = txt(name, cfg.FONT["label"], COLORS[name] if name != "gravity" else cfg.WHITE)
    label.move_to(back.get_corner(UL) + RIGHT * (0.3 + label.width / 2) + DOWN * 0.38)
    card = VGroup(back, label)
    card.back, card.label = back, label
    return card


def play_scene(scene: Scene) -> None:
    t = start(scene, "06")
    clock = Knob(0.0)
    motor = VGroup()
    scene.add(motor)
    drive(motor, clock, 1.0)

    # --- 0. The 1960s: four forces --------------------------------------------------------------------------------
    era = chip("the 1960s", cfg.GOLD, cfg.FONT["label"]).move_to(UP * 3.55)
    cards = {k: force_card(k) for k in SPOTS}
    scene.play(FadeIn(era, shift=DOWN * 0.15), run_time=0.8)
    play_in(scene, t, 1, LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards.values()], lag_ratio=0.3), run_time=2.4)

    # --- 1. Gravity and electromagnetism -------------------------------------------------------------------------------
    beat(scene, t, 1)
    g0 = SPOTS["gravity"] + RIGHT * 0.9 + DOWN * 0.25
    planet = bead(g0, "#4C7BD9", 0.42, glow=0.4)
    orbit = Ellipse(width=3.0, height=1.3, stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.5).move_to(g0)
    moon = bead(g0 + RIGHT * 1.5, cfg.STEEL, 0.13, glow=0.2)
    moon.add_updater(lambda m: m.move_to(g0 + np.array([1.5 * np.cos(1.3 * clock.value), 0.65 * np.sin(1.3 * clock.value), 0])))
    scene.play(FadeIn(orbit), FadeIn(planet, scale=0.6), FadeIn(moon), run_time=1.0)
    e0 = SPOTS["electromagnetism"] + LEFT * 1.4 + DOWN * 0.25
    atom = atom_view(e0, 0.75)
    glint = always_redraw(lambda: photon_wave(e0 + RIGHT * (0.9 + 0.9 * (clock.value % 2.0)),
                                              e0 + RIGHT * (2.3 + 0.9 * (clock.value % 2.0)), cfg.LIGHT, cycles=3,
                                              amp=0.15, width=4))
    cue(scene, t, beat_time(scene, 1) + 3.6)
    scene.play(FadeIn(atom, scale=0.8), run_time=0.9)
    scene.add(glint)
    play_in(scene, t, 2, Indicate(cards["electromagnetism"].label, color=cfg.WHITE, scale_factor=1.08), run_time=1.0)

    # --- 2. The strong and weak forces --------------------------------------------------------------------------------
    beat(scene, t, 2)
    proton = proton_view(SPOTS["strong"] + RIGHT * 0.9 + DOWN * 0.2, 1.05, clock)
    scene.play(FadeIn(proton, scale=0.85), run_time=1.0)
    cue(scene, t, beat_time(scene, 2) + 5.0)
    w0 = SPOTS["weak"] + DOWN * 0.2
    down = token("d", 0.38).move_to(w0 + LEFT * 1.6)
    up = token("u", 0.38).move_to(w0 + LEFT * 0.1)
    turn = Arrow(w0 + LEFT * 1.15, w0 + LEFT * 0.55, buff=0, color=cfg.WEAK, stroke_width=5, max_tip_length_to_length_ratio=0.35)
    sun = VGroup(halo(0.85, cfg.GOLD, layers=8, peak_opacity=0.3), bead(ORIGIN, cfg.GOLD, 0.34, glow=0.8)).move_to(w0 + RIGHT * 1.9)
    sun_tag = txt("powers the Sun", cfg.FONT["tiny"], cfg.GOLD).next_to(sun, DOWN, buff=0.08)
    scene.play(FadeIn(down, scale=1.1), run_time=0.6)
    scene.play(GrowArrow(turn), TransformFromCopy(down, up), run_time=1.0)
    play_in(scene, t, 3, FadeIn(sun, scale=0.6), FadeIn(sun_tag), run_time=1.0)

    # --- 3. Forces are carried by particles: two electrons trade photons ----------------------------------------------
    beat(scene, t, 3)
    for m in (moon, glint, proton.strings, *proton.quarks):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(era, *cards.values(), planet, orbit, moon, atom, glint, proton, down, up, turn, sun, sun_tag)),
               run_time=0.8)
    gap = Knob(1.4)
    left_e, right_e = token("e", 0.55), token("e", 0.55)
    left_e.add_updater(lambda m: m.move_to(LEFT * gap.value + UP * 0.2))
    right_e.add_updater(lambda m: m.move_to(RIGHT * gap.value + UP * 0.2))
    toss = Knob(0.0)

    def packet() -> VMobject:
        u = toss.value % 1.0
        leg = int(toss.value) % 2
        a, b = -gap.value + 0.6, gap.value - 0.6
        x = a + (b - a) * u if leg == 0 else b - (b - a) * u
        if toss.value <= 0.0 or toss.value >= 3.0:
            return VMobject()
        return photon_wave([x - 0.5, 0.2, 0], [x + 0.5, 0.2, 0], cfg.LIGHT, cycles=2.5, amp=0.16, width=5)

    ball = always_redraw(packet)
    scene.play(FadeIn(left_e), FadeIn(right_e), run_time=0.7)
    scene.add(ball)
    trade = txt("trading photons", cfg.FONT["label"], cfg.LIGHT).move_to(DOWN * 1.3)
    analogy = chip("like skaters tossing a ball (an analogy)", cfg.MUTED, cfg.FONT["small"]).move_to(DOWN * 2.6)
    scene.play(toss.to(motor, 1.0, rate_func=linear), gap.to(motor, 2.0), FadeIn(trade), run_time=1.6)
    scene.play(toss.to(motor, 2.0, rate_func=linear), gap.to(motor, 2.8), FadeIn(analogy), run_time=1.6)
    play_in(scene, t, 4, toss.to(motor, 2.99, rate_func=linear), gap.to(motor, 3.8), run_time=1.6)

    # --- 4. The messengers ---------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    for m in (left_e, right_e, ball):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(left_e, right_e, ball, trade, analogy)), run_time=0.6)
    rows = [("electromagnetism", cfg.LIGHT, ["gamma"], ["photon"]),
            ("strong force", cfg.STRONG, ["g"], ["gluons"]),
            ("weak force", cfg.WEAK, ["Wp", "Wm", "Z"], ["", "", ""])]
    table = VGroup()
    for k, (name, color, kinds, words) in enumerate(rows):
        y = 1.8 - 1.75 * k
        label = txt(name, cfg.FONT["body"], color).move_to([-3.4, y, 0])
        arrow = Arrow([-0.8, y, 0], [0.2, y, 0], buff=0, color=cfg.MUTED, stroke_width=4, max_tip_length_to_length_ratio=0.3)
        # Space the particle centres, not the wide decorative glow bounds.
        # Reserve room for the enlarged entrance and final emphasis as well.
        tokens = VGroup(*[token(kind, 0.55).move_to([1.7 + 2.1 * index, y, 0])
                          for index, kind in enumerate(kinds)])
        for particle in tokens:
            particle.keep_in_frame = True
        extra = VGroup(*[txt(w, cfg.FONT["small"], color).next_to(tok, RIGHT, buff=0.3) for w, tok in zip(words, tokens) if w])
        table.add(VGroup(label, arrow, tokens, extra))
    for k, row in enumerate(table):
        scene.play(FadeIn(row[0], shift=RIGHT * 0.15), GrowArrow(row[1]),
                   LaggedStart(*[FadeIn(tok, scale=1.3) for tok in row[2]], lag_ratio=0.25), FadeIn(row[3]),
                   run_time=1.0)
        if k == 1:
            cue(scene, t, beat_time(scene, 4) + 5.6)
    motor.clear_updaters()
    finish(scene, t, fill=lambda s: [Indicate(table[2][2], color=cfg.WHITE, scale_factor=1.08, run_time=s)])
