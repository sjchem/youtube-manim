"""Sequence 35 — is our vacuum stable? Mystery six. The violet Higgs sea under
the question "is our vacuum stable?". Then a cross-section of the landscape
(schematic, compressed field axis): the familiar hump and our valley with a
violet ball in it. Fed by the measured Higgs and top masses (two beads), the
curve extends far to the right, over a high barrier, and dips lower than our
valley. Labels: "our valley: low, not the lowest" and a chip "a metastable
vacuum". The gold low-energy callout sits above the plot, clear of the curve and axes. Tunnelling: a ghost ball passes through the barrier along a dashed
path. Out in space, a bubble of a different vacuum grows from a point at nearly
the speed of light. Then the reassurance: a short gold bar for the 13.8 billion
years so far against a violet arrow running off the edge, "expected wait:
vastly longer". Last, the curve returns with a "top quark mass" slider: as it is
nudged the far dip rises above or sinks below our valley, "+ new physics?",
closing on "an open question, not a prediction of doom".
"""

from manim_scenes.common import *
from manim_scenes.higgs import *


class Scene35VacuumStability(Scene):
    def construct(self) -> None:
        play_scene(self)


def landscape_axes() -> Axes:
    return plot_axes([0, 6, 1], [-2.6, 3.6, 1], x_length=10.4, y_length=4.4, at=DOWN * 0.7 + LEFT * 0.2,
                     x_label=r"\text{field value}", y_label=r"\text{energy}")


