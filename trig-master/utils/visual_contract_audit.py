"""Check that the drawn geometry obeys the mathematics it illustrates.

Without rendering anything, this builds the film's props from the scene
modules' own geometry functions and confirms:

* scene 01: the 3D rotor and recorder share height and front-plane depth;
  the highlighted triangle has perpendicular legs and the correct radius;
  the pendulum preserves its length in the small-angle regime, and the
  illustrative ECG repeats continuously without becoming a sine wave;
* scene 10: the graph's vertical unit equals the circle radius;
* scene 09: each mirror sends the 30° point to the point the formulas name
  (y axis → 150°, centre → 210°, x axis → −30°, y = x → 60°);
* scene 11: the extended radius meets the tangent line x = 1 at height tan θ,
  and the drawn ray stays on the radius line;
* scene 14: the reflected sine piece lies on y = sin⁻¹x, and the boxed
  answers are inside their principal ranges;
* scene 15: every drawn crossing solves its equation, and none is missing;
* scene 18: the head-to-tail arrows stay perpendicular, the total arrow has
  length R, and its height is a sin x + b cos x;
* scene 20: the triangle is drawn to scale (sides and angles match the model);
* scene 22: the drawn outline bounds the sum and touches it, and the sum equals
  the sum-to-product form.

    python -m utils.visual_contract_audit
"""

from __future__ import annotations

import math

import numpy as np


