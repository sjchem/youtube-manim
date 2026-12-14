"""Scene 03 — Predictions, layer by layer. The orbit, the planet and the ship
at the blackout instant (cyan). A panel asks how many layers keep us on the
orbit; a countdown gives time to guess. The real ship then flies on for one
time unit (about a sixth of an orbit) and stays there as the white "true"
marker. Four predictions replay the same flight, one at a time: a glowing
dot rides each prediction ``ORBIT.predict(k, t)`` — position only (teal, it
never moves), + velocity (gold, the tangent), + acceleration (orange,
curving in), + jerk (purple, bending back) — drawing its path, then the
path's faint continuation shows where it drifts; a red dashed segment marks
each miss, and earlier paths dim. A bar chart then shows the misses as
percentages of the radius, 96 %, 49 %, 16 %, 4 % (``ORBIT.miss_percent``),
and two question chips close the chapter.
"""

from manim_scenes.lesson_flow import *

O = pm.ORBIT
VIEW = OrbitView([-3.9, -1.0, 0.0], 2.9)
PANEL_X = 4.3
NAMES = ("position only", "+ velocity", "+ acceleration  (½)", "+ jerk  (⅙)")


class Scene03Predictions(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "03", "Predictions, layer by layer")
    world = planet(VIEW.center, 0.62)
    ring = VIEW.ring(opacity=0.4)
    craft = ship_at(VIEW, 0.0)
    anchor = glow_dot(VIEW.at(0), cfg.ANCHOR, 0.09)

    # --- 0. the guess ----------------------------------------------------------------------------------------------------
    scene.play(FadeIn(world), Create(ring), FadeIn(anchor), FadeIn(craft), run_time=1.2)
    panel = words_panel("How many layers\nkeep us on the orbit?", cfg.WHITE, at=(PANEL_X, 1.2, 0), width=6.2)
    scene.play(FadeIn(panel, shift=UP * 0.1), run_time=0.8)
    scene.wait(3.4)
    countdown(scene, [PANEL_X, -1.3, 0], 3)

    # --- 1. the real ship flies on; position only stays put ----------------------------------------------------------------
    beat(scene, t, 1)
    clock = ValueTracker(0.0)
    true_trail = live(VMobject(), lambda: DashedVMobject(VMobject(stroke_color=cfg.TRUE, stroke_width=4).set_points_as_corners(
        [VIEW.at(s) for s in np.linspace(0, max(clock.get_value(), 1e-3), 40)]), num_dashes=16))
    flying = diagram_ship(VIEW, clock.get_value)
    scene.remove(craft)
    scene.add(true_trail, flying)
    panel = replace_panel(scene, panel, words_panel(NAMES[0], cfg.LAYER[0], at=(PANEL_X, 1.2, 0)))
    scene.play(clock.animate(rate_func=linear).set_value(O.t_check), run_time=2.0)
    true_trail.clear_updaters()
    flying.freeze_pose()
    true_tag = txt("true", cfg.FONT["small"], cfg.TRUE).next_to(VIEW.at(O.t_check), DL, buff=0.35)
    end = VIEW.at(O.t_check)
    miss = dashed_path(VIEW.p(O.predict(0, O.t_check)), end, cfg.MISS, 4, 0.95)
    play_in(scene, t, 2, FadeIn(true_tag), Create(miss), Flash(anchor, color=cfg.MISS), run_time=1.0)
    paths, misses = [], [miss]

    # --- 2–4. velocity, acceleration, jerk ----------------------------------------------------------------------------------
    for k in (1, 2, 3):
        beat(scene, t, k + 1)
        color = cfg.LAYER[k]
        scene.play(*[p.animate.set_stroke(opacity=0.22) for p in paths], *[m.animate.set_stroke(opacity=0.25) for m in misses],
                   run_time=0.4)
        panel = replace_panel(scene, panel, words_panel(NAMES[k], color, at=(PANEL_X, 1.2, 0)))
        run = ValueTracker(0.0)
        path = VIEW.live_ghost(k, run.get_value, color, 6)
        dot = live(VGroup(), lambda k=k, run=run, color=color: glow_dot(VIEW.p(O.predict(k, run.get_value())), color, 0.1))
        scene.add(path, dot)
        scene.play(run.animate(rate_func=linear).set_value(O.t_check), run_time=2.2)
        for m in (path, dot):
            m.clear_updaters()
        miss = dashed_path(VIEW.p(O.predict(k, O.t_check)), end, cfg.MISS, 4, 0.95)
        scene.play(Create(miss), run_time=0.6)
        drift = VIEW.ghost(k, None, color, 4).set_stroke(opacity=0.45)
        play_in(scene, t, k + 2, Create(drift), run_time=1.6)
        paths += [path, drift]
        misses.append(miss)
        scene.remove(dot)
        scene.add(glow_dot(VIEW.p(O.predict(k, O.t_check)), color, 0.07))

    # --- 5. the misses as bars ------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(panel), run_time=0.4)
    values = [O.miss_percent(k) for k in range(4)]
    chart = bar_chart(values, ["P0", "P1", "P2", "P3"], list(cfg.LAYER), at=(PANEL_X, -1.0, 0), width=5.2, height=3.2,
                      top=100, value_labels=[f"{v}%" for v in values], bar_width=0.85)
    title = txt("miss after ⅙ orbit", cfg.FONT["label"], cfg.MISS).move_to([PANEL_X, 2.25, 0])
    scene.play(FadeIn(title), Create(chart.base), FadeIn(chart.names), run_time=0.8)
    for bar, top in zip(chart.bars, chart.tops):
        scene.play(GrowFromEdge(bar, DOWN), FadeIn(top), run_time=1.0)
        scene.wait(1.1)

    # --- 6. two open questions ----------------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    clear(scene, run_time=0.7)
    q1 = VGroup(txt("Where do", cfg.FONT["section"]), eq(r"\tfrac12", cfg.FONT["section"], cfg.LAYER[2]),
                txt("and", cfg.FONT["section"]), eq(r"\tfrac16", cfg.FONT["section"], cfg.LAYER[3]),
                txt("come from?", cfg.FONT["section"])).arrange(RIGHT, buff=0.25)
    q2 = txt("How far ahead can a prediction reach?", cfg.FONT["section"], cfg.ANCHOR)
    questions = VGroup(q1, q2).arrange(DOWN, buff=0.9)
    fit_width(questions, 13.4)
    questions.move_to([0, 0.2, 0])
    scene.play(FadeIn(q1, shift=UP * 0.1), run_time=0.9)
    scene.wait(1.6)
    scene.play(FadeIn(q2, shift=UP * 0.1), run_time=0.9)
    finish(scene, t, fill=lambda s: [Indicate(q2, color=cfg.ANCHOR, scale_factor=1.03)])
