"""Scene 10 — Two kinds of current.

A panel of metal (``DriftPanel``, ``pm.METAL_DRIFT``, illustrative speeds): a
faint lattice of zinc cores with gold electrons zigzagging at random; one
electron leaves a gold trail. A rose field arrow "E" points right; the
electrons' slow net drift shows as a gold arrow pointing left ("slow, steady
drift"); name: "electronic conduction". The panel becomes a solution
(``pm.ION_DRIFT``): green positive ions drift right, violet negative ions left,
"both carry current"; name: "ionic conduction". A separate nerve fibre shot
shows an advancing pulse and ions moving inward.
The 3D cell (``cell_stage``): electrons run round the wire while ions cross the
bridge; compact oxidation and reduction labels identify the two electrodes.
The chip "one continuous circuit" ties the paths together. Prediction: "Which
way does conventional current flow in the wire?" with a countdown. Reveal: a
white arrow "conventional current I" from copper to zinc above the wire, and
a gold arrow "e⁻" from zinc to copper beneath it.
"""

from manim_scenes.lesson_flow import *


class Scene10TwoCurrents(Scene):
    def construct(self) -> None:
        play_scene(self)


class Nerve(VGroup):
    """A schematic nerve fibre: a pulse runs along it while Na⁺ dots slip in at the pulse."""

    def __init__(self, at=ORIGIN, length: float = 6.4) -> None:
        super().__init__()
        tube = RoundedRectangle(width=length, height=0.62, corner_radius=0.31, stroke_color=cfg.MUTED,
                                stroke_width=3, fill_color=cfg.PANEL_2, fill_opacity=1)
        self.add(tube)
        self.move_to(at)
        left = tube.get_left()[0] + 0.4
        right = tube.get_right()[0] - 0.4
        y = tube.get_y()
        clock = ValueTracker(0.0)
        pulse = Ellipse(width=0.9, height=0.5, stroke_width=0, fill_color=cfg.CATION, fill_opacity=0.5)
        na = VGroup(*[Dot(radius=0.07, color=cfg.CATION) for _ in range(4)])

        def run(m, dt):
            clock.increment_value(dt)
            s = (0.3 * clock.get_value()) % 1.0
            x = left + (right - left) * s
            strength = min(1.0, s / 0.08, (1.0 - s) / 0.08)
            pulse.move_to([x, y, 0]).set_fill(opacity=0.6 * strength)
            for i, dot in enumerate(na):
                side = 1 if i % 2 == 0 else -1
                k = ((2.0 * clock.get_value() + i * 0.25) % 1.0)
                dot.move_to([x + 0.18 * (i - 1.5), y + side * (0.62 - 0.45 * k), 0])
                dot.set_opacity(strength * min(1.0, k / 0.14, (1.0 - k) / 0.16))

        run(pulse, 0.0)
        pulse.add_updater(run)
        self.add(pulse, na)
        self.pulse = pulse


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "Two kinds of current")
    M, I = pm.METAL_DRIFT, pm.ION_DRIFT

    # --- 0. in a metal: random zigzags, slow drift ------------------------------------------------------------------------------
    clock = ValueTracker(0.0)
    clock.add_updater(lambda m, dt: m.increment_value(dt))
    scene.add(clock)
    metal = DriftPanel(M, clock.get_value, at=[0.0, -0.2, 0], scale=1.45, lattice=True, trail=60)
    metal_t = txt("inside a metal", cfg.FONT["body"], cfg.ZINC).next_to(metal, UP, buff=0.35)
    scene.play(FadeIn(metal), run_time=0.8)
    scene.play(FadeIn(metal_t), run_time=0.5)
    scene.wait(4.0)
    field = Arrow(metal.frame.get_left() + LEFT * 2.1, metal.frame.get_left() + LEFT * 0.25,
                  buff=0, color=cfg.VOLTAGE, stroke_width=7, max_tip_length_to_length_ratio=0.2)
    field_t = eq(r"\vec E", cfg.FONT["body"], cfg.VOLTAGE).next_to(field, UP, buff=0.2)
    drift = Arrow(metal.frame.get_corner(DR) + DOWN * 0.95 + LEFT * 0.2, metal.frame.get_corner(DR) + DOWN * 0.95 + LEFT * 2.6,
                  buff=0, color=cfg.ELECTRON, stroke_width=8, max_tip_length_to_length_ratio=0.2)
    drift_t = txt("slow, steady drift", cfg.FONT["small"], cfg.ELECTRON).next_to(drift, LEFT, buff=0.25)
    scene.play(FadeOut(metal_t), FadeIn(field), FadeIn(field_t), run_time=0.7)
    scene.wait(1.9)
    scene.play(GrowArrow(drift), FadeIn(drift_t), run_time=0.7)
    electronic = result_label("electronic conduction", cfg.ELECTRON, cfg.FONT["section"]).move_to([0, 3.0, 0])
    play_in(scene, t, 1, FadeIn(electronic, shift=DOWN * 0.1), run_time=0.7)

    # --- 1. in a solution: ions both ways; nerves ------------------------------------------------------------------------------
    beat(scene, t, 1)
    ions = DriftPanel(I, clock.get_value, at=[0.0, 0.1, 0], scale=1.3, pos_color=cfg.CATION, neg_color=cfg.ANION)
    scene.play(FadeOut(VGroup(metal, drift, drift_t, electronic)), run_time=0.6)
    sol_t = txt("inside a solution", cfg.FONT["body"], cfg.LIQUID).move_to([0, 3.0, 0])
    field.generate_target()
    field.target.shift(ions.frame.get_left() + LEFT * 0.25 - field.get_end())
    scene.play(FadeIn(ions), FadeIn(sol_t), MoveToTarget(field),
               field_t.animate.next_to(field.target, UP, buff=0.2), run_time=0.9)
    scene.wait(1.6)
    right = Arrow(ORIGIN, RIGHT * 1.6, buff=0, color=cfg.CATION, stroke_width=7, max_tip_length_to_length_ratio=0.22)
    left = Arrow(ORIGIN, LEFT * 1.6, buff=0, color=cfg.ANION, stroke_width=7, max_tip_length_to_length_ratio=0.22)
    right_t = txt("+ ions", cfg.FONT["small"], cfg.CATION)
    left_t = txt("− ions", cfg.FONT["small"], cfg.ANION)
    pair = VGroup(VGroup(left_t, left).arrange(RIGHT, buff=0.2), VGroup(right, right_t).arrange(RIGHT, buff=0.2))
    pair.arrange(RIGHT, buff=0.6).next_to(ions, DOWN, buff=0.3)
    scene.play(FadeIn(pair), run_time=0.7)
    scene.wait(1.2)
    ionic = result_label("ionic conduction", cfg.CATION, cfg.FONT["section"]).move_to([0, 3.0, 0])
    scene.play(FadeOut(sol_t), run_time=0.3)
    scene.play(FadeIn(ionic, shift=DOWN * 0.1), run_time=0.5)
    scene.wait(0.6)
    scene.play(FadeOut(VGroup(ions, field, field_t, ionic, pair)), run_time=0.4)
    ions.clear_updaters()
    clock.clear_updaters()
    scene.remove(clock)

    nerve = Nerve([0.0, -0.05, 0], length=8.4)
    nerve_title = txt("Nerve signals", cfg.FONT["section"], cfg.CATION).move_to([0, 1.58, 0])
    nerve_ions = note("Na⁺ and K⁺ ions", cfg.MUTED).move_to([0, -1.32, 0])
    scene.play(FadeIn(nerve), FadeIn(nerve_title), FadeIn(nerve_ions), run_time=0.7)

    # --- 2. the electrodes hand the current over -----------------------------------------------------------------------------
    beat(scene, t, 2)
    nerve.pulse.clear_updaters()
    scene.play(FadeOut(VGroup(nerve, nerve_title, nerve_ions)), run_time=0.6)
    cell, ns = cell_stage(at=[0.0, -0.75, 0], zoom=1.05, yaw=0.14, pitch=0.24, bulb_height=1.36)
    ns.current.value = 1.0
    show(scene, cell, 0.7)
    feed = ns.label(txt("Oxidation", cfg.FONT["body"], cfg.OXIDATION),
                    [CELL.xl - CELL.radius, -0.9, 0.0], LEFT * 1.90)
    take = ns.label(txt("Reduction", cfg.FONT["body"], cfg.REDUCTION),
                    [CELL.xr + CELL.radius, -0.9, 0.0], RIGHT * 1.82)
    scene.play(cell.fade(feed, 1.0), run_time=0.6)
    scene.wait(0.8)
    scene.play(cell.fade(take, 1.0), run_time=0.6)
    loop = chip("one continuous circuit", cfg.GOLD, cfg.FONT["body"]).move_to([0, 3.24, 0])
    play_in(scene, t, 3, FadeIn(loop, shift=DOWN * 0.1), *cell.turn(yaw=0.2), run_time=0.8)

    # --- 3. predict: conventional current? -------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(loop), cell.fade(feed, 0.0), cell.fade(take, 0.0), run_time=0.4)
    ask = lines("Which way does conventional", "current flow in the wire?", color=cfg.GOLD, size=cfg.FONT["body"])
    ask.move_to([0, 3.32, 0])
    scene.play(FadeIn(ask, shift=DOWN * 0.1), run_time=0.6)
    countdown(scene, [5.6, 0.6, 0], 3)
    beat(scene, t, 4)

    # --- 4. opposite to the electrons ----------------------------------------------------------------------------------------
    scene.play(FadeOut(ask), run_time=0.4)
    conv = Vector([-0.9, 2.5, -0.1], [-2.6, 2.5, -0.1], cfg.CURRENT, width=0.1, tip=0.34)
    elec = Vector([-2.6, 1.55, -0.1], [-0.9, 1.55, -0.1], cfg.ELECTRON, width=0.1, tip=0.34)
    for v in (conv, elec):
        v.presence = 0.0
        cell.add_overlay(v)
    conv_t = ns.label(txt("conventional current I", cfg.FONT["small"], cfg.CURRENT), [-1.75, 2.5, -0.1], UP * 0.5 + LEFT * 1.10)
    elec_t = ns.label(eq(r"e^-", cfg.FONT["body"], cfg.ELECTRON), [-0.9, 1.55, -0.1], RIGHT * 0.5)
    scene.play(cell.fade(conv, 1.0), cell.fade(conv_t, 1.0), run_time=0.8)
    scene.play(cell.fade(elec, 1.0), cell.fade(elec_t, 1.0), run_time=0.7)
    rule = note("Opposite directions in the wire", cfg.CURRENT).move_to([0, 3.15, 0])
    scene.play(FadeIn(rule), run_time=0.6)
    finish(scene, t, cell, drift=0.12)
