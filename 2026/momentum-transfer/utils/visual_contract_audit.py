"""Check that the drawn props obey the physics they illustrate.

Without rendering, this builds the lesson's props from the scene modules'
own views and helpers and confirms:

* scene 01: tracer dots move at u(r) — centre speed in the half-size pipe is
  four times the big pipe's, and every row follows the parabola; the small
  pipe is drawn at half the radius;
* scene 03: each sandbag round conserves the trains' total momentum and the
  speeds converge on the average without overshooting;
* scene 04: the slopes go downhill and the honey's on-screen share is an
  exaggeration (it really moves far less), as its note says;
* scene 05: every molecule stays inside its box, and molecules crossing
  downward carry more forward speed than those crossing upward;
* scene 06: the plate arrows follow the start-up solution — fixed at the
  bottom, full speed at the plate, monotonic, linear at steady state;
* scene 07: Newton's law numbers (τ = μV/h, F = τA) and the sign
  convention (positive du/dy → negative τ_yx, a downward flux);
* scene 08: at the replayed 0.1 s honey's profile is already straight while
  water's has barely moved; the spreading times differ by ν_honey/ν_water;
* scene 09: the force balance on a cylinder gives a straight-line τ(r);
* scene 10: profile arrows have length ∝ 1 − (r/R)², all pointing
  downstream; the 3D dye bullet's area-weighted mean run is half its peak
  (average = half the maximum); the dashed average sits at half the reach;
* scene 11: at low speed the dye is a straight thread on the centre line;
  turbulent dye fills the tube far more than the waving thread;
* scene 12: spread time / travel time is the Reynolds number for both pipes,
  each falls in the regime its chip names, and the log axes are monotonic;
* scene 13: the 1/7 profile is flatter off the centre line (82 % vs 50 % average) and
  gains more speed across the same wall layer;
* scene 14: gauges fall downstream; the plug balance holds; the heat disc
  brightens outward like μ(du/dr)²;
* scene 15: the three drawn factors multiply to 16; radii and arrow reaches
  follow the model;
* scene 16: chart points sit on 64/Re and on the Colebrook curves, the smooth
  curve lies below the steel ones, and 28 < 32 < 33;
* scene 17: velocity, temperature and concentration panels draw the same
  erfc shape at the same scaled time.

    python -m utils.visual_contract_audit
"""

from __future__ import annotations

import math
import sys

import numpy as np


