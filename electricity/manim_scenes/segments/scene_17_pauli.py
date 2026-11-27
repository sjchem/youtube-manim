"""Scene 17 — the exclusion principle. A disconnected copper bar full of
jittering electrons and a question: why no current by itself? Wolfgang
Pauli's portrait (1925) and his rule. One orbital box takes a spin-up and a
spin-down electron; a third bounces off with a red cross; s = ½. Chips name
what the rule explains. Cooling toward absolute zero: the classical guess
piles every electron at the bottom (red); quantum mechanics stacks them two
per level, rung by rung, up to a gold dashed line: the Fermi energy.
"""

from manim_scenes.common import *

LEVELS = 9


class Scene17Pauli(Scene):
    def construct(self) -> None:
        play_scene(self)


def spin_arrow(at, up: bool = True, color: str = cfg.ELECTRON, size: float = 0.32) -> VGroup:
    d = UP if up else DOWN
    arrow = Arrow(np.asarray(at) - d * size, np.asarray(at) + d * size, buff=0, color=color, stroke_width=7,
                  max_tip_length_to_length_ratio=0.45)
    return VGroup(glow_dot(at, color, 0.07, reach=3.5), arrow)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "17", "The exclusion principle")
    bar = RoundedRectangle(width=11.0, height=1.8, corner_radius=0.4, stroke_color=cfg.COPPER, stroke_width=4,
                           fill_color=cfg.COPPER, fill_opacity=0.18).move_to(DOWN * 0.4)
    clock = Knob(0.0)
    rng = np.random.default_rng(cfg.SEED + 17)
    base = np.column_stack([rng.uniform(-5.1, 5.1, 60), rng.uniform(-0.7, 0.7, 60)])
    freq = rng.uniform(2, 5, (60, 2))
    phase = rng.random((60, 2)) * 2 * PI
    dots = VGroup(*[electron_dot(ORIGIN, 0.08) for _ in range(60)])

    def jitter(m):
        p = base + 0.14 * np.sin(freq * clock.value + phase)
        for d, (x, y) in zip(m, p):
            d.move_to([x, y - 0.4, 0])

    jitter(dots)
    dots.add_updater(jitter)
    drive(dots, clock, 1.0)
    scene.play(FadeIn(bar), FadeIn(dots), run_time=1.0)
    q = eq(r"\text{disconnected:}\quad I = 0\ ?", cfg.FONT["section"], cfg.WHITE).move_to(DOWN * 2.8)
    scene.play(Write(q), run_time=1.2)

    # --- 2. Pauli ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    dots.clear_updaters()
    clear(scene, run_time=0.5)
    pauli = portrait("pauli", "Wolfgang Pauli", pm.HISTORY["pauli"], height=3.8).move_to(LEFT * 4.2 + UP * 0.1)
    rule = VGroup(txt("Two identical fermions", cfg.FONT["section"], cfg.WHITE),
                  txt("cannot occupy the same", cfg.FONT["section"], cfg.WHITE),
                  txt("complete quantum state.", cfg.FONT["section"], cfg.QUANTUM)).arrange(DOWN, buff=0.2)
    rule.move_to(RIGHT * 2.8 + UP * 0.2)
    fit_width(rule, 7.6)
    scene.play(FadeIn(pauli, shift=RIGHT * 0.2), run_time=0.9)
    scene.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in rule], lag_ratio=0.35), run_time=1.6)

    # --- 3. Two per orbital, never a third -------------------------------------------------------------------------
    beat(scene, t, 2)
    clear(scene, run_time=0.5)
    box = RoundedRectangle(width=4.0, height=2.6, corner_radius=0.2, stroke_color=cfg.STATE, stroke_width=5,
                           fill_color=cfg.PANEL, fill_opacity=0.8).move_to(LEFT * 1.0)
    up = spin_arrow(LEFT * 1.8, True, size=0.45)
    down = spin_arrow(LEFT * 0.2, False, size=0.45)
    spin = eq(r"s = \tfrac12", cfg.FONT["title"], cfg.ELECTRON).move_to(LEFT * 1.0 + UP * 2.6)
    orbital = txt("one spatial orbital", cfg.FONT["body"], cfg.STATE).next_to(box, DOWN, buff=0.35)
    scene.play(Create(box), FadeIn(orbital), Write(spin), run_time=1.0)
    scene.play(FadeIn(up, shift=DOWN * 0.4), run_time=0.6)
    scene.play(FadeIn(down, shift=DOWN * 0.4), run_time=0.6)
    third = spin_arrow(RIGHT * 4.4, True, size=0.45)
    scene.play(FadeIn(third), run_time=0.4)
    scene.play(third.animate.move_to(RIGHT * 1.5), run_time=0.7, rate_func=rate_functions.ease_in_quad)
    scene.play(third.animate.move_to(RIGHT * 4.6 + UP * 0.6), run_time=0.7, rate_func=rate_functions.ease_out_quad)
    no = cross_mark(0.35).next_to(third, UP, buff=0.2)
    never = txt("never a third", cfg.FONT["body"], cfg.RED).next_to(no, UP, buff=0.2)
    scene.play(Create(no), FadeIn(never), run_time=0.7)

    # --- 4. What the rule explains ------------------------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    explains = VGroup(chip("atoms", cfg.STATE, cfg.FONT["body"]), chip("the periodic table", cfg.STATE, cfg.FONT["body"]),
                      chip("solids", cfg.STATE, cfg.FONT["body"])).arrange(RIGHT, buff=0.6)
    scene.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in explains], lag_ratio=0.35), run_time=1.4)

    # --- 5. Cool it down: the classical guess ---------------------------------------------------------------------------
    beat(scene, t, 4)
    clear(scene, run_time=0.5)
    ys = np.linspace(-2.6, 2.2, LEVELS)
    ladder = VGroup(*[level(y, -1.6, 1.6, cfg.MUTED, 3) for y in ys]).shift(RIGHT * 2.4)
    temp = Knob(1.0)
    thermo = bar_meter(lambda: temp.value, 1.0, at=LEFT * 5.0 + DOWN * 0.2, height=4.0, width=0.5, color=cfg.HEAT, label="T")
    scene.play(FadeIn(ladder), FadeIn(thermo), run_time=0.7)
    scene.play(temp.to(thermo, 0.02), run_time=1.4)
    pile = VGroup(*[electron_dot([2.4 + (k - 8.5) * 0.17, ys[0] + 0.18, 0], 0.08) for k in range(18)])
    guess = txt("classical guess: all at rest", cfg.FONT["body"], cfg.RED).move_to(UP * 3.0 + RIGHT * 2.4)
    scene.play(FadeIn(pile), FadeIn(guess), run_time=0.8)

    # --- 6. Quantum: they stack up, two per level -----------------------------------------------------------------------
    beat(scene, t, 5)
    stacked_e = VGroup()
    for k in range(18):
        lvl, side = divmod(k, 2)
        stacked_e.add(spin_arrow([2.4 + (side - 0.5) * 0.9, ys[lvl] + 0.0, 0], side == 0, size=0.2))
    scene.play(FadeOut(guess), run_time=0.3)
    scene.play(*[ReplacementTransform(pile[k], stacked_e[k]) for k in range(18)], run_time=3.0,
               lag_ratio=0.08)
    two = txt("two per level", cfg.FONT["body"], cfg.ELECTRON).move_to(RIGHT * 5.7 + DOWN * 0.6)
    scene.play(FadeIn(two), run_time=0.6)

    # --- 7. The Fermi energy ----------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    ef = fermi_line(ys[8] + 0.35, 0.8, 4.0)
    scene.play(Create(ef), run_time=0.8)
    name = result_label("the Fermi energy", cfg.GOLD, cfg.FONT["section"]).move_to(LEFT * 3.4 + UP * 2.55)
    scene.play(FadeIn(name, shift=RIGHT * 0.15), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(ef, color=cfg.WHITE, scale_factor=1.02)])
