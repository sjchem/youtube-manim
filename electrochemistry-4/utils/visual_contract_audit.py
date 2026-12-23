"""Check that the drawn props obey the electrolysis they illustrate (Part 4).

Without rendering, this builds the lesson's props from ``manim_scenes.electro_props``
(and the two scene-local props), steps their live updaters and confirms:

* the cutaway cell (scenes 03–05, 14–16): the anode is on the left, wired to the
  supply's + terminal, the cathode on the right, wired to −; every electron sits
  on a drawn wire — never in the liquid — even after the cell is scaled and
  moved; with current on, electrons run out of the anode toward + and from −
  into the cathode; cations (green) drift toward the cathode, anions (purple)
  toward the anode; the coat grows on the cathode's face and ``erode`` thins the
  anode;
* the surface close-up (scenes 01, 09): after k events exactly k atoms and z·k
  electrons; each new atom lands on its site; electrons rise out of the metal
  into the ion;
* the voltameter (scenes 01, 06): the hydrogen column (cathode, − side) is
  always twice the oxygen column (anode, + side); gas collects at the top of
  the inverted tubes; the molecule rows drawn in scene 06 keep the 2 : 1 ratio;
* the energy pictures (scenes 06, 07): the GibbsSlope drops |ΔG| × unit; the
  BarrierPlot's ends stay pinned while a catalyst lowers the hump; the voltage
  stack's segments are contiguous, widths ∝ volts, the marker at their sum;
* the potential ladders (scene 05): bars ordered by E°; the lifted oxygen bar
  ends above chlorine;
* the series cells (scene 10): one electron path — − terminal → right cathode,
  each anode → the cathode of the cell to its left, left anode → + — with the
  same number of electrons on every segment, all moving along it;
* nucleation and growth (scene 13): ``cover`` fills exactly round(cover·N) model
  sites, on the floor; isolated nuclei early, one film at the end; both growth
  panels draw the same number of atoms, the branching one far taller, nothing
  below the base; the turned dendrite grows away from the lithium;
* the instruments (scenes 01, 08, 09, 11, 12, 15): the clock hand turns
  clockwise to minutes/60 of a turn; the ammeter needle sweeps left → right with
  current; the balance reads its value; the plating bath's key crossfades
  grey → copper with ``coat`` and its electrons run from the copper bar to the
  key; the melting salt sits on its lattice at melt 0 and leaves it at melt 1;
  the smelter's anodes shorten as they wear;
* the mass–time lines (scene 12): through the origin; 4 A twice as steep as
  2 A; 2 A × 20 min, 4 A × 10 min and 1 A × 40 min reach the same mass.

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


def near(a: float, b: float, tol: float = 1e-6) -> bool:
    return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))


def pts(body) -> np.ndarray:
    p = body.points() if callable(body.points) else body.points
    return np.asarray(p, dtype=float).reshape(-1, 3)


def seg_dist(p: np.ndarray, a: np.ndarray, b: np.ndarray) -> float:
    ab = b - a
    t = 0.0 if not ab.any() else float(np.clip(np.dot(p - a, ab) / np.dot(ab, ab), 0, 1))
    return float(np.linalg.norm(p - (a + t * ab)))


def poly_dist(p: np.ndarray, poly: np.ndarray) -> float:
    return min(seg_dist(p, poly[i], poly[i + 1]) for i in range(len(poly) - 1))


def wire_polys(cell) -> list[np.ndarray]:
    return [np.asarray(w.get_anchors(), dtype=float) for w in cell.static[3]]


def sign_of(badge) -> int:
    """+1 if an ion badge is drawn cation-green, −1 if anion-purple (by the hue of its body)."""
    import colorsys

    from manim import color_to_rgb
    from manim_scenes.electro_props import cfg

    def hue(c) -> float:
        return colorsys.rgb_to_hsv(*color_to_rgb(c))[0]

    body = [m for m in badge.family_members_with_points() if m.get_fill_opacity() > 1e-3]
    rgb = max((color_to_rgb(m.get_fill_color()) for m in body), key=lambda v: colorsys.rgb_to_hsv(*v)[1])
    h = colorsys.rgb_to_hsv(*rgb)[0]

    def gap(a, b):
        return min(abs(a - b), 1 - abs(a - b))

    return 1 if gap(h, hue(cfg.CATION)) < gap(h, hue(cfg.ANION)) else -1


# --- reusable contract tests (also fed broken props by --negative) --------------------------------------------------------


def cell_wiring_ok(cell) -> bool:
    """Anode left on +, cathode right on −; the supply's + mark left of its − mark."""
    plus, minus = cell.supply.terminals[0].get_center()[0], cell.supply.terminals[1].get_center()[0]
    a, c = cell.anode_bar.get_center()[0], cell.cathode_bar.get_center()[0]
    ka, kc = cell.p(*cell.path_a.pts[0][:2]), cell.p(*cell.path_c.pts[-1][:2])
    return bool(plus < minus and a < c and near(ka[0], cell.anode_top()[0]) and near(kc[0], cell.cathode_top()[0])
                and cell.path_a.pts[-1][0] < 0 < cell.path_c.pts[0][0])