def main() -> int:
    import config  # noqa: F401  (makes the repo importable)
    from manim_scenes import scene_01_hook as s01
    from manim_scenes import scene_09_allied_angles as s09
    from manim_scenes import scene_10_unrolling as s10
    from manim_scenes import scene_11_other_graphs as s11
    from manim_scenes import scene_14_principal_values as s14
    from manim_scenes import scene_15_general_solutions as s15
    from manim_scenes import scene_18_harmonic_form as s18
    from manim_scenes import scene_20_solving_triangle as s20
    from manim_scenes import scene_22_beats as s22
    from utils import trig_models as pm
    from utils.trig_math import point_on_circle

    failures: list[str] = []
    passed = 0

    def check(ok: bool, message: str) -> None:
        nonlocal passed
        if ok:
            passed += 1
        else:
            failures.append(message)

    # 1. The new 3D opening uses the same world height on the rotor and recorder.
    from manim_scenes.stage3d import Stage
    front = Stage(zoom=1.0, yaw=0.0, pitch=0.0, distance=28)
    for theta in np.linspace(0, 2 * math.pi, 13):
        p, q = s01.marker_point(theta), s01.recording_point(theta)
        check(abs(p[1] - q[1]) < 1e-9, f"scene 01: equal world height at {theta:.2f}")
        check(abs(p[2] - q[2]) < 1e-9, f"scene 01: equal front-plane depth at {theta:.2f}")
        check(abs(front.screen_point(p)[1] - front.screen_point(q)[1]) < 1e-9,
              f"scene 01: level projected guide at {theta:.2f}")
        origin, foot, tip = s01.triangle_points(theta)
        check(abs((foot - origin) @ (tip - foot)) < 1e-9, f"scene 01: right triangle at {theta:.2f}")
        check(abs(np.linalg.norm(tip - origin) - s01.ROTOR_RADIUS) < 1e-9,
              f"scene 01: radius unchanged at {theta:.2f}")
    check(abs(s01.recording_point(2 * math.pi)[0] - s01.recording_point(0)[0] - s01.GRAPH_WIDTH) < 1e-9,
          "scene 01: one full turn fills exactly one graph width")
    from manim_scenes import opening_examples as exhibits
    for phase in np.linspace(0, 4*math.pi, 25):
        bob = exhibits.pendulum_bob(phase)
        check(abs(np.linalg.norm(bob-exhibits.PIVOT)-exhibits.LENGTH) < 1e-9,
              f"scene 01: pendulum length stays fixed at {phase:.2f}")
        theta = math.atan2(bob[0]-exhibits.PIVOT[0], exhibits.PIVOT[1]-bob[1])
        check(abs(theta/exhibits.AMPLITUDE-math.sin(phase)) < 1e-9,
              f"scene 01: plotted sine agrees with pendulum angle at {phase:.2f}")
    amplitude = exhibits.AMPLITUDE
    check(0 < amplitude <= .2 and abs(math.sin(amplitude)/amplitude-1) < .007,
          "scene 01: pendulum remains within the small-angle approximation")
    cycles = np.linspace(-1, 2, 601)
    check(np.allclose(exhibits.ecg_signal(cycles), exhibits.ecg_signal(cycles+1), atol=1e-12),
          "scene 01: illustrative ECG is periodic")
    check(abs(float(exhibits.ecg_signal(-1e-7)-exhibits.ecg_signal(1e-7))) < 1e-6,
          "scene 01: ECG has no seam between beats")
    # A pulse retains higher-frequency content instead of silently turning into a sine.
    spectrum = np.fft.rfft(exhibits.ecg_signal(np.arange(512)/512))
    check(np.linalg.norm(spectrum[2:]) > .3*np.linalg.norm(spectrum[1:]),
          "scene 01: ECG remains visibly non-sinusoidal")
    # A growing trace changes its depth centroid. Check the actual paint order
    # throughout the camera turn, including early traces at the panel's left.
    from manim import ValueTracker
    from manim_scenes.stage3d import Grid
    for name, waveform in (("pendulum", lambda u: np.sin(2*math.pi*u)),
                           ("ECG", exhibits.ecg_signal)):
        phase = ValueTracker(0)
        parts = exhibits.monitor(color=config.CYAN, phase=phase, waveform=waveform)
        glass = next(p for p in parts if isinstance(p, Grid))
        screen = Stage(distance=30)
        screen.add_body(*parts)
        for end in np.linspace(.001, 4*math.pi, 9):
            phase.set_value(end)
            for yaw, pitch in ((-.22, .12), (0, .1), (.12, .07)):
                screen.yaw, screen.pitch = yaw, pitch
                screen.refresh()
                order = {id(m): i for i, m in enumerate(screen.world.submobjects)}
                check(all(order[id(p.mob)] > order[id(glass.mob)] for p in parts[-3:]),
                      f"scene 01: {name} ink stays above glass at {end:.2f}, view {yaw:.2f}")
    axes = s10.wave_axes()
    for theta in np.linspace(0, 2 * math.pi, 13):
        p = point_on_circle(theta, s10.RADIUS, s10.CENTER)
        q = axes.c2p(theta, math.sin(theta))
        check(abs(p[1] - q[1]) < 1e-6, f"scene 10: projector level at theta={theta:.2f}")

    # 2. Scene 09: mirrors.
    base = math.radians(pm.ALLIED.base_deg)
    c, s = math.cos(base), math.sin(base)
    images = {"y-axis": (-c, s), "origin": (-c, -s), "x-axis": (c, -s), "y=x": (s, c)}
    for key, deg in s09.mirror_targets().items():
        t = math.radians(deg)
        check(np.allclose((math.cos(t), math.sin(t)), images[key], atol=1e-9), f"scene 09: mirror {key} lands at {deg}°")
    for key in ("y-axis", "origin"):
        check(abs(s09.mirror_targets()[key] - pm.ALLIED.mirrors[key]) < 1e-9, f"scene 09: {key} target matches model")

    # 3. Scene 11: tangent construction.
    for deg in (10, 30, pm.OTHER.probe_deg, 60, 65):
        theta = math.radians(deg)
        if s11.RC * math.tan(theta) > s11.Y_LIMIT:     # clipped at the frame edge on purpose
            continue
        hit = s11.tangent_hit(theta)
        check(abs(hit[0] - (s11.C0[0] + s11.RC)) < 1e-9, f"scene 11: hit point on the tangent line at {deg}°")
        check(abs((hit[1] - s11.C0[1]) / s11.RC - math.tan(theta)) < 1e-9, f"scene 11: hit height = tan {deg}°")
    for deg in (20, 50, 80, 88, 100, 135):
        theta = math.radians(deg)
        d = s11.ray_end(theta) - s11.C0
        check(abs(d[0] * math.sin(theta) - d[1] * math.cos(theta)) < 1e-9 and d @ np.array([math.cos(theta), math.sin(theta), 0]) > 0,
              f"scene 11: drawn ray on the radius at {deg}°")

    # 4. Scene 14: the reflection is the inverse graph; answers in range.
    for x, y in s14.mirrored_arcsin():
        # sin y = x (well conditioned at the ends, unlike asin) and y inside the principal range.
        check(abs(math.sin(y) - x) < 1e-9 and abs(y) <= math.pi / 2 + 1e-9,
              f"scene 14: reflected point ({x:.3f}, {y:.3f}) on y = asin x")
    P = pm.PRINCIPAL
    check(-math.pi / 2 <= float(P.arcsin_pi) * math.pi <= math.pi / 2, "scene 14: arcsin answer in [-pi/2, pi/2]")
    check(0 <= float(P.arccos_pi) * math.pi <= math.pi, "scene 14: arccos answer in [0, pi]")
    check(-math.pi / 2 <= float(P.trap_answer_pi) * math.pi <= math.pi / 2, "scene 14: trap answer in range")
    check(abs(math.sin(float(P.trap_answer_pi) * math.pi) - math.sin(float(P.trap_pi) * math.pi)) < 1e-12,
          "scene 14: trap twin at the same height")

    # 5. Scene 15: crossings solve their equations, and none is missing.
    G = pm.GENERAL
    for level, xs in ((float(G.level), s15.demo_solutions()), (G.valid_root, s15.check_solutions())):
        for x in xs:
            check(abs(math.sin(x) - level) < 1e-9, f"scene 15: sin({x:.3f}) = {level}")
        grid = np.linspace(s15.X_LO, s15.X_HI, 20001)
        crossings = int(np.sum(np.diff(np.sign(np.sin(grid) - level)) != 0))
        inside = [x for x in xs if s15.X_LO <= x <= s15.X_HI]
        check(crossings == len(inside), f"scene 15: {len(inside)} drawn crossings of level {level}, graph has {crossings}")

    # 6. Scene 18: rotating arrows.
    H = pm.HARMONIC
    for x in np.linspace(0, 2 * math.pi, 17):
        a_tip, b_tip = s18.phasor_tips(x)
        u, v = a_tip - s18.PH_C, b_tip - a_tip
        check(abs(u @ v) < 1e-9, f"scene 18: arrows perpendicular at x={x:.2f}")
        check(abs(np.linalg.norm(b_tip - s18.PH_C) - s18.K * H.R) < 1e-9, f"scene 18: total arrow length R at x={x:.2f}")
        check(abs((b_tip - s18.PH_C)[1] - s18.K * H.value(x)) < 1e-9, f"scene 18: total height = a sin x + b cos x at x={x:.2f}")
        check(abs(H.value(x) - H.compact(x)) < 1e-9, f"scene 18: R sin(x + alpha) form at x={x:.2f}")
    axes = s18.make_axes()
    unit = axes.c2p(0, 1)[1] - axes.c2p(0, 0)[1]
    check(abs(unit - s18.K) < 1e-9, "scene 18: graph and arrows share the vertical scale")

    # 7. Scene 20: triangle to scale.
    T = pm.TRIANGLE
    V = s20.screen_vertices()
    side = lambda p, q: float(np.linalg.norm(V[p] - V[q])) / s20.SCALE  # noqa: E731
    check(abs(side("B", "C") - T.a) < 1e-9, "scene 20: side a to scale")
    check(abs(side("A", "C") - T.b) < 1e-9, "scene 20: side b to scale")
    check(abs(side("A", "B") - T.c) < 1e-9, "scene 20: side c to scale")

    def angle(at: str, p: str, q: str) -> float:
        u, w = V[p] - V[at], V[q] - V[at]
        return math.degrees(math.acos(float(u @ w) / (np.linalg.norm(u) * np.linalg.norm(w))))
    check(abs(angle("A", "B", "C") - T.A_deg) < 1e-9, "scene 20: angle A to scale")
    check(abs(angle("B", "A", "C") - T.B_deg) < 1e-9, "scene 20: angle B to scale")
    check(abs(angle("C", "A", "B") - T.C_deg) < 1e-9, "scene 20: angle C to scale")
    check(max(T.a, T.b, T.c) == T.c and max(T.A_deg, T.B_deg, T.C_deg) == T.C_deg,
          "scene 20: longest side faces the largest angle")

    # 8. Scene 22: the outline bounds the sum, touches it, and is the product form.
    B = pm.BEATS
    ts = np.linspace(0, 1, 4001)
    total = B.show_sum(ts)
    check(np.allclose(total, B.show_product(ts), atol=1e-9), "scene 22: sum equals 2 sin(mean) cos(half difference)")
    env = B.show_envelope(ts)
    check(bool(np.all(np.abs(total) <= env + 1e-9)), "scene 22: outline bounds the sum")
    period = 1 / (B.show_f2 - B.show_f1)
    for k in range(int(round(1 / period))):
        window = (ts >= k * period) & (ts < (k + 1) * period)
        check(abs(np.max(np.abs(total[window])) - 2) < 0.05, f"scene 22: sum reaches the outline in beat {k + 1}")
    axes = s22.wave_axes(0.0, 2.3, 2.2)
    up, down = s22.envelope_points(axes, B.show_f2)
    for p, q, t in zip(up, down, np.linspace(0, 1, len(up))):
        y = axes.p2c(p)[1]
        check(abs(y - B.show_envelope(np.array([t]))[0]) < 1e-9 and abs(axes.p2c(q)[1] + y) < 1e-9,
              f"scene 22: drawn outline at t={t:.3f}")

    if failures:
        print(f"visual contracts: {len(failures)} FAILED of {passed + len(failures)}")
        for message in failures:
            print("  -", message)
        return 1
    print(f"visual contracts: {passed} checks — OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
