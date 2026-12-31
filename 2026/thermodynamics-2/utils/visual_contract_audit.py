"""Check that the drawn props obey the thermochemistry they illustrate.

Without rendering, this builds the lesson's props and confirms:

* the cylinder of scene 02: the piston follows the amount of gas, so the
  volume doubles as the drawn molecules go 30 → 60 (V ∝ n at constant p, T),
  and the gas stays inside the glass while it does;
* the energy maps (scenes 01, 11, 16): every floor sits at base + value ×
  scale (heights ∝ kJ), the direct and via-CO routes both start on C + O₂ and
  end on CO₂, the via route stops on the CO floor, and the two drop arrows
  of scene 11 add up to the long drop (Hess's law as lengths);
* the building of scene 10: the lift and the detour both end three floors
  up, and the detour really reaches the fifth;
* the thermometer: its column only rises as the reading rises, and the live
  readout shows the reading; the calorimeter heat arrows point out of (or
  into) the reaction;
* the heating curve (scene 08): it never falls, it is flat at exactly 0 °C
  and 100 °C across the fusion and vaporisation heats, and the boiling flat
  is ≈ 6.8 times as long as the melting flat;
* the box of water molecules: all solid before melting, all liquid at the
  end of the melt, all gas at the end of boiling, and the fraction that has
  left the lattice tracks the model's melted fraction;
* the bond valley (scene 13): the curve's minimum is at r_e with depth
  436 kJ/mol, the far end approaches zero, and the drawn atoms sit r apart;
* the level diagrams (scenes 09, 12, 14, 15): every arrow points the way its
  ΔH says (down for negative), its length is |ΔH| × scale, uphill steps are
  purple and downhill orange; the Born–Haber ladder closes on −411.2 and its
  lattice step is −788; reverse flips the methane arrow, doubling doubles it;
* the salt crystal (scene 14): once assembled, every ion's nearest
  neighbours carry the opposite charge.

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


def piston_follows_count(cyl, follow, litres_of_count, counts) -> list[float]:
    out = []
    for n in counts:
        cyl.gas.count.value = float(n)
        follow(cyl.stage, 0.0)
        out.append(cyl.litres)
    return out


def gas_contained(cyl, frames: int = 90, dt: float = 1 / 30) -> bool:
    from manim_scenes.enthalpy_props import CYL_R, FLOOR

    for _ in range(frames):
        cyl.gas.step(dt)
        w = cyl.gas.world
        if np.hypot(w[:, 0], w[:, 2]).max() > CYL_R + 1e-9:
            return False
        if w[:, 1].min() < FLOOR - 1e-9 or w[:, 1].max() > cyl.h() + 1e-9:
            return False
    return True


def route_ends(route) -> tuple[float, float]:
    return float(route.points[0][1]), float(route.points[-1][1])


def heating_flat(plot, a: float, b: float, level: float) -> bool:
    qs = np.linspace(a, b, 60)[1:-1]
    return all(near(plot.model.temperature(q), level, 1e-12) for q in qs) and \
        all(near(plot.axes.p2c(plot.axes.c2p(q, plot.model.temperature(q)))[1], level, 1e-6) for q in qs)


def arrow_matches(lv, arrow, a: float, b: float, gap: float = 0.06) -> bool:
    """Tail at floor a, tip at floor b (less the small gap), pointing the way b − a says."""
    tail, tip = arrow.tail(), arrow.tip()
    s = np.sign(b - a)
    return near(tail[1], lv.y(a) + s * gap, 1e-9) and near(tip[1], lv.y(b) - s * gap, 1e-9) and \
        np.sign(tip[1] - tail[1]) == s


def main() -> int:
    from manim_scenes.enthalpy_props import (Calorimeter, EnergyMap, HeatingPlot, Levels, MorsePlot, PhaseBox,
                                             SaltCrystal, Thermometer, celsius_tint, cylinder_stage, step_color)
    from manim_scenes.scene_01_puzzle import carbon_map
    from manim_scenes.scene_10_staircase import building
    from manim_scenes.stage3d import Stage
    import config as cfg
    from utils import enthalpy_models as pm

    failures, count, check = _helpers()

    # --- scene 02: the piston follows the amount of gas ------------------------------------------------------------------
    R = pm.ROOM
    stage, cyl = cylinder_stage(litres=R.v1, n=R.molecules_after, count=R.molecules_before)
    follow = cyl.follow_count(R.litres_for)
    vols = piston_follows_count(cyl, follow, R.litres_for, np.linspace(R.molecules_before, R.molecules_after, 31))
    check(near(vols[0], R.v1, 1e-9) and near(vols[-1], R.v2, 1e-9),
          f"scene 02: piston runs {vols[0]:.3f} → {vols[-1]:.3f} L, model {R.v1} → {R.v2}")
    check(bool(np.all(np.diff(vols) >= -1e-12)), "scene 02: the piston must only rise as molecules are added")
    check(near(vols[-1] / vols[0], R.molecules_after / R.molecules_before, 1e-9), "scene 02: V must be ∝ n")
    check(gas_contained(cyl), "scene 02: the gas must stay inside the cylinder")

    # --- scenes 01, 11, 16: the carbon map ------------------------------------------------------------------------------
    C = pm.CARBON
    stage, energy = carbon_map([0, 0, 0])
    for (name, value), slab_value in zip(C.floors, energy.values):
        check(near(energy.y(value) - energy.base, value * energy.scale), f"carbon map: floor {name} must sit at value × scale")
        check(near(slab_value, value), f"carbon map: floor {name} drawn at {slab_value}, model {value}")
    check(energy.y(0.0) > energy.y(C.missing) > energy.y(C.burn_graphite), "carbon map: floors must be in energy order")
    direct = energy.route([(-1.0, 0.0), (-1.0, C.burn_graphite)], cfg.CYAN)
    via = energy.route([(0.7, 0.0), (0.7, C.missing), (1.5, C.missing), (1.5, C.burn_graphite)], cfg.GOLD)
    for label, route in (("direct", direct), ("via CO", via)):
        a, b = route_ends(route)
        check(near(a, energy.y(0.0)) and near(b, energy.y(C.burn_graphite)), f"carbon map: the {label} route must run C+O₂ → CO₂")
    check(np.any(np.isclose(via.points[:, 1], energy.y(C.missing))), "carbon map: the via route must stop on the CO floor")
    long_drop = energy.drop(-1.2, 0.0, C.burn_graphite, cfg.DOWNHILL)
    first = energy.drop(0.1, 0.0, C.missing, cfg.GOLD)
    second = energy.drop(1.3, C.missing, C.burn_graphite, cfg.DOWNHILL)
    span = lambda v: float(np.asarray(v.end)[1] - np.asarray(v.start)[1])  # noqa: E731
    check(near(span(first) + span(second), span(long_drop), 1e-9), "scene 11: the two drops must add to the long drop")
    check(near(span(first) / energy.scale, C.missing, 1e-9), "scene 11: the missing step must measure −110.5 kJ")

    # --- scene 10: the building --------------------------------------------------------------------------------------------
    B = pm.BUILDING
    stage, bld = building([0, 0, 0])
    lift = bld.route([(-0.7, B.lift[0]), (-0.7, B.lift[1])], cfg.CYAN)
    det = bld.route([(0.6, B.detour[0]), (0.6, B.detour[1]), (1.3, B.detour[1]), (1.3, B.detour[2])], cfg.GOLD)
    for label, route in (("lift", lift), ("detour", det)):
        a, b = route_ends(route)
        check(near((b - a) / bld.scale, B.finish - B.start), f"scene 10: the {label} must end {B.finish - B.start} floors up")
    check(near(det.points[:, 1].max(), bld.y(B.detour_top)), "scene 10: the detour must reach the fifth floor")
    check(B.change(B.lift) == B.change(B.detour) == 3 and B.walked(B.detour) > B.walked(B.lift),
          "scene 10: same change of height, longer walk")

    # --- thermometers and calorimeter arrows ---------------------------------------------------------------------------------
    K = pm.CALORIMETER
    reading = [K.t_start_c]
    th = Thermometer(lambda: reading[0], low=K.t_start_c - 2.0, high=K.t_end_c + 1.0, unit="°C", decimals=1,
                     tint=celsius_tint((24.0, 27.0)))
    heights, shown = [], []
    for value in np.linspace(K.t_start_c, K.t_end_c, 16):
        reading[0] = value
        th.refresh()
        heights.append(th.column.height)
        shown.append(th.readout[0].get_value())
    check(bool(np.all(np.diff(heights) > 0)), "thermometer: the column must rise with the reading")
    check(near(shown[-1], K.t_end_c, 1e-9), "thermometer: the readout must show the reading")
    for kind in ("cup", "bomb"):
        cal = Calorimeter(Stage(), kind)
        centre = np.array([-0.25, cal.bottom + 0.95, 0.0]) if kind == "bomb" else np.array([0.0, cal.water_y - 0.7, 0.0])
        for outward in (True, False):
            for v in cal.heat_arrows(outward):
                d_start = np.linalg.norm(np.asarray(v.start) - centre)
                d_end = np.linalg.norm(np.asarray(v.end) - centre)
                check((d_end > d_start) == outward, f"{kind}: heat arrows must point {'out of' if outward else 'into'} the reaction")

    # --- scene 08: the heating curve and the box of molecules -------------------------------------------------------------------
    H = pm.HEATING
    E = H.edges
    plot = HeatingPlot()
    temps = [H.temperature(q) for q in np.linspace(0, H.total, 2000)]
    check(bool(np.all(np.diff(temps) >= -1e-12)), "scene 08: the heating curve must never fall")
    check(heating_flat(plot, E[1], E[2], H.t_melt), "scene 08: the curve must be flat at 0 °C while melting")
    check(heating_flat(plot, E[3], E[4], H.t_boil), "scene 08: the curve must be flat at 100 °C while boiling")
    check(near((E[4] - E[3]) / (E[2] - E[1]), H.ratio, 1e-12) and 6.5 < H.ratio < 7.0, "scene 08: boiling flat ≈ 6.8× melting")
    check(near(plot.axes.p2c(plot.all_points[0])[1], H.t0, 1e-6), "scene 08: the curve must start at −20 °C")
    heat = [0.0]
    box = PhaseBox(lambda: heat[0])
    for q, melted, boiled in ((0.0, 0.0, 0.0), (E[2], 1.0, 0.0), (E[4], 1.0, 1.0)):
        heat[0] = q
        m, b = box.weights()
        check(near(m.mean(), melted, 1e-9) and near(b.mean(), boiled, 1e-9),
              f"scene 08: at {q:.2f} kJ the box must be {melted:.0%} melted, {boiled:.0%} boiled")
    for frac in (0.25, 0.5, 0.75):
        heat[0] = E[1] + frac * (E[2] - E[1])
        m, _ = box.weights()
        check(abs(m.mean() - H.melted(heat[0])) <= 1.0 / box.n + 1e-9, f"scene 08: melted fraction must track the model at {frac:.0%}")

    # --- scene 13: the bond valley ------------------------------------------------------------------------------------------------
    M = pm.MORSE
    mp = MorsePlot()
    rs = np.linspace(0.38, 3.3, 3000)
    es = np.array([M.energy(r) for r in rs])
    check(abs(rs[int(np.argmin(es))] - M.r_e) < 2e-3, "scene 13: the valley's bottom must be at r_e")
    check(near(es.min(), -M.depth, 1e-4), "scene 13: the valley must be 436 kJ/mol deep")
    check(-0.02 * M.depth < M.energy(3.3) < 0, "scene 13: the separated atoms must approach zero from below (within 2 %)")
    for r in (M.r_e, 1.5, 3.0):
        mp.r.value = r
        mp.refresh()
        gap = mp.right.get_center()[0] - mp.left.get_center()[0]
        check(near(gap, mp.screen_r(r), 1e-9), f"scene 13: the atoms must be drawn r = {r} apart")
        check(near(mp.axes.p2c(mp.dot.get_center())[1], M.energy(r), 1e-6), f"scene 13: the dot must ride the curve at r = {r}")

    # --- level diagrams ------------------------------------------------------------------------------------------------------------
    BH = pm.BORN_HABER
    L = BH.levels
    lv = Levels(y0=0.0, scale=6.4 / (BH.bill - BH.formation))
    for k, (name, value) in enumerate(BH.steps):
        arrow = lv.arrow(L[k], L[k + 1], 0.0, step_color(value))
        check(arrow_matches(lv, arrow, L[k], L[k + 1]), f"scene 14: the '{name}' arrow must run floor to floor")
        check(step_color(value) == (cfg.UPHILL if value > 0 else cfg.DOWNHILL), f"scene 14: '{name}' colour must show its sign")
        check(near(abs(lv.y(L[k + 1]) - lv.y(L[k])), abs(value) * lv.scale, 1e-9), f"scene 14: '{name}' length ∝ kJ")
    check(near(L[-1], BH.formation, 1e-9), "scene 14: the Born–Haber ladder must close on Δ_fH")
    check(near(BH.lattice_formation, -788.0, 1e-9) and near(BH.lattice_dissociation, 788.0, 1e-9),
          "scene 14: lattice formation −788, dissociation +788")
    meth = pm.METHANE
    lv2 = Levels(y0=0.0, scale=0.0025)
    fwd = lv2.arrow(0.0, meth.dh, 0.0, cfg.DOWNHILL)
    rev = lv2.arrow(0.0, meth.reversed().dh, 0.0, cfg.UPHILL)
    dbl = lv2.arrow(0.0, meth.scaled(2).dh, 0.0, cfg.DOWNHILL)
    length = lambda a: float(a.tip()[1] - a.tail()[1])  # noqa: E731
    check(length(fwd) < 0 < length(rev) and near(length(rev), -length(fwd), 1e-9), "scene 12: reversing must flip the arrow")
    check(near(abs(lv2.y(meth.scaled(2).dh)), 2 * abs(lv2.y(meth.dh)), 1e-9) and length(dbl) < 0,
          "scene 12: doubling must double the drop")
    W = pm.WATER_STATES
    lv3 = Levels(y0=2.3, scale=4.4 / -W.liquid)
    check(lv3.y(W.liquid) < lv3.y(W.vapour) < lv3.y(0.0), "scene 09: liquid water must sit below vapour, both below the elements")
    Q = pm.CHALLENGE
    check(Q.dh > 0 and near(Q.dh, -2 * pm.CO_BURN.dh, 1e-9), "scene 15: the challenge arrow must point up, twice −283.0")

    # --- scene 14: the salt crystal -------------------------------------------------------------------------------------------------
    st = Stage()
    crystal = SaltCrystal(st, spread=1.5)
    crystal.assemble.value = 1.0
    check(crystal.nearest_neighbour_charges(), "scene 14: every ion's nearest neighbours must carry the opposite charge")
    sites = np.array([crystal.position(i) for i in range(len(crystal.sites))])
    check(np.allclose(sites, crystal.sites), "scene 14: the assembled ions must sit on their lattice sites")

    total = count[0]
    if failures:
        print(f"visual_contract_audit: {len(failures)} of {total} contracts FAILED")
        for f in failures:
            print("  ✗", f)
        return 1
    print(f"visual_contract_audit: {total} contracts — all OK")
    return 0


def negative() -> int:
    """Break props on purpose; every broken prop must be caught by its contract."""
    from manim_scenes.enthalpy_props import HeatingPlot, Levels, SaltCrystal, cylinder_stage, step_color
    from manim_scenes.scene_01_puzzle import carbon_map
    from manim_scenes.stage3d import Stage
    import config as cfg
    from utils import enthalpy_models as pm

    caught = []
    # A piston that ignores the gas: the volume never changes.
    R = pm.ROOM
    stage, cyl = cylinder_stage(litres=R.v1, n=R.molecules_after, count=R.molecules_before)
    follow = cyl.follow_count(lambda n: R.v1)
    vols = piston_follows_count(cyl, follow, None, [R.molecules_before, R.molecules_after])
    caught.append(not near(vols[-1], R.v2, 1e-9))
    # A route that stops on the CO floor instead of CO₂.
    C = pm.CARBON
    stage, energy = carbon_map([0, 0, 0])
    short = energy.route([(-1.0, 0.0), (-1.0, C.missing)], cfg.CYAN)
    caught.append(not near(route_ends(short)[1], energy.y(C.burn_graphite)))
    # A heating curve that keeps rising while the ice melts.
    H = pm.HEATING
    original = type(H).temperature
    type(H).temperature = lambda self, q: original(self, q) + 0.5 * float(np.clip(q - self.edges[1], 0, None))
    try:
        caught.append(not heating_flat(HeatingPlot(), H.edges[1], H.edges[2], H.t_melt))
    finally:
        type(H).temperature = original
    # An arrow drawn the wrong way (up for a negative ΔH).
    lv = Levels(y0=0.0, scale=0.005)
    BH = pm.BORN_HABER
    wrong = lv.arrow(BH.levels[4], BH.levels[3], 0.0, step_color(BH.electron_gain_cl))
    caught.append(not arrow_matches(lv, wrong, BH.levels[3], BH.levels[4]))
    # A salt crystal with charges by layer: like charges side by side.
    crystal = SaltCrystal(Stage(), spread=1.5)
    crystal.charge = np.where(crystal.sites[:, 0] > 0, 1, -1)
    crystal.assemble.value = 1.0
    caught.append(not crystal.nearest_neighbour_charges())
    ok = all(caught)
    print(f"visual_contract_audit --negative: {sum(caught)}/{len(caught)} broken props caught — {'OK' if ok else 'FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(negative() if "--negative" in sys.argv[1:] else main())