def electrons_on_wires(cell, steps: int = 6) -> bool:
    """Every electron on a drawn wire (never inside the tank's liquid), frame after frame."""
    cell.flow.set_value(1.0)
    tank = cell.static[0]
    for _ in range(steps):
        cell.refresh(0.13)
        polys = wire_polys(cell)
        tol = 0.02 * cell.k() + 1e-3
        for e in cell.electrons:
            p = e.get_center()
            if min(poly_dist(p, poly) for poly in polys) > tol:
                return False
            in_liquid = (tank.get_left()[0] + 0.1 < p[0] < tank.get_right()[0] - 0.1 and
                         tank.get_bottom()[1] < p[1] < cell.p(0, cell.level)[1] - 0.05)
            if in_liquid:
                return False
    return True


def electron_direction_ok(cell) -> bool:
    """Out of the anode toward +, from − into the cathode: the path parameter grows with time."""
    cell.flow.set_value(1.0)
    n = cell.n_e
    c0 = cell.static[0].get_center()
    k = cell.k()

    def param(path, p):
        q = (p - c0) / k
        s = np.linspace(0, 1, 801)
        return float(s[np.argmin(np.linalg.norm(path.at(s)[:, :2] - q[:2], axis=1))])

    cell.refresh(0.0)
    before = [param(cell.path_a, cell.electrons[i].get_center()) for i in range(n)] + \
             [param(cell.path_c, cell.electrons[n + i].get_center()) for i in range(n)]
    cell.refresh(0.08)
    after = [param(cell.path_a, cell.electrons[i].get_center()) for i in range(n)] + \
            [param(cell.path_c, cell.electrons[n + i].get_center()) for i in range(n)]
    moves = [b - a for a, b in zip(before, after) if abs(b - a) < 0.5]
    return bool(moves) and float(np.median(moves)) > 0


def ion_drift_ok(cell, colours: bool = True) -> bool:
    """With drift on, cations move toward the cathode (+x) and anions toward the anode (−x)."""
    cell.drift.set_value(1.0)
    cell.refresh(0.0)
    x0 = np.array([ion.get_center()[0] for ion in cell.ions])
    cell.refresh(0.05)
    dx = np.array([ion.get_center()[0] for ion in cell.ions]) - x0
    signs = np.array([s for _, s, _, _ in cell.ion_specs])
    if colours:
        drawn = np.array([sign_of(ion) for ion in cell.ions])
        if not np.array_equal(drawn, signs):
            return False
    ok_wrap = np.abs(dx) < 1.0
    pos, neg = (signs > 0) & ok_wrap, (signs < 0) & ok_wrap
    return bool(pos.any() and neg.any() and dx[pos].mean() > 0 and dx[neg].mean() < 0)


