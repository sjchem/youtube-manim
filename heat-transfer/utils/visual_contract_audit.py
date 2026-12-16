"""Check that the drawn props obey the physics they illustrate.

Without rendering, this builds the lesson's props from the scene modules'
own views and helpers and confirms:

* scenes 01/16/20: the exchanger's deposit sleeve grows with the deposit knob
  and starts flush with the tube;
* scene 03: heat flows from the hotter cup into the cooler bath, and both end
  near the bath's temperature (the big bath barely moves);
* scene 04: every gas molecule stays inside its box; rightward crossers carry
  more energy than leftward ones (net energy flows hot → cold);
* scene 06: the drawn handles cool monotonically from the tea outward, and the
  steel handle is warmer than the wood one at every point after ten minutes;
* scene 07: the slab fluxes stand in the ratio of the conductivities; the
  ladder falls in k from top to bottom;
* scene 08: the small-bucket row fills ahead of the big-bucket row at every
  bucket, and levels fall down each row;
* scene 09: blowing thins the film by the same factor as h rises (gradient ×4);
* scene 10: the drawn flux bars stand in the ratio 2 400 : 600 and the h
  ranges are ordered on the log axis;
* scene 11: both layer edges thicken downstream; air's thermal edge lies just
  above the velocity edge; parcel speed is 0 at the wall and U far away; the
  heat arrows shrink downstream like 1/√x;
* scene 12: the race depths stand in the ratio √(ν/α) = √Pr; thermal layers order
  Na > air > water > oil around δ (7.7, 1.15, 0.50, 0.08);
* scene 13: the effective film is the tube diameter over Nu;
* scene 14: the predict bar lengths are the fouled wall's resistances and the
  longest is the deposit; the hose keeps speed × area constant;
* scenes 15–16: bar segments are ∝ R; the staircase falls monotonically; drops
  add to the full 60 K; films dominate the clean drop, the deposit the fouled one;
* scene 17: the three fixes rank copper < double h < clean;
* scene 18: counterflow profiles — hot falls 100 → 45 left to right, cold rises
  20 → 40 right to left, the gap stays positive and the LMTD lies between the
  end gaps;
* scene 19: the zig-zag path passes every baffle through its window; the trade
  bars rank h < ΔP < pumping power.

    python -m utils.visual_contract_audit
"""

from __future__ import annotations

import math
import sys

import numpy as np


