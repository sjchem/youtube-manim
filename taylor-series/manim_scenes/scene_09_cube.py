"""Scene 09 — Six pieces of a cube (the chapter's 3D hero). On a projected
stage, a wireframe cube of all triples of moments (s, u, w) turns slowly;
three chips name the three moments. One rose tetrahedron — the triples with
w ≤ u ≤ s, the staircase path ``taylor_models.tetra_vertices`` — fills in,
and "3 · 2 · 1 = 6 orders" appears. The other five pieces join in their own
colours, then all six drift apart along their centroids while the cube
turns, showing six equal pointed solids, and slide back together. The
pieces turn translucent and 600 seeded random points (``CUBE``) appear:
the 99 inside the rose piece glow rose, the rest stay faint white. On a
flat screen a row of shapes — a segment, a triangle, a tetrahedron, and a
"4D" piece — carries the fractions 1, ½, ⅙, 1/24, then 1/n!, and the jerk
term j t³/6. A rose chip: the factorial is putting moments in order.
"""

from manim_scenes.lesson_flow import *
from manim_scenes.stage3d import Dots, Segment, Solid, Stage

C = pm.CUBE
L = 3.3
COLORS = [cfg.FACT, cfg.GOLD, cfg.CYAN, cfg.GREEN, cfg.PURPLE, cfg.ORANGE]
FACES = [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]]
STAGE_AT = np.array([-2.7, -0.35, 0.0])
PANEL_X = 4.4


class Scene09Cube(Scene):
    def construct(self) -> None:
        play_scene(self)


def world(p) -> np.ndarray:
    """Model point (s, u, w) in [0, 1]³ → stage coordinates (w is up)."""
    p = np.asarray(p, dtype=float)
    return (np.stack([p[..., 0], p[..., 2], p[..., 1]], axis=-1) - 0.5) * L


def piece_vertices(order, explode: Callable[[], float]) -> Callable[[], np.ndarray]:
    v = pm.tetra_vertices(order)
    push = world(v.mean(axis=0)) * 1.9
    return lambda: world(v) + push * explode()


