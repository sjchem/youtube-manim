"""Check that the drawn geometry obeys the mathematics it illustrates.

Without rendering anything, this builds the lesson's props from the scene
modules' own planes and helpers and confirms:

* every plane maps z → screen and back exactly, and an arrow's tip is p(z);
* addition (scene 07) closes the parallelogram: p(z + w) = p(z) + p(w) − p(0);
* the conjugate (scene 09) is a mirror image in the real axis;
* the modulus circle (scene 11) has screen radius |z| × unit and passes
  through every "same modulus" point;
* the argument arcs (scene 12) end on the arrows they measure, and the
  calculator's ray points opposite to −3 − 4i;
* i z (scene 13) is perpendicular to z with the same screen length, and the
  house turned by i keeps every side and every corner angle;
* (1 + i) z (scene 14) is the diagonal of the square on z and i z;
* every dial setting (scene 15) scales lengths by |w|, turns by arg w and keeps
  the carried grid square;
* De Moivre's dots (scene 18) sit on the unit circle 30° apart and the spiral
  reaches −8i; the (1 + iπ/n)ⁿ walks (scene 19) end at the model's end points
  and creep toward −1;
* the helix (scene 20) projects to the unit circle end-on, a sine wave from the
  side and a cosine wave from above, and sits over −1 at θ = π.

    python -m utils.visual_contract_audit
"""

from __future__ import annotations

import cmath
import math

import numpy as np


