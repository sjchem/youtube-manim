"""Check that the drawn props obey the electrochemistry they illustrate (Part 2).

Without rendering, this builds the lesson's props, steps their live updaters
and confirms:

* the copper concentration cell (``cell_stage`` with ``CONC_RUN``): the wire
  runs from the dilute (left, anode) strip to the concentrated (right, cathode)
  one; running forward moves the electrons that way and the reaction extent
  grows; at every completed event the drawn ions equal ``CONC_PIC`` (3 → 14 on
  the left, 25 → 14 on the right, 28 in all) and finish equal; scene 01's
  dilution removes exactly 22 drawn ions;
* the meter of scenes 01 / 15: 0.059 V for the dilute | concentrated pair,
  falling monotonically to zero as the concentrations even out;
* the Daniell cell (``RUN``): Zn²⁺ = start + events, Cu²⁺ = start − events,
  NO₃⁻ and K⁺ arrivals = 2 × events, so both solutions stay neutral;
* the analogy hill (scene 02): the drop is ΔU × unit and only goes downhill;
* the exchange plot (scene 03): the drawn traces follow the model, dissolution
  starts faster, and the net rate decays to ~0 while both rates stay positive;
* the double layer (scene 04): the screen x scale is linear in nanometres, the
  profile curves are the model's φ(x), falling from the metal to the bulk
  (zero), with most of the fall in the compact layer; the diffuse shading fades
  outward;
* the series scale (scene 06): x linear in volts, Mg < Zn < H < Cu < Ag left to
  right, H at 0;
* the potential ladders (scene 07): heights linear in volts, copper above zinc
  with a 1.10 V gap, silver above copper with 0.46 V;
* the Nernst line (scenes 11 / 12): E° at log Q = 0, a fall of 0.05916/n per
  decade, both worked examples on the line;
* the Gibbs curve (scene 13): the ball sits on G(ξ), its tangent has the
  model's slope, flat at the minimum, and the voltmeter (−slope) falls to zero
  there;
* the log ruler (scene 14): one tick per power of ten, the full bar ends at
  log K = 37.2;
* the ion drift (scene 16): drawn + ions are the model's positive walkers and
  drift with the field (+x), − ions against it;
* the schematic beakers: dots shown = the count asked for; ``dots_for`` grows
  with concentration.

    python -m utils.visual_contract_audit            # the contracts
    python -m utils.visual_contract_audit --negative # each deliberately broken prop must be caught
"""

from __future__ import annotations

import math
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


def pts(body) -> np.ndarray:
    p = body.points() if callable(body.points) else body.points
    return np.asarray(p, dtype=float).reshape(-1, 3)


def step(stage, seconds: float, dt: float = 1 / 30) -> None:
    for _ in range(int(round(seconds / dt))):
        stage.update(dt)


def settled(run, k: int) -> float:
    """A reaction extent just after event ``k`` has finished (all motion done)."""
    return min(1.0, (k + 1) / run.events + 1e-6) if k < run.events - 1 else 1.0


# --- reusable contract tests (also fed broken props by --negative) --------------------------------------------------------


def wire_left_to_right(ns) -> bool:
    a, b = ns.wire_path.at(np.array([0.0]))[0], ns.wire_path.at(np.array([1.0]))[0]
    return near(a[0], ns.l_x, 1e-6) and near(b[0], ns.r_x, 1e-6) and a[0] < b[0]


def conc_counts(ns, pic, run) -> bool:
    ok = True
    for k in range(-1, run.events):
        p = 0.0 if k < 0 else settled(run, k)
        ns.progress.value = p
        left, right = len(ns.left_ions()), len(ns.right_ions())
        ok &= left == pic.left(p) and right == pic.right(p) and left + right == pic.total
    return ok and pic.left(1.0) == pic.right(1.0)


def daniell_counts(ns, run, p: float) -> bool:
    ns.progress.value = p
    zn, cu = len(ns.left_ions()), len(ns.right_ions())
    no3, k = (len(pts(d)) for d in ns.arrivals)
    events = run.finished(p)
    left = 2 * (zn - run.zn_start) - no3
    right = -2 * (run.cu_start - cu) + k
    return (zn == run.zinc_ions(p) and cu == run.copper_ions(p) and no3 == run.n * events
            and k == run.n * events and left == 0 and right == 0)


