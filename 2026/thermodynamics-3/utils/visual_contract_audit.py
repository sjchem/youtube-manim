"""Check that the drawn props obey the thermodynamics they illustrate.

Without rendering, this builds the lesson's props and confirms:

* the glass of scenes 01/16: whole at t = 0 (every shard corner on the
  glass's own flared cylinder), and no shard corner ever sinks below the
  floor (by more than 10⁻⁴, a sub-pixel interpolation tolerance);
* the gas box of scene 05: every molecule is in the left half while the
  partition is in, the late gas spreads to roughly half and half, and the
  reversed film retraces the forward film (exact reflection);
* the share bars of scenes 03/04: heights ∝ the binomial counts, tallest in
  the middle;
* the signed bars of scenes 08/09/11: a positive value draws up, a negative
  one down, with height |value| × scale; a total is green when ≥ 0 and red
  when < 0; the reservoirs' hot bar is down, the cold bar up, the total
  green, and reversing the flow turns it red;
* the reservoir packets travel hot → cold, and cold → hot when reversed;
* the crystal of scene 10: the jiggle shrinks as T falls but never reaches
  zero (zero-point motion), and at 0 K every atom stays within that
  amplitude of its site;
* the absolute-entropy plot: S(0) = 0, it never falls, and it jumps by
  ΔH/T at exactly the melting and boiling points;
* the race plot of scene 12: the ΔH and TΔS lines cross at the melting
  point; below it TΔS < ΔH (ΔG > 0), above it TΔS > ΔH (ΔG < 0);
* the four schematic lines of scene 13: each case's line is green exactly
  where the real reaction's ΔG is negative over a temperature range, and
  it starts on the sign of ΔH and slopes with −ΔS;
* the Gibbs valley of scene 14: the curve's lowest point is at ξ = K/(1+K),
  the tangent there is flat, and to its left the slope is negative;
* the flask of scene 14: the coral (B) dots are exactly the molecules the
  flip simulation says are B at that moment;
* the landscape of scene 15: the graphite valley is deeper than the diamond
  valley and the pass is above both; the ball rests on the surface;
* the freezer box of scene 08: frozen molecules sit on their lattice sites.

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import sys

import numpy as np


def _helpers():
    failures: list[str] = []
    count = [0]

    def check(ok: bool, message: str) -> None:
        count[0] += 1
        if not ok:
            failures.append(message)

    return failures, count, check


def near(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))


# --- reusable contract tests (also fed broken props by --negative) ---------------------------------------------------


def glass_whole(shards, model) -> bool:
    """Every corner of every shard lies on the intact glass (radius, height band) at t = 0."""
    for face in shards:
        c = np.asarray(face.corners(), dtype=float)
        r = np.hypot(c[:, 0], c[:, 2])
        if r.max() > model.radius * 1.12 + 1e-6:          # the glass flares 12 % toward the rim
            return False
        if c[:, 1].min() < model.start_y - 1e-6 or c[:, 1].max() > model.start_y + model.height + 1e-6:
            return False
    return True


def above_floor(corner_sets, floor: float, tol: float = 1e-4) -> bool:
    """``tol`` (world units, far below a pixel) absorbs the rotation interpolation between track samples."""
    return all(np.asarray(c)[:, 1].min() >= floor - tol for c in corner_sets)


def all_left(points) -> bool:
    return bool(np.asarray(points)[:, 0].max() <= 1e-9)


def bars_match_counts(bars, counting) -> bool:
    heights = np.array([b.height for b in bars])
    ways = np.array([counting.ways(k) for k in range(counting.n + 1)], dtype=float)
    ok = np.allclose(heights / heights.max(), ways / ways.max(), atol=2e-3)
    return bool(ok and int(heights.argmax()) in (counting.n // 2, (counting.n + 1) // 2))


def bar_obeys_sign(bar) -> bool:
    v = float(bar.value())
    c = bar.rect.get_center()[1]
    h = bar.rect.height
    if abs(v) < 1e-12:
        return True
    return (c > bar.base) == (v > 0) and near(h, abs(v) * bar.scale_k, 1e-6)


def valley_bottom(valley, xi_eq: float) -> bool:
    xs = np.linspace(0.005, 0.995, 991)
    ys = np.array([valley.point(x)[1] for x in xs])
    return abs(xs[int(ys.argmin())] - xi_eq) < 2e-3


def schematic_matches(case, f) -> bool:
    """Green (ΔG < 0) at low T exactly when the case is favourable when cold, and at high T when hot."""
    cold, hot = f(0.02) < 0, f(1.0) < 0
    model_cold = case.favourable(1.0)
    model_hot = case.favourable(5000.0)
    return cold == model_cold and hot == model_hot and np.sign(f(0.0)) == np.sign(case.dh)


def main() -> int:
    from manim import Line

    import config as cfg
    from manim_scenes import entropy_props as P
    from manim_scenes.scene_13_four_cases import schematic, signed_line
    from manim_scenes.common import plot_axes
    from utils import entropy_models as pm

    failures, count, check = _helpers()

    # --- glass ------------------------------------------------------------------------------------------------------------------
    S = pm.SHATTER
    stage, gl = P.glass_stage()
    gl.time.value = 0.0
    check(glass_whole(gl.shards, S), "glass: whole at t = 0")
    floor_ok = True
    for t in np.linspace(0, S.total, 61):
        if not above_floor(S.corners(t), S.floor):
            floor_ok = False
    check(floor_ok, "glass: shards never sink below the floor")

    # --- gas box -----------------------------------------------------------------------------------------------------------------
    E = pm.EXPANSION
    stage, gs = P.gas_box_stage()
    confined_ok = True
    for t in np.linspace(0, E.confined, 25):
        gs.time.value = float(t)
        confined_ok &= all_left(gs.gas.points())
    check(confined_ok, "gas: all molecules in the left half while the partition is in")
    gs.time.value = E.total
    left = int((np.asarray(gs.gas.points())[:, 0] < 0).sum())
    check(0.35 * E.n <= left <= 0.65 * E.n, f"gas: late split roughly half and half ({left}/{E.n})")
    check(E.reversal_error() < 1e-9, "gas: the reversed film retraces the forward one")

    # --- share bars ----------------------------------------------------------------------------------------------------------------
    for counting in (pm.FOUR, pm.TWENTY, pm.HUNDRED):
        bars = P.share_bars(counting).bars
        check(bars_match_counts(bars, counting), f"share bars: heights ∝ ways for N = {counting.n}")

    # --- signed bars and verdicts --------------------------------------------------------------------------------------------------
    for v in (-22.0, -1.5, 0.5, 22.8):
        bar = P.SignedBar(lambda v=v: v, 0.08, x=0.0, base=0.3)
        check(bar_obeys_sign(bar), f"signed bar: direction and height for {v}")
    check(P.verdict_color(0.5) == cfg.RESULT and P.verdict_color(-0.5) == cfg.WARNING, "verdict: green allowed, red forbidden")
    R = pm.RESERVOIRS
    hot, cold = P.SignedBar(lambda: R.ds_hot, 0.5, x=0, base=0), P.SignedBar(lambda: R.ds_cold, 0.5, x=1, base=0)
    check(hot.rect.get_center()[1] < 0 < cold.rect.get_center()[1], "reservoirs: hot bar down, cold bar up")
    check(P.verdict_color(R.total) == cfg.RESULT and P.verdict_color(R.reversed_total) == cfg.WARNING,
          "reservoirs: forward total green, reversed total red")
    F8 = pm.FUSION
    check(P.verdict_color(F8.freeze_total) == cfg.RESULT and F8.freeze_system < 0 < F8.freeze_surroundings,
          "freezer: system bar down, surroundings up, total green")

    # --- reservoir packets ---------------------------------------------------------------------------------------------------------
    stage, rv = P.reservoir_stage()
    ball = rv.packets[0]

    def packet_x(flow: float) -> float:
        rv.flow.value = flow
        return float(np.asarray(ball.pos() if callable(ball.pos) else ball.pos)[0])

    fwd = packet_x(0.30) - packet_x(0.25)
    rv.direction.value = -1.0
    back = packet_x(0.30) - packet_x(0.25)
    check(fwd > 0 > back, "reservoirs: packets move hot → cold, and back when reversed")

    # --- crystal ------------------------------------------------------------------------------------------------------------------
    C = pm.CRYSTAL
    amps = [C.amplitude(t) for t in (298.15, 150, 60, 10, 0)]
    check(all(a > b for a, b in zip(amps, amps[1:])) and amps[-1] > 0, "crystal: jiggle shrinks with T, never zero")
    stage, cx = P.crystal_stage()
    cx.temp.value = 0.0
    worst = 0.0
    for clock in np.linspace(0, 3, 13):
        stage.clock = float(clock)
        worst = max(worst, float(np.abs(cx.positions() - cx.sites).max()))
    check(worst <= C.amp_zero + 1e-9, "crystal: at 0 K every atom stays within the zero-point amplitude")

    # --- absolute entropy ------------------------------------------------------------------------------------------------------------
    A = pm.ABSOLUTE
    pts = A.staircase()
    check(near(pts[0, 1], 0.0) and np.all(np.diff(pts[:, 1]) >= -1e-9), "absolute entropy: starts at 0 and never falls")
    jumps = [(pts[k, 0], pts[k + 1, 1] - pts[k, 1]) for k in range(len(pts) - 1) if near(pts[k, 0], pts[k + 1, 0])]
    check(len(jumps) == 2 and near(jumps[0][0], A.t_melt) and near(jumps[0][1], A.jump_melt, 1e-6)
          and near(jumps[1][0], A.t_boil) and near(jumps[1][1], A.jump_boil, 1e-6),
          "absolute entropy: jumps of ΔH/T at melting and boiling only")

    # --- race plot (scene 12) ------------------------------------------------------------------------------------------------------
    F = pm.FUSION
    plot = P.LinePlot((255.0, 293.0), (5500.0, 6500.0))
    dh_y = lambda T: plot.axes.c2p(T, F.dh)[1]  # noqa: E731
    tds_y = lambda T: plot.axes.c2p(T, T * F.ds)[1]  # noqa: E731
    check(near(dh_y(F.t_melt), tds_y(F.t_melt), 1e-9), "race plot: ΔH and TΔS cross at the melting point")
    check(tds_y(F.cold) < dh_y(F.cold) and F.dg(F.cold) > 0, "race plot: at −10 °C TΔS is below ΔH (ΔG > 0)")
    check(tds_y(F.warm) > dh_y(F.warm) and F.dg(F.warm) < 0, "race plot: at +10 °C TΔS is above ΔH (ΔG < 0)")

    # --- four cases (scene 13) ------------------------------------------------------------------------------------------------------
    axes = plot_axes((0, 1, 0.25), (-1.2, 1.2, 0.4), x_length=3, y_length=2)
    for case in pm.CASES:
        f = schematic(case)
        check(schematic_matches(case, f), f"four cases: the '{case.name}' line matches the real reaction")
        segs = signed_line(axes, f)
        colours_ok = True
        for seg in segs:
            mid = seg.points[len(seg.points) // 2]
            y = axes.p2c(mid)[1]
            want = cfg.RESULT if y < 0 else cfg.WARNING
            colours_ok &= seg.get_stroke_color().to_hex().upper() == want.upper()
        check(colours_ok, f"four cases: '{case.name}' line green below zero, red above")

    # --- Gibbs valley (scene 14) ------------------------------------------------------------------------------------------------------
    Q = pm.EQUILIBRIUM
    valley = P.ValleyPlot()
    check(valley_bottom(valley, Q.xi_eq), "valley: lowest point at ξ = K / (1 + K)")
    flat = valley.tangent(Q.xi_eq)
    a, b = flat.get_start(), flat.get_end()
    check(abs(a[1] - b[1]) < 1e-6, "valley: tangent at the bottom is flat")
    left_t = valley.tangent(0.4)
    check(left_t.get_end()[1] < left_t.get_start()[1], "valley: downhill to the left of the bottom")

    # --- flask (scene 14) ---------------------------------------------------------------------------------------------------------------
    FL = pm.FLIPS
    stage, fl = P.flask_stage()
    flask_ok = True
    for t in (0.0, 2.0, 9.0, 25.0):
        fl.time.value = t
        flask_ok &= len(fl.b.points()) == FL.b_count(t) and len(fl.a.points()) == FL.n - FL.b_count(t)
    check(flask_ok and fl.b.color == cfg.MOL_B and fl.a.color == cfg.MOL_A, "flask: coral dots are exactly the B molecules")

    # --- landscape (scene 15) ------------------------------------------------------------------------------------------------------------
    L = pm.LANDSCAPE
    check(L.right[1] < L.left[1] < L.pass_height, "landscape: graphite deeper, pass above both")
    stage, ln = P.landscape_stage()
    stage.clock = 0.0
    p = np.asarray(ln.ball.pos())
    check(near(p[1], L.height(p[0]) + 0.24, 1e-9), "landscape: the ball rests on the surface")

    # --- freezer box (scene 08) ----------------------------------------------------------------------------------------------------------
    box = P.FreezeBox()
    box.frozen.value = 1.0
    box._live = True
    box.step(0.05)
    check(float(np.abs(box.positions - box.sites).max()) <= 0.03 + 1e-9, "freezer: frozen molecules sit on lattice sites")

    print(f"visual_contract_audit: {count[0]} contracts — " + ("all OK" if not failures else f"{len(failures)} FAILED"))
    for message in failures:
        print("  FAIL:", message)
    return 1 if failures else 0


def negative() -> int:
    """Feed deliberately broken props to the same tests: each must be caught."""
    from manim_scenes import entropy_props as P
    from manim_scenes.scene_13_four_cases import schematic
    from utils import entropy_models as pm

    caught = []
    S = pm.SHATTER
    # A glass that starts broken.
    stage, gl = P.glass_stage()
    gl.time.value = S.total
    caught.append(not glass_whole(gl.shards, S))
    # A shard pushed under the floor.
    sets = [np.array(c, dtype=float) for c in S.corners(S.total)]
    sets[0][:, 1] -= 0.5
    caught.append(not above_floor(sets, S.floor))
    # Gas that has already spread, claimed to be confined.
    caught.append(not all_left(pm.EXPANSION.at(pm.EXPANSION.total)))
    # A share bar made too tall.
    bars = P.share_bars(pm.TWENTY).bars
    bars[3].stretch(1.6, 1)
    caught.append(not bars_match_counts(bars, pm.TWENTY))
    # A negative bar drawn upward.
    bar = P.SignedBar(lambda: 2.0, 0.5, x=0, base=0)
    bar.value = lambda: -2.0
    caught.append(not bar_obeys_sign(bar))
    # A valley whose bottom is in the wrong place.
    valley = P.ValleyPlot(model=pm.Equilibrium(k=3.0))
    caught.append(not valley_bottom(valley, pm.EQUILIBRIUM.xi_eq))
    # The 'hot' schematic drawn for the freezing case.
    caught.append(not schematic_matches(pm.FREEZING, schematic(pm.MELTING)))
    ok = all(caught)
    print(f"visual_contract_audit --negative: {sum(caught)}/{len(caught)} broken props caught — {'OK' if ok else 'FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(negative() if "--negative" in sys.argv[1:] else main())