def coat_ok(cell) -> bool:
    """The coat grows on the cathode's face; erosion thins the anode."""
    cell.coat.set_value(0.0)
    cell.refresh(0)
    f0 = cell.cathode_face()[0]
    cell.coat.set_value(0.2)
    cell.erode.set_value(0.5)
    cell.refresh(0)
    touching = near(cell.coat_bar.get_right()[0], cell.cathode_bar.get_left()[0], 1e-3)
    return bool(touching and cell.cathode_face()[0] < f0 and cell.anode_bar.width < cell.ew * cell.k() * 0.6)


def deposit_ok(view, z: int) -> bool:
    for k in range(view.events + 1):
        if view.atoms_done(float(k)) != k or view.electrons_used(float(k)) != z * k:
            return False
    u = [0.0]
    view.u = lambda: u[0]
    for k in range(view.events):
        u[0] = k + 1.0
        view.refresh()
        if np.linalg.norm(view.new_atoms[k].get_center() - view.sites[k]) > 1e-6:
            return False
        u[0] = k + 0.5
        view.refresh()
        e = view.electrons[k * view.z].get_center()
        if not (e[1] < view.sites[k][1] + 2.2 * view.r):
            return False
    return True


def voltameter_ok(vm, times=(0.3, 0.8, 1.4, 1.9)) -> bool:
    plus, minus = vm.supply.terminals[0].get_center()[0], vm.supply.terminals[1].get_center()[0]
    if not (plus < minus and vm.xs[0] < vm.xs[1]):
        return False
    clock = vm.t
    for tt in times:
        vm.t = lambda tt=tt: tt
        vm.refresh(0.0)
        o2, h2 = vm.gas[0], vm.gas[1]
        if not near(h2.height, 2 * o2.height, 1e-3):
            return False
        top = vm.get_center_of_tubes()[1] + vm.top - 0.12
        if not (near(h2.get_top()[1], top, 1e-3) and near(o2.get_top()[1], top, 1e-3)):
            return False
    vm.t = lambda: 1.0 / vm_gas_full()
    rows = (vm.molecule_rows(0), vm.molecule_rows(1))
    vm.t = clock
    return rows[1] == 2 * rows[0] and rows[0] > 0


def vm_gas_full() -> float:
    from utils import electrolysis_models as em

    return em.WATER.gas(1.0)[0]


def barrier_ok(plot) -> bool:
    b = [1.2]
    plot.barrier = lambda: b[0]
    ends = [plot.point(0.0), plot.point(1.0)]
    hump = plot.level(0.5)
    b[0] = 0.3
    plot.refresh()
    same = all(np.allclose(p, q, atol=1e-6) for p, q in zip(ends, [plot.point(0.0), plot.point(1.0)]))
    return bool(same and plot.level(0.5) < hump and near(plot.level(1.0) - plot.level(0.0), plot.rise, 1e-3))


def stack_ok(stack, parts, total) -> bool:
    start, ok = 0.0, True
    prev = None
    for value in parts:
        seg = stack.segment(start, value, "#FFFFFF")
        ok &= near(seg.rect.width, value * stack.unit, 1e-6)
        if prev is not None:
            ok &= near(prev.rect.get_right()[0], seg.rect.get_left()[0], 1e-6)
        prev, start = seg, start + value
    ok &= near(prev.rect.get_right()[0], stack.x(total)[0], 1e-6)
    return bool(ok)


def ladder_ok(ladder) -> bool:
    rows = sorted(ladder.bars.values(), key=lambda r: r.e)
    ys = [r.line.get_center()[1] for r in rows]
    return all(a < b for a, b in zip(ys, ys[1:]))