def hill_ok(hill, du: float, unit: float) -> bool:
    top, bottom = hill.point(0)[1], hill.point(1)[1]
    xs = np.linspace(0, 1, 60)
    downhill = all(hill.level(b) <= hill.level(a) + 1e-12 for a, b in zip(xs[:-1], xs[1:]))
    arrow = hill.drop_arrow()
    return near(top - bottom, du * unit, 1e-9) and downhill and abs(
        (arrow.get_start()[1] - arrow.get_end()[1]) - du * unit) < 0.05


def ladder_ok(ladder, top: str, bottom: str, e_cell: float) -> bool:
    a, b = ladder.bars[top], ladder.bars[bottom]
    gap = ladder.gap(top, bottom)
    span = ladder.y_of(a.e) - ladder.y_of(b.e)
    linear = near(span, (a.e - b.e) / (ladder.hi - ladder.lo) * ladder.h, 1e-6)
    return linear and a.line.get_center()[1] > b.line.get_center()[1] and near(gap.diff, e_cell, 1e-9)


def profile_ok(prof, model, curve) -> bool:
    core = curve.core.get_anchors() if hasattr(curve.core, "get_anchors") else curve.core.points
    on = all(abs(prof.axes.p2c(p)[1] - model.phi(prof.axes.p2c(p)[0])) < 1e-6 for p in core)
    xs = np.linspace(0, 8, 200)
    falls = all(model.phi(b) <= model.phi(a) + 1e-12 for a, b in zip(xs[:-1], xs[1:]))
    compact_drop = model.phi(0) - model.phi(model.compact)
    return on and falls and compact_drop > model.phi(model.compact) - model.phi(8.0) and abs(model.phi(8.0)) < 0.01


def nernst_ok(plot, cell, shown: float) -> bool:
    e0 = plot.axes.p2c(plot.point(0))[1]
    per = plot.axes.p2c(plot.point(1))[1] - e0
    return near(e0, cell.e_cell, 1e-6) and near(per, -shown / cell.n, 1e-6)


def tangent_ok(plot, xi: float) -> bool:
    model = plot.model
    a, b = plot.tangent.get_start(), plot.tangent.get_end()
    ux = plot.axes.x_length / (plot.axes.x_range[1] - plot.axes.x_range[0])
    uy = plot.axes.y_length / (plot.axes.y_range[1] - plot.axes.y_range[0])
    want = model.slope(xi) * uy / ux                                  # screen slope
    have = (b[1] - a[1]) / (b[0] - a[0])
    centre = (a + b) / 2
    return abs(have - want) < 1e-3 * max(1.0, abs(want)) and np.linalg.norm(centre - plot.point(xi)) < 1e-6 and \
        np.linalg.norm(plot.ball.get_center() - plot.point(xi)) < 1e-6


def ruler_ok(ruler, value: float) -> bool:
    ruler.fill.value = 1.0
    ruler.refresh()
    end = ruler.bar.get_right()[0]
    return len(ruler.ticks) == ruler.top + 1 and abs(end - ruler.x(value)[0]) < 1e-6 and \
        abs(ruler.bar.get_left()[0] - ruler.x(0)[0]) < 1e-6


def drift_ok(panel, t: float) -> bool:
    m = panel.model
    s = m.signs()
    p = panel.screen(m.at(t))
    drawn = all(np.linalg.norm(d.get_center() - q) < 1e-6 for d, q in zip(panel.pos, p[s > 0]))
    shift = m.net_shift(m.duration)
    return drawn and shift[0] > 0 > shift[1]


