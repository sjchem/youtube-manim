"""Scene 08 — Pull out the salt bridge.

The 3D Daniell cell runs with its bulb lit (``cell_stage``). The salt bridge
lifts out of the beakers and hangs, faint, above them. A live current-time
graph starts on the right (``CurrentPlot``, ``pm.NO_BRIDGE``, slowed,
illustrative): for a moment the electrons still flow and the bulb glows,
while coral "+" marks gather in the zinc solution ("extra Zn²⁺") and blue "−"
marks in the copper solution ("SO₄²⁻ left behind"). Prediction: "What does the
imbalance do to the flow?" with a countdown. Then a tug of war under the graph:
the cell's gold push stays fixed while a rose "opposing push" grows to match
it; the current trace falls to zero, the electrons stop and the bulb goes
dark. Tags "plenty of zinc" and "plenty of Cu²⁺" appear on the beakers and a
grey chip reads "stuck, not used up".
"""

from manim_scenes.lesson_flow import *


class Scene08NoBridge(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "Pull out the salt bridge")
    N = pm.NO_BRIDGE

    # --- 0. a running cell; lift the bridge out --------------------------------------------------------------------------------
    cell, ns = cell_stage(at=[-2.9, -0.5, 0], zoom=0.92, yaw=0.14, pitch=0.24, bulb_height=1.48)
    ns.current.value = 1.0
    clock = Knob(0.0)
    pulled = Knob(0.0)

    def drive(_m, dt):
        # once the bridge is out, the current and the charge build-up follow the model clock
        if pulled() > 0.5:
            ns.current.value = N.current(clock())
            ns.imbalance.value = N.imbalance(clock())

    cell.add_updater(drive, index=0)
    show(scene, cell, 0.8)
    bridge_t = ns.label(txt("salt bridge", cfg.FONT["small"], cfg.BRIDGE), [0.0, 1.1, 0.45], UP * 0.45)
    scene.play(cell.fade(bridge_t, 1.0), run_time=0.5)
    scene.wait(0.6)
    scene.play(ns.lift.to(cell, 1.0, rate_func=smooth), cell.fade(bridge_t, 0.0), run_time=1.4)
    pulled.value = 1.0
    play_in(scene, t, 1, *cell.turn(yaw=0.2), run_time=0.8)

    # --- 1. for a moment current flows; charge piles up -----------------------------------------------------------------------
    beat(scene, t, 1)
    plot = CurrentPlot(clock, at=[3.9, 1.1, 0], t_max=N.dead_by, x_length=5.0, y_length=2.4)
    slow = note("slowed · illustrative").next_to(plot, DOWN, buff=0.2)
    scene.play(FadeIn(plot), FadeIn(slow), run_time=0.7)
    plus_t = ns.label(txt("+ extra Zn²⁺", cfg.FONT["small"], cfg.PLUS), [CELL.xl, CELL.base, CELL.radius], DOWN * 0.45)
    minus_t = ns.label(txt("− SO₄²⁻ left behind", cfg.FONT["small"], cfg.MINUS), [CELL.xr, CELL.base, CELL.radius],
                       DOWN * 0.45)
    scene.play(clock.to(cell, 0.35 * N.tau, rate_func=linear), cell.fade(plus_t, 1.0), run_time=3.0)
    scene.play(clock.to(cell, 0.6 * N.tau, rate_func=linear), cell.fade(minus_t, 1.0), run_time=3.0)
    beat(scene, t, 2)

    # --- 2. predict ----------------------------------------------------------------------------------------------------------
    ask = lines("What does the imbalance", "do to the flow?", color=cfg.GOLD, size=cfg.FONT["body"]).move_to([3.9, -1.75, 0])
    scene.play(FadeIn(ask, shift=UP * 0.1), run_time=0.6)
    countdown(scene, [3.9, -3.0, 0], 3)
    beat(scene, t, 3)

    # --- 3. it pushes back: the current dies -----------------------------------------------------------------------------------
    scene.play(FadeOut(ask), FadeOut(slow), run_time=0.4)
    base = np.array([3.9, -1.9, 0])
    span = 2.2                                                     # screen length for the cell's full push

    def push(color, length, sign):
        return Arrow(base, base + RIGHT * sign * max(length, 0.05), buff=0, color=color, stroke_width=9,
                     max_tip_length_to_length_ratio=0.25)

    forward = push(cfg.ELECTRON, span, 1)          # pushes electrons zinc → copper (rightward)
    back = always_redraw(lambda: push(cfg.VOLTAGE, span * N.opposing(clock()) / N.e, -1))
    f_t = txt("cell's push", cfg.FONT["small"], cfg.ELECTRON).move_to(base + RIGHT * span / 2 + UP * 0.5)
    b_t = txt("opposing push", cfg.FONT["small"], cfg.VOLTAGE).move_to(base + LEFT * span / 2 + DOWN * 0.5)
    scene.play(GrowArrow(forward), FadeIn(f_t), FadeIn(back), FadeIn(b_t), run_time=0.7)
    scene.play(clock.to(cell, N.dead_by, rate_func=linear), run_time=5.2)
    dark = note("current → 0 · bulb dark", cfg.MUTED).move_to([3.9, -3.0, 0])
    play_in(scene, t, 4, FadeIn(dark), run_time=0.6)

    # --- 4. plenty left: stuck, not used up ------------------------------------------------------------------------------------
    beat(scene, t, 4)
    back.clear_updaters()
    scene.play(FadeOut(VGroup(forward, f_t, back, b_t, dark)), run_time=0.5)
    plenty = lines("plenty of zinc,", "plenty of Cu²⁺ left", color=cfg.WHITE, size=cfg.FONT["body"]).move_to([4.4, -1.55, 0])
    plenty[0].set_color(cfg.ZINC)
    plenty[1].set_color(cfg.COPPER_ION)
    scene.play(FadeIn(plenty, shift=UP * 0.1), Indicate(plot.trace, color=cfg.MUTED), run_time=0.8)
    stuck = result_label("stuck, not used up", cfg.MUTED, cfg.FONT["body"]).move_to([4.4, -2.85, 0])
    scene.play(FadeIn(stuck, scale=1.05), run_time=0.7)
    finish(scene, t, cell, drift=0.12)