def series_ok(cells, xs) -> bool:
    """− → right cathode; anode k+1 → cathode k; left anode → +; equal electrons per segment, moving along."""
    p = [path.pts for path in cells.paths]
    x_a = [x - 1.1 for x in xs]
    x_c = [x + 1.1 for x in xs]
    ok = p[0][0][0] > 0 and near(p[0][-1][0], x_c[2])
    for k in (1, 0):
        seg = p[2 - k]
        ok &= near(seg[0][0], x_a[k + 1]) and near(seg[-1][0], x_c[k])
    ok &= near(p[3][0][0], x_a[0]) and p[3][-1][0] < 0
    per = len(cells.electrons) // len(cells.paths)
    ok &= per * len(cells.paths) == len(cells.electrons)
    cells.flow.set_value(1.0)
    cells.refresh(0.0)
    e0 = cells.electrons[0].get_center().copy()
    cells.refresh(0.05)
    e1 = cells.electrons[0].get_center()
    path0 = cells.paths[0]
    s = np.linspace(0, 1, 801)

    def param(q):
        return float(s[np.argmin(np.linalg.norm(path0.at(s)[:, :2] - q[:2], axis=1))])

    ok &= param(e1) > param(e0)
    return bool(ok)


def nucleation_ok(ns, model) -> bool:
    total = model.nx * model.ny
    for c in (0.0, 0.05, 0.3, 0.7, 1.0):
        ns.cover.value = c
        f = ns.filled()
        if len(f) != int(round(c * total)):
            return False
        if len(f) and not np.allclose(f, ns.grid[:len(f)]):
            return False
    g = np.asarray(ns.grid)
    half_x, half_z = model.nx * 0.34 / 2, model.ny * 0.34 / 2
    on_floor = np.all(np.abs(g[:, 0]) <= half_x) and np.all(np.abs(g[:, 2]) <= half_z) and np.allclose(g[:, 1], 0)
    return bool(on_floor and model.islands(0.1) >= 6 and model.islands(1.0) == 1)


def growth_ok(left, right) -> bool:
    for p in (left, right):
        p.shown = lambda: 1.0
        p.refresh()
    same = left.count() == right.count() == len(left.cells) == len(right.cells)
    above = all(sq.get_bottom()[1] >= p.base.get_top()[1] - 1e-6 for p in (left, right) for sq in p.squares)
    tall = max(r for _, r in right.cells) > 3 * max(r for _, r in left.cells)
    return bool(same and above and tall)


def clock_ok(clock) -> bool:
    m = [15.0]
    clock.minutes = lambda: m[0]
    clock.refresh()
    c = clock[0].get_center()
    d = clock.hand.get_end() - c
    quarter = d[0] > 0 and abs(d[1]) < 1e-6 * max(1, abs(d[0])) + 1e-6
    m[0] = 45.0
    clock.refresh()
    d2 = clock.hand.get_end() - c
    return bool(quarter and d2[0] < 0)


def ammeter_ok(meter) -> bool:
    a = [0.0]
    meter.amps = lambda: a[0]
    meter.refresh()
    pivot = meter[0].get_center() + meter.pivot_offset
    low = (meter.needle.get_end() - pivot)[0]
    a[0] = meter.top
    meter.refresh()
    high = (meter.needle.get_end() - pivot)[0]
    return bool(low < 0 < high)