def make_stage(explode: Callable[[], float]) -> tuple[Stage, list[Solid], list[Segment]]:
    stage = Stage(at=STAGE_AT, zoom=1.0, yaw=-0.62, pitch=0.42, distance=40)
    corners = [np.array([a, b, c], dtype=float) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    edges = []
    for i, a in enumerate(corners):
        for b in corners[i + 1:]:
            if np.sum(np.abs(a - b)) == 1:
                edges.append(Segment(world(a), world(b), cfg.WHITE, 3, 0.7))
    stage.add_body(*edges)
    pieces = [Solid(piece_vertices(order, explode), FACES, color, opacity=0.92)
              for order, color in zip(pm.PERMUTATIONS3, COLORS)]
    for piece in pieces:
        piece.keep_in_frame = True
        piece.presence = 0.0
    stage.add_body(*pieces)
    return stage, pieces, edges


def play_scene(scene: Scene) -> None:
    t, _ = start(scene, "09", "Six pieces of a cube")
    explode = ValueTracker(0.0)
    stage, pieces, edges = make_stage(explode.get_value)
    stage.spin = 0.1

    # --- 0. the square becomes a cube ------------------------------------------------------------------------------------------------
    show(scene, stage, 1.2)
    moments = VGroup(*[eq_chip(n, c, cfg.FONT["section"]) for n, c in (("s", cfg.LAYER[1]), ("u", cfg.LAYER[2]),
                                                                        ("w", cfg.LAYER[3]))]).arrange(RIGHT, buff=0.4)
    moments.move_to([PANEL_X, 1.6, 0])
    head = words_panel("three moments", cfg.WHITE, size=cfg.FONT["body"], at=(PANEL_X, 2.75, 0))
    scene.play(FadeIn(head), LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in moments], lag_ratio=0.3), run_time=1.6)
    scene.wait(3.0)
    play_in(scene, t, 1, Wait(), run_time=1.0)

    # --- 1. one ordering is a tetrahedron ------------------------------------------------------------------------------------------------
    beat(scene, t, 1)
    order_tag = eq(r"w \le u \le s", cfg.FONT["section"], cfg.FACT).move_to([PANEL_X, 0.4, 0])
    scene.play(stage.fade(pieces[0], 1.0), run_time=1.6)
    scene.play(FadeIn(order_tag, shift=UP * 0.1), run_time=0.7)
    count = eq(r"3\cdot 2\cdot 1 = 6", cfg.FONT["section"], cfg.FACT).move_to([PANEL_X, -0.9, 0])
    orders = txt("orders", cfg.FONT["body"], cfg.FACT).next_to(count, DOWN, buff=0.3)
    scene.play(FadeIn(count, shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 2, FadeIn(orders), run_time=0.6)

    # --- 2. six equal pieces, apart and together ---------------------------------------------------------------------------------------------
    beat(scene, t, 2)
    scene.play(FadeOut(order_tag), LaggedStart(*[stage.fade(p, 1.0) for p in pieces[1:]], lag_ratio=0.2),
               run_time=1.6)
    scene.play(explode.animate.set_value(1.0), *stage.turn(pitch=0.62), *stage_fade(stage, edges, 0.25), run_time=2.4)
    sixth = eq(r"\text{each } \tfrac16 \text{ of the cube}", cfg.FONT["body"], cfg.FACT).move_to([PANEL_X, -2.75, 0])
    scene.play(FadeIn(sixth, shift=UP * 0.1), run_time=0.7)
    scene.wait(1.4)
    play_in(scene, t, 3, explode.animate.set_value(0.0), *stage.turn(pitch=0.42), *stage_fade(stage, edges, 0.7),
            run_time=2.0)

    # --- 3. random points agree ---------------------------------------------------------------------------------------------------------------
    beat(scene, t, 3)
    inside = C.inside()
    hit = Dots(world(C.points[inside]), cfg.FACT, radius=0.055)
    miss = Dots(world(C.points[~inside]), cfg.WHITE, radius=0.04, alpha=0.35)
    hidden(hit, miss)
    stage.add_body(miss, hit)
    hit.bias = miss.bias = 50.0
    scene.play(FadeOut(VGroup(count, orders, sixth)), *[stage.fade(p, 0.15) for p in pieces[1:]], stage.fade(pieces[0], 0.3),
               run_time=0.8)
    tally = VGroup(txt(f"{C.count}", cfg.FONT["section"], cfg.FACT),
                   txt(f"of {C.n} points", cfg.FONT["body"], cfg.WHITE)).arrange(RIGHT, buff=0.25, aligned_edge=DOWN)
    tally.move_to([PANEL_X, -0.2, 0])
    scene.play(stage.fade(miss, 1.0), stage.fade(hit, 1.0), FadeIn(tally), run_time=1.6)
    near = eq(r"\approx \tfrac16", cfg.FONT["section"], cfg.FACT).next_to(tally, DOWN, buff=0.35)
    play_in(scene, t, 4, FadeIn(near, shift=UP * 0.1), run_time=0.8)

    # --- 4. the pattern: 1, ½, ⅙, 1/24 … 1/n! ----------------------------------------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage, 0.8, FadeOut(VGroup(head, moments, tally, near)))
    seg = Line(LEFT * 0.8, RIGHT * 0.8, stroke_color=cfg.LAYER[1], stroke_width=8)
    tri = Polygon([-0.8, -0.7, 0], [0.8, -0.7, 0], [0.8, 0.8, 0], stroke_color=cfg.LAYER[2], stroke_width=4,
                  fill_color=cfg.LAYER[2], fill_opacity=0.35)
    tet = VGroup(Polygon([-0.8, -0.7, 0], [0.7, -0.8, 0], [0.4, 0.9, 0], stroke_color=cfg.LAYER[3], stroke_width=4,
                         fill_color=cfg.LAYER[3], fill_opacity=0.35),
                 Polygon([0.7, -0.8, 0], [0.9, -0.3, 0], [0.4, 0.9, 0], stroke_color=cfg.LAYER[3], stroke_width=4,
                         fill_color=cfg.LAYER[3], fill_opacity=0.18))
    four = txt("4D", cfg.FONT["section"], cfg.APPROX)
    shapes = VGroup(seg, tri, tet, four).arrange(RIGHT, buff=1.9).scale(1.25).move_to([0, 1.5, 0])
    fracs = VGroup(*[eq(f, cfg.FONT["section"], c) for f, c in ((r"1", cfg.LAYER[1]), (r"\tfrac12", cfg.LAYER[2]),
                                                                (r"\tfrac16", cfg.LAYER[3]),
                                                                (rf"\tfrac1{{{pm.FOUR_D_PIECES}}}", cfg.APPROX))])
    for f, s in zip(fracs, shapes):
        f.next_to(s, DOWN, buff=0.5).set_x(s.get_x())
    for s, f in zip(shapes, fracs):
        scene.play(FadeIn(s, scale=0.9), FadeIn(f, shift=UP * 0.1), run_time=0.7)
        scene.wait(0.35)
    general = eq([r"\frac{j_0\, t^3}{6}", r"\quad\cdots\quad", r"\frac{1}{n!}"], cfg.FONT["section"])
    paint(general, {0: cfg.LAYER[3], 1: cfg.MUTED, 2: cfg.FACT})
    general.move_to([0, -2.4, 0])
    scene.play(FadeIn(general[0], shift=UP * 0.1), run_time=0.8)
    play_in(scene, t, 5, FadeIn(general[1:], shift=UP * 0.1), run_time=0.8)

    # --- 5. ordering is the factorial -------------------------------------------------------------------------------------------------------------------
    beat(scene, t, 5)
    scene.play(FadeOut(VGroup(shapes, fracs, general)), run_time=0.5)
    name = VGroup(eq(r"n!", cfg.FONT["hero"], cfg.FACT),
                  txt("ways to put n moments in order", cfg.FONT["body"], cfg.WHITE)).arrange(DOWN, buff=0.5)
    name.move_to([0, 0.3, 0])
    scene.play(FadeIn(name[0], scale=1.1), run_time=0.8)
    scene.play(FadeIn(name[1], shift=UP * 0.1), run_time=0.7)
    finish(scene, t, fill=lambda s: [Indicate(name[0], color=cfg.FACT, scale_factor=1.08)])