def play_scene(scene: Scene) -> None:
    t = start(scene, "35")

    # --- 0. The question -------------------------------------------------------------------------------------------------------------
    stage, sea = sea_stage(DOWN * 1.6, zoom=1.1, yaw=-0.3, pitch=0.36)
    head = chip("6 · the vacuum itself", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.1)
    ask = result_label("is our vacuum stable?", cfg.HIGGS, cfg.FONT["hero"]).move_to(UP * 1.9)
    fit_width(ask, 12.0)
    show(scene, stage, 1.2, FadeIn(head, shift=DOWN * 0.1))
    play_in(scene, t, 1, FadeIn(ask, scale=1.06), *stage.turn(yaw=-0.1), run_time=2.0)

    # --- 1. Extend the landscape: the ground dips lower -------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, stage, 0.8, FadeOut(ask))
    axes = landscape_axes()
    depth = Knob(1.0)
    reach = Knob(2.0)
    f = lambda x: float(pm.metastable_landscape(x, depth.value))  # noqa: E731
    curve = always_redraw(lambda: landscape_curve(axes, f, 0.0, reach.value))
    ball = always_redraw(lambda: bead(axes.c2p(1.0, f(1.0)) + UP * 0.24, cfg.HIGGS, 0.22, glow=0.8))
    scene.play(FadeIn(axes), run_time=0.7)
    scene.add(curve, ball)
    valley = txt("our valley", cfg.FONT["label"], cfg.HIGGS).next_to(axes.c2p(1.0, 0.0), DOWN, buff=0.55)
    scene.play(FadeIn(valley), run_time=0.6)
    inputs = VGroup(token("H", 0.32, glow=0.6), token("t", 0.32, glow=0.6),
                    txt("measured masses", cfg.FONT["small"], cfg.WHITE)).arrange(RIGHT, buff=0.25)
    inputs.move_to(RIGHT * 3.6 + UP * 2.2)
    cue(scene, t, beat_time(scene, 1) + 5.6)
    scene.play(FadeIn(inputs, shift=LEFT * 0.1), run_time=0.8)
    scene.play(reach.to(curve, 6.0, rate_func=smooth), run_time=4.0)
    lower = txt("even lower?", cfg.FONT["label"], cfg.GOLD).next_to(axes.c2p(pm.FAR_DIP_AT, f(pm.FAR_DIP_AT)), DOWN, buff=0.3)
    flag = schematic("schematic: field axis squeezed", DOWN * 3.2 + LEFT * 3.4)
    play_in(scene, t, 2, FadeIn(lower, shift=UP * 0.1), FadeIn(flag), run_time=0.8)

    # --- 2. Low, but not the lowest: metastable ---------------------------------------------------------------------------------------
    beat(scene, t, 2)
    zero_line = DashedLine(axes.c2p(0.3, 0), axes.c2p(5.9, 0), color=cfg.MUTED, stroke_width=2.5, dash_length=0.12)
    not_lowest = chip("low, not the lowest", cfg.GOLD, cfg.FONT["label"]).move_to(LEFT * 1.8 + UP * 1.85)
    scene.play(FadeOut(inputs), Create(zero_line), FadeIn(not_lowest), run_time=1.0)
    meta = chip("a metastable vacuum", cfg.GOLD, cfg.FONT["body"]).move_to(UP * 3.0)
    cue(scene, t, beat_time(scene, 2) + 5.0)
    play_in(scene, t, 3, fade_through(head, meta), run_time=0.9)
    scene.remove(head)

    # --- 3. Tunnelling, and a bubble that spreads --------------------------------------------------------------------------------------
    beat(scene, t, 3)
    a, b = axes.c2p(1.0, f(1.0)) + UP * 0.24, axes.c2p(pm.FAR_DIP_AT, f(pm.FAR_DIP_AT)) + UP * 0.24
    path = DashedLine(a, b, color=cfg.HIGGS, stroke_width=3, dash_length=0.1)
    ghost = bead(a, cfg.HIGGS, 0.22, glow=0.5).set_opacity(0.55)
    tunnel = txt("quantum tunnelling", cfg.FONT["label"], cfg.HIGGS).next_to(path.get_center(), DOWN, buff=0.5)
    scene.play(FadeOut(not_lowest), FadeOut(valley), run_time=0.4)
    scene.play(Create(path), FadeIn(tunnel), run_time=0.6)
    scene.add(ghost)
    scene.play(ghost.animate.move_to(b), run_time=1.7, rate_func=smooth)
    scene.play(Flash(ghost, color=cfg.GOLD, line_length=0.3), run_time=0.6)
    for m in (curve, ball):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(axes, curve, ball, valley, lower, flag, zero_line, path, ghost, tunnel)), run_time=0.7)
    stars = Starfield(presence=0.0, drift=0.02, seed=cfg.SEED + 35)
    scene.add(stars)
    grow = Knob(0.02)
    centre = RIGHT * 2.4 + DOWN * 0.4
    bubble = always_redraw(lambda: VGroup(
        halo(grow.value * 1.1, cfg.GOLD, layers=6, peak_opacity=0.18).move_to(centre),
        Circle(radius=grow.value, stroke_color=cfg.GOLD, stroke_width=5).move_to(centre)))
    scene.play(stars.tween("presence", 0.9), run_time=0.7)
    scene.add(bubble)
    spread = VGroup(txt("a bubble of a", cfg.FONT["label"], cfg.GOLD), txt("different vacuum", cfg.FONT["label"], cfg.GOLD),
                    txt("spreading at nearly", cfg.FONT["small"], cfg.WHITE),
                    txt("the speed of light", cfg.FONT["small"], cfg.WHITE)).arrange(DOWN, buff=0.15)
    spread.move_to(LEFT * 4.5 + UP * 0.6)
    scene.play(grow.to(bubble, 2.6, rate_func=rush_into), FadeIn(spread, shift=DOWN * 0.1), run_time=3.0)
    play_in(scene, t, 4, grow.to(bubble, 2.85), run_time=1.0)

    # --- 4. Don't worry: the waiting time ----------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    bubble.clear_updaters()
    scene.play(FadeOut(VGroup(bubble, spread)), FadeOut(meta), stars.tween("presence", 0.35), run_time=0.8)
    calm = result_label("don't worry", cfg.GREEN, cfg.FONT["section"]).move_to(UP * 2.8)
    scene.play(FadeIn(calm, shift=DOWN * 0.1), run_time=0.7)
    x0 = -6.0
    so_far = Rectangle(width=0.6, height=0.6, stroke_width=0, fill_color=cfg.GOLD, fill_opacity=1)
    so_far.move_to([x0 + 0.3, 0.6, 0])
    so_far_tag = txt(f"universe so far: {fx(pm.AGE_UNIVERSE_GYR, 1)} billion years", cfg.FONT["label"], cfg.GOLD)
    so_far_tag.next_to(so_far, RIGHT, buff=0.3)
    wait = Arrow([x0, -0.9, 0], [6.4, -0.9, 0], buff=0, color=cfg.HIGGS, stroke_width=14, max_tip_length_to_length_ratio=0.04)
    wait_tag = txt("expected wait: vastly longer", cfg.FONT["label"], cfg.HIGGS).move_to(DOWN * 1.8 + LEFT * 1.6)
    breaks = VGroup(*[Line(UP * 0.35 + LEFT * 0.12, DOWN * 0.35 + RIGHT * 0.12, stroke_color=cfg.WHITE, stroke_width=5)
                      .move_to([x, -0.9, 0]) for x in (2.2, 2.45)])
    cue(scene, t, beat_time(scene, 4) + 3.6)
    scene.play(GrowFromEdge(so_far, LEFT), FadeIn(so_far_tag), run_time=0.8)
    cue(scene, t, beat_time(scene, 4) + 7.0)
    scene.play(GrowArrow(wait), FadeIn(wait_tag), run_time=1.6)
    scene.play(FadeIn(breaks), run_time=0.4)
    play_in(scene, t, 5, Indicate(wait_tag, color=cfg.WHITE), run_time=0.8)

    # --- 5. It depends on the top quark: an open question ------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(calm, so_far, so_far_tag, wait, wait_tag, breaks)), stars.tween("presence", 0.0), run_time=0.7)
    retire(scene, stars)
    axes2 = landscape_axes()
    still = landscape_curve(axes2, f, 0.0, 6.0)
    scene.play(FadeIn(axes2), FadeIn(still), run_time=0.8)
    scene.remove(still)
    curve2 = always_redraw(lambda: landscape_curve(axes2, f, 0.0, 6.0))
    scene.add(curve2)
    track = Line(LEFT * 1.6, RIGHT * 1.6, stroke_color=cfg.MUTED, stroke_width=6).move_to(RIGHT * 3.6 + UP * 1.7)
    slider = always_redraw(lambda: Dot(track.point_from_proportion(float(np.clip(depth.value / 1.2, 0, 1))), radius=0.16,
                                       color=cfg.QUARK))
    slider_tag = txt("top quark mass", cfg.FONT["label"], cfg.QUARK).next_to(track, UP, buff=0.3)
    scene.play(Create(track), FadeIn(slider_tag), run_time=0.6)
    scene.add(slider)
    scene.play(depth.to(curve2, 0.1, rate_func=smooth), run_time=1.8)
    scene.play(depth.to(curve2, 1.15, rate_func=smooth), run_time=1.8)
    scene.play(depth.to(curve2, 0.6, rate_func=smooth), run_time=1.0)
    newp = chip("+ new physics?", cfg.WHITE, cfg.FONT["label"]).move_to(LEFT * 2.6 + UP * 2.2)
    scene.play(FadeIn(newp, shift=DOWN * 0.1), run_time=0.6)
    open_q = result_label("an open question, not a prediction of doom", cfg.GREEN, cfg.FONT["label"]).move_to(UP * 3.25)
    fit_width(open_q, 13.0)
    cue(scene, t, beat_time(scene, 5) + 8.6)
    scene.play(FadeIn(open_q, shift=DOWN * 0.1), run_time=0.8)
    finish(scene, t, fill=lambda s: [depth.to(curve2, 0.9, rate_func=there_and_back)])
    for m in (curve2, slider):
        m.clear_updaters()
