"""Scene 10 — An old friend. The vertex is marked at the tip. A knob p moves the
focus and the directrix apart: the parabola opens wide, then narrows. The whole
picture turns by ninety degrees, focus and directrix with it, and y² = 4px
becomes y = x²/4p. The everyday graph y = x² shows its hidden focus and
directrix, with a point sliding in balance. Last, a ball is thrown (air
ignored): its dots follow an upside-down parabola with vertex (h, k).
"""

from manim_scenes.conic_props import *

P = Plane([-3.6, -0.3, 0], 0.72, (-5.0, 5.0), (-4.6, 4.6), grid=True)
SIDE = 4.4
T = pm.THROW


class Scene10OldFriend(Scene):
    def construct(self) -> None:
        play_scene(self)


def with_p(p: float) -> "pm.Focal":
    """The parabola with its vertex at (0, 0) and its focus at (p, 0)."""
    return pm.Focal(1.0, 2 * p, p)


def picture(plane: Plane, p: float, turned: float = 0.0) -> VGroup:
    """Curve, focus and directrix, turned by ``turned`` radians about the vertex."""
    c, s = np.cos(turned), np.sin(turned)
    spin = lambda xy: np.asarray(xy, dtype=float) @ np.array([[c, s], [-s, c]])
    F = with_p(p)
    y = np.linspace(-9, 9, 260)
    curve = spin(np.column_stack([y ** 2 / (4 * p), y]))
    a, b = spin([(F.directrix, -9), (F.directrix, 9)])
    guide = pm.clip_curve(np.array([a, b]), plane.window)
    out = VGroup()
    if guide:
        out.add(plane.seg(guide[0][0], guide[0][-1], cfg.DIRECTRIX, 5, dashed=18))
    return out.add(plane.curve(curve, cfg.PARA), focus_dot(plane, spin([F.focus])[0]))


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "10", "An old friend")
    scene.play(FadeIn(P.group), run_time=0.6)
    p, turn = Knob(1.4), Knob(0.0)
    view = ghost(scene, lambda: picture(P, p(), turn()))
    scene.play(view.fade_to(1.0), run_time=0.6)
    vertex = VGroup(P.dot((0, 0), cfg.WHITE, 0.12), txt("vertex", cfg.FONT["body"], cfg.WHITE).next_to(P.p(0, 0), DL, buff=0.3).shift(LEFT * 1.0))
    rule = eq("y^2 = 4px", cfg.FONT["title"], cfg.PARA).move_to([SIDE, 2.1, 0])
    scene.play(FadeIn(vertex), FadeIn(rule), run_time=0.6)

    # --- 0. wider, narrower --------------------------------------------------------------------------------------------------
    knob = ghost(scene, slider("p", p, 0, 4, cfg.FOCUS, [SIDE, -0.4, 0], 2.8))
    scene.play(knob.fade_to(1.0), run_time=0.5)
    cue(scene, t, 4.2)
    scene.play(FadeOut(vertex[1]), p.to(view, 3.2), run_time=2.4)
    cue(scene, t, 8.4)
    scene.play(p.to(view, 0.45), run_time=2.0)
    play_in(scene, t, 1, p.to(view, 1.0), run_time=1.0)

    # --- 1. a quarter turn ------------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(knob.fade_to(0.0), run_time=0.4)
    scene.play(turn.to(view, PI / 2), run_time=2.8)
    swapped = eq("x^2 = 4py", cfg.FONT["title"], cfg.PARA).move_to([SIDE, 0.8, 0])
    scene.play(FadeIn(swapped, shift=UP * 0.1), run_time=0.6)
    friend_ = boxed(eq(["y", "=", r"{x^2", r"\over", "4p}"], cfg.FONT["title"], cfg.PARA), buff=0.3).move_to([SIDE, -1.35, 0])
    cue(scene, t, beat_time(scene, 1) + 7.2)
    play_in(scene, t, 2, FadeIn(friend_, scale=1.05), run_time=0.7)

    # --- 2. y = x² ------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(P.group), view.fade_to(0.0), FadeOut(vertex[0]), FadeOut(rule), FadeOut(swapped), FadeOut(friend_), run_time=0.45)
    Q = Plane([-3.4, -2.3, 0], 1.75, (-1.9, 1.9), (-0.7, 3.3), grid=True)
    quarter = 0.25
    s = Knob(-1.5)
    F = with_p(quarter)

    def balance() -> VGroup:
        """The same two ways, in the turned picture: across becomes down."""
        x = s()
        y = x * x
        toward = F.to_focus((y, x))
        assert abs(toward - F.to_directrix((y, x))) < 1e-6
        return VGroup(Q.seg((x, y), (x, -quarter), cfg.DIRECTRIX, 6), Q.seg((x, y), (0, quarter), cfg.FOCUS, 6),
                      tick_marks(Q.p(x, y), Q.p(x, -quarter)), tick_marks(Q.p(x, y), Q.p(0, quarter)), Q.dot((x, y)))
    old = eq("y = x^2", 76, cfg.PARA).move_to([SIDE, 0.6, 0])
    small = ghost(scene, lambda: VGroup(picture(Q, quarter, PI / 2), balance()))
    scene.play(FadeIn(Q.group), small.fade_to(1.0), FadeIn(old), run_time=0.6)
    play_in(scene, t, 3, s.to(small, 1.5, rate_func=smooth), run_time=time_left(scene, t, 3) - 0.1)

    # --- 3. a throw -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(small.fade_to(0.0), FadeOut(Q.group), FadeOut(old), run_time=0.45)
    W = Plane([-6.2, -2.6, 0], 1.18, (0, 7.3), (0, 4.2), grid=False, names=False)
    ground = Line(W.p(-0.9, 0), W.p(7.4, 0), stroke_color=cfg.MUTED, stroke_width=5)
    thrower = friend(cfg.CYAN, 1.45).move_to(W.p(-0.35, 0), aligned_edge=DOWN)
    air = note("air ignored", [6.2, -3.25, 0], cfg.FONT["small"])
    u = Knob(0.0)
    end = T.lands
    path = lambda upto: np.column_stack([np.linspace(0, max(upto, 1e-3), 90), T.y(np.linspace(0, max(upto, 1e-3), 90))])
    stamps = np.linspace(0, end, 15)
    flight = ghost(scene, lambda: VGroup(W.curve(path(u() * end), cfg.PARA, 6, clip=False),
                                         dots(W.many(np.column_stack([stamps, T.y(stamps)])[stamps <= u() * end + 1e-9]), cfg.WHITE, 0.07, 0.8),
                                         bead(W.p(u() * end, T.y(u() * end)), cfg.ORANGE, 0.2, 1.0)))
    scene.play(FadeIn(ground), FadeIn(thrower), FadeIn(air), flight.fade_to(1.0), run_time=0.5)
    scene.play(u.to(flight, 1.0, rate_func=linear), run_time=3.2)
    top = VGroup(W.dot((T.h, T.k), cfg.WHITE, 0.12), eq("(h,\\,k)", cfg.FONT["section"], cfg.WHITE).next_to(W.p(T.h, T.k), UP, buff=0.28))
    cue(scene, t, beat_time(scene, 3) + 7.0)
    scene.play(FadeIn(top), run_time=0.6)
    law = boxed(eq("(x-h)^2 = -4p\\,(y-k)", cfg.FONT["section"], cfg.PARA), buff=0.28).move_to([4.2, 2.9, 0])
    scene.play(FadeIn(law), run_time=0.6)
    finish(scene, t, fill=lambda left: [u.to(flight, 0.0, rate_func=lambda a: smooth(1 - abs(2 * a - 1)))])