def bath_ok(stage, ns, coat) -> bool:
    coat.value = 0.0
    stage.presence = 1.0
    stage.update(0.0)
    grey0 = [g.presence for g in ns.key]
    cu0 = [c.presence for c in ns.coat_key]
    coat.value = 1.0
    stage.update(0.0)
    grey1 = [g.presence for g in ns.key]
    cu1 = [c.presence for c in ns.coat_key]
    swap = all(near(g, 1) for g in grey0) and all(near(c, 0) for c in cu0) and \
        all(near(g, 0) for g in grey1) and all(near(c, 1) for c in cu1)
    ns.flow.value = 1.0
    stage.update(0.0)
    e0 = pts(ns.electrons)
    stage.update(0.06)
    e1 = pts(ns.electrons)
    positive, negative = ns.terminals
    anode, cathode = ns.paths
    leads = (np.allclose(anode.pts[-1], positive) and np.allclose(cathode.pts[0], negative)
             and anode.pts[0, 0] == ns.anode_point[0] and cathode.pts[-1, 0] == ns.key_point[0])
    split = len(e0) // 2
    a0, c0 = e0[:split], e0[split:]
    a1, c1 = e1[:split], e1[split:]
    # Both leads move along their own vertical segments, with opposite directions.
    up = np.isclose(a0[:, 0], ns.anode_point[0]) & np.isclose(a1[:, 0], ns.anode_point[0])
    down = np.isclose(c0[:, 0], ns.key_point[0]) & np.isclose(c1[:, 0], ns.key_point[0])
    moving = (up.any() and down.any() and np.all(a1[up, 1] > a0[up, 1])
              and np.all(c1[down, 1] < c0[down, 1]))
    separate = np.all(e1[:split, 0] >= positive[0] - 1e-7) and np.all(e1[split:, 0] <= negative[0] + 1e-7)
    return bool(swap and leads and moving and separate)


def melt_ok(ns) -> bool:
    ns.melt.value = 0.0
    solid = max(np.linalg.norm(ns.pos(i) - ns.sites[i]) for i in range(len(ns.sites)))
    ns.melt.value = 1.0
    liquid = np.mean([np.linalg.norm(ns.pos(i) - ns.sites[i]) for i in range(len(ns.sites))])
    return bool(solid < 0.05 and liquid > 0.2)


def smelter_ok(pot) -> bool:
    w = [0.0]
    pot.wear = lambda: w[0]
    pot.refresh(0.0)
    h0 = pot.anodes[0].height
    w[0] = 1.0
    pot.refresh(0.0)
    return bool(pot.anodes[0].height < h0 and pot.metal.get_bottom()[1] < pot.anodes[0].get_bottom()[1])


def lines_ok(lines, fast, plating, slow) -> bool:
    two, four = lines[plating.current], lines[fast.current]
    ok = all(near(d.mass_at(0.0), 0.0) for d in lines.values())
    ok &= near(four.rate_g_per_min, 2 * two.rate_g_per_min)
    ok &= near(fast.mass, plating.mass) and near(slow.mass, plating.mass)
    ok &= near(lines[fast.current].mass_at(fast.minutes), lines[plating.current].mass_at(plating.minutes))
    return bool(ok)


