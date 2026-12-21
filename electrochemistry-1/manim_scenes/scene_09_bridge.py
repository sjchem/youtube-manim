"""Scene 09 — Ions cross the bridge.

The stalled cell from scene 08 (bridge out, bulb dark, "+" and "−" marks in
the solutions). The salt bridge drops back in; above it the dissociation
KNO₃ → K⁺ + NO₃⁻ writes, K⁺ green, NO₃⁻ violet. The cell restarts
(``cell_stage``, ``pm.RUN``): violet nitrate ions stream through the bridge
into the zinc beaker (violet arrow "NO₃⁻ → zinc side"), green potassium ions
into the copper beaker (green arrow "K⁺ → copper side"); the charge marks fade
and the bulb relights. Live ledgers count each side's charge from the model —
zinc side "+2 per Zn²⁺ − 1 per NO₃⁻ = 0", copper side likewise — reading 0 at
every step. A gold "e⁻" with a rose cross over the bridge: "no electrons here";
"ions only · keeps the solutions apart". Two paths glow in turn: the wire
(gold, "electrons: through the wire") and the bridge (violet/green, "ions:
through the inside"). Last, a phone-battery cutaway: two electrode layers with
a porous separator between them, ions drifting through it and electrons
round the outside wire: "separator soaked in electrolyte" and "cut either path
→ current stops".
"""

from manim_scenes.lesson_flow import *


class Scene09Bridge(Scene):
    def construct(self) -> None:
        play_scene(self)


