"""Scene 07 — A ball in the cone. The sliced cone stands beside the fire-and-river
picture with a question mark between them; "1822, Germinal Dandelin". A ball
drops into the tall cone like a scoop of ice cream and lights a golden ring
where it touches the side. The glass sinks until it touches the ball at one
glowing point: the focus F. The far edge of the shaded slice shows through
the cone. The glass outline dims where the cone covers it. From a point P on the cut, one line runs across
the glass to F and one runs down the side to the ring at T; two bars show the
two lengths. P travels once round the cut and the bars stay level.
"""

from manim_scenes.conic_props import *

S = pm.SCOOP
TILT = S.ellipse_tilt
F = S.focus(TILT)
RING = S.ring_height(TILT)
SIDE = 4.5


class Scene07Scoop(Scene):
    def construct(self) -> None:
        play_scene(self)


class Sinking:
    """The scoop's glass, held ``lift()`` above its final place."""

    def __init__(self, lift: Callable[[], float]) -> None:
        self.lift = lift

    def in_space(self, uw, tilt):
        return S.in_space(uw, tilt) + np.array([0.0, self.lift(), 0.0])


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "07", "A ball in the cone")

    # --- 0. why should it know? -------------------------------------------------------------------------------------------
    C = pm.CONE
    first = Stage(at=[-4.0, -0.4, 0], zoom=1.0, yaw=0.5, pitch=0.34, distance=26, sway=0.05)
    parts = cone_stage(first, C, C.ellipse_tilt, sheet_reach, cfg.ELLI, depth=True)
    parts.glass.presence = parts.cut.presence = 1.0
    G = pm.FIRE.curve(pm.FIRE.walks[0])
    field = Plane([3.0, -0.4, 0], 0.72, (-3.2, 5.0), (-3.2, 3.2), grid=False, names=False)
    p = G.point(1.25)
    flat = VGroup(directrix_line(field, G.directrix), focal_curve(field, G), two_ways(field, p, G), focus_dot(field, G.focus))
    ask = txt("?", 110, cfg.GOLD).move_to([-0.6, -0.2, 0])
    show(scene, first, 0.8, FadeIn(flat))
    cue(scene, t, 2.6)
    scene.play(FadeIn(ask, scale=1.2), run_time=0.6)
    who = VGroup(txt("1822", cfg.FONT["title"], cfg.GOLD), txt("Germinal Dandelin", cfg.FONT["section"], cfg.WHITE)).arrange(RIGHT, buff=0.4).move_to([0, 3.5, 0])
    cue(scene, t, 6.0)
    play_in(scene, t, 1, FadeIn(who), run_time=0.7)

    # --- 1. a scoop ---------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    hide(scene, first, 0.5, FadeOut(flat), FadeOut(ask), FadeOut(who))
    stage = Stage(at=[-3.0, -3.0, 0], zoom=1.45, yaw=0.5, pitch=0.24, distance=26, sway=0.05)
    drop, lift = Knob(2.35), Knob(2.4)
    centre, r = S.ball(TILT)
    ball = TouchBall(lambda: (centre + np.array([0, drop(), 0]), r), cfg.FOCUS)
    ring = hidden(ring_curve(stage, S, RING))
    sheet = hidden(Glass(Sinking(lift), TILT, lambda _t: (-1.55, 1.85), 1.35, occlusion=(S, (0.0, S.height))))
    cut = hidden(dandelin_cut(stage, S, TILT, cfg.ELLI))
    ball.presence = 0.0
    stage.add_body(Shell(S, False, nappes=(False, True)), ball, sheet, Shell(S, True, nappes=(False, True)))
    show(scene, stage, 0.7)
    scene.play(stage.fade(ball, 1.0), run_time=0.4)
    scene.play(drop.to(stage, 0.0, rate_func=lambda a: 1 - abs(np.cos(min(a * 1.9, 1.5) * PI)) * (1 - a) ** 1.4), run_time=2.0)
    word = txt("touches all round", cfg.FONT["body"], cfg.GOLD).move_to([SIDE, -0.6, 0])
    cue(scene, t, beat_time(scene, 1) + 6.4)
    scene.play(stage.fade(ring, 1.0), FadeIn(word), run_time=0.7)
    play_in(scene, t, 2, *stage.turn(pitch=0.55, rate_func=there_and_back), run_time=3.0)

    # --- 2. the glass comes down --------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(word), stage.fade(sheet, 1.0), run_time=0.5)
    scene.play(lift.to(stage, 0.0, rate_func=smooth), run_time=2.6)
    f_dot, f_name = spot(F, cfg.FOCUS, 0.13), named("F", F, (-1.32, 0.26, 0), cfg.FOCUS)
    hidden(f_dot, f_name)
    stage.add_overlay(f_dot, f_name)
    scene.play(stage.fade(f_dot, 1.0), stage.fade(cut, 1.0), run_time=0.7)
    word = txt("this point is the focus", cfg.FONT["body"], cfg.FOCUS).move_to([SIDE, -0.6, 0])
    cue(scene, t, beat_time(scene, 2) + 6.0)
    play_in(scene, t, 3, FadeIn(word), stage.fade(f_name, 1.0), run_time=0.6)

    # --- 3. two touching lines ------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    q = Knob(0.75)
    P = lambda: S.on_ellipse(TILT, q())
    T = lambda: S.down_the_side(P(), RING)
    p_dot, p_name = spot(P, cfg.WHITE, 0.12), named("P", P, (0.44, 0.24, 0))
    across, down = way(P, F, cfg.FOCUS), way(P, T, cfg.GOLD)
    t_dot, t_name = spot(T, cfg.GOLD, 0.11), named("T", T, (0.38, -0.26, 0), cfg.GOLD)
    hidden(p_dot, p_name, across, down, t_dot, t_name)
    stage.add_body(across, down)
    stage.add_overlay(p_dot, p_name, t_dot, t_name)
    scene.play(FadeOut(word), stage.fade(p_dot, 1.0), stage.fade(p_name, 1.0), run_time=0.6)
    far = lambda: (np.linalg.norm(P() - F), np.linalg.norm(P() - T()))
    x0 = SIDE - 2.3
    to_f = ghost(scene, lambda: length_bars([(far()[0], 0.75, cfg.FOCUS)], x0, 2.6))
    to_t = ghost(scene, lambda: length_bars([(far()[1], -0.75, cfg.GOLD)], x0, 2.6))
    n_f = txt("across the glass", cfg.FONT["small"], cfg.FOCUS).move_to([x0, 1.36, 0], aligned_edge=LEFT)
    n_t = txt("down the cone", cfg.FONT["small"], cfg.GOLD).move_to([x0, -0.14, 0], aligned_edge=LEFT)
    cue(scene, t, beat_time(scene, 3) + 7.0)
    scene.play(stage.fade(across, 1.0), to_f.fade_to(1.0), FadeIn(n_f), run_time=0.7)
    cue(scene, t, beat_time(scene, 3) + 10.6)
    scene.play(stage.fade(down, 1.0), stage.fade(t_dot, 1.0), stage.fade(t_name, 1.0), to_t.fade_to(1.0), FadeIn(n_t), run_time=0.7)

    # --- 4. always equal ----------------------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    same = boxed(eq(["PF", "=", "PT"], cfg.FONT["title"]))
    paint(same.body, {0: cfg.FOCUS, 2: cfg.GOLD})
    same.move_to([SIDE, 2.7, 0])
    cue(scene, t, beat_time(scene, 4) + 3.0)
    scene.play(FadeIn(same), run_time=0.6)
    scene.play(stage.fade(f_name, 0.0), stage.fade(p_name, 0.0), stage.fade(t_name, 0.0), run_time=0.3)
    finish(scene, t, stage, drift=0.1, fill=lambda left: [q.to(stage, 0.75 + TAU, rate_func=smooth)])
