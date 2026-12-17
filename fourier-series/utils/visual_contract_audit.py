"""Check that the drawn geometry obeys the mathematics it illustrates.

Without rendering anything, this builds the lesson's props from the scene
modules' own planes, graphs and helpers and confirms:

* every Graph and Plane maps model → screen and back exactly;
* projectors are level: a clock's tip height and the graph's y for the same
  value sit at the same screen height (scenes 03, 04: graph y_unit = clock
  unit, same baseline);
* the scene 03 spring is a helix whose end-on view is a circle and whose side
  view is the sine wave;
* the scene 04 chain's tip is the model's tip, and its height is the opening
  sound;
* the scene 05 fan freezes under the matched strobe, creeps forward
  (counterclockwise) half a turn a second under the slower one, and stands
  still in the turning camera;
* in scene 06 a clock is frozen in the camera exactly when the camera's speed
  equals its own, and at speed 2 nothing freezes;
* the scene 07 snapshots of a lone spinning clock average to the centre, the
  mixture's land on the frozen clock's tip (⅓, angle 0), and at speed 2 on
  the centre;
* scene 08's shadow is 3 and does not move when the tip moves up; the
  product averages are 0, ½, 0 and ⅙ = ½ × ⅓;
* the scene 09 mirror pair only moves up and down (its tip is i·sin), and the
  b_n bars are the hidden sizes 1, 0, ⅓, 0, ⅕;
* scene 10's sums sit on the midpoint at the jump, zig-zag round π/4 at the
  middle, and the 100-wave sum hugs the step away from the jumps;
* scene 11's overshoot stays near 9 % while its peak moves toward the jump,
  and the rebuilt picture rings past its original brightness;
* scene 12's chain is the rebuild, clocks turn both ways, and the error falls
  stage by stage to under 1 % of the drawing's height;
* scene 13's layers split the clocks by speed without overlap, the
  slow-layer-off drawing is a small tangle, and 20 clocks keep ≥ 99 %;
* scene 14's ring is hot on top and cold below (colours from the model),
  and faster harmonics fade n² times faster;
* scene 15 keeps ¼, 1/16, 1/64 of the waves, the stars fade first, and the
  packet narrows as waves are added;
* scene 16's layers sit behind the sound and add up to it exactly.

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

import numpy as np


def _helpers():
    failures: list[str] = []
    count = [0]

    def check(ok: bool, message: str) -> None:
        count[0] += 1
        if not ok:
            failures.append(message)

    def near(a, b, tol: float = 1e-9) -> bool:
        return bool(np.allclose(np.asarray(a, dtype=complex), np.asarray(b, dtype=complex), atol=tol))

    return failures, count, check, near


# ---------------------------------------------------------------------------
# Reusable contracts (also run on broken props by --negative)
# ---------------------------------------------------------------------------


def level_projector(plane, graph, value_fn, z_fn, ts) -> bool:
    """A clock tip and the graph point for the same time sit at the same screen height."""
    return all(abs(plane.p(z_fn(t))[1] - graph.p(t, value_fn(t))[1]) < 1e-9 for t in ts)


def frozen_in_camera(clock, m: float, ts) -> bool:
    from utils.fourier_models import in_camera
    seen = in_camera(clock.at(ts), ts, m)
    return bool(np.allclose(seen, seen[0], atol=1e-9))


def only_vertical(clocks, ts) -> bool:
    from utils.fourier_models import tip
    z = tip(clocks, ts)
    return bool(np.allclose(np.real(z), 0, atol=1e-12))


def main() -> int:
    import config as cfg
    from manim_scenes import scene_03_clock_shadow as s03
    from manim_scenes import scene_04_clocks_on_clocks as s04
    from manim_scenes import scene_06_frequency_lock as s06
    from manim_scenes import scene_07_average as s07
    from manim_scenes import scene_10_square_wave as s10
    from manim_scenes import scene_11_gibbs as s11
    from manim_scenes import scene_12_drawing as s12
    from manim_scenes import scene_13_layers as s13
    from manim_scenes import scene_14_heat_ring as s14
    from manim_scenes import scene_16_revealed as s16
    from manim_scenes.fourier_props import ClockChain, Graph, Plane
    from utils import fourier_models as pm

    failures, count, check, near = _helpers()
    ts = np.linspace(0, 2, 41)

    # 1. Maps round trip.
    for name, g in (("03", s03.WAVE), ("04", s04.WAVE), ("10", s10.G), ("11", s11.Z), ("14", s14.TG)):
        for x, y in ((0.0, 0.0), (0.3, 0.7), (1.1, -0.4)):
            check(near(g.xy(g.p(x, y)), (x, y)), f"scene {name}: graph round trip at ({x}, {y})")
    for name, p in (("03", s03.CLOCK), ("04", s04.P), ("06", s06.P), ("07", s07.P), ("12", s12.BIG), ("13", s13.BIG)):
        for z in (0j, 0.4 - 0.7j, -1.2 + 0.3j):
            check(near(p.z(p.p(z)), z), f"scene {name}: plane round trip at {z}")

    # 2. Level projectors (scenes 03, 04).
    one = pm.Clock(1, 1.0)
    check(level_projector(s03.CLOCK, s03.WAVE, lambda t: float(s03.Sh.height(t)),
                          lambda t: complex(one.at(t)), ts), "scene 03: the projector from the clock to the sine is level")
    C = pm.CHORD
    check(level_projector(s04.P, s04.WAVE, lambda t: float(C.wave(t)), lambda t: complex(pm.tip(C.clocks, t)), ts),
          "scene 04: the projector from the chain tip to the sound is level")

    # 3. Scene 03: the helix.
    ss = np.linspace(0, s03.Sh.helix_turns, 200)
    pts = np.array([s03.helix_point(s) for s in ss])
    check(np.allclose(np.hypot(pts[:, 1], pts[:, 2]), s03.R3), "scene 03: end on, the spring is a circle")
    check(np.allclose(pts[:, 1], s03.R3 * np.sin(2 * np.pi * ss)), "scene 03: side on, the spring is the sine wave")
    check(np.all(np.diff(pts[:, 0]) > 0), "scene 03: time runs along the spring's axis")

    # 4. Scene 04: the chain is the model; its height is the sound.
    clock = {"t": 0.0}
    chain = ClockChain(s04.P, C.clocks, lambda: clock["t"])
    for t in (0.0, 0.13, 0.37, 0.81):
        clock["t"] = t
        check(near(chain.tip(), pm.tip(C.clocks, t)), f"scene 04: chain tip is the model at t = {t}")
        check(abs(chain.tip().imag - float(C.wave(t))) < 1e-12, f"scene 04: tip height is the sound at t = {t}")

    # 5. Scene 05: the fan.
    F = pm.FAN
    flashes = np.arange(1, 40) / F.flashes_matched
    seen = np.array([F.seen(s, F.flashes_matched) for s in flashes]) % (2 * np.pi)
    check(np.allclose(np.minimum(seen, 2 * np.pi - seen), 0, atol=1e-6), "scene 05: the matched strobe freezes the fan")
    steps = np.diff([F.seen((k + 1e-6) / F.flashes_slow, F.flashes_slow) for k in range(20)]) % (2 * np.pi)
    check(np.allclose(steps, steps[0]) and 0 < steps[0] < np.pi, "scene 05: the slower strobe creeps forward (counterclockwise)")
    check(abs(steps[0] * F.flashes_slow / (2 * np.pi) - F.creep(F.flashes_slow)) < 1e-9,
          "scene 05: the creep is half a turn each second")
    check(np.allclose(F.in_camera(np.linspace(0, 1, 11), F.turns_per_s), 0), "scene 05: in the turning camera the fan stands still")

    # 6. Scene 06: frozen exactly at the matching speed.
    t6 = np.linspace(0, 1, 37)
    for m in C.locks:
        for c in C.clocks:
            check(frozen_in_camera(c, m, t6) == (c.n == m), f"scene 06: camera {m}, clock {c.n}×")
        check((s06.frozen_index(m) is None) == (m not in C.harmonics), f"scene 06: the glow marks the frozen clock at {m}")

    # 7. Scene 07: snapshot averages.
    times = s07.snapshot_times()
    check(len(times) == C.samples, "scene 07: twenty-four snapshots")
    m3 = C.harmonics[1]
    for c in C.clocks:
        if c.n != m3:
            check(abs(np.mean(pm.in_camera(c.at(times), times, m3))) < 1e-12, f"scene 07: lone {c.n}× clock averages to the centre")
    check(near(C.lock(m3), C.size_of(m3)), "scene 07: the mixture lands on the frozen tip (⅓, angle 0)")
    check(abs(C.lock(2)) < 1e-12, "scene 07: at speed 2 the average is the centre")

    # 8. Scene 08: projection and product averages.
    A = pm.ARROW
    check(abs(A.project((1, 0)) - A.across) < 1e-12, "scene 08: the shadow of (3, 2) is 3")
    moved = pm.Arrow2D(A.across, A.up + 1)
    check(abs(moved.project((1, 0)) - A.project((1, 0))) < 1e-12, "scene 08: moving up never changes across")
    check(abs(pm.product_average(1, 3)) < 1e-9, "scene 08: 1× · 3× averages to zero")
    check(abs(pm.product_average(3, 3) - 0.5) < 1e-9, "scene 08: 3× · 3× averages to one half")
    check(abs(C.project(2)) < 1e-9, "scene 08: sound · 2× averages to zero")
    check(abs(C.project(3) - 0.5 * C.size_of(3)) < 1e-9, "scene 08: sound · 3× is half of the hidden size")

    # 9. Scene 09: mirror pair and the bars.
    check(only_vertical(pm.MIRROR, ts), "scene 09: the mirror pair only moves up and down")
    check(np.allclose(pm.tip(pm.MIRROR, ts), 1j * np.sin(2 * np.pi * ts)), "scene 09: the pair's tip is i·sin")
    check(pm.MIRROR[0].n == -pm.MIRROR[1].n, "scene 09: the pair turns opposite ways")
    sizes = [Fraction(C.b(m)).limit_denominator(64) for m in range(1, 6)]
    check(sizes == [1, 0, Fraction(1, 3), 0, Fraction(1, 5)], "scene 09: b₁…b₅ are 1, 0, ⅓, 0, ⅕")

    # 10. Scene 10: the square wave.
    S = pm.SQUARE
    check(all(abs(S.at_jump(n)) < 1e-12 for n in S.cases), "scene 10: at the jump every sum sits on the midpoint")
    sums = [S.at_middle(k) for k in range(1, S.challenge_terms + 1)]
    check(all((v - S.height) * (-1) ** k > 0 for k, v in enumerate(sums)), "scene 10: the sums zig-zag round π/4")
    check(all(abs(a - S.height) > abs(b - S.height) for a, b in zip(sums, sums[1:])), "scene 10: and close in on it")
    away = np.concatenate([np.linspace(0.1, 0.4, 50), np.linspace(0.6, 0.9, 50)])
    check(np.max(np.abs(S.partial(S.cases[-1], away) - S.target(away))) < 0.02, "scene 10: 100 waves hug the step away from the jumps")
    check(len(s10.partial_curve(1)[-1].points) == len(s10.partial_curve(100)[-1].points), "scene 10: the morphs keep their point count")

    # 11. Scene 11: Gibbs and ringing.
    over = [S.overshoot(n) for n in S.gibbs_cases]
    check(all(0.085 < o < 0.095 for o in over), "scene 11: the overshoot stays near 9 %")
    peaks = [S.peak_time(n) for n in S.gibbs_cases]
    check(all(a > b for a, b in zip(peaks, peaks[1:])), "scene 11: the ripple squeezes toward the jump")
    check(all(S.partial(n, S.peak_time(n)) > S.height for n in S.gibbs_cases), "scene 11: the peak sits above the step")
    R = pm.RINGING
    check(R.overshoot > 0.05 and R.undershoot > 0.02, "scene 11: the rebuilt picture rings beside its edges")

    # 12. Scene 12: drawing.
    D = pm.DRAWING
    errors = [D.error(n) for n in D.stages]
    check(all(a > b for a, b in zip(errors, errors[1:])), "scene 12: each stage is closer to the drawing")
    check(errors[-1] < 0.01 * D.height, "scene 12: 100 clocks are within 1 % of the drawing's height")
    orders = D.order(10)
    check(any(n > 0 for n in orders) and any(n < 0 for n in orders), "scene 12: clocks turn both ways")
    clock["t"] = 0.27
    chain12 = ClockChain(s12.BIG, D.clocks(25), lambda: clock["t"], base=D.centre, arrows=False)
    check(near(chain12.tip(), D.rebuild(D.clocks(25), 0.27)), "scene 12: the chain draws the rebuild")
    check(near(s12.pen_at(np.arange(D.samples) / D.samples), D.outline), "scene 12: the pen runs along the outline")

    # 13. Scene 13: layers and compression.
    layers = D.layers
    speeds = [abs(c.n) for name in layers for c in layers[name]]
    check(len(speeds) == len(set((c.n for name in layers for c in layers[name]))), "scene 13: no clock in two layers")
    check(max(abs(c.n) for c in layers["slow"]) < min(abs(c.n) for c in layers["middle"])
          and max(abs(c.n) for c in layers["middle"]) < min(abs(c.n) for c in layers["fast"]), "scene 13: layers sorted by speed")
    full = D.rebuild(layers["slow"] + layers["middle"] + layers["fast"], s13.TS) - D.centre
    tangle = D.rebuild(layers["middle"] + layers["fast"], s13.TS) - D.centre
    check(np.max(np.abs(tangle)) < 0.5 * np.max(np.abs(full)), "scene 13: without the slow layer the drawing collapses")
    check(D.energy_share(D.keep_count) >= D.keep_fraction, "scene 13: the biggest 20 keep ≥ 99 %")

    # 14. Scene 14: the ring.
    H = pm.HEAT
    check(H.temperature(np.pi / 2, 0.0) > 0.9 * H.hot and H.temperature(3 * np.pi / 2, 0.0) < H.cold + 0.1 * H.hot,
          "scene 14: hot on top, cold below")
    check(s14.heat_color(H.hot) == cfg.HOT and s14.heat_color(H.cold) == cfg.ICE, "scene 14: colours come from the temperature")
    ring = s14.Ring(lambda: 0.0)
    top = ring.sample_point(0.25)
    check(top[1] > s14.RING_C[1] + 0.8 * s14.RING_R, "scene 14: the hot scan point is on the upper rim")
    mesh = ring.bodies[0]
    angles = np.array([np.pi / 2, 3 * np.pi / 2])
    expected = (H.temperature(angles, 0.0) - H.cold) / (H.hot - H.cold)
    check(np.allclose(mesh.heat(angles), expected),
          "scene 14: the lit surface samples the same hot and cold halves as the plot")
    for n in H.shown_harmonics[1:]:
        s = 0.01
        rate = math.log(H.amplitude(n) / H.amplitude(n, s)) / math.log(H.amplitude(1) / H.amplitude(1, s))
        check(abs(rate - H.fade_rate(n)) < 1e-9, f"scene 14: the {n}× harmonic fades {n * n} times faster")
    check(abs(H.temperature(np.linspace(0, 2 * np.pi, 50), H.snapshots[-1]) - H.mean).max() < 0.1 * H.swing,
          "scene 14: the last snapshot is close to 50 °C everywhere")

    # 15. Scene 15: pictures and packets.
    P = pm.PICTURE
    check([P.fraction(k) for k in P.keeps] == [Fraction(1, 4), Fraction(1, 16), Fraction(1, 64)], "scene 15: kept ¼, 1/16, 1/64")
    stars = [P.star_brightness(k) for k in P.keeps]
    planet = [P.planet_match(k) for k in P.keeps]
    check(all(a > b for a, b in zip(stars, stars[1:])), "scene 15: stars fade as fewer waves are kept")
    check(min(planet) > 0.6 and stars[-1] < 0.5 * stars[0], "scene 15: the planet survives longer than the stars")
    K = pm.PACKET
    widths = [K.width(n) for n in K.cases]
    check(all(a > b for a, b in zip(widths, widths[1:])), "scene 15: the packet narrows as waves are added")

    # 16. Scene 16: the layers add up to the sound.
    xs = s16.XS
    check(np.allclose(sum(C.part(k, xs) for k in range(len(C.harmonics))), C.wave(xs)), "scene 16: the layers add up to the sound")
    check(s16.DEPTH > 0, "scene 16: the layers sit behind the sound (negative depth)")
    check([Fraction(C.b(n)).limit_denominator(64) for n in C.harmonics] == list(C.sizes), "scene 16: the spectrum bars are the sizes")

    if failures:
        print("visual_contract_audit: FAILED")
        for message in failures:
            print("  -", message)
        return 1
    print(f"visual_contract_audit: {count[0]} contracts — OK")
    return 0


def negative() -> int:
    """Break props on purpose; every broken prop must be caught by its contract."""
    from manim_scenes import scene_04_clocks_on_clocks as s04
    from manim_scenes.fourier_props import Graph
    from utils import fourier_models as pm

    C = pm.CHORD
    ts = np.linspace(0, 2, 41)
    caught = []
    # A graph whose vertical unit is not the clock's: the projector tilts.
    tilted = Graph(s04.WAVE.origin, x_unit=s04.WAVE.xu, y_unit=s04.P.unit * 1.1)
    caught.append(not level_projector(s04.P, tilted, lambda t: float(C.wave(t)), lambda t: complex(pm.tip(C.clocks, t)), ts))
    # A graph on a different baseline.
    shifted = Graph(s04.WAVE.origin + np.array([0, 0.2, 0]), x_unit=s04.WAVE.xu, y_unit=s04.P.unit)
    caught.append(not level_projector(s04.P, shifted, lambda t: float(C.wave(t)), lambda t: complex(pm.tip(C.clocks, t)), ts))
    # A camera one off the clock's speed: not frozen.
    caught.append(not frozen_in_camera(C.clocks[1], C.harmonics[1] + 1, np.linspace(0, 1, 37)))
    # A mirror pair turning the same way: it moves sideways.
    caught.append(not only_vertical((pm.MIRROR[0], pm.Clock(1, 0.5, math.pi / 2)), ts))
    # A lock at the wrong speed does not land on ⅓.
    caught.append(abs(C.lock(4) - C.size_of(3)) > 0.1)
    ok = all(caught)
    print(f"visual_contract_audit --negative: {sum(caught)}/{len(caught)} broken props caught — {'OK' if ok else 'FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(negative() if "--negative" in sys.argv[1:] else main())
