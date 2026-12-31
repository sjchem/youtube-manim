"""Sequence 14 — three kinds of geometry. On the wireframe sphere, spokes of
equal length r run down from the north pole and a cyan geodesic circle joins
their ends. The circle grows to the equator, and two bars compare: 2πr
against the measured circumference, which reaches only 64% (computed
sin(r/R)/(r/R) at r = πR/2). Positive curvature: chips "> 180°" and
"C < 2πr". A saddle surface (schematic, labelled) with a triangle whose sides
bow inward: "< 180°", "C > 2πr", negative curvature (sinh(x)/x for the
circle). A flat plane with the school triangle and circle: zero curvature.
The three surfaces stand side by side labelled +, 0 and −, and a chip
notes that spacetime is four-dimensional but the idea is the same.
"""

from manim_scenes.common import *
from manim_scenes.spacetime import *


class Scene14ThreeGeometries(Scene):
    def construct(self) -> None:
        play_scene(self)


def saddle(stage: Stage, centre, size: float, depth: float, color: str, n: int = 15) -> Mesh:
    u = np.linspace(-1, 1, n)
    U, V = np.meshgrid(u, u, indexing="ij")
    c = np.asarray(centre, dtype=float)
    grid = np.stack([c[0] + size * U, c[1] + depth * (U * U - V * V), c[2] + size * V], axis=-1)
    mesh = Mesh(grid, color, width=2.0, opacity=0.7)
    stage.add_body(mesh)
    return mesh


def flat_sheet(stage: Stage, centre, size: float, color: str, n: int = 11) -> Mesh:
    u = np.linspace(-1, 1, n)
    U, V = np.meshgrid(u, u, indexing="ij")
    c = np.asarray(centre, dtype=float)
    mesh = Mesh(np.stack([c[0] + size * U, c[1] + 0 * U, c[2] + size * V], axis=-1), color, width=2.0, opacity=0.7)
    stage.add_body(mesh)
    return mesh


