"""Scene 08 — Two moments, two orders. On the right, a 3-second timeline with
two moments, s (gold) and u (orange), that slide back and forth; on the
left, the square of all pairs, where the point (s, u) follows them with
dashed guides. The diagonal u = s splits the square: the lower triangle
(rose, "u before s") is the triangle of scene 07, the upper one (cyan) the
opposite order. Then 400 seeded random pairs (``taylor_models.SQUARE``)
rain in, coloured by their triangle, while a counter climbs to 202 of 400:
about half. A chip closes it: 2 orders → 2! → each ½.
"""

from manim_scenes.lesson_flow import *

S = pm.SQUARE
SQ_AT, SQ_UNIT = np.array([-5.5, -2.65, 0.0]), 1.72
LINE_Y, LINE_X0, LINE_UNIT = 1.3, 1.5, 1.65
BEFORE, AFTER = cfg.FACT, cfg.CYAN


class Scene08TwoOrders(Scene):
    def construct(self) -> None:
        play_scene(self)


def sq(s: float, u: float) -> np.ndarray:
    """Screen point of the pair (s, u): s across, u up."""
    return SQ_AT + SQ_UNIT * np.array([s, u, 0.0])


def on_time(v: float) -> np.ndarray:
    return np.array([LINE_X0 + LINE_UNIT * v, LINE_Y, 0.0])


def marker(v: Callable[[], float], name: str, color: str, up: bool) -> VGroup:
    def build():
        p = on_time(v())
        tri = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.16)
        if not up:
            tri.rotate(PI)
        tri.move_to(p + (DOWN if up else UP) * 0.3)
        label = eq(name, cfg.FONT["body"], color).next_to(tri, DOWN if up else UP, buff=0.12)
        return VGroup(tri, label)
    return live(VGroup(), build)


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "08", "Two moments, two orders")
    T = S.T
    square = Square(side_length=T * SQ_UNIT, stroke_color=cfg.MUTED, stroke_width=3).move_to(sq(T / 2, T / 2))
    s_name = eq("s", cfg.FONT["body"], cfg.LAYER[1]).next_to(square, DOWN, buff=0.2)
    u_name = eq("u", cfg.FONT["body"], cfg.LAYER[2]).next_to(square, LEFT, buff=0.2)
    timeline = VGroup(Line(on_time(0), on_time(T), stroke_color=cfg.MUTED, stroke_width=5),
                      txt("0 s", cfg.FONT["tiny"], cfg.MUTED).next_to(on_time(0), LEFT, buff=0.2),
                      txt(f"{fx(T)} s", cfg.FONT["tiny"], cfg.MUTED).next_to(on_time(T), RIGHT, buff=0.2))
    s_val, u_val = ValueTracker(1.0), ValueTracker(2.2)

    # --- 0. two moments make one point ---------------------------------------------------------------------------------------------
    scene.play(Create(square), FadeIn(s_name), FadeIn(u_name), Create(timeline), run_time=1.0)
    s_mark = marker(s_val.get_value, "s", cfg.LAYER[1], True)
    u_mark = marker(u_val.get_value, "u", cfg.LAYER[2], False)
    guides = live(VGroup(), lambda: VGroup(
        dashed_path(sq(s_val.get_value(), 0), sq(s_val.get_value(), u_val.get_value()), cfg.LAYER[1], 2.5, 0.7, count=10),
        dashed_path(sq(0, u_val.get_value()), sq(s_val.get_value(), u_val.get_value()), cfg.LAYER[2], 2.5, 0.7, count=10)))
    point = live(VGroup(), lambda: glow_dot(sq(s_val.get_value(), u_val.get_value()), cfg.WHITE, 0.11))
    scene.play(FadeIn(s_mark), FadeIn(u_mark), FadeIn(guides), FadeIn(point), run_time=0.8)
    for s_to, u_to in ((2.4, 0.7), (0.6, 1.6), (2.0, 2.7), (2.6, 1.2)):
        scene.play(s_val.animate.set_value(s_to), u_val.animate.set_value(u_to), run_time=1.6)
    pair = words_panel("one pair = one point", cfg.WHITE, size=cfg.FONT["body"], at=(4.0, -1.2, 0))
    play_in(scene, t, 1, FadeIn(pair), run_time=0.7)

    # --- 1. the diagonal splits the two orders ---------------------------------------------------------------------------------------
    beat(scene, t, 1)
    lower = Polygon(sq(0, 0), sq(T, 0), sq(T, T), stroke_width=0, fill_color=BEFORE, fill_opacity=0.28)
    upper = Polygon(sq(0, 0), sq(0, T), sq(T, T), stroke_width=0, fill_color=AFTER, fill_opacity=0.2)
    diag = Line(sq(0, 0), sq(T, T), stroke_color=cfg.WHITE, stroke_width=4)
    low_tag = txt("u before s", cfg.FONT["label"], BEFORE).move_to(sq(T * 0.7, T * 0.22))
    # Leave room below the label for the pair marker and its full halo.
    up_tag = txt("s before u", cfg.FONT["label"], AFTER).move_to(sq(T * 0.3, T * 0.91))
    scene.play(Create(diag), FadeOut(pair), run_time=0.8)
    scene.play(FadeIn(lower), FadeIn(low_tag), run_time=0.9)
    scene.play(s_val.animate.set_value(0.9), u_val.animate.set_value(2.3), run_time=1.6)
    play_in(scene, t, 2, FadeIn(upper), FadeIn(up_tag), run_time=0.9)

    # --- 2. four hundred random pairs ---------------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    for m in (s_mark, u_mark, guides, point):
        m.clear_updaters()
    scene.play(FadeOut(VGroup(s_mark, u_mark, guides, point, timeline, low_tag, up_tag)), run_time=0.5)
    pts, below = S.points, S.below
    dots = VGroup(*[Dot(sq(p[0], p[1]), radius=0.035, color=BEFORE if b else AFTER) for p, b in zip(pts, below)])
    count = ValueTracker(0)
    counter = live(VGroup(), lambda: VGroup(
        txt(f"{int(round(count.get_value()))}", cfg.FONT["section"], BEFORE),
        txt(f"of {int(round(S.n * min(1, count.get_value() / max(S.count, 1))))} random pairs", cfg.FONT["body"],
            cfg.WHITE)).arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to([3.9, 0.9, 0]))
    note = txt("land below the diagonal", cfg.FONT["body"], BEFORE).move_to([3.9, 0.0, 0])
    scene.add(counter)
    scene.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.02), count.animate.set_value(S.count),
               FadeIn(note), run_time=4.0, rate_func=linear)
    counter.clear_updaters()
    about = result_label("about half", cfg.FACT, cfg.FONT["section"]).move_to([3.9, -1.1, 0])
    play_in(scene, t, 3, FadeIn(about, scale=1.05), run_time=0.8)

    # --- 3. two orders: two factorial ------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(counter, note, about)), run_time=0.4)
    rule = VGroup(txt("2 moments → 2 orders", cfg.FONT["body"], cfg.WHITE),
                  eq(r"2! = 2", cfg.FONT["section"], cfg.FACT),
                  txt("each order gets ½", cfg.FONT["body"], cfg.FACT)).arrange(DOWN, buff=0.4).move_to([3.9, 0.3, 0])
    for line in rule:
        scene.play(FadeIn(line, shift=UP * 0.1), run_time=0.7)
        scene.wait(0.5)
    finish(scene, t, fill=lambda s: [Indicate(lower, color=BEFORE, scale_factor=1.0)])