def main() -> int:
    from manim_scenes import electro_props as P
    from manim_scenes.scene_10_second_law import XS, SeriesCells
    from utils import electrolysis_models as em

    failures, count, check = _helpers()
    cfg = P.cfg

    # --- the cutaway cell ------------------------------------------------------------------------------------------------------
    cell = P.ElectroCell()
    check(cell_wiring_ok(cell), "cell: anode left on +, cathode right on −")
    check(electrons_on_wires(cell), "cell: electrons only on the wires, never in the liquid")
    check(electron_direction_ok(cell), "cell: electrons leave the anode toward +, enter the cathode from −")
    check(ion_drift_ok(cell), "cell: green cations drift to the cathode, purple anions to the anode")
    check(coat_ok(cell), "cell: the coat grows on the cathode face; erosion thins the anode")
    moved = P.ElectroCell(w=6.4, h=3.0)
    moved.scale(0.62).move_to([3.0, -1.2, 0])
    check(electrons_on_wires(moved), "cell: scaled and moved, the electrons still ride the wires")
    check(electron_direction_ok(moved), "cell: scaled and moved, the electron direction holds")
    brine = P.ElectroCell(liquid=cfg.WATER_O, ions=((cfg.CATION, 1, 9), (cfg.ANION, -1, 9)), w=8.4, h=3.2)
    check(ion_drift_ok(brine), "brine cell (05): Na⁺ to the cathode, Cl⁻ to the anode")

    # --- the surface close-up ---------------------------------------------------------------------------------------------------
    view = P.DepositView(lambda: 0.0, events=4, z=em.FIRST.z)
    check(deposit_ok(view, em.FIRST.z), "deposit: k events → k atoms and 2k electrons; atoms land on their sites")
    check([em.FIRST.atoms(e) for e in em.FIRST.steps] == [view.atoms_done(e / em.FIRST.z) for e in em.FIRST.steps],
          "deposit: the first-law points (2, 1) … (8, 4) are the view's tallies")

    # --- the voltameter ----------------------------------------------------------------------------------------------------------
    vm = P.Voltameter(lambda: 0.0, at=[-3.2, 0.45, 0], tube_h=3.6)
    check(voltameter_ok(vm), "voltameter: H₂ (− side) twice O₂ (+ side), gas at the tube tops, molecule rows 2 : 1")

    # --- energy pictures ----------------------------------------------------------------------------------------------------------
    W = em.WATER
    slope = P.GibbsSlope(-W.dg, unit=0.0058)
    check(near(slope.drop, W.dg * 0.0058), "GibbsSlope (06): the drop is |ΔG| × unit")
    check(barrier_ok(P.BarrierPlot(lambda: 1.2, span=8.6, rise=1.0)), "barrier (07): a catalyst lowers the hump, ends pinned")
    st = P.VoltageStack(unit=5.6, hi=2.0)
    check(stack_ok(st, [round(W.e_rev, 2), W.overpotential, W.ohmic], W.operating),
          "voltage stack (07): contiguous, widths ∝ volts, total at 1.83 V")
    E = em.E_STD
    cath = P.PotentialLadder([("Na", r"Na", E["Na"], cfg.CATION), ("water", r"W", E["water_red"], cfg.WATER_O)],
                             lo=-3.0, hi=0.4)
    anod = P.PotentialLadder([("O2", r"O", E["O2"], cfg.OXYGEN), ("Cl2", r"C", E["Cl2"], cfg.CHLORINE)], lo=1.15, hi=1.9)
    check(ladder_ok(cath) and ladder_ok(anod), "ladders (05): bars ordered by E°")
    check(anod.y_of(em.COMPETITION.oxygen_effective) > anod.bars["Cl2"].line.get_center()[1],
          "ladders (05): the lifted oxygen bar ends above chlorine")

    # --- series cells --------------------------------------------------------------------------------------------------------------
    check(series_ok(SeriesCells(em.SECOND.metals), XS), "series cells (10): one path through all three, equal electrons")
    for metal in em.SECOND.metals:
        check(len(P.atom_pile(metal, em.SECOND.atoms(metal))) == em.SECOND.atoms(metal), f"atom pile (10): {metal}")

    # --- nucleation and growth ------------------------------------------------------------------------------------------------------
    _, ns = P.nucleation_stage()
    check(nucleation_ok(ns, em.NUCLEATION), "nucleation (13): model sites in order, on the floor; nuclei → one film")
    G = em.GROWTH
    left = P.GrowthPanel(G.compact, lambda: 1.0, at=[-3.4, -2.75, 0], width=4.4, rows=80)
    right = P.GrowthPanel(G.branching, lambda: 1.0, at=[3.4, -2.75, 0], width=4.4, rows=80)
    check(growth_ok(left, right), "growth (13): equal atoms, branching far taller, nothing below the base")
    dend = P.GrowthPanel(G.branching, lambda: 1.0, width=3.4, rows=80)
    dend.rotate(-math.pi / 2, about_point=dend.base.get_center())
    check(min(sq.get_left()[0] for sq in dend.squares) >= dend.base.get_right()[0] - 1e-6,
          "dendrite (13): turned sideways, it grows away from the lithium")

    # --- instruments -------------------------------------------------------------------------------------------------------------------
    check(clock_ok(P.ClockFace(lambda: 0.0)), "clock: the hand turns clockwise, minutes/60 of a turn")
    check(ammeter_ok(P.Ammeter(lambda: 0.0)), "ammeter: the needle sweeps left → right with current")
    val = [0.0]
    bal = P.balance(lambda: val[0])
    val[0] = em.PLATING.mass
    for f in bal.get_updaters():
        f(bal)
    check(near(bal.number.get_value(), em.PLATING.mass, 1e-9), "balance: the readout is its value")
    coat = P.Knob(0.0)
    stage, bns = P.plating_bath(coat=coat)
    check(bath_ok(stage, bns, coat), "plating bath: key crossfades grey → copper; electrons follow the separate source leads")
    _, mns = P.melt_stage()
    check(melt_ok(mns), "melting salt (04): on its lattice at melt 0, wandering at melt 1")
    check(smelter_ok(P.SmelterCell()), "smelter (01, 15): anodes shorten as they burn; metal pools below")

    # --- mass-time lines ---------------------------------------------------------------------------------------------------------------
    lines = {a: em.Deposit(current=a) for a in em.RATE_CURRENTS}
    check(lines_ok(lines, em.CHALLENGE, em.PLATING, em.SLOW), "lines (12): through 0; 4 A twice as steep; same mass")

    for msg in failures:
        print("  FAIL:", msg)
    print(f"visual_contract_audit: {count[0]} contracts — {'all OK' if not failures else f'{len(failures)} FAILED'}")
    return 1 if failures else 0