def main() -> int:
    import config  # noqa: F401  (makes the repo importable)
    from manim_scenes import complex_props as cp
    from manim_scenes import scene_07_addition as s07
    from manim_scenes import scene_08_multiplication as s08
    from manim_scenes import scene_10_division as s10
    from manim_scenes import scene_17_angles_add as s17
    from manim_scenes import scene_09_conjugate as s09
    from manim_scenes import scene_11_modulus as s11
    from manim_scenes import scene_12_argument as s12
    from manim_scenes import scene_13_times_i as s13
    from manim_scenes import scene_14_stretch_turn as s14
    from manim_scenes import scene_15_two_dials as s15
    from manim_scenes import scene_18_de_moivre as s18
    from manim_scenes import scene_19_small_turns as s19
    from manim_scenes import scene_20_euler_identity as s20
    from manim_scenes.stage3d import Stage
    from utils import complex_models as pm

    failures: list[str] = []
    count = 0

    def check(ok: bool, message: str) -> None:
        nonlocal count
        count += 1
        if not ok:
            failures.append(message)

    def near(a, b, tol: float = 1e-9) -> bool:
        return bool(np.allclose(np.asarray(a, dtype=float), np.asarray(b, dtype=float), atol=tol))

    # 1. Planes: z ↔ screen round trip; an arrow's tip is p(z).
    planes = {"07": s07.make_plane(), "11": s11.make_plane(), "12": s12.make_plane(), "13": s13.make_plane(),
              "14": s14.make_plane(), "15": s15.make_plane(), "18u": s18.unit_plane(), "18s": s18.spiral_plane(),
              "19": s19.make_plane()}
    for key, plane in planes.items():
        for z in (0, 1, 1j, 2 + 1j, -3 - 4j, 0.6 + 0.8j):
            check(abs(plane.z_of(plane.p(z)) - z) < 1e-12, f"plane {key}: z_of(p(z)) = z for {z}")
        arrow = plane.arrow(2 + 1j, live=False)
        check(near(arrow.tip(), plane.p(2 + 1j)) and near(arrow.tail(), plane.p(0)), f"plane {key}: arrow 0 → 2 + i")

    # 2. Addition closes the parallelogram (scene 07).
    A, plane = pm.ADD, planes["07"]
    check(near(plane.p(A.total), plane.p(A.z) + plane.p(A.w) - plane.p(0)), "z + w is the parallelogram's far corner")
    shifted = plane.arrow(A.w + A.z, tail=A.z, live=False)
    check(near(shifted.tip() - shifted.tail(), plane.p(A.w) - plane.p(0)), "w slid to z's tip keeps its length and direction")

    # 3. The conjugate is a mirror in the real axis (scene 09).
    C = pm.CONJ
    p9 = cp.ComplexPlane(s09.CENTER, s09.UNIT)
    a, b = p9.p(C.z), p9.p(C.bar)
    check(near([a[0], a[1] + b[1]], [b[0], 2 * p9.p(0)[1]]), "z̄ is z reflected in the real axis")

    # 4. The modulus circle (scene 11).
    M, plane = pm.MODARG, planes["11"]
    ring = plane.circle(M.modulus)
    check(abs(ring.width / 2 - M.modulus * plane.unit) < 1e-6, "circle radius = |3 + 4i| × unit")
    for w in M.same_circle + (M.z, M.rival):
        check(abs(np.linalg.norm(plane.p(w) - plane.p(0)) - M.modulus * plane.unit) < 1e-9, f"{w} lies on the circle")

    # 5. Argument arcs (scene 12).
    plane = planes["12"]
    for start, end, z in ((0.0, cmath.phase(M.z), M.z), (0.0, math.radians(M.trap_arg), M.trap)):
        arc = cp.static_arc(plane, start, end, radius=1.0)
        tip = arc.get_end() - plane.p(0)
        check(abs(math.atan2(tip[1], tip[0]) - cmath.phase(z)) < 1e-6, f"arc ends on the arrow to {z}")
    calc = cmath.rect(1.0, math.radians(M.calculator))
    check(abs(cmath.phase(calc / M.trap) - math.pi) < 1e-9 or abs(cmath.phase(calc / M.trap) + math.pi) < 1e-9,
          "the calculator's 53.13° ray points exactly opposite to −3 − 4i")
    check(abs(M.trap_past_half - 360 - M.trap_arg) < 1e-9, "the dashed 233.13° arc and the −126.87° arc end together")

    # 6. Multiplying by i (scene 13): perpendicular, same length; the house turns rigidly.
    T, plane = pm.TIMES_I, planes["13"]
    u, v = plane.p(T.z) - plane.p(0), plane.p(T.image) - plane.p(0)
    check(abs(np.dot(u, v)) < 1e-9 and abs(np.linalg.norm(u) - np.linalg.norm(v)) < 1e-9, "iz ⟂ z, |iz| = |z| on screen")
    check(np.cross(u, v)[2] > 0, "iz is a counterclockwise quarter turn of z")
    base, turned = cp.house_points(1), cp.house_points(1j)
    sides = lambda pts: [abs(pts[k] - pts[k - 1]) for k in range(len(pts))]          # noqa: E731
    check(np.allclose(sides(base), sides(turned)), "the house's sides keep their lengths under × i")
    check(np.allclose(pm.shape_angles(base), pm.shape_angles(turned)), "the house's corners keep their angles under × i")
    check(all(abs(q - 1j * p) < 1e-12 for p, q in zip(cp.door_points(1), cp.door_points(1j))), "the door turns with the house")

    # 7. (1 + i) z is the square's diagonal (scene 14).
    P, plane = pm.PRODUCT, planes["14"]
    corner = plane.p(P.z) + (plane.p(1j * P.z) - plane.p(0))
    check(near(corner, plane.p(P.value)), "z + iz lands on (1 + i) z = 1 + 3i")
    check(abs(abs(P.value) / abs(P.z) - math.sqrt(2)) < 1e-12 and abs(pm.arg_deg(P.value / P.z) - 45) < 1e-9,
          "the diagonal is √2 longer and 45° further round")

    # 8. Dials (scene 15): every setting scales by |w|, turns by arg w, keeps squares square.
    D = pm.DIALS
    for r, deg in ((1.0, D.angle_only), (D.length_only, 0.0), D.both, (abs(1j), pm.arg_deg(1j))):
        w = D.w(r, deg)
        moved = cp.house_points(w)
        check(all(abs(abs(q) - r * abs(p)) < 1e-9 for p, q in zip(base, moved)), f"dial {r}, {deg}°: lengths × {r}")
        check(np.allclose(pm.shape_angles(base), pm.shape_angles(moved)), f"dial {r}, {deg}°: corner angles kept")
        grid = cp.mapped_grid(planes["15"], w, reach=1)
        d1 = grid[0].get_end() - grid[0].get_start()
        d2 = grid[1].get_end() - grid[1].get_start()
        check(abs(np.dot(d1, d2)) < 1e-9 * np.linalg.norm(d1) * np.linalg.norm(d2) + 1e-9,
              f"dial {r}, {deg}°: carried grid lines stay perpendicular")

    # 9. De Moivre (scene 18): dots on the unit circle 30° apart; twelve steps home; the spiral.
    Dm = pm.DEMOIVRE
    for k in range(1, Dm.steps_home + 1):
        z = Dm.unit_power(k)
        check(abs(abs(z) - 1) < 1e-12 and abs(cmath.phase(z / Dm.unit_power(k - 1)) - math.radians(Dm.step_deg)) < 1e-9,
              f"z^{k} on the unit circle, one step further")
    check(abs(Dm.unit_power(Dm.steps_home) - 1) < 1e-9, "the twelfth step lands on 1")
    check(abs(Dm.power(Dm.worked_n) - Dm.worked) < 1e-9 and abs(Dm.worked + 8j) < 1e-9, "the spiral's sixth dot is −8i")
    for m in range(1, Dm.worked_n + 1):
        check(abs(abs(Dm.power(m)) / abs(Dm.power(m - 1)) - math.sqrt(2)) < 1e-9, f"spiral step {m}: × √2")

    # 10. Euler walks (scene 19): the polylines end where the model says, creeping toward −1.
    EL, plane = pm.EULER_LIMIT, planes["19"]
    previous = math.inf
    for n in EL.steps:
        w = s19.walk(plane, n)
        end = w[0].points[-1]
        check(near(end, plane.p(EL.end(n)), 1e-6), f"walk n = {n} ends at (1 + iπ/n)^n")
        gap = abs(EL.end(n) + 1)
        check(gap < previous, f"walk n = {n} ends nearer −1")
        previous = gap

    # 11. The helix (scene 20): end-on a circle, side a sine, above a cosine; over −1 at θ = π.
    def view(yaw: float, pitch: float, theta: float) -> np.ndarray:
        stage = Stage(at=[0, 0, 0], yaw=yaw, pitch=pitch, distance=1e9)
        return stage.screen_point(s20.world(theta))

    for th in np.linspace(0, 2 * math.pi, 13):
        end_on = view(*s20.END_ON, th) - view(*s20.END_ON, 0) + np.array([s20.RAD, 0, 0])
        check(abs(end_on[0] - s20.RAD * math.cos(th)) < 1e-6 and abs(end_on[1] - s20.RAD * math.sin(th)) < 1e-6,
              f"end-on view at θ = {th:.2f}: (cos θ, sin θ)")
        check(abs(view(*s20.SIDE, th)[1] - s20.RAD * math.sin(th)) < 1e-6, f"side view at θ = {th:.2f}: sin θ")
        check(abs(view(*s20.ABOVE, th)[1] - s20.RAD * math.cos(th)) < 1e-6, f"view from above at θ = {th:.2f}: cos θ")
    re, im = pm.helix(math.pi)[1:]
    check(abs(complex(re, im) + 1) < 1e-12, "the helix is over −1 at θ = π")

    # Visual-first actions use these functions for their live arrow endpoints.
    check(abs(s08.multiplication_value(0)-pm.PRODUCT.z)<1e-12, "multiplication experiment starts at z")
    check(abs(s08.multiplication_value(1)-pm.PRODUCT.value)<1e-12, "multiplication experiment lands on zw")
    for fraction in (0.25, 0.5, 0.75):
        value=s08.multiplication_value(fraction)
        check(abs(abs(value/pm.PRODUCT.z)-abs(pm.PRODUCT.w)**fraction)<1e-12, "multiplication experiment scales continuously")
        value=s10.division_value(fraction)
        check(abs(value*cmath.rect(abs(pm.DIVISION.bottom)**fraction,cmath.phase(pm.DIVISION.bottom)*fraction)-pm.DIVISION.top)<1e-12, "division experiment reverses each partial action")
    check(abs(s10.division_value(0)-pm.DIVISION.top)<1e-12, "division begins at numerator")
    check(abs(s10.division_value(1)-pm.DIVISION.quotient)<1e-12, "division ends at quotient")
    p=pm.POLAR_PRODUCT
    check(abs(s17.turn_value(p.r1,p.alpha)-p.z1)<1e-12, "first turn reaches starting multiplier")
    check(abs(s17.turn_value(p.r,p.angle)-p.value)<1e-12, "two turns and stretch reach 6i")
    check(abs(s17.turn_value(p.r,p.angle)/p.z2-p.z1)<1e-12, "undoing second multiplier restores the first arrow")

    if failures:
        print("visual_contract_audit: FAILED")
        for message in failures:
            print("  -", message)
        return 1
    print(f"visual_contract_audit: {count} contracts — OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