def main() -> int:
    from manim_scenes import echem_props as P
    from utils import echem_models as pm

    failures, count, check = _helpers()
    C, PIC, CR, D, S = pm.CONC, pm.CONC_PIC, pm.CONC_RUN, pm.DANIELL, pm.NERNST_SHOWN

    # --- the copper concentration cell ---------------------------------------------------------------------------------------
    stage, ns = P.cell_stage(run=CR, left="Cu", right="Cu")
    check(wire_left_to_right(ns), "conc cell: the wire runs from the dilute strip (s = 0) to the concentrated (s = 1)")
    check(C.e() > 0, "conc cell: dilute on the left, so the left strip is the anode (E > 0 forward)")
    ns.current.value, ns.direction.value = 1.0, 1.0
    ns.rate, ns.running = 0.05, True
    f0, p0 = ns.flow(), ns.progress()
    step(stage, 0.5)
    check(ns.flow() > f0 and ns.progress() > p0, "conc cell forward: electrons go dilute → concentrated, the reaction runs")
    ns.running = False
    check(conc_counts(ns, PIC, CR), "conc cell: drawn ions follow CONC_PIC (3 → 14 | 25 → 14, 28 in all, equal at the end)")
    check(PIC.left(1.0) == PIC.right(1.0) == (PIC.full + PIC.dilute) // 2, "conc cell: the run ends 14 | 14")
    stage, ns = P.cell_stage(run=CR, left="Cu", right="Cu", left_extra=PIC.full - PIC.dilute)
    ns.extra.value = 1.0
    full = len(ns.left_ions())
    ns.extra.value = 0.0
    check(full == PIC.full and len(ns.left_ions()) == PIC.dilute,
          "scene 01: before dilution 25 ions left, after it 3 (22 removed)")
    ps = np.linspace(0, 1, 41)
    es = [C.e(*C.run_down(p)) for p in ps]
    check(round(es[0], 3) == C.e_shown and abs(es[-1]) < 1e-12, "meter: 0.059 V at the start, 0 V when equal")
    check(all(b < a for a, b in zip(es[:-1], es[1:])), "meter: the reading only falls as the cell runs down")
    check(near(C.e_shortcut, S / C.n * 2, 1e-12) and round(C.e_shortcut, 3) == C.e_shown,
          "meter: the shortcut (0.05916/2) × 2 agrees with the meter's 0.059 V")

    # --- the Daniell cell -----------------------------------------------------------------------------------------------------
    stage, ns = P.cell_stage()
    check(wire_left_to_right(ns), "Daniell: the wire runs zinc (s = 0) → copper (s = 1)")
    for k in range(pm.RUN.events):
        check(daniell_counts(ns, pm.RUN, settled(pm.RUN, k)), f"Daniell: counts and neutrality after event {k + 1}")

    # --- the analogy hill ---------------------------------------------------------------------------------------------------
    V = pm.VOLTAGE
    check(hill_ok(P.Hill(V.du, unit=0.85), V.du, 0.85), "hill: the drop is ΔU × unit and only goes down")

    # --- the exchange plot ----------------------------------------------------------------------------------------------------
    X = pm.EXCHANGE
    plot = P.ExchangePlot(lambda: X.duration)
    for mob in plot.out.get_family():
        mob.update(0)
    end_out, end_back = plot.axes.p2c(plot.out.points[-1]), plot.axes.p2c(plot.back.points[-1])
    check(abs(end_out[1] - X.leaving(X.duration)) < 1e-6 and abs(end_back[1] - X.returning(X.duration)) < 1e-6,
          "exchange: the traces end on the model's rates")
    check(X.leaving(0) > X.returning(0) > 0, "exchange: dissolution starts faster; both rates positive")
    check(abs(X.net(X.settled_by)) < 0.01 * X.equilibrium and X.returning(X.settled_by) > 0.9 * X.equilibrium,
          "exchange: the net rate decays to ~0 while both rates keep going")

    # --- the double layer ----------------------------------------------------------------------------------------------------
    view = P.DoubleLayerView(at=[0, 1.6, 0], height=3.0, per_nm=2.0)
    check(near(view.x_of(0), view.x_surface) and near(view.x_of(1) - view.x_of(0), 2.0),
          "double layer: x is linear, 2 screen units per nm, zero at the surface")
    prof = P.PotentialProfile(view, models=((pm.DOUBLE_LAYER, "#ffffff"), (pm.DOUBLE_LAYER_CU, "#ffffff")))
    check(profile_ok(prof, pm.DOUBLE_LAYER, prof.curves[0]), "profile (zinc): the curve is φ(x), falls to 0, mostly in the compact layer")
    check(profile_ok(prof, pm.DOUBLE_LAYER_CU, prof.curves[1]), "profile (copper): the curve is φ(x), falls to 0")
    ops = [s.get_fill_opacity() for s in view.diffuse_band]
    check(all(b <= a + 1e-12 for a, b in zip(ops[:-1], ops[1:])), "double layer: the diffuse shading fades into the bulk")

    # --- the series scale ------------------------------------------------------------------------------------------------------
    scale = P.SeriesScale()
    xs = [scale.x_of(pm.E_STD[k]) for k in pm.SERIES]
    check(xs == sorted(xs) and len(set(xs)) == len(xs), "series: Mg < Zn < H < Cu < Ag from left to right")
    check(near((scale.x_of(1.0) - scale.x_of(0.0)) * (scale.hi - scale.lo), scale.span, 1e-9),
          "series: x is linear in volts across the full span")
    check(abs(pm.E_STD["H"]) < 1e-12 and abs(scale.marks["H"].dot.get_center()[0] - scale.x_of(0)) < 1e-9,
          "series: hydrogen sits at 0 V")

    # --- the potential ladders ---------------------------------------------------------------------------------------------
    E = pm.E_STD
    lad = P.PotentialLadder([("Cu", "Cu", E["Cu"], "#ffffff"), ("Zn", "Zn", E["Zn"], "#ffffff")], lo=-1.0, hi=0.6, height=5.4)
    check(ladder_ok(lad, "Cu", "Zn", D.e_cell), "ladder: copper above zinc, gap = 1.10 V, heights linear")
    lad2 = P.PotentialLadder([("Ag", "Ag", E["Ag"], "#ffffff"), ("Cu", "Cu", E["Cu"], "#ffffff")], lo=-0.2, hi=1.05, height=5.2)
    check(ladder_ok(lad2, "Ag", "Cu", pm.CU_AG.e_cell), "ladder: silver above copper, gap = 0.46 V (not doubled)")

    # --- the Nernst line ---------------------------------------------------------------------------------------------------------
    nplot = P.NernstPlot(D, lo=-4, hi=4)
    check(nernst_ok(nplot, D, S), "Nernst line: E° at log Q = 0, falls 0.05916/2 V per decade")
    for ex in (pm.EXAMPLE, pm.EXAMPLE_SWAPPED):
        p = nplot.axes.p2c(nplot.point(ex.log_q))
        check(abs(p[1] - ex.e) < 1e-6, f"Nernst line: the worked example (Q = {ex.q:g}) sits on the line")
    tease = pm.PART1_TEASER
    check(abs(nplot.e(math.log10(tease.q)) - tease.e) < 1e-3 and round(nplot.e(math.log10(tease.q)), 2) == round(tease.e, 2),
          "Nernst line: Part 1's teaser (1.16 V) on the line, within the shortcut's 0.1 mV")

    # --- the Gibbs curve ------------------------------------------------------------------------------------------------------
    G = pm.GIBBS
    for xi in (0.05, G.xi_show, 0.5, G.xi_eq, 0.95):
        gp = P.GibbsPlot(lambda xi=xi: xi)
        check(tangent_ok(gp, xi), f"Gibbs: ball on the curve, tangent has the model slope at ξ = {xi:.3f}")
    gp = P.GibbsPlot(lambda: G.xi_eq)
    a, b = gp.tangent.get_start(), gp.tangent.get_end()
    check(abs(a[1] - b[1]) < 1e-6, "Gibbs: the tangent is flat at the minimum")
    vs = [G.voltage(x) for x in np.linspace(0.02, G.xi_eq, 40)]
    check(all(b < a for a, b in zip(vs[:-1], vs[1:])) and abs(vs[-1]) < 1e-9 and near(G.voltage(G.xi_show), 1.0),
          "Gibbs: the voltmeter bar (−slope) only falls, reaching zero at the minimum")

    # --- the log ruler -----------------------------------------------------------------------------------------------------------
    check(ruler_ok(P.LogRuler(D.log_k, top=D.k_exponent + 1), D.log_k),
          "log ruler: one tick per power of ten; the full bar ends at log K ≈ 37.2")

    # --- ion drift -----------------------------------------------------------------------------------------------------------------
    panel = P.DriftPanel(pm.ION_DRIFT, lambda: 6.0, scale=1.2)
    check(drift_ok(panel, 6.0), "drift: drawn + ions are the positive walkers; + drift with the field, − against")

    # --- schematic beakers ----------------------------------------------------------------------------------------------------------
    for n in (0, 4, 17, 28, 40):
        mb = P.MiniBeaker([0, 0, 0], "#ffffff", lambda n=n: n, max_count=40)
        lit = sum(1 for d in mb.dots if d.get_fill_opacity() > 0.5)
        check(lit == n, f"beaker: {n} dots shown when {n} are asked for")
    check(P.dots_for(0.001) < P.dots_for(0.01) < P.dots_for(0.1) < P.dots_for(1.0), "dots_for grows with concentration")

    for msg in failures:
        print("  FAIL:", msg)
    print(f"visual_contract_audit: {count[0]} contracts — {'all OK' if not failures else f'{len(failures)} FAILED'}")
    return 1 if failures else 0


def negative() -> int:
    """Feed deliberately broken props to the same tests: each must be caught."""
    import dataclasses

    from manim_scenes import echem_props as P
    from utils import echem_models as pm

    caught = []
    C, PIC, CR, D, S = pm.CONC, pm.CONC_PIC, pm.CONC_RUN, pm.DANIELL, pm.NERNST_SHOWN
    # A wire drawn from the concentrated strip to the dilute one.
    stage, ns = P.cell_stage(run=CR, left="Cu", right="Cu")
    ns.l_x, ns.r_x = ns.r_x, ns.l_x
    caught.append(not wire_left_to_right(ns))
    # One ion too many on the dilute side.
    stage, ns = P.cell_stage(run=CR, left="Cu", right="Cu")
    real = ns.left_ions
    ns.left_ions = lambda: np.vstack([real(), real()[:1]])
    caught.append(not conc_counts(ns, PIC, CR))
    # A Daniell run that loses a copper ion.
    stage, ns = P.cell_stage()
    real_r = ns.right_ions
    ns.right_ions = lambda: real_r()[1:]
    caught.append(not daniell_counts(ns, pm.RUN, 0.5))
    # A hill twice as deep as the energy.
    caught.append(not hill_ok(P.Hill(2 * pm.VOLTAGE.du, unit=0.85), pm.VOLTAGE.du, 0.85))
    # Zinc drawn above copper; a gap claimed as the doubled 1.26 V.
    E = pm.E_STD
    lad = P.PotentialLadder([("Cu", "Cu", E["Cu"], "#ffffff"), ("Zn", "Zn", E["Zn"], "#ffffff")], lo=-1.0, hi=0.6)
    caught.append(not ladder_ok(lad, "Zn", "Cu", -D.e_cell))
    lad2 = P.PotentialLadder([("Ag", "Ag", E["Ag"], "#ffffff"), ("Cu", "Cu", E["Cu"], "#ffffff")], lo=-0.2, hi=1.05)
    caught.append(not ladder_ok(lad2, "Ag", "Cu", pm.SILVER_TRAP_WRONG))
    # The copper profile passed off as zinc's.
    view = P.DoubleLayerView()
    prof = P.PotentialProfile(view, models=((pm.DOUBLE_LAYER_CU, "#ffffff"),))
    caught.append(not profile_ok(prof, pm.DOUBLE_LAYER, prof.curves[0]))
    # A Nernst line drawn with n = 1.
    one = dataclasses.replace(D, n=1)
    caught.append(not nernst_ok(P.NernstPlot(one), D, S))
    # A tangent mirrored (uphill where the curve goes down).
    gp = P.GibbsPlot(lambda: pm.GIBBS.xi_show)
    gp.clear_updaters()
    gp.tangent.flip(np.array([0.0, 1.0, 0.0]))
    caught.append(not tangent_ok(gp, pm.GIBBS.xi_show))
    # A ruler bar that stops at 10³⁶.
    caught.append(not ruler_ok(P.LogRuler(36.0, top=D.k_exponent + 1), D.log_k))
    # + ion colour painted on the negative walkers (so "+" would drift against the field).
    panel = P.DriftPanel(pm.ION_DRIFT, lambda: 6.0)
    panel.clear_updaters()
    s = pm.ION_DRIFT.signs()
    for d, q in zip(panel.pos, panel.screen(pm.ION_DRIFT.at(6.0))[s < 0]):
        d.move_to(q)
    caught.append(not drift_ok(panel, 6.0))
    ok = all(caught)
    print(f"visual_contract_audit --negative: {sum(caught)}/{len(caught)} broken props caught — {'OK' if ok else 'FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(negative() if "--negative" in sys.argv[1:] else main())
