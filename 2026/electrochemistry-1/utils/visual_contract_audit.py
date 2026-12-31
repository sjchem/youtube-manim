"""Check that the drawn props obey the electrochemistry they illustrate.

Without rendering, this builds the lesson's props, steps their live updaters
and confirms:

* the Daniell cell (``cell_stage``): the wire starts on the zinc and ends on
  the copper; running forward moves the electrons along it from zinc to
  copper (the flow knob grows) and the reaction extent grows; driven
  backwards (direction −1) both reverse and the bulb stays dark;
* the salt bridge: nitrate ions drift toward the zinc side, potassium ions
  toward the copper side, and with the bridge lifted no ion moves in it;
* the electrodes: the zinc plate thins and the copper plate thickens exactly
  as ``RUN`` says;
* the ion counts at every completed event: Zn²⁺ = start + events,
  Cu²⁺ = start − events, NO₃⁻ and K⁺ arrivals = 2 × events, so both drawn
  solutions stay neutral (+2 per Zn²⁺ against −1 per NO₃⁻ …);
* the two scales: the zinc bar shortens by 6.5 g's worth, the copper bar
  grows by 6.4 g's worth, the copper change being the smaller;
* the atoms of scene 02: Zn shrinks to Zn²⁺ and Cu²⁺ grows to Cu in the
  ratios of their real radii; both electrons end at the copper;
* the interface: the leaving ion shrinks to its ionic radius, each bound
  water turns its oxygen (not its hydrogens) toward the cation; at the
  cathode the arriving ion becomes a full-size copper atom;
* the potential ladder: heights linear in volts, copper above zinc, gap arrow
  = E°cathode − E°anode = 1.10 V (and silver above magnesium, 3.17 V);
* the Gibbs slope: the drop is |ΔG°| × unit, the halfway shelf splits it into
  two equal moles-of-electrons shares (2 × 106 ≈ 212), and it runs downhill
  from reactants to products (so the driven ball of scene 13 climbs);
* the current plot of scene 08: the trace follows e^(−t/τ) and only falls;
* the drift panels of scene 10: drawn electrons drift against the field,
  drawn cations with it and anions against it;
* the water tubes of scene 14: the hydrogen column is twice the oxygen one,
  over the cathode (left);
* the sign mini-cells of scene 15: badges match ``SIGNS`` (galvanic anode −,
  electrolytic anode +), and in both the electron arrow runs anode → cathode;
* the cell notation of scene 16: anode on the left, cathode on the right,
  the double line in the middle.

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


def pts(body) -> np.ndarray:
    p = body.points() if callable(body.points) else body.points
    return np.asarray(p, dtype=float).reshape(-1, 3)


def pos(ball) -> np.ndarray:
    return np.asarray(ball.pos() if callable(ball.pos) else ball.pos, dtype=float)


def step(stage, seconds: float, dt: float = 1 / 30) -> None:
    for _ in range(int(round(seconds / dt))):
        stage.update(dt)


# --- reusable contract tests (also fed broken props by --negative) --------------------------------------------------------


def wire_runs_zinc_to_copper(ns) -> bool:
    a, b = ns.wire_path.at(np.array([0.0]))[0], ns.wire_path.at(np.array([1.0]))[0]
    return near(a[0], ns.zn_x, 1e-6) and near(b[0], ns.cu_x, 1e-6) and a[0] < b[0]


def counts_match(ns, run, p: float) -> bool:
    ns.progress.value = p
    zn = len(ns.zinc_ions())
    cu = len(ns.copper_ions())
    no3, k = (len(pts(d)) for d in ns.arrivals)
    events = run.finished(p)
    left = 2 * (zn - run.zn_start) - no3          # charge added on the zinc side
    right = -2 * (run.cu_start - cu) + k          # charge change on the copper side
    return (zn == run.zinc_ions(p) and cu == run.copper_ions(p) and no3 == run.nitrate_in(p)
            and k == run.potassium_in(p) and no3 == run.n * events and left == 0 and right == 0)


def ladder_ok(ladder, top: str, bottom: str, e_cell: float) -> bool:
    a, b = ladder.bars[top], ladder.bars[bottom]
    gap = ladder.gap(top, bottom)
    span = ladder.y_of(a.e) - ladder.y_of(b.e)
    linear = near(span, (a.e - b.e) / (ladder.hi - ladder.lo) * ladder.h, 1e-6)
    arrow = gap.arrow.get_end()[1] - gap.arrow.get_start()[1]
    return (linear and a.line.get_center()[1] > b.line.get_center()[1] and near(gap.diff, e_cell, 1e-9)
            and abs(arrow - (span - 0.16)) < 1e-3)


def gibbs_halves(slope, dg: float, unit: float, steps: int) -> bool:
    top, bottom = slope.point(0)[1], slope.point(1)[1]
    drop_ok = near(top - bottom, abs(dg) * unit, 1e-6)
    downhill = all(slope.level(x1) <= slope.level(x0) + 1e-12 for x0, x1 in zip(np.linspace(0, 1, 50)[:-1],
                                                                                   np.linspace(0, 1, 50)[1:]))
    shelves = [float(s.get_center()[1]) for s in slope.shelves]
    want = [top - (top - bottom) * i / steps for i in range(1, steps)]
    return drop_ok and downhill and len(shelves) == len(want) and all(abs(a - b) < 1e-3 for a, b in zip(shelves, want))


def water_ratio(mini, ratio: float) -> bool:
    h2, o2 = (g.height for g in mini.gases)
    return o2 > 0.02 and abs(h2 / o2 - ratio) < 1e-3 and mini.xs[0] < mini.xs[1]


def badges_match(cell, kind: str, signs: dict) -> bool:
    out = True
    for badge, side in zip(cell.badges, ("anode", "cathode")):
        out &= (signs[(kind, side)] == "+") == _is_plus(badge[1])
    names_x = [n.get_center()[0] for n in cell.names]
    a = cell.arrow
    return out and names_x[0] < names_x[1] and a.get_start()[0] < a.get_end()[0]


def _is_plus(mark) -> bool:
    """A '+' mark has a vertical stroke; a '−' mark is only horizontal."""
    for part in mark.get_family():
        if len(part.points) and part.width < 0.5 * part.height:
            return True
    return False


def notation_order(line, anode: str, cathode: str) -> bool:
    xs = [p.get_center()[0] for p in line]
    first, last = line[0].tex_string, line[-1].tex_string
    return (xs == sorted(xs) and anode in first and cathode in last and r"\|" in line[3].tex_string
            and r"\|" not in line[1].tex_string + line[5].tex_string)


def main() -> int:
    import config as cfg
    from manim_scenes import echem_props as P
    from manim_scenes.scene_15_signs import mini_cell
    from manim_scenes.scene_16_notation import notation
    from utils import echem_models as pm

    failures, count, check = _helpers()
    RUN, D = pm.RUN, pm.DANIELL

    # --- the cell: electrons, reaction, bulb -------------------------------------------------------------------------------
    stage, ns = P.cell_stage()
    check(wire_runs_zinc_to_copper(ns), "cell: the wire runs from the zinc (s = 0) to the copper (s = 1)")
    ns.current.value, ns.direction.value = 1.0, 1.0
    ns.rate, ns.running = 0.05, True
    f0, p0 = ns.flow(), ns.progress()
    lead = ns.wire_path.at(np.array([np.mod(ns.flow(), 1.0)]))[0]
    step(stage, 0.5)
    lead1 = ns.wire_path.at(np.array([np.mod(ns.flow(), 1.0)]))[0]
    check(ns.flow() > f0 and ns.progress() > p0, "cell forward: electrons advance zinc → copper, the reaction runs")
    check(np.linalg.norm(lead1 - lead) > 0, "cell forward: the leading electron moves along the wire")
    check(ns.bulb[2].presence > 0.99, "cell forward: the bulb glows at full current")
    ns.direction.value = -1.0
    f1, p1 = ns.flow(), ns.progress()
    step(stage, 0.5)
    check(ns.flow() < f1 and ns.progress() < p1, "cell driven: electrons go copper → zinc, the reaction runs backwards")
    check(ns.bulb[2].presence < 1e-9, "cell driven: no glowing bulb when the cell is pushed backwards")

    # --- the salt bridge ---------------------------------------------------------------------------------------------------
    mouth_l, mouth_r = ns.bridge_path.at(np.array([0.0]))[0], ns.bridge_path.at(np.array([1.0]))[0]
    check(mouth_l[0] < 0 < mouth_r[0], "bridge: s = 0 dips into the zinc side, s = 1 into the copper side")
    ns.direction.value, ns.running = 1.0, False
    no3_dot, k_dot = ns.bridge_dots
    s_no3 = lambda: np.mod(0.0 - ns.bflow(), 1.0)       # noqa: E731  (the first nitrate's s, as drawn)
    s_k = lambda: np.mod(0.5 / 7 + ns.bflow(), 1.0)     # noqa: E731
    b0 = ns.bflow()
    step(stage, 0.2)
    check(ns.bflow() > b0, "bridge: ions move while the cell runs")
    a0, k0 = s_no3(), s_k()
    step(stage, 0.1)
    check(np.mod(a0 - s_no3(), 1.0) < 0.5 and np.mod(s_k() - k0, 1.0) < 0.5,
          "bridge: NO₃⁻ drifts toward the zinc, K⁺ toward the copper")
    first = pts(no3_dot)[0]
    check(np.linalg.norm(first - ns.bridge_path.at(np.array([0.06 + 0.88 * s_no3()]))[0] - [0.0, 0.0, 0.05]) < 1e-6,
          "bridge: the drawn nitrate sits where the drift says")
    ns.lift.value = 1.0
    b1 = ns.bflow()
    step(stage, 0.3)
    check(near(ns.bflow(), b1), "bridge lifted: no ion moves through it")
    ns.lift.value = 0.0

    # --- electrodes and ion counts -----------------------------------------------------------------------------------------
    for p in (0.0, 0.5, 1.0):
        ns.progress.value = p
        stage.update(0)
        check(near(ns.zinc.half[0], P.CELL.e_w / 2 * RUN.zn_thickness(p), 1e-9)
              and near(ns.copper.half[0], P.CELL.e_w / 2 * RUN.cu_thickness(p), 1e-9),
              f"electrodes: zinc thins and copper thickens with the run (p = {p})")
    check(RUN.zn_thickness(1) < 1 < RUN.cu_thickness(1), "electrodes: zinc ends thinner, copper thicker")
    for k in range(RUN.events + 1):
        check(counts_match(ns, RUN, k / RUN.events), f"ions: counts and neutrality after {k} events")

    # --- scales ------------------------------------------------------------------------------------------------------------
    S = pm.SCALES
    zs, cs = P.Scale(lambda: 0.0, cfg.ZINC, "zinc"), P.Scale(lambda: 0.0, cfg.COPPER, "copper")
    h0 = zs.bar.height
    zs.change, cs.change = (lambda: -S.zn_lost), (lambda: S.cu_gained)
    zs.bar.update(0)
    cs.bar.update(0)
    check(near(h0 - zs.bar.height, 0.06 * S.zn_lost, 1e-6), "scales: the zinc bar shortens by 6.5 g's worth")
    check(near(cs.bar.height - h0, 0.06 * S.cu_gained, 1e-6), "scales: the copper bar grows by 6.4 g's worth")
    check(cs.bar.height - h0 < h0 - zs.bar.height, "scales: copper gains less than zinc loses")

    # --- atoms (scene 02) --------------------------------------------------------------------------------------------------
    W = pm.SWAP
    st2, sw = P.swap_stage()
    sw.shrink.value = sw.become.value = sw.give.value = 1.0
    st2.update(0)
    check(near(sw.zn.radius / W.zn_atom, pm.RADIUS_PM["Zn"][1] / pm.RADIUS_PM["Zn"][0], 1e-9),
          "atoms: Zn → Zn²⁺ shrinks in the real radius ratio (74 / 134)")
    check(near(sw.cu_atom.radius / W.cu_ion, pm.RADIUS_PM["Cu"][0] / pm.RADIUS_PM["Cu"][1], 1e-9),
          "atoms: Cu²⁺ → Cu grows in the real radius ratio (128 / 73)")
    check(len(sw.electrons) == W.electrons == 2, "atoms: exactly two electrons change hands")
    ends = [pos(e) for e in sw.electrons]
    check(all(np.linalg.norm(e - sw.cp) < np.linalg.norm(e - sw.zp) for e in ends), "atoms: both electrons end at the copper")
    sw.give.value = 0.0
    check(all(np.linalg.norm(pos(e) - sw.zp) < np.linalg.norm(pos(e) - sw.cp) for e in sw.electrons),
          "atoms: both electrons start at the zinc")

    # --- interface (scenes 03 / 07) ----------------------------------------------------------------------------------------
    st3, an = P.interface_stage("Zn", "anode")
    an.u.value = 1.0
    st3.update(0)
    check(near(an.ion.radius, an.r_ion, 1e-9) and an.r_ion < an.r_atom, "interface: the leaving zinc shrinks to Zn²⁺")
    centre = pos(an.ion)
    inward = True
    for i in range(0, len(an.shell), 3):
        o, h1, h2 = (pos(b) for b in an.shell[i:i + 3])
        inward &= np.linalg.norm(o - centre) < min(np.linalg.norm(h1 - centre), np.linalg.norm(h2 - centre))
    check(inward and len(an.shell) == 3 * pm.HYDRATION_NUMBER, "interface: six waters, oxygen toward the cation")
    st4, ca = P.interface_stage("Cu", "cathode")
    ca.u.value = 1.0
    st4.update(0)
    check(ca.cu_atom.presence > 0.99 and near(ca.cu_atom.radius, ca.cu_r_atom, 1e-9) and ca.cu_ion.presence < 0.01,
          "interface: at the cathode the Cu²⁺ becomes a full-size copper atom")

    # --- ladders (scenes 11 / 16) ------------------------------------------------------------------------------------------
    C = pm.CHALLENGE
    lad = P.PotentialLadder([("Cu", "Cu", D.e_cathode, cfg.COPPER), ("Zn", "Zn", D.e_anode, cfg.ZINC)], lo=-1.0, hi=0.6)
    check(ladder_ok(lad, "Cu", "Zn", D.e_cell), "ladder: Cu above Zn, linear in volts, gap 1.10 V")
    lad2 = P.PotentialLadder([("Ag", "Ag", C.e_cathode, cfg.SILVER), ("Mg", "Mg", C.e_anode, cfg.ZINC)], lo=-2.6, hi=1.0,
                             height=3.0, bar=1.4)
    check(ladder_ok(lad2, "Ag", "Mg", C.e_cell), "ladder: Ag above Mg, gap 3.17 V")

    # --- Gibbs slope (scenes 12 / 13) --------------------------------------------------------------------------------------
    g = P.GibbsSlope(D.dg, steps=D.n)
    check(gibbs_halves(g, D.dg, g.unit, D.n), "Gibbs: drop = |ΔG°|, shelf halves it into two F·E shares, downhill")
    check(near(abs(D.dg) / D.n, D.work_per_mol_e, 1e-9), "Gibbs: each half is one mole of electrons' F·E")
    g1 = P.GibbsSlope(D.dg, steps=1)
    check(g1.ball_at(0)[1] > g1.ball_at(1)[1], "Gibbs: products lower, so the driven ball of scene 13 climbs")

    # --- current plot (scene 08) -------------------------------------------------------------------------------------------
    N = pm.NO_BRIDGE
    t_now = [2.0]
    plot = P.CurrentPlot(lambda: t_now[0])
    plot.trace.update(0)
    want = plot.axes.c2p(2.0, N.current(2.0))
    check(np.linalg.norm(plot.dot.get_center() - want) < 1e-6, "current plot: the dot sits on I₀·e^(−t/τ)")
    ys = [p[1] for p in plot.trace.get_anchors()]
    check(all(b <= a + 1e-6 for a, b in zip(ys, ys[1:])), "current plot: the current only falls")

    # --- drift panels (scene 10) -------------------------------------------------------------------------------------------
    for model, label in ((pm.METAL_DRIFT, "metal"), (pm.ION_DRIFT, "ions")):
        shift = model.net_shift(model.duration)
        signs = model.signs()
        if np.any(signs < 0):
            check(shift[1] < 0, f"drift ({label}): negative carriers drift against the field (−x)")
        if np.any(signs > 0):
            check(shift[0] > 0, f"drift ({label}): positive ions drift with the field (+x)")
    panel = P.DriftPanel(pm.METAL_DRIFT, lambda: 3.0)
    drawn = np.array([d.get_center()[:2] for d in panel.neg])
    model = panel.screen(pm.METAL_DRIFT.at(3.0))[:, :2]
    check(np.abs(drawn - model).max() < 1e-6, "drift panel: drawn electrons are the model's walkers")

    # --- water (scene 14) --------------------------------------------------------------------------------------------------
    q = [4.0]
    wm = P.WaterMini(lambda: q[0], lambda: 0.0)
    check(water_ratio(wm, pm.WATER.ratio), "water: H₂ column twice O₂, H₂ over the (left) cathode")

    # --- signs (scene 15) --------------------------------------------------------------------------------------------------
    for kind in ("galvanic", "electrolytic"):
        check(badges_match(mini_cell(kind, [0, 0, 0]), kind, pm.SIGNS),
              f"signs ({kind}): badges match the table, electrons anode → cathode")
    check(pm.SIGNS[("galvanic", "anode")] == "-" and pm.SIGNS[("electrolytic", "anode")] == "+",
          "signs: galvanic anode −, electrolytic anode +")

    # --- notation (scene 16) -----------------------------------------------------------------------------------------------
    check(notation_order(notation(D.anode, "Zn^{2+}", "Cu^{2+}", D.cathode), D.anode, D.cathode),
          "notation: Zn | Zn²⁺ ‖ Cu²⁺ | Cu, anode left")
    check(notation_order(notation(C.anode, "Mg^{2+}", "Ag^{+}", C.cathode), C.anode, C.cathode),
          "notation: Mg | Mg²⁺ ‖ Ag⁺ | Ag, anode left")

    for msg in failures:
        print("  FAIL:", msg)
    print(f"visual_contract_audit: {count[0]} contracts — {'all OK' if not failures else f'{len(failures)} FAILED'}")
    return 1 if failures else 0


def negative() -> int:
    """Feed deliberately broken props to the same tests: each must be caught."""
    import config as cfg
    from manim_scenes import echem_props as P
    from manim_scenes.scene_15_signs import mini_cell
    from manim_scenes.scene_16_notation import notation
    from utils import echem_models as pm

    caught = []
    D, RUN = pm.DANIELL, pm.RUN
    # A wire drawn from copper to zinc.
    stage, ns = P.cell_stage()
    ns.zn_x, ns.cu_x = ns.cu_x, ns.zn_x
    caught.append(not wire_runs_zinc_to_copper(ns))
    # A run with one copper ion too few (an extra plated atom).
    stage, ns = P.cell_stage()
    real = ns.copper_ions
    ns.copper_ions = lambda: real()[1:]
    caught.append(not counts_match(ns, RUN, 0.5))
    # A ladder claiming the gap is 1.0 V.
    lad = P.PotentialLadder([("Cu", "Cu", D.e_cathode, cfg.COPPER), ("Zn", "Zn", D.e_anode, cfg.ZINC)], lo=-1.0, hi=0.6)
    caught.append(not ladder_ok(lad, "Cu", "Zn", 1.0))
    # Zinc drawn above copper.
    caught.append(not ladder_ok(lad, "Zn", "Cu", -D.e_cell))
    # A Gibbs slope drawn for the wrong ΔG.
    caught.append(not gibbs_halves(P.GibbsSlope(D.dg, steps=2), D.dg / 2, 0.0185, 2))
    # A shelf in the wrong place.
    g = P.GibbsSlope(D.dg, steps=2)
    g.shelves[0].shift(0.3 * np.array([0, 1, 0]))
    caught.append(not gibbs_halves(g, D.dg, g.unit, 2))
    # Equal gas columns.
    wm = P.WaterMini(lambda: 4.0, lambda: 0.0)
    wm.gases[1].stretch_to_fit_height(wm.gases[0].height)
    caught.append(not water_ratio(wm, pm.WATER.ratio))
    # A galvanic cell wearing the electrolytic badges.
    caught.append(not badges_match(mini_cell("electrolytic", [0, 0, 0]), "galvanic", pm.SIGNS))
    # Notation written cathode first.
    caught.append(not notation_order(notation("Cu", "Cu^{2+}", "Zn^{2+}", "Zn"), D.anode, D.cathode))
    ok = all(caught)
    print(f"visual_contract_audit --negative: {sum(caught)}/{len(caught)} broken props caught — {'OK' if ok else 'FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(negative() if "--negative" in sys.argv[1:] else main())
