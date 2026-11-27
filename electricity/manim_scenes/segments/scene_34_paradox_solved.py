"""Scene 34 — the paradox, solved. A two-column table fills row by row:
charge transport (electric current, carried by charges, amperes, slow
drift) beside energy transport (electromagnetic energy flux, carried by
fields, watts, fast changes). Then the opening 3D circuit, lit: coral energy
streams leave the battery and flow through the space between and around the
wires toward the bulb, while blue electrons in the wires barely creep. At
the filament the energy enters the material and the bulb blooms. Electrons
are essential, but not packages of energy. Then the next question.
"""

from manim_scenes.common import *


class Scene34ParadoxSolved(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, head = start(scene, "34", "The paradox, solved")
    left_h = result_label("charge transport", cfg.ELECTRON, cfg.FONT["section"]).move_to(LEFT * 3.6 + UP * 2.4)
    right_h = result_label("energy transport", cfg.ENERGY, cfg.FONT["section"]).move_to(RIGHT * 3.6 + UP * 2.4)
    rule = Line(UP * 2.9, DOWN * 3.2, stroke_color=cfg.MUTED, stroke_width=2, stroke_opacity=0.5)
    scene.play(FadeIn(left_h), FadeIn(right_h), Create(rule), run_time=1.0)

    rows_l = ["electric current", "carried by charges", "measured in amperes", "drift: incredibly slow"]
    rows_r = ["electromagnetic energy flux", "carried by fields", "power in watts", "changes: incredibly fast"]
    ys = [1.2, 0.2, -0.8, -1.9]

    def column(rows, x, color, last_color):
        group = VGroup()
        for k, (row, y) in enumerate(zip(rows, ys)):
            group.add(txt(row, cfg.FONT["body"], last_color if k == 3 else color).move_to([x, y, 0]))
        for m in group:
            fit_width(m, 6.8)
        return group

    # --- 2. Charge transport ----------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    col_l = column(rows_l, -3.6, cfg.WHITE, cfg.ELECTRON)
    scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in col_l], lag_ratio=0.4), run_time=2.4)

    # --- 3. Energy transport ----------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    col_r = column(rows_r, 3.6, cfg.WHITE, cfg.ENERGY)
    scene.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.1) for r in col_r], lag_ratio=0.4), run_time=2.4)

    # --- 4. The circuit: energy flows through space ----------------------------------------------------------------------
    beat(scene, t, 3)
    clear(scene, run_time=0.5)
    stage = Stage((0.0, -0.4, 0.0), zoom=1.22, yaw=-0.15, pitch=0.6, sway=0.03)
    circuit = Circuit3D(stage, electrons=70)
    circuit.closed.value = 1.0
    circuit.glow_ball.presence = 0.6
    circuit.halo.presence = 0.6
    flow = Knob(0.0)
    energy = circuit_energy_stream(flow, seed=cfg.SEED + 34)
    energy.presence = 0.0
    stage.add_body(energy)
    drive(stage, flow, 0.35)
    drive(stage, circuit.flow, 0.002)
    show(scene, stage, 0.8)
    scene.play(stage.fade(energy, 1.0), run_time=1.0)
    through = caption("field-guided energy flow", cfg.ENERGY)
    scene.play(FadeIn(through), *stage.turn(yaw=0.05, pitch=0.5), run_time=2.0)
    guide = chip("the conductors guide the fields", cfg.COPPER).move_to(UP * 3.2)
    scene.play(FadeIn(guide), run_time=0.6)

    # --- 5. Into the filament ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(*circuit.light(1.0), run_time=1.0)
    heat_light = caption("in the filament: heat and light", cfg.GOLD)
    scene.play(fade_through(through, heat_light), run_time=0.7)

    # --- 6. Electrons: essential, but not packages ------------------------------------------------------------------------------
    beat(scene, t, 5)
    hide(scene, stage, 0.5, FadeOut(guide), FadeOut(heat_light))
    yes = VGroup(check_mark(0.3), txt("charges guide the fields", cfg.FONT["body"], cfg.ELECTRON))
    yes.arrange(RIGHT, buff=0.3).move_to(UP * 1.2)
    no = VGroup(check_mark(0.3), txt("charge transport ≠ energy transport", cfg.FONT["body"], cfg.WHITE))
    no.arrange(RIGHT, buff=0.3).move_to(DOWN * 0.4)
    fit_width(yes, 14.0)
    fit_width(no, 14.0)
    scene.play(FadeIn(yes, shift=UP * 0.1), run_time=0.9)
    scene.play(FadeIn(no, shift=UP * 0.1), run_time=0.9)

    # --- 7. Together, continuously --------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    together = result_label("charges and fields, together", cfg.VALID, cfg.FONT["section"]).move_to(DOWN * 2.4)
    scene.play(FadeIn(together, scale=1.05), run_time=0.8)

    # --- 8. What are they made of? ---------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    clear(scene, run_time=0.5)
    q = VGroup(txt("What are particles and fields", cfg.FONT["title"], cfg.WHITE),
               txt("made of?", cfg.FONT["title"], cfg.QUANTUM)).arrange(DOWN, buff=0.25)
    scene.play(FadeIn(q, shift=UP * 0.15), run_time=1.0)
    finish(scene, t, fill=lambda s: [q.animate.scale(1.04)])