def main() -> int:
    import config as cfg
    from manim_scenes import scene_01_hook as s01
    from manim_scenes import scene_04_honey as s04
    from manim_scenes import scene_05_molecules as s05
    from manim_scenes import scene_06_plate as s06
    from manim_scenes import scene_08_diffusivity as s08
    from manim_scenes import scene_09_no_slip as s09
    from manim_scenes import scene_10_parabola as s10
    from manim_scenes import scene_11_reynolds_dye as s11
    from manim_scenes import scene_12_reynolds_number as s12
    from manim_scenes import scene_14_pressure_drop as s14
    from manim_scenes import scene_15_mystery as s15
    from manim_scenes import scene_16_turbulent as s16
    from manim_scenes import scene_17_unity as s17
    from manim_scenes.common import Knob
    from manim_scenes.flow_props import Gauge, parabola, seventh
    from utils import momentum_models as pm

    failures: list[str] = []
    count = 0

    def check(ok: bool, message: str) -> None:
        nonlocal count
        count += 1
        if not ok:
            failures.append(message)

    def near(a, b, tol: float = 1e-6) -> bool:
        return bool(np.allclose(np.asarray(a, dtype=float), np.asarray(b, dtype=float), atol=tol, rtol=0))

    def resolve(src):
        return np.asarray(src() if callable(src) else src, dtype=float)

    def arrow_vec(arrow) -> np.ndarray:
        return resolve(arrow.tip_src) - resolve(arrow.tail_src)

    P, S, M = pm.PIPE, pm.SMALL, pm.MYSTERY

    # --- scene 01: tracers move at u(r); the half-size pipe is drawn at half the radius -------------------------------------
    check(near(s01.LITTLE.half / s01.BIG.half, S.diameter / P.diameter), "01: small pipe radius is not half")
    centre_speeds = []
    for view, pipe, seed in ((s01.BIG, P, 1), (s01.LITTLE, S, 2)):
        clock = Knob(0.0)
        row = s01.pipe_row(view, pipe, clock, seed)
        dots = row[2]
        before = np.array([d.get_center() for d in dots])
        dt = 0.01
        clock.value = dt
        for updater in dots.get_updaters():
            updater(dots)
        after = np.array([d.get_center() for d in dots])
        moved = (after[:, 0] - before[:, 0]) / dt
        for (s, _x0), v in zip(dots.specs, moved):
            expected = s01.SPEED * pipe.u_max * parabola(s)
            if abs(v) < 50:   # ignore a dot that wrapped round the end
                check(abs(v - expected) < 1e-6, f"01: tracer at s={s:.2f} moves {v:.3f}, expected {expected:.3f}")
        centre_speeds.append(s01.SPEED * pipe.u_max)
    check(near(centre_speeds[1] / centre_speeds[0], M.speed_factor), "01: centre speeds are not 4×")

    # --- scene 03: trains conserve momentum and converge ---------------------------------------------------------------------
    speeds = pm.TRAINS.speeds()
    total = speeds[0][0] + speeds[0][1]
    check(all(near(f + s, total) for f, s in speeds), "03: total momentum changes between rounds")
    check(all(f >= pm.TRAINS.average >= s for f, s in speeds), "03: a train overshoots the average")
    check(all(a[0] > b[0] and a[1] < b[1] for a, b in zip(speeds, speeds[1:])), "03: speeds do not converge monotonically")

    # --- scene 04: downhill slopes; the honey's share is exaggerated ---------------------------------------------------------------
    for top in s04.TOPS.values():
        check(s04.along(top, 1.0)[1] < top[1] and s04.along(top, 1.0)[0] > top[0], "04: slope does not run downhill")
    real_share = pm.SLOPE.mean_speed(pm.HONEY) / pm.SLOPE.mean_speed(pm.WATER)
    check(real_share < s04.HONEY_SHOWN, "04: the honey picture is not an exaggeration (note would be wrong)")

    # --- scene 05: molecules in the box; downward crossers carry more forward speed -------------------------------------------
    x, y = s05.RUN["x"], s05.RUN["y"]
    pts = np.array([s05.screen(a, b) for a, b in zip(x.ravel()[::7], y.ravel()[::7])])
    box = s05.BOX
    inside = ((pts[:, 0] >= box["left"] - 1e-6) & (pts[:, 0] <= box["left"] + box["w"] + 1e-6) &
              (pts[:, 1] >= box["bottom"] - 1e-6) & (pts[:, 1] <= box["bottom"] + box["h"] + 1e-6))
    check(bool(inside.all()), "05: a molecule is drawn outside its box")
    check(pm.GAS.mean_down > pm.GAS.mean_up, "05: downward crossers do not carry more forward speed")

    # --- scene 06: the start-up profile -----------------------------------------------------------------------------------------
    pl = pm.PLATE
    for tau in (0.002, 0.02, 0.1, 5.0):
        arrows = s06.VIEW.arrows(lambda e, tau=tau: pl.u_frac(e, tau), s06.REACH, s06.XF)
        lengths = [arrow_vec(a)[0] for a in arrows]
        check(all(a <= b + 1e-9 for a, b in zip(lengths, lengths[1:])), f"06: arrows not monotonic at tau={tau}")
        check(all(near(arrow_vec(a)[1], 0.0) for a in arrows), "06: a velocity arrow is not horizontal")
        check(near(pl.u_frac(0.0, tau), 0.0, 1e-6) and near(pl.u_frac(1.0, tau), 1.0, 1e-6),
              f"06: boundary values wrong at tau={tau}")
    steady = s06.VIEW.arrows(lambda e: pl.u_frac(e, 5.0), s06.REACH, s06.XF)
    check(all(near(arrow_vec(a)[0], s06.REACH * e, 1e-4) for a, e in zip(steady, steady.etas)),
          "06: steady-state arrows are not a straight line")

    # --- scene 07: Newton's law and its sign ---------------------------------------------------------------------------------------
    check(near(pl.stress, pl.fluid.mu * pl.speed / pl.gap) and near(pl.force, pl.stress * pl.area),
          "07: τ = μV/h or F = τA is broken")
    check(-pl.fluid.mu * (pl.speed / pl.gap) < 0, "07: positive du/dy must give a negative (downward) τ_yx")

    # --- scene 08: honey is straight long before water moves ------------------------------------------------------------------------
    R = pm.RACE
    tau_h = pm.HONEY.nu * s08.T_END / R.gap ** 2
    tau_w = pm.WATER.nu * s08.T_END / R.gap ** 2
    check(abs(pl.u_frac(0.5, tau_h) - 0.5) < 0.02, "08: honey's profile is not yet straight at the end")
    check(pl.u_frac(0.5, tau_w) < 0.01, "08: water's mid-layer already moves noticeably")
    check(near(R.water_time / R.honey_time, pm.HONEY.nu / pm.WATER.nu, 1e-6), "08: race ratio is not ν_honey/ν_water")

    # --- scene 09: the force balance gives τ ∝ r ---------------------------------------------------------------------------------------
    for frac_r in (0.2, 0.5, 0.9, 1.0):
        r = frac_r * P.radius
        balance = P.pressure_drop * math.pi * r ** 2 / (2 * math.pi * r * P.length)
        check(near(P.shear(r), balance, 1e-9), f"09: τ({frac_r}R) does not balance the push")
        check(near(P.shear(r) / P.shear(P.radius), frac_r, 1e-12), "09: τ(r) is not a straight line")
        g = s09.GRAPH
        check(near(g.xy(g.p(frac_r, frac_r)), (frac_r, frac_r)), "09: τ graph mapping broken")

    # --- scene 10: profile arrows, the dye bullet, the average line -----------------------------------------------------------------
    prof = s10.V.profile(parabola, 3.6, 0.3, 11, edge=0.96)
    for a in prof.arrows:
        v = arrow_vec(a)
        s = s10.V.s_of(resolve(a.tail_src))
        check(v[0] > 0 and near(v[1], 0.0), "10: a profile arrow does not point downstream")
        check(near(v[0], 3.6 * parabola(s), 1e-6), f"10: arrow at s={s:.2f} has the wrong length")
    check(near(P.u(P.radius), 0.0) and near(P.u(0.0), P.u_max) and near(P.u_max, 2 * P.mean_speed),
          "10: u(R)=0, u(0)=u_max=2·mean is broken")
    grid = s10.dye_grid(Knob(1.0), rows=201, cols=4)()
    rho = np.linspace(0, 1, 201)
    run = grid[:, 0, 0] - s10.X0
    check(near(run[0], s10.STRETCH) and near(run[-1], 0.0), "10: dye centre/rim displacement wrong")
    mean_run = np.trapezoid(run * 2 * rho, rho)
    check(abs(mean_run / s10.STRETCH - 0.5) < 1e-3, "10: dye bullet does not hold half the cylinder")
    check(near(s10.REACH * P.mean_speed / P.u_max, s10.REACH / 2), "10: average line not at half the reach")

    # --- scene 11: thread vs cloud ------------------------------------------------------------------------------------------------------
    spreads = {}
    for mode_value in (0.0, 1.0, 2.0):
        clock, mode = Knob(3.0), Knob(mode_value)
        dots = s11.dye_stream(clock, mode)
        ys = np.array([(d.get_center()[1] - s11.TUBE.c[1]) / s11.TUBE.half for d in dots])
        xs = np.array([(d.get_center()[0] - s11.TUBE.p(0)[0]) / s11.TUBE.length for d in dots])
        downstream = ys[xs > 0.6]
        spreads[mode_value] = float(np.std(downstream))
        check(bool(np.all(np.abs(ys) <= 0.93 + 1e-9)), "11: dye leaves the tube")
        if mode_value == 0.0:
            check(bool(np.allclose(ys, 0.0)), "11: laminar dye is not a straight centre-line thread")
    check(spreads[2.0] > 1.5 * spreads[1.0] > 0, "11: turbulent dye does not fill the tube more than the wave")

    # --- scene 12: the two clocks and the regimes ----------------------------------------------------------------------------------
    for pipe, regime in ((P, "laminar"), (pm.WATER_PIPE, "turbulent")):
        check(near(pipe.diffusion_time / pipe.travel_time, pipe.reynolds, 1e-6), "12: clock ratio is not Re")
        check(pm.regime(pipe.reynolds) == regime, f"12: {regime} chip contradicts the model")
    xs = [s12.xt(v) for v in (0.1, 1, 10, 100, 1e4)]
    check(all(a < b for a, b in zip(xs, xs[1:])), "12: time axis is not increasing")
    check(s12.xr(pm.LAMINAR_LIMIT) < s12.xr(pm.TURBULENT_LIMIT) < s12.xr(pm.WATER_PIPE.reynolds), "12: Re axis order")
    check(s12.xr(P.reynolds) < s12.xr(pm.LAMINAR_LIMIT), "12: process pipe not drawn in the laminar band")

    # --- scene 13: the flatter turbulent profile -------------------------------------------------------------------------------------
    s = np.linspace(0, 0.999, 400)
    outer = s[s >= 0.2]
    check(bool(np.all(seventh(outer) > parabola(outer))), "13: 1/7 profile is not flatter than the parabola off-centre")
    mean7 = np.trapezoid(seventh(s) * 2 * s, s)
    check(abs(mean7 - pm.SEVENTH.mean_over_max) < 2e-3 and round(100 * mean7) == pm.SEVENTH.percent,
          "13: 82 % average does not follow from the drawn profile")
    check(seventh(0.8) > 2 * parabola(0.8), "13: thin wall layer gain is not larger for turbulent flow")

    # --- scene 14: gauges, plug balance, heating -------------------------------------------------------------------------------------
    readings = []
    for xf in (0.15, 0.45, 0.75):
        g = Gauge(s14.V.p(xf, 1), lambda xf=xf: P.pressure_drop * (1 - xf) + 0.12 * P.pressure_drop, 1.12 * P.pressure_drop)
        readings.append(g.angle())
    check(readings[0] < readings[1] < readings[2], "14: gauge needles do not fall back downstream")
    check(near(P.pressure_drop * math.pi * P.radius ** 2, P.wall_stress * 2 * math.pi * P.radius * P.length, 1e-6),
          "14: plug balance fails")
    disc = s14.heat_disc([0, 0, 0], 2.0)
    import manim
    levels = [manim.ManimColor(c.get_fill_color()).to_rgb() for c in disc[:-1]]
    brightness = [sum(c) for c in levels]              # rings run from the rim inward
    check(all(a >= b - 1e-9 for a, b in zip(brightness, brightness[1:])), "14: heat disc does not brighten outward")
    check(near(P.warming, P.pressure_drop / (P.fluid.rho * P.cp)), "14: warming is not ΔP/(ρ c_p)")

    # --- scene 15: three factors, drawn to scale --------------------------------------------------------------------------------------
    check(near(M.speed_factor * M.gradient_factor * M.geometry_factor, M.ratio) and near(M.ratio, 2 ** 4),
          "15: factors do not multiply to 16 = 2⁴")
    check(near(s15.LIT.half / s15.BIG.half, S.diameter / P.diameter), "15: small pipe not half the radius")
    check(near(S.mean_speed / P.mean_speed, (P.diameter / S.diameter) ** 2), "15: speed factor is not the area ratio")
    check(near(S.pressure_drop / P.pressure_drop, M.ratio, 1e-9) and near(S.reynolds / P.reynolds, 2.0),
          "15: 16× and Re ×2 do not follow from the model")

    # --- scene 16: chart points on their curves ----------------------------------------------------------------------------------------
    t16 = pm.TURB
    for re in (1000, 1500, 2000):
        X, Y = s16.CHART.xy(s16.cp(re, 64 / re))
        check(near(10 ** (Y + s16.F0), 64 / re, 1e-9) and near(10 ** (X + s16.RE0), re, 1e-6), "16: 64/Re mis-plotted")
    for re in np.logspace(np.log10(pm.TURBULENT_LIMIT), 7, 20):
        fs = pm.colebrook(re, 0.0)
        check(fs < pm.colebrook(re, t16.roughness / t16.big.diameter) < pm.colebrook(re, t16.roughness / t16.small.diameter),
              "16: smooth curve is not below the steel curves")
    check(pm.colebrook(t16.small.reynolds, 0.0) < pm.colebrook(t16.big.reynolds, 0.0), "16: smooth f does not fall as Re doubles")
    check(t16.smooth < t16.constant_f < t16.steel, "16: bars are not 28 < 32 < 33")

    # --- scene 17: same shape in the three panels ----------------------------------------------------------------------------------------
    clock = Knob(0.6)
    shapes = []
    for color in (cfg.VEL, cfg.HEAT, cfg.CONC):
        panel = s17.spread_panel([0, 0, 0], color, clock, "x")
        line = panel.curve[1]
        pts = line.points
        shapes.append(pts[:, 1] - pts[:, 1].min())
    check(all(near(a, shapes[0], 1e-9) for a in shapes[1:]), "17: the three panels do not share one shape")
    eta = np.linspace(0, 3, 50)
    prof = pm.DIFF.profile(eta)
    check(near(prof[0], 1.0) and bool(np.all(np.diff(prof) < 0)), "17: erfc profile not 1 at the wall and falling")

    if failures:
        print(f"visual contracts: {len(failures)} of {count} FAILED")
        for message in failures:
            print("  -", message)
        return 1
    print(f"visual contracts: {count} checks — OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
