"""Scene 09 — The destination, not the journey. A projected 3D hill
(``MOUNTAIN``: a glowing wireframe, snow-white near the top) turns slowly. Two
hikers start at the same valley trailhead: the coral one climbs the steep
straight trail, the cyan one winds once around the hill; their trails draw
behind them and both reach the summit. Readouts from the model: distance
1.9 km vs 5.7 km (≈ 3× as long), climb 800 m for both. Chips: height — start
and finish only; distance — the route. Then the state picture on its own
screen: two states as dots, a gold arrow between them named ΔU ("state
function: endpoints only"), and two routes between them: route 1 (coral,
``ROUTE_A``: q = +100 J, w = −40 J) and route 2 (cyan, ``ROUTE_B``: q = +80 J,
w = −20 J), shown one at a time. Both land on the same boxed ΔU = +60 J.
"""

from manim_scenes.lesson_flow import *

M = pm.MOUNTAIN
RA, RB = pm.ROUTE_A, pm.ROUTE_B


class Scene09StateFunction(Scene):
    def construct(self) -> None:
        play_scene(self)


def route_curve(a, b, bend: float, color: str) -> VMobject:
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    mid = (a + b) / 2 + np.array([-(b - a)[1], (b - a)[0], 0.0]) * bend
    pts = [(1 - s) ** 2 * a + 2 * s * (1 - s) * mid + s ** 2 * b for s in np.linspace(0, 1, 60)]
    return VMobject(stroke_color=color, stroke_width=7, fill_opacity=0).set_points_smoothly(pts)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "The destination, not the journey")

    # --- 0. one valley, one summit ----------------------------------------------------------------------------------
    stage, hill = mountain_stage(at=[-2.4, -1.1, 0], zoom=1.0, yaw=0.5, pitch=0.48)
    valley = Tag(txt("valley", cfg.FONT["small"], cfg.WHITE), hill.valley, offset=[0.0, -0.45, 0])
    summit = Tag(txt("summit", cfg.FONT["small"], cfg.WHITE), hill.summit, offset=[0.0, 0.55, 0])
    stage.add_overlay(valley, summit)
    illus = note("a computed hill · illustrative", cfg.MUTED, cfg.FONT["tiny"]).move_to([4.6, -3.35, 0])
    show(scene, stage, 1.0, FadeIn(illus))
    play_in(scene, t, 1, *stage.turn(yaw=0.75), run_time=4.4)

    # --- 1. steep path and winding path --------------------------------------------------------------------------------
    beat(scene, t, 1)
    legend = VGroup(txt("steep path", cfg.FONT["body"], cfg.CORAL), txt("winding path", cfg.FONT["body"], cfg.CYAN))
    legend.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.6, 2.3, 0])
    scene.play(FadeIn(legend), stage.fade(valley, 0.0), run_time=0.6)
    scene.play(hill.progress.steep.to(stage, 1.0, rate_func=linear), hill.progress.wind.to(stage, 0.45, rate_func=linear),
               run_time=3.2)
    play_in(scene, t, 2, hill.progress.wind.to(stage, 1.0, rate_func=linear), *stage.turn(yaw=1.05), run_time=3.6)

    # --- 2. different distances, the same climb ------------------------------------------------------------------------
    beat(scene, t, 2)
    km = lambda path: f"{fx(M.length_km(path), 1)} km"  # noqa: E731
    dist = VGroup(txt("distance", cfg.FONT["body"], cfg.WHITE),
                  VGroup(txt(km(M.steep()), cfg.FONT["section"], cfg.CORAL),
                         txt(km(M.winding()), cfg.FONT["section"], cfg.CYAN)).arrange(RIGHT, buff=0.6))
    dist.arrange(DOWN, buff=0.2).move_to([4.6, 0.6, 0])
    climb = VGroup(txt("climb", cfg.FONT["body"], cfg.WHITE),
                   txt(f"{fx(M.gain_m(M.steep()))} m  both", cfg.FONT["section"], cfg.GOLD)).arrange(DOWN, buff=0.2)
    climb.move_to([4.6, -2.1, 0])
    scene.play(FadeOut(legend), FadeIn(dist, shift=LEFT * 0.1), run_time=0.7)
    ratio = chip(f"≈ {fx(round(M.ratio))}× as long", cfg.CYAN, cfg.FONT["small"]).next_to(dist, DOWN, buff=0.2)
    scene.play(FadeIn(ratio), run_time=0.5)
    scene.wait(2.0)
    play_in(scene, t, 3, FadeIn(climb, shift=LEFT * 0.1), run_time=0.7)

    # --- 3. height: endpoints; distance: route -------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(dist), FadeOut(ratio), FadeOut(climb), run_time=0.4)
    rules = VGroup(chip("height: start & finish only", cfg.GOLD, cfg.FONT["body"]),
                   chip("distance: the route", cfg.CYAN, cfg.FONT["body"])).arrange(DOWN, buff=0.45)
    rules.move_to([4.2, 0.2, 0])
    fit_width(rules, 6.8)
    scene.play(FadeIn(rules[0], shift=LEFT * 0.1), run_time=0.6)
    scene.wait(1.6)
    play_in(scene, t, 4, FadeIn(rules[1], shift=LEFT * 0.1), run_time=0.6)

    # --- 4. U is like height: a state function --------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.6, FadeOut(rules), FadeOut(illus))
    a, b = np.array([-4.2, -1.8, 0]), np.array([1.6, 1.4, 0])
    dots = VGroup(glow_dot(a, cfg.WHITE, 0.13), glow_dot(b, cfg.WHITE, 0.13))
    names = VGroup(txt("state 1", cfg.FONT["body"], cfg.WHITE).next_to(a, DOWN, buff=0.35),
                   txt("state 2", cfg.FONT["body"], cfg.WHITE).next_to(b, UP, buff=0.35))
    scene.play(FadeIn(dots), FadeIn(names), run_time=0.7)
    du = Arrow(a, b, buff=0.2, color=cfg.U_COLOR, stroke_width=8)
    du_tag = eq(r"\Delta U", cfg.FONT["title"], cfg.U_COLOR).next_to(du.get_center(), UL, buff=0.1)
    scene.play(GrowArrow(du), FadeIn(du_tag), run_time=0.9)
    state = VGroup(txt("state function", cfg.FONT["section"], cfg.U_COLOR),
                   txt("endpoints only", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.2).move_to([4.6, -1.4, 0])
    play_in(scene, t, 5, FadeIn(state, shift=UP * 0.1), run_time=0.7)

    # --- 5. q and w are like distance: the path ----------------------------------------------------------------------------
    beat(scene, t, 5)
    r1 = route_curve(a, b, 0.42, cfg.CORAL)
    r2 = route_curve(a, b, -0.36, cfg.CYAN)
    scene.play(FadeOut(state), du.animate.set_opacity(0.35), Create(r1), Create(r2), run_time=1.2)
    path = VGroup(eq(r"q,\ w", cfg.FONT["section"], cfg.WHITE), txt("depend on the path", cfg.FONT["body"], cfg.WHITE))
    path.arrange(DOWN, buff=0.2).move_to([4.6, -1.4, 0])
    play_in(scene, t, 6, FadeIn(path, shift=UP * 0.1), run_time=0.6)

    # --- 6. route 1, then route 2 ---------------------------------------------------------------------------------------------
    beat(scene, t, 6)
    scene.play(FadeOut(path), r2.animate.set_stroke(opacity=0.25), run_time=0.5)
    tags1 = VGroup(eq(rf"q={rd.joules_tex(RA.q)}", cfg.FONT["section"], cfg.HEAT),
                   eq(rf"w={rd.joules_tex(RA.w)}", cfg.FONT["section"], cfg.WORK)).arrange(DOWN, buff=0.25)
    head1 = txt("route 1", cfg.FONT["body"], cfg.CORAL)
    panel1 = VGroup(head1, tags1).arrange(DOWN, buff=0.3).move_to([5.0, 0.6, 0])
    scene.play(FadeIn(panel1, shift=LEFT * 0.1), r1.animate.set_stroke(width=10), run_time=0.7)
    scene.wait(3.6)
    tags2 = VGroup(eq(rf"q={rd.joules_tex(RB.q)}", cfg.FONT["section"], cfg.HEAT),
                   eq(rf"w={rd.joules_tex(RB.w)}", cfg.FONT["section"], cfg.WORK)).arrange(DOWN, buff=0.25)
    head2 = txt("route 2", cfg.FONT["body"], cfg.CYAN)
    panel2 = VGroup(head2, tags2).arrange(DOWN, buff=0.3).move_to([5.0, 0.6, 0])
    scene.play(FadeOut(panel1), run_time=0.35)
    scene.play(FadeIn(panel2, shift=LEFT * 0.1), r1.animate.set_stroke(width=7, opacity=0.25),
               r2.animate.set_stroke(width=10, opacity=1.0), run_time=0.7)
    play_in(scene, t, 7, Wait(), run_time=3.0)

    # --- 7. the same ΔU --------------------------------------------------------------------------------------------------------------
    beat(scene, t, 7)
    scene.play(FadeOut(panel2), r1.animate.set_stroke(width=7, opacity=0.8), r2.animate.set_stroke(width=7, opacity=0.8),
               du.animate.set_opacity(1.0), run_time=0.6)
    both = boxed(eq(rf"\Delta U={rd.joules_tex(RA.du)}", cfg.FONT["section"], cfg.U_COLOR)).move_to([5.0, 0.42, 0])
    scene.play(FadeIn(both, scale=1.05), run_time=0.7)
    say_ = VGroup(txt("endpoints fix ΔU", cfg.FONT["label"], cfg.U_COLOR),
                  txt("the route decides q and w", cfg.FONT["label"], cfg.WHITE)).arrange(DOWN, buff=0.22)
    fit_width(say_, 5.4)
    say_.next_to(both, DOWN, buff=0.5)
    scene.wait(1.2)
    scene.play(FadeIn(say_, shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda left: [Indicate(both.body, color=cfg.WHITE, scale_factor=1.04)])
