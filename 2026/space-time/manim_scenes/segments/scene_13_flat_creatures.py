"""Sequence 13 — the flat creatures' triangle. Three chips name what geometry
studies: distances, angles, directions. The school rules on a flat panel:
two parallel lines that never meet, a triangle whose angles sum to 180°, a
circle with C = 2πr. "flat geometry" — and a warning chip: not every space.
A wireframe sphere turns slowly; flat creatures (small glowing dots) glide
along its surface. One creature walks the brief's triangle, drawn as computed
great-circle arcs: from the north pole south to the equator, a 90° turn, a
quarter of the way around the equator, another turn, and back to the pole.
Gold corner marks appear at each vertex with the computed angle, 90°, and
the sum reads 270°, beside a crossed-out 180°. Chip: measured from inside.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene13FlatCreatures(Scene):
    def construct(self) -> None:
        play_scene(self)


def play_scene(scene: Scene) -> None:
    t = start(scene, "13")

    # --- 0. Distances, angles, directions ----------------------------------------------------------------
    ideas = VGroup(chip("distances", cfg.MEASURE, cfg.FONT["section"]), chip("angles", cfg.GOLD, cfg.FONT["section"]),
                   chip("directions", cfg.SPACETIME, cfg.FONT["section"])).arrange(RIGHT, buff=0.6).move_to(UP * 0.3)
    fit_width(ideas, 13.6)
    play_in(scene, t, 1, LaggedStart(*[FadeIn(i, shift=UP * 0.2) for i in ideas], lag_ratio=0.35), run_time=2.4)

    # --- 1. The school rules ------------------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(FadeOut(ideas), run_time=0.6)
    xs = (-4.8, 0.0, 4.8)
    boxes = VGroup(*[panel(4.3, 4.4).move_to([x, 0.5, 0]) for x in xs])
    par = VGroup(Line([xs[0] - 1.6, 1.2, 0], [xs[0] + 1.6, 1.2, 0], stroke_color=cfg.SPACETIME, stroke_width=5),
                 Line([xs[0] - 1.6, 0.0, 0], [xs[0] + 1.6, 0.0, 0], stroke_color=cfg.SPACETIME, stroke_width=5))
    par_tag = txt("never meet", cfg.FONT["small"], cfg.WHITE).move_to([xs[0], -1.0, 0])
    A, B, C = np.array([xs[1] - 1.5, -0.3, 0]), np.array([xs[1] + 1.5, -0.3, 0]), np.array([xs[1] + 0.4, 1.9, 0])
    tri = Polygon(A, B, C, stroke_color=cfg.GOLD, stroke_width=5, fill_color=cfg.GOLD, fill_opacity=0.08)
    tri_tag = eq(r"180^\circ", cfg.FONT["label"], cfg.GOLD).move_to([xs[1], -1.0, 0])
    circ = Circle(radius=1.15, stroke_color=cfg.MEASURE, stroke_width=5).move_to([xs[2], 0.6, 0])
    rad = Line(circ.get_center(), circ.get_center() + RIGHT * 1.15, stroke_color=cfg.WHITE, stroke_width=3)
    circ_tag = eq(r"C = 2\pi r", cfg.FONT["label"], cfg.MEASURE).move_to([xs[2], -1.0, 0])
    scene.play(FadeIn(boxes[0]), Create(par), run_time=0.9)
    scene.play(FadeIn(par_tag), run_time=0.5)
    scene.wait(0.8)
    scene.play(FadeIn(boxes[1]), Create(tri), run_time=0.9)
    scene.play(FadeIn(tri_tag), run_time=0.5)
    scene.wait(1.6)
    scene.play(FadeIn(boxes[2]), Create(circ), Create(rad), run_time=0.9)
    play_in(scene, t, 2, FadeIn(circ_tag), run_time=0.6)

    # --- 2. Those rules describe flat geometry ------------------------------------------------------------
    beat(scene, t, 2)
    flat = chip("flat geometry", cfg.WHITE, cfg.FONT["body"]).move_to(DOWN * 2.6)
    scene.play(FadeIn(flat, shift=UP * 0.15), run_time=0.8)
    scene.wait(1.4)
    not_all = chip("not every space", cfg.WARNING, cfg.FONT["body"]).move_to(DOWN * 2.6)
    play_in(scene, t, 3, fade_through(flat, not_all), run_time=0.8)

    # --- 3. Flat creatures on a sphere ---------------------------------------------------------------------
    beat(scene, t, 3)
    scene.play(FadeOut(VGroup(boxes, par, par_tag, tri, tri_tag, circ, rad, circ_tag, not_all)), run_time=0.7)
    Rs = 2.7
    stage = Stage(UP * 0.1, zoom=1.0, yaw=-0.5, pitch=0.42, sway=0.0)
    globe = sphere_mesh(stage, (0.0, 0.0, 0.0), Rs, cfg.CYAN, lat=11, lon=22, opacity=0.40)
    clock = Knob(0.0)
    drive(stage, clock, 1.0)
    rng = np.random.default_rng(cfg.SEED + 13)
    starts = [(rng.uniform(-0.9, 1.2), rng.uniform(0, 2 * np.pi), rng.uniform(-1, 1)) for _ in range(7)]

    def creatures() -> np.ndarray:
        out = []
        for lat0, lon0, w in starts:
            out.append(pm.sphere_point(lat0 + 0.25 * np.sin(0.4 * clock.value + lon0), lon0 + 0.3 * w * clock.value,
                                       Rs * 1.02))
        return np.array(out)

    crowd = GlowDots(creatures, cfg.CORAL, radius=0.07, reach=2.2)
    crowd.bias = 4.0
    stage.add_body(crowd)
    show(scene, stage, 1.2)
    scene.play(*stage.turn(yaw=-0.95), run_time=4.0)
    inside = chip("never up off the surface", cfg.CORAL, cfg.FONT["body"]).move_to(DOWN * 3.15)
    scene.play(FadeIn(inside, shift=UP * 0.15), run_time=0.8)
    play_in(scene, t, 4, *stage.turn(yaw=-0.78, pitch=0.5), run_time=4.0)

    # --- 4. Walk the triangle --------------------------------------------------------------------------------
    beat(scene, t, 4)
    scene.play(stage.fade(crowd, 0.0), FadeOut(inside), run_time=0.6)
    n, a, b = (Rs * p for p in pm.octant_triangle())
    walker_at = Knob(0.0)
    legs = [pm.arc(n, a, 80) * 1.03, pm.arc(a, b, 80) * 1.03, pm.arc(b, n, 80) * 1.03]
    route = np.vstack(legs)

    def walker() -> np.ndarray:
        k = int(np.clip(walker_at.value, 0, 1) * (len(route) - 1))
        return route[k]

    hiker = Ball(walker, 0.11, cfg.CORAL)
    hiker.bias = 8.0
    stage.add_body(hiker)
    sides = [sphere_arc(stage, p, q, cfg.GOLD, width=6) for p, q in ((n, a), (a, b), (b, n))]
    for side in sides:
        side.presence = 0.0
    scene.play(stage.fade(hiker, 1.0), run_time=0.5)
    for k, side in enumerate(sides):
        scene.play(walker_at.to(stage, (k + 1) / 3, rate_func=linear), stage.fade(side, 1.0, rate_func=linear),
                   run_time=3.2)
        if k < 2:
            scene.wait(0.8)
    play_in(scene, t, 5, *stage.turn(yaw=-0.82), run_time=1.0)

    # --- 5. Ninety, ninety, ninety: 270 degrees -----------------------------------------------------------------
    beat(scene, t, 5)
    corners = [(n, a, b), (a, b, n), (b, n, a)]
    angles = pm.octant_angles()
    marks = [corner_mark(stage, p, q, r, cfg.WHITE, size=0.3, radius=Rs) for p, q, r in corners]
    for m in marks:
        m.presence = 0.0
    labels = []
    offsets = (UP * 0.45, LEFT * 0.75 + DOWN * 0.2, RIGHT * 0.75 + DOWN * 0.2)
    for (p, _, _), ang, off in zip(corners, angles, offsets):
        tag = Tag(eq(rf"{fx(ang)}^\circ", cfg.FONT["label"], cfg.GOLD), p * 1.05, off)
        tag.presence = 0.0
        stage.add_overlay(tag)
        labels.append(tag)
    for m, tag in zip(marks, labels):
        scene.play(stage.fade(m, 1.0), stage.fade(tag, 1.0), run_time=0.7)
        scene.wait(0.6)
    total = eq(rf"{fx(sum(angles))}^\circ", cfg.FONT["title"], cfg.GOLD).move_to(RIGHT * 5.0 + UP * 2.6)
    flat_sum = eq(r"180^\circ", cfg.FONT["section"], cfg.MUTED).next_to(total, DOWN, buff=0.4)
    x_out = strike(flat_sum)
    scene.play(FadeIn(total, scale=1.1), run_time=0.8)
    play_in(scene, t, 6, FadeIn(flat_sum), Create(x_out), run_time=0.8)

    # --- 6. Curvature, measured from inside -----------------------------------------------------------------
    beat(scene, t, 6)
    found = chip("curvature, measured from inside", cfg.GEOMETRY, cfg.FONT["body"]).move_to(DOWN * 3.15)
    scene.play(FadeIn(found, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, stage)
