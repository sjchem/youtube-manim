"""Check that the drawn geometry obeys the mathematics it illustrates.

Without rendering anything, this builds the lesson's props from the scene
modules' own views, graphs and helpers and confirms:

* every Graph maps (x, y) → screen and back exactly; every OrbitView ghost
  (scenes 03, 11, 21, 22) runs through p(predict(order, t)) and starts on the
  ship; the ship's nose points along the velocity (counterclockwise);
* the layer arrows of scene 02 point along r′, r″, r‴ (velocity ⟂ position,
  acceleration toward the planet, jerk opposite the velocity);
* the scene 07 areas are 12 m and 9 m in graph units;
* the six scene 09 tetrahedra fill the cube exactly once (volumes ⅙, every
  sample point in exactly one piece);
* the sliding parabola of scene 10 matches the sine's height, slope and bend
  at every anchor;
* scene 11's dial pointer reaches the stations in derivative order and the
  values at 0 are the cycle 0, 1, 0, −1;
* scene 12's display colours exactly the decimals that already match;
* the bell walls (scene 13) sit at the pole distance; the towers of scene 14
  peak over ±i and the floor disc reaches them exactly; scene 15's circle
  passes through both towers and its shadow is −0.41 … 2.41;
* scene 16's zoom is equal-aspect and its spoken digits match f(0.1);
* the spring (scene 17) is the square term of the bond's expansion and its
  swing averages to zero; the scene 18 tilt leans outward and the average
  marker lands on the true time average of the exact motion;
* scene 19's ball goes downhill at every step, the arrow points against the
  gradient, and the path zigzags across the valley while creeping along it;
* scene 20's bowls touch the loss (same height, slope, bend) and every jump
  lands on the bottom of its bowl.

    python -m utils.visual_contract_audit
"""

from __future__ import annotations

import math

import numpy as np