def negative() -> int:
    """Feed deliberately broken props to the same tests: each must be caught."""
    from manim_scenes import electro_props as P
    from manim_scenes.scene_10_second_law import XS, SeriesCells
    from utils import electrolysis_models as em

    cfg = P.cfg
    caught = []
    # Supply drawn with − on the left.
    cell = P.ElectroCell()
    cell.supply.terminals[0].shift(RIGHT_(3.0))
    caught.append(not cell_wiring_ok(cell))
    # An electron path that dives through the liquid.
    cell = P.ElectroCell()
    cell.path_a = P.PolyPath([[cell.x_a, cell.e_top, 0], [cell.x_a + 1.0, 0.0, 0], [-1.0, cell.y_w, 0]])
    caught.append(not electrons_on_wires(cell))
    # Electrons running backwards (into the anode).
    cell = P.ElectroCell()
    real = cell.refresh

    def backwards(dt, cell=cell, real=real):
        cell.e_phase -= 2 * 0.22 * cell.flow.get_value() * dt
        real(dt)

    cell.refresh = backwards
    caught.append(not electron_direction_ok(cell))
    # Ion signs swapped: green ions walking to the anode.
    cell = P.ElectroCell()
    cell.ion_specs = [(h, -s, ph, fr) for h, s, ph, fr in cell.ion_specs]
    caught.append(not ion_drift_ok(cell))
    # Coat drawn on the anode side.
    cell = P.ElectroCell()
    real = cell.refresh

    def wrong_side(dt, cell=cell, real=real):
        real(dt)
        cell.coat_bar.move_to(cell.p(cell.x_a + cell.ew / 2 + 0.1, 0))

    cell.refresh = wrong_side
    caught.append(not coat_ok(cell))
    # One electron per copper atom.
    caught.append(not deposit_ok(P.DepositView(lambda: 0.0, events=4, z=1), em.FIRST.z))
    # Gas tubes swapped (oxygen twice hydrogen).
    vm = P.Voltameter(lambda: 0.0)
    vm.volumes = lambda vm=vm: tuple(reversed(em.WATER.gas(vm.t())))
    caught.append(not voltameter_ok(vm))
    # A catalyst that also moves the products' level.
    plot = P.BarrierPlot(lambda: 1.2)
    real_level = plot.level
    plot.level = lambda x, b=None, real=real_level, plot=plot: real(x, b) + 0.5 * (plot.barrier() if b is None else b) * x
    caught.append(not barrier_ok(plot))
    # A stack with a gap between segments.
    st = P.VoltageStack()
    real_seg = st.segment
    st.segment = lambda start, value, color, label=None, text_color=None, real=real_seg: real(start + 0.05, value, color)
    caught.append(not stack_ok(st, [1.23, 0.35, 0.25], 1.83))
    # A ladder drawn upside down.
    lad = P.PotentialLadder([("a", "a", -2.71, cfg.CATION), ("b", "b", -0.83, cfg.WATER_O)], lo=-3.0, hi=0.4)
    lad.bars["a"].line.shift(UP_(4.0))
    caught.append(not ladder_ok(lad))
    # Series cells whose middle link joins cathode to cathode.
    cells = SeriesCells(em.SECOND.metals)
    cells.paths[1] = P.PolyPath([[XS[2] + 1.1, 0.9, 0], [XS[2] + 1.1, 1.45, 0], [XS[1] + 1.1, 1.45, 0], [XS[1] + 1.1, 0.9, 0]])
    caught.append(not series_ok(cells, XS))
    # Nucleation that skips sites.
    _, ns = P.nucleation_stage()
    real_filled = ns.filled
    ns.filled = lambda real=real_filled: real()[::2]
    caught.append(not nucleation_ok(ns, em.NUCLEATION))
    # Growth panels with different atom counts.
    G = em.GROWTH
    caught.append(not growth_ok(P.GrowthPanel(G.compact, lambda: 1.0), P.GrowthPanel(G.branching[:200], lambda: 1.0)))
    # A clock running anticlockwise.
    clock = P.ClockFace(lambda: 0.0)
    real_refresh = clock.refresh

    def anticlockwise(clock=clock, real=real_refresh):
        m = clock.minutes
        clock.minutes = lambda: -m()
        real()
        clock.minutes = m

    clock.refresh = anticlockwise
    caught.append(not clock_ok(clock))
    # An ammeter wired backwards.
    meter = P.Ammeter(lambda: 0.0)
    real_m = meter.refresh

    def reversed_meter(meter=meter, real=real_m):
        a = meter.amps
        meter.amps = lambda: meter.top - a()
        real()
        meter.amps = a

    meter.refresh = reversed_meter
    caught.append(not ammeter_ok(meter))
    # A bath whose key turns copper backwards (copper at coat 0).
    coat = P.Knob(0.0)
    stage, bns = P.plating_bath(coat=lambda: 1 - coat())
    caught.append(not bath_ok(stage, bns, coat))
    # Salt that never melts.
    _, mns = P.melt_stage()
    mns.pos = lambda i, mns=mns: mns.sites[i]
    caught.append(not melt_ok(mns))
    # Anodes that grow as they burn.
    pot = P.SmelterCell()
    real_p = pot.refresh

    def growing(dt, pot=pot, real=real_p):
        w = pot.wear
        pot.wear = lambda: -w()
        real(dt)
        pot.wear = w

    pot.refresh = growing
    caught.append(not smelter_ok(pot))
    # A 4 A line only 1.5 × as steep.
    lines = {a: em.Deposit(current=a) for a in em.RATE_CURRENTS}
    lines[4.0] = em.Deposit(current=3.0)
    caught.append(not lines_ok(lines, em.CHALLENGE, em.PLATING, em.SLOW))
    ok = all(caught)
    print(f"visual_contract_audit --negative: {sum(caught)}/{len(caught)} broken props caught — {'OK' if ok else 'FAILED'}")
    if not ok:
        print("  missed:", [i for i, c in enumerate(caught) if not c])
    return 0 if ok else 1


def RIGHT_(d: float) -> np.ndarray:
    return np.array([d, 0.0, 0.0])


def UP_(d: float) -> np.ndarray:
    return np.array([0.0, d, 0.0])


if __name__ == "__main__":
    raise SystemExit(negative() if "--negative" in sys.argv[1:] else main())
