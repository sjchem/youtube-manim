"""Check that the drawn props obey the thermodynamics they illustrate.

Without rendering, this builds the lesson's props (cylinders, gas clouds,
the vacuum box, the PV graph, the hill, the thermometer and the U tank) and
confirms:

* the pump (scenes 01, 07): as the piston goes in, the coupled temperature
  only rises, from ``PUMP.t0`` to ``PUMP.t_end``;
* the scene 07 close-up: the bead touches the piston face at the hit, leaves
  at 3 from a still piston and at 5 from an inward one (and a retreating one
  would return it at 1), always moving away from the face;
* the gas never leaves its cylinder, even while the piston moves, and hotter
  gas is drawn warmer in colour and faster in motion;
* the free expansion (scenes 01, 13, 15): no molecule crosses before the
  partition is lifted, most of them end on the far side after it, every
  speed is unchanged (no work, no heat: same temperature), and the partition
  sits at the gas fraction 1/3;
* the insulated piston (scenes 12, 13): the coupled temperature falls
  steadily from 300 K to 220 K;
* the PV graph (scenes 10, 11, 14): the rectangle is −w for the 1 → 3 L
  example, every sand staircase encloses exactly the model's work
  (200, 250, 285, 317 J), its corners sit on the isotherm, and the area under
  the isotherm is the reversible ≈ 330 J;
* heat arrows cross the floor into (or out of) the gas; the work arrow
  presses on (or rises from) the piston top;
* the hill (scene 09): both trails start in the same valley, end on the same
  summit, lie on the surface, climb the same 800 m, and the winding one is
  about three times as long;
* the U tank fills in proportion to its balance (scenes 05, 12 tie the
  balance to T), and the thermometer column rises with the reading.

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


def polygon_area(points) -> float:
    p = np.asarray(points, dtype=float)[:, :2]
    x, y = p[:, 0], p[:, 1]
    return 0.5 * abs(float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))))


def pump_temperatures(cyl, follow, v_start: float, v_end: float, steps: int = 30) -> np.ndarray:
    from manim_scenes.thermo_props import height_of

    out = []
    for litres in np.linspace(v_start, v_end, steps):
        cyl.h.value = height_of(litres)
        follow(None, 1 / 30)
        out.append(cyl.temp())
    return np.array(out)


def bounce_case(scene_module, piston_speed: float) -> dict:
    """Run the scene 07 close-up through its hit; report contact gap and speeds."""
    ns = scene_module.bounce(piston_speed)

    def at(s: float):
        ns.clock.set_value(s)
        ns.mol.update()
        ns.face.update()
        return ns.mol.get_center()[0], ns.face.get_left()[0]

    x_hit, wall_hit = at(ns.t_hit)
    eps = 1e-3
    xa, _ = at(ns.t_hit - eps)
    xb, _ = at(ns.t_hit + eps)
    x1, _ = at(ns.t_hit + 0.2)
    x2, wall_after = at(ns.t_hit + 0.4)
    return dict(gap=wall_hit - (x_hit + scene_module.MOL_R), v_in=(x_hit - xa) / eps, v_out=(x2 - x1) / 0.2,
                leaves=x2 < wall_after - scene_module.MOL_R)


def gas_contained(cyl, litres_path, dt: float = 1 / 30) -> bool:
    from manim_scenes.thermo_props import CYL_R, FLOOR, height_of

    for litres in litres_path:
        cyl.h.value = height_of(litres)
        cyl.gas.step(dt)
        w = cyl.gas.world
        if np.hypot(w[:, 0], w[:, 2]).max() > CYL_R + 1e-9:
            return False
        if w[:, 1].min() < FLOOR - 1e-9 or w[:, 1].max() > cyl.h() + 1e-9:
            return False
    return True


def free_expansion(lift_to: float = 1.0, frames: int = 600) -> dict:
    from manim_scenes.stage3d import Stage
    from manim_scenes.thermo_props import BOX_HALF, VacuumBox

    box = VacuumBox(Stage())
    speeds0 = np.sort(box.gas.sim.speeds())
    before = []
    for _ in range(150):
        box.gas.step(1 / 30)
        before.append(box.right_fraction())
    box.lift.value = lift_to
    for _ in range(frames):
        box.gas.step(1 / 30)
    pos = box.gas.sim.pos
    inside = bool(np.all(np.abs(pos) <= BOX_HALF + 1e-9))
    return dict(before=max(before), after=box.right_fraction(), inside=inside,
                speeds=np.allclose(np.sort(box.gas.sim.speeds()), speeds0), temp=box.temp(),
                split=(box.split + BOX_HALF[0]) / (2 * BOX_HALF[0]))


def stair_area_joules(graph, iso, n: int, steps=None) -> float:
    """Area enclosed by the drawn staircase (screen units) converted back to joules."""
    from utils import thermo_models as pm

    pts = graph.staircase(iso, n)[1:] if steps is None else steps
    poly = [*pts, graph.c2p(iso.v2, 0), graph.c2p(iso.start.v, 0)]
    unit = polygon_area([graph.c2p(0, 0), graph.c2p(1, 0), graph.c2p(1, 1), graph.c2p(0, 1)])
    return polygon_area(poly) / unit * pm.BAR_LITRE_J


def main() -> int:
    from manim_scenes import scene_01_pump as s01
    from manim_scenes import scene_07_pump_explained as s07
    from manim_scenes.stage3d import Stage
    from manim_scenes.thermo_props import (FLOOR, PISTON_T, AccountTank, PVGraph, Thermometer, cylinder_stage,
                                           heat_vectors, mountain_stage, work_vector)
    from manim_scenes import common
    import config as cfg
    from utils import thermo_models as pm

    failures, count, check = _helpers()

    # --- the pump warms as it is pushed -----------------------------------------------------------------------------------
    for name, v0, v1 in (("01", s01.V_START, s01.V_END), ("07", s07.V0, s07.V1)):
        stage, cyl = cylinder_stage(litres=v0, pump=True)
        follow = cyl.couple(lambda litres, v0=v0, v1=v1: pm.PUMP.temperature((v0 - litres) / (v0 - v1)))
        temps = pump_temperatures(cyl, follow, v0, v1)
        check(bool(np.all(np.diff(temps) > 0)), f"scene {name}: pump temperature must rise as the piston goes in")
        check(near(temps[0], pm.PUMP.t0) and near(temps[-1], pm.PUMP.t_end),
              f"scene {name}: pump runs {temps[0]:.1f} → {temps[-1]:.1f} K, model {pm.PUMP.t0} → {pm.PUMP.t_end:.1f}")

    # --- the molecule and the piston (scene 07) --------------------------------------------------------------------------
    hit = pm.PISTON_HIT
    for piston, expected in ((0.0, hit.still), (hit.piston, hit.pushed)):
        r = bounce_case(s07, piston)
        check(abs(r["gap"]) < 1e-6, f"scene 07: bead must touch the face at the hit (gap {r['gap']:.3f})")
        check(near(r["v_in"], hit.speed, 1e-6), f"scene 07: bead arrives at {r['v_in']:.3f}, model {hit.speed}")
        check(near(r["v_out"], -expected, 1e-6), f"scene 07 (piston {piston}): leaves at {-r['v_out']:.3f}, model {expected}")
        check(r["leaves"], f"scene 07 (piston {piston}): the bead must move away from the face after the hit")
    check((hit.still, hit.pushed, hit.retreating) == (3.0, 5.0, 1.0), "PISTON_HIT must give 3 → 3, 5 and 1")

    # --- gas stays in its cylinder, hot gas looks and moves hot ----------------------------------------------------------
    stage, cyl = cylinder_stage(litres=1.0, n=90)
    path = np.concatenate([np.linspace(1.0, 3.0, 120), np.full(60, 3.0), np.linspace(3.0, 1.0, 120)])
    check(gas_contained(cyl, path), "the gas must stay inside the cylinder while the piston moves")
    check(pm.kinetic_scale(pm.INSULATED.t2) < 1 < pm.kinetic_scale(pm.PUMP.t_end),
          "cooled gas must move slower, warmed gas faster")
    reds = [int(cfg.temp_color(t).lstrip("#")[0:2], 16) for t in (200, 260, 300, 340, 380)]
    blues = [int(cfg.temp_color(t).lstrip("#")[4:6], 16) for t in (200, 260, 300, 340, 380)]
    check(reds == sorted(reds) and blues == sorted(blues, reverse=True), "temp_color must run cold blue → hot red")

    # --- free expansion ------------------------------------------------------------------------------------------------------
    fx = free_expansion()
    check(fx["before"] == 0.0, "no molecule may cross before the partition lifts")
    check(fx["after"] > 0.5, f"after the lift most molecules must reach the far side ({fx['after']:.2f})")
    check(fx["inside"], "the gas must stay inside the box")
    check(fx["speeds"], "free expansion must leave every molecular speed unchanged")
    check(near(fx["temp"], pm.FREE.t2), "the box's temperature must stay at FREE.t2")
    check(near(fx["split"], pm.FREE.gas_fraction), "the partition must sit at the model's gas fraction")
    check(near(pm.FREE.w, 0.0) and near(pm.FREE.q, 0.0) and near(pm.FREE.du, 0.0), "free expansion: w = q = ΔU = 0")

    # --- insulated expansion cools to 220 K -----------------------------------------------------------------------------
    ins = pm.INSULATED
    stage, cyl = cylinder_stage(litres=ins.start.v, loads=1, jacket=True)
    follow = cyl.couple(ins.temperature_at)
    temps = pump_temperatures(cyl, follow, ins.start.v, ins.v2)
    check(bool(np.all(np.diff(temps) < 0)), "insulated expansion: the temperature must only fall")
    check(near(temps[0], ins.start.t) and near(temps[-1], ins.t2) and round(ins.t2) == 220,
          f"insulated expansion runs {temps[0]:.1f} → {temps[-1]:.1f} K, model {ins.start.t} → {ins.t2:.1f}")

    # --- the PV graph -----------------------------------------------------------------------------------------------------
    g = PVGraph()
    S = pm.STEADY
    rect = polygon_area([g.c2p(S.v1, 0), g.c2p(S.v2, 0), g.c2p(S.v2, S.p_ext_bar), g.c2p(S.v1, S.p_ext_bar)])
    unit = polygon_area([g.c2p(0, 0), g.c2p(1, 0), g.c2p(1, 1), g.c2p(0, 1)])
    check(near(rect / unit * pm.BAR_LITRE_J, -S.w, 1e-6), "scene 10: the PV rectangle must equal −w = 200 J")
    iso = pm.ISOTHERMAL
    for n, spoken in zip(pm.STEP_COUNTS, (200, 250, 285, 317)):
        area = stair_area_joules(g, iso, n)
        check(near(area, iso.work_out(n), 1e-6) and round(area) == spoken,
              f"scene 11: {n}-step staircase encloses {area:.1f} J, model {iso.work_out(n):.1f}")
        for p, v in iso.steps(n):
            check(near(p * v, iso.start.pv), f"scene 11: staircase corner ({v:.2f} L, {p:.2f} bar) off the isotherm")
    vs = np.linspace(iso.start.v, iso.v2, 2001)
    curve = [g.c2p(v, iso.pressure(v)) for v in vs] + [g.c2p(iso.v2, 0), g.c2p(iso.start.v, 0)]
    rev = polygon_area(curve) / unit * pm.BAR_LITRE_J
    check(near(rev, iso.reversible_work_out, 1e-5), f"scenes 11/12: area under the isotherm {rev:.2f} J ≠ reversible")
    areas = [iso.work_out(n) for n in pm.STEP_COUNTS]
    check(areas == sorted(areas) and areas[-1] < iso.reversible_work_out,
          "finer sand must give more work, always below the reversible limit")

    # --- arrows cross the right boundary in the right direction ------------------------------------------------------------
    stage, cyl = cylinder_stage(litres=2.0)
    for arrow in heat_vectors(cyl, inward=True):
        a, b = np.asarray(arrow.start), np.asarray(arrow.end)
        check(a[1] < FLOOR < b[1], "heat in: the arrow must cross the floor upward, into the gas")
    for arrow in heat_vectors(cyl, inward=False):
        a, b = np.asarray(arrow.start), np.asarray(arrow.end)
        check(a[1] > FLOOR > b[1], "heat out: the arrow must cross the floor downward")
    push, lift = work_vector(cyl, down=True), work_vector(cyl, down=False)
    top = cyl.h() + PISTON_T
    check(push.start()[1] > push.end()[1] > top, "work in: the arrow must press down onto the piston top")
    check(top < lift.start()[1] < lift.end()[1], "work out: the arrow must rise from the piston top")

    # --- the hill ------------------------------------------------------------------------------------------------------------
    m = pm.MOUNTAIN
    steep, wind = m.steep(), m.winding()
    check(np.allclose(steep[0], wind[0]) and np.allclose(steep[-1], wind[-1]), "both trails share start and summit")
    check(np.allclose(steep[-1], [0.0, m.peak, 0.0], atol=1e-6), "the trails must end on the summit")
    for trail in (steep, wind):
        check(np.allclose(trail[:, 1], m.height(trail[:, 0], trail[:, 2])), "the trails must lie on the hill")
    check(near(m.gain_m(steep), m.gain_m(wind), 1e-6) and round(m.gain_m(steep)) == 800, "both hikers climb 800 m")
    check(2.7 < m.ratio < 3.3, f"the winding trail must be about three times as long ({m.ratio:.2f})")
    stage, hill = mountain_stage()
    hill.progress.steep.value = hill.progress.wind.value = 1.0
    ends = [np.asarray(h.pos()) for h in (hill.hiker_steep, hill.hiker_wind)]
    check(np.allclose(ends[0], ends[1]), "both hikers must finish at the same point")

    # --- the U tank and the thermometer ------------------------------------------------------------------------------------
    tank = AccountTank(level=0.4)
    bottom = tank.frame.get_bottom()[1] + 0.1
    heights = []
    for level in (0.2, 0.4, 0.8):
        tank.level.value = level
        tank.refresh()
        heights.append(tank.liquid.height)
    check(np.allclose(np.array(heights) / np.array([0.2, 0.4, 0.8]), heights[0] / 0.2, rtol=1e-3),
          "the U tank's fill must be proportional to its balance")
    check(near(tank.level_y(0.0), bottom), "an empty account must sit on the tank floor")
    reading = [300.0]
    therm = Thermometer(lambda: reading[0], kelvin=True)
    cols = []
    for value in (220.0, 300.0, 380.0):
        reading[0] = value
        therm.refresh()
        cols.append(therm.column.height)
        check(therm.readout[0].get_value() == round(value), f"thermometer readout must say {round(value)}")
    check(cols == sorted(cols) and cols[0] < cols[1] < cols[2], "the thermometer column must rise with T")
    _ = (common, Stage)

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
    from manim_scenes import scene_07_pump_explained as s07
    from manim_scenes.thermo_props import PVGraph, cylinder_stage
    from utils import thermo_models as pm

    caught = []
    # A pump coupled backwards: it cools as it is pushed.
    stage, cyl = cylinder_stage(litres=2.2, pump=True)
    follow = cyl.couple(lambda litres: pm.PUMP.temperature((litres - 2.2) / (2.2 - 2.2 / 1.5)))
    temps = pump_temperatures(cyl, follow, 2.2, 2.2 / 1.5)
    caught.append(not bool(np.all(np.diff(temps) > 0)))
    # A bounce that only adds the piston speed once.
    original = pm.bounce_speed
    pm.bounce_speed = lambda speed, piston: speed + piston
    try:
        r = bounce_case(s07, pm.PISTON_HIT.piston)
    finally:
        pm.bounce_speed = original
    caught.append(not near(r["v_out"], -pm.PISTON_HIT.pushed, 1e-6))
    # The gas mapped onto a wider cylinder than the glass: molecules poke out.
    stage, wide = cylinder_stage(litres=1.0)
    mapper = wide.gas.mapper
    wide.gas.mapper = lambda q: mapper(q) * np.array([1.2, 1.0, 1.2])
    caught.append(not gas_contained(wide, np.linspace(1.0, 3.0, 60)))
    # The partition never lifted: nothing crosses.
    caught.append(not (free_expansion(lift_to=0.0, frames=200)["after"] > 0.5))
    # An upper staircase (pressure from before each drop): too much work.
    g, iso = PVGraph(), pm.ISOTHERMAL
    pts, v_prev, p_prev = [], iso.start.v, iso.start.p
    for p, v in iso.steps(4):
        pts += [g.c2p(v_prev, p_prev), g.c2p(v, p_prev)]
        v_prev, p_prev = v, p
    caught.append(not near(stair_area_joules(g, iso, 4, steps=pts), iso.work_out(4), 1e-6))
    ok = all(caught)
    print(f"visual_contract_audit --negative: {sum(caught)}/{len(caught)} broken props caught — {'OK' if ok else 'FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(negative() if "--negative" in sys.argv[1:] else main())