def main() -> int:
    import config as cfg
    from manim_scenes import scene_02_one_instant as s02
    from manim_scenes import scene_03_predictions as s03
    from manim_scenes import scene_04_knobs as s04
    from manim_scenes import scene_06_recipe as s06
    from manim_scenes import scene_07_triangle as s07
    from manim_scenes import scene_09_cube as s09
    from manim_scenes import scene_10_anchor as s10
    from manim_scenes import scene_11_sine as s11
    from manim_scenes import scene_12_calculator as s12
    from manim_scenes import scene_13_bell as s13
    from manim_scenes import scene_14_towers as s14
    from manim_scenes import scene_15_move_anchor as s15
    from manim_scenes import scene_16_flat as s16
    from manim_scenes import scene_17_bridge as s17
    from manim_scenes import scene_18_lopsided as s18
    from manim_scenes import scene_19_gradient as s19
    from manim_scenes import scene_20_newton as s20
    from manim_scenes import scene_21_synthesis as s21
    from manim_scenes.taylor_props import Graph, ship_at
    from utils import taylor_models as pm

    failures: list[str] = []
    count = 0

    def check(ok: bool, message: str) -> None:
        nonlocal count
        count += 1
        if not ok:
            failures.append(message)

    def near(a, b, tol: float = 1e-9) -> bool:
        return bool(np.allclose(np.asarray(a, dtype=float), np.asarray(b, dtype=float), atol=tol))

    # 1. Graphs: (x, y) ↔ screen round trip.
    graphs = {"04": s04.make_graph(), "06": Graph(**s06.GRAPH), "07": s07.make_graph(), "10": s10.make_graph(),
              "11": s11.make_graph(), "13": s13.make_graph(), "17": s17.make_graph(), "20": s20.make_graph()}
    for key, g in graphs.items():
        for x, y in ((0.0, 0.0), (1.0, 0.5), (-0.7, 1.3)):
            check(near(g.xy(g.p(x, y)), (x, y)), f"graph {key}: xy(p(x, y)) = (x, y)")

    # 2. Orbit ghosts and the ship.
    O = pm.ORBIT
    for key, view in (("03", s03.VIEW), ("11", s11.VIEW), ("21", s21.VIEW)):
        for order in range(4):
            ghost = view.ghost(order, upto=1.0)
            pts = np.asarray(ghost.get_anchors())
            check(near(pts[0], view.at(0)), f"view {key}: order-{order} ghost starts on the ship")
            check(near(pts[-1], view.p(O.predict(order, 1.0)), 1e-6), f"view {key}: ghost {order} ends at p(predict)")
        for tt in (0.0, 0.8, 2.0):
            craft = ship_at(view, tt)
            nose = craft.nose_point - craft.orbit_anchor
            velocity = np.array([-math.sin(tt), math.cos(tt), 0.0])
            check(float(np.dot(nose, velocity)) / np.linalg.norm(nose) > 0.95, f"view {key}: ship nose along v at t={tt}")
    far = s11.VIEW.ghost(pm.SINE.orbit_order, upto=pm.SINE.orbit_turn).get_anchors()[-1]
    check(np.linalg.norm(far - s11.VIEW.at(pm.SINE.orbit_turn)) < 0.05, "scene 11: the high-order ghost stays on the ring")

    # 3. Scene 02 layer arrows point along the derivatives.
    for k in (1, 2, 3):
        arrow = s02.layer_arrow(k)
        d = arrow.tip() - arrow.tail()
        want = np.array([*O.derivative(k), 0.0])
        check(abs(float(np.dot(d, want)) / (np.linalg.norm(d) * np.linalg.norm(want)) - 1) < 1e-9,
              f"scene 02: arrow {k} along r^({k})")
    check(abs(float(np.dot(O.derivative(1), O.true(0)))) < 1e-12, "velocity ⟂ position")
    check(float(np.dot(O.derivative(2), O.true(0))) < 0, "acceleration points to the planet")
    check(float(np.dot(O.derivative(3), O.derivative(1))) < 0, "jerk opposite the velocity")

    # 4. Scene 07 areas, in graph units.
    A, g = pm.AREA, graphs["07"]

    def area(poly) -> float:
        v = poly.get_vertices()[:, :2]
        return 0.5 * abs(float(np.dot(v[:, 0], np.roll(v[:, 1], 1)) - np.dot(v[:, 1], np.roll(v[:, 0], 1))))

    unit = g.xu * g.yu
    rect = s07.area_under(g, lambda x: A.v0, A.t, cfg.WHITE)
    tri = s07.area_under(g, lambda x: A.accel * x, A.t, cfg.WHITE)
    check(abs(area(rect) / unit - A.rectangle) < 1e-6, "scene 07: rectangle area = 12")
    check(abs(area(tri) / unit - A.triangle) < 1e-6, "scene 07: triangle area = 9")

    # 5. Scene 09: six tetrahedra fill the cube once.
    vols = [pm.tetra_volume(pm.tetra_vertices(o)) for o in pm.PERMUTATIONS3]
    check(all(abs(v - 1 / 6) < 1e-12 for v in vols) and abs(sum(vols) - 1) < 1e-12, "scene 09: six pieces of ⅙")
    hits = sum(pm.CUBE.inside(o).astype(int) for o in pm.PERMUTATIONS3)
    check(bool(np.all(hits == 1)), "scene 09: every sample point lies in exactly one piece")
    for o in pm.PERMUTATIONS3:
        piece = s09.piece_vertices(o, lambda: 0.0)()
        check(near(piece, s09.world(pm.tetra_vertices(o))), f"scene 09: piece {o} drawn at its vertices")

    # 6. Scene 10: the sliding parabola matches height, slope and bend.
    h = 1e-4
    for a in np.linspace(pm.ANCHOR.a_from, pm.ANCHOR.a_to, 7):
        q = lambda x: pm.sin_quadratic(a, x)
        ok = (abs(q(a) - math.sin(a)) < 1e-12 and abs((q(a + h) - q(a - h)) / (2 * h) - math.cos(a)) < 1e-7
              and abs((q(a + h) - 2 * q(a) + q(a - h)) / h ** 2 + math.sin(a)) < 1e-4)
        check(ok, f"scene 10: parabola matches sin at a = {a:.2f}")

    # 7. Scene 11 dial: quarter turns in derivative order.
    for k, (tex, direction) in enumerate(s11.STATIONS):
        tip = np.array([math.sin(k * math.pi / 2), math.cos(k * math.pi / 2), 0.0])
        check(near(tip, direction), f"scene 11: {k} quarter turns point at {tex}")
    values = [math.sin(0), math.cos(0), -math.sin(0), -math.cos(0)]
    check(values == pm.SINE.cycle_at_zero, "scene 11: station values at 0 are 0, 1, 0, −1")

    # 8. Scene 12: green digits are exactly the matching decimals.
    K = pm.CALC
    for k in range(1, K.terms + 1):
        shown = s12.display(K.shown(k), K.locked(k))
        green = sum(1 for glyph in shown if glyph.get_fill_color().to_hex().upper() == str(cfg.APPROX).upper())
        expected = K.locked(k) + (K.shown(k).index(".") + 1 if K.locked(k) else 0)
        check(green == expected, f"scene 12: term {k} colours {expected} glyphs green")

    # 9. Walls, towers, discs.
    B = pm.BELL
    check(abs(s13.R - min(abs(p) for p in B.poles)) < 1e-12, "scene 13: walls at the distance to the nearest pole")
    grid, heat = s14.landscape()
    for p in B.poles:
        half = np.where((-grid[..., 2] / s14.S) * p.imag > 0, heat, -1.0)
        tops = np.argwhere(half >= half.max() - 1e-12)
        centre = np.mean([[grid[r, c][0] / s14.S, -grid[r, c][2] / s14.S] for r, c in tops], axis=0)
        check(near(centre, [p.real, p.imag], 1e-9), f"scene 14: the tower over {p} peaks there")
    for p in B.poles:
        check(abs(np.linalg.norm(s14.w(p.real, p.imag) - s14.w(0, 0)) - s14.S * s14.R) < 1e-12,
              "scene 14: the disc's rim reaches the tower")
    for p in B.poles:
        check(abs(np.linalg.norm(s15.p(p) - s15.p(s15.A)) - s15.U * s15.RA) < 1e-12, "scene 15: the circle passes the tower")
    for x in (s15.LO, s15.HI):
        check(abs(np.linalg.norm(s15.p(x) - s15.p(s15.A)) - s15.U * s15.RA) < 1e-12, "scene 15: shadow ends on the circle")

    # 10. Scene 16: equal aspect; the digits are f(0.1)'s.
    curve = np.asarray(s16.window_curve(pm.FLAT.zooms[0])[1].get_anchors())
    k16 = s16.HALF_SCREEN / pm.FLAT.zooms[0]
    xs = (curve[:, 0] - s16.ORIGIN_AT[0]) / k16
    check(np.allclose((curve[:, 1] - s16.ORIGIN_AT[1]) / k16, pm.flat(xs), atol=1e-9), "scene 16: equal-aspect curve")
    mantissa = f"{pm.FLAT.value:.2e}"
    check(mantissa.startswith("3.72") and int(mantissa.split("e")[1]) == -(pm.FLAT.zeros_after_point + 1),
          "scene 16: 0.(43 zeros)372")

    # 11. Bond: spring = square term; symmetric swing; lopsided average.
    Bd = pm.BOND
    qs = np.linspace(-0.4, 0.4, 9)
    check(np.allclose(Bd.spring(qs), Bd.taylor[2] * qs ** 2), "scene 17: the spring is the square term")
    for E in Bd.energies:
        ts = np.linspace(0, 2 * math.pi / Bd.omega0, 4000, endpoint=False)
        check(abs(float(np.mean(Bd.q_spring(E, ts)))) < 1e-9, "scene 17: the spring's average stays at rest")
        check(abs(Bd.mean_q(E) - Bd.mean_q_numeric(E)) < 1e-4, "scene 18: the average marker is the true average")
        phase = np.linspace(0, 2 * math.pi, 4000, endpoint=False)
        check(abs(float(np.mean(Bd.q_phase(E, phase))) - Bd.mean_q(E)) < 1e-4, "scene 18: phase form gives the same mean")
    check(Bd.mean_q(Bd.energies[1]) > Bd.mean_q(Bd.energies[0]) > 0, "scene 18: hotter shifts further out")
    tilt = lambda q: s18.C2 * q ** 2 + s18.C3 * q ** 3
    check(tilt(0.4) < tilt(-0.4), "scene 18: the cubic tilt leans toward stretching")
    check(s17.atoms_at(0.3)[1].get_center()[0] > s17.atoms_at(0.0)[1].get_center()[0], "scene 17: +q stretches the pair")

    # 12. Scene 19: downhill steps, against the gradient.
    Bw = pm.BOWL
    path = Bw.path
    losses = [float(Bw.loss(*p)) for p in path]
    check(all(a > b for a, b in zip(losses, losses[1:])), "scene 19: every step lowers the loss")
    for p, q in zip(path, path[1:]):
        step = q - p
        g19 = Bw.grad(p)
        check(float(np.dot(step, g19)) < 0, "scene 19: each step goes against the gradient")
    ys = path[:6, 1]
    check(all(a * b < 0 for a, b in zip(ys, ys[1:])), "scene 19: the path zigzags across the valley")
    check(all(a > b > 0 for a, b in zip(path[:, 0], path[1:, 0])), "scene 19: and creeps along it")
    check(near(s19.position(3), path[3]), "scene 19: the ball sits on the computed path")

    # 13. Scene 20: bowls touch the loss; jumps land in the bowl's bottom.
    N = pm.NEWTON
    for w, w_next in zip(N.path, N.path[1:]):
        m = lambda x: N.model(w, x)
        same = (abs(m(w) - N.loss(w)) < 1e-12 and abs((m(w + h) - m(w - h)) / (2 * h) - N.d1(w)) < 1e-6
                and abs((m(w + h) - 2 * m(w) + m(w - h)) / h ** 2 - N.d2(w)) < 1e-3)
        check(same, f"scene 20: bowl at w = {w:.2f} touches the loss")
        check(abs((m(w_next + h) - m(w_next - h)) / (2 * h)) < 1e-6, "scene 20: the jump lands on the bowl's bottom")
    check(abs(N.bowl_jump - N.m) < 1e-12, "scene 20: one jump on the exact bowl")

    if failures:
        print("visual_contract_audit: FAILED")
        for message in failures:
            print("  -", message)
        return 1
    print(f"visual_contract_audit: {count} contracts — OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