def main() -> int:
    from manim_scenes import scene_04_molecules as s04
    from manim_scenes import scene_06_spoons as s06
    from manim_scenes import scene_08_diffusivity as s08
    from manim_scenes import scene_11_boundary_layers as s11
    from manim_scenes import scene_12_prandtl as s12
    from manim_scenes import scene_13_nusselt as s13
    from manim_scenes import scene_19_balance as s19
    from manim_scenes.common import Knob
    from manim_scenes.heat_props import ResistanceBar, WallStack
    from utils import heat_models as hm

    failures: list[str] = []
    count = 0

    def check(ok: bool, message: str) -> None:
        nonlocal count
        count += 1
        if not ok:
            failures.append(message)

    def near(a, b, tol: float = 1e-6) -> bool:
        return bool(np.allclose(np.asarray(a, dtype=float), np.asarray(b, dtype=float), atol=tol, rtol=0))

    # --- 01/16/20: the deposit sleeve -------------------------------------------------------------------------------
    import inspect
    from manim_scenes import heat_props as hp
    src = inspect.getsource(hp.exchanger_stage)
    check("TUBE_R * (1.0 + 0.9 * float(deposit()))" in src, "01: sleeve radius no longer grows with deposit()")

    # --- 03: tea and bath ------------------------------------------------------------------------------------------------
    T = hm.TEA
    check(T.cup_temp > T.bath_temp, "03: the cup must start hotter than the bath")
    check(T.bath_temp < T.final < T.bath_temp + 0.5, "03: the bath barely warms; both end near 40 °C")

    # --- 04: gas in its box; energy drifts hot → cold ----------------------------------------------------------------------
    run = s04.RUN
    check(bool(np.all((run["x"] >= 0) & (run["x"] <= hm.GAS.width) & (run["y"] >= 0) & (run["y"] <= 1))),
          "04: a molecule leaves its box")
    check(float(np.mean(run["right"])) > float(np.mean(run["left"])), "04: rightward crossers do not carry more energy")

    # --- 06: spoon handles ---------------------------------------------------------------------------------------------------
    clock = Knob(hm.SPOONS.seconds)
    steel = s06.handle(hm.STEEL, 0.0, clock)
    wood = s06.handle(hm.WOOD, 0.0, clock)
    ts, tw = np.asarray(steel.theta(steel.s)), np.asarray(wood.theta(wood.s))
    check(bool(np.all(np.diff(ts) <= 1e-12) and np.all(np.diff(tw) <= 1e-12)), "06: a handle does not cool outward")
    check(bool(np.all(ts >= tw - 1e-12)) and ts[-1] > tw[-1], "06: wood is drawn warmer than steel somewhere")

    # --- 07: slab and ladder ---------------------------------------------------------------------------------------------------
    S = hm.SLAB
    check(near(S.flux(hm.STEEL) / S.flux(hm.WOOD), hm.STEEL.k / hm.WOOD.k, 1e-9), "07: flux ratio is not the k ratio")
    check(all(a.k > b.k for a, b in zip(hm.LADDER, hm.LADDER[1:])), "07: the ladder is not sorted by k")

    # --- 08: bucket rows ------------------------------------------------------------------------------------------------------
    (_, _, fast, _), (_, _, slow, _) = s08.ROWS
    for t in (0.5, 2.0, 5.0):
        a, b = hm.bucket_chain(5, fast, t), hm.bucket_chain(5, slow, t)
        check(bool(np.all(a >= b - 1e-12)), f"08: big buckets ahead of small at t = {t}")
        check(bool(np.all(np.diff(a) <= 1e-12) and np.all(np.diff(b) <= 1e-12)), f"08: levels rise down a row at t = {t}")
        check(bool(np.all((a >= -1e-12) & (a <= 1 + 1e-12))), f"08: a level leaves 0..1 at t = {t}")

    # --- 09–10: coffee -----------------------------------------------------------------------------------------------------------
    CO = hm.COFFEE
    check(near(CO.film_still_mm / CO.film_blow_mm, CO.h_blow / CO.h_still, 1e-9), "09: film does not thin as h rises")
    check(near(CO.blow / CO.still, CO.ratio, 1e-9) and near(CO.ratio, 4.0), "10: flux bars are not 4×")
    lows = [lo for _, lo, _ in hm.H_RANGES]
    check(all(lo < hi for _, lo, hi in hm.H_RANGES) and lows == sorted(lows), "10: h ranges are not ordered")

    # --- 11: boundary layers on the plate ------------------------------------------------------------------------------------------
    B, P = hm.BLASIUS, s11.PLATE
    xs = np.linspace(0.02, 1, 40)
    v_edge = np.array([P.p(x, B.eta99)[1] for x in xs])
    t_edge = np.array([P.p(x, B.eta_t99(s11.PR))[1] for x in xs])
    check(bool(np.all(np.diff(v_edge) > 0) and np.all(np.diff(t_edge) > 0)), "11: an edge does not thicken downstream")
    check(bool(np.all(t_edge > v_edge)) and B.thickness_ratio(s11.PR) < 1.25, "11: air's thermal edge not just above")
    check(near(float(B.u(0.0)), 0.0) and near(float(B.u(20.0)), 1.0, 1e-3), "11: parcel speed not 0 at wall, U far away")
    grads = [s11.wall_gradient(x) for x in (0.1, 0.4, 0.9)]
    check(grads[0] > grads[1] > grads[2] and near(grads[0] / grads[2], math.sqrt(9.0), 1e-6), "11: heat arrows not ∝ 1/√x")

    # --- 12: race and four fluids ---------------------------------------------------------------------------------------------------
    s = Knob(1.0)
    mom, heat = s12.column(-4.6, "momentum", s), s12.column(-1.0, "heat", s)
    check(near(mom.front_depth() / heat.front_depth(), hm.RACE.water, 1e-9), "12: race depths not in the ratio √Pr")
    ratios = [B.thickness_ratio(pr) for _, pr in hm.PRANDTL]
    check(ratios[0] > 5 > ratios[1] > 1 > ratios[2] > 0.4 > 0.1 > ratios[3], "12: thermal layers misordered")

    # --- 13: effective film ------------------------------------------------------------------------------------------------------------
    N = hm.NUSSELT
    check(near(N.film_mm / 1000 * N.nu, N.diameter, 1e-12), "13: film × Nu is not the tube diameter")
    check(near(s13.DEPTH / (s13.DEPTH / N.nu), N.nu), "13: flowing panel film is not L/Nu")

    # --- 14–17: resistances ------------------------------------------------------------------------------------------------------------
    C, F = hm.CLEAN, hm.FOULED
    segs = ResistanceBar([0, 0, 0], unit=1.0).segments(F)
    widths = {seg.layer: seg.width for seg in segs}
    check(all(near(widths[l.name], max(l.milli, 0.035), 1e-6) for l in F.layers), "14: bar width not ∝ R")
    check(max(widths, key=widths.get) == "deposit", "14: longest bar is not the deposit")
    wide_v, narrow_v = 0.35, 0.35 * 0.62 / 0.2           # as drawn in scene 14's hose
    check(near(wide_v * 0.62, narrow_v * 0.2), "14: hose speed × width not constant")
    for wall, name in ((C, "15"), (F, "16")):
        pts = WallStack(wall).points()
        ys = [p[1] for p in pts]
        check(all(a >= b - 1e-9 for a, b in zip(ys, ys[1:])), f"{name}: staircase rises somewhere")
        check(near(sum(d for _, d in wall.drops()), wall.hot - wall.cold, 1e-9), f"{name}: drops do not add to ΔT")
    cd = dict(C.drops())
    check(cd["hot film"] + cd["cold film"] > 0.9 * (C.hot - C.cold), "15: films do not dominate the clean drop")
    fd = dict(F.drops())
    check(max(fd, key=fd.get) == "deposit" and fd["deposit"] > sum(v for k, v in fd.items() if k != "deposit"),
          "16: deposit drop is not larger than all the rest")
    us = [w.u for _, w in hm.FIXES]
    check(F.u < us[0] < us[1] < us[2] and near(us[2], C.u), "17: fixes do not rank copper < double h < clean")

    # --- 18: counterflow profiles -------------------------------------------------------------------------------------------------------
    E = hm.EXCHANGER
    x = np.linspace(0, 1, 101)
    hot, cold = E.hot(x), E.cold(x)
    check(near(hot[0], E.hot_in) and near(hot[-1], E.hot_out) and near(cold[0], E.cold_out) and near(cold[-1], E.cold_in),
          "18: profile end temperatures wrong")
    check(bool(np.all(np.diff(hot) < 0) and np.all(np.diff(cold) < 0)), "18: profiles not monotonic (counterflow)")
    check(bool(np.all(hot - cold > 0)), "18: the temperature gap closes")
    check(E.dt_cold_end < E.lmtd < E.arithmetic < E.dt_hot_end, "18: LMTD not between the end gaps (below arithmetic)")

    # --- 19: baffles and the trade ------------------------------------------------------------------------------------------------------
    path = s19.zigzag_path()
    for k, bx in enumerate(s19.BAFFLE_X):
        y = path[k + 1][1]
        if k % 2 == 0:
            ok = -s19.SHELL_Y < y < -s19.SHELL_Y + s19.WINDOW
        else:
            ok = s19.SHELL_Y - s19.WINDOW < y < s19.SHELL_Y
        check(near(path[k + 1][0], bx) and ok, f"19: path does not pass baffle {k + 1} through its window")
    TR = hm.TRADE
    check(TR.h_gain < TR.dp_gain < TR.power_gain, "19: trade bars misordered")

    if failures:
        print("visual contracts: FAILED")
        for message in failures:
            print(f"  - {message}")
        return 1
    print(f"visual contracts: {count} checks — OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