def play_scene(scene: Scene) -> None:
    t = start(scene, "14")

    # --- 0. A circle around the pole on the sphere ----------------------------------------------------------
    Rs = 2.6
    stage = Stage(UP * 0.2 + LEFT * 2.2, zoom=1.0, yaw=-0.6, pitch=0.5, sway=0.0)
    sphere_mesh(stage, (0.0, 0.0, 0.0), Rs, cfg.CYAN, lat=11, lon=22, opacity=0.40)
    reach = Knob(0.55)                                              # r / R

    def spokes() -> list[np.ndarray]:
        return [pm.arc(pm.sphere_point(np.pi / 2, 0) * Rs, pm.sphere_point(np.pi / 2 - reach.value, lon) * Rs, 40) * 1.02
                for lon in np.linspace(0, 2 * np.pi, 8, endpoint=False)]

    spoke_bodies = []
    for k in range(8):
        body = Curve(lambda k=k: spokes()[k], cfg.WHITE, width=3.0, glow=False)
        body.bias = 5.0
        spoke_bodies.append(body)
    ring = Curve(lambda: np.array([pm.sphere_point(np.pi / 2 - reach.value, lon, Rs * 1.02)
                                   for lon in np.linspace(0, 2 * np.pi, 120)]), cfg.SPACETIME, width=6.0)
    ring.bias = 6.0
    stage.add_body(*spoke_bodies, ring)
    for body in (*spoke_bodies, ring):
        body.presence = 0.0
    show(scene, stage, 1.0)
    scene.play(*[stage.fade(b, 1.0) for b in spoke_bodies], run_time=1.6)
    scene.play(stage.fade(ring, 1.0), run_time=1.4)
    play_in(scene, t, 1, *stage.turn(yaw=-0.9), run_time=4.0)

    # --- 1. The equator: only 64% of 2πr ----------------------------------------------------------------------
    beat(scene, t, 1)
    scene.play(reach.to(stage, np.pi / 2, rate_func=smooth), run_time=2.4)
    ratio = pm.sphere_circle_ratio(np.pi / 2)
    full = Rectangle(width=5.0, height=0.55, stroke_width=0, fill_color=cfg.MUTED, fill_opacity=0.5)
    meas = Rectangle(width=5.0 * ratio, height=0.55, stroke_width=0, fill_color=cfg.SPACETIME, fill_opacity=0.95)
    full.move_to(RIGHT * 4.4 + UP * 1.4)
    meas.next_to(full, DOWN, buff=0.75).align_to(full, LEFT)
    full_tag = eq(r"2\pi r", cfg.FONT["label"], cfg.MUTED).next_to(full, UP, buff=0.18).align_to(full, LEFT)
    meas_tag = eq("C", cfg.FONT["label"], cfg.SPACETIME).next_to(meas, UP, buff=0.18).align_to(meas, LEFT)
    pct = txt(f"{fx(100 * ratio)}%", cfg.FONT["section"], cfg.SPACETIME).next_to(meas, DOWN, buff=0.35).align_to(meas, LEFT)
    scene.play(GrowFromEdge(full, LEFT), FadeIn(full_tag), run_time=1.0)
    scene.play(GrowFromEdge(meas, LEFT), FadeIn(meas_tag), run_time=1.2)
    play_in(scene, t, 2, FadeIn(pct, shift=UP * 0.1), run_time=0.8)

    # --- 2. Positive curvature --------------------------------------------------------------------------------
    beat(scene, t, 2)
    pos = VGroup(chip("positive curvature", cfg.GREEN, cfg.FONT["body"]),
                 eq_chip(r"\text{triangle} > 180^\circ", cfg.WHITE, cfg.FONT["small"]),
                 eq_chip(r"C < 2\pi r", cfg.WHITE, cfg.FONT["small"])).arrange(DOWN, buff=0.35).move_to(RIGHT * 4.4 + UP * 0.6)
    scene.play(FadeOut(VGroup(full, meas, full_tag, meas_tag, pct)), run_time=0.5)
    play_in(scene, t, 3, LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in pos], lag_ratio=0.3), run_time=1.6)

    # --- 3. The saddle: negative curvature --------------------------------------------------------------------
    beat(scene, t, 3)
    hide(scene, stage, 0.7, FadeOut(pos))
    stage2 = Stage(UP * 0.3 + LEFT * 2.2, zoom=1.0, yaw=0.7, pitch=0.5, sway=0.02)
    saddle(stage2, (0.0, 0.0, 0.0), 2.8, 1.3, cfg.SPACETIME)
    corners = [(-1.6, -0.5), (1.4, -1.2), (0.3, 1.7)]

    def lift(p) -> np.ndarray:
        x, z = p
        return np.array([x, 1.3 * ((x / 2.8) ** 2 - (z / 2.8) ** 2) + 0.03, z])

    def bowed(p, q, bend: float) -> np.ndarray:
        s = np.linspace(0, 1, 40)[:, None]
        mid = (np.array(p) + np.array(q)) / 2
        inward = -mid / (np.linalg.norm(mid) + 1e-9)
        pts = np.array(p) * (1 - s) + np.array(q) * s + bend * np.sin(np.pi * s) * inward[None, :]
        return np.array([lift(v) for v in pts])

    tri = [Curve(bowed(corners[i], corners[(i + 1) % 3], 0.45), cfg.GOLD, width=6.0) for i in range(3)]
    for c in tri:
        c.bias = 5.0
    stage2.add_body(*tri)
    show(scene, stage2, 1.0)
    neg = VGroup(chip("negative curvature", cfg.ORANGE, cfg.FONT["body"]),
                 eq_chip(r"\text{triangle} < 180^\circ", cfg.WHITE, cfg.FONT["small"]),
                 eq_chip(r"C > 2\pi r", cfg.WHITE, cfg.FONT["small"])).arrange(DOWN, buff=0.35).move_to(RIGHT * 4.4 + UP * 0.6)
    schematic = txt("schematic", cfg.FONT["tiny"], cfg.MUTED).move_to(LEFT * 2.2 + DOWN * 3.2)
    scene.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in neg[1:]], lag_ratio=0.3), FadeIn(schematic),
               *stage2.turn(yaw=0.95), run_time=2.4)
    scene.wait(2.0)
    play_in(scene, t, 4, FadeIn(neg[0], shift=UP * 0.15), *stage2.turn(yaw=1.1), run_time=1.6)

    # --- 4. The flat plane: zero curvature --------------------------------------------------------------------
    beat(scene, t, 4)
    hide(scene, stage2, 0.6, FadeOut(neg), FadeOut(schematic))
    stage3 = Stage(UP * 0.3 + LEFT * 2.2, zoom=1.0, yaw=0.7, pitch=0.6, sway=0.0)
    flat_sheet(stage3, (0.0, 0.0, 0.0), 2.8, cfg.SPACETIME)
    tri3 = [Curve(np.array([lift_flat for lift_flat in np.linspace([*corners[i][:1], 0.02, corners[i][1]],
                                                                  [corners[(i + 1) % 3][0], 0.02, corners[(i + 1) % 3][1]], 20)]),
                  cfg.GOLD, width=6.0) for i in range(3)]
    stage3.add_body(*tri3)
    show(scene, stage3, 0.8)
    zero = VGroup(chip("zero curvature", cfg.WHITE, cfg.FONT["body"]),
                  eq_chip(r"\text{triangle} = 180^\circ", cfg.WHITE, cfg.FONT["small"]),
                  eq_chip(r"C = 2\pi r", cfg.WHITE, cfg.FONT["small"])).arrange(DOWN, buff=0.35).move_to(RIGHT * 4.4 + UP * 0.6)
    play_in(scene, t, 5, FadeIn(zero, shift=UP * 0.15), run_time=1.0)

    # --- 5. Three geometries; spacetime is richer but the idea is the same ----------------------------------
    beat(scene, t, 5)
    hide(scene, stage3, 0.6, FadeOut(zero))
    row = Stage(UP * 0.6, zoom=0.6, yaw=0.0, pitch=0.42, sway=0.0)
    sphere_mesh(row, (-7.4, 0.0, 0.0), 2.3, cfg.SPACETIME, lat=11, lon=22, opacity=0.6)
    flat_sheet(row, (0.0, 0.0, 0.0), 2.4, cfg.SPACETIME)
    saddle(row, (7.4, 0.0, 0.0), 2.4, 1.1, cfg.SPACETIME)
    show(scene, row, 1.0)
    signs = VGroup(*[eq(s, cfg.FONT["title"], c) for s, c in (("+", cfg.GREEN), ("0", cfg.WHITE), ("-", cfg.ORANGE))])
    for s, x in zip(signs, (-4.6, 0.0, 4.6)):
        s.move_to([x, -1.9, 0])
    scene.play(LaggedStart(*[FadeIn(s, shift=UP * 0.15) for s in signs], lag_ratio=0.3), run_time=1.4)
    richer = chip("spacetime: 4D, same idea", cfg.GEOMETRY, cfg.FONT["body"]).move_to(DOWN * 3.2)
    scene.play(FadeIn(richer, shift=UP * 0.15), run_time=0.8)
    finish(scene, t, row)