class SeparatorMini(VGroup):
    """A flat cutaway of a phone cell: two electrode layers, a porous separator, an outside wire."""

    def __init__(self, at=ORIGIN) -> None:
        super().__init__()
        w, h = 4.4, 2.4
        case = RoundedRectangle(width=w + 0.3, height=h + 0.3, corner_radius=0.14, stroke_color=cfg.MUTED,
                                stroke_width=3, fill_color=cfg.PANEL_2, fill_opacity=1)
        neg = Rectangle(width=1.3, height=h, stroke_width=0, fill_color=cfg.STEEL, fill_opacity=1).shift(LEFT * 1.35)
        pos = Rectangle(width=1.3, height=h, stroke_width=0, fill_color=cfg.SILVER, fill_opacity=1).shift(RIGHT * 1.35)
        sep = VGroup(*[DashedLine([x, -h / 2, 0], [x, h / 2, 0], color=cfg.WHITE, stroke_width=3, dash_length=0.1)
                       .set_opacity(0.7) for x in (-0.25, 0.0, 0.25)])
        liquid = Rectangle(width=1.4, height=h, stroke_width=0, fill_color=cfg.LIQUID, fill_opacity=0.35)
        wire = VMobject(stroke_color=cfg.WIRE, stroke_width=6).set_points_as_corners(
            [[-1.35, h / 2 + 0.15, 0], [-1.35, h / 2 + 0.9, 0], [1.35, h / 2 + 0.9, 0], [1.35, h / 2 + 0.15, 0]])
        self.add(case, liquid, neg, pos, sep, wire)
        self.shift(np.asarray(at, dtype=float))
        origin = np.asarray(at, dtype=float)
        rng = np.random.default_rng(cfg.SEED + 31)
        ys = rng.uniform(-h / 2 + 0.25, h / 2 - 0.25, 5)
        phase = rng.uniform(0, 1, 5)
        clock = ValueTracker(0.0)
        ions = VGroup(*[Dot(radius=0.09, color=cfg.CATION) for _ in ys])
        e_dots = VGroup(*[Dot(radius=0.08, color=cfg.ELECTRON) for _ in range(6)])
        path = wire.copy()

        def move(m, dt):
            clock.increment_value(dt)
            c = clock.get_value()
            for dot, y, ph in zip(ions, ys, phase):
                s = (0.25 * c + ph) % 1.0
                dot.move_to(origin + np.array([-0.6 + 1.2 * s, y, 0]))
            for i, dot in enumerate(e_dots):
                dot.move_to(path.point_from_proportion((0.25 * c + i / 6) % 1.0))

        ions.add_updater(move)
        self.add(ions, e_dots)
        self.ions, self.e_dots = ions, e_dots


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "Ions cross the bridge")
    R = pm.RUN

    # --- 0. the bridge goes back; KNO₃ → K⁺ + NO₃⁻ -----------------------------------------------------------------------------
    cell, ns = cell_stage(at=[-0.2, -0.75, 0], zoom=1.05, yaw=0.14, pitch=0.24, bulb_height=1.36)
    ns.lift.value = 1.0
    ns.current.value = 0.0
    ns.imbalance.value = 1.0
    ns.arrive.value = 1.0
    show(scene, cell, 0.8)
    scene.play(ns.lift.to(cell, 0.0, rate_func=smooth), *cell.turn(yaw=0.18), run_time=1.6)
    salt = eq([r"\mathrm{KNO_3}", r"\longrightarrow", r"\mathrm{K^+}", "+", r"\mathrm{NO_3^-}"], cfg.FONT["section"],
              cfg.WHITE).move_to([0, 3.0, 0])
    salt[2].set_color(cfg.CATION)
    salt[4].set_color(cfg.ANION)
    scene.play(Write(salt), run_time=1.2)
    play_in(scene, t, 1, Indicate(salt[2], color=cfg.CATION), Indicate(salt[4], color=cfg.ANION), run_time=0.9)

    # --- 1. nitrate drifts to the zinc side ------------------------------------------------------------------------------------
    beat(scene, t, 1)
    ns.rate, ns.running = 0.035, True
    to_zn = Vector([-0.4, 1.55, 0.45], [-1.6, 1.55, 0.45], cfg.ANION, width=0.09, tip=0.3)
    to_zn.presence = 0.0
    cell.add_overlay(to_zn)
    no3_t = txt("NO₃⁻ → zinc side", cfg.FONT["small"], cfg.ANION).move_to([-5.0, 2.0, 0])
    scene.play(ns.current.to(cell, 1.0), ns.imbalance.to(cell, 0.6), cell.fade(to_zn, 1.0), FadeIn(no3_t),
               run_time=1.4)
    play_in(scene, t, 2, ns.imbalance.to(cell, 0.35), run_time=1.5)

    # --- 2. potassium drifts to the copper side --------------------------------------------------------------------------------
    beat(scene, t, 2)
    to_cu = Vector([0.4, 1.55, 0.45], [1.6, 1.55, 0.45], cfg.CATION, width=0.09, tip=0.3)
    to_cu.presence = 0.0
    cell.add_overlay(to_cu)
    k_t = txt("K⁺ → copper side", cfg.FONT["small"], cfg.CATION).move_to([5.0, 2.0, 0])
    scene.play(cell.fade(to_cu, 1.0), FadeIn(k_t), run_time=0.9)
    play_in(scene, t, 3, ns.imbalance.to(cell, 0.0), run_time=1.5)

    # --- 3. both sides stay neutral: one-event charge ledgers ------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(no3_t), FadeOut(k_t), FadeOut(salt), run_time=0.4)

    n = R.n
    zn_led = eq(rf"+{n} - {n} = 0", cfg.FONT["body"], cfg.ZINC_ION).move_to([-5.6, 2.9, 0])
    cu_led = eq(rf"-{n} + {n} = 0", cfg.FONT["body"], cfg.COPPER_ION).move_to([5.6, 2.9, 0])
    zn_head = lines("zinc side", "nitrate enters", color=cfg.ZINC_ION,
                    size=cfg.FONT["small"]).move_to([-5.6, 1.95, 0])
    cu_head = lines("copper side", "potassium enters", color=cfg.COPPER_ION,
                    size=cfg.FONT["small"]).move_to([5.6, 1.95, 0])
    for head in (zn_head, cu_head):
        fit_width(head, 3.6)
    scene.play(FadeIn(zn_led), FadeIn(zn_head), run_time=0.55)
    scene.play(FadeIn(cu_led), FadeIn(cu_head), run_time=0.55)
    neutral = chip("solutions stay nearly neutral", cfg.CATION, cfg.FONT["small"]).move_to([0, 3.15, 0])
    scene.play(FadeIn(neutral, shift=DOWN * 0.1), run_time=0.6)
    beat(scene, t, 4)

    # --- 4. no electron crosses the bridge -------------------------------------------------------------------------------------
    scene.play(FadeOut(VGroup(zn_led, cu_led, zn_head, cu_head, neutral)), cell.fade(to_zn, 0.0),
               cell.fade(to_cu, 0.0), run_time=0.5)
    probe = electron_badge(0.16)
    probe_e = eq(r"e^-", cfg.FONT["body"], cfg.ELECTRON)
    cross = VGroup(Line(UL * 0.32, DR * 0.32), Line(UR * 0.32, DL * 0.32)).set_stroke(cfg.VOLTAGE, 8)
    marker = VGroup(probe, cross)
    no_e = ns.label(VGroup(marker, probe_e.next_to(marker, RIGHT, buff=0.15)), [0.0, 0.15, 0.45], ORIGIN)
    scene.play(cell.fade(no_e, 1.0), run_time=0.6)
    no_t = lines("no electrons in the bridge", "ions only · keeps the solutions apart", color=cfg.WHITE,
                 size=cfg.FONT["small"]).move_to([0, 3.05, 0])
    no_t[0].set_color(cfg.VOLTAGE)
    scene.play(FadeIn(no_t, shift=DOWN * 0.1), run_time=0.7)
    play_in(scene, t, 5, Indicate(no_t[1], color=cfg.BRIDGE), run_time=0.8)

    # --- 5. two paths; the phone's separator ---------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(no_t), cell.fade(no_e, 0.0), run_time=0.4)
    e_path = lines("electrons:", "through the wire", color=cfg.ELECTRON, size=cfg.FONT["small"]).move_to([-4.9, 2.6, 0])
    i_path = lines("ions:", "through the inside", color=cfg.ANION, size=cfg.FONT["small"]).move_to([4.9, 2.6, 0])
    scene.play(FadeIn(e_path, shift=RIGHT * 0.1), ns.e_on.to(cell, 1.0), run_time=0.6)
    scene.play(FadeIn(i_path, shift=LEFT * 0.1), run_time=0.6)
    scene.wait(1.0)
    scene.play(cell.glide([-3.4, -0.75, 0]), cell.zoom_to(0.78), FadeOut(e_path), FadeOut(i_path), run_time=1.0)
    phone = SeparatorMini([3.9, -0.5, 0])
    phone_t = txt("inside a phone battery", cfg.FONT["small"], cfg.WHITE).next_to(phone, UP, buff=1.05)
    sep_t = lines("separator soaked", "in electrolyte", color=cfg.LIQUID, size=cfg.FONT["small"])
    sep_t.next_to(phone, DOWN, buff=0.3)
    scene.play(FadeIn(phone, shift=UP * 0.15), FadeIn(phone_t), run_time=0.8)
    scene.play(FadeIn(sep_t), run_time=0.6)
    cut = chip("cut either path → current stops", cfg.VOLTAGE, cfg.FONT["small"]).move_to([-3.4, 2.9, 0])
    scene.play(FadeIn(cut, shift=DOWN * 0.1), run_time=0.6)
    finish(scene, t, cell, drift=0.12)
